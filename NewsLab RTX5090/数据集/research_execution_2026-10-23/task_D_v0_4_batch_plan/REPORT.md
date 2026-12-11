# Task D v0.4 result

Status: **machine plan complete; real isolated tiny tests not run because the required new C/E interfaces are not yet published**.

## Useful results

- The frozen A 2-second manifest was verified at SHA-256 `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`: 69,149 unique anchors, 564 recordings, and 705,826 targets per model.
- City resolution is complete without treating an archive as a city. `split_registration_v2` supplied 531 rows. The 33 rows registered as `未认证` were resolved by a read-only `SELECT DISTINCT location FROM log` across 351 SQLite shards after the required `nvidia-smi` check. The final recording counts are Boston 125, Las Vegas 176, Pittsburgh 127, Singapore 136.
- The fixed plan contains 557 batches. Batch 1 contains eight complete recordings—one maximum-target extreme and one fixed-hash ordinary recording per city—covering 1,416 anchors and 15,772 targets. Its Task E point estimate for scenario-file bytes is 5,005,726,208. It was not launched.
- Remaining recordings are ordered deterministically by the exact dispatched-anchor/city-total ratio, then city UTF-8 bytes, then recording ID UTF-8 bytes. Recordings are never split.
- Pairwise disjointness and exact union with A are PASS: 69,149/69,149 identities, zero missing, zero extra, zero duplicate excess.
- Task E's fixed quartile definition was reproduced exactly: Q1/Q2/Q3/Q4 = 17,287/17,287/17,287/17,288. The full scenario-file point estimate reproduces 243,006,935,552 bytes. No partial data were used to redefine strata.
- The comparison tool's negative self-test is PASS: an intentionally removed identity produced `missing_rows=1`; an intentionally duplicated identity produced `observed_duplicate_excess_rows=1` and `extra_rows=1`.

## Execution controls encoded in the plan

Initial conversion concurrency is 1, maximum 4, and internal threads are 1. A concurrency increase is allowed only at a batch boundary and only after explicit confirmation by the main conversation. Without confirmation, the current level continues and does not block the flow.

The first production batch requires separate approval and is machine-recorded as `approval=false`. After a separately accepted first batch, only the already fixed later batches may continue under fail-closed gates. First-batch actual cost is separate stress evidence and is never folded into ordinary-stratum means; unobserved ordinary strata retain Task E v0.6 estimates.

The retained 765,952-byte failed-smoke residual remains charged. This package neither closes it nor changes the production ledger or scheduler.

## Real tiny tests

Two disjoint two-anchor cohorts are fixed in `outputs/tiny_test_batches.json` (42 and 36 expected targets per model). They were not run. The currently published C handoff is still v1.0 and does not expose the new training-batch/idempotency contract; the E handoff is v0.8 and does not expose the new real two-model `load_data` target-triplet checker. Consequently no isolated SQLite, endpoint, cache, work, tmp, or H5 path was created on the server.

When both new handoffs are READY, the authorized next action is exactly two isolated real tiny batches using fresh paths under the planned isolated root. Production ledger access remains forbidden.

## Key evidence

- `outputs/MACHINE_PLAN.json`
- `outputs/batch_index.csv`
- `outputs/anchor_dispatch.csv.gz`
- `outputs/first_batch_anchors.csv.gz`
- `outputs/closure_report.json`
- `tests/full_dispatch_compare.json`
- `tests/comparator_negative_test.json`
- `outputs/REAL_TINY_TEST_STATUS.json`
- `evidence/SERVER_CITY_METADATA_READ.json`
