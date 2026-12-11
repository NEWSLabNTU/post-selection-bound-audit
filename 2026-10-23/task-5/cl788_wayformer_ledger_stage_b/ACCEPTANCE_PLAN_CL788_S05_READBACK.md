# CL788 补充 05 r2 · 回读验收计划

Tier 1 - 演练回执身份不符会影响后续全量放行。复核先前已存 SSH 回执与逐字节回读。
Action: none

补充 05 r2 第 3 节第 1 项授权本次回读。针对四窗已有产物。逐项匹配的摘要取自原步骤完成回执、账本索引或装批回执 [C01][C02][C03]。

| 性质 | 检查脚本与判据 | 通过例 | 单处变化拒绝例 |
| --- | --- | --- | --- |
| 十一个文件的字节身份 [C02][C03][C04] | `records/verify_r5_readbacks.py` 将 COMPLETE 与 GPU 统计绑定到终态 stdout，将 INDEX 到 COMPLETE，HEADER 到 INDEX。装批 RECEIPT 和 access_check 绑定到各自 stdout，DIFFERENCES 绑定到装批 RECEIPT。 | 原步骤产生的十一份文件。 | 只改差异表的一个字节。 |
| 原控制与两种装批 [C02][C03] | 同脚本检查两份头里原控制字节、hold、批 128 与批 1、各 7,537 动作。核对 7,537 行比较及访问前处置。 | 当前演练四窗的配对账本。 | 只将证书批大小改为 2。 |
| 收尾的卡与训练 [C01][C05] | `records/step1_142_cl788.sh` 对照卡 UUID 与运行 PID 或已完成记录。收尾要求 GPU 0 MIG 空闲，并确认第三颗所处状态与完整步时基线。 | GPU 1 有第三颗训练，MIG 空闲。 | 只在 MIG UUID 增加一条活动进程。 |

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md | dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c
C02 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_TERMINAL_RAW.txt | cf9e99d1b339312ea9643ad2230e706148902b76aecb448247cc7a6bd0d13bcf
C03 | sha | cl788_wayformer_ledger_stage_b/records/verify_r5_readbacks.py | 884f75350042a4bbc3156b00393cf1eed402ff6bb7ac4ff4893dc65c6b1e4278
C04 | sha | cl788_wayformer_ledger_stage_b/records/collect_r5_readbacks_s05.ps1 | 5f253072a43e44f22e276693ed3dcc652290188a01f2ab84c3b5cab5641646a4
C05 | sha | cl788_wayformer_ledger_stage_b/records/step1_142_cl788.sh | 0045509ad4258652c45010a5d13507defffaba0e7e62833b7c16688981606e99
```
