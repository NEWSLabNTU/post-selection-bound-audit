# Task E v0.3 — registered eight-step budget summary

Status: **budget candidate complete; s* not frozen**.

All eight A manifests are hash-verified and ready. Under the registered first-feasible rule, the first budget-feasible candidate is **2 seconds**. This is a candidate only; a fresh disk/ledger gate is still required before any launch.

## Budget table

| step | train anchors | train targets/model | AutoBot H5 body est. | Wayformer H5 body est. | sequential priced-component peak | historical residual | budget candidate | manifest |
|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|
| 2 s | 69,149 | 705,826 | 485.219 GB | 1072.208 GB | 1.978 TB | 6.452 TB | yes | ready |
| 4 s | 67,272 | 688,498 | 473.356 GB | 1045.993 GB | 1.952 TB | 6.479 TB | yes | ready |
| 6 s | 65,575 | 673,484 | 463.077 GB | 1023.280 GB | 1.930 TB | 6.501 TB | yes | ready |
| 8 s | 63,878 | 658,890 | 453.085 GB | 1001.201 GB | 1.907 TB | 6.523 TB | yes | ready |
| 10 s | 61,666 | 644,287 | 443.088 GB | 979.109 GB | 1.885 TB | 6.546 TB | yes | ready |
| 12 s | 59,358 | 630,267 | 433.490 GB | 957.900 GB | 1.864 TB | 6.567 TB | yes | ready |
| 16 s | 55,069 | 597,146 | 410.814 GB | 907.793 GB | 1.814 TB | 6.617 TB | yes | ready |
| 20 s | 50,515 | 556,890 | 383.254 GB | 846.892 GB | 1.753 TB | 6.678 TB | yes | ready |

## Interpretation

For the 2-second candidate, AutoBot H5 body is estimated at 485.219 GB and Wayformer at 1072.208 GB, including 2,915 development ego targets. These are point estimates, not hard upper bounds.

The shared train+development ScenarioNet layer is charged once at the registered §2.5 cap of 0.90 TB. In the demonstrated AutoBot-then-Wayformer order, the 2-second priced-component stages are 1.390 TB for AutoBot, then 1.978 TB for Wayformer while retaining the estimated AutoBot development H5. The lifecycle priced-component peak is 1.978 TB. The two full train H5 caches are never added together.

The model payload is summed from every final manifest's exact rank-quartile composition and target IDs. Only HDF5 metadata/allocation overhead and small retained auxiliaries are extrapolated from the native pilot. No arbitrary safety factor and no pilot maximum-as-bound are used.

The last available free-space evidence is a dated D package snapshot of 8,430,987,444,224 bytes, whose package was updated at 2026-10-23T16:49:00Z. Subtracting the 2-second priced-component peak leaves 6.452 TB on that historical snapshot, above the 4.00 TB floor. This is historical arithmetic, not a current verification. Future execution must re-read both `df` and live ledger reservations.

Budget feasibility, manifest readiness, and the future dynamic launch gate are separate columns. Checkpoints, optimizer/scheduler state, and development audit-cache scope beyond the native H5 body remain unpriced and must be added to the live stage ledger. The 2-second value must not be treated as frozen s* until the owning decision step accepts it.
