# 派发 CL1134：Wayformer nuPlan 跨机前向比对的第 2 步，今晚在 243 和 118 上备好（不占卡、不读标签），自动起跑的脚本交我按摘要批准后再挂

Tier 1 - 判错的代价：备料出错，243、118 凌晨空出来后接不上，留出前向放哪台机器晚一天定；恢复途径：本件只做不占卡的准备，可重做，卡上的运行另由我批准 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-13 23:34，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1116 第 1 步事实表的会话（Wayformer nuPlan 执行）[C01]。本件接在 CL1116 之后，CL1116 的性质 X-1 到 X-6 继续适用，下面写明的地方以本件为准 [C02]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C03]

转发即可执行 [N01]。本件批准的是准备：只读盘点、传输无标签输入、装环境、CPU 上的装载检查、写脚本与验收计划 [N01]。**本件不批准任何占卡的运行，也不批准挂上会自己起跑的等待程序**；那一步等我读过脚本、按摘要批准 [N01]。本件不含读真值、读留出、停别人进程的授权 [N01]。

## 0 为什么今晚做

- 243 上的 NDPNet 08 主账本和 118 上的 DenseTNT 零幅噪声都在 12-14 凌晨结束，之后这三张卡没有下一件 [N01]。留出账本前向是六块里卡时最多的一项，它能不能放到 241 以外的机器，取决于这次比对 [C02][N01]。所以把比对备到“卡一空就能跑”的程度 [N01]。
- **更正 CL1116 的一处（统筹的错）：** 三颗开发集正式账本是在 142 的 GPU0 MIG 上产出的，241 存的是复本 [C04]。所以 CL1116 的 X-5 把“241 上重跑”叫作同机对照是错的：241 也是跨机 [C02][N01]。本件改为：参照一律是已存的那三颗正式账本；241 只是又一台目标机；“同一台两次是否相同”由每台目标机自己跑两次来回答 [N01]。
- 142 本件仍不碰：GPU0 借给了别人，原来的 MIG 还在不在由 MTR 那条线核 [N01]。

## 1 加的性质（X-1 到 X-6 照旧）

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C05] |
|---|---|---|---|
| Y-1 | 每台目标机上，同一个比对子集用两个独立进程各跑一遍，两遍之间逐位比 [N01] | 分清“这台机器自己两次就不同”和“与 142 的产物不同” [N01] | 把其中一遍的一个值改一位 [N01] |
| Y-2 | 子集段之后接全量段：三颗的开发集正式账本在目标机上整本重算，与已存账本逐行比，装批与次序照正式那次 [C06]。无论子集段是否逐位相同都做 [N01] | 给负责人的是整本的差异，不是抽样 [N01] | 少算一个窗 [N01]；批大小换成另一个数 [N01] |
| Y-3 | 全量段的输出只有无标签的差异统计：不同的行数、最大绝对差（米）、Top-1 改变的行数、模态概率最大差，以及这几项按窗的分位数 [N01] | 不落任何与标签有关的量 [N01] | 输出里出现标签路径 [N01] |
| Y-4 | 起跑条件写进起跑脚本自己：目标卡上先占着的那个主线进程已退出（进程表隔开读两次）；空闲显存不少于你实测的本前向峰值加余量；可用空间够；任何一条不满足就等，不发信号，不动别的账号的进程 [N01] | 243 上另一个账号的任务、118 上的 DenseTNT 作业 [C07][N01] | 先占进程还在时脚本仍然起跑 [N01] |
| Y-5 | 118 上，DenseTNT 零幅作业结束之前只放脚本与日志，不放环境包和输入 [N01] | 那个作业在根分区可用空间低到它自己的停机线时会停 [N01] | DenseTNT 作业还在时往 118 写了输入 [N01] |

- **判据不变：逐位相同** [C02]。不同就照报四个数与分位数，不重跑到相同为止，不在这里定容差 [N01]。结果怎么用（留出前向放哪台、三颗是否必须同一台）由我带着数字提请负责人裁定 [N01]。
- 目标机的次序：243 在先（空间充足）[C08]，118 两张卡其次，241 在某张卡有余量时做 [N01]。118 的空间放不下输入加环境时，118 不做，照实报 [N01]。

## 2 今晚要做的（都不占卡）

1. **118 的只读盘点**（一次读完）：两张卡的型号、驱动、占用；DenseTNT 作业在不在；各可写位置的可用空间；有没有可用的解释器 [N01]。118 的连法本线记录里没有的话，停在这一条报我 [N01]。
2. **243 备料**：无标签输入（三颗检查点、配置、代码、开发集缓存、参照账本）传到访问块指定的目录并逐个核摘要；装环境；CPU 上做一次装载检查（nice 19，不超过 4 线程）[N01]。传输走哪条路你定，写明实际走的路 [N01]。
3. **比对子集**按 CL1116 的 X-2 定下并记摘要 [C02]。
4. **写三个脚本**并各记 SHA-256：比对程序；起跑脚本（含 Y-4 的条件）；等待程序（等条件满足后调起跑脚本，有上限，上限的依据写明）[N01]。
5. **验收计划**：X-1 到 X-6、Y-1 到 Y-5 每条一行，检查脚本的路径与 SHA-256、判据及其出处、一个必须通过和一个必须失败的例子 [C05]；计划的摘要在第一次运行之前记下 [N01]。
6. 起跑条件的演练：用不占卡、不仿冒别人进程名的办法证明“先占进程在则不起跑、退出后才起跑”；本机不许用 WSL [N01]。

**做完第 1 到 6 条就交付并停下** [N01]。交付里给三个脚本的路径与摘要、演练的原始输出、243 上实际占用的空间、你对子集段和全量段用时的估计及其依据 [N01]。我读脚本、写走查与证据清单后按摘要批准，你再挂等待程序 [N01]。批准之前卡空了也不跑 [N01]。

**停下来报的** [N01]：要碰访问块之外的路径、标签或留出；118 或 243 连不上；空间不够。连接、路径、环境、传输、你自己的脚本和检查的毛病是工程问题，自己修了接着做，逐次列出 [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪些地方。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C09]。允许用子代理和工作流；代理的结论要由保存下来的脚本重新推出才能写进交付 [N01]。

交付位置：`T5\wayformer_posttraining_ports\policy31\cl1134_xhost\`，末尾附 claims 块并通过 commit_gate [N01]。

## 3 我读了什么，没读什么

- 读了：CL1116 全文；你的第 1 步事实表全文 [C01][C02]。
- 没读：三颗正式账本的生产记录；前向入口的代码；118 的任何现场记录 [N01]。所以没有写批大小以外的数值、路径只写了访问块里的那些 [C06][N01]。
- 用时没有估：全量段每颗几个小时是清单上的旧估计，我没有核 [N01]。

```access
READ   | pc  | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243
READ   | pc  | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check
READ   | pc  | T5\cl443_wayformer_plan_v0_3\out
READ   | pc  | T5\cl471_wayformer_training
READ   | pc  | T5\cl704_wayformer_line_roadmap
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
READ   | 241 | /home/thsxw/cl788/full01_20261130_s05/full/cache
READ   | 241 | /home/thsxw/cl812_s06_rehearsal_01/ledgers/formal
READ   | 241 | /home/thsxw/cl812_s07_rehearsal_01/ledgers/formal
READ   | 241 | /home/thsxw/cl812_s08_rehearsal_01/ledgers/formal
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_xhost_cl1116
FORBID | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/labels
WRITE  | 243 | /home/thsxw/cl1116_wf_xhost
WRITE  | 243 | /mnt/disk1/thsxw/cl1134_wf_xhost
WRITE  | 118 | /home/thsxw/cl1134_wf_xhost
FORBID | 142 | *
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | f63a74ade02e37f36725d495f9c9e66f7b6c35ba640fcf42e59700c025be09c0
C02 | sha | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\DISPATCH_CL1116_WF_NUPLAN_CROSS_HOST_FORWARD_CHECK.md | 1321b49abb88b4eeb6f2f22fd039e13d8a7b0ff1696992d21488baaf6738d2f4
C03 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 8 | contains "原生产均为 142 的 GPU0 MIG"
C05 | plan | CL1134.Y-1:Y-5
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 18 | contains "正式批大小 128"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 22 | contains "另一账户的 Carla"
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | 24 | contains "/mnt/disk1 可用 2,976,075,182,080"
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、更正、判据、要求、范围、约束与阅读说明
```
