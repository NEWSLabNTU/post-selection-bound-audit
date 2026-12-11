# Dispatch: resolution check of CL286 amendment 04, revision 01 (to the CL388 review session)

Written 2026-11-20 11:55 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `REVIEW_CODEX_CL286_AMENDMENT_04.md`. If that session is gone, open a fresh Codex session that has not drafted, reviewed or executed any CL286 document or code, and have it read the review dispatch and the review first. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The executor has revised amendment 04 in response to your review. Check whether each finding is resolved and whether the revision introduced new faults. After your check the package is frozen, deployed and used for 15 truth accesses that cannot be repeated.

## Rules

All rules of the review dispatch still apply: read the code yourself; do not execute the package or its tests; do not connect to any server; do not open truth, H5, per-window results or evaluation labels; write only your output file. Check each SHA-256 below first; stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- Your review `cl388_review_cl286_amendment04\REVIEW_CODEX_CL286_AMENDMENT_04.md` — `7ff6021a2effa54ee38f47cedbd645ce7972ce0d4aebadaafbd9e19f0efb10ad`
- The revision dispatch `cl391_cl286_amendment04_revision01\PROMPT_CL286_AMENDMENT_04_REVISION_01.md` — `5e62261afb45e9017787e37c0d9709579cd7265a1fa736fd659e78569a3a8910`. It adopts your nine MUST findings and items 10 and 11, and fixes four choices you left open: the "uncertain access" entry for a draft without an open marker; the three-part identity test for the training process; the separate "acknowledgement timeout" terminal state; and the one permitted extra function, `interrupted_receipt`.

In `cl286_noise_controls_execution\`:
- `REPORT_CL286_AMENDMENT_04_REVISION_01.md` — `a796c07446cc67a32821f3dbc22ade85767a71054a07dd1b76af066452dcdf3f`
- `RELEASE_PROCEDURE_AMENDMENT_04.md` — `e862e1f1db970693c3db493f03e08c85f22d0f70e4439c44065aedbb1087cecf`
- `amendment04_revision01_checks\SOURCE.diff` — `878bf99acacb01b05a3f97b3b84275f6e904391e72f6925df423382795d17ee7`
- `amendment04_revision01_checks\FOUR_FILE_FUNCTION_SCOPE.json` — `a47fde5051f5726674519351dbbe06f8c72e378c71ae7001b01a874e347aecc2`
- `amendment04_revision01_checks\ACCEPTANCE.json` — `83d8bfe8dc0a76e52c9a79a683454a6a9fb2f430d028f7036f5efd42f1a5e630`
- the other evidence files listed in the report, each with its SHA there.

The revised code in `amendment04\`:
- `cl286_controller.py` — `ff8c2e55541717f688a362e5f8cd4549a02f5d5ba194ca65b1b0ebbec03e1a22`
- `cl286_truth.py` — `b0d3fe4d50a3c16e35ca8f94152e985f716dadd90b5a5e194c750a0135bb9235`
- `cl286_preflight.py` — `f214214139d0720e9dd310efccf880a4a40f9d4e3f8f983e2fa1731b77fab951`
- `cl286_runtime.py` — `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` (unchanged since your review)
- `config.json` — `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` (unchanged since your review)

The code you reviewed is kept in `amendment04_revision01_baseline\`. The amendment-03 package is still `amendment03\`.

## What to check

1. **Each finding, 1–11.** Give one status: resolved; partly resolved, with what is missing; not resolved; or resolved differently from your smallest fix, with whether the difference is safe. Give `file:line`.
2. **Scope.** Hash every function of the four `.py` files against both the baseline and amendment 03. Confirm that the numerical computation, the access and the close inside `run_role`, and the one-open counter in `cl286_runtime.py`, are unchanged. `interrupted_receipt` is the only function newly allowed to change; say exactly what changed in it.
3. **Redo your truth-stage table.** For every interval between consecutive durable writes of one role, and for remote crash, desktop crash and network drop, state what `--attach` and `--continue` now do. Mark every row whose outcome changed since your review, and any row where an access can still be unlogged, logged twice, or a role can open twice. Include the new writes: the pending-append record, the launch intent, the cross-attempt identity and the DATA continuation payload.
4. **The uncertain-access entry.** When a draft exists without an open marker, is exactly one log entry written, does it say that the open count is unknown, and is the role never reopened? What does the final report's access count show in that case?
5. **T7 identity test** (`cl286_preflight.py:312–323`). The test takes the "bound run identity" as the name of the end record's parent directory and requires the command line of PID 588710 to contain it.
   - Say what that string is, and whether the command line of the original training process can be expected to contain it. If you cannot tell from files, say so, and say what a wrong assumption would do in each of: training running; training ended; PID reused.
   - Check the start-time comparison against the end record's modification time, including clock units and a reboot.
6. **Acknowledgement timeout.** Trace `--continue` after a timeout with no `--attach` in between: is every completed access logged and acknowledged before anything else, and are the original deadline and stop report kept?
7. **Process checks.** Confirm there is no `kill`, `killpg` or signal call left except termination of the task's own local or synthetic child. Check the owner-token mechanism: what reads it, what happens on a permission error, and whether it can misidentify another user's process as ours or ours as gone.
8. **Tests.** For each "Check beforehand" of your findings, say whether a test exercises it through the real code path. A test that replaces the code under test with a stub does not count. Check that the 1,540 earlier assertions map once each and that every changed expectation is listed with its reason.
9. **Release procedure.** Does `RELEASE_PROCEDURE_AMENDMENT_04.md` meet every requirement of your "Written release requirements before freeze" section? List what is missing.
10. **New faults.** Anything the revision broke or added outside the ordered scope.

## Output

Write `D:\Codex\2026-10-23\task-5\cl397_resolution_check_cl286_amendment04\RESOLUTION_CL286_AMENDMENT_04_REVISION_01.md`, then print it in your reply with its SHA-256.

1. A resolution table, one row per finding 1–11.
2. New findings, in the format of your review: severity (MUST, SHOULD or NOTE), `file:line`, evidence, smallest fix.
3. The updated truth-stage table.
4. What you did not check, and why.
5. A last line: "Freeze may proceed" or "Freeze must wait: N MUST".
