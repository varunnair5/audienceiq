# AudienceIQ — Accenture showcase prototype

A Streamlit + Claude tool-calling + Python + SQLite proof of concept for a fictional record label. **All data are synthetic.**

## Run locally

```bash
cd audienceiq_v1
python3 -m venv .venv
source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
python seed.py
streamlit run app.py
```

Paste your Anthropic API key into the app sidebar (or set `ANTHROPIC_API_KEY`). Without a key, the deterministic dashboard still works. Claude API usage may incur charges. The default model ID can be changed in `agent.py` if unavailable to your account.

## Interview demonstration

1. Show the market intelligence dashboard and explain the synthetic data.
2. Show the proposed $100,000 allocation, and the 35% per-city cap.
3. Ask Claude: “How should we allocate $100,000? Explain the top 3 cities and limitations.”
4. Expand the tool-call audit log to show actual data retrieval and calculation.
5. Show the system prompt and discuss how you refined it to prevent invented numbers and autonomous spending.

## Important limitations

- Scores are heuristic, not validated forecasts or causal lift estimates.
- Historical ROAS is a synthetic metric and does not prove future campaign performance.
- The dataset is cross-sectional, so live monitoring and genuine reallocation over time are **future work**, not implemented in V1.
- This prototype does not execute marketing spend, access external streaming APIs, or contain real artist/customer data.
- To validate business value, run controlled campaigns or geo experiments and measure incremental conversion/revenue, analyst time saved, and recommendation adoption.
