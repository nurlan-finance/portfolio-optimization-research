# Research overview — methodological companion

**Nurlan Humbatov | Independent Research Project | December 2026**

This document introduces the design of a retrospective study of multi-asset ETF portfolio optimization and investor risk preferences (2015–2025). It is not the full empirical manuscript, a peer-reviewed article, or a report of new empirical findings.

## Research questions

1. How do constrained minimum-variance and maximum-Sharpe allocations compare with conventional benchmarks?
2. How does covariance shrinkage affect estimation stability and realized outcomes?
3. How much statistical uncertainty surrounds differences in Sharpe ratios?
4. How sensitive is historical performance to implementation assumptions?
5. How can hypothetical investor preferences be incorporated into portfolio selection?

## Empirical design

The private study uses eight US-listed ETFs, an initial estimation period of 2015–2019, and a rolling historical evaluation over 2020–2025. The five strategies are equal weighting, traditional 60/40, minimum variance, maximum Sharpe and a US equity benchmark. Optimized portfolios are long-only with a 30% individual ETF target-weight cap. Five-year trailing estimates, quarterly close rebalancing and a proportional trading fee of 0.10% of absolute traded notional define the baseline.

Expected returns are annualized historical arithmetic means; covariance is estimated using Ledoit–Wolf shrinkage. Trades are modeled after the existing holdings receive the rebalance day's return. A Treasury yield-based daily proxy is used for risk-free returns. The methodology is described in [detail](documentation/METHODOLOGY.md).

## Statistical and wealth-management framework

Performance assessment includes growth, annualized volatility, risk-adjusted returns and downside risk. Paired circular block bootstrap resampling and Holm adjustment assess uncertainty in four baseline Sharpe comparisons. Sensitivity tests vary transaction fees, lookback length, rebalance frequency, covariance estimator and weight caps. Hypothetical investor profiles combine historical risk limits with mean–variance utility.

## Interpretation boundaries

The design is retrospective, with no untouched prospective validation period. Optimization inputs are uncertain, trading frictions are simplified, and the sensitivity specifications share the same test sample. The investor exercise is illustrative, not a suitability assessment or investment recommendation.

## Access and verification

The full empirical manuscript, numerical outputs, historical charts and frozen data remain in the private research archive while applicable distribution rights are unresolved. This companion does not reproduce those materials or report their empirical results. The selected algorithm examples are available in [code](code/README.md), with separately documented [synthetic verification](documentation/REPRODUCIBILITY.md).

AI-assisted tools were used extensively for coding, debugging, analysis review and writing. Internal computational checks do not constitute external validation or academic peer review.

## Selected methodological references

- Markowitz, H. (1952). Portfolio selection. https://doi.org/10.1111/j.1540-6261.1952.tb01525.x
- Ledoit, O., & Wolf, M. (2004). A well-conditioned estimator for large-dimensional covariance matrices. https://doi.org/10.1016/S0047-259X(03)00096-4
- Lo, A. W. (2002). The statistics of Sharpe ratios. https://doi.org/10.2469/faj.v58.n4.2453
- Ledoit, O., & Wolf, M. (2008). Robust performance hypothesis testing with the Sharpe ratio. https://doi.org/10.1016/j.jempfin.2008.03.002
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. https://www.jstor.org/stable/4615733

Data source information and release restrictions: [Data availability](documentation/DATA_AVAILABILITY.md).
