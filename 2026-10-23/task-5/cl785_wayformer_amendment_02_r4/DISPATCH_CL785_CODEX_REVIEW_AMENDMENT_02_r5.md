# CL785 cross-family review (r2; replaces the unsent dispatch for r4, which is void) of Wayformer Amendment 02 draft r5 (to the Codex session that wrote REVIEW_CL693_AMENDMENT_02.md)

Tier 3 - if this is wrong, the cross-model reading of Wayformer is registered with a gap or with a sentence a registered rule forbids, before the first formal Wayformer label; recovered before the owner signs the exact bytes.
Action: read-only
Written 2026-11-30 02:08 by the CL779 reviewer (Claude), who took over Amendment 02 at the owner's request of 2026-11-30 01:45 [C01]; r5 follows his 02:06 ruling [C13]. To: the Codex session that delivered `REVIEW_CL693_AMENDMENT_02.md` [C02]. Check discipline [C03].

## 0 What changed since your review

Your review led to draft r3 [C04]. After r3 the owner ruled on 2026-11-28 at 11:39 [C05]: the cross-model statement rests on three components proposed in the reviewer's opinion [C06] section 3, plus a fourth, mechanism. Draft r5 [C07] adds section 4 with the four components (r5 replaces an unsent r4 whose first two items cited bands wrongly):
1. post-hoc headroom H, Hdel, Hcomb: the position of each system's registered nominal band (v1.0 lines 45 and 85 [C09]) relative to each model's own Delta, the three-system mean as a point only (no three-system band is registered; for H, Amendment 03 r10 section 5 item 5 class (a) [C12]), always printed beside the registered noise-control readings, with a fixed sentence;
2. realised gain of the positive-control policies other than S0: the full-window U with the per-system and three-system bands already registered in v1.0 line 85 [C09], their Delta states, and one new descriptive quantity, the three-system band half-width divided by Delta, with a fixed sentence;
3. the registered held-out second-round readings, cited unchanged;
4. mechanism: full-table additivity and the projection-sign analyses S3/S4 registered by Amendment 01 section 2 [C08], cited unchanged.
It also adds one disclosure sentence and renumbers sections 4 and 5 to 5 and 6. Sections 1 to 3 differ from r3 [C04] only in the title, one sentence of section 1 and the word "changes" [C07].

## 1 Read scope

Read in full: [C07], [C05], [C06], [C08], the frozen plan v1.0 [C09] sections 1.1, 1.2 (including lines 45 and 81 to 85), 2.4 and 6, and the signed Amendment 03 r10 [C12] sections 4, 5 and 5A. Diff [C07] against [C04]. Open read-only any file a claims line of these cites, and the held-out registration [C10] where section 4 item 3 or the opinion [C06] depends on it; list each additional file. Do not open truth, label, sealed, held-out data, confirmation or access-log files, or any folder whose name contains `judgement`.

## 2 Questions

1. Does section 4 conflict with any frozen rule: the plan's "no absolute size compared between architectures" (v1.0 line 382 [C09]), the held-out registration's restrictions [C10], or the registered readings it cites? Is any of the fixed sentences wider than what its registered quantity supports?
2. Are the readings of section 4 items 1 and 2 (per-system headroom bands and their Delta states, three-system points, the U bands of v1.0 line 85, and the new half-width ratio) defined precisely enough to be computed without a further choice after labels (which band, convention at endpoints, which systems, which windows)?
3. Does section 4 conflict with Amendment 03 r10 sections 5 and 5A [C12] (band classes, a-priori bounds, the exact comparison and what each lets the paper write)?
4. Do sections 1 to 6 of r5 contradict each other or the owner's rulings of 10:51 [C11] and 11:39 [C05]?

## 3 What counts as MUST

A MUST shows a sentence the amendment allows that a frozen rule or the registered quantity contradicts, a reading that still needs a choice after labels, or a contradiction between clauses or with the two rulings. Wording preferences and implementation details are NIT. Give each MUST its counter-example or derivation with `file:line`.

## 4 Answer

One file `REVIEW_CL785_CODEX.md` in `D:\Codex\2026-10-23\task-5\cl785_wayformer_amendment_02_r4\`. First line CONFIRMED or REVISE. Do not edit any file. Stop after writing.

```claims
C01 | sha | T5\cl785_wayformer_amendment_02_r4\RULINGS_2026-11-30_0145_mtr_r10_walk_amendment02.md | 0350c8013640a266e59b20b2014d8f42a6665ebd17be782196bd67e401828be3
C02 | sha | T5\cl693_wayformer_amendment_02_draft\REVIEW_CL693_AMENDMENT_02.md | be858d1d51a1967f21b22da0e69e15b16cb57215910fd80003554126dbd3369a
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl693_wayformer_amendment_02_draft\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r3.md | e45ab812dbf2e40458c657afeb77360fb85a91047d3e630c29604de46cb880a7
C05 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C06 | sha | T5\cl698_strengthening_cross_model\OPINION_CL698_STRENGTHENING.md | ea4aa2c5af97fdb173799a883d620b3b9933a7c6ae51f996a7df93417f0679d1
C07 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | bcfad16050330152765aeb9331da36f571dd897a911ec810b4916d809170b932
C08 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C09 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C10 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C11 | sha | T5\cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md | 04cdb06e96026fb6424541e8decca83586b084dc12c2ad7e00a13f45b0ad0253
C12 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C13 | sha | T5\cl785_wayformer_amendment_02_r4\RULINGS_2026-11-30_0206_amendment02_r5_r2.md | d8dcfbccaf40628d4aac7238ca818ca565d8e941e98bcd00bfe99a28bb866245
```
