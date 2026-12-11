# Schedule addendum 01: Wayformer evaluation as batched forward plus the single-sample certificate (AutoBot method), and the same for MTR

Tier 1 - if this is wrong, the owner re-rules Wayformer's evaluation on wrong card-hours; recovered by recomputing from the stored rates.
Action: none
Written 2026-11-29 21:48 by the reviewer, on the owner's instruction of 21:46 [C01]. Amends section 3 of the schedule [C02] for the evaluation rows. Estimates from my script, using the Phase C rates [C03] and the supplement 03 forward counts [C04].

## 1 What the method needs

The AutoBot method [C05] keeps the formal ledger batched. It adds a single-row-forward ledger of the same actions, and from the two ledgers it computes the per-action difference e(a), the best-action certificate and the bound on every registered reading. So the extra cost is one single-sample pass over the main ledger. The noise controls stay batched, following the ledger's batching [C06].

## 2 Card-hours, three seeds

| Model | Batched main ledger, both datasets | Batched noise controls (nuPlan dev) | Single-sample certificate ledger, nuPlan dev | Same, WOMD | Total, certificate on nuPlan dev | Total, certificate on both |
|---|---|---|---|---|---|---|
| Wayformer | 4.8 h | 25.5 h | 16.6 h | 20.4 h | 47 h | 67 h |
| MTR | 14.5 h | 76.3 h | 82.4 h | 101.3 h | 173 h | 275 h |

Rates used: batch 128 with RAM collation and transfer (Wayformer 982.8, MTR 328.4 samples/s), single-sample with eight processes (Wayformer 128.6, MTR 25.9). Per seed and dataset: nuPlan development 2,563,170 forwards, WOMD 3,150,786, nuPlan noise controls 30,051,639.

Against the 09:58 ruling's method (everything single-sample), Wayformer drops from about 232 h to 47-67 h.

## 3 Reviewer's position for the re-ruling

- Certificate on both datasets, 67 h for Wayformer. The AutoBot reading rule was written for the nuPlan development readings. WOMD readings enter the paper the same way, so the bound is wanted there too. The extra 20 h is small.
- For MTR the same method costs 275 h on both datasets. I carry this into the schedule in place of the 91 h written in section 4 of the schedule, which left out the certificate ledger.
- This changes nothing on the paper side: the construction argument for single-sample is given up in exchange for a measured bound, as for AutoBot.

```claims
C01 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2146_compression_routes_241_wayformer_cert.md | 7 | contains "Wayformer 评估请改成“批量前向加单样本证书”（与 AutoBot 同法）"
C02 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_MTR_WAYFORMER_AND_DECISIONS_20261129_r2.md | abb4ee0f0f66f1fcf38e3954bc7e40446d97aee7aeea43b365e8d838550d524e
C03 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | 41e2999347a8163bb06ec9ad2f558f4ddf1c9cf2658b7557b62acc78cea7e694
C04 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_03_20261129.md | 4171d0c83d4aeca8f5c3cb1c251e53ab875868e3276a0ef90097aa4c86e63465
C05 | sha | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | a0d1b29aea0ddd00822f5c08453a7be8c27d34dcb5dd035f4199fa5490375b83
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "各用本种子账本 batch、实际尾批、不跨窗、不加陪同行"
```
