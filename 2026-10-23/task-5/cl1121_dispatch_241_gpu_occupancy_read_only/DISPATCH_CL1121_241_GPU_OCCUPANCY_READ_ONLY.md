# 派发 CL1121：只读查清 241 两张卡现在是谁在用、用到什么时候

Tier 1 - 判错的代价：把被占的卡当成空卡来排，多对象 WOMD 那一次运行起不来或与别人的任务抢显存；恢复途径：本件只读，不启动、不停止任何东西 [N01]。
Action: read-only

写于 2026-12-13 21:58，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md` 的会话（AutoBot 多对象 WOMD 执行）[C01]。
转发即可执行。本件不放行多对象的正式运行，不含读真值、停进程、发信号的授权 [N01]。

## 0 为什么做

- 241 在 12-13 21:49 的一次读数里，GPU0 占 18,004 MiB、利用率 100% [C02][C03]。
- 多对象 WOMD 的正式运行排在 241 GPU0 上，我之前把这张卡当成可用来排，没有核过 [N01]。

## 1 要报的（只读）

1. 两张卡各自的占用：每个进程的 PID、所属账号、完整命令行、启动时刻、占用显存；卡的总显存、已用、利用率 [N01]。
2. 隔开至少 5 分钟读两次，两次都报 [N01]。
3. 属于本账号的进程：它是哪条线的哪个任务，依据是哪份记录；按它自己的日志还要跑多久 [N01]。
4. 不属于本账号的进程：只报上面第 1 条的事实，不去读别人的文件，不估它什么时候结束 [N01]。
5. 你的多对象正式运行按已交付的记录需要多少显存；按第 1 条的读数，现在 GPU0 上还剩多少 [C01][N01]。

不做：不启动任何东西，不给任何进程发信号，不用 sudo，不动别人的进程 [N01]。能不能同卡起跑由我看了读数再定，你只报数 [N01]。

## 2 要交的

一份短报告，放在访问块写的 PC 目录：两次读数的原始输出、上面五条、claims 块，通过 commit_gate [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C04]。连接和工具的毛病自己修了接着做 [N01]。

## 3 我读了什么

- 读了：241 那次读数的原始输出头三行 [C02]。
- 没读：你的部署包与运行记录；241 的其他现场记录 [N01]。所以上面没有写任何应当的显存数 [N01]。

```access
READ   | pc  | T5\cl1121_dispatch_241_gpu_occupancy_read_only
READ   | pc  | T5\cl1005_multi_object_autobot_dev
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
FORBID | 142 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C02 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7360_10.4.42.241\stdout.txt | 1 | contains "0, 18004 MiB, 100 %"
C03 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7360_10.4.42.241\stdout.txt | 3 | contains "2026-12-13T21:49:41+08:00"
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围与阅读说明
```
