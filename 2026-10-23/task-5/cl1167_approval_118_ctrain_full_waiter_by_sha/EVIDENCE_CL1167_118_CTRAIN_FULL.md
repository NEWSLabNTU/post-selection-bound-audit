# 证据清单 CL1167：118 上 C-train 全量之后还要用到的东西

Tier 2 - 判错的代价：表算完才发现缺一样核对它的记录，要重跑约一小时；恢复途径：只读训练集，可重做 [N01]。
Action: none

写于 2026-12-14 11:07，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

“谁写”一栏：脚本行是我读到的；写到 Python 程序的，我没有读那个程序，照交付所述 [C01][C02][N01]。

| 谁要用 | 证据 | 谁写、什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 表是不是按登记的做法做的 | 六张表各自的说明文件 | 作业脚本 27 调的建表程序；该表还没有说明文件时才做 [C03] | 运行时；留在 118 | 我，验收运行回报时 | 由运行保留 |
| 表有没有算错 | 第二份程序的重算结果 | 作业脚本 28，每张表都做 [C04] | 同上 | 我 | 由运行保留 |
| 读取程序能不能用 | 格式检查的输出 | 作业脚本 29 [C05] | 同上 | 读取线 | 由运行保留 |
| 封存：没有人看过表值 | 静默检查对所有日志的结果 | 作业脚本 31 [C06] | 同上 | 我 | 由运行保留 |
| 卡上跑的和小样是同一套程序与权重 | 卡上 66 条对 CPU 小样的核对输出 | 作业脚本 22–23，全量之前 [C07] | 起跑时 | 我 | 由运行保留 |
| 跑的是哪份代码 | 等待程序起每条道之前对摘要清单的核对 | 等待程序 19 与 47 [C08] | 起跑时；日志在 118 | 我 | 由运行保留 |
| 逐片预测，供 12b 以后共用 | 逐片预测文件 | 前向程序，照交付第 5 节 [C02] | 运行时；留在 `/mnt/renegade` | 以后的程序 | 由运行保留；那块盘别人也写，交回时报摘要清单 |
| NDPNet 的表能不能绑定 | 118 对 243 的原生行差 | 这次运行不写 [N01] | 不会消失，243 上另测 | 我 | 运行不保留；另案 |

没有“拿不到”的行 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 7af8e884e33cbc629720c656a8212dfeb38196d23ccd7b172625ecf509fd5c76
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | c555f37ed50de8e23d156146958bd10f4e5bbe6d8b558cc7a7564e43ccfd7241
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 27 | contains "build_table.py"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 28 | contains "recompute_table.py"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 29 | contains "check_format.py"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 31 | contains "check_silence.py"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 23 | contains "start_check.py"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 19 | contains "sha256sum -c --quiet SUMS_FULL"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
