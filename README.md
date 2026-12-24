
# NA12 — Technology Investment Intelligence & Portfolio Optimisation

**Nowa Analytics | Quantitative Finance · Machine Learning · Investment Research**

**TechInvest** is a research-driven investment intelligence project exploring how financial analytics, machine learning and portfolio optimisation can support the systematic evaluation of emerging technology companies in the United Kingdom.

The project combines fundamental analysis, technology innovation assessment, valuation, risk modelling and evidence-based portfolio research.

> **Development status:** Early engineering — Phase 05. The initial Python package scaffold and smoke test have been implemented. Investment models, predictive systems, portfolio optimisation and backtesting have not yet been validated or deployed.

## The Investment Challenge

Emerging technology businesses can offer substantial long-term opportunities, but evaluating them presents significant challenges:

- High growth expectations and uncertain future profitability.
- Difficult-to-measure technological differentiation.
- Rapid innovation cycles and competitive disruption.
- Limited financial histories, especially among smaller companies.
- Valuation sensitivity to financing conditions and execution risk.
- Liquidity constraints in small- and mid-cap equities.
- Survivorship bias and information leakage in historical investment research.

Traditional financial ratios alone may not adequately capture the combination of technology maturity, financial resilience and market opportunity.

TechInvest investigates whether a transparent, reproducible analytical framework can improve the consistency and quality of investment research.

## Research Objective

**Which UK-listed emerging technology companies demonstrate attractive growth potential, sustainable business economics, reasonable valuations and manageable investment risks — and how might they be combined into a robust long-only portfolio?**

The project is designed to explore this question through systematic evidence collection, quantitative analysis and controlled experimentation.

## Investment Universe

| Parameter | Research scope |
|---|---|
| Geography | United Kingdom only |
| Exchanges | London Stock Exchange — Main Market and AIM |
| Asset class | Listed ordinary equities |
| Company size | Initially £100 million–£5 billion market capitalisation |
| Reference currency | GBP, with explicit GBX/GBP normalisation |
| Investment horizon | 3–10 years |
| Strategy | Long-only growth, quality and quantitative investing |
| Rebalancing | Quarterly baseline, subject to comparison |
| Initial outputs | Research, screening, scenario analysis and paper portfolios |

**Geographic eligibility is not established by a London listing alone.** Companies must satisfy the project's UK-only evidence and eligibility rules.

### Technology Sectors

The proposed research universe includes artificial intelligence, semiconductors, digital infrastructure, cybersecurity, biotechnology, MedTech, robotics, quantum technologies, clean energy, advanced materials, aerospace, defence technology and financial software.

Sector inclusion does not imply that a company or security has been approved for investment.

## Platform Architecture — Planned Capabilities

TechInvest is designed around ten complementary research modules.

| Module | Function |
|---|---|
| M01 — Equity Universe Intelligence | UK equity discovery, classification and historical universe membership |
| M02 — Financial Data Intelligence | Data validation, provenance, revisions and information availability |
| M03 — Technology & Innovation Intelligence | Intellectual property, adoption, innovation and commercial maturity |
| M04 — Fundamental Analysis | Growth, profitability, cash generation and financial resilience |
| M05 — Growth Stock Scoring | Transparent, sector-aware investment research scoring |
| M06 — Valuation & Scenarios | Fundamental valuation and scenario-based expectations |
| M07 — Predictive Analytics | Candidate forecasting, ranking and adverse-event models |
| M08 — Portfolio Optimisation | Constrained portfolio construction and rebalancing |
| M09 — Backtesting & Risk | Historical evaluation, transaction costs, liquidity and stress testing |
| M10 — Investment Intelligence Dashboard | Research reporting, monitoring and explainability |

These modules describe the target architecture. Their implementation and validation will proceed through separately authorised development phases.

## Technology Growth Stock Score — TGSS

A proposed feature of TechInvest is the **Technology Growth Stock Score (TGSS)**, a transparent multi-factor research framework intended to evaluate companies across financial, technological and strategic dimensions.

| Dimension | Proposed weight |
|---|---:|
| Business growth | 20% |
| Financial quality | 15% |
| Valuation | 15% |
| Technology innovation | 15% |
| Market opportunity | 10% |
| Financial health | 10% |
| Momentum | 5% |
| Management execution | 5% |
| Governance and capital allocation | 5% |
| **Total** | **100%** |

These weights are initial research hypotheses, not empirically validated coefficients.

The framework also envisages distinct business-model profiles for software, hardware, biotechnology, and energy and materials companies.

A strong aggregate score must never override inadequate evidence, risk controls or liquidity restrictions.

## Quantitative Research Methodology

TechInvest adopts a baseline-first approach to financial modelling.

### Fundamental and Statistical Analysis

Candidate methods include financial ratio analysis, cash flow assessment, factor modelling, statistical forecasting, valuation scenarios and sensitivity analysis.

### Machine Learning

Future research may evaluate regularised regression, tree-based methods, gradient boosting and other suitable approaches for cross-sectional ranking, forecasting or risk classification.

Models will be assessed against simpler benchmarks before any claims of predictive improvement.

### Portfolio Research

The proposed portfolio framework will investigate position limits, diversification, liquidity, transaction costs, turnover, downside risk and alternative weighting strategies.

### Historical Validation

Research controls will address:

- Point-in-time data availability.
- Historical universe membership and delistings.
- Survivorship and look-ahead bias.
- Chronological validation and protected holdout data.
- Corporate actions and currency normalisation.
- Trading costs, spreads, slippage and liquidity.
- Robustness across market regimes.

Finding no statistically or economically meaningful predictive advantage is a valid research outcome.

## Proposed Analytical Workflow

```mermaid
flowchart TD
    A[UK Equity Universe] --> B[Source Qualification]
    B --> C[Point-in-Time Data]
    C --> D[Financial and Innovation Features]
    D --> E[Fundamental Analysis and TGSS]
    E --> F[Valuation and Scenarios]
    E --> G[Predictive Research]
    F --> H[Risk and Eligibility Controls]
    G --> H
    H --> I[Portfolio Construction]
    I --> J[Backtesting and Stress Testing]
    J --> K[Research Reports and Dashboard]
```

This diagram illustrates the planned architecture rather than an operational production pipeline.

## Current Engineering Status

| Component | Status |
|---|---|
| Business and functional design | Documented |
| Architecture and engineering standards | Documented |
| Repository and GitHub configuration | Established |
| Python package scaffold | Implemented |
| Initial smoke test | Passed — 1/1 |
| Data acquisition and integration | Not approved for production |
| Fundamental scoring engine | Not implemented |
| Predictive models | Not implemented |
| Portfolio optimisation engine | Not implemented |
| Backtesting platform | Not implemented |
| Investment dashboard | Not implemented |
| Production deployment | Not authorised |

**Current phase:** Phase 05 — Repository & Development Environment.

The project is under controlled engineering development. Passing a package smoke test does not establish investment-model readiness.

## Repository Structure

```text
NA12-Technology-Investment-Intelligence-Portfolio-Optimisation/
├── src/
│   └── techinvest/
│       └── __init__.py
├── tests/
│   └── test_smoke.py
├── pyproject.toml
├── .gitignore
└── README.md
```

Internal governance records, research documentation and development exchanges are maintained separately and are not automatically included in the public repository.

## Running the Initial Test

The existing test verifies that the `techinvest` package is imported from the local source directory.

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The initial test has passed using the local Python 3.14.4 environment.

This does not imply that the final dependency stack, production interpreter or scientific environment has been approved.

## Engineering Standards

TechInvest follows the Nowa Analytics development framework:

**NEDS v1.1** — Engineering lifecycle, quality assurance and approval gates.

**ADP v1.0** — Accelerated development under supervised operational autonomy.

**NDS v1.0** — Reproducible scientific notebooks, experimental controls and separation of reusable production code.

Development prioritises traceability, reproducibility, data governance, explicit assumptions and independent validation.

## Development Roadmap

| Stage | Focus |
|---|---|
| Foundation | Project definition, requirements and architecture |
| Engineering | Repository, environment, testing and data contracts |
| Data Intelligence | UK source qualification, integration and exploratory analysis |
| Quantitative Research | Features, fundamental scoring and statistical baselines |
| Predictive Research | Machine learning evaluation and robustness testing |
| Portfolio Intelligence | Optimisation, backtesting and risk analysis |
| Application | Dashboard, reporting and deployment assessment |

All stages are subject to explicit project approvals and technical evidence.

## Responsible Research and Limitations

TechInvest is a research and decision-support initiative.

It does not currently provide investment recommendations, execute trades, manage client portfolios or offer validated predictive signals.

No historical performance, investment return, forecasting accuracy or commercial capability is claimed without supporting evidence.

Real-world data acquisition, external integrations, model deployment and commercial release require separate approval.

## About Nowa Analytics

**Nowa Analytics** develops data science, machine learning and decision intelligence solutions for business and financial applications.

TechInvest is part of its quantitative finance research portfolio, combining technology-sector analysis with systematic investment research and reproducible engineering.

**Project Owner:** Ander Cruz  
**Organisation:** Nowa Analytics  
**Research geography:** United Kingdom  
**Project stage:** Early engineering development  
**Primary language:** Python  
**Documentation:** British English

---

*Research software under development. Not financial advice. No guarantee of investment performance.*