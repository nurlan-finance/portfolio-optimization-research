"""Synthetic tests only: no vendor data or historical results."""
import importlib.util
from pathlib import Path
import unittest

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location(
    "portfolio_methods", Path(__file__).resolve().parents[1] / "code" / "portfolio_methods.py"
)
methods = importlib.util.module_from_spec(spec)
spec.loader.exec_module(methods)


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(42)
        self.returns = pd.DataFrame(
            rng.normal(0.001, 0.008, (500, 8)), columns=list("ABCDEFGH")
        )
        self.rf = pd.Series(0.00005, index=self.returns.index)

    def test_optimization_feasibility(self):
        weights = methods.optimize_portfolios(self.returns, self.rf)
        self.assertEqual(weights.shape, (8, 2))
        np.testing.assert_allclose(weights.sum(), 1)
        self.assertTrue((weights >= 0).all().all())
        self.assertTrue((weights <= 0.300001).all().all())

    def test_infeasible_cap(self):
        with self.assertRaises(ValueError):
            methods.optimize_portfolios(self.returns, self.rf, max_weight=0.1)

    def test_misaligned_rates(self):
        with self.assertRaises(ValueError):
            methods.optimize_portfolios(self.returns, self.rf.iloc[1:])

    def test_zero_fee(self):
        holdings, fee, traded = methods.rebalance([60, 40], [0.5, 0.5], 0)
        np.testing.assert_allclose(holdings, [50, 50])
        self.assertEqual(fee, 0)
        self.assertAlmostEqual(traded, 20)

    def test_cost_and_self_financing(self):
        holdings, fee, traded = methods.rebalance([60, 40], [0.25, 0.75], 0.001)
        self.assertAlmostEqual(holdings.sum() + fee, 100)
        self.assertAlmostEqual(fee, 0.001 * traded)
        np.testing.assert_allclose(holdings / holdings.sum(), [0.25, 0.75])
        self.assertGreater(fee, 0)

    def test_no_trade(self):
        holdings, fee, traded = methods.rebalance([50, 50], [0.5, 0.5])
        np.testing.assert_allclose(holdings, [50, 50])
        self.assertEqual(fee, 0)
        self.assertEqual(traded, 0)

    def test_invalid_weights(self):
        with self.assertRaises(ValueError):
            methods.rebalance([60, 40], [0.4, 0.4])

    def test_bootstrap_reproducibility(self):
        x = self.returns.iloc[:, :3].to_numpy()
        a = methods.circular_bootstrap_sharpe(x, n_bootstraps=100)
        b = methods.circular_bootstrap_sharpe(x, n_bootstraps=100)
        self.assertEqual(a.shape, (100, 3))
        self.assertTrue(np.isfinite(a).all())
        np.testing.assert_array_equal(a, b)

    def test_common_indices(self):
        x = self.returns.iloc[:, 0].to_numpy()
        a = methods.circular_bootstrap_sharpe(np.column_stack([x, x]), n_bootstraps=100)
        np.testing.assert_allclose(a[:, 0], a[:, 1])

    def test_constant_series(self):
        with self.assertRaises(ValueError):
            methods.circular_bootstrap_sharpe(np.ones((100, 2)), n_bootstraps=10)

    def test_invalid_bootstrap_parameters(self):
        with self.assertRaises(ValueError):
            methods.circular_bootstrap_sharpe(self.returns, block_length=0)


if __name__ == "__main__":
    unittest.main()
