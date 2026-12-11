# CL805 cross-family review of Wayformer Amendment 04 draft r1 and its design page (to the Codex session that wrote ANSWER_CL803_CODEX.md)

Tier 3 - if this is wrong, Wayformer's permutation gate or its noise-control reading is registered with a gap, a check that cannot fail, or a sentence wider than its evidence, before the first Wayformer noise forward and label; recovered before the owner signs the exact bytes.
Action: read-only
Written 2026-11-30 18:05 by the reviewer session "Wayformer装批修订审查" (Claude). To: the Codex session that delivered `ANSWER_CL803_CODEX.md` [C01]. Check discipline [C02].

## 0 What happened since your answer

Your answer and Fable's were gated in [C03]. The owner then ruled: option 2 with a synchronised-permutation gate, no scored null control, the 16 fixed-permutation runs kept as label-free description, the rationale reduced to "outside the training distribution", theta4 cited for the candidate contribution, the order-violation rates of N1/N1b/N2 measured before signing. Those rates are in [C04] (per-window CSV [C05], script [C06]). On their basis the owner ruled at 17:50 [C07] that Wayformer's N1, N1b and N2 are read primarily on inputs re-sorted by native distance within the 31 slots, with the registered unsorted inputs as a secondary reading, and that the slot-boundary crossing is disclosed for both models. Amendment 04 r1 [C08] and its design page [C09] implement this. The amendment, like Amendments 02 and 03, carries no tier line, so the reviewer tool refuses it on that ground alone; all 30 of its claims matched. The design file is named r1b because the r1 name landed stale twice; its content is the design r1. The AutoBot boundary shares are being measured label-free under [C10] and are not needed for this review.

## 1 Read scope

Read in full: [C08], [C09], [C07], [C04]. Read: the frozen plan v1.0 [C11] lines 35, 43, 71 to 72, 255 to 280, 318 and 327; the noise registration addendum 03 [C12] sections 1 and 2; Amendment 03 r10 [C13] section 1 and section 5A item 4; Amendment 02 r8 [C14] section 4 item 1. Open read-only the code the amendment cites: `wayformer.py` lines 60 to 135 [C15], `autobot.py` lines 200 to 300 [C16], the development writer lines 620 to 632 [C17], `prechecks_r2.py` [C18], `diagnostic_i2_r5.py` [C19], `rank_rates_s06.py` [C06], and any file a claims line of [C08] or [C09] cites. List each additional file you open. Do not open truth, label, sealed, held-out data, confirmation or access-log files, or any folder whose name contains `judgement`.

## 2 Questions

1. Does any clause of [C08] conflict with a frozen rule (v1.0, the noise registration and its addenda, Amendments 01 to 03), or leave a registered reading that still needs a choice after labels (which version decides a sentence, which amplitudes, what happens when the versions disagree)?
2. For each check in [C08] (synchronised gate, execution witness, full-ledger rank check, zero-amplitude S = R, check T on S): can it fail when its property is false? Name any pipeline fault that would still pass it (for example a reorder that touches only padding, a re-sort applied to one field but not the others, an N2 action keyed to the slot instead of the agent) [N01].
3. Is the definition of S in section 3 item 1, with the N2 key of item 5, complete enough that two independent implementations produce bit-identical inputs (ties, agents invalid at the anchor frame, empty slots, per-slot fields, precision of the distance)?
4. Is any sentence of [C08] or [C09] wider than its evidence: the rationale of section 3 item 2, the AutoBot statement of section 3 item 8, the disclosure sentences of section 3 item 4 and section 4 item 3?
5. Section 5 discloses that the primary version was chosen after the label-free rates were known. Is that disclosure sufficient for a registered change of the primary reading made before any Wayformer noise forward or label, or does a frozen rule require more?

## 3 What counts as MUST

A MUST shows a conflict with a frozen rule or ruling, a reading that still needs a choice after labels, a check that cannot fail when its property is false, an underspecified definition that lets two implementations differ, or a sentence the evidence does not support. Give each MUST its counter-example or derivation with `file:line`. Wording preferences and implementation details are NIT. Do not propose new experiments or statistics unless a MUST requires one.

## 4 Answer

One file `REVIEW_CL805_CODEX.md` in `D:\Codex\2026-10-23\task-5\cl805_wayformer_amendment_04\`. First line CONFIRMED or REVISE. Do not edit any file. Stop after writing.

```claims
N01 | nocode | examples of faults for the reviewer to consider, not statements about code
C01 | sha | T5\cl803_permutation_control_codex_answer\ANSWER_CL803_CODEX.md | 0bf79f7ad8117911e2214a21a208ba8bc963811450245aaeff7770f85ca5d195
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl802_permutation_control_consultation\GATE_CL802_CL803_ANSWERS_r2.md | 39c6515c100d221d689f81d949aebcd1f2669694c2aa6a4548cc8c06a1ca1a27
C04 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP06_RANK_RATES_20261130.md | 8f835be8d61f55032efe3697f142d06c7f5599b36d4f25446ef84da5fe8821e3
C05 | sha | T5\cl788_wayformer_ledger_stage_b\records\s06_rank_rates_01\RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C06 | sha | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 00bb2dde60f5ace0667752af5a6b72b1af272510a06ff3b5f48ed92c15787af0
C07 | sha | T5\cl805_wayformer_amendment_04\RULINGS_2026-11-30_1750_amendment04_noise.md | 94668033efb2e568bb5983dbfbd3fbb65bf8ba61d802201f321a6ca4c601da4e
C08 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r1.md | 008edf3d181f1160a974e3d777f15d709ad7d552a39446b190401c1b12ecb30b
C09 | sha | T5\cl805_wayformer_amendment_04\DESIGN_WAYFORMER_AMENDMENT04_SLOT_ORDER_20261130_r1b.md | eebc51f0422ef255d75a6cb8130bd8bf795e91447592b32e63be5fab7fd9ced0
C10 | sha | T5\cl805_wayformer_amendment_04\SUPPLEMENT_07_CL788_AUTOBOT_BOUNDARY.md | 36bc76682998d98a7bfb31e5a57c77fc110f6890e017a324ae9220ad08e5e0b5
C11 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C12 | sha | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C13 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\wayformer_amendment03\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C14 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\wayformer_amendment02\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c
C15 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\wayformer\wayformer.py | 3946d8af8fe0c62db21408b8c09777f84224d0925993d3cd80df8653df0789d7
C16 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\autobot\autobot.py | 530427fcd5eb8cfcea9d8e0d27230457efa773accd5d19f6809b28b550068f30
C17 | sha | T5\cl133_dev_to_241_and_783\deploy\code\base_dataset_provenance_cl133.py | 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
C18 | sha | T5\cl788_wayformer_ledger_stage_b\code\prechecks_r2.py | 13b88bf6c610f2247997552a8a518219338ae4e9d10534d3415889388e05f5fc
C19 | sha | T5\cl788_wayformer_ledger_stage_b\code\diagnostic_i2_r5.py | 46a4c9eb3906bb042f3776e1dd7234845813bf5e066299750be522018b6f3315
```
