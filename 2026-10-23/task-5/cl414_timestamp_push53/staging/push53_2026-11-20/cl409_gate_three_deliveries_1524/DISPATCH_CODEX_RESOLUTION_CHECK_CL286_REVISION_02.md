# Dispatch: resolution check of CL286 amendment 04, revision 02 (to the session that checked revision 01)

Written 2026-11-20 15:30 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `RESOLUTION_CL286_AMENDMENT_04_REVISION_01.md`. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The executor revised amendment 04 in response to your findings 12–17. Check whether each is resolved and whether the revision introduced new faults. After your check the package is frozen, deployed and used for 15 truth accesses that cannot be repeated.

## Rules

As before: read the code yourself; do not execute the package or its tests; do not connect to any server; do not open truth, H5, per-window results or evaluation labels; do not delete, move or modify any file; write only your output file. Check each SHA-256 below first and stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- Your check `cl397_resolution_check_cl286_amendment04\RESOLUTION_CL286_AMENDMENT_04_REVISION_01.md` — `241d6bf7fd87a9293d3cba06b8c5473cf2429620b434c2ff2e725f343ec688f2`
- The revision dispatch `cl401_gate_v0_5_drafts_and_cl286_resolution\PROMPT_CL286_AMENDMENT_04_REVISION_02.md` — `2902a0d5a53221b152ac141a37547820012aaf76e6d0f0a40b1e1febb5e50c68`

In `cl286_noise_controls_execution\`:
- `REPORT_CL286_AMENDMENT_04_REVISION_02.md` — `6f513ae449ddac01a414c774e5b5edff5c77de0c65f1fbd1c5d67f831764d347`
- `RELEASE_PROCEDURE_AMENDMENT_04.md` — `a027155a74e6594ee4ce9eb2c1bf153d8e8a6940add5258fcd4e612cec0c48c4`
- `amendment04_revision02_checks\SOURCE.diff` — `ae8ceeb8cc94cbe5e27b64b159db32ed696e8e791ae70bc41c76cf2312a5241f`
- `amendment04_revision02_checks\FOUR_FILE_FUNCTION_SCOPE.json` — `5c35524ed129be864a47933b9319189696c93f5356c8280e4dd23ad2bad5f12d`
- `amendment04_revision02_checks\ACCEPTANCE.json` — `e8b85861fca9222f8eaaadea777da59a62e332c1cacb3d6785f6ec3740b6368a`
- `amendment04_revision02_checks\INHERITED_4495.json` — `56cb8271dba0962b211ede347b09c7aa9da6261b2eb88a1e3a58b92eb088fac2`
- `amendment04\tests\release_revision01.py` — `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4`
- `amendment04\tests\verify_release_revision01.py` — `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4`
- the other evidence files listed in the report, each with its SHA there.

The revised code in `amendment04\`:
- `cl286_controller.py` — `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c`
- `cl286_truth.py` — `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b`
- `cl286_preflight.py` — `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae`
- `cl286_runtime.py` — `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` (unchanged)
- `config.json` — `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` (unchanged)

The code you checked last time is kept in `amendment04_revision02_baseline\`.

## What the reviewer already found

By hashing every function of the four files against the baseline, the reviewer obtained exactly the 16 changed or new functions the report lists, plus the new class `AcknowledgementTimeout`. Do your own comparison; do not rely on this.

One fact is not in the report. `pending_directory` (`cl286_controller.py`) anchors the pending records at `Path(__file__).resolve().parent.parent / 'access_log_pending' / <first 16 hex of the SHA-256 of the canonical log path>`. Because the tests run from the real task directory, the real `cl286_noise_controls_execution\access_log_pending\` now holds 4,377 subdirectories with 4,394 files (about 18 MB), created 12:48–13:08 on 2026-11-20 for disposable test logs. No directory exists for the key of the real access log, nothing was created beside the real log, and the real log's SHA-256 is unchanged.

## What to check

1. **Findings 12–17.** One status each: resolved; partly resolved, with what is missing; not resolved; or resolved differently from your smallest fix, with whether the difference is safe. Give `file:line`.
2. **Finding 12, location of the pending records.**
   - The directory depends on where `cl286_controller.py` is run from. Read `RELEASE_PROCEDURE_AMENDMENT_04.md` and say from which path the controller runs in production for preflight, for the truth stage, and after a desktop restart. If these can differ, a pending record written by one session is invisible to the next: say whether that can happen, and what the consequence is for a torn append.
   - Is the canonical-path key stable across sessions (drive-letter case, short and long path forms, a symlink or junction)?
   - The test residue described above: does it affect any production code path (recovery, the preflight guard, the release build, the member list of the deployed package)? State what should be done with it before freeze, and whether the release verifier should require the directory to contain nothing but the real log's key.
3. **Finding 13, read-only preflight.** Trace both preflight inspections through the real entry. Confirm that no path from preflight can append to, truncate or rewrite the formal log or any pending record, and that an unfinished transaction stops preflight with the instruction you asked for. Say what `preflight_log_guard` reads and whether it can miss a pending record.
4. **Finding 14, process scan.** For `process_identity`, `process_metadata`, `process_paths`, `group_present`, `starter_present` and `same_process`: can an unrelated unreadable process still be taken for ours, and can one of ours be taken for gone? What happens when `/proc` enumeration fails, and with an empty set of launch requests?
5. **Finding 15, signing time.** Does the builder now write a `signed_at` that `freeze_time` reads, does the verifier enforce the same schema, and are the source-approval time and the release time kept apart? Confirm the production receipt helper is unchanged.
6. **Finding 16.** Confirm that only `FileJournal.exchange` raises `AcknowledgementTimeout` and that an unrelated `TimeoutError` no longer yields the continuable status.
7. **Finding 17 and the tests.** For each fault path you listed as missing, say whether a test now injects it through the real function. Check that the 4,495 earlier assertions map once each and that each of the 49 changed expectations has a stated reason you accept.
8. **Scope.** Hash every function of the four `.py` files against the baseline. Confirm that the numerical computation, the access and the close inside `run_role`, and the one-open counter in `cl286_runtime.py`, are unchanged.
9. **Truth-stage table.** Update only the rows whose outcome changed since revision 01. Mark any row where an access can still be unlogged, logged twice, or a role can open twice.
10. **Uncertain access.** The lead has ruled that an "uncertain access" entry counts as one toward the budget of 15. Say what the final report's access count shows in that case under the revised code, and whether anything in the code or the release procedure contradicts the ruling.
11. **New faults.** Anything the revision broke or added outside the ordered scope.

## Output

Write `D:\Codex\2026-10-23\task-5\cl409_gate_three_deliveries_1524\RESOLUTION_CL286_AMENDMENT_04_REVISION_02.md`, then print it in your reply with its SHA-256.

1. A resolution table, one row per finding 12–17.
2. Your answers to items 2 and 10.
3. New findings: severity (MUST, SHOULD or NOTE), `file:line`, evidence, smallest fix.
4. The changed rows of the truth-stage table.
5. What you did not check, and why.
6. A last line: "Freeze may proceed" or "Freeze must wait: N MUST".
