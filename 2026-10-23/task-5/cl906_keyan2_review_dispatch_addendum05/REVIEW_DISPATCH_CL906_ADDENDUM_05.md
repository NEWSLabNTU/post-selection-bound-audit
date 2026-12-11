# Review dispatch CL906 · cross-family final review of WOMD registration addendum 05 (candidate)

Tier 1 - Document-only review before the owner freezes a registration addendum. A missed defect would leave a post-read descriptive quantity wrongly defined with no chance to change it after the WOMD read; the review itself is redoable.
Action: read-only
Written 2026-12-04 21:13 by the coordinating session 科研（2）. Recipient: session 「AutoBot WOMD读真值审查」 (GPT side; the candidate was drafted on the Claude side). Research-core current release, commit gate v5. [N01]

Sending condition: the owner forwarding this file to you is his request for the review. One round. [N01]

Inputs: the files in section 1. Writes: one review record in a new folder of your own under T5. Downstream: the owner's freeze ruling, timestamp and push of addendum 05 before reader release. Spend: no server, no labels. [N01]

```access
READ   | pc | T5\cl905_keyan2_womd_addendum05_candidate
READ   | pc | T5\cl904_registration_supplement_displacement_r2
READ   | pc | T5\cl902_keyan2_reply_displacement_draft
READ   | pc | T5\cl903_gate_cl900_delivery
READ   | pc | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md
READ   | pc | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
READ   | pc | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35
READ   | pc | T5\cl436_womd_reader_implementation\s12\stage\dev33\cl298
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl871_handoff_autobot_womd_access_review\reviewer_prior_01
FORBID | pc | T5\cl905s_keyan2_sealed_prior
FORBID | 241 | *
```

Protected paths: the rules of section 1 of the coordinating handoff apply in full [C08]. The coordinator's own sealed prior for this review is in a folder you do not open. [N01]

## 1 What is under review

The candidate text [C01]. In the candidate folder two receipts exist; the valid one is the later receipt, whose name ends in 2; the first records a refused draft that was never handed over. [N01]

It registers descriptive secondary quantities computed after the three seed reads and the joint step, from products the signed reader already keeps on 241 plus the original prediction ledgers. It claims to change no frozen text, no arm, endpoint, state rule or band level, and no reader byte [C03][C04][C05]. Its source draft and design page come from session 「模态翻转做强」 [C02][C06]; the coordinator's fact note that led to the displacement definition is [C07]. [N01]

## 2 Questions

Science first. Engineering suggestions that do not change a registered number or a reading are not wanted. [N01]

1. Does any sentence of the candidate contradict addendum 04, reader spec v0.3 or signed amendment 02 r5, or require a reader output that those do not keep? Check in particular the two increment columns, the action-row sentinel, the pooling order and the band matrix against the cited lines.
2. Is the inequality in definition 4 correct for x′ as the kernel realises the S(F0) gain, and is the candidate right that it does not hold for x?
3. For each of the three checks in section 4 of the candidate: can it fail when the property it protects is false? Name a pipeline fault that would pass all three and still give a wrong V′ or V.
4. Do the six reading sentences say more than V′ or V can support? The known gap is disclosure 2 (scenes where the N6 correction is large). State whether the wording for x is acceptable with that gap disclosed, or what minimal wording change is needed.
5. Is anything the post-read script would write a disclosure problem under spec v0.3 lines 437 to 439 (per-seed tables, the four-cell table, the placebo)?
6. Does freezing this addendum as a separate file disturb what reader release binds as the scientific freeze? If the release check enumerates registration files, name the line.
7. Anything else that would make the frozen text unexecutable or ambiguous after the read (ties, empty A, fewer than two passing seeds, a seed with no acted scene).

## 3 Deliverable

One review record whose first line is VERDICT: FREEZABLE, FREEZABLE AFTER MUST-FIX, or NOT FREEZABLE; then answers 1 to 7 with file and line; each must-fix as the exact replacement sentence; a reading list (read in full, read in part with line ranges, not read); a claims block; commit gate v5 passed. Then stop. Do not edit the candidate. If a governing file contradicts this dispatch, report the contradiction and stop. If a question is unclear, ask through the owner; do not guess. [N01]

```claims
C01 | sha | T5\cl905_keyan2_womd_addendum05_candidate\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE.md | db147a939268c186a48763c152dad0400c4b750220a129f0d8806146a71f34d5
C02 | sha | T5\cl904_registration_supplement_displacement_r2\DRAFT_CL904_REGISTRATION_SUPPLEMENT_DISPLACEMENT_r2.md | 18e0d1e854a231502a38c01f2d3815e8bd36c32f46c60578b012692c9205f8a9
C03 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C04 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C05 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C06 | sha | T5\cl904_registration_supplement_displacement_r2\DESIGN_CL904_DISPLACEMENT_SHARE_20261204.md | a3f0c4affae88573e55267ada652924c191d65201c633c395e777702d5a3c912
C07 | sha | T5\cl902_keyan2_reply_displacement_draft\REPLY_CL902_DISPLACEMENT_DRAFT_FACTS.md | 01647040079fd3d1a12e90673eac4756b189a698ccf2921b63d43ed544f3a9b1
C08 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
N01 | nocode | Scope, questions and deliverable of a document review; no assertion about code behaviour
```
