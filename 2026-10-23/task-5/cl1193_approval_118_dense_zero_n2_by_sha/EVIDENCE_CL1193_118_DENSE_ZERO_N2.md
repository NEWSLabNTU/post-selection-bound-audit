# 证据清单 CL1193：118 上 DenseTNT 零幅 N2 跑完以后还要用到的东西

Tier 2 - 判错的代价：跑完才发现缺一样过闸 V 用的记录，要重跑，约 10 到 12 小时；恢复途径：零幅度、不读标签，可重做 [N01]。
Action: none

写于 2026-12-14 15:16，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 谁要用 | 证据 | 谁写、什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 闸 V：零幅 N2 与主账本逐位相同 [C01][C02] | 每窗相同的行数，和这次算出的字节的摘要 | 入口 r6 新增的 `equal` 表，每窗一行；只给 `--equal-to` 时写 [C03] | 前向那一刻。行本身不存 | `check_n2.py` 从主账本重算摘要来对 [C04] | 由运行保留 |
| 不相同的行 | 坐标、分数、首选整行 | 入口 r6 的结果表 [C05] | 前向那一刻 | `check_n2.py` 报行数、最大差、首选变了几行 | 由运行保留 |
| 比的是不是同一份主账本 | 主账本文件的路径、字节数、入口、种子、权重 | 入口 r6 的说明表 [C06] | 运行时 | `check_n2.py` 身份一项 | 由运行保留 |
| 事后复核 | **118 的主账本本身** | 已在跑的主账本作业 | 一直在，**只要不删** | 同上 | 靠主账本文件在。闸 V 写完报告以前，它不能搬走、不能删 [N01] |
| 动作齐不齐 | 每窗应有的动作 | 窗口表和动作代码 | 一直在 | `check_n2.py`、`total_n2.py` | 由运行保留 |
| 第 31 到 60 帧 | 不存 | 入口只留前 30 帧 | 前向那一刻 | 无 | 运行不保留。登记的比较范围是前 30 帧，用不到 [C01] |
| O 那一类动作 | 不算 | 入口 r4 起就去掉，CL1076 把关时核过 [C07] | — | 无 | 合同写的就是不含 O [C08] |

没有“拿不到又要用”的行 [N01]。

```claims
C01 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "闸 V 仍是逐位一致，范围是账本里存的 N2 动作字段"
C02 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\R6_DIFF.txt | regex INSERT INTO equal VALUES | exactly 1
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\check_n2.py | 38 | contains "digest(same, base) != h"
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\R6_DIFF.txt | regex ^\+ .*INSERT INTO rows VALUES | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\R6_DIFF.txt | regex meta\['equal_to'\] = dict | exactly 1
C07 | line | T5\cl1076_gate_ndp_p2_and_dense_r4_s0_precheck\GATE_CL1076_DENSE_R4_AND_S0_PRECHECK_118_r2.md | 18 | contains "N2 去掉 O"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | 46 | contains "with N2 without O"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
