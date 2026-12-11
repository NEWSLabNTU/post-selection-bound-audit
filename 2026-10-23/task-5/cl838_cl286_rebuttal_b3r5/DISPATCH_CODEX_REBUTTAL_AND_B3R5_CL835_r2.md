# CL838 dispatch: rebuttal of CL835 MUST A, and B3 r5 for CL835 MUST B [C02]
Tier 1 - If this is wrong we lose either a needless code round on a case that does not mis-count accesses, or an unrecorded opened access after a termination ruling; recovered by a read-only review of one text change and one argument, before any freeze.
Action: read-only
Written 2026-12-01 13:07 by review session "CL286读真值审查" (Claude side), skills release `T5\cl635_skills_release_active` [C01].

**To:** the Codex session that delivered `D:\Codex\2026-10-23\task-5\cl835_cl286_rev11_final_confirm\REVIEW_CL835_REV11_CONFIRM.md` ("CL286修订11终审确认") [C02]. If that session is gone, the user opens a new Codex session named "CL286修订11终审确认二". Any other session receiving this file: do not act, reply to the user.

**Sending this file approves** the read-only review below and nothing else: no build, freeze, install, preflight or access [C02][N01].

## 1 What you are asked

Two questions, nothing else. Revision 11 code and the F3 evidence are not reopened; you accepted them [C02].

1. **MUST B.** Does B3 r5 [C03], section 3 item 6, close MUST B? Compare with r4 [C04]. The reviewer's disposition is in CL837 section 2 [C05].
2. **MUST A.** Section 2 below argues that MUST A is not a MUST. Which step does not hold?

## 2 Rebuttal of MUST A

The property the run must protect is that every opened access is recorded once, with a status that does not let a wrong result enter the statistics, and that the budget is charged once (user ruling of 11-20: uncertain accesses count toward the 15) [N02]. Exit-code evidence is diagnostic; no registered analysis reads it [N03].

**Case A1: parent exits after verification, before the replace.** Reconciliation publishes the child's on-disk receipt as completed, without the exit code. That status is true: the parent had just verified these exact bytes against the receipt delivered over the pipe. On continuation, the recovery branch re-checks the result file against `resume_result_sha256` and re-checks product digests before using the role [N04]. The access is recorded once, as completed, charged once. Only diagnostic evidence is lost, and only when two rare events coincide (non-zero child exit, and a parent exit inside a window of milliseconds) [C02][N04]. Severity: NOTE.

**Case A2: child wrote its receipt, the pipe delivery failed (EOF), then the parent exited before publication.** Without the parent exit the role is stopped (property 2); with it, reconciliation publishes completed. The two dispositions differ, but in both the access is recorded once and charged once. The receipt that reconciliation publishes is the child's complete atomic record, written after the access had finished; the EOF happened afterwards. "Completed" is therefore not a false claim about the access. The result can only be used after the same digest re-checks as in A1 [C02][N04]. Calling it stopped is the conservative choice; calling it completed is closer to what happened; neither lets an unverified result into the statistics. This reconciliation path exists unchanged since revision 09 and was exercised in the N rehearsal [N05]. Severity: NOTE.

**Case A3: the replace itself fails.** The run ends failed and cannot continue normally. Every other disk write in the run has the same consequence; this is not a risk specific to revision 11. Severity: NOTE.

**Rejected alternative:** writing the exit code to a separate evidence file before the replace. The window moves rather than disappears, and the change would re-open rehearsed code for diagnostic evidence only.

**Which step does not hold?** If you hold that one of A1–A3 lets an access go unrecorded, be counted twice, or lets an unverified result enter the statistics, name the line and the sequence of events.

## 3 Scope

```access
READ   | pc | T5\cl817_cl286_release_b3_p6
READ   | pc | T5\cl837_cl286_gate_cl835_review
READ   | pc | T5\cl835_cl286_rev11_final_confirm
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate
WRITE  | pc | T5\cl838_cl286_rebuttal_b3r5
FORBID | pc | T5\cl149_seed2_usability_gate
FORBID | pc | T5\cl835s_cl286_rev11_confirm_judgement
```

You may open the file named `cl286_truth.py` in the revision 11 candidate; it is code, not label data [N06]. No server connection; no production entry point. Stop and ask if the governing texts contradict each other or you need a file outside the list.

## 4 Delivery

Create `D:\Codex\2026-10-23\task-5\cl838_cl286_rebuttal_b3r5\REVIEW_CL838.md`: an answer to each of the two questions with severity (MUST / SHOULD / NOTE), file:line, the concrete trigger and whether an access is spent; then an overall CONFIRM or REVISE. Attach your tool-call scope record. Then stop. The check discipline is the one attached to CL835, section 7 [C06].

SUPERSEDED-OK SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r4.md bound on purpose as the version r5 replaces, for comparison

```claims
N01 | nocode | scope of approval by sending
N02 | nocode | the user's ruling of 2026-11-20 12:42 that uncertain accesses count toward the 15, quoted in this session's handoff summary
N03 | nocode | reviewer's statement: the registered analyses (noise-control registration section 5 and addendum 04 D1-D5) use scored results and raw gains, not child exit codes
N04 | nocode | revision 11 cl286_truth.py lines 1016-1021: a recovered role is loaded from actual.json, its result file is checked against resume_result_sha256 and its products are verified; read on the device at 12:46 and 13:03; the file name contains a protected word, so the commit gate cannot bind it
N05 | nocode | revision 11 cl286_truth.py lines 355-371 (reconcile_accesses) and 821-825 (interrupted_receipt); revision 11 differs from revision 09 r1 only in child_role and three lines in run
N06 | nocode | reading permission given by this dispatch
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl835_cl286_rev11_final_confirm\REVIEW_CL835_REV11_CONFIRM.md | cc0c8ea107016406c5f4ececcdec5e36a14871dd67e0f649af14d1e1ec314f5b
C03 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md | 00f81fdd52926f4ae7f6d82eb8369e6c1318c15966947553f2d3c5669613b15f
C04 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r4.md | e463f6df2a3fdf7d10b099d92eaeee2e7c1c81c44806950394e28cf6ee2f2613
C05 | sha | T5\cl837_cl286_gate_cl835_review\GATE_CL837_CL835_REVIEW.md | e24c1a4265bfd12e51e5cc669a8bf3f3b875964ce958861531bdb8e01dea3de0
C06 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
