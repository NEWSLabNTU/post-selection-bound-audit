# CL286 amendment 04, revision 06: finish the rehearsal on 241, fixing what it finds (to the executor session)

Written 2026-11-20 18:03 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `REPORT_CL286_AMENDMENT_04_REVISION_05.md` (SHA-256 `7dca6c7e2a6b94ca449fbf843555edd2ec284cf1cf813b72c3e4ec5484a28471`). Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The rehearsal did what it was for: it found two things the desktop tests could not. Both are engineering problems. From now on you fix such problems yourself and carry on; you stop only if one of the constraints below would be touched. The rules of the revision-05 dispatch stay in force except where this text changes them.

## Constraints that must hold

1. No truth is read. The rehearsal is not the official preflight and reads no label.
2. The numerical computation, the access and the close inside `run_role`, and the one-open counter in `cl286_runtime.py` do not change by a byte.
3. The formal access log (`f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`) and the real `access_log_pending\` are never addressed.
4. A real (non-synthetic) run must behave exactly as before any change you make: same paths, same files, same receipts.
5. Server rules as before; CL308 has priority on the GPUs.

Inside these constraints you may change the rehearsal layout, the fixtures, and the transport and bookkeeping code of the candidate (`cl286_controller.py`, `cl286_preflight.py`, the non-numerical parts of `cl286_truth.py`), retry, and continue. Keep a log of every change: file, function, reason, SHA-256 before and after. Do not send the changes for review now; they are reviewed once, as a final diff, before the freeze.

## The two problems found

1. **Path length on the desktop.** The disposable root chosen by the reviewer was too deep. Use a short one, for example `D:\Codex\r241\cl286_noise_controls_execution\`, and delete nothing in the old one. Then compute the longest path the controller can create under the **production** root `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\` for preflight, truth, attach and continue. If it can exceed 240 characters, shorten the generated names in the controller (not the root) so that it cannot, and say what you changed.
2. **The synthetic step h writes its continuation payload under the production data directory.** Make the synthetic roles write their payload under the current preflight attempt's own directory, passed explicitly and checked; real runs keep the present default. Verify on 241 that after a full a–j nothing was written outside the rehearsal directory.

## Then finish the rehearsal

Runs 1, 2 and 3 of the revision-05 dispatch, part 2, unchanged: the full a–j baseline; the cut during step a and `--attach`; the cut during step h, `--attach`, and `--continue` where the code permits it. If a further engineering problem appears, fix it under the constraints above and continue. The rehearsal is complete when all three runs have finished and every receipt was journaled and acknowledged exactly once.

## Report

Write `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_04_REVISION_06.md` and print in your reply its SHA-256, the conclusion first, then: the result of runs 1–3 (per-step status and duration, what was cut, what attach and continue did); the change log, with a function-level statement that constraint 2 holds; the longest production path; the check that nothing was written outside the rehearsal directory; the formal-log and pending checks; anything you could not establish. Counts and failures only; no full tables in the reply.
