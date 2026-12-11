# Anchor inventory preparation report

Date: 2026-11-02 (Asia/Shanghai)  
Contract: `SF-OBS-BOUNDARY-20261026-v1`  
Consumer: `formal_anchor_rule_compare_v2.py`

## Outcome

The design was written before implementation. The non-decision, local-only preparation layer is implemented and its final synthetic evidence is `PASS`. It can certify complete fixed-timeline grids and assemble already-normalized metadata into both `LIDAR_PROXY` and `FULL_TIME_RULE` comparator inventories.

It cannot generate the real D0/V0 inventories. The server-array, real-exclusion, and missing actual-anchor source questions remain explicit user decisions. No reader or adapter for those sources was implemented.

## Claude B1-B4 result archived

The supplied response `CLAUDE_CROSS_MODEL_REREVIEW_RESPONSE_B1_B4_ROUND1.md` was independently verified at SHA-256:

`8c68afb204c64c46557587618bd10969bed908a73c3bff6913332589e9586eea`

Reported reviewer: Claude Opus 5.5, Anthropic, Claude family, cross-family relative to the Codex author, session not fresh. Verdict: `PASS`; B1-B4 closed; blocking 0. The local archive record is `CLAUDE_B1_B4_PASS_ARCHIVE_20261102.md`.

### Attempt 2 policy SHA clarification

`BLOCKING_FIX_ROUND1_TEST_ATTEMPT2/summary.json` recorded
`af7c5c7c3f806d0fd7e844a0655d9ef94261d3d0cad9156397ab3dff00aff175`
before and after its 2026-11-02 15:10 test window. The capture code identifies the file exactly as:

`D:\Codex\Skillformer\aris-handoff\config\execution_policy.json`

Thus `af7c5c7c…` was the real policy file at that earlier bounded window, not a WSL copy or a second policy. The parallel mainline later updated the same path at 17:59. Its current verified SHA is:

`e6c2f256e06bf7f33c66f5830a9bfbceaa89e6cf2ad90f844bc5efeb28bfa1f3`

No historical `af7c…` policy bytes were archived; Attempt 2 proves only unchanged bytes across its own window. The inventory tests also record the current `e6c2…` value unchanged before and after.

## Design conclusion

### LIDAR_PROXY

The fixed timeline files can prove, per frozen D0/V0 parent, the complete ordered 5-second grid and the lidar-only eligibility/reason digest. They do not contain the selected actual lidar timestamp for every grid.

Successful full-rule records can supply actual anchor timestamps, but full-rule exclusions currently do not. Therefore actual anchor timestamps for full-rule-excluded grids require one explicit choice before any real adapter is written:

1. approve bounded metadata-only reconstruction from registered lidar timestamps;
2. change/re-run extraction so exclusions carry selected anchor timestamps; or
3. explicitly accept a null convention for those excluded grids.

### FULL_TIME_RULE

A real complete inventory requires a separately approved, hash-bound read of:

- `inputs_manifest.json`;
- only `record_id.npy` and `anchor_timestamp_us.npy` for successful rows;
- every per-parent D0/V0 exclusion JSON for failed rows.

Targets, features, maps, agents, poses, and target coordinates are not needed by the proposed adapter. None of the required server files, arrays, or real exclusions was read in this task.

### Completeness proof

For each declared parent, the certificate preflights record, segment, cross-role identity, and derived grid counts before invoking the pinned reviewed timeline validator. It recomputes the grid and lidar decision hashes. The assembler then requires exactly one normalized row for every certified grid—no missing, extra, or duplicate row—and requires the `LIDAR_PROXY` decision digest to equal the certificate. The resulting rows use the exact v2 comparator schema and deterministic ordering.

This proves completeness relative to the fixed timeline only. It does not authenticate or authorize future real source files.

## New implementation

- `formal_anchor_timeline_certificate_v1.py`: read-only certificate entry; emits counts and hashes, not timeline bodies or anchor lists.
- `formal_anchor_inventory_assemble_v1.py`: read-only normalized-metadata assembler; rejects array suffixes, literal exclusion paths, incompatible schemas, and provenance flags claiming server/array/exclusion reads.
- two shell action wrappers: SHA-check the bounded spec before deriving the hard wall-time cap from `limits.max_seconds`; retain compiled CPU/memory ceilings; failures are nonzero.
- `anchor_inventory_synthetic_fixture_v1.py`: produces timeline bytes through the real `formal_data_boundary_v3.canonical` function with exactly one LF.
- positive and fault-injection suites: run the actual certificate, assembler, and existing comparator shell/CLI entries.

The positive path creates two parents with six rows in each inventory and one deliberate comparator difference. Fault injection covers missing LF, missing parent, cross-role parent reuse, preflight grid overflow, hard deadline termination, missing grid, altered proxy decision, forbidden array path, and oversized certificate count-before-allocation.

## Test evidence

Final evidence: `ANCHOR_INVENTORY_LOCAL_TEST_ATTEMPT7/summary.json`  
SHA-256: `5375e1faa619fc6cf6ef8c6182cfd1ad40580ad87254a711e6d90a5719562d0a`

- positive suite: exit 0, empty stderr;
- fault-injection suite: exit 0, empty stderr;
- deadline fault: actual action entry exits 124, completes within three seconds, and emits no success stdout;
- real policy before/after: identical `e6c2f256…fa1f3`;
- real inventories generated: false;
- real timeline/server/DB/map/mini/array/real-exclusion reads: false;
- GPU/K/A4/training: false.

Evidence history is preserved. Attempt 2 failed because a new deadline parameter was not passed into the assembler certificate-index function. Attempt 4 failed because the synthetic deadline fixture accidentally exceeded the cumulative preflight grid limit before reaching the deadline check. Both defects were repaired. Attempts 1, 3, 5, and 6 are superseded intermediate passes; Attempt 7 is the only final-code evidence.

## Review state

Fresh same-family review began in a new native Codex context and continued in the same session for repair checks. Its initial `BLOCK` identified count-after-expansion, late-only deadline enforcement, and cross-role parent collapse. Those were repaired in the not-yet-delivered v1 files. Final verdict: `PASS`, blocking 0. The exact serving model was unavailable; provider/family was OpenAI GPT-6/Codex. This remains same-family provisional.

Recorded non-blocking findings, not promoted into this repair round:

1. the certificate wrapper exports `PYTHONPATH` and does not run the main certificate process with Python isolated mode;
2. the capture summary omits the existing comparator and comparator-wrapper hashes; this delivery manifest binds them separately.

Claude cross-family review of this inventory-preparation delivery is pending.

## User decisions still required

Before any real inventory adapter or real inventory generation:

1. approve or reject reading the server `inputs_manifest.json` and the two identity arrays;
2. approve or reject reading all D0/V0 per-parent exclusion files;
3. choose the actual-anchor treatment for full-rule-excluded grids;
4. approve exact server paths, SHAs, parent scope, byte/row/time limits, and output destination.

## Boundary statement

No server was contacted; no DB, map, mini, array, or real exclusion file was read; no GPU was used. No real timeline was read in this task. K, A4, filtering on real data, and training were not run. The real execution policy, tracker, amendment request, contract, preregistration, K rules, and previously reviewed tool versions were not modified. No policy entry was initialized, no gate was relaxed, and no automatic retry or cleanup was added.
