# CL788 补充 07 核对：AutoBot 14 槽越界份额与既有固定置换记录

Tier 1 - 写错的代价是修订 04 的两模型越界披露失准；可重算，未读标签。
Action: none
写于 2026-11-30 18:42，审查会话“Wayformer装批修订审查”（skills 发布 `T5\cl635_skills_release_active`）。报告 [C01]，提交检查 PASS [C02]。

| 项 | 依据 | 结果 |
|---|---|---|
| 报告摘要与回执 | [C01][C02] | 相符，回执 PASS |
| 十组计数与份额 | 我的脚本从逐窗 CSV [C03] 重加 | 全部相符：N1 0.1 m 向外 5,762/1,647,996 = 0.350%；N1b 0.1 m 78,157 = 4.743%；N2 新增 1,122（0.067%）与 21,102（1.252%），原动作基线 1,260,378 / 1,684,821 = 74.808%；扰动前名次违反全为 0 |
| 31 槽回归 | [C04][C05] | 回归 CSV 与补充 06 的 b77fc966 逐字节相同 |
| 输入身份 | 报告第 1 节 [C01]；241 只读采集（执行方记录，未独立核） | 三颗账本索引命中同一 2,915 个缓存分片，差异 0 |
| AutoBot 既有固定置换 | [C06][C07][C08] | 种子 20261007、epoch 100；100 窗×4 顺序 = 400 次；最大 xy 2.289e-5 m；Top-1 变化 0/400；判据 ≤1e-3 m 通过 |
| 两处自修 | 报告第 5 节 [C01] | 清单解析误读说明行、回归入口漏传槽数参数；都在执行方自修授权内，原始输出保留 |

**读法（推断，供修订 04 第 4 节披露）。** 0.1 m 时 AutoBot 的 N1 向外越界率（0.350%）高于 Wayformer（0.230%），N1b（4.743%）低于 Wayformer（6.706%）；N2 扰动新增越界两模型相近（0.1 m：1.252% 对 1.537%）。两模型在 0.1 m 的越界都很少，大幅度下都很多（N1b 3 m：69.2% 对 74.4%），对等披露成立。AutoBot 的固定置换实测差 2.3e-5 m，给修订第 3 节第 8 项“按结构等价”补上了一个实测出处（一颗 checkpoint、原生 S0、400 次）。

我封存的“AutoBot N1b 0.1 m 越界高于 Wayformer”的概率是 0.70，没有命中，已记入 CALIBRATION。

```claims
C01 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md | 3c9453a2b0c11964a3350eee18799b6a470f93789151ba4209dd1b10805fa05f
C02 | output | T5\cl788_wayformer_ledger_stage_b\CLAIMS_REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl788_wayformer_ledger_stage_b\records\s07_autobot_rates_01\RANK_RATES_BY_WINDOW.csv | 95322526ba6b582fb21ba991e70ac82571ff1079e48712a30049fbbf7861f60e
C04 | sha | T5\cl788_wayformer_ledger_stage_b\records\s07_wayformer_regression_02\RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C05 | output | T5\cl788_wayformer_ledger_stage_b\records\S07_WAYFORMER_REGRESSION_RAW.txt | regex ^S07_REGRESSION_PASS .*csv_bytes_equal=true$ | exactly 1
C06 | line | T5\cl135_seed2_formal_labelfree\results\s4_invariants.json | 4610 | contains "epoch=100-b32f9d9371c094e85.ckpt"
C07 | line | T5\cl135_seed2_formal_labelfree\results\s4_invariants.json | 10432 | contains "2.289378971909173e-05"
C08 | line | T5\cl135_seed2_formal_labelfree\REPORT_CL135.md | 209 | contains "0 / 400"
```
