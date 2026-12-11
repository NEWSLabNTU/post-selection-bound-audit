# Review notes: diagnostic batch chain and its bindings (request 1)

Author: Claude Opus 5.5 (the implementer). Reviewer requested: ARIS experiment-bridge Phase 2.5, cross-family.

## What is being reviewed

One detached server action chain that runs the 18-run A4 stabilization diagnostic batch, decided by the user on
2026-11-08 (AMENDMENT_ENTRY_20261108_EXCERPT.md, sections 3.2–3.5 and the user decisions at the end):

- runs: B (lr 3e-4, standard attention), L (lr 1e-4, standard), Q (lr 3e-4, QK-RMS attention) ×
  raw_waypoint / output_only_frozen_D (codec-1) × seeds 1001, 1002, 1003; q=full; H=19,200;
  diagnostic_observation=true; calibration only, never confirmatory, never B;
- one launch and one readback; a server-side scheduler admits runs one by one, at most 3 at a time, only when free
  GPU memory minus the unallocated part of our running runs' caps covers the run's 8,192 MiB cap plus 2,048 MiB;
- the pre-registered gates of section 3.4 are evaluated per run at acceptance; selection: a candidate passes only if
  all six of its runs pass; L preferred over Q; B is the control; none otherwise;
- pre-registered A4 reuse: the selected candidate's seed-1001 raw and output_only runs are the A4 calibration runs.

Files in this request:

| Layer | File | Basis |
|---|---|---|
| server: scheduler and single-run entry | a4_remote_stage_v17.py | new (from stage v16's single-run path) |
| server: watchdog/supervisor | a4_detached_supervisor_v14.py | diff vs reviewed v13 |
| server: launch/readback | a4_detached_remote_v15.py | diff vs reviewed v14 |
| server: artifact validators | stabilization_artifacts_v6.py | diff vs reviewed v5 |
| server: training run | formal_training_run_v15.py, formal_training_boundary_v15.py | diffs vs reviewed v14 |
| server: diagnostic gate | formal_diag_calibration_run_v1.py | new (from calibration run v13) |
| server: trainer | formal_s6_train_v6.py | revision 4 diff vs the Codex-reviewed (PASS) version |
| local: plan/approval rules | a4_action_common_v23.py | full (large change from v20) |
| local: gate, runner | a4_action_gate_v23.py, a4_action_runner_v23.py | diffs vs reviewed v20 |
| local: acceptance | a4_detached_accept_v14.py | full |
| local: executor | execute_delegated_action_v13.py | derived from reviewed v12 by derive_executor_v13.py; diff included |
| local: builders | freeze_stage17_closure_v1.py, prepare_diag_batch_v1.py, build_bindings_diag_v1.py | new |
| bindings | UPLOAD/LAUNCH/READBACK final plans, APPROVAL_TEXTS.json, request docs, FIELD_DIFF.json | new |
| tests | scheduler (6), supervisor classify (3), executor probe rule, server sanity records | new |

native v4 and recorder v1 are byte-identical to the versions Codex review 3 passed (SHAs e8b16506…, b95c1e3e…), so
they are listed by SHA only.

## Changes since earlier reviews that need your attention

1. **Trainer v6 revision 4 (after Codex review 3 PASS).** Per-update rows no longer carry the batch's 32 record IDs, only
   its D0 indices. The step-0 row records the loader's canonical `record_ids` order as count + SHA-256 of
   `json.dumps(list, separators=(",", ":"))`. The failure detail still keeps the failing batch's record IDs. Reason: a
   19,200-update log was about 48 MB per run. Acceptance (accept v14 `diagnostics_check`) requires the step-0 SHA
   to equal the provenance summary's D0 record-ID SHA.
2. **Provenance summary.** A full provenance file is about 9.4 MB per run, mostly record-ID lists. The batch readback
   returns a summary per run: record-ID lists replaced by count + SHA-256 of the same compact JSON. The summary is
   bound to the full file's size and SHA pinned by the supervisor; the full file stays on the server.
3. **Scheduler process handling (stage v17, after server sanity round 1).**
   - The batch directory is created by the scheduler only after every run passed its gate; an existing directory is
     refused.
   - Children run in their own process groups inside the watchdog's session (the supervisor's marker census still
     sees them).
   - An overdue child, or one still running at the batch deadline, is ended by `end_groups`. SIGTERM goes to the
     group; the leader is observed with `waitid(WNOWAIT)` until it exits or the grace ends; then SIGKILL goes to the
     group; the leader is reaped last, so its group id cannot have been reused when signalled.
   - Only our own children's groups are ever signalled.
4. **supervisor v14 classify_run.** A run the scheduler never admitted has no directory; it must be NOT_STARTED_* with
   no files (found by server sanity round 1).
5. **The other mainline (user decisions, not open to change by review).**
   - User, 2026-11-09 ~00:25: "你能告诉我为什么调度器要实现“另一主线任务出现时停止”的逻辑吗？我不是说可以共卡跑吗，底线是不kill掉另一主线的进程就行".
   - User, 2026-11-09 ~00:40: "我再重新重申一遍，后续所有的任务只要不kill另一主线的进程就行，这几天另一主线上只有一个进程。我们这边可以挤占资源，不kill就行。"
   - So: the batch never stops or yields because other-mainline processes appear; it only never signals them, and it
     admits a new run only when free memory covers cap + 2,048 MiB (the user kept that margin: "显存余量不用调小").
   - Executor v13's probe accepts any same-account process whose command line contains
     /mnt/disk1/thsxw/unitraj_av2_v1 (they may hold the GPU). A same-account process that is neither ours (probe
     chain), nor in ALLOWED, nor other-mainline still stops the action before it starts.
   - User decision 2026-11-09 for this review: if a BLOCK conflicts with an explicit user decision, the user's
     decision stands and is recorded; please still report it, marked as conflicting with a user decision.
6. **Limits chosen by the user for this batch (2026-11-09):** per-run limit at most 6 h ("最多放宽到6小时"), batch window
   at most 72 h ("上限放宽到 72 小时"). The values in the plans come from server measurements (see below).

## Design V1 versus implementation

DIAG_BATCH_CHAIN_DESIGN_V1.md was written before implementation. The implementation differs, and the implementation
is what is under review:
- no separate plan gate v7: the batch checks live in `a4_action_common_v23.task_config` (local) and stage v17
  `check_batch`/`run_scope` (server);
- no remote action v8 or training accept v9: the detached path uses remote v15 and accept v14;
- the batch return cap is 192 MiB (`BATCH_WIRE_CAP`), because per-run evidence is gzip-compressed and provenance is
  summarized;
- the per-run limit, batch window and the server sanity shape were set from measurements, not the design's guesses.

## Server evidence so far (tests only; nothing registered, never B)

- Server sanity round 1 (s1108t2345): refused before any child started (`batch output directory differs`). That led
  to fix 3 above.
- Server sanity round 2 (s1108t2359; 4 runs, 200 updates each, 900 s limit):
  - The scheduler worked as designed: admission waits while a running run had not yet allocated its cap, a second
    run was admitted when another user freed memory, 2 ran at once, and the last two were NOT_STARTED_DEADLINE.
  - Both admitted runs hit the 900 s limit while still loading D0/V0 (the worker was in disk wait; CL107's data
    workers saturate the disk). The same load took 2.5 min on an idle server on 2026-11-08.
  - Reports in SERVER_SANITY/.
- Further measurements (IO, sanity round 3 with training) are appended in SERVER_EVIDENCE notes when available.
