# MTR nuPlan 补充 04｜三颗终拟合的 κ

Tier 1 - 误判会把选择臂与 S 重合的原因写错。可由同一批冻结件核回。
Action: none

| 种子 | pick/201 | correct/201 | pick/101 | correct/101 | pick/201 因并列取 0 | pick/101 因并列取 0 |
|---|---:|---:|---:|---:|:---:|:---:|
| 20261006 | 0 | 0 | 0 | 0 | 否 | 否 |
| 20261007 | 0 | 1 | 0 | 1 | 否 | 否 |
| 20261008 | 0 | 1 | 0 | 1 | 否 | 否 |

据三颗原拟合件的 deployed 列。只有 κ 两档都进入距最高效用不超过 1e−6 mm 的候选集合，且因优先规则取 0 时才记“是”。同档内并列不计。未输出效用。〔[C01][C02][C03][C04]〕

```claims
C01 | sha | T5\cl_supp04_paired_futures_20261229\mtr_nuplan_s5\s5.py | ace72d4270447c20bc7b318678b2e59d7743c6e4f1e2410a1b5a93b5c607e5d8
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212\r3\code\cl449\fitcore.py | 90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5
C03 | sha | WITHHELD_INPUTS/record_v2_f3fb5990986b73cd1e8b7d94 | 3165c92e24ff0e5c25d2b5737fc036c57301cb992673eaea042ab89730a4e06f
C04 | sha | WITHHELD_INPUTS/record_v2_84e4d5a8b16f340a8a3236b7 | 18e9a419a52bef7fb65a0ddea8ec9a7ab41c9ef400190a7a362ee9b3ce7075c2
```
