# Dispatch CL934 · whole-document check before freeze: held-out supplement r8, version page r5, erratum 01 draft r4

Tier 1 - Document-only check before the owner decides on two freezes. A wrong sentence missed here would be frozen and pushed with a timestamp; the check itself is redoable.
Action: read-only
Written 2026-12-05 00:56 by the coordinating session 科研（2）. Recipient: session 「AutoBot WOMD读真值审查」 (Codex). Research-core current release, commit gate v5. [N01]

Sending condition: the owner (2026-12-05 00:53) asked for the check to continue until a round finds nothing wrong. His forwarding this file is his request. [N01]

Inputs: the files in the access block. Writes: one check record in a new folder of your own under T5. Downstream: the owner's rulings on freezing held-out registration v1.1 and on pushing the erratum. Spend: no server, no labels. [N01]

```access
READ   | pc | T5\cl933_keyan2_heldout_v1_1_candidates_r8
READ   | pc | T5\cl926_keyan2_heldout_supplement_candidate_r6
READ   | pc | T5\cl927_keyan2_erratum01_draft_r2
READ   | pc | T5\cl932_keyan2_gate_check_of_cl928
READ   | pc | T5\cl925_keyan2_gate_recheck_and_erratum_check
READ   | pc | T5\cl924_recheck_heldout_r5
READ   | pc | T5\cl923_autobot_independent_check
READ   | pc | T5\cl917_heldout_supplement_displacement_r3
READ   | pc | T5\cl919_keyan2_heldout_supplement_candidate_r4
READ   | pc | T5\cl920_keyan2_heldout_supplement_candidate_r5
READ   | pc | T5\cl916_keyan2_gate_review_heldout_supplement
READ   | pc | T5\cl918_keyan2_confirm_heldout_supplement_r3
READ   | pc | T5\cl915_autobot_independent_review
READ   | pc | T5\cl903_gate_cl900_delivery
READ   | pc | T5\cl902_keyan2_reply_displacement_draft
READ   | pc | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
READ   | pc | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\RESULTS_CL900.json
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

Protected paths: section 1 of the coordinating handoff applies in full [C06]. You may read your own earlier record for dispatch CL928; this dispatch does not bind it because its folder name contains a protected word and the commit gate refuses the path. Name the folder for this round's record without any of these words: truth, sealed, confirmation, judgement. [N01]

## 1 State

Your CL928 record found three wrong items; the coordinator accepted all three and applied your replacement sentences [C05]. The files are now: supplement r8 [C01], version page candidate r5 [C02], erratum draft r4 [C03]. Each header lists every change against the version you last checked (supplement r6 [C04], version page r3, erratum r2), and the coordinator verified those lists by a line difference. Versions r7, version page r4 and erratum r3 existed for a few minutes and are void; do not read them.

## 2 Task

One pass over the whole of each of the three files, sentence by sentence, including the header paragraphs, the history and reading-list paragraphs of supplement section 0, every disclosure item, the version page sections, and the description text of every claims line. For each sentence that states a fact, a number, a count, an attribution, a status, a past event, or a relation to another document, decide: correct, wrong, or cannot verify.

Also check internal consistency: between two sentences of one file; between the supplement and the version page (the revision log lists every addition the supplement makes, and nothing the supplement does not make); between each header's list of changes and the actual difference against the earlier version; between the supplement and the frozen held-out registration [C07].

Out of scope: the design of the registered quantities, the bands, the reading rules, the checks and the thresholds that you reviewed in CL915 and confirmed in CL928. If you believe a sentence makes one of them wrong, say which and why; do not propose alternatives.

## 3 Workflow

1. Step 0: digests equal the claims below; the receipts beside the three files end in PASS.
2. Numbers: from the executor's original report or results file, never from a gate record or the coordinator's text.
3. Owner's words: from the ledger snapshot [C08]. Messages of 2026-12-05 00:08 and later are after the snapshot; a sentence that depends on them is recorded as "cannot verify from permitted files", not as wrong.
4. A session's statement about what it itself read or did is recorded as that session's own statement, not as wrong, unless a permitted file contradicts it.
5. A statement you cannot verify from the permitted files is recorded as "cannot verify" with the reason. Do not guess.
6. One table: sentence, source file and line, result.

## 4 What not to do

- Do not edit any file. Give an exact replacement sentence, in Chinese, for an item that is wrong, and for nothing else.
- No stylistic rewrites, no added caveats, no softening of a correct sentence, no new sections, no new checks or scripts.
- A sentence that is true but could be worded better is correct.
- Do not open the access logs or any sealed prior.
- If this dispatch contradicts a governing file, report the contradiction and stop. If something is unclear, ask through the owner.

## 5 Deliverable

One check record whose first line is VERDICT: NO WRONG ITEM or VERDICT: WRONG ITEMS FOUND; the table; replacement sentences for wrong items; a reading list (read in full, read in part with line ranges, not read); a claims block; commit gate v5 passed. Then stop. [N01]

```claims
C01 | sha | T5\cl933_keyan2_heldout_v1_1_candidates_r8\CANDIDATE_CL933_HELDOUT_SUPPLEMENT_DISPLACEMENT_r8.md | 72cc2e230cd763c5fc5da81321aa3f53da66e47c721a27ac649c010bb40af3cb
C02 | sha | T5\cl933_keyan2_heldout_v1_1_candidates_r8\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r5.md | f43795d3a7f3b20bfbe5e360348fa3f15286943659f9ec256c6d4735598822bf
C03 | sha | T5\cl933_keyan2_heldout_v1_1_candidates_r8\ERRATUM_01_DRAFT_r4_WOMD_ADDENDUM_05.md | 90babd4b9d554a4e720bb55d2432638280a6517e4b82d203fb3d9266748cc727
C04 | sha | T5\cl926_keyan2_heldout_supplement_candidate_r6\CANDIDATE_CL926_HELDOUT_SUPPLEMENT_DISPLACEMENT_r6.md | 9506741fa9c61f3074e11b6fa936f94d2efde611e0dd2d57cd7c9bbc443e6b21
C05 | sha | T5\cl932_keyan2_gate_check_of_cl928\GATE_CL929_CHECK_OF_CL928_v2.md | 893e18ecaaf9e0fa865d4e9f1147e99e78532f0c4ccb70d79b162af217754931
C06 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
C07 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C08 | sha | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 85f8060c4f05529db746a8b35e236f2e2baa9a33db2fc698e6668beeb2cb03ba
N01 | nocode | Scope, task, workflow and limits of a document check; no assertion about code behaviour
```
