# Dispatch CL923 · independent check of erratum 01 (draft) to the frozen WOMD addendum 05

Tier 1 - Document-only check before the owner decides on an erratum. A missed or newly introduced error would be pushed with a timestamp and could not be withdrawn; the check itself is redoable.
Action: read-only
Written 2026-12-05 00:26 by the coordinating session 科研（2）. Recipient: session 「AutoBot WOMD读真值审查」 (Codex). Research-core current release, commit gate v5. [N01]

Sending condition: the owner (2026-12-05 00:23) did not approve the erratum because it may itself contain errors, and asked for this check. His forwarding this file is his request. [N01]

Inputs: the files in the access block. Writes: one check record in a new folder of your own under T5. Downstream: the owner's decision on the erratum, then a timestamp push before reader release. Spend: no server, no labels. [N01]

```access
READ   | pc | T5\cl921_keyan2_erratum01_womd_addendum05_draft
READ   | pc | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md
READ   | pc | T5\cl910_keyan2_known_defect_addendum05_receipt
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\RESULTS_CL900.json
READ   | pc | T5\cl902_keyan2_reply_displacement_draft
READ   | pc | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt
READ   | pc | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl915s_keyan2_sealed_prior
FORBID | pc | T5\cl905s_keyan2_sealed_prior
FORBID | 241 | *
```

Protected paths: section 1 of the coordinating handoff applies in full [C07]. The frozen addendum has a known REFUSE receipt beside it; use the known-defect note for its step 0 [C06]. [N01]

## 1 Background

The frozen WOMD addendum 05 [C01] is pushed and cannot be changed. The coordinator found four inaccurate sentences in its sections 6 and 7 and drafted erratum 01 [C02]. Cause, in the coordinator's words: numbers were taken from another session's gate record instead of the executor's original report; one advisory reason was written as an owner ruling; one unverified fact was written as a statement. [N01]

## 2 Task

Two things, nothing else. [N01]

A. Check the erratum draft sentence by sentence. For each of its four items: is the quoted original sentence really in the frozen file at the cited line; is the cited source value right [C03][C04]; is the corrected sentence true, complete and no stronger than its source; are interval ends rounded outward. Check section 3 (cause) and section 4 (push) for anything false.

B. Look for further factual errors in the frozen addendum 05 that the erratum does not list. Scope: every numeric literal, every sentence that attributes something to the owner, and every sentence that states a status or a past event, in the whole frozen file. Sections 2 to 5 (definitions, bands, readings, checks) were reviewed by you in CL906; do not re-review their design; check the factual items just named and nothing more.

## 3 Workflow

1. Step 0: digests of the erratum draft and of the frozen file equal the claims below; the erratum's receipt ends in PASS.
2. Numbers: read them from the executor's original report or results file [C03], never from a gate record, a design page or the coordinator's text.
3. Owner rulings: read the owner's words in the ledger snapshot [C05]. The entries for 2026-12-04 16:03, 19:13, 20:34 and 21:02 are at lines 4459, 4609, 4635 and 4658. When unsure about any other ruling or status, search the snapshot before deciding; the snapshot ends at 2026-12-05 00:10.
4. A statement you cannot verify from the permitted files is recorded as "cannot verify" with the reason. Do not guess, and do not replace it with a weaker sentence of your own.
5. Record every item in one table: sentence or number, source file and line, result (correct, wrong, cannot verify).

## 4 What not to do

- Do not edit the erratum draft or any other file. Give an exact replacement sentence, in Chinese, for an item that is wrong, and for nothing else.
- No stylistic rewrites, no added caveats, no softening of a sentence that is correct, no new sections. A correct sentence stays as it is.
- No proposals to change registered definitions, readings, checks or the reader. No new tests or scripts.
- Do not open the two access logs. Item 4 of the erratum says the coordinator did not verify the access log; say whether the permitted files support the corrected sentence, and stop there.
- If this dispatch contradicts a governing file, report the contradiction and stop. If something is unclear, ask through the owner; do not guess.

## 5 Deliverable

One check record whose first line is VERDICT: ERRATUM CORRECT, ERRATUM NEEDS FIXES, or FURTHER ERRORS FOUND; the table of section 3 item 5; replacement sentences for wrong items; a reading list (read in full, read in part with line ranges, not read); a claims block; commit gate v5 passed. Then stop. [N01]

```claims
C01 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C02 | sha | T5\cl921_keyan2_erratum01_womd_addendum05_draft\ERRATUM_01_DRAFT_WOMD_ADDENDUM_05.md | b62ad8cbddc88aa60312ccdd9a45188e08cc8d5fa7dfd359a66ac99d01655c5e
C03 | sha | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f
C04 | sha | T5\cl900_excess_over_displacement_bands\exec\RESULTS_CL900.json | 964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8
C05 | sha | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 85f8060c4f05529db746a8b35e236f2e2baa9a33db2fc698e6668beeb2cb03ba
C06 | sha | T5\cl910_keyan2_known_defect_addendum05_receipt\KNOWN_DEFECT_CL910_ADDENDUM_05_FROZEN_RECEIPT.md | 95cfdafcf96119ef648e80171387d426b7a9faf67088fbec448c65fb5a3d4ef8
C07 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
N01 | nocode | Scope, task, workflow and limits of a document check; no assertion about code behaviour
```
