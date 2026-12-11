# Full-run budget trend

Snapshot UTC: `2026-10-23T01:41:42Z`. Published data are complete recordings only; current staging is separate.

| Layer | Done/full | Done input GB | Remaining input GB | Actual published GB | Pilot n | Frozen pilot ratio | Current layer ratio | Frozen-rate total GB | Current-rate sensitivity GB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| development_v2_full/boston | 0/18 | 0.00 | 5.09 | 0.00 | 1 | 1.1825 | — | 6.02 | — |
| development_v2_full/city_unverified | 0/13 | 0.00 | 30.23 | 0.00 | 1 | 0.4126 | — | 12.48 | — |
| development_v2_full/las_vegas | 0/71 | 0.00 | 195.09 | 0.00 | 1 | 0.8811 | — | 171.90 | — |
| development_v2_full/pittsburgh | 0/21 | 0.00 | 5.72 | 0.00 | 1 | 1.1529 | — | 6.59 | — |
| development_v2_full/singapore | 0/23 | 0.00 | 3.89 | 0.00 | 1 | 7.9042 | — | 30.77 | — |
| train_pool_v2/boston | 0/117 | 0.00 | 32.84 | 0.00 | 2 | 0.7941 | — | 26.08 | — |
| train_pool_v2/city_unverified | 7/33 | 17.90 | 24.05 | 11.42 | 2 | 1.4876 | 0.6384 | 47.21 | 26.78 |
| train_pool_v2/las_vegas | 95/161 | 234.68 | 179.82 | 129.45 | 2 | 1.0749 | 0.5516 | 322.74 | 228.63 |
| train_pool_v2/pittsburgh | 0/119 | 0.00 | 30.85 | 0.00 | 2 | 1.1768 | — | 36.30 | — |
| train_pool_v2/singapore | 0/134 | 0.00 | 24.39 | 0.00 | 2 | 2.1970 | — | 53.60 | — |

- Published: **102/710**, actual file bytes **140.87 GB**.
- Current staging allocated bytes: **0.95 GB** (excluded from published actuals and estimators).
- Updated frozen-algorithm total: **713.68 GB** = completed actual + remaining layer input × original pilot layer ratio.
- Current-layer-rate sensitivity total: **599.15 GB**; this is not a bound or confidence interval.
- Free disk: **8.431 TB**; 4 TB floor headroom **4.431 TB**.

The 900 GB stop risk is assessed against the frozen-algorithm update, not recording-count extrapolation. Layers with few or no completed recordings retain their original pilot rate; current-rate sensitivities are diagnostic only.
