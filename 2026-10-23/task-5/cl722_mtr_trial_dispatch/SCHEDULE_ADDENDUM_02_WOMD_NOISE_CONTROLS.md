# Schedule addendum 02: WOMD noise controls for the new models, checked against the plan texts, and their card-hours

Tier 1 - if this is wrong, the schedule leaves out or double-counts a registered arm; recovered by recounting from the registration.
Action: none
Written 2026-11-29 21:54 by the reviewer, on the owner's instruction of 21:52 [C01]. Amends schedule addendum 01 [C02].

## 1 What the texts say (read now)

- WOMD registration addendum 04, frozen 11-20 [C03], registers items 9 (N1, N1b) and 10 (N2, scheme C) on WOMD for the registered model, AutoBot. Definitions, amplitudes, streams and readings follow the frozen noise-control registration. Windows are the 5,858 WOMD evaluation windows, and truth is read once per seed.
- The Wayformer WOMD module v0.4 is a draft, unfrozen and unsigned [C04]. It carries items 9 and 10 to Wayformer with 31L draws and four amplitudes [C05], and says the module's noise production is signed with the module.
- MTR follows the Wayformer plan's structure [C06]. So for both new models the WOMD noise controls are drafted, not registered: they become registered when the WOMD module is signed.
- Supplement 03 reported "no WOMD noise arm registered" [C07]. Its search covered the training registration and addenda 01-03 and missed addendum 04, which sits in another folder. Supplement 04 r2 asks for the recount.

## 2 Card-hours if the module is signed as drafted (estimate)

My count, using the nuPlan structure on the WOMD windows, K = 31: N1, N1b and the shared zero pass are 9 x 2,996,460 draws (31 x the WOMD sum of L [C08]); N2 at two amplitudes plus the zero-amplitude ledger are 3 x 3,150,786. That gives 36,420,498 forwards per seed. Supplement 04 r2 item 4 checks this count.

| Model | WOMD noise controls, batched, three seeds | Evaluation total from addendum 01 | New total |
|---|---|---|---|
| Wayformer | 30.9 h | 67 h | 98 h |
| MTR | 92.4 h | 275 h | 367 h |

The noise controls are batched, following the ledger [C09]; the certificate covers the main ledger alone, as for AutoBot.

## 3 Ruling recorded

Wayformer evaluation: batched forward plus the single-sample certificate on both datasets, using the two-sided strict ranges as corrected in CL772, with the tie clause registered before the ledger is built [C01].

```claims
C01 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 3 | contains "Wayformer 评估照日程补充 01 改成批量前向加单样本证书，两个数据集都做（67 小时）"
C02 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_ADDENDUM_01_WAYFORMER_BATCHED_WITH_CERTIFICATE.md | 53a8c3639a2b6f15879b8617ed83342d04e5eea39a60f57200add18388dc903e
C03 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 1 | contains "草稿，未冻结，须另行裁定"
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 41 | contains "单对象平移 0.1/0.3/1.0/3.0 m 四幅、31L 次"
C06 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 149 | contains "MTR 照 Wayformer 次要复现计划的结构做"
C07 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_03_20261129.md | 4171d0c83d4aeca8f5c3cb1c251e53ab875868e3276a0ef90097aa4c86e63465
C08 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex WOMD K=31 batch=128 \{"actions": 3150786, .*"replacement": 2996460 | exactly 1
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "各用本种子账本 batch、实际尾批、不跨窗、不加陪同行"
```
