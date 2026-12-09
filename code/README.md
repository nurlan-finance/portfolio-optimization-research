# Selected research code

This folder contains extracted algorithm examples from the private research notebook, adapted to accept caller-provided data. No historical market data or result series are included. These extracts are not the original notebook and have not undergone the full historical reproduction test.

Use authorized inputs only. The examples illustrate covariance estimation, constrained optimization, proportional transaction cost accounting and paired circular block resampling. They do not implement the complete research workflow.

## Testing

On 9 December 2026, the selected code passed all 11 synthetic unit tests in GitHub Actions (Python 3.12.16). These tests use generated inputs only and do not reproduce historical investment results. The first run failed during import because packaging was missing; the dependency was added and the corrected run passed. See [successful run](https://github.com/nurlan-finance/portfolio-optimization-research/actions/runs/48309609551).

From the repository root:

```bash
python -m pip install -r requirements-code.txt
python -m unittest discover -s tests -v
```
