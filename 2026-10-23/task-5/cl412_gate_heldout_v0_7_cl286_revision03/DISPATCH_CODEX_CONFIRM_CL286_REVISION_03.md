# Dispatch: confirmation of CL286 amendment 04, revision 03 (to the session that checked revision 02)

Written 2026-11-20 16:22 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `RESOLUTION_CL286_AMENDMENT_04_REVISION_02.md`. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The executor added the runtime contract you required in finding 19, one test of the documented sequence, and removed the test residue after an inventory. No production code changed. Confirm finding 19 and the two notes, and review the new installation program, which is new text that no one has reviewed. After your confirmation the reviewer issues the release approval.

## Rules

As before: read the files yourself; do not execute the package, the tests, the builder, the verifier or the installation program; do not connect to any server; do not open truth, H5, per-window results, evaluation labels or the contents of the formal access log; do not delete, move or modify any file; write only your output file. Check each SHA-256 first and stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- Your check `cl409_gate_three_deliveries_1524\RESOLUTION_CL286_AMENDMENT_04_REVISION_02.md` — `dc8c38f5705a74d5e3169e4ed29dfaa35110fc6eb3dfbdb5a4e87886c68a13a4`
- The revision dispatch `cl411_gate_heldout_confirmation_cl286_resolution02\PROMPT_CL286_AMENDMENT_04_REVISION_03.md` — `27c3e577d75b1e22d4cb38889b4a6ebc70df31fed60128c77172da76002f7da3`

In `cl286_noise_controls_execution\`:
- `REPORT_CL286_AMENDMENT_04_REVISION_03.md` — `952cb3803cbbd5016ef3e364c3afebe11d734a139744fcffc313762802d6e6e1`
- `RELEASE_PROCEDURE_AMENDMENT_04.md` — `aaa43da937cb4cefaad0a7f60946d3dab4e65b83a2490a845fa70530ee5561d6`
- `amendment04_revision03_checks\RELEASE_PROCEDURE_BEFORE.md` — `a027155a74e6594ee4ce9eb2c1bf153d8e8a6940add5258fcd4e612cec0c48c4`
- `amendment04\tests\revision03_runtime_root.py` — `d9c5efe6603f1ee08e4aea2850396848fd30517f8b295c8e8d3921d572f268d9`
- `amendment04_work\revision03_fixture\results.json` — `803347c20055ff5c422282adafc9bc040c9b2cfe20325a0f7cca662e0649a4fa`
- `amendment04_revision03_checks\PENDING_RESIDUE_INVENTORY.json` — `74b5413e27c01962d02c5f2e40453185facb13b983f0b5451f60eb0ca6dff034`
- `amendment04_revision03_checks\PENDING_RESIDUE_CLEANUP.json` — `16f5f06f8fb98a2e0c82de017b1a15afd3fbdee8a2613a1b098eee5db62be151`
- The four production `.py` files, `config.json`, the builder and the verifier: unchanged, with the SHA-256 values of your last check.

## What the reviewer already checked

The procedure differs from its previous version by one inserted block (old line 47, new lines 48–177) and by nothing else. The eight input files have their previous SHA-256. `results.json` holds 83 assertions, all passed, no exception. The inventory lists 4,377 directories and 4,394 files of 11,900,547 bytes; `access_log_pending\` is now empty; the formal log's SHA-256 is unchanged. The four mode commands agree with the controller's arguments at `cl286_controller.py:493–499` and with the run-ID rule at lines 530–532. Do your own checks; do not rely on these.

## What to check

1. **Finding 19.** Resolved or not, with the procedure's line numbers. Does the new section meet every part of your smallest fix?
2. **The installation program** (procedure lines 61–153). Read it as code that will replace the package from which the 15 unrepeatable accesses are run.
   - It renames the current `amendment04\`, `amendment04_authority\` and four root files into `installation_history\<id>\` one after another, then copies the verified tree in. If a rename or a copy fails part-way, what is left at the production path, and does the procedure say how to restore it? State the smallest addition if a restore step is missing. Consider in particular a re-installation while a detached remote run is waiting for `--attach`.
   - After installation `amendment04\tests\` no longer exists at the production path, but lines 5–6, 41 and 44 of the procedure name the builder and the verifier there, and step 4 verifies "the installed local tree". Say which copy of the verifier is to be used after installation and whether the procedure must say so.
   - Check the member comparison, the reparse-point test, the handling of a target that does not yet exist, and that nothing can touch `access_log_pending\` or the formal log.
   - The installed package has no `tests\` directory; confirm that no production import needs anything from it.
3. **The four commands.** Confirm each against the controller. Is there any case in which the documented `--attach` or `--continue` command, given the correct run ID, starts a new default run?
4. **The test.** For each requirement of the revision dispatch (same pending directory, exact suffix, original number and time, one authoritative entry, no additional role open, behaviour of a differently rooted copy): is it exercised through the real controller functions after the documented installation program was run, and is anything under test replaced by a stub? The external subprocess responses are stubs; say whether that weakens any of the six requirements.
5. **Notes 20 and 21.** Is the stopped-run instruction consistent with the lead's ruling and with the code? Is the inventory an adequate record, and was anything outside the inventory deleted?
6. **New faults**, limited to the inserted section, the new test and the cleanup.

## Output

Write `D:\Codex\2026-10-23\task-5\cl412_gate_heldout_v0_7_cl286_revision03\CONFIRMATION_CL286_AMENDMENT_04_REVISION_03.md`, then print it in your reply with its SHA-256. One paragraph or short table per item; new findings with severity (MUST, SHOULD or NOTE), `file:line`, evidence and smallest fix; what you did not check; and a last line: "Freeze may proceed" or "Freeze must wait: N MUST".
