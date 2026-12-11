# Task D v0.5 result

Status: **machine plan revised and closed; the two real isolated tiny tests were not run because E v0.8 binds the wrong cohort and target counts**.

## Machine-readable plan

- Frozen A 2-second manifest: SHA-256 `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`; 69,149 unique anchors, 564 recordings, 705,826 targets per model.
- Batch 1 is unchanged: eight complete recordings, 1,416 anchors, 15,772 targets, and a 5,005,726,208-byte scenario-file point estimate. Production approval is `false`; it was not launched.
- The post-first-batch recording order is unchanged. Ordinary batching appends each next complete recording and closes immediately when cumulative anchors first reach or exceed 3,500. The final non-empty tail closes at EOF. No recording is split or reordered.
- Recalculation yields 20 total batches: one first batch plus 19 ordinary batches. Ordinary batches contain 21–43 recordings and 2,689–3,826 anchors. The only ordinary batch below 3,500 is the 2,689-anchor final tail.
- Closure PASS: pairwise disjoint, exact union with A, 69,149/69,149 identities, zero missing/extra/duplicate excess, and 705,826 total targets.
- Comparator negative tests PASS: a deliberate deletion and a deliberate duplication are both detected.
- Machine-plan payload SHA-256: `9aace89c0bc4ccef062c008eee283ee937cf27c1dfcf3356ce99a2aaaec7381d`.

## C v1.2 execution-unit finding

C v1.2 is bound and its isolated contract tests are READY. Its `production_entry.py` still executes `convert_scenarios` in one sequential loop, while `thin_batch_control.py` records `effective_workers` but does not launch converters. The new batches expose many whole-recording worker units, but C v1.2 does not implement the 2/4-worker runner. This does not block single-process tiny testing; it blocks any later claim that a confirmed concurrency promotion took effect.

## Real tiny tests: fail-closed before server write

E v0.8's runner correctly makes one real `BaseDataset.__init__ -> load_data` call with both directories simultaneously, so it covers cross-directory `data_loaded.update` overwrite risk. Its execution controls also require worker 1, aligned list settings, distinct directory basenames, fresh cache roots, and exact post-load identities.

Its bound inputs are wrong for D's fixed cohorts:

- D's unchanged A-bound cohort is 7 + 35 targets for `isolated-tiny-01`, and 29 + 7 for `isolated-tiny-02`; all four include `ego`.
- E v0.8 selects four entirely different anchors; intersection with D's fixed identities is 0/4.
- E declares one target per selected anchor, `expected_targets_per_model=2`, and `max_data_num=[1,1]`. That would test 2 targets, not the required 42 and 36.

Both tests therefore remain `NOT_RUN_E_V0_8_TARGET_COUNT_TRUNCATION`. No SSH test work was started, no isolation path was created, and no H5 was created or deleted. E must bind D's fixed identities and exact A `eligible_vehicle_track_ids_json`, giving `[7,35]` and `[29,7]`, before D can run the authorized tests.

## Scope preserved

No production conversion, ledger write, HELD close, scheduler signal/stop, training, or H5 deletion occurred. The 765,952-byte failed-smoke residual remains charged. The first production batch remains unapproved.

Evidence: `outputs/MACHINE_PLAN.json`, `outputs/batch_index.csv`, `outputs/anchor_dispatch.csv.gz`, `outputs/closure_report.json`, `outputs/tiny_test_batches.json`, `outputs/e_v0_8_tiny_mismatch.json`, `outputs/REAL_TINY_TEST_STATUS.json`, and `tests/comparator_negative_test.json`.
