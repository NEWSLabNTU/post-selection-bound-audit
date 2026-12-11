# Dispatch CL928 · confirmation check of the changed sentences: held-out supplement r6, version page r3, erratum 01 draft r2

Tier 1 - Document-only check before the owner decides on two freezes. A wrong sentence missed here would be frozen and pushed with a timestamp; the check itself is redoable.
Action: read-only
Written 2026-12-05 00:44 by the coordinating session 科研（2）. Recipient: session 「AutoBot WOMD读真值审查」 (Codex). Research-core current release, commit gate v5. [N01]

Sending condition: the owner (2026-12-05 00:43) asked for one more check round before ruling on the freeze. His forwarding this file is his request. [N01]

Inputs: the files in the access block. Writes: one check record in a new folder of your own under T5. Downstream: the owner's rulings on freezing held-out registration v1.1 and on pushing the erratum. Spend: no server, no labels. [N01]

```access
READ   | pc | T5\cl926_keyan2_heldout_supplement_candidate_r6
READ   | pc | T5\cl920_keyan2_heldout_supplement_candidate_r5
READ   | pc | T5\cl927_keyan2_erratum01_draft_r2
READ   | pc | T5\cl921_keyan2_erratum01_womd_addendum05_draft
READ   | pc | T5\cl924_recheck_heldout_r5
READ   | pc | T5\cl925_keyan2_gate_recheck_and_erratum_check
READ   | pc | T5\cl923_autobot_independent_check
READ   | pc | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
READ   | pc | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md
READ   | pc | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt
READ   | pc | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl928s_keyan2_sealed_prior
FORBID | pc | T5\cl915s_keyan2_sealed_prior
FORBID | pc | T5\cl905s_keyan2_sealed_prior
FORBID | 241 | *
```

Protected paths: section 1 of the coordinating handoff applies in full [C10]. The coordinator's sealed prior for this round sits in a forbidden folder and is not to be opened; its digest is given to the owner in the same message as this dispatch. [N01]

## 1 What changed and who wrote it

- Held-out supplement: r5 [C02] became r6 [C01]. The drafting session rechecked r5 against the full frozen held-out registration and gave eight replacement sentences [C05]; the coordinator applied them and gated the result [C06]. You reviewed the supplement design in CL915; the definitions, bands, readings and checks you reviewed are unchanged.
- Version page: candidate r3 [C03] binds r6 and changes three places named in its header.
- Erratum 01: draft r2 [C04] replaces the first draft [C07] after your record [C08]: item 5 is new and uses your replacement text; the correction in item 4 lost its second half; one sentence was removed from section 3; section 4 was reworded as a recommendation.

## 2 Task

A. r6 against r5. Compute the difference yourself. For every changed or added sentence: is it true, is it supported by the source it cites, and does it conflict with any clause of the frozen held-out registration [C09] or with another sentence of r6. Two sentences carry substance and need the closest reading:

1. Section 6, the paragraph on the disposition of the three pre-label checks: a combined pass or fail bit is readable before labels and is placed in the log boundary that step 7b binds for the label-free application entry; an empty acted set counts as pass; on failure the run stops, no labels, no details shown; a fail bit reveals that at least one system's S acted, and this is disclosed (section 9 item 6). Hold it against section 11.6 of the frozen registration (the list of readable log fields and the rule on not reading whether a selected row never acts) and against the sealing order.
2. Section 3, the sentence placing the three newly named items in the branch for newly added two-band contrasts in section 4.3 (cluster band unavailable when the largest corrected variance component is not positive) and not in the zero-width fallback of the original four parameters. Say whether this is what the frozen text already implies for items added by name, or a new choice.

B. Version page r3 against r2, and against r6: the revision log must list every addition r6 makes, including the readable combined bit; the owner's words in section 4 must match the ledger snapshot [C11].

C. Erratum draft r2: items 4 and 5, section 3 and section 4. Items 1 to 3 are unchanged from the draft you checked; do not recheck them.

## 3 Workflow

1. Step 0: digests equal the claims below; the receipts beside r6, the version page and the erratum end in PASS.
2. Owner's words: read them in the ledger snapshot [C11]; his 2026-12-05 00:00 answers are at line 4762. His 00:08 and later messages are after the snapshot; a sentence that depends on them is recorded as "cannot verify from permitted files", not as wrong.
3. Numbers were checked against the original report by two sessions and are out of scope, unless a changed sentence introduces a number.
4. A statement you cannot verify from the permitted files is recorded as "cannot verify" with the reason. Do not guess.
5. One table: sentence, source file and line, result (correct, wrong, cannot verify).

## 4 What not to do

- Do not edit any file. Give an exact replacement sentence, in Chinese, for an item that is wrong, and for nothing else.
- No stylistic rewrites, no added caveats, no softening of a correct sentence, no new sections, no new checks or scripts.
- Do not reopen the supplement's design, the registered definitions, the bands, the reading rules or the thresholds reviewed in CL915. If you believe a changed sentence makes one of them wrong, say which and why.
- Do not open the access logs or any sealed prior.
- If this dispatch contradicts a governing file, report the contradiction and stop. If something is unclear, ask through the owner.

## 5 Deliverable

One check record whose first line is VERDICT: NO WRONG ITEM or VERDICT: WRONG ITEMS FOUND; the table; replacement sentences for wrong items; a reading list (read in full, read in part with line ranges, not read); a claims block; commit gate v5 passed. Then stop. [N01]

```claims
C01 | sha | T5\cl926_keyan2_heldout_supplement_candidate_r6\CANDIDATE_CL926_HELDOUT_SUPPLEMENT_DISPLACEMENT_r6.md | 9506741fa9c61f3074e11b6fa936f94d2efde611e0dd2d57cd7c9bbc443e6b21
C02 | sha | T5\cl920_keyan2_heldout_supplement_candidate_r5\CANDIDATE_CL920_HELDOUT_SUPPLEMENT_DISPLACEMENT_r5.md | 5f279456e6ca423921acaa8a6c88f60f9c087693b5a25c9fa1838dfa53732d1a
C03 | sha | T5\cl926_keyan2_heldout_supplement_candidate_r6\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r3.md | 38fe71f5efd57e8f5a81c9badf8b10cdc0d9f78463c1fa2f12fd7fb721401472
C04 | sha | T5\cl927_keyan2_erratum01_draft_r2\ERRATUM_01_DRAFT_r2_WOMD_ADDENDUM_05.md | d63300b8a33de58c306c747bc12e0d280b47a3da69043b4d1c23c43287449dd9
C05 | sha | T5\cl924_recheck_heldout_r5\RECHECK_CL924_HELDOUT_r5.md | 05a1f1751f157f41332f44005ca194aa61c479517a19b0cf3b9d08bcb5955a0c
C06 | sha | T5\cl925_keyan2_gate_recheck_and_erratum_check\GATE_CL925_RECHECK_AND_ERRATUM_CHECK_v2.md | 0538a9734d711d38299cad32ff937ac88c5bcd99f0c795430424b3324107db02
C07 | sha | T5\cl921_keyan2_erratum01_womd_addendum05_draft\ERRATUM_01_DRAFT_WOMD_ADDENDUM_05.md | b62ad8cbddc88aa60312ccdd9a45188e08cc8d5fa7dfd359a66ac99d01655c5e
C08 | sha | T5\cl923_autobot_independent_check\CHECK_CL923_ERRATUM_01.md | 0d0474263ae146b494b7179ae4d089e334315f9fead91511eb029eacf7a82fdd
C09 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C10 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
C11 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4762 | contains "只要代价不大，就可以登记"
N01 | nocode | Scope, task, workflow and limits of a document check; no assertion about code behaviour
```
