# CL286 amendment 04, revision 04: the installation program (to the executor session)

Written 2026-11-20 16:36 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `REPORT_CL286_AMENDMENT_04_REVISION_03.md`. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The confirmation of revision 03 found finding 19 resolved and raised three MUST findings (22–24) and one NOTE (25), all in the installation program that revision 03 added to the release procedure. Fix them. No production code changes. Nothing is frozen, built, released, installed or deployed in this task.

## Rules

- Change only: the section "运行位置与安装" of `RELEASE_PROCEDURE_AMENDMENT_04.md`; the test file `amendment04\tests\revision03_runtime_root.py` (you may extend it or add one more file `amendment04\tests\revision04_install.py`); new files under `amendment04_revision04_checks\` and `amendment04_work\revision04_fixture\`. The four production `.py` files, `config.json`, the builder and the verifier keep their SHA-256; check before and after.
- Run only the test or tests named above. Do not run any inherited test, the builder or the verifier.
- Everything a test creates lies under `amendment04_work\revision04_fixture\`. The real `access_log_pending\` stays empty; confirm it at the end.
- Do not connect to any server. Do not open truth, H5, per-window results or evaluation labels. Do not read, modify or append to the formal access log; you may compute its SHA-256.
- Do not delete anything outside `amendment04_work\revision04_fixture\`.
- If an item cannot be done as written, stop and report. Do not choose an alternative.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs.

- The confirmation `cl412_gate_heldout_v0_7_cl286_revision03\CONFIRMATION_CL286_AMENDMENT_04_REVISION_03.md` — `bd253e82febce8141b5c11f2958d892df3a55c1698a7759bd3d8bea4f23e6eca`
- `cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04.md` — `aaa43da937cb4cefaad0a7f60946d3dab4e65b83a2490a845fa70530ee5561d6`
- `cl286_noise_controls_execution\amendment04\tests\revision03_runtime_root.py` — `d9c5efe6603f1ee08e4aea2850396848fd30517f8b295c8e8d3921d572f268d9`
- `cl286_noise_controls_execution\amendment04\tests\verify_release_revision01.py` — `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4`
- The four production `.py` files, `config.json` and the builder, with the SHA-256 values listed in the revision-03 dispatch.

## Item 1 — finding 22: an installation that can fail without losing the controller

Rewrite the installation program so that, in this order:

1. All checks of the release, the verified tree and the pinned digests run first, as now.
2. The complete new content (the two package subtrees and the four root files) is copied into a staging directory inside `installation_history\<installation ID>\` and compared there with the verified members and digests. Until this has succeeded, nothing at the production paths is touched.
3. A journal file is written and flushed to disk in `installation_history\<installation ID>\` before the first rename. It records, for each of the six targets, whether it existed, and the SHA-256 of every file of each existing target; it is updated after each step so that it always states which targets have been moved out and which have been moved in.
4. Only then are the old targets renamed into the history directory and the staged targets renamed into place, one target at a time.
5. The final record is written as now.

Add a restore program to the procedure, as a second marked block with its exact command. Given the installation ID, it reads the journal, keeps any partly installed new target inside that installation's history, moves every archived original back to its canonical path, leaves untouched every original that was never moved, and verifies the six targets against the journal's recorded state. It can be run again after an interruption of itself. It never touches `access_log_pending\` or the formal log and never signals or contacts the remote run. State in the procedure: after a failed installation the restore program is run and must succeed before any controller command; the controller in a history directory is never used as a launcher; and a re-installation while a detached remote run is waiting is allowed only with that run's own freeze and bindings and only after the restore program has been shown to work in the fixture.

## Item 2 — finding 23: the verifier after installation

1. Before the first rename, the installation program copies the reviewed verifier to `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\release_tools\verify_release_revision01.py`, checks its SHA-256 `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4`, and does not overwrite an existing file with different bytes.
2. Add the post-installation verification command to the procedure: that copy, the same pinned release, approval, snapshot and v2 arguments as the pre-installation command, without `--extract-new`, with `--tree` set to the task root. It must succeed before any controller command.
3. State that the commands at the procedure's lines 40–41 are pre-installation commands and name the location from which a later build would take its tools. Do not change lines 1–47 of the procedure; put these statements in the section you own.

## Item 3 — finding 24: path checks that do not follow links

Replace the path guard: inspect each lexical path component with a non-following `lstat`; reject every reparse entry, including a dangling one; treat only a genuinely missing entry as absent. Validate the supplied roots and their ancestors before resolving them; then require the canonical task root and containment. Refuse any target whose resolved destination lies in `access_log_pending\`. Keep the legitimate case of a root file that does not yet exist.

## Item 4 — tests

Extend the test so that, in disposable fixtures and through the programs extracted from the procedure text, it checks at least:

- a successful installation, as now, followed by the documented post-installation verification arguments being well formed (do not run the verifier);
- an interruption after the first rename, after the third rename, during the move-in of the first staged target, and during the copy into staging; after each, the restore program returns the six targets to the journal's recorded state, byte for byte, and a second run of the restore program changes nothing;
- after a restored failure, a fresh installation with a new ID succeeds;
- the pending directory and the disposable log are byte-identical before and after every case;
- a missing ordinary root file is accepted; a dangling file link whose target lies in the pending directory is rejected before any mutation; a link at a supplied root and at one of its ancestors is rejected before any mutation. If this machine cannot create links without elevation, stop and report rather than skip the case.

Assert each requirement separately; write `amendment04_work\revision04_fixture\results.json`.

## Item 5 — finding 25

In the report, describe exactly what the tests replace (the access-acquisition tripwire, the remote refusal supplied by the fixture, the external subprocess responses) and label the zero-open result as coverage of the local controller only.

## Report

Write `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_04_REVISION_04.md` and print it in your reply with its SHA-256:

1. The new section of the procedure in full; the procedure's new SHA-256; the diff against `aaa43da9…`; a statement that lines 1–47 and everything from "后续部署核对" on are byte-identical.
2. The SHA-256 of the seven unchanged files before and after.
3. Each assertion with its result.
4. Confirmation that the real `access_log_pending\` is empty and the formal log's SHA-256 is unchanged.
5. Anything that did not match this dispatch, and anything you could not establish.
