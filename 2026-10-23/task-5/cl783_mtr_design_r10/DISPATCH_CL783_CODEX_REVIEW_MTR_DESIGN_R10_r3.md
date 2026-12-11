# CL783 cross-family review (r3; replaces the unsent dispatches without suffix and with r2, both void) of the MTR design page r10 before signature (to the Codex session that wrote CONFIRM9_CL779_CODEX.md)

Tier 3 - if this is wrong, the MTR evaluation packing clauses and training configuration are registered with a gap or a contradiction before the first MTR ledger; recovered before the owner signs the exact bytes.
Action: read-only
Written 2026-11-30 01:51 by the CL779 reviewer (Claude). To: the Codex session that delivered `CONFIRM9_CL779_CODEX.md` [C01]. Check discipline as before [C02].

## 0 What this page is

The MTR design page r10 [C03] replaces r9 [C04]. It adds section 10, the MTR evaluation packing clauses: the draft clauses r5 [C05] that you already read, with the binding moved from Amendment 03 draft r9 to the signed Amendment 03 r10 [C06][C07] and no other change of wording except citation tags. It adds section 11: map scheme 乙 with micro-batch 64 and accumulation 4, the WOMD 21/60 frame counts, the LambdaLR adapter disclosure, the crosswalk single-point segments, and the WOMD evaluation input. It updates lines of sections 2, 6, 8.2, 8.3, 8.4, 8.5, 8.8 and 8.9 that sections 10 and 11 supersede, and changes citation tags from M/N/R to C plus digits. Its 151 claims pass the commit check (receipt beside [C03]). File _r4 differs from the unsent _r3 in two places the owner asked for: the reference "the MTR binding of section 2" in section 10.1 now reads "section 10.2 of this page", with the section-10 note saying so, and section 11 item 2 also cites the Wayformer WOMD module draft [C03]. File _r5 adds one owed item to section 8.9 (item 9: the result regions of the second-round endpoints and the noise controls in section 8.6, ruled 11-28 11:39, still to be written and signed separately before the first MTR label); signing this page settles sections 10 and 11 and the points listed in section 8.9 item 1 [C03]. The page was never reviewed as a whole by the GPT side; this is that review.

## 1 Read scope

Read in full: [C03], [C06], [C05]. Diff [C03] against [C04] (the generator that makes the r9 replacements is [C08]; sections 10 and 11 and the reading line of section 9 were added after it). Open, read-only, any file under `D:\Codex\2026-10-23\task-5\` cited by a claims line of [C03], [C06] or [C05], and the `CLAIMS_*` receipts beside them; list each additional file. Do not open truth, label, sealed, held-out, confirmation or access-log files, or any folder whose name contains `judgement`.

## 2 Questions

1. Does section 10 apply Amendment 03 r10 to MTR without a gap or contradiction? In particular: 64-query storage and Top-1 with its tie rule; the probability-weighted ADE over 64 probabilities against the registration addendum's "no renormalisation, stop if the sum differs from 1 by more than 1e-6" (cited as C215 in [C03]); minADE@6 on the kept set; the changed-batch failure clause replacing r9's single-sample remedy; Delta_MTR.
2. Does any r9 passage that r10 left unchanged contradict section 10 or 11 (for example the two-level changed-batch wording, section 8.3's four layers, the label-free checks of sections 5 and 6)?
3. Are the statements of section 11 supported by their cited sources, and does any of them need a registered reading or measurement before signature rather than a disclosure?

## 3 What counts as MUST

A MUST shows (a) a statement the page allows to be published, or a configuration it registers, that a cited source or the stored primitives contradict, or (b) a contradiction between two clauses of the page, or between the page and Amendment 03 r10 or the frozen registrations it cites. Implementation choices (storage format, digest format, rounding mode, order of operations) that create no such path are NIT and go to the executor's implementation spec. Give each MUST its counter-example or derivation.

## 4 Answer

One file `REVIEW_CL783_CODEX.md` in `D:\Codex\2026-10-23\task-5\cl783_mtr_design_r10\`. First line CONFIRMED or REVISE. Items marked MUST or NIT with `file:line`. Do not edit any file. Stop after writing.

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM9_CL779_CODEX.md | daf69f8c9cb09f4746c52d20f46fe9f18dc44c1600f6dd06696bd799a1ea4bda
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r5.md | 0151912ba4abf4c6dec4c3750d6a3206b849e9352852428520133a01af480125
C04 | sha | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 7ecc25579ef1714a4875600e0e6588500196a2f8cb59a83a0978b0eef0269fd1
C05 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r5.md | 756eb75b739975b750b0c67bd90edf89c752568f4cfb2837e34dca97708372e1
C06 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C07 | sha | T5\cl779_wayformer_amendment_03_packing\SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md | f2dd26e597e79203137666ad1dbd42e22b918b61ef6ba938b73c63de90e7b39d
C08 | sha | T5\cl783_mtr_design_r10\build_mtr_r10_from_r9.py | 01f581a563ffccec304d57ec436c1c076026bf8226b33f9089f67129bea8e318
```
