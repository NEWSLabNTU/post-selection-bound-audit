# Dispatch CL939 · confirmation of the changed sentences: held-out supplement r10, version page r7

Tier 1 - Document-only check before the owner decides on a freeze. A wrong sentence missed here would be frozen and pushed with a timestamp; the check itself is redoable.
Action: read-only
Written 2026-12-05 01:09 by the coordinating session 科研（2）. Recipient: session 「AutoBot WOMD读真值审查」 (Codex). Research-core current release, commit gate v5. [N01]

Sending condition: the owner (2026-12-05 00:53) asked for the check to continue until a round finds nothing wrong. His forwarding this file is his request. [N01]

Inputs: the files in the access block. Writes: one check record in a new folder of your own under T5. Downstream: the owner's ruling on freezing held-out registration v1.1. Spend: no server, no labels. [N01]

```access
READ   | pc | T5\cl937_keyan2_heldout_v1_1_candidates_r10
READ   | pc | T5\cl935_keyan2_heldout_v1_1_candidates_r9
READ   | pc | T5\cl938_keyan2_gate_whole_document_check
READ   | pc | T5\cl936_autobot_document_review
READ   | pc | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md
READ   | pc | T5\cl903_gate_cl900_delivery
READ   | pc | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt
READ   | pc | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl934s_keyan2_sealed_prior
FORBID | pc | T5\cl928s_keyan2_sealed_prior
FORBID | pc | T5\cl915s_keyan2_sealed_prior
FORBID | pc | T5\cl905s_keyan2_sealed_prior
FORBID | 241 | *
```

Protected paths: section 1 of the coordinating handoff applies in full [C06], with no exception. Name the folder for this round's record without any of these words: truth, sealed, confirmation, judgement. [N01]

## 1 State

Your whole-document record [C05] found six sentences to change and two it could not verify; the erratum draft r4 had no wrong item and is not part of this round. The coordinator accepted all six replacements and gated the result [C07]. The files are now supplement r10 [C01] and version page candidate r7 [C02]. Each header lists every change against the version you checked in full (supplement r9 [C03], version page r6 [C04]); the coordinator verified those lists by a line difference.

Two of the changed sentences in the supplement are the coordinator's own text and have not been read by anyone else:

1. Section 6, paragraph "7b 之前": the sentence about the second displacement now says it is not in the delivered dev result, in place of the universal negative you could not verify.
2. Section 9 item 1, last sentence: it now states separately that dev has whole-arm increments of S on the corrected baseline, with the ledger line as source, and that the drafter and the coordinator did not find a dev reading of this share decomposition on the corrected baseline and did not enumerate all dev products.

One replacement was applied with a retained clause: in section 3 the original closing clause on wording staying within section 4 of the frozen registration was kept after your three sentences.

## 2 Task

Compute the difference of each file against the earlier version yourself. For every changed or added sentence, including the two header paragraphs and the changed claims lines: is it true, is it supported by the source it cites, does it conflict with another sentence of the same file, with the other file, or with the frozen held-out registration [C08]. For the header paragraphs also check that the list of changes equals the actual difference.

Sentences unchanged since your whole-document record are out of scope.

## 3 Workflow

1. Step 0: digests equal the claims below; the receipts beside the two files end in PASS.
2. Owner's words: from the ledger snapshot [C09]; messages of 2026-12-05 00:08 and later are after the snapshot and are recorded as "cannot verify from permitted files", not as wrong.
3. A session's statement about what it itself read, did or found is recorded as that session's own statement, not as wrong, unless a permitted file contradicts it.
4. A statement you cannot verify from the permitted files is recorded as "cannot verify" with the reason. Do not guess.
5. One table: sentence, source file and line, result.

## 4 What not to do

- Do not edit any file. Give an exact replacement sentence, in Chinese, for an item that is wrong, and for nothing else.
- No stylistic rewrites, no added caveats, no softening of a correct sentence, no new sections, no new checks or scripts. A sentence that is true but could be worded better is correct.
- Do not reopen the design, the registered definitions, the bands, the reading rules, the checks or the thresholds.
- Do not open the access logs or any sealed prior.
- If this dispatch contradicts a governing file, report the contradiction and stop. If something is unclear, ask through the owner.

## 5 Deliverable

One check record whose first line is VERDICT: NO WRONG ITEM or VERDICT: WRONG ITEMS FOUND; the table; replacement sentences for wrong items; a reading list; a claims block; commit gate v5 passed. Then stop. [N01]

```claims
C01 | sha | T5\cl937_keyan2_heldout_v1_1_candidates_r10\CANDIDATE_CL937_HELDOUT_SUPPLEMENT_DISPLACEMENT_r10.md | c9dd426efd4b436ee34362af35cfafb7f61db056f3464a67f903e9f0e71299c9
C02 | sha | T5\cl937_keyan2_heldout_v1_1_candidates_r10\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r7.md | 3d4ab58c7a0e633df9f9bf58e5c10e5aa32d79c2a61d621720c9bd204824e8ac
C03 | sha | T5\cl935_keyan2_heldout_v1_1_candidates_r9\CANDIDATE_CL935_HELDOUT_SUPPLEMENT_DISPLACEMENT_r9.md | 292a4c7837bc957a21e3d566274090a407612a73d120b525e8a5de9a23cd2754
C04 | sha | T5\cl935_keyan2_heldout_v1_1_candidates_r9\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r6.md | 676655c8e505967a1187f85e664eb79d87b59a2565ed4e9dc8e933e7a48b37e5
C05 | sha | T5\cl936_autobot_document_review\CHECK_CL936_WHOLE_DOCUMENT.md | d5f1b0ea38247c7c79e95770e8a41a4f2f734f261c45a3d3431e74688550d0ab
C06 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
C07 | sha | T5\cl938_keyan2_gate_whole_document_check\GATE_CL938_WHOLE_DOCUMENT_CHECK.md | 4874414391e423d0e663e95d25980acf3bd9cb21cd594b09fa8cfae8d68b14cb
C08 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C09 | sha | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 85f8060c4f05529db746a8b35e236f2e2baa9a33db2fc698e6668beeb2cb03ba
N01 | nocode | Scope, task, workflow and limits of a document check; no assertion about code behaviour
```
