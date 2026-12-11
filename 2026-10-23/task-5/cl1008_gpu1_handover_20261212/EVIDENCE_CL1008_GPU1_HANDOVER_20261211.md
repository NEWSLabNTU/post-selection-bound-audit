# EVIDENCE CL1008：交接之后要用到的证据，各由谁写、何时消失 [C01][C02]

Tier 2 - 判错的代价是早上无法判断夜里发生了什么，或 08 的开训缺登记要求的同种子核对；恢复途径：下表各项都由运行自己留在盘上，早晨只读回读 [N01]。
Action: none
写于 2026-12-11 14:27，会话「科研（6）」[N01]。

| 谁要用 | 证据 | 由谁写 | 只在何时存在 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 负责人预签的条件一：06 核对通过 | 乙方 run_r1 下的 W1_p1_verified.out | 乙方等待程序第 122 行 [C02] | 运行留存 | 统筹早晨读 | 运行保留 [N01] |
| 条件二：08 读验通过 | W3_readcheck.out 与 events.jsonl 的 w3_pass | 乙方等待程序 [C02] | 运行留存 | 统筹 | 运行保留 [N01] |
| 条件三：manifest 相符 | W4_launch.out 中启动脚本的断言结果 | 启动脚本自己 | 运行留存 | 统筹 | 运行保留 [N01] |
| 训练登记的同种子核对 | W6_status.out 中的 WOMD08_SAME_SEED_MANIFEST_PASS | 状态脚本 | 运行留存；W6 没跑到时由早晨回读脚本补 | 执行方 | 运行保留 [N01] |
| 各步时刻，用于算 GPU1 空了多久 | 乙方 events.jsonl；甲方 waiter.log；launch_a1 下的 t_start、t_exit、t_release | 两个等待程序与甲方的链 [C01][C02] | 运行留存 | 统筹 | 运行保留 [N01] |
| MTR 实测的读数 | run_a1 下的 SUMMARY.json 与回读输出 | 甲方的链 | 运行留存 | MTR 线 | 运行保留 [N01] |
| 甲方是否起跑、为何没起 | 甲方 waiter.log 的 FINAL 记录与 launch.stdout | 甲方等待程序第 162 行 [C01] | 运行留存 | 统筹 | 运行保留 [N01] |
| 等待程序加载的字节 | 两条挂起命令在起进程前核摘要并打印 | 挂起命令 | 只在挂起那次 ssh 的输出里 | 统筹 | 挂起时由 ssh 记录保留 [N01] |

没有“取不到”的行 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\tools\waiter_tp_cl1008.py | 239f8757f36a4cf09a7fcb4879a35f0de342c1a4b5ca396b6d8a4663820ff0a7
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 8842c805094d20a02dfc5c7e549129bc406695ec9d51699d5ce6fb4aa9e01915
N01 | nocode | inventory of evidence the hand-over leaves on disk
```
