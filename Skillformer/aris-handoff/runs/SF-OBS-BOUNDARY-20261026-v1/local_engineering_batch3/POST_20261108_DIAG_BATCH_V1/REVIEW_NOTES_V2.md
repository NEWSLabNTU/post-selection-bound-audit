# Review notes: diagnostic batch chain and its bindings (request 2)

Author: Claude Opus 5.5 (the implementer). Reviewer requested: ARIS experiment-bridge Phase 2.5, cross-family.
REVIEW_NOTES_V1.md (request 1) is superseded by this file; the scope is unchanged:
the 18-run A4 stabilization diagnostic batch decided by the user on 2026-11-08 (B/L/Q x raw_waypoint /
output_only_frozen_D x seeds 1001-1003; q=full; H=19,200; one launch, one readback; at most 3 at a time, each run
admitted only when free GPU memory covers its 8,192 MiB cap plus 2,048 MiB; per-run gates of amendment section 3.4;
all six runs of a candidate must pass; L preferred; the selected candidate's seed-1001 runs are the A4 calibration
runs, pre-registered).

## What changed since request 1

1. Fixes of review round 1 (B1-B5, N1-N3): REVIEW1_FIXES_V1.md. Files: stage v17, accept v14, common v23,
   artifacts v6, prepare v1.
2. Run v15 revision 2 (from server sanity round 3, before the review came back): post-load GPU wait under a lock
   shared by our runs, followed by a 6,144 MiB reservation through the caching allocator; peak counters reset after
   it. Reason, design and tests in REVIEW1_FIXES_V1.md ("Also changed since request 1") and in run v15's docstring.
   The stage passes the lock path (`gpu_lock_path` in the scope).
3. Final limits: per-run 21,600 s (6 h, the user's ceiling); batch window up to 72 h (the user's ceiling), bounded
   by the user's quiet confirmation ("至少4天", until 2026-11-12T10:15Z) and the run authorization expiry. The
   bindings in this request are the final render for the planned launch time; SERVER_EVIDENCE_V2.md gives the
   measurements behind the per-run limit.
4. New tests, all run on the laboratory server: scheduler 9/9, classify 3/3, gpuwait 5/5, accept 5/5 (trainer 19/19
   from request 1, trainer unchanged since).
5. Server walk of the whole chain (the reviewer's first pre-review check): SERVER_EVIDENCE_V2.md, section "Walk".

## What to check first

- Stage v17 `schedule`: exit detection without reaping, the shared-grace `end_groups` for all finished or overdue
  children, the bounded child logs, the import order.
- Run v15 `gpu_check_lock`, `wait_for_post_load` and the reservation; whether anything else depends on the post-load
  observation being taken at a fixed time after startup.
- Accept v14 `admission_decision`, `check_returned`, `diagnostics_check(complete=True)` and the `evidence_failure`
  path (a run with missing mandatory diagnostic records gets no gate, cannot pass and cannot be selected; it does
  not fail the other runs' readback).
- Common v23 `run_storage_bytes` / `batch_output_bytes` and the launch storage sentence.

## User decisions that bind this review (verbatim files in the plan section)

- Toward the other mainline the only rule is never to kill or interrupt its processes; the batch must not stop or
  yield when its processes appear (2026-11-09). Executor v13's probe accepts any same-account process whose command
  line contains /mnt/disk1/thsxw/unitraj_av2_v1 (they may hold the GPU); a same-account process that is neither
  ours, nor in ALLOWED, nor other-mainline still stops the action before it starts.
- The 2,048 MiB admission margin stays ("显存余量不用调小").
- Per-run at most 6 h, batch at most 72 h; reviews until PASS; if a BLOCKING item conflicts with an explicit user
  decision, report it marked as such, and the user's decision stands.
- Grading rule of 2026-11-08: an issue that only affects the local label of optional failure evidence (raw bytes
  kept, re-judgeable offline) is NON-BLOCKING; server-side writes, authorization scope, success acceptance and
  terminal-outcome issues stay BLOCKING.
