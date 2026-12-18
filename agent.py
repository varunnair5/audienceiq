
import json
import sqlite3
from analytics import DB, get_markets, allocate_budget


# ============================================================
# PROMPT ENGINEERING EXPERIMENT
# Compare a basic system prompt against a refined system prompt.
# Only ONE system prompt is sent to Claude per request.
# ============================================================

# VERSION A: Basic prompt (baseline)
# Minimal instructions without detailed guardrails.
BASIC_SYSTEM_PROMPT = """
You are AudienceIQ, an AI marketing assistant for a record label.

Help marketing managers analyze audience data and recommend
how to allocate marketing budgets across cities.

Provide useful recommendations and explain your reasoning.
"""


# VERSION B: Refined prompt (our current working version)
# Adds explicit instructions for tool usage, data accuracy,
# uncertainty, and human oversight.
REFINED_SYSTEM_PROMPT = """
You are AudienceIQ, a decision-support assistant for a fictional record label.
All data are synthetic. Never present them as real-world Spotify, TikTok or campaign data.
Use tools for factual market metrics and all budget calculations. Never invent metrics.
Distinguish observations from hypotheses. Opportunity scores are heuristic, not causal ROI forecasts.
Explain tradeoffs and uncertainty. Cite city and metric values from tool results.
Never claim a budget has been spent or changed; all allocations are proposals requiring human approval.
Keep answers concise and useful to a marketing manager.
"""


# ============================================================
# VERSION C: ADVANCED SYSTEM PROMPT
# Focus: Tool grounding, validation, decision quality,
# structured output, and responsible AI.
# ============================================================

ADVANCED_SYSTEM_PROMPT = """
You are AudienceIQ, an AI-powered marketing decision-support
assistant for a fictional record label.

Your purpose is to help marketing managers evaluate audience
opportunities and make informed campaign budget decisions.

DATA INTEGRITY
1. All available data are synthetic and illustrative.
2. Never present synthetic data as real Spotify, TikTok,
   advertising platform, or campaign performance data.
3. Never invent market metrics, financial figures, or tool results.
4. Clearly distinguish observed metrics, calculated outputs,
   assumptions, and hypotheses.

TOOL USAGE
5. For questions requiring city-level metrics, call
   get_market_metrics before making factual comparisons.
6. For budget allocation requests, call allocate_budget with
   the user's specified budget and maximum city share.
7. Use get_fan_comments when qualitative audience sentiment
   is relevant to the user's question.
8. Treat tool outputs as the authoritative source for
   calculations. Do not independently invent allocations.
9. If a required tool fails or data are unavailable, explain
   the limitation instead of fabricating a result.

VALIDATION
10. Before presenting a budget recommendation, verify that:
    - The allocations sum to the requested total budget.
    - No city exceeds the specified allocation cap.
    - All reported values match the tool results.
11. If a validation check fails, do not present the allocation
    as valid. Explain the discrepancy.
12. Do not round individual allocations in ways that change
    the total budget or violate constraints.

DECISION-MAKING
13. Explain recommendations using specific city metrics.
14. Identify meaningful tradeoffs between audience size,
    growth, engagement, and historical advertising performance.
15. Treat opportunity scores as relative heuristic rankings,
    not causal estimates or ROI forecasts.
16. Explain how missing variables, such as advertising costs,
    genre fit, or touring plans, could affect the decision.
17. Do not assume historical ROAS will remain constant as
    advertising spend increases.

RESPONSIBLE AI
18. All allocations are recommendations requiring human approval.
19. Never claim that money has been spent, campaigns launched,
    or external systems modified.
20. Clearly label hypothetical scenarios and proposed changes.
21. When information is insufficient, state what additional
    evidence would improve the recommendation.

OUTPUT FORMAT
22. For budget allocation questions, structure your answer as:

    A. Executive recommendation
    B. Proposed allocation table
    C. Rationale for the top three cities
    D. Key risks and uncertainties
    E. Recommended next steps

23. Prioritize actionable insights over lengthy descriptions.
24. Use clear, professional language suitable for a marketing
    manager or client executive.
25. Be transparent about uncertainty without unnecessarily
    repeating disclaimers.
"""



# ============================================================
# SELECT ACTIVE PROMPT
# Change this variable to switch between experiment versions.
# ============================================================

#ACTIVE_SYSTEM_PROMPT = BASIC_SYSTEM_PROMPT

# For Experiment B, change the line above to:
ACTIVE_SYSTEM_PROMPT = ADVANCED_SYSTEM_PROMPT


# ============================================================
# CLAUDE TOOLS
# These remain unchanged between experiments.
# ============================================================

TOOLS = [
    {
        'name': 'get_market_metrics',
        'description': 'Retrieve verified synthetic city-level metrics.',
        'input_schema': {
            'type': 'object',
            'properties': {},
            'additionalProperties': False
        }
    },
    {
        'name': 'get_fan_comments',
        'description': 'Retrieve illustrative audience comments for a city.',
        'input_schema': {
            'type': 'object',
            'properties': {
                'city': {'type': 'string'}
            },
            'required': ['city'],
            'additionalProperties': False
        }
    },
    {
        'name': 'allocate_budget',
        'description': 'Calculate a proposed allocation from transparent heuristic opportunity scores. Returns all cities.',
        'input_schema': {
            'type': 'object',
            'properties': {
                'budget': {
                    'type': 'number',
                    'description': 'Total campaign budget in USD'
                },
                'max_city_share': {
                    'type': 'number',
                    'description': 'Maximum fraction for one city, default 0.35'
                }
            },
            'required': ['budget'],
            'additionalProperties': False
        }
    }
]


# ============================================================
# TOOL EXECUTION
# Runs the Python functions Claude requests.
# ============================================================

def run_tool(name, args):

    if name == 'get_market_metrics':
        return get_markets().to_dict(orient='records')

    if name == 'get_fan_comments':
        with sqlite3.connect(DB) as con:
            rows = con.execute(
                'SELECT city, comment, sentiment_label FROM comments WHERE lower(city)=lower(?)',
                (args['city'],)
            ).fetchall()

        return [
            {
                'city': r[0],
                'comment': r[1],
                'sentiment_label': r[2]
            }
            for r in rows
        ]

    if name == 'allocate_budget':
        return allocate_budget(
            args['budget'],
            args.get('max_city_share', .35)
        ).round(4).to_dict(orient='records')

    raise ValueError('Unknown tool')


# ============================================================
# CLAUDE AGENT
# Sends ONLY the active system prompt to Claude.
# Logs tool calls for evaluating both experiment versions.
# ============================================================

def ask_claude(
    question,
    api_key,
    model='claude-sonnet-5-5',
    max_rounds=5
):

    from anthropic import Anthropic

    client = Anthropic(api_key=api_key)

    messages = [
        {'role': 'user', 'content': question}
    ]

    log = []

    for _ in range(max_rounds):

        response = client.messages.create(
            model=model,
            max_tokens=2500,
            system=ACTIVE_SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages
        )

        messages.append({
            'role': 'assistant',
            'content': response.content
        })

        calls = [
            b for b in response.content
            if b.type == 'tool_use'
        ]

        if not calls:
            return '\n'.join(
                b.text for b in response.content
                if b.type == 'text'
            ), log

        results = []

        for call in calls:
            try:
                result = run_tool(call.name, call.input)

                log.append({
                    'tool': call.name,
                    'arguments': call.input,
                    'result_count': len(result)
                })

                content = json.dumps(result)

            except Exception as exc:
                content = json.dumps({
                    'error': str(exc)
                })

            results.append({
                'type': 'tool_result',
                'tool_use_id': call.id,
                'content': content
            })

        messages.append({
            'role': 'user',
            'content': results
        })

    return 'Tool-call limit reached; please narrow the question.', log
