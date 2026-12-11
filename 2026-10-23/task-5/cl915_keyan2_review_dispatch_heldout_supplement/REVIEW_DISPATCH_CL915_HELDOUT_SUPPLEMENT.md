# Review dispatch CL915 · cross-family final review of the nuPlan held-out registration supplement (displacement share), draft r2

Tier 1 - Document-only review before the owner freezes a registration supplement. A missed defect would leave a held-out descriptive quantity wrongly defined with no chance to change it after the single label connection; the review itself is redoable.
Action: read-only
Written 2026-12-04 23:23 by the coordinating session 科研（2）. Recipient: session 「AutoBot WOMD读真值审查」 (GPT side; the draft was written on the Claude side). Research-core current release, commit gate v5. [N01]

Sending condition: the owner forwarding this file to you is his request for the review. One round. [N01]

Inputs: the files in section 1. Writes: one review record in a new folder of your own under T5. Downstream: the owner's freeze ruling, then timestamp and push before the held-out approval step (called 7b in the registration). Spend: no server, no labels. [N01]

```access
READ   | pc | T5\cl914_heldout_supplement_displacement_r2
READ   | pc | T5\cl913_keyan2_gate_heldout_supplement_draft
READ   | pc | T5\cl911_keyan2_note_heldout_displacement_supplement
READ   | pc | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
READ   | pc | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md
READ   | pc | T5\cl910_keyan2_known_defect_addendum05_receipt
READ   | pc | T5\cl903_gate_cl900_delivery
READ   | pc | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl915s_keyan2_sealed_prior
FORBID | pc | T5\cl905s_keyan2_sealed_prior
FORBID | 241 | *
```

Protected paths: the rules of section 1 of the coordinating handoff apply in full [C07]. No held-out (confirmation) list, data or result is opened or listed; the frozen registration text is not protected. The coordinator's sealed priors are in folders you do not open. The frozen WOMD addendum 05 has a known REFUSE receipt beside it; use the known-defect note for its step 0 [C06]. [N01]

## 1 What is under review

The supplement draft r2 [C01] and its design page [C02], written by session 「模态翻转做强」 after the coordinator's gate [C03]. It adds descriptive secondary quantities to the frozen held-out registration [C04] for the three AutoBot systems, mirroring the frozen WOMD addendum 05 [C05] with four held-out-specific differences: everything that defines the groups is sealed before labels are connected; the unit is the vehicle-day with the registered three-level weights; two nominal 98.75% bands, extended by name to three new items in a separate batch call; readings are made against zero, under the registration's wording rules. It also registers a second displacement (distance between the S and N6 outputs) on the windows where S acted. [N01]

## 2 Questions

Science first. Engineering suggestions that change no registered number or reading are not wanted. [N01]

1. Does any sentence of the draft contradict the frozen held-out registration, or carry a WOMD rule over to the held-out set that the registration does not support? Check in particular the weights, the three-system mean rule, the band scope and batch rule, the reading cases and the display threshold against the cited lines, and read the sections of the registration the coordinator did not read (5, 6, 7, 10 and most of 11).
2. Section 7 of the draft: the registration says changes are issued as a new version with a revision log. Is a separately frozen supplement that changes no existing text compatible with that sentence and with what the approval step binds, or must a v1.1 be issued? Give the line.
3. The second displacement. Are both inequalities in definition 5 correct as the registration defines the S and N6 outputs? Is restricting V″ to windows where S acted the right population for the sentence in section 1, and is gating its reading on the new banded quantity C_x sound? State any fault in that choice or a better one.
4. The extra band batch (three items, new stream of the registered seed, signatures as registered). Does it leave every frozen catalogue item, index bundle and reading unchanged? Is the anchor check in section 6 item 4 able to fail when pairing or weights are wrong, and is its treatment of the day-level band acceptable?
5. For each of the six checks: can it fail when the property it protects is false? Name a pipeline fault that passes all six and still gives a wrong V′ or V″.
6. Do the reading sentences and the three fixed English sentences say more than the quantities support under the registration's closed-inference wording?
7. Is the list of items sealed before labels complete for everything the readings depend on, and does anything in it or in the report list conflict with the registration's disclosure and display rules?
8. Anything else that would make the frozen text unexecutable or ambiguous after labels are connected (ties, empty sets, unavailable bands, a system missing).

## 3 Deliverable

One review record whose first line is VERDICT: FREEZABLE, FREEZABLE AFTER MUST-FIX, or NOT FREEZABLE; then answers 1 to 8 with file and line; each must-fix as the exact replacement sentence in the language of the draft; a reading list (read in full, read in part with line ranges, not read); a claims block; commit gate v5 passed. Then stop. Do not edit the draft. If a governing file contradicts this dispatch, report the contradiction and stop. If a question is unclear, ask through the owner; do not guess. [N01]

```claims
C01 | sha | T5\cl914_heldout_supplement_displacement_r2\DRAFT_CL914_HELDOUT_SUPPLEMENT_DISPLACEMENT_r2.md | fde8a69c1b562020eae0b1892d36ce7254ef4f9ee1bef1cd0ff56a98d3b57f2e
C02 | sha | T5\cl914_heldout_supplement_displacement_r2\DESIGN_CL914_HELDOUT_DISPLACEMENT_SHARE_20261204_r2.md | 1abca070e10acc2e02215b6330f1277b8e820c2aa8cca90d1c12ad41720669ef
C03 | sha | T5\cl913_keyan2_gate_heldout_supplement_draft\GATE_CL913_HELDOUT_SUPPLEMENT_DRAFT.md | c18f639fb78ca9c32094f712614dcbca3f66ce6998cdc3fa4bea7b55624a56aa
C04 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C05 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C06 | sha | T5\cl910_keyan2_known_defect_addendum05_receipt\KNOWN_DEFECT_CL910_ADDENDUM_05_FROZEN_RECEIPT.md | 95cfdafcf96119ef648e80171387d426b7a9faf67088fbec448c65fb5a3d4ef8
C07 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
N01 | nocode | Scope, questions and deliverable of a document review; no assertion about code behaviour
```
