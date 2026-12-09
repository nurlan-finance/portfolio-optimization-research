"""Selected algorithms adapted from the private research notebook.
No historical data or reference results are embedded.
These extracts are not the validated full reproduction notebook.
"""
import numpy as np
import pandas as pd
from sklearn.covariance import LedoitWolf
from pypfopt import EfficientFrontier


def optimize_portfolios(window_returns, window_rf, max_weight=0.30, trading_days=252):
    """Estimate long-only minimum variance and maximum Sharpe weights."""
    assets = window_returns.columns
    if len(assets) * max_weight < 1 or not 0 < max_weight <= 1:
        raise ValueError("Infeasible weight cap")
    if len(window_returns) < 2 or not np.isfinite(window_returns.to_numpy()).all():
        raise ValueError("Supply finite return observations")
    if not window_returns.index.equals(window_rf.index) or not np.isfinite(window_rf.to_numpy()).all():
        raise ValueError("Supply aligned finite daily risk-free rates")
    mu = window_returns.mean() * trading_days
    covariance = pd.DataFrame(
        LedoitWolf().fit(window_returns.to_numpy()).covariance_ * trading_days,
        index=assets, columns=assets,
    )
    rf = float(window_rf.mean() * trading_days)
    minimum = EfficientFrontier(mu, covariance, weight_bounds=(0, max_weight))
    minimum.min_volatility()
    maximum = EfficientFrontier(mu, covariance, weight_bounds=(0, max_weight))
    maximum.max_sharpe(risk_free_rate=rf)
    result = {}
    for name, optimizer in (("Minimum Variance", minimum), ("Maximum Sharpe", maximum)):
        weights = pd.Series(optimizer.weights, index=assets).clip(lower=0)
        weights /= weights.sum()
        if not np.isclose(weights.sum(), 1) or (weights > max_weight + 1e-6).any():
            raise ValueError("Invalid optimized weights")
        result[name] = weights
    return pd.DataFrame(result)


def rebalance(current_holdings, target_weights, cost_rate=0.001):
    """Solve proportional costs on total absolute traded notional."""
    holdings = np.asarray(current_holdings, dtype=float)
    weights = np.asarray(target_weights, dtype=float)
    if holdings.ndim != 1 or holdings.shape != weights.shape:
        raise ValueError("Holdings and weights must be aligned vectors")
    if not np.isfinite(holdings).all() or not np.isfinite(weights).all():
        raise ValueError("Inputs must be finite")
    if (holdings < 0).any() or holdings.sum() <= 0 or (weights < 0).any() or not np.isclose(weights.sum(), 1):
        raise ValueError("Invalid long-only holdings or weights")
    if not 0 <= cost_rate < 1:
        raise ValueError("Invalid cost rate")
    value = holdings.sum()
    net = value
    for _ in range(1000):
        next_net = value - cost_rate * np.abs(weights * net - holdings).sum()
        if abs(next_net - net) < 1e-8:
            net = next_net
            break
        net = next_net
    else:
        raise RuntimeError("Cost iteration did not converge")
    new_holdings = weights * net
    traded = np.abs(new_holdings - holdings).sum()
    fee = cost_rate * traded
    if not np.isclose(new_holdings.sum() + fee, value):
        raise RuntimeError("Self-financing constraint failed")
    return new_holdings, fee, traded


def circular_bootstrap_sharpe(excess_returns, n_bootstraps=5000, block_length=20, seed=42, trading_days=252):
    """Resample common circular blocks of aligned strategy excess returns."""
    x = np.asarray(excess_returns, dtype=float)
    if x.ndim != 2 or x.shape[0] < 2 or x.shape[1] < 1 or not np.isfinite(x).all():
        raise ValueError("Supply a finite observations-by-strategies matrix")
    if n_bootstraps < 1 or block_length < 1:
        raise ValueError("Bootstrap parameters must be positive")
    rng = np.random.default_rng(seed)
    n, k = x.shape
    blocks = int(np.ceil(n / block_length))
    out = np.empty((n_bootstraps, k))
    for b in range(n_bootstraps):
        starts = rng.integers(0, n, size=blocks)
        indices = ((starts[:, None] + np.arange(block_length)) % n).ravel()[:n]
        sample = x[indices]
        sd = sample.std(axis=0, ddof=1)
        if (sd == 0).any():
            raise ValueError("Zero sample volatility: Sharpe undefined")
        out[b] = sample.mean(axis=0) / sd * np.sqrt(trading_days)
    return out
