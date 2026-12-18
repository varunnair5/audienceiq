import sqlite3
from pathlib import Path
import pandas as pd

DB = Path(__file__).parent / 'audienceiq.db'

def get_markets():
    with sqlite3.connect(DB) as con:
        return pd.read_sql_query('SELECT * FROM markets ORDER BY city', con)

def score_markets(df):
    d = df.copy()
    # Explicit illustrative heuristic, not a prediction of causal advertising lift.
    fields = {'stream_growth_pct': .30, 'save_rate_pct': .20, 'social_growth_pct': .20,
              'engagement_rate_pct': .15, 'historical_roas': .15}
    d['opportunity_score'] = 0.0
    for col, weight in fields.items():
        lo, hi = d[col].min(), d[col].max()
        normalized = (d[col] - lo) / (hi - lo) if hi > lo else pd.Series(.5, index=d.index)
        d['opportunity_score'] += 100 * weight * normalized
    return d.sort_values('opportunity_score', ascending=False)

def allocate_budget(budget=100000, max_city_share=.35, min_city_share=0):
    if budget <= 0 or max_city_share <= 0 or max_city_share > 1 or min_city_share < 0:
        raise ValueError('Invalid budget or share constraint')
    d = score_markets(get_markets()).copy()
    n = len(d)
    if n * max_city_share < 1 or n * min_city_share > 1 or min_city_share > max_city_share:
        raise ValueError('Infeasible allocation constraints')
    # Water-filling proportional allocation with a city concentration cap.
    weights = (d['opportunity_score'].clip(lower=1)).to_numpy(dtype=float)
    shares = [min_city_share] * n
    remaining = 1 - n * min_city_share
    active = set(range(n))
    while active and remaining > 1e-10:
        total = sum(weights[i] for i in active)
        proposals = {i: remaining * weights[i] / total for i in active}
        capped = [i for i in active if shares[i] + proposals[i] > max_city_share + 1e-10]
        if not capped:
            for i, p in proposals.items(): shares[i] += p
            break
        for i in capped:
            add = max_city_share - shares[i]
            shares[i] += add
            remaining -= add
            active.remove(i)
    d['allocation_pct'] = shares
    # Integer cents, correcting rounding on the last row.
    cents = [round(budget * 100 * s) for s in shares]
    cents[-1] += round(budget * 100) - sum(cents)
    d['allocation_usd'] = [c / 100 for c in cents]
    return d
