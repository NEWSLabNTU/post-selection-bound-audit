# MTR nuPlan 补充 04｜三颗终拟合的 κ 与拟合件摘要（第二版）

Tier 1 - 误判会把选择臂与 S 重合的原因写错。可由同一批冻结件核回。
Action: none

| 种子 | pick/201 | correct/201 | pick/101 | correct/101 | pick/201 因并列取 0 | pick/101 因并列取 0 |
|---|---:|---:|---:|---:|:---:|:---:|
| 20261006 | 0 | 0 | 0 | 0 | 否 | 否 |
| 20261007 | 0 | 1 | 0 | 1 | 否 | 否 |
| 20261008 | 0 | 1 | 0 | 1 | 否 | 否 |

据三颗原拟合件的 deployed 列。只有 κ 两档都进入距最高效用不超过 1e−6 mm 的候选集合，且因优先规则取 0 时才记“是”。同档内并列不计。未输出效用。〔[C01][C02][C03][C04]〕

第二版接替同日第一版。三份摘要由 NODE_A 原拟合件逐件计算。s5.py 第 586–605 行用同一摘要载入拟合件并写入 POLICY 的对应字段。下表供 CC-NODE_A 对照 POLICY，本页没有读取留出标签，也没有重做拟合或施加。〔[C01][C05][C06]〕

| POLICY 字段 | 冻结拟合件 | 完整 SHA-256 见文末原始记录 |
|---|---|---|
| `20261006.fit` | `paired_20261006.npz` | `3a9b1f710f50…` [C07] |
| `20261007.fit` | `paired_20261007.npz` | `6cfcbe733660…` [C08] |
| `20261008.fit` | `paired_20261008.npz` | `0d58ab5cab96…` [C09] |

```claims
C01 | sha | T5\cl_supp04_paired_futures_20261229\mtr_nuplan_s5\s5.py | ace72d4270447c20bc7b318678b2e59d7743c6e4f1e2410a1b5a93b5c607e5d8
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_blindfit_20261212\r3\code\cl449\fitcore.py | 90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5
C03 | sha | WITHHELD_INPUTS/record_v2_f3fb5990986b73cd1e8b7d94 | 3165c92e24ff0e5c25d2b5737fc036c57301cb992673eaea042ab89730a4e06f
C04 | sha | WITHHELD_INPUTS/record_v2_84e4d5a8b16f340a8a3236b7 | 18e9a419a52bef7fb65a0ddea8ec9a7ab41c9ef400190a7a362ee9b3ce7075c2
C05 | sha | WITHHELD_INPUTS/record_v2_25f94f8187041f6f952f9320 | 437025c5a271ac074d910d9f280ee6c58619a3c27d022f5a8bcf881ba2eb09f8
C06 | sha | WITHHELD_INPUTS/record_v2_dd1180538f24e84f1edaa938 | 6cec4534cd5e049eb4961d4820c048d92641e2c806503f93e70b608d69517695
C07 | line | WITHHELD_INPUTS/record_v2_dd1180538f24e84f1edaa938 | 1 | contains "3a9b1f710f50fa19e129c42f046dc1cc94dd05d1f2767c9fc4aca05b9cca58b4  paired_20261006.npz"
C08 | line | WITHHELD_INPUTS/record_v2_dd1180538f24e84f1edaa938 | 2 | contains "6cfcbe73366041d28d2aa4fdec2a1eb2fc31a38194f80ef8b9af9c5c989c98b5  paired_20261007.npz"
C09 | line | WITHHELD_INPUTS/record_v2_dd1180538f24e84f1edaa938 | 3 | contains "0d58ab5cab964fab2ddc0541c21a9ed92d15c2907fc904dc8cb14c41f7d5b56e  paired_20261008.npz"
```
