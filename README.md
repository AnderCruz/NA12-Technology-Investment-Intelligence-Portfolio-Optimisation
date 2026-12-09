# NA12 — Technology Investment Intelligence & Portfolio Optimisation

**Nowa Analytics · Nowa TechInvest (working product name)**

A research and decision-support platform for small- and mid-cap technology companies listed on the London Stock Exchange (Main Market and AIM).

> **Status: Planned.** Phase 01 is proposed and not yet authorised. This repository describes intended scope. The capabilities below have not been implemented, tested or validated.

> **Disclaimer.** This is a research and portfolio project. It is not financial advice, it does not execute orders, it does not guarantee returns and it claims no regulatory authorisation.

## Research question

Which LSE-listed emerging technology businesses combine attractive growth prospects, sustainable economics, reasonable valuation and tolerable risks, and how can they be combined into a robust long-only portfolio?

## Scope

| Parameter | Initial proposal |
|---|---|
| Asset class | Listed ordinary equities |
| Market | LSE Main Market and AIM |
| Reference currency | GBP, with explicit GBX/GBP normalisation |
| Investment horizon | 3–10 years |
| Strategy | Long-only growth, quality and quantitative investing |
| Rebalancing | Quarterly, to be compared with alternatives |
| Principal universe | Market capitalisation of £100m to £5bn |
| Initial use | Research, screening, scenario analysis and paper portfolios |

**Out of scope initially:** live or automated trading, leverage, derivatives, short selling, personalised recommendations, publication of restricted data and cloud deployment.

**Technology themes:** AI and data science; AI hardware and semiconductors; data centres and digital infrastructure; biotechnology and genomics; MedTech and life sciences; robotics and automation; cybersecurity and digital identity; quantum computing and photonics; clean energy and hydrogen; batteries and advanced materials; space, aerospace and defence; FinTech and financial software.

## Planned capabilities

| Module | Responsibility |
|---|---|
| M01 Equity Universe Intelligence | Instrument discovery, classification and historical membership |
| M02 Financial Data Intelligence | Acquisition, validation, provenance and availability timestamps |
| M03 Technology & Innovation Intelligence | Evidence on IP, adoption and commercial maturity |
| M04 Fundamental Analysis Engine | Growth, profitability, cash flow and financial health |
| M05 Growth Stock Scoring Engine | Sector-aware score and separate data confidence score |
| M06 Valuation & Scenario Engine | Valuation, implied expectations and per-share scenarios |
| M07 AI Predictive Engine | Candidate forecasts, rankings and adverse-event probabilities |
| M08 Portfolio Optimisation Engine | Constrained selection, weighting and rebalancing |
| M09 Backtesting & Risk Engine | Historical evaluation, costs, liquidity and stress tests |
| M10 Investment Intelligence Dashboard | Reports, monitoring and explainability |

## Proposed data flow

```mermaid
flowchart LR
    A[Source adapters] --> B[Raw data<br/>versioned]
    B --> C[Point-in-time<br/>datasets]
    C --> D[Features]
    D --> E[TGSS and<br/>valuation]
    E -.-> F[Predictive signals<br/>optional]
    E --> G[Risk gates]
    F -.-> G
    G --> H[Portfolio<br/>construction]
    H --> I[Execution<br/>simulation]
    I --> J[Evaluation and<br/>reporting]
```

## Technology Growth Stock Score (TGSS)

A transparent baseline, built before any machine learning. Weights are research hypotheses, not empirically established coefficients.

| Dimension | Weight |
|---|---:|
| Business growth | 20 |
| Financial quality | 15 |
| Valuation | 15 |
| Technology innovation | 15 |
| Market opportunity | 10 |
| Financial health | 10 |
| Momentum | 5 |
| Management execution | 5 |
| Governance and capital allocation | 5 |
| **Total** | **100** |

Business-model profiles cover software (TGSS-S), hardware (TGSS-H), biotechnology (TGSS-B) and energy and materials (TGSS-E). A high score cannot override weak evidence, risk gates or liquidity constraints.

## Research principles

- **Point-in-time data:** information is used only after it became publicly available.
- **Survivorship control:** historical universes include failed, acquired and delisted companies. A survivor-only backtest is not treated as validation.
- **Baseline first:** ML and deep learning are adopted only with evidence that they improve on simple methods.
- **Time-aware validation:** walk-forward splits, purging or embargo for overlapping labels and a protected holdout.
- **Realistic simulation:** spreads, slippage, commissions, liquidity and applicable stamp duty.
- **Honest results:** finding no predictive edge is a valid outcome.

## Roadmap

Each phase requires explicit Project Owner approval before it is closed and the next begins.

| Phase | Name | Status |
|---:|---|---|
| 01 | Project Definition & Business Case | Planned |
| 02 | Business & Functional Requirements | Planned |
| 03 | Technical Requirements & Feasibility | Planned |
| 04 | System Architecture & Technical Design | Planned |
| 05 | Repository & Development Environment | Planned |
| 06 | Data Foundation & Data Contracts | Planned |
| 07 | Data Acquisition & Integration | Planned |
| 08 | Data Processing & EDA | Planned |
| 09 | Feature Engineering & Scoring | Planned |
| 10 | Statistical Modelling & Baselines | Planned |
| 11 | Machine Learning Development | Planned |
| 12 | Deep Learning Assessment & Development | Planned |
| 13 | Evaluation, Portfolio Optimisation & Backtesting | Planned |
| 14 | Application, MLOps, Deployment & Commercial Readiness | Planned |

## Candidate technology stack

Not yet approved or installed: Python 3.12, NumPy, SciPy, Pandas, DuckDB, Parquet, Pandera, Statsmodels, scikit-learn, CVXPY, Plotly, Jupyter, Streamlit, Pytest, Ruff and GitHub Actions. Gradient boosting libraries, PyTorch, MLflow, FastAPI, Docker and AWS are considered only if justified.

## Getting started

There is no runnable code yet. Installation and usage instructions will be added when the development environment is established (Phase 05).

```bash
git clone https://github.com/AnderCruz/NA12-Technology-Investment-Intelligence-Portfolio-Optimisation.git
cd NA12-Technology-Investment-Intelligence-Portfolio-Optimisation
```

## Governance

The project follows the Nowa Analytics standards NEDS v1.1, ADP v1.0 and NDS v1.0. Lifecycle statuses are: Planned, In Development, Implemented, Tested, Validated, Completed and Production Ready.

## Data and licensing

No data source has been approved. Restricted raw data and credentials must never be committed. No software licence has been selected yet.

## Author

**Ander Cruz** — Project Owner, Nowa Analytics · [github.com/AnderCruz](https://github.com/AnderCruz)
