# CL546 ruling: CL436 check S35 (Q1, Q2) and the eight review findings

Written 2026-11-23 01:43 (UTC+08:00, clock read before writing).
To: the session that delivered `D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\STOP_REPORT_CL436_SUPPLEMENT_12_S35.md` (`0f6d1ed1c785d48ddb822f25fdb79e527912f58a1d5d64492180a46a3fd92829`).
Sending this file constitutes approval of Q1 and Q2 as worded below.

No launch, no freeze, no rebuild and no formal read is approved by this file.

## 1 Q1: approved

Save `s12\check\s35_gap_review_findings_r2.py` with the one-line change you showed (anchor line 63 to 64 for `raise Stop('attempt_consumed'` in `womdr/seed_main.py`); the other 60 items, the comparison method and the expected texts unchanged; run once. Expected, fixed now: compared 61, failed 0. Any failure: stop. The report says this expectation was corrected after the first output was seen.

I checked it myself: in `s12\stage\dev33\womdr\seed_main.py` (`659fa83f6c0e5be6befa7cd12f33cfc69e5bbb98408456a1db5c30ec8d78b517`) line 63 is the `if`, line 64 is the `raise`, and the text occurs once.

## 2 Q2: yes, with these limits

A wrong line number in an anchor of your own check is your own tool's error under note 02 B, and you may correct it without a ruling, when all of these hold:
1. the expected text is unchanged and occurs exactly once in that file;
2. the file's digest equals the member table of the build being checked;
3. a print-only diagnostic shows the lines around both numbers;
4. the claim the anchor supports reads the same with the corrected number. If the claim is about order or position (this line comes before that write; this check sits inside that branch), re-read the claim against the corrected line. If it no longer holds, stop;
5. new file, one rerun, both outputs kept, listed in the next delivery as "expectation corrected after the first output".

More than one occurrence of the text, a changed text, or a digest that differs: stop, as now.

## 3 The eight findings (P1 to P8)

They go into gap table r3 once S35 r2 passes, each with what you propose would close it. I rule on none of them now. I read the cited lines of five of them; the table in section 4 says which.

Three are marked now as blocking the dev33 freeze, and each will need the owner's ruling, not mine. For these, report 12 must bring the material below so that he can rule on a full reading:

**P1 and P2 (a seed stopped before any access is burned).** I confirm the mechanism from the code: every stop inside `run_seed` except `attempt_consumed` reaches `W.seed_state(seed, 'stopped')` (`seed_main.py:326-333`), including stops at `environment`, `release` and `seed_order` (lines 100-110) that happen before the first state write at line 111; and `check_existing` (line 63) then refuses that seed for good. Seed 1 checks no other seed (lines 70-74), so it reads truth even when seed 2 or 3 can no longer run. This replaces CL542 section 1 item 5, which named only the memory budget.
- Do not rebuild now. In report 12 give the narrow change as a diff sketch, the stand-in expectations it changes (`standin/harness.py:379-383`), and the exact text of every governing clause it touches: addendum 04 lines 559 and 574, the spec item behind `check_existing` (supplement 03 item 7), spec 441 and finding 10.
- Reviewer's leaning, not a ruling: line 559 forbids rerunning with changed code after a failure in the truth run. A refusal before the access record, relaunched with the same frozen code and the same release, reads no truth twice and changes no code. But it is an interpretation of a frozen clause, so the owner decides.
- Also say what an operator rule alone (launch order fixed by a script, all three pre-access chains walked before seed 1, P4) closes and what it cannot close. My reading: it cannot close a capacity refusal of seed 2 or 3 hours after seed 1 has read.

**P6 (one positive tied maximum stops the whole joint).** Confirmed: `wrappers.py:329-332, 360-362, 421-422`. The stop comes after all three reads. Report 12 brings: the registered text on CL176 ties, by file and line; whether the count can be known without truth (I expect not, since the gains need truth; say so from the code); and, if a stored nuPlan result records its tie count, the file and the number. No change is proposed until the owner has ruled what a tie should do.

**P8 (the real provider builds an external dataset object before the access record).** Confirmed as far as the package goes: `provider.py:229, 266` construct `ST.Stage0Dataset` inside `select_provider` (`seed_main.py:168`), before the state `access` (line 169). "Unknown whether it opens data" is not acceptable at the freeze: the access-log rule is entry before open. Report 12 settles it by reading the bound module `window_candidates_stage0_v2` and the UniTraj dataset constructor it calls, at the paths and digests the release manifest binds, and lists every file open on that path with file and line. Agents may be used for the read; the list is re-derived by a saved script. If the constructor opens label-bearing files, say so and stop; that becomes a design question.

The other five (P3, P4, P5, P7 and the "only lowers the risk" corrections) go into the table with your proposals. P7 belongs to the launch procedure: the launcher takes the release digest from the signed record, never from a typed argument.

## 4 What I checked (local files, 01:43)

| Item | Source | Result |
|---|---|---|
| Stop report digest | device `sha256sum` | equal to delivered value |
| Digests of `seed_main.py`, the S35 script, S32, both A02 records | device `sha256sum` | equal to the report |
| S35 failure | `seed_main.py:60-64`; your appendix 2 | as reported |
| P1, P2 | `seed_main.py:60-74, 94-111, 326-337` | mechanism as reported |
| A stopped seed is refused afterwards | `seed_main.py:52-57` (`run_status` reads `run/STATUS.json`), `writers.py:167-176` (`seed_state` writes it), `seed_main.py:63` | confirmed |
| The stand-in expects a recorded stop for an out-of-order seed | `standin/harness.py:379-383` (category `seed_order` read from the stop record) | confirmed; the narrow change alters this expectation |
| P4 | `seed_main.py:124-153` (per-seed ledger, features, receipts first checked after line 111) | as reported |
| P5 | `joint_main.py:229, 236`; `readings.py:83, 101` | write at 229, first import of `cl172_analysis` at 236; `cl253_core` imported at 83 and the addendum file opened at 101, as reported |
| P6 | `wrappers.py:328-332, 358-363, 419-423` | as reported |
| P7 | `entry.py:50-51, 65`; `release.py:131-136` | digest is a command-line argument compared with the file; as reported |
| P8 | `provider.py:225-232, 246-268`; `seed_main.py:167-169` | as reported |
| Addendum 04 lines 559, 574 | `s12\stage\dev33\governing\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md` | texts as you quote them |
| Access record creation | `provider.py:44-66` (exclusive create; directory fsync failure passed over at 64-65) | as reported in P3 |

Not checked by me: `stop_record` in `writers.py` (line 223 on) and lines 155-160 beyond what P3 cites; `standin/harness.py:552`; `environment.py` beyond line 99; `verify_release` beyond lines 130-137 and 250-256; the content of S32 beyond its count (34 lines `ok`, no other verdict line) and the release.py lines it lists; the two agents' raw answers; everything on 241.

## 5 Standing texts

Check discipline v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md` (`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`) and its three application texts stay in force. Section 2 above adds to note 02 B for this line. Subagents and workflows are allowed (owner's ruling, 2026-11-23 01:24): conclusions re-derived by a saved script, with a scope record, as you already do.

Order of work after S35 r2: gap table r3, report 12, driver design r3. No stop is needed between them if expected results hold.
