# AudienceIQ — AI-Powered Music Market Intelligence

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Claude](https://img.shields.io/badge/AI-Claude-orange)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Status](https://img.shields.io/badge/Status-Proof_of_Concept-blue)

## Project Overview

AudienceIQ is an AI-powered marketing intelligence and decision-support platform designed for the music industry. It combines quantitative audience analytics, agentic AI, and constrained budget allocation to help marketing managers identify emerging geographic opportunities and make informed campaign decisions.

The platform integrates deterministic analytical models with Claude's tool-calling capabilities, ensuring that AI-generated recommendations are grounded in retrieved data and calculated results.

All data used in this prototype are synthetic.

## Project Presentation

[View the Full AudienceIQ Presentation (PDF)](docs/AudienceIQ_Presentation.pdf)

## Project Highlights

### AI System Architecture

![AudienceIQ Architecture](images/architecture.png)

### Market Intelligence and Budget Allocation

![Market Rankings and Budget Allocation](images/market-allocation.png)

Illustrative $100,000 campaign scenario with a 25% maximum allocation per city. The Python allocation engine enforces the concentration constraint.

### Prompt Engineering Evaluation

![Prompt Engineering Results](images/prompt-evaluation.png)

A comparative experiment across three system prompt designs demonstrated improvements in response structure, transparency, and business usefulness while keeping the underlying numerical calculations consistent.

### Illustrative Business Case

![Business Case](images/business-case.png)

A hypothetical implementation scenario estimates $60,000 in first-year costs and $90,000 in annual benefits, representing a potential 50% first-year ROI. These are illustrative planning assumptions, not measured financial outcomes.

## Business Problem

Music marketing teams often face fragmented audience data, limited campaign budgets, and uncertainty about which geographic markets offer the greatest growth potential.

AudienceIQ explores how AI and data analytics can help answer three strategic questions:

- Which geographic markets present the strongest audience growth opportunities?
- How should a limited marketing budget be distributed across these markets?
- How can AI explain recommendations while maintaining transparency, accuracy, and human oversight?

## Key Features

| Feature | Description |
|---|---|
| Market Intelligence | Rank 10 geographic markets using audience and engagement metrics. |
| Opportunity Scoring | Transparent weighted scoring using normalized performance indicators. |
| Budget Allocation | Distribute campaign budgets subject to city-level concentration constraints. |
| Agentic AI Assistant | Use Claude tool calling to retrieve metrics, examine audience feedback, and calculate allocations. |
| Interactive Dashboard | Explore market rankings and campaign scenarios through Streamlit. |
| Tool-Call Audit Log | Inspect the tools invoked by the AI assistant and their arguments. |
| Prompt Engineering | Compare three system prompt designs with progressively stronger guardrails. |
| Human Oversight | Generate recommendations without executing marketing spend. |

## System Architecture

```mermaid
flowchart TD
    A[Marketing Manager] --> B[Streamlit Dashboard]
    B --> C[Deterministic Analytics Engine]
    B --> D[Claude AI Agent]
    D --> E[Tool Calling Interface]
    E --> F[Market Metrics]
    E --> G[Fan Comments]
    E --> H[Budget Allocation]
    F --> I[(SQLite Database)]
    G --> I
    H --> C
    C --> I
    C --> J[Market Rankings and Budget Proposals]
    E --> K[Grounded AI Recommendations]
    J --> L[Human Review]
    K --> L
```

The architecture separates numerical calculations from language-model reasoning. Python performs the analytical calculations, while Claude retrieves relevant information and communicates recommendations.

## Analytical Methodology

### Market Opportunity Scoring

Each market receives a relative opportunity score based on min-max normalization and weighted performance indicators.

| Metric | Weight |
|---|---:|
| Streaming growth | 30% |
| Save rate | 20% |
| Social media growth | 20% |
| Engagement rate | 15% |
| Historical return on ad spend | 15% |

These weights represent illustrative business assumptions rather than statistically estimated causal relationships.

### Constrained Budget Allocation

The allocation engine distributes a proposed marketing budget proportionally to market opportunity scores using a water-filling approach.

The algorithm incorporates:

- Total campaign budget constraints
- Maximum allocation per city
- Optional minimum allocation per city
- Redistribution when concentration limits are reached
- Currency rounding and total-budget reconciliation

The default demonstration uses a $100,000 campaign budget and a maximum allocation of 35% per city.

## Agentic AI Implementation

AudienceIQ integrates Claude through three custom tools:

| Tool | Function |
|---|---|
| `get_market_metrics` | Retrieve city-level audience and marketing metrics. |
| `get_fan_comments` | Retrieve synthetic audience comments and sentiment labels. |
| `allocate_budget` | Calculate proposed marketing budget allocations. |

The agent can invoke multiple tools before generating a response, allowing it to combine quantitative market intelligence with qualitative audience feedback.

Tool calls are logged and displayed within the application for transparency.

## Prompt Engineering

Three system prompt versions were developed to explore improvements in AI response quality and reliability.

| Version | Focus |
|---|---|
| Basic | General marketing assistance with minimal instructions. |
| Refined | Tool grounding, data integrity, uncertainty, and human approval. |
| Advanced | Structured recommendations, numerical validation, explicit tool usage, risk assessment, and responsible AI. |

The advanced prompt is the active configuration in the current prototype.

The prompt designs aim to reduce fabricated metrics, unsupported conclusions, and misleading claims about campaign execution.

## Responsible AI and Governance

AudienceIQ incorporates several responsible AI design principles:

- Explicit disclosure that all data are synthetic.
- Separation of deterministic calculations from LLM reasoning.
- Tool-grounded factual recommendations.
- Instructions to validate budget totals and concentration constraints.
- Transparent tool-call logging.
- Clear distinction between observations and hypotheses.
- Human approval before any real-world campaign decisions.

The platform does not execute transactions, launch campaigns, or modify external systems.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Analytics and application logic |
| Pandas | Data processing and market scoring |
| NumPy | Numerical computing |
| Streamlit | Interactive user interface |
| SQLite | Structured synthetic data storage |
| Anthropic API | Claude integration and tool calling |

## Repository Structure

```text
audienceiq/
├── app.py              # Streamlit dashboard
├── agent.py            # Claude agent, tools and system prompts
├── analytics.py        # Market scoring and budget allocation
├── seed.py             # Synthetic data generation
├── audienceiq.db       # SQLite demonstration database
├── check_models.py     # Claude model availability utility
├── requirements.txt    # Python dependencies
├── .gitignore
└── README.md
```

## Running the Application

### 1. Clone the repository

```bash
git clone https://github.com/varunnair5/audienceiq.git
cd audienceiq
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the synthetic database

```bash
python seed.py
```

### 5. Launch the application

```bash
streamlit run app.py
```

The market intelligence dashboard and budget allocation engine work without an API key.

To enable the AI assistant, enter your own Anthropic API key through the application sidebar or configure the `ANTHROPIC_API_KEY` environment variable.

Claude API usage may incur charges. The model ID in `agent.py` may need to be updated depending on account availability.

## Business Value and Potential Applications

AudienceIQ demonstrates how AI-assisted decision support could help music marketing teams:

- Identify emerging audience markets.
- Prioritize limited promotional resources.
- Explore alternative campaign budget scenarios.
- Reduce manual analysis and reporting effort.
- Communicate analytical recommendations to business stakeholders.

Potential applications include record label marketing, independent artist development, geographic audience expansion, and release campaign planning.

These benefits represent proposed use cases rather than experimentally validated outcomes.

## Limitations and Future Development

- All market metrics and audience comments are synthetic.
- Opportunity scores are heuristic rankings, not validated ROI forecasts.
- Historical advertising performance does not establish future causal returns.
- The current dataset is cross-sectional rather than longitudinal.
- Live streaming and social media API integrations are not implemented.
- Prompt reliability and numerical constraint compliance require further systematic testing.

Future development could incorporate real-world data integrations, longitudinal campaign monitoring, automated evaluation of AI responses, and controlled marketing experiments.

## Author

**Varun Nair Rajeev**

M.S. Applied Data Science — University of Chicago

B.S. Engineering Physics, Minor in Business — University of Illinois Urbana-Champaign

Developed at the intersection of artificial intelligence, data science, business strategy, and music industry experience.
