# Research methodology

The original study uses eight ETFs (SPY, QQQ, VEA, VWO, GLD, TLT, VNQ and BND), with a 2015–2019 initial estimation period and a retrospective rolling backtest over 2020–2025.

## Portfolio construction
Annualized arithmetic mean returns and Ledoit–Wolf covariance estimates use a 252-day convention. Minimum variance minimizes portfolio variance; maximum Sharpe maximizes estimated excess return divided by estimated volatility. Both impose long-only weights summing to one and a 30% individual ETF cap. Benchmarks are exempt from this cap.

## Backtesting
Five-year estimation windows end strictly before each quarterly rebalance date. Initial investment and subsequent trades occur at the close. Holdings receive the current day's return before rebalancing. A proportional fee of 10 basis points applies to absolute traded notional, including purchases and sales. The first record reflects entry cost only and is excluded from daily risk metrics.

## Statistical inference and robustness
The original analysis uses paired circular block bootstrap resampling with 5,000 replicates, 20-day blocks and seed 42. Common indices preserve cross-strategy dependence within sampled blocks. Centered two-sided tests and Holm adjustment address four baseline comparisons. Sensitivities vary fees, estimation window length, rebalance frequency, covariance estimator and weight caps one at a time.

## Investor preferences
Hypothetical profiles use historical volatility and drawdown eligibility filters followed by mean–variance utility, U = mean annual return minus half the risk-aversion coefficient times annual variance.

## Limitations
Retrospective ETF and specification selection, noisy return estimates, simplified execution, a yield-based risk-free proxy, fixed bootstrap block length and absence of an untouched prospective sample constrain interpretation. Investor profiles are illustrative, not individualized advice.
