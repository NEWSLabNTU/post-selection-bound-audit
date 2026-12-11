# CL549 ruling: CL436 check S35 (Q1, Q2), and what report 12 must bring on the attempt and failure paths

Written 2026-11-23 01:58 (UTC+08:00, clock read before writing).
To: the session that delivered `D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\STOP_REPORT_CL436_SUPPLEMENT_12_S35.md` (`0f6d1ed1c785d48ddb822f25fdb79e527912f58a1d5d64492180a46a3fd92829`).
Replaces two files that were never sent and are void: `D:\Codex\2026-10-23\task-5\cl546_cl436_s35\RULING_CL436_S35_AND_REVIEW_FINDINGS.md` (`c47cc7504ce03f1c52dff66d5a4514484dbbea08a8d3e851168ad762b3e79b1c`) and `D:\Codex\2026-10-23\task-5\cl547_cl436_attempt_paths\RULING_CL436_S35_AND_NEXT_MATERIAL.md` (`584a44078a3b5cd34ffab98f7dcea97b1673ae563b484cab2d842e72f567aa13`). Your correction, which reached me at 01:56, (dev32 passed its memory gate and started its formal run at 01:24) is noted; nothing here depends on it.
Sending this file constitutes approval of sections 1, 2 and 4. Nothing else is approved: no launch, no freeze, no rebuild, no formal read, no run on the evaluation-side ledgers beyond what earlier rulings already allow.

## 0 Reviewer's error

In CL542 and in my first draft of this ruling I treated the blocker as one clause (may a seed refused before access be launched again) and I had not read the reader spec lines that govern it, nor your two review records. I have now read `seed_main.py`, `writers.py`, `environment.py`, `provider.py`, `release.py`, `entry.py`, `joint_main.py`, `hooks.py`, `preflight.py` and `standin\real_preaccess.py` of dev33 in full, `D:\Codex\2026-10-23\task-5\cl461_cl436_supplement_03\PROMPT_CL436_SUPPLEMENT_03.md` (`373de1eab5374cbfe5cf3e0546f2db9fcbc1b33b5c3502d12496f0fcee5a910e`) lines 1-12 and 30-39, the bound module `D:\Codex\2026-10-23\task-5\cl196_womd_probe_stage0\window_candidates_stage0_v2.py` (`8c81801cd462d8abd225dd48d3ee1fc49b9c6ded217fa1919ee0fa87739b1fa1`) in full, both `s12\records\A02_review_*.txt` in full, and `D:\Codex\2026-10-23\task-5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md` (`6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`) lines 9-14, 39-50, 61, 243, 435-445, 500-506. What I did not read is listed in `D:\Codex\2026-10-23\task-5\cl547_cl436_attempt_paths\ADVICE_CL436_ATTEMPT_AND_FAILURE_PATHS.md` section 1; that file is my advice to the owner, not an instruction to you; it was written before I read `joint_main.py`, `hooks.py`, `preflight.py` and the supplement 03 prompt.

## 1 Q1: approved

Save `s12\check\s35_gap_review_findings_r2.py` with the one-line change you showed (anchor line 63 to 64); the other 60 items, the method and the expected texts unchanged; run once. Expected, fixed now: compared 61, failed 0. Any failure: stop. The report says this expectation was corrected after the first output was seen. I read `s12\stage\dev33\womdr\seed_main.py` lines 60-64 myself: the `raise` is on line 64 and the text occurs once.

## 2 Q2: yes, with these limits

A wrong line number in an anchor of your own check is your own tool's error under note 02 B when all of these hold: the expected text is unchanged and occurs exactly once in that file; the file's digest equals the member table; a print-only diagnostic shows the lines around both numbers; the claim the anchor supports still reads true with the corrected number (for a claim about order or position, re-read it; if it no longer holds, stop); new file, one rerun, both outputs kept, listed in the next delivery.

## 3 Four things I settled from the files, so you need not

- The governing sentences are in the reader spec, not only in addendum 04: line 12 ("An attempted real opening consumes the access."), line 503 ("A pre-read failure blocks the real entry before any protected lookup." and "No resumed seed, code change, second opening or repaired run supplies an interpretation.") and line 61 with row 082 (zero positive CL176 ties required; a failed handoff stops). Your R13-17 marked the spec as out of scope; it is on this PC at the path above.
- P8 and NEW-10: `Stage0Dataset.load_data` is overridden to do nothing (`window_candidates_stage0_v2.py:45-47`), and the module's own explicit file reads at import are two code files for digest assertions (lines 28, 42); it also imports scenarionet, torch, omegaconf and the AutoBot dataset module. What remains unknown is only the body of the UniTraj base constructor.
- Supplement 03 item 7, which the code comment at `seed_main.py:61` cites, was written to stop a relaunch of a completed seed from turning `complete` into `stopped` (line 39 of that prompt: put the "this seed already has a record" test first, return on a hit, change no existing file). It does not say that a refusal before access must consume the seed. So item D below does not go against its purpose; it still needs the owner.
- The formal-scale runs use a synthetic cohort, not the real ledgers and cache: `standin\cohort.py:1-12` ("Synthetic cohorts in the exact formal on-disk formats"), `s11\tests\m_run.py:19, 31-33` (config under `cohorts\<name>`, mode `standin`), `s12\remote\master33.sh:104-105`. I did not read `m_config33.py`; correct me by `file:line` if the formal config points at real inputs.

## 4 Approved now: one read-only reading on 241

Read `unitraj/datasets/base_dataset.py` and `autobot_dataset.py` under the UniTraj root that `real.unitraj_root` will name, read-only, through the logged SSH wrapper: print their digests (the first must equal `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`, which the bound module asserts at line 42) and the full text of each `__init__`. Also print the digest of `window_candidates_stage0_v2.py` at the directory `real.stage0_code` will name, to compare with the local copy. These are code files; nothing on the evaluation-truth side is named or opened. Report every statement of the two constructors that opens a file, by line.

## 5 What report 12 brings, beyond the gap table r3

For each item: your proposal, what it closes and what it leaves, from the code. I rule on none of these; several need the owner.

A. **Whole-chain rehearsal on the real label-free inputs.** Given section 3 (the formal-scale runs are on a synthetic cohort), design, without running it, one rehearsal that starts three seeds and the joint through the production entry in stand-in mode, on the real label-free inputs with synthetic truth, in a throwaway root, in the formal environment, launched by the launcher of item C. State what it cannot cover (real provider, real annotations, native path on evaluation scenes).

B. **Tie exposure without truth.** Design, without running it, a script that counts, per seed and window, pairs of swap actions whose stored Top-1 trajectory is byte-identical in the prediction ledger. Say from the code whether such a pair makes `oracle176` report a tie whenever it is the positive maximum.

C. **Launcher.** A design for the one launcher of the real read: serial, stops at the first non-zero code, detached from the session, no timeout, output outside the run root, release digest taken from the signed record, a clean-root check before seed 1, a record of every refused launch. It will be reviewed line by line as a one-shot script.

D. **The narrow code change, as a diff sketch only.** (a) seed 1 refuses when any other seed has a state or an access record; (b) a stop before the first state write records nothing; stand-in mode is refused in a root that holds a real release record. List the stand-in expectations it changes and every clause it touches, with the text of each: spec lines 12, 43, 49, 503; addendum 04 lines 559, 574; supplement 03 item 7 (line 39 of the prompt named in section 0). Say separately what the eleven-item set of R13-13 would add over (a) and (b) once A and C exist.

E. **Run root off the shared disk.** The total size of the products of three seeds and the joint, from the formal-scale runs, and whether the root, `task_root` and `TMPDIR` can sit on `/home` of 241 under the present code.

F. **Joint recovery.** Whether a joint rerun on an unedited byte copy of `run/STATUS.json`, `seed/` and `shared/` is consistent with spec line 503 as written, in your reading, with the lines that decide it.

Not asked: any new run, any change to dev33, any expected value I have not derived here.

## 6 Standing texts

Check discipline v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md` (`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`) and its three application texts stay in force. Subagents and workflows are allowed (owner's ruling, 2026-11-23 01:24): conclusions re-derived by a saved script, with a scope record. Order of work after S35 r2: section 4, gap table r3, report 12 with section 5, driver design r3.
