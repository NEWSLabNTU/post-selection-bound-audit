# CL286 amendment 04, revision 03: the release procedure's runtime contract (to the executor session)

Written 2026-11-20 15:51 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `REPORT_CL286_AMENDMENT_04_REVISION_02.md`. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The resolution check of revision 02 found findings 12–17 resolved and raised one MUST (19) and two NOTEs (20, 21). None requires a change to production code. This revision changes the release procedure, adds one test, and removes the test residue. Nothing is frozen, built, released or deployed in this task.

## Rules

- Do not change any file under `amendment04\` except to add the one test file named in item 2. The four production `.py` files, `config.json`, the builder and the verifier must keep their current SHA-256 (listed below); check them before and after.
- Do not run the inherited test suite or any existing test. The 4,825 assertions of revision 02 stay as the evidence for the unchanged code.
- Do not connect to any server. Do not open truth, H5, per-window results or evaluation labels. Do not read, modify or append to the formal access log `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`; you may compute its SHA-256.
- Every file the new test creates lies under one disposable task root outside `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\`, or under a new directory `amendment04_work\revision03_fixture\` that the test itself creates. The test must not create anything in the real `access_log_pending\`.
- If anything below cannot be done as written, or the answer to a question in item 1 cannot be established from the code, stop and report. Do not choose an alternative.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs.

- The resolution check `cl409_gate_three_deliveries_1524\RESOLUTION_CL286_AMENDMENT_04_REVISION_02.md` — `dc8c38f5705a74d5e3169e4ed29dfaa35110fc6eb3dfbdb5a4e87886c68a13a4`
- The lead's rulings: `cl402_gate_womd_v0_13\RULINGS_2026-11-20_1242_two_items.md` — `27e1336ae54efd9d03b2960dc828640a4238e4af95837f875fc69b1b664b045a`; `cl410_rulings_1539_freeze_exposure\RULINGS_2026-11-20_1539_three_items.md` — `c83048caee6b6b5ad43ce32f37d0483b7781475cef4e6448e358617d300a475e`

In `cl286_noise_controls_execution\`:
- `RELEASE_PROCEDURE_AMENDMENT_04.md` — `a027155a74e6594ee4ce9eb2c1bf153d8e8a6940add5258fcd4e612cec0c48c4`
- `amendment04\cl286_controller.py` — `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c`
- `amendment04\cl286_truth.py` — `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b`
- `amendment04\cl286_preflight.py` — `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae`
- `amendment04\cl286_runtime.py` — `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f`
- `amendment04\config.json` — `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03`
- `amendment04\tests\release_revision01.py` — `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4`
- `amendment04\tests\verify_release_revision01.py` — `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4`

## Item 1 — finding 19: write the runtime contract into the release procedure

The controller derives three things from its own location (`cl286_controller.py:87`, `501`, `513`, `516`, `524`): the task root (`parent.parent`), the pending directory under it, and the formal-log path beside it; it also requires `CODE_FREEZE_CL286_AMENDMENT_04.md` in the task root and `manifest.json` in its own directory. The procedure today builds into `amendment04_release_reviewed_01` and verifies an extraction, and says nothing about which copy runs. Add a section "运行位置与安装" to `RELEASE_PROCEDURE_AMENDMENT_04.md` that states:

1. One absolute production controller path and task root, used for preflight, the truth stage, `--attach` and `--continue`, and after every desktop restart. The reviewer expects `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py` and `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution`; confirm from the code that this layout reaches the real formal log, and say so.
2. The installation step after verification: which files of the reviewed release are placed where (at least `manifest.json`, the freeze record, the v3 bindings), by which exact commands, how each placed file is compared with the verified release, and what is preserved. The installation must not create, replace or remove anything in `access_log_pending\`.
3. The exact command line of each of the four modes, written from the controller's argument definitions, with named placeholders for the digests that a later dispatch supplies.
4. A prohibition: no controller in the release-output directory, the verification extraction, a test directory or any other copy is ever run against the formal log.
5. A checklist entry recording the canonical key of the formal log (`bab5f9d644f49b8a`, as computed by the resolution check; recompute it with the expression at `cl286_controller.py:88–89` without importing the controller) and the pending directory `…\cl286_noise_controls_execution\access_log_pending\bab5f9d644f49b8a`.
6. Finding 20, in the instructions for a stopped run: each "uncertain access" entry debits one of the 15 authorized accesses (ruling of 12:42); the physical open count stays unknown and is reported as unknown; the slot is not reclaimed and the role is not replaced or reopened. The summary line of a stop report reads "budget used: N of 15; physical opens: unknown for <roles>". This is an instruction for the report written by the operator; the code is not changed.

Change nothing else in the procedure.

## Item 2 — one test of the documented sequence

Add `amendment04\tests\revision03_runtime_root.py`. In a disposable task root with a disposable log, using the real controller functions: write a pending transaction and tear the log after the pending record is published; perform the installation sequence of item 1.2 on the disposable root; then reconnect with the documented attach command and, separately, the documented continue command. Require: the same pending directory before and after; the exact missing suffix repaired; the original entry number and time; exactly one authoritative entry; no additional role open. Also require that a controller copy located in a differently rooted directory is refused or fails before any append when pointed at the same log, and record what it does. Assert each requirement separately and write the results to `amendment04_work\revision03_fixture\results.json`. Run only this test.

## Item 3 — finding 21 and the lead's ruling: inventory, then delete the test residue

The lead ruled at 15:39 that the test residue is deleted if it will not be needed. The acceptance evidence does not refer to it.

1. Compute the canonical key of the formal log as in item 1.5. Confirm that `access_log_pending\` has no directory with that key and none named `59d4f7776ca865f2`. If either exists, stop and report; delete nothing.
2. Write `amendment04_revision03_checks\PENDING_RESIDUE_INVENTORY.json`: for every file under `access_log_pending\`, its relative path, size and SHA-256, sorted by path; the totals. The resolution check counted 4,377 subdirectories, 4,394 files and 11,900,547 bytes; report any difference and stop if the count is larger than that.
3. Delete those subdirectories and files, and only those listed in the inventory. Keep the directory `access_log_pending\` itself, empty. Do not touch anything else.
4. Confirm the directory is empty and that the formal log's SHA-256 is unchanged from before step 1.

## Report

Write `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_04_REVISION_03.md` and print it in your reply with its SHA-256:

1. The new section of the release procedure in full, and the procedure's new SHA-256; a statement that no other line changed, with the diff.
2. The SHA-256 of the eight input files before and after.
3. The test: each assertion with its result; the behaviour of the differently rooted copy.
4. The residue: the inventory's SHA-256, the totals, the result of steps 1 and 4.
5. Anything that did not match this dispatch, and anything you could not establish.
