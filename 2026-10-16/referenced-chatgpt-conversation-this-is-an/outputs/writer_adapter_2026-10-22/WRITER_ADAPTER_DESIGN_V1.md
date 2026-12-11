# Recording-scoped bounded writer adapter v1

Date: 2026-10-22 (Asia/Shanghai)

Normative parent: `TRAINING_STRIDE_AND_BUDGET_ERRATUM_V1_FROZEN_2026-10-22.md`, SHA256 `138a626edde77f2e6b03b4142a4855f3bc0d0f9b933e533defe25640e98b44af`.

## Purpose and boundary

This adapter replaces the unbounded append behavior found in the inspected upstream writers. It does not open nuPlan DBs, select anchors, alter model records, run a conversion, or authorize a pilot. Upstream code must hand the adapter an already materialized ScenarioNet object or UniTraj target record.

## Frozen publication layout

Each writer has a dedicated root containing `.staging/`, `published/`, `budget_state.json`, and `.budget.lock`. A recording is the sole publication unit:

1. Reserve the complete frozen recording cap under an exclusive ledger lock.
2. Build each artifact completely in memory.
3. Before opening an output file, enforce its frozen file-length cap, the recording cap, global fixed budget, allocation-rounding allowance, 4 TB reserve, non-writer remaining peak, and remaining writer budget.
4. Write to that recording's private staging directory, flush and fsync, then verify length, allocation, SHA256, and byte attribution.
5. Write and fsync the immutable recording manifest last.
6. Publish the whole directory by same-filesystem no-clobber atomic rename. On Linux this requires `renameat2(RENAME_NOREPLACE)`; absence is a hard stop.

Only one recording transaction may be active in a writer root. This deliberately exchanges throughput for a proof that two concurrent reservations cannot oversubscribe the budget.

## Enforced upper bounds

The mechanism is `WRITER_HARD_LIMIT`, not a pilot-derived bound. The whole serialized object is available in memory before any payload file is created. HDF5 uses the core driver with `backing_store=False`; `flush()` and `get_file_image()` finalize the complete file image in memory. The image is rejected before disk I/O if it exceeds the frozen shard cap. Close cannot append to the disk artifact because the HDF5 handle is never backed by a disk file.

The recording cap includes all payloads, per-recording index, manifest payload, and final manifest. Artifact limits are charged at their entire frozen upper bound before writing. Actual post-write overflow is an implementation mismatch, not the primary guard.

## Cost accounting

Every artifact records exact file bytes, allocated bytes, SHA256, hard limit, allocation upper bound, logical billing units, and physical-byte attribution. Attribution must be non-negative and sum exactly to the physical file length.

- ScenarioNet: scenario pickle container base, scenario payload/metadata, summary base/entries, mapping base/entries.
- HDF5: container base and target/metadata remainder; logical target count, payload bytes, string bytes, and artifact count are retained.
- Index: base and entries.

These are observed artifact ledgers. Gate F does not claim that physical bytes are proportional to one count. Gate S/H must estimate every frozen component within the same `(research_split, city)` layer, with no cross-layer fallback.

## Compatibility layer

ScenarioNet recordings retain `dataset_summary.pkl` and `dataset_mapping.pkl` inside each published recording. UniTraj recordings retain `file_list.pkl`; each entry contains the original metadata plus final `h5_path` and group. A read-only merger verifies manifests, rejects duplicate IDs and path escapes, and merges the per-recording indices in memory. No mutable global index crosses the recording publication boundary.

Inspected upstream versions:

- UniTraj commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`.
- ScenarioNet commit `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`.

## Configuration status

`FROZEN_ADAPTER_CONFIG_TEMPLATE.json` contains the already frozen scientific budgets and proposed safety caps. It intentionally retains `REQUIRED_EXACT_STAGE_LEDGER_VALUE` for the non-writer remaining peak. This is not a runnable frozen config. The value must be mechanically obtained from the current stage peak ledger and frozen before Gate F can pass.

The file/shard/recording caps are safety ceilings, not estimates of expected size. If a legitimate artifact exceeds one, execution stops and a new protocol/config version is required; the cap cannot be enlarged during a run.

## Fail-closed conditions

Budget or free-space failure, changed frozen limits, duplicate recording/target/scenario, unsafe path, unsupported atomic rename, missing/rogue publication, hash mismatch, attribution mismatch, HDF5 image overflow, or any post-write upper-bound violation stops the affected operation without publication. Partial staging evidence is retained; nothing is automatically deleted.
