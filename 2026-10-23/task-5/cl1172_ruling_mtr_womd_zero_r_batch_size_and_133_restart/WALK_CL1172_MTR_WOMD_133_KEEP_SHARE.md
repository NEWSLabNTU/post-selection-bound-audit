# 走查表 CL1172：133 上重开 80 行队列的看护脚本

Tier 2 - 判错的代价：看护脚本在不该重开的时候重开队列，或在 NAS 一直慢时空转；恢复途径：队列按行认领，做完的行会跳过，不读标签，可重做 [N01]。
Action: none

写于 2026-12-14 11:49，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

看护脚本 19 行，我读了全文 [C01]。它启动的队列脚本我这次没有重读：看护脚本先核它的摘要，不符就拒绝 [C02][N01]。这条路上没有不退还的东西 [C03]。

| 步 | 哪一行 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 | 7–8 | 包目录、队列脚本的摘要 | 无 | 目录不在；摘要不符 [C02] | 拒绝，什么都没起 | 电脑上 8 例（执行方报告）[C04] |
| 2 | 9 | 队列日志的末行 | 无 | 上一轮队列不是正常收尾 [C05] | 拒绝 | 同上 [C04] |
| 3 | 10 | 本账号的进程表 | 无 | 已有一个队列在跑 [C06] | 拒绝 | 同上 [C04] |
| 4 | 13 | 无 | 队列在本会话里跑一轮，输出接在原日志后面 [C07] | 队列自己的各种停 | 见第 5 步 | 133 上没有走过 [N01] |
| 5 | 14–17 | 这一轮的日志 | 无 | 行都发完：结束。不是因 NAS 慢而停：停下报。重开后第一段就慢：停下报 [C08][C09][C10] | 不再重开 | 电脑上 8 例 [C04] |
| 6 | 18 | 无 | 等 600 秒再回第 4 步 [C11] | 无 | 无 | 同上 [C04] |

**等待：** 第 6 步每次 600 秒，没有总上限；每一轮至少要多算出一段才会再等，否则第 5 步停 [C10][C11]。等待开始时没有东西已被用掉 [N01]。

**共用的东西：** 133 的卡（别的用户约 18 GB）、NAS。卡的显存由队列自己看；NAS 慢由第 5 步处理 [N01]。

**没有走过的行：** 第 4 步在 133 上的真实运行。它后面没有不退还的东西，不挡批准 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 9648cd5c9c885517766cb61f0fb5cc8d25943dadd6ade12e45e252df58dc12e0
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 8 | contains "KEEP_REFUSED another share_queue_r1.sh"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 4 | contains "Sends no signal, deletes nothing, no labels."
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_KEEP_PC_02.txt | 9 | contains "TEST_KEEP_PC 8 of 8 ALL_PASS"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 9 | contains "KEEP_REFUSED the queue has not ended with SQ_DONE"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 10 | contains "KEEP_REFUSED a queue is running"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 13 | contains "bash share_queue_r1.sh 133 >> queue.log 2>&1"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 15 | contains "KEEP_DONE all rows are given out"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 16 | contains "KEEP_STOP the queue ended otherwise"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 17 | contains "KEEP_STOP writing to the NAS was slow in the first segment after a start again"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 18 | contains "KEEP_PAUSE $PAUSE s after a slow-NAS stop"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
