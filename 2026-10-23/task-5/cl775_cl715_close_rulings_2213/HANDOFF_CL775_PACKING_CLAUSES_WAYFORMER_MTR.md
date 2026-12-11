# Handoff: the packing-certificate clauses for Wayformer and MTR (strict two-direction band ranges and the tie clause)

Tier 1 - if this is wrong, Wayformer or MTR starts from the AutoBot reading rule with its two gaps, or registers the tie clause after a comparison has been seen; recovered because nothing is registered or built yet on either model.
Action: none
Written 2026-11-29 22:15 by the reviewer of the CL715 line. Recipient: the reviewer session that last delivered `SCHEDULE_ADDENDUM_02_WOMD_NOISE_CONTROLS.md` [C01] (the CL722 reviewer session). Nothing here runs.

## 0 Why you get this

- Owner, 21:52, to your session: Wayformer's certificate uses the CL772 corrected two-direction strict range; the tie clause is registered before the ledger is built [C02].
- Owner, 22:13, to the CL715 reviewer: the strict range, the two-direction check and the tie clause go together to the session that manages the Wayformer and MTR design pages [C03]. So MTR is now included.

## 1 What to register, for each model, before its ledger is built and before any comparison is seen

**(a) Tie clause.** Wherever two forward passes are compared for Top-1 identity (formal batched ledger against the single-sample certificate ledger, and any registered changed-batch check):
- report every Top-1 change with its formal top-two margin and whether it is within reach: margin at most twice that action's largest absolute probability difference between the two passes, taken over the vector on which Top-1 is chosen (for MTR, the 64 query scores before NMS, as the design page fixes Top-1 [C04]);
- a within-reach change is counted, enters e(a) and every bound, and does not fail by itself;
- a change outside reach fails, as now; the coordinate line is unchanged.
- Derivation (no free parameter): a change requires the two probabilities to cross, so the margin is at most the sum of their two changes, hence at most twice the largest change. The AutoBot check of this condition is in `cl715_b_top1diff.py` [C05].

**(b) Band ranges.** Replace "widen each stored band end by b" with the strict range of the CL772 supplement, section 3 [C06]: per-day bounds aggregated like the reading; the band is reproduced from its day values first (estimate, se, q, ends and resampling digest); each end gets a range from the bounds on the estimate, on se and on q (order statistic of |t*|); the reading counts as unchanged when each end's whole range stays on the same side of 0 and of Δ, checked in both directions [C06]; an undefined range stops. Scope sentence: the bound holds with each fitted policy's choices fixed.

**(c) Do not bind the old reading rule alone.** [C07] Schedule addendum 01 cites the CL716 reading rule as "the AutoBot method". Its section 3 item 3 has two gaps [C08]: the widening is checked outward and never inward, and end movement is treated as at most b. Bind CL716 together with the CL772 correction (supplement section 3 and rulings r2 S1) [C06][C09].

## 2 MTR specifically

- The design page says the remedy when the changed-batch line fails is single-sample evaluation [C10]. The CL715 result shows a single-sample pass does not remove Top-1 flips at ties: in AutoBot seed 20261006 the formal ledger had the margin and the single-sample ledger had the exact tie [C11]. Clause (a) is what handles them, not the remedy.
- The MTR tie rule itself (lowest query index at an exact tie) is still the design page's pending item [C12]; register it with clause (a).
- Whether MTR evaluation is batched with a certificate or single-sample is the owner's re-ruling on your schedule; the two clauses apply in either case.

## 3 Where it goes

The Wayformer plan amendment and the MTR design page / registration, each inside its existing final cross-family review. No separate consultation: both clauses are derived and carry no threshold to choose.

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_ADDENDUM_02_WOMD_NOISE_CONTROLS.md | 2d17a0b3e2d82a9926f1128e8d6eeeb8016c65bb2f9416a5b9c349c895cc7b35
C02 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 3 | contains "证书用 CL772 改正后的两向严格范围；并列条款在账本建出来之前登记"
C03 | count | T5\cl775_cl715_close_rulings_2213\RULINGS_2026-11-29_2213_cl715_close.md | 1
C04 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 24 | contains "Top-1 等于 64 路里分数最高的查询"
C05 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_b_top1diff.py | 74 | contains "reach = margin <= 2.0 * maxdp"
C06 | sha | T5\cl772_cl715_rulings_1936_supp02\DISPATCH_CL772_CL715_SUPP02_REBUILD_AND_BAND_BOUNDS_r2.md | 8db79d0dab2a5ebd2d3c13e2ca85c8f57b927d23048c4710028d8507de35f3df
C07 | line | T5\cl722_mtr_trial_dispatch\SCHEDULE_ADDENDUM_01_WAYFORMER_BATCHED_WITH_CERTIFICATE.md | 33 | contains "READING_RULE_CL716_PACKING_CERTIFICATE.md"
C08 | line | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | 26 | contains "把已存的带两端各放宽 b"
C09 | sha | T5\cl772_cl715_rulings_1936_supp02\RULINGS_2026-11-29_1936_cl715_r2.md | 2773cd162d191fd58fe2dae19cdddde109882875315646419a23bcf2eea582f9
C10 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 131 | contains "不过时的补救是评估改单样本前向"
C11 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 65 | contains "正式账本里差 2.98e-8，单行前向账本里两者正好相等"
C12 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 166 | contains "64 路最高分并列时取查询序号最小的一路"
```
