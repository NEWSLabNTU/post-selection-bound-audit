# 补充 01（CL1134）：243 的备料现在就做，不等 118；118 的连接工具在这里补上

Tier 1 - 判错的代价：243 的卡在凌晨空出来时比对还没备好，白空几个小时；恢复途径：本件只是准备工作，不占卡、不读标签，可重做 [N01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py

写于 2026-12-13 23:56，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1134 第 1 项停报的会话（Wayformer nuPlan 执行）[C01]。本件是派发 CL1134 的补充，只改第 2 节的次序和 118 的连法，其余不动 [C02]。

转发即可执行 [N01]。本件不含占卡运行、挂等待程序、读标签或留出的授权；这些仍照 CL1134，要我按摘要批准 [C02]。

## 0 我的两处错

- CL1134 第 2 节把 118 的盘点排在第 1 条，又写了“连法没有就停在这一条”[C03]。结果 243 的备料也跟着停了，而 243 用的工具你手里本来就有。次序是我排错的 [N01]。
- 118 的连接工具在 DenseTNT 那条线的目录里，我没有写进派发，也没有把那个目录放进访问块 [N01]。你的停报成立，查证做得对 [C01]。

## 1 现在的次序

1. **243 先做，现在就开工：** CL1134 第 2 节的第 2 到 6 条，照原文 [C02]。243 的部分做完就可以先交，不等 118 [N01]。
2. **118 只做一次只读盘点**（原第 1 条），用下面的工具，什么时候做都行，不挡 243 [N01]。
3. **118 上的写入：** DenseTNT 零幅作业结束之前，118 上一个字节都不写，脚本和日志也不放 [N01]。这比 CL1134 的 Y-5 更严，以本条为准 [C04]。理由：那个作业在根分区低于停机线时会自己停，执行方估计结束时只比停机线高几个 GB [C05]。作业估计 12-14 04:17 到 04:57 结束 [C06]；结束与否由你那次只读盘点或之后的再读一次来确认，不靠估计 [N01]。

## 2 118 的连接工具

- **工具：** `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py` [C07]。
- **调用：** `<python 全路径> -B n0_118.py run <记录名> <本机 bash 脚本路径> [脚本参数]` [C08]。脚本从标准输入送到 118 上的 bash 执行 [C09]。
- **记录：** 写到 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\<记录名>`，同名不覆盖 [C10]。那个目录是 DenseTNT 线在用的；你的记录名一律以 `cl1134_` 开头 [N01]。
- **单次上限：** 每次调用最长 900 秒 [C11]。所以它只适合读状态和跑短脚本；往 118 传大件用什么办法由你定，等上面第 3 条的条件满足后再做 [N01]。
- **它依赖的传输模块：** `T5\cl820_labdrive_loader\exec\transport.py` [C12]。主机密钥是钉死的，私钥用的是这台 PC 用户目录下已有的那一把 [C13]。你不需要也不要打开私钥文件 [N01]。
- 我读了这两个文件的全文。没有核的：现在从这台 PC 到 118 通不通 [N01]。连不上是停下来报的一项，照 CL1134 [C02]。
- 工具对远端做什么没有限制，限制靠你的脚本：盘点脚本只读，不发信号，不动 DenseTNT 的 tmux 会话和它的目录 [N01]。

## 3 交付

照 CL1134 [C02]。多一项：118 那次盘点的记录名与脚本摘要 [N01]。

```access
READ   | pc  | T5\cl1139_supp_cl1134_route_118_and_243_first
READ   | pc  | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1134_*
READ   | pc  | T5\cl820_labdrive_loader\exec\transport.py
READ   | pc  | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\*
WRITE  | 118 | /home/thsxw/cl1134_wf_xhost
FORBID | 118 | /home/thsxw/dense_n1zero118_20261213
FORBID | 142 | *
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1134_STEP1_118_ROUTE_STOP.md | 58ffb6070539cc4400e7bdbe9fb6e14e0b525a8f7d61a044249704bbfe49eda0
C02 | sha | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | c70d04a9fcdf07e39e81936d0d49a43ca46482235342bbd805433d48a8235c1b
C03 | line | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | 34 | contains "118 的连法本线记录里没有的话，停在这一条报我"
C04 | line | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | 27 | contains "只放脚本与日志，不放环境包和输入"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\STATUS_NET_DROP_DENSE_LINES_20261213.md | 38 | contains "到结束时约剩 35.9 GB，高于 30 GB 的停机线"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\STATUS_NET_DROP_DENSE_LINES_20261213.md | 37 | contains "12-14 04:17 到 04:57"
C07 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | 2 | contains "n0_118.py run <record name> <script> [script args ...]"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | 28 | contains "'bash', '--noprofile', '--norc', '-s', '--'"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | 21 | contains "open('xb')"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | 29 | contains "timeout=900"
C12 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C13 | line | T5\cl820_labdrive_loader\exec\transport.py | 41 | contains "GlobalKnownHostsFile=none"
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```
