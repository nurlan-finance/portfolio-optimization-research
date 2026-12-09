# Reproducibility and verification scope

The original private notebook was executed in Google Colab on 1 December 2026 according to the project's recorded verification results. The internal audit recorded 30 baseline numerical checks, 48 alternative optimization checks and 473 sensitivity replay checks, totaling 551 successful checks. A separate comparison recorded 83/83 CSV checks passing under documented normalization and numerical tolerances (relative and absolute 1e-5).

Days 1–3 were recalculated from frozen inputs; Day 4 reused archived baseline outputs after comparison. Sensitivity replay used saved weights rather than independently re-optimizing every alternative. These are internal checks with AI assistance, not independent external audit or academic peer review.

The restricted release candidate does not include the reference archive or full notebook. The selected code is adapted from the original algorithms and is not covered by the original 551/83 validation counts. The original dependency list is retained for reference; it does not establish environment parity.

Exact reproduction and inspection of empirical outputs remain limited by authorized input access. See [data availability](DATA_AVAILABILITY.md).

## Restricted release code validation

On 9 December 2026, the selected code passed all 11 synthetic unit tests in GitHub Actions (Python 3.12.16). These tests use generated inputs only and do not reproduce historical investment results. The first run failed during import because packaging was missing; the dependency was added and the corrected run passed. See [successful run](https://github.com/nurlan-finance/portfolio-optimization-research/actions/runs/48309609551).
