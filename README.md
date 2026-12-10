# Portfolio Optimization & Risk Management

Independent empirical research project by Nurlan Humbatov, finance student at Azerbaijan State University of Economics (UNEC).

## Research focus

The original study examines multi-asset ETF portfolio construction, rolling historical backtesting, transaction costs, statistical inference, robustness and hypothetical investor risk preferences over 2015–2025. It compares equal weighting, a traditional 60/40 allocation, minimum variance, maximum Sharpe and a US equity benchmark.

This repository is a separate, public, restricted-scope release. It does not distribute historical market data or empirical result files. The complete research archive remains private.

## Materials

- **[Research executive summary](EXECUTIVE_SUMMARY.md)** — concise academic introduction and review guide.

- [Research overview — methodological companion](RESEARCH_OVERVIEW.md)

- [Methodology](documentation/METHODOLOGY.md)
- [Data availability and rights](documentation/DATA_AVAILABILITY.md)
- [Reproducibility and verification scope](documentation/REPRODUCIBILITY.md)
- [Selected research code](code/README.md)
- [Algorithm dependencies](requirements-code.txt)
- [Original research dependencies](requirements.txt)
- [Release checklist](RELEASE_CHECKLIST.md)

## Synthetic code validation

On 9 December 2026, the selected code passed all 11 synthetic unit tests in GitHub Actions (Python 3.12.16). These tests use generated inputs only and do not reproduce historical investment results. The first run failed during import because packaging was missing; the dependency was added and the corrected run passed. See [successful run](https://github.com/nurlan-finance/portfolio-optimization-research/actions/runs/48309609551).

Run locally with `python -m pip install -r requirements-code.txt` followed by `python -m unittest discover -s tests -v`.

## Research status

The historical project was developed with extensive AI assistance for coding, debugging, methodological review and writing. I executed the original notebook in Google Colab and participated in reviewing results and resolving implementation issues. Internal computational verification is not external audit or peer review.

The selected code in this release is not the full historical reproduction notebook. Exact reproduction requires authorized access to the original frozen archive. No investment recommendations or future performance guarantees are provided.

## Publication

Public restricted-scope repository, December 2026. Scoped licensing has been authorized by the author. Full empirical materials remain excluded pending data-rights review. No DOI has been assigned.

## Licensing

Selected original code and tests: MIT. Original author-controlled methodological prose: CC BY 4.0. See the [licensing scope](LICENSE.md) for exclusions and attribution. Third-party materials are not relicensed.
