# 走查表 CL1167：118 上 C-train 全量（挂起脚本、等待程序、作业脚本）

Tier 2 - 判错的代价：等待程序在不该起的时候占卡，或表算错要重做，两张卡各约一小时；恢复途径：只读训练集，可重做，表在我验收之前不绑定 [N01]。
Action: none

写于 2026-12-14 11:07，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

我读了三个脚本的全文：挂起脚本、等待程序、作业脚本 [C01][C02][C03]。**八个 Python 程序我没有读** [N01]。这条路上没有不退还的东西：不读评估数据，不删东西，表可以重算 [C04]。

| 步 | 在哪、哪一行 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 | 118，挂起脚本 6–7 | 自己目录里的标记、会话名 | 无 | 已挂过、已起过、有让卡文件 [C05] | 拒绝，什么都没起 | 118 上只看不起地走过（执行方报告）[C06] |
| 2 | 挂起脚本 8–28 | 11 个代码文件与 7 个小样文件的摘要 | 无 | 任一不符 [C07] | 停，什么都没起 | 同上 [C06] |
| 3 | 挂起脚本 29–42 | 无 | 摘要清单文件；tmux 会话 cl1148_full [C08] | 会话建不成 | 清单已写，再挂会被第 1 步拒绝，报我 | 没有走过 [N01] |
| 4 | 等待程序 16、31–37 | CL1147 的作业日志 | 无 | 两条道的结束行都已在；到 12-14 20:00 还没等到 [C09][C10] | 不起，写明原因 | 替身演练 27 种情形（执行方报告）[C06] |
| 5 | 等待程序 47–49，作业脚本 18–19 | 代码摘要；训练库 | 起跑标记；公共数组，只用 CPU，两条道只做一次 [C11] | 摘要变了；数组程序失败 | 该道停，另一道不受影响 | 66 条小样走过，全量没有走过 [C06][N01] |
| 6 | 等待程序 18、50–53 | 该卡上的计算进程 | 无 | 卡上有任何账号的进程，连续 30 次；查询失败按有人算 [C12][C13] | 该道不起 | 替身演练 [C06] |
| 7 | 作业脚本 20–24 | 小样 66 条在卡上的前向，对 CPU 小样结果；然后全部自车记录、三颗 | 逐片预测文件 | 卡上核对不过；盘余量低于程序里的线；卡上出错 [C14] | 该道停；做完的片下次跳过 | 卡上一步都没有走过 [N01] |
| 8 | 等待程序 58–61，作业脚本 25–32 | 两个模型都返回 0 才做 | 六张表及其说明文件、重算、格式、静默检查 [C15][C16] | 任一层不足条数或有非有限值；重算不同；日志里出现数值 | 不写表或记失败，报我 | 小样走过，全量没有 [C06][N01] |

**等待：** 第 4 步每分钟看一次，上限 12-14 20:00 [C10]。第 6 步最多 30 次读数 [C13]。等待开始时没有东西已被用掉 [N01]。

**共用的东西：** 两张卡与 `/mnt/renegade`（别的用户也写）。盘的线在 Python 程序里，我没有读到那几行，照交付所述是起跑 20 GB、每片 15 GB [C17]。

**没有走过的行：** 第 3、7 步和第 5、8 步的全量部分。它们后面没有不退还的东西，不挡批准 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_02.sh | 249866f84e93f3aeea12c0d633cee2855749aa3b53f37174d594a4125d5bd1ad
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 609fae1980ee3dfc00d24672de3cad94ff73f8feadad2b0cac09b514502dec39
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 7af8e884e33cbc629720c656a8212dfeb38196d23ccd7b172625ecf509fd5c76
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 5 | contains "Reads no evaluation data. Deletes nothing."
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_02.sh | 6 | contains "REFUSED: armed or started before"
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | c555f37ed50de8e23d156146958bd10f4e5bbe6d8b558cc7a7564e43ccfd7241
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_02.sh | 8 | contains "sha256sum -c --quiet"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_02.sh | 42 | contains "tmux new-session -d -s cl1148_full"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 16 | contains "LANE_END $1 rc="
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 10 | contains "2026-12-14T20:00:00+08:00"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 47 | contains "code differs from the approved digests"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 18 | contains "a failed query counts as busy"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 51 | contains "card busy for 30 readings"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 23 | contains "start_check_$M"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 61 | contains "rt=$?"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 31 | contains "check_silence.py"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | 80 | contains "余量低于 20 GB 不起跑"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
