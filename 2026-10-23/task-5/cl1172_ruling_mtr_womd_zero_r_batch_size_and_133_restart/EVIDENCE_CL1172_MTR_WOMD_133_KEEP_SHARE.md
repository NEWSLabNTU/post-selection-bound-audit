# 证据清单 CL1172：133 上重开 80 行队列之后还要用到的东西

Tier 2 - 判错的代价：行算完才发现缺一样核对它的记录，那一行要重算；恢复途径：不读标签，可重做 [N01]。
Action: none

写于 2026-12-14 11:49，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

看护脚本不改队列的字节，所以每一行自己的回执、核对和认领记录仍由队列照原样写；那些我这次没有重读，照执行方此前的交付 [C01][N01]。看护脚本自己多出来的证据只有下面三样。

| 谁要用 | 证据 | 谁写、什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 跑的是不是原来那份队列 | 启动前对队列脚本摘要的核对 | 看护脚本第 8 行，每次启动 [C02] | 启动时 | 我，验收回报时 | 由运行保留 |
| 每一轮从哪里开始、为什么结束 | 每轮的开始行与结束原因行 | 看护脚本第 13 行与第 15 至 18 行 [C03][C04] | 运行时；在 tmux 里，执行方要把它接到文件 | 我 | 执行方须把看护脚本的输出存成文件，不能只留在屏幕上 [N01] |
| NAS 到底慢了多少 | 队列日志里每段的写等待秒数 | 队列自己写 [C05] | 运行时；留在 133 | 执行方 | 由运行保留 |

没有“拿不到”的行 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\REPORT_CL1166_STATUS_AND_ZERO_R_STOP_20261214.md | 156af0f983589d5a1d860286b1a21624c55a09330716b1ac49e5ccc4c3b99382
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 8 | contains "sha256sum < share_queue_r1.sh"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 13 | contains "KEEP_START round $n"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 16 | contains "KEEP_STOP the queue ended otherwise"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_99_share_000.txt | 121 | contains "write_wait_s: 129.57897578075062"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
