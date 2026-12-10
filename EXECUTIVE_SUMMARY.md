# Research executive summary

**Nurlan Humbatov | Finance, Azerbaijan State University of Economics (UNEC) | December 2026**

## Purpose
This independent, AI-assisted research project investigates whether more sophisticated multi-asset portfolio construction can justify its complexity after risk, estimation uncertainty and trading costs are considered. It also explores how portfolio selection can reflect different hypothetical investor risk preferences.

## Research design
Eight ETFs spanning equities, fixed income, gold and real estate are studied over 2015–2025, with initial estimation in 2015–2019 and rolling historical evaluation in 2020–2025. Five strategies are compared: equal weighting, traditional 60/40, minimum variance, maximum Sharpe and a US equity benchmark. The baseline uses five-year trailing estimates, quarterly rebalancing, a 30% individual ETF cap for optimized portfolios and a 0.10% proportional trading fee.

The methodology incorporates Ledoit–Wolf covariance shrinkage, multiple downside-risk measures, paired circular block bootstrap inference (5,000 replications), Holm adjustment and sensitivity analysis of implementation assumptions.

## Analytical contribution and lessons
The project distinguishes absolute returns from risk-adjusted performance, numerical conditioning from investment outcomes, and observed differences from statistically established superiority. The investor-profile exercise connects portfolio construction with hypothetical volatility and drawdown constraints. These distinctions are important to responsible investment and wealth management.

## Deliverables and verification
The private research archive contains a full academic manuscript, executive summary, Excel analytical workbook, Python notebooks and numerical verification materials. The public repository contains selected algorithms, methodological documentation and synthetic tests. All 11 synthetic unit tests passed in GitHub Actions on 9 December 2026; these tests do not reproduce the historical results.

AI tools were used extensively for coding, debugging, methodological review and writing. The author executed the original notebook in Google Colab and participated in reviewing results and resolving implementation issues. The work has not undergone external audit or academic peer review.

## Access and limitations
This is an original methodological executive summary for academic review, not the full empirical paper. Historical result tables, figures, market data and the full manuscript remain private pending review of applicable redistribution rights. Interested academic reviewers may contact the author to discuss authorized access. The retrospective study has no untouched prospective validation sample; it is educational research, not investment advice.

- [Detailed research overview](RESEARCH_OVERVIEW.md)
- [Methodology](documentation/METHODOLOGY.md)
- [Reproducibility](documentation/REPRODUCIBILITY.md)
- [Data availability and rights](documentation/DATA_AVAILABILITY.md)
