# Research execution delivery index — 2026-10-23

Root: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23`

Status: **CURRENT / PARTIAL RESULTS CLEARLY MARKED**. This index is based only on files verified to exist locally. It does not modify frozen material or claim that ongoing GPU collection or the same-anchor comparison has completed.

## 1. Anchor-81 engineering trial

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\server_audits\anchor_81_trial`

Verified state: the bounded trial published 30/30 items with zero failures. These are 15 overlap plus 15 stress trial items. The subsequent fixed 15-overlap comparison completed and **did not pass equivalence**.

Under the approved multi-target AutoBot configuration (`only_train_on_ego=false`), comparison was blocked before numerical comparison because the anchor scenes lack both `tracks_to_predict` and `object_summary`; real UniTraj preprocessing raised `KeyError: object_summary`. Nothing was synthesized. In the separately declared ego-only diagnostic, history trajectories and their masks were equal in 15/15 cases, but future trajectories were equal within `atol=1e-5` in 0/15 and map polylines in only 1/15. Thus the anchor-centered scenes cannot silently replace the old scenes as fully equivalent records. Raw agent sets differed in every case, but that fact alone does not prove that the final selected/padded model input differs—the diagnostic selected history tensor was identical in all 15 cases. The future/map differences remain to be attributed, and formal multi-target compatibility remains blocked.

Trial-category coverage: 15/30 are missing-goal stress selections; 18/30 carry the DB first/last diagnostic label (`edge_scene`). Empty-route and route-`None` candidates were absent (0) and remain untested.

Key files:

- `ANCHOR_81_TRIAL_COMPLETION_REPORT_2026-10-23.md` — execution summary.
- `ANCHOR_81_TRIAL_FULL_RESULT.json` — 30-item result (`published=30`, `failed=0`).
- `ANCHOR_81_TIME_AUDIT.json` — sequence/time audit.
- `ANCHOR_81_TRIAL_MANIFEST_V0_1.json` — frozen engineering trial identities.
- `ANCHOR_81_TRIAL_SMOKE_V1_FAILURE.json` through `V4_FAILURE.json`, and `V5_RESULT.json` — retained failure/fix history.
- `ANCHOR_81_AND_H5_EXECUTION_ADDENDUM_2026-10-23.md` — combined execution addendum.
- `SHA256SUMS.txt` — directory evidence checksum list.
- `overlap_comparison_v0_1/UNITRAJ_OVERLAP_COMPARISON_REPORT_2026-10-23.md` — authoritative non-equivalence result and interpretation limits.
- `overlap_comparison_v0_1/UNITRAJ_OVERLAP_COMPARISON_EGO_ONLY.json` — 15-case diagnostic details.
- `overlap_comparison_v0_1/OVERLAP_OLD_FRAME_INDEX.json`, comparison scripts, and `SHA256SUMS.txt` — fixed old-frame identities and reproducibility evidence.

Status: the comparison is complete but not passing. Pending work is causal attribution of future/map differences and a valid formal multi-target path; it is not permission to change the registered data definition.

## 2. Native UniTraj HDF5 CPU baseline

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\native_h5_baseline`

Verified state from local execution evidence:

- 96 source scenarios processed into 1,334 native target samples.
- Fixed timed-read manifest contains 1,024 samples.
- Three native HDF5 files; cache tree logical size 914,648,715 bytes and allocated size 914,673,664 bytes (about 914.65 MB decimal).
- Advisory-cold runs: 136.71, 129.43, and 142.51 samples/s.
- Repeat runs: 496.62, 503.78, and 496.95 samples/s.

This is a CPU-only, small-scale, concentrated-file native-layout baseline. `POSIX_FADV_DONTNEED` is advisory, so “cold” is not proven. These rates are not a GPU benchmark and must not be converted directly into a model-training duration.

Key files:

- `ANCHOR_81_AND_H5_EXECUTION_ADDENDUM_2026-10-23.md` — combined supplemental report.
- `execution_results/reports/writer_complete.json` — writer counts, HDF5 layout and sizes.
- `execution_results/reports/benchmark_complete.json` — three read pairs.
- `execution_results/reports/reads/pair_01_cold_request.json`
- `execution_results/reports/reads/pair_01_repeat.json`
- `execution_results/reports/reads/pair_02_cold_request.json`
- `execution_results/reports/reads/pair_02_repeat.json`
- `execution_results/reports/reads/pair_03_cold_request.json`
- `execution_results/reports/reads/pair_03_repeat.json`
- `execution_results/manifests/fixed_read_manifest.json`
- `execution_results/manifests/resolved_source_manifest.json`
- `native_h5_baseline.py` and `native_h5_baseline_executed_namespace_loader.py` — reviewed harness and executed namespace-loader variant.
- `autobot_native_config.json`, `engineering_input_manifest.json`, `EXECUTION_PLAN.md`.
- `SHA256SUMS_EXECUTION.txt` — execution evidence checksums.

## 3. Future16 donor reuse audit

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\donor_audit`

Verified state: **HOLD**. The local call path supports that labels are not directly passed into the donor observation, but the complete donor training/validation/tuning/checkpoint-selection identities are unavailable. Confirmation overlap therefore cannot be excluded.

Files:

- `FUTURE16_DONOR_REUSE_AUDIT_2026-10-23.md`
- `FUTURE16_DONOR_REUSE_AUDIT_SHA256SUMS_2026-10-23.txt`

## 4. Bounded local archive and revision history

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\archive_snapshot_2026-10-23`

Primary navigation and controls:

- `ARCHIVE_INDEX_V2.md` — latest archive index, including authoritative log links.
- `ARCHIVE_SUPPLEMENT_MANIFEST.json` — rev3/rev4/rev4_final2 revision-history manifest.
- `ARCHIVE_SUPPLEMENT_SHA256.txt` — 138 revision-history file checksums.
- `ARCHIVE_SUPPLEMENT_CONTROL_SHA256.txt` — hashes for V2 index/manifest/list.
- `ARCHIVE_INDEX.md`, `ARCHIVE_MANIFEST.json`, `ARCHIVED_FILES_SHA256.txt`, `ARCHIVE_CONTROL_SHA256.txt` — preserved first snapshot controls.
- `SUPPLEMENT_REVISION_HISTORY_2026-10-23` — version-specific source/report/test history; temporary test trees, pycache, model data and caches are excluded.

## 5. GPU occupancy evidence (ongoing collection)

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\server_audits\gpu_occupancy`

Verified current snapshot:

- Eight samples are present.
- Latest included server time is `2026-10-23T04:16:02Z` (slot 7).
- The collector status is `running`; the planned 72-hour collection has not completed.
- The latest sample was not an idle candidate under the predefined rule.

Files: `GPU_SNAPSHOT_REPORT_2026-10-23.md`, `launch_receipt.json`, `metadata.json`, `samples.jsonl`, `status.json`, and `SHA256SUMS.txt`.

This is interim evidence only and must not be described as the final three-day GPU availability statistic.

## 6. Ongoing or unresolved evidence

- **Same-anchor comparison:** completed but did not pass equivalence; attribution and formal multi-target compatibility remain unresolved.
- **Future16 donor:** HOLD until complete donor training identities and split isolation are established.
- **GPU collection:** eight samples are archived, but the planned 72-hour statistic remains ongoing.

## 7. Authoritative logs (links only)

- Research log: https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit — latest verified additions include §39 stop/coverage and §38 second-round mode results.
- Data log: https://docs.google.com/document/d/1jdg-eRN-tp7-cEwqMXCtAbfDXeORJulXuwrO9g5VHjA/edit — latest verified additions include 2026-10-23 stop acceptance and V3/V4 records.

The corresponding `DELIVERY_INDEX_2026-10-23_SHA256.txt` hashes this index and each key file listed above. Existing per-directory checksum manifests remain the authoritative exhaustive lists for their directories.
