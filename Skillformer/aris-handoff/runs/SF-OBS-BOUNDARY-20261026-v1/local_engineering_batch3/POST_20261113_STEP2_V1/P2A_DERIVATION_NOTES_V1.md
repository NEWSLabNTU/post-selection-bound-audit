# Package 2a: derivation notes for the step-2 chain (working notes, 2026-11-14)

中文摘要：这是推导 supervisor v16、accept v16 等新版本时的工作笔记，写给自己和后续复审参考，不是规范。要点：241 的 v15 读回已在一次读回中带回大部分证据文件，但只带回 provenance 摘要；artifacts v8 需要完整的 provenance.json，所以 C7 仍然必要。按已批准的设计 V2，第一段只取完成回执、观测和钉住，证据文件留给 C7。

## Observations from the reviewed 241 files
1. **supervisor v15 (`finish_batch`, `classify_run`):**
   - Per run it records file pins: `RUN_FILES`, GPU observations, child logs, and `training_dir_present` / `gpu_checks_dir_present`.
   - It already hashes `training/checkpoint.pt` with `file_pin`. When there is a completion receipt, it checks the receipt binds the checkpoint and provenance SHAs.
   - It returns no contents; the result body holds pins only.
2. **accept v15, the 241 task-readback:**
   - The readback returns per-run gzip evidence under caps: the completion receipt, rescale log, prefix curve, failure record, recorder files, a provenance summary, GPU observations and child logs.
   - The full provenance stays on the server.
   - It accepts these against the supervisor pins and classifies COMPLETE runs deeply. It also computes the §3.4 gates and selection, which the step-2 stage 1 must not do: design C7, "stage 1 never judges gates".
3. **What artifacts v8 needs:**
   - complete_run_evidence needs the full `training/provenance.json`, which is in RETURNED_PATHS.
   - So the step-2 C7 is still required, even though the v15 readback returns much of the same material.

## Consequences for the derivation (within the approved design V2)
- **supervisor v16:**
  - The stage becomes `a4_remote_stage_v19.py batch`, and `BATCH_STAGE` becomes the step-2 stage name.
  - It allows 1 to 23 runs from the spec. There is no `run_heads`: the head comes from each run's request file, pinned in the spec.
  - The never-started statuses come from stage v19 result v2, with `not_started_cause`.
  - It adds the checkpoint observation `{present, bytes, sha256}` and the prefix listing.
  - It keeps the COMPLETE-binding checks, but uses artifacts v8 validators instead of v6.
  - batch_status ALL_RUNS_ENDED or PAUSED_AFTER_FAILURE is mandatory.
- **accept v16, stage 1:**
  - It takes the v15 readback structure, but returns only the completion receipt per COMPLETE run, plus the GPU observations and child logs needed for the existing clearance and linkage checks.
  - It writes the step2_entries_v1 stage-1 entry and calls the ledger. It computes no gates and no selection.
  - Curve, log, failure record, recorder files and the full provenance are left to C7, which returns RETURNED_PATHS only.
- **C7 remote reader:** it is a read-only mode of remote v17, reading pinned paths under the batch entry's runs and returning gzip+base64 under caps, the same encoding as v15 `decode_gz`.

## Implementation facts settled so far
- **Plan location:** plan and excerpt live at `<WORK>/a4_s2u_plan/`, fixed for every batch. The earlier in-bundle location made the plan depend on its own SHA, through the entry name.
- **Template binding:** `RERUN_V1_241/BATCH_LIVE5/B_qout1001/task`, the latest reviewed 241 binding: evo role stores, `a4_dr_bundle2`, and the codec-1 reference.
- **Real stage v19 check_batch** accepts the generated calibration batch (prep1, t241p2p4).
