# Gate F adapter audit — 2026-10-22

## Verdict

**NOT PASSED; `SERVER_FILESYSTEM_VALIDATION_PENDING` and `STAGE_LEDGER_VALUE_PENDING`. Pilot remains prohibited.**

The adapter design and local implementation audit pass. This is not yet a formal Gate F pass because the exact non-writer remaining peak has not been inserted into a frozen runnable config, and the Linux `/mnt/disk1` atomic-rename/allocation semantics have not been exercised. The SSH attempt reached the server but non-interactive authentication returned `Permission denied (publickey,password)`; no server file, process, dataset, or GPU was accessed or modified.

## Evidence reviewed

- Frozen parent protocol SHA256: `138a626edde77f2e6b03b4142a4855f3bc0d0f9b933e533defe25640e98b44af`.
- UniTraj commit: `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`.
- ScenarioNet commit: `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`.
- UniTraj `base_dataset.py`: `baddda02d5e6082d139b5b40b1a9fd67a9dc01f61f828febfcfc84c1e4c69b24`.
- UniTraj `common_utils.py`: `e0d7e2968f6d25d1f50e20644ce398bbbbf73de566d7f7139f598dd7d7bc4bdb`.
- ScenarioNet `builder/utils.py`: `b87ce58035e7a2cda2cb24518b31e95896753b062a4df8e37821df28a17142e9`.

The upstream UniTraj writer opens worker HDF5 files directly and creates groups/datasets before final file size is known; its global `file_list.pkl` is written after worker results are merged. ScenarioNet utilities also assume dataset-level summary/mapping. Neither original path provides the frozen protocol's recording-scoped hard limit and atomic publication guarantee. The adapter therefore wraps serialization/publication rather than treating the original writers as compliant.

## Gate F findings

1. **Atomic unit:** fixed to a complete recording. Every shard belongs to exactly one recording. No cross-recording HDF5 or mutable global index is permitted.
2. **Upper-bound mechanism:** `WRITER_HARD_LIMIT`. Pickle and HDF5 bytes are fully materialized before output creation. HDF5 metadata is flushed in an in-memory core-driver file image.
3. **Write-before-check risk:** removed for payload files. The adapter checks artifact cap, recording cap, global budget and space requirement before opening each file. The final manifest has its own reserved bound and preflight.
4. **Budget concurrency:** publication is intentionally serial per writer root. The complete recording cap is reserved under lock before staging begins.
5. **Real-time disk separation:** free-space checks enforce 4 TB reserve plus non-writer remaining peak plus the entire unspent writer budget. Failure is `SPACE_PAUSE`; it cannot change stride or samples.
6. **Cost structure:** fixed/container/index bytes and variable payload are separate attributed components; target/anchor/logical payload counts remain explicit. There is no `max(count,1)` or cross-layer fallback.
7. **Zero-sample behavior:** ScenarioNet writes empty summary/mapping; UniTraj writes an empty per-recording index and no HDF5 shard. Their fixed costs remain visible.
8. **Recovery:** incomplete staging is never published or counted as complete. Existing destinations are never overwritten. No automatic cleanup is implemented.

## Tests

Local CPU suite: 19 run, 18 passed, 0 failed, 1 skipped. The skipped test requires creating a symlink and must be repeated on Linux. Test details are in `SYNTHETIC_TEST_RESULTS.json`.

## Mandatory remaining checks

These checks are narrow and do not open a DB or run a pilot:

1. Recover SSH access and first record the mandatory GPU/process/uptime/vmstat/disk baseline.
2. Mechanically compute and freeze `nonwriter_remaining_peak_bytes`; replace the template placeholder and hash the final config. No estimated or ad hoc value is acceptable.
3. In a new task-owned scratch directory on `/mnt/disk1`, run synthetic CPU-only tests for `renameat2(RENAME_NOREPLACE)`, same-device staging/publication, `st_blocks` allocation, allocation quantum, fsync, no-clobber, symlink rejection, forced HDF5 overflow, and flush/close readability.
4. Verify the server's installed h5py/HDF5 behavior and read-only loader compatibility using synthetic records only.
5. Recompute all adapter/config/test hashes and issue a new Gate F verdict.

Only a PASS on all five permits a separate request for pilot authorization. This report itself does not authorize pilot, conversion, DB access, GPU work, or training.
