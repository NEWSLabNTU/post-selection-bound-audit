# CL517: cross-family final-diff review of the CL286 truth-stage package (read-only)

Clock read before writing: 2026-11-22 22:01 (UTC+08:00). For a new Claude Code session. The package was written by a Codex session, so this review must come from a different model family. It is the single review before the freeze of a package that will read nuPlan development truth under a budget of 15 authorised accesses.

No workflow skills, no subagents, no multi-agent orchestration.

## 1 What this is for

The paper asks whether hindsight ("oracle") gains from replacing one input agent are specific to the replaced agent, or can be reproduced by taking the maximum over the same number of content-free small perturbations. The frozen registration `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` defines three experiments on the 2,915 nuPlan development windows and three AutoBot seeds: N1 (shift one agent), N1b (shift all agents), N2 (perturb the whole input, recompute the ledger, measure how much of the original best action's gain is retained). Section 5 of the registration fixes the readings in advance. The predictions are already sealed. What remains is the truth stage: 15 authorised accesses to the development labels (roles A1–A3, B1–B6, C1–C6).

The package under review runs that truth stage on server 241 from a desktop controller. Its final candidate has passed one synthetic rehearsal (no truth read). Nothing is frozen.

The reviewer of record (Claude) has sealed its own judgement before sending this: `D:\Codex\2026-10-23\task-5\cl517_cl286_final_review\SEALED_JUDGEMENT_CL286_FINAL_DIFF.md`, SHA-256 `1750a3376cc965e0c682a65aecacfb6f563239169c868b3f8303018d5a1383a6`. Do not open that file or `GATE_CL286_FINAL_REPORT.md` in the same directory. Your review is wanted as an independent reading.

## 2 Scope and limits

- Read-only. Do not edit, move or delete any file. Do not connect to any server. Do not run the package, its tests or its controller. Local read-only scripts for hashing, diffing and searching are allowed; save them under `D:\Codex\2026-10-23\task-5\cl517_cl286_final_review\review\` and list them in your report.
- Do not open any development, confirmation or sealed truth file, and do not open `DEV_TRUTH_ACCESS_LOG.md`. Nothing in the packet is such a file.
- Do not propose additional test suites, defensive refactors, style changes or new documents. Report defects only, and say for each whether it is necessary before the truth run or minor.
- If a file's SHA-256 does not match `PACKET_SHA256SUMS.txt`, stop and report.
- If something you need is not in the packet, say so in the last section of your report instead of guessing.

## 3 Packet

Paths are relative to `D:\Codex\2026-10-23\task-5\`. The digests are in `cl517_cl286_final_review\PACKET_SHA256SUMS.txt` (`sha256sum -c` format); verify them by script before reading.

- `cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_04_REVISION_07_FINAL_20261122.md`: the executor's final report. Lines 1–262 are the body; the rest is appendices (code diff, tool-call scan). Lines 193–215 are its account of the truth-mode wait points and its proposal for detecting a lost controller.
- `cl286_noise_controls_execution\amendment04_revision07_checks\resume_20261122_2053\records\FINAL_CANDIDATE.diff`: the final candidate against the last reviewed package; seven functions changed.
- In the same `records` directory: `FINAL_FUNCTION_DIGESTS.json`, `REAL_MODE_SOURCE_RANGES.json`, `COMPLETED_COLLECTION.json`, `LOCAL_COMPLETION_RECONCILIATION.json`, `FULL_SYSCALL_AUDIT.json`, `FINAL_DELIVERY_MANIFEST.json`.
- `cl286_noise_controls_execution\amendment04\`: the final candidate: `cl286_truth.py`, `cl286_controller.py`, `cl286_runtime.py`, `cl286_preflight.py`, `cl286_roles.py`, `cl286_analysis.py`, `cl286_constructed.py`, `config.json`, `manifest.json`, the `authority` directory, and the `tests` directory (read, do not run).
- `cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04.md`: the operator procedure; line 483 is the rule for an uncertain access.
- `cl286_noise_controls_execution\SPEC_CL286_v0_3.md`: the execution specification; section 6 covers the truth stage and access entries.
- `cl286_noise_controls_execution\amendment04_authority\PROMPT_CL286_AMENDMENT_04_DISPATCH.md`: the dispatch that defined amendment 04; line 43 lists what may not change (sealed predictions, the 15-access budget, all numeric thresholds).
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md`: the frozen registration.
- `cl472_dispatches_2205\PROMPT_CL286_AMENDMENT_04_REVISION_07.md`: the dispatch that cut the rehearsal plan from three final runs (one with a real 24-hour acknowledgement timeout) to one.
- `cl286_noise_controls_execution\amendment04_revision07_checks\CHANGELOG_REV07.md`.

Facts you may rely on, each checked by the reviewer of record against the file:

- The rehearsal run `20261121T222804-1795271284802322700` ended `completed`, rc 0, steps a–j all passed, one receipt, one acknowledgement, zero truth-sentinel calls, zero development H5 opens (`COMPLETED_COLLECTION.json`). It was a preflight-mode run; the truth-mode branches of the controller (`cl286_controller.py:492-496`, `570-572`) did not execute in it.
- During that run the desktop controller disappeared some time after its last recorded poll at 2026-11-21 23:13:44; the cause is not established. The remote run finished steps a–h and waited for an acknowledgement from 2026-11-22 07:08:07 until a new controller attached at 21:00:26. Nobody noticed in between.
- In `cl286_truth.py`, a role reads truth and closes its access (lines 660–680), persists its receipt (695), and only then does the parent wait for the desktop acknowledgement (933–938 calling 465–493). The wait blocks later roles. On expiry it raises `AcknowledgementTimeout`, and the session ends with status `ack_timeout`, rc 1 (439–441). The role order is A1–A3 then B1, C1, …, B6, C6 (461–463, 948–952).
- The revision-07 dispatch cancelled the rehearsals of a cut during step h, of `--continue`, and of a real 24-hour timeout on the final candidate. I do not know whether any earlier revision's evidence or any file under `amendment04\tests` exercises them.

## 4 Questions

Answer each with `file:line` evidence from the packet.

1. **The diff.** Do the seven changed functions alter anything in truth mode: numerics, which windows are read, how many times the H5 is opened, receipts, paths, return codes? Include the label whitelist at `cl286_controller.py:428` against every call site, and `bounded_evidence` for `truth_run_01`.
2. **Lines that only run in truth mode.** List the lines of the controller, `cl286_truth.py` and `cl286_runtime.py` that execute only when the mode is truth. For each, say whether a file under `amendment04\tests` executes it and what that test replaces with a stand-in.
3. **Wait points.** Check the table at lines 195–204 of the report, row by row, against the code. Correct anything that is wrong or overstated.
4. **After an acknowledgement timeout in truth mode.** What exactly is left on 241 and on the desktop? What does `--continue` require (`cl286_controller.py:591-592`; `cl286_truth.py` around 728–748)? Are completed roles restored from their persisted results without opening the H5 (around 918–944)? Is there any path on which an access is spent and its result cannot be recovered, or on which the H5 is opened a second time for the same role?
5. **A lost controller.** With the controller dead, follow the 15 roles: what happens at each wait, and what is the earliest consequence that cannot be undone? Is a change to the package needed before the truth run, or is a read-only watch outside the package enough? Judge the four points at lines 212–215 of the report: which are necessary and which are minor.
6. **Stand-in against real.** What does truth mode do that the synthetic rehearsal could not exercise: the real H5 open and its latency, the whole-file digest for A1 (`cl286_truth.py:660`, `cfg['h5_sha256']`), the append to the formal log, sizes and memory? For each, name the line where it could fail and whether that is before or after an access is recorded.
7. **Uncertain accesses.** List every exception path between the creation of `Access` (660) and the persisted receipt (695), and between the remote receipt and the desktop append (`cl286_controller.py:465-508`), that would leave an access uncertain under `RELEASE_PROCEDURE_AMENDMENT_04.md:483`.
8. **Missing facts.** List anything you needed and did not have.

## 5 Report

Save `D:\Codex\2026-10-23\task-5\cl517_cl286_final_review\review\REVIEW_CL286_FINAL_DIFF.md` and give its SHA-256. Structure:

- The result of the packet digest check.
- Findings in four classes, each with `file:line`, the evidence, the smallest fix, and "necessary before the truth run" or "minor":
  - (a) would spend an access without a usable result, or open the H5 more often than authorised;
  - (b) a written number, entry or reading would disagree with the registration, the specification or the release procedure;
  - (c) a check that cannot fail, or a truth-mode line never executed by any test;
  - (d) anything else, one line each, at most ten.
- For each finding say whether you verified it from the code or inferred it.
- Answers to questions 1–8.
- What you did not read.

Then stop. Do not start fixes.
