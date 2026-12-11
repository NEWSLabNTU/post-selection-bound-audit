# WALK CL1008：142 GPU1 在 Wayformer WOMD 06 训完后的真实交接次序（两个等待程序）[C01][C02]

Tier 2 - 判错的代价是 GPU1 夜里空等，或 08 没有按预签条件起跑；恢复途径：等待程序只排次序，起跑与否仍由已预签的 08 启动脚本自己的检查决定，任何一步非零都停下留现场 [N01]。
Action: none
写于 2026-12-11 14:27，会话「科研（6）」。我读了两个等待程序全文与两条挂起命令 [C01][C02][C03][C04]，被调用的五个脚本在 CL1007 与 CL1008 已读 [N01]。

| 步 | 谁、在哪个进程 | 读什么 | 留给下一步的状态 | 可能在这里失败 | 失败后 | 演练覆盖 |
|---|---|---|---|---|---|---|
| 0 挂起 | 两方各一条挂起命令，经 ssh；各起一个脱离会话的 python 进程 | 各自目录里的程序与脚本摘要 | 甲方 state 目录与锁；乙方 run_r1 目录 | 摘要不符、目录已存在 | 不起进程，命令非零 | 两方都用同样写法起过替身实例 [N01] |
| 1 等 06 结束 | 甲方每 15 秒看结束记录、GPU1、08 读验配置；乙方每 30 秒跑 06 只读核对脚本 | 06 的结束记录与日志（只读） | 无 | 乙方：核对脚本读到写了一半的记录而非零 | 乙方停链，GPU1 空到早上 | 非零即停已演练；读到半行这一情形没有演练，见下 [N01] |
| 2 甲方起跑 | 甲方等待程序调用 launch_tp_a1.sh 原字节一次 | MTR 06 的终态与 NAS 上 40 份发布回执（脚本自己的准入） | launch_a1 目录；GPU1 被占，硬上限 2670 秒 | 准入不过（NAS 不通、内存或磁盘不足） | 不建 launch_a1；甲方记一笔退出，不再调用；乙方等满 180 秒后继续 | 调用一次、非零不重试已演练；真实准入没有跑过，见下 [N01] |
| 3 乙方让位 | 乙方等待程序 | launch_a1 是否出现；t_release_unix；GPU1 进程 | 无 | 甲方的链在写 t_release_unix 之前死掉 | 乙方等到 12-13 00:00 放弃 | 已演练；我接受这一残余风险，理由见下 [N01] |
| 4 08 读验 | 乙方等待程序调用读验脚本原字节 | 08 读验配置（由脚本写出）、缓存 | 读验目录与 run_start | 读验非零或缺 READCHECK_CONTENT_PASS | 停链 | 替身演练；07 的同一脚本真实跑过 [N01] |
| 5 08 启动 | 乙方等待程序调用启动脚本原字节；脚本自己 nohup 起训练 | 读验的 manifest、GPU1、磁盘、四个入口文件摘要 | 训练进程，不随等待程序退出 | manifest 不等于所绑的值、GPU1 有进程 | 脚本在写出训练进程之前非零，停链 | 替身演练；07 的同构脚本真实跑过 [N01] |
| 6 状态 | 乙方等待程序 600 秒后调用状态脚本一次 | 08 的 run_start | 日志 | 状态脚本非零 | 记入日志，训练不受影响 | 替身演练 [N01] |

共享资源：GPU1 只有这三件事用；两方都用 nvidia-smi 查询，查询失败按占用处理 [C01][C02]。两方都不向别的进程发信号 [N01]。

没有被演练覆盖、且在占卡之前的两处：

1. 06 核对脚本读到写了一半的记录。对策：乙方把 W1 改成连续三次非零才停链，每次间隔 30 秒；真的断言失败会三次都失败 [N01]。
2. 甲方启动脚本的真实准入。对策：挂起之前先只读跑一次已有的探针 probe_adm06_a1.sh，不过就不挂起并报告 [N01]。

接受的残余风险：甲方的链死在写 t_release_unix 之前时乙方等到截止。链里 GPU 段由 timeout 包着，写 t_release_unix 是它退出后的紧接一步；链本身被杀多半意味着整机重启，那时乙方也不在了 [N01]。

结论：补上上面两处后可以挂起 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\tools\waiter_tp_cl1008.py | 239f8757f36a4cf09a7fcb4879a35f0de342c1a4b5ca396b6d8a4663820ff0a7
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 8842c805094d20a02dfc5c7e549129bc406695ec9d51699d5ce6fb4aa9e01915
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\remote\arm_waiter_cl1008.sh | a30f83d11d1c19b6e8d0389ce612d2e21f86b950276599fd071d4379a43da612
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\REPORT_CL1008_SIDE_B_S08_WAITER.md | c8e55324a6a69ebf01c474d14fc4e52b4544a9b0ac2626b87a6cd0c95d874d64
N01 | nocode | walk of the real hand-over order written from the two wait programs and the bound scripts
```
