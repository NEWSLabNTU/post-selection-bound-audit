# K pre-tools B1-B4 blocking-fix round 1 report

Date: 2026-11-02 (Asia/Shanghai)  
Contract: `SF-OBS-BOUNDARY-20261026-v1`  
Scope: local-only repair of the four blocking findings in `CLAUDE_CROSS_MODEL_REVIEW_RESPONSE.md`

## Outcome

All four reported blocking defects have new-version fixes and final local evidence is `PASS`. Real K remains locked and was not run. This report is a handoff to Claude, not a claim that Claude has accepted the repair.

The supplied Claude response SHA-256 was independently confirmed as:

`4ffe691dea1c90d1ccf5e9267d0262c37419f65f21477929089fa76b8d5b7d63`

Reported reviewer identity: Claude Opus 5.5 (`claude-opus-5-5`), Anthropic, cross-family; session explicitly reported as not fresh; verdict `BLOCK` with B1-B4.

## Repair mapping

### B1 — real timeline LF and frozen-A selection

- New bridge: `formal_k_filter_bridge_v4.py`.
- Timeline bytes must equal compact canonical JSON plus exactly one trailing LF.
- New K entry versions `formal_k_boundary_v6.py` and `formal_k_run_v6.py` bind the v4 bridge.
- The approved local positive test authenticates the frozen run03 role record and `parents.csv`, selects exactly the 45 frozen-A parents, and calls only `prepare_binding` on the four fixed timeline files.
- It asserts per-file selected counts `[12, 10, 10, 13]` and 444 skipped non-A records. It emits no timeline body and no parent identity.
- No filter stream, K selection, K freeze, or K output is run.

The two frozen role controls were read only to obtain and authenticate the already-frozen A identities required by this test. Their SHA-256 values are recorded in Attempt 2; no role control was modified.

### B2 — exclusion canonical bytes

- New counter: `formal_exclusion_reason_counts_v2.py`.
- Per-parent exclusion inputs must use `formal_data_boundary_v3.canonical`, i.e. compact canonical JSON with exactly one trailing LF.
- `blocking_fix_fixture_builder_v1.py` imports and calls that real canonical function for the synthetic exclusion fixtures.
- No real exclusion file was opened. A-role specifications continue to fail closed.

### B3 — nonempty per-parent anchor evidence

- New comparator: `formal_anchor_rule_compare_v2.py`.
- Every declared parent must have at least one row in both LIDAR_PROXY and FULL_TIME_RULE inventories; otherwise the real CLI exits 2.
- Successful reports contain sorted `parent_row_counts` with both row counts for every parent.
- `formal_k_boundary_v6.py` independently requires the exact frozen D0/V0 parent-key set, strictly positive counts, and totals matching the report.
- Real-entry fault injection covers two-sided zero rows and a parent missing on one side.

### B4 — missing-pose scope completeness

- `formal_k_boundary_v6.py` requires the missing-pose scope to contain at least every D0 and A parent listed in the request's `data_artifacts`.
- It retains the prior frozen-role, positive shard-count, report/scope identity, and zero-finding checks.

## Dynamic real-gate coverage

`test_formal_k_gate_v6.py` creates policy and mutable controls only in a temporary directory, then calls the real `read_k_controls` and `k_gate`. The exact pinned K interpretation decision is copied read-only into that temporary control set because the real gate authenticates its fixed SHA; the real decision is not modified.

Covered cases:

1. positive gate;
2. nonzero missing-pose finding;
3. incomplete missing-pose scope;
4. zero-row anchor comparison;
5. missing parent row count;
6. reported differences without a user continue decision;
7. A input containing a non-A parent;
8. D0 input containing a non-D0 parent.

The positive case passes and all seven negative cases fail closed. `production_run`, `selection_worker`, K mathematics, and output writing are not invoked.

## Final test evidence

Final evidence: `BLOCKING_FIX_ROUND1_TEST_ATTEMPT2/summary.json`  
SHA-256: `d8d12d113a8990b46e4c8b5b0197359e43df70aafbcf5991524b8fe0b752b3ca`

- positive shell: exit 0, empty stderr;
- fault-injection shell: exit 0, empty stderr;
- real policy SHA before/after: identical;
- server connection: false;
- DB/map/mini/array/real exclusion read: false;
- GPU/K/A4/training: false.

Attempt 1 is retained but superseded for final-code evidence. A fresh same-family reviewer found that its B1 test treated every timeline parent as A. That test-only defect was repaired before Attempt 2. Earlier harness/startup failures are retained in `BLOCKING_FIX_TEST_FAILURE_NOTE_20261102.md`.

## Review state

Fresh same-family review: `PASS`, zero remaining B1-B4 blocking and zero new repair-caused non-blocking findings. Reviewer `/root/k_b1_b4_fix_review`, OpenAI GPT-6/Codex family; fresh initial context, same review session used for the B1 follow-up; same-family provisional only. It inspected source and evidence hashes but did not rerun tests.

Claude cross-family re-review: pending. If Claude returns `BLOCK` again, work stops for user direction under the three-tier rule.

## Explicit exclusions

- The original non-blocking list was not implemented or expanded.
- `formal_batch_source_guard_v1.py` was not changed, deployed, invoked, or included in the repaired execution chain. Its original SHA remains `e52b2d282b0217d3b54e7193043d002b3edacadd711b4d99b89788cabb67a603`. It is retired from this line; the mainline `validate_scaleout_batch_static_v1.py` remains the sole batch checker. No mainline batch artifact was read here.
- All prior reviewed v1/v3/v5 files and the original `MANIFEST.md` retain their previous SHA values.
- No server was contacted; no DB, map, mini, numeric array, or real exclusion file was read; no GPU was used.
- The real `execution_policy.json`, tracker, `AMENDMENT_REQUEST.md`, contract, preregistration, and `SCALEOUT_BATCHES_20261031` were not modified.
