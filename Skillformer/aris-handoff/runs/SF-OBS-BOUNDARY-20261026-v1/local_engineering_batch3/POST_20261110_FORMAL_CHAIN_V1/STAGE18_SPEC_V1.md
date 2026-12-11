# C4: stage v18, pause after a verified failure (implementation spec, v1)

> 中文摘要：调度器 v18。
> - **核验与分类**：一条 run 失败后，先在服务器上用 artifacts v7 核验它的失败证据。核验通过且属于数值类，记为 NUMERIC_FAILURE；其余一律记为 OTHER_FAILURE，包括没有记录、记录无效和超时。
> - **暂停**：无论哪一类失败都会暂停批次。暂停后不再放行新的 run；还在排队的 run，以及之后因显存不足被拒的 run，记为 NOT_STARTED_PAUSED；已在运行的 run 照常跑完。
> - **部署前提**：暂停状态要一路传到 supervisor 和 accept（C4b），这部分还没做，所以 v18 在 C4b 完成前不能部署。

Design: `FORMAL_GRID_CHAIN_DESIGN_V5.md` C4, and section 2 for batch E. Derived from stage v17 by `derive_stage18.py` (exact, counted replacements) plus three edits in `schedule` / `main`. The diff against v17 is limited to the items below.

## Changes from stage v17

1. **Identity.** Schema `skillformer_stage2_batch_v1`, stage `stage2_batch`, `purpose` in (`engineering_coverage_E`). The formal purpose waits for boundary v17.
2. **Closure.** The diagnostic entries (boundary v15, run v15, diagnostic entry) are replaced by:
   - boundary v16, run v16, trainer v7;
   - the E entry and `u_approval_check_v1`;
   - artifacts v7 and `a4_action_wire_v3`, which artifacts v7 imports.

   The new pins are frozen from the current files and are re-frozen after any review fix.
3. **Run gate.** `formal_eng_coverage_run_v1.eng_gate`. The codec-1 reference check applies to every head except raw, because joint also loads codec-1. It is still bound to the reviewed A4 native plan gate v6.
4. **Batch shape.** 1 to 23 runs, which must be distinct rows of one approved E plan (one plan SHA), with one GPU cap. `max_parallel` is 1 or 2 (decision D6). E-det's single run and its pair are separate batches.
5. **Identities for the failure check.** These are cached while every run is gated before the start. The gate cannot run again later, because it refuses an existing output directory.
6. **Failure classification** (`classify_failure`).
   - **When it runs:** for every exit other than 0, and other than exit 3 without a training directory (a GPU refusal before training). This includes overdue children and leaders that exited with a live worker.
   - **What it checks:** the record, the curve and the rescale log, each read under its artifacts-v7 cap. They are validated by `validate_prefix_failure` against the cached identity.
   - **Result:** a valid record of class NUMERIC is `NUMERIC_FAILURE`; everything else is `OTHER_FAILURE`, with the reason. The function never raises.
7. **Pause.**
   - The first failure records `pause` (run id, status, time).
   - Every queued run becomes `NOT_STARTED_PAUSED`, and admission stops.
   - A run refused by its GPU check after the pause is not readmitted; it becomes `NOT_STARTED_PAUSED`.
   - Running children finish and are classified as usual.
8. **Result.**
   - `batch_status`: `PAUSED_AFTER_FAILURE` or `ALL_RUNS_ENDED`.
   - `pause`.
   - `not_started`: every `NOT_STARTED_*` run.
   - `main` prints `batch_status` with the run statuses.
   - The batch deadline, TERMINATED_AT_BATCH_DEADLINE and NOT_STARTED_DEADLINE are unchanged.

## Not in this step (C4b)

Supervisor v15 must accept the new statuses and return `PAUSED_AFTER_FAILURE` as the outcome. Supervisor v14 requires any run without a directory to be NOT_STARTED_GPU or NOT_STARTED_DEADLINE, and it counts exactly 18 runs. Accept v15 and common v24 then carry that outcome through readback and release. Until they exist, stage v18 must not be deployed.

## Tests (server)

- `stage18` (`test_stage18_scheduler_v1.py`): fake children.
  - No pause without a failure, including readmission and exhaustion. The parallel limit is 2.
  - A NUMERIC failure pauses the queue; nothing is admitted afterwards.
  - OTHER failures pause, including a refusal before any training directory exists.
  - A running sibling finishes. A later GPU refusal is not readmitted. The first failure is the one named.
  - An overdue child is an OTHER failure and its whole group is ended.
  - Leader exit and stubborn leaders.
  - Batch deadline: before admission, and for running children.
  - Bounded logs and an existing batch directory.
  - `end_groups`.
- `stage18c` (`test_stage18_classify_v1.py`): `classify_failure` on real failure evidence written by trainer v7, the PrefixWriter and the recorder.
  - NUMERIC gives NUMERIC_FAILURE.
  - GPU OOM gives OTHER_FAILURE.
  - Each of these gives OTHER_FAILURE with a reason: a missing record; a tampered record (class flipped); another run's identity; a record over its cap.
