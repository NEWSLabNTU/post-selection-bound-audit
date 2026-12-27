# 补充 02（CL1124、CL1132、CL1123 的甲节）：241 GPU1 在 Wayformer WOMD 07 噪声链结束后接 MTR WOMD 的无标签前向，先做 06 这一颗；今晚备好起跑脚本与等待脚本交我按摘要批准

Tier 2 - 判错的代价：等待脚本在不该起的时候自己起跑，挤掉同卡任务或白占一张卡几个小时；恢复途径：本件的前向不读标签、可重算；等待脚本在我按摘要批准之前不许挂上 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-13 23:53，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：做 CL1124 甲节、CL1132 甲节与 CL1123 甲节的会话（MTR WOMD 执行）[C01][C02][C03]。本件只加一处运行位置和它的起跑条件，三份原件的性质、交付项都不动 [N01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C04]

转发即可执行准备工作 [N01]。**本件不批准：** 在我按摘要批准之前挂上等待脚本或在 241 GPU1 上起任何前向；读真值、打分；停别人的进程；碰 Wayformer WOMD 那条链和它的两个等待程序 [N01]。

## 0 背景

- 241 GPU1 现在是 Wayformer WOMD 07 的噪声链，执行方估计 12-14 06:44 前后结束 [C05]。它后面的 Wayformer WOMD 08 要等检查点，接不上，这张卡会空出来 [N01]。负责人的规矩是每张卡在当前任务结束前就要有布防好的下一项 [C06]。这一件我今晚才补，是我漏排 [N01]。
- 三份原件都写了“不含往 241 传输”[C01][C02][C03]。本件对下面列出的目录放开这一条 [N01]。
- 06 的正式账本、名单在 241 上 [C07]。所以 06 这一颗的顺序对照账本、证书孪生、零幅各臂放在 241 上算，不用搬大件，还能给 133、139 的队列减掉约三分之一 [N01]。
- 跨机条件不变：补充 01 的 H-1、H-2、H-3 照旧，核对要在 241 GPU1 这张卡上做，过了才起整本 [C08][C09]。

## 1 性质（验收计划由你写）

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C10] |
|---|---|---|---|
| G-1 | 放到 241 GPU1 的每一段，开算前在这张卡上通过补充 01 对应的核对并有回执；核对与整本用同一张卡、同一环境包、同一检查点与配置 [C08][C09] | 与该颗正式账本可比 [N01] | 有一个动作的一位不同 [N01] |
| G-2 | 等待脚本的起跑条件全写成字面量并自己判：Wayformer 那条链已结束的凭据（由你读它的结束标记或回执定，写明出处）；GPU1 当时空闲显存不少于你实测的需要；运行目录不存在；所在盘空间够。不满足就不起，写明原因 [N01] | 不与同卡任务相撞 [N01] | 链还在跑 [N01]；空闲显存读数低于门 [N01]；运行目录已存在 [N01] |
| G-3 | 等待有上限，上限和它依据的实测时长写在脚本里；到期只退出并留记录。等待脚本不给任何进程发信号 [N01] | 无人看管时不失控 [N01] | 上限到期时仍去起跑 [N01] |
| G-4 | 同一颗的同一本账只在一台机器上算。队列表里每一段写明机器与卡；放到 241 的段从 133、139 的队列里撤掉，已经开算的段不搬 [N01] | 不重复占卡 [N01] | 同一段同时列在两台机器上 [N01] |
| G-5 | 前向在 tmux 里跑，终端上留一路输出；起跑后读回进程号与日志第一条；起跑时与运行中定时记下 GPU1 上的进程 [N01] | 起跑后能确认真的起来了 [N01] | 无 [N01] |

说明 [N01]：
- **先 06。** 06 的两本账与零幅各臂里还没有在别处开算的，都可以放 241 GPU1。06 排完后卡还空着，07、08 没开算的段也可以放过来，条件是把该颗的检查点和无标签输入搬到 241，并在这张卡上通过 G-1。
- **06 在 241 GPU1 上核对不过：** 那是发现，停下报告，这张卡上不起整本；133、139 的队列照原样走。
- **241 上的根：** 新建 `/home/thsxw/mtr_formal_241/cl1138_gpu1`。写之前看所在盘的空间；产物放不下就不起，报读数。
- **同卡的其他任务：** `waiter_s06` 与 `waiter_s06_r2` 在等 GPU1 的放行文件 [C11]。放行文件由我管；这一件跑的时候我不会放。Wayformer nuPlan 的跨机比对（派发 CL1134）在 241 上那一小段，脚本批准后可与本件同卡，以空闲显存为准 [N01]。
- **演练：** 等待脚本的三个故意失败例可以在 241 上只读地做，或在本机做；本机上 bash 和 python 用全路径，不用 WSL [N01]。

## 2 交付后停下，等我按摘要批准

1. 起跑脚本与等待脚本：路径、SHA-256、演练的原始输出 [N01]。
2. 验收计划（上表每条一行，检查脚本路径与摘要、判据及出处、通过例与故意失败例）[C10]。
3. 更新后的队列表：三颗、各本账、各在哪台机器哪张卡，预计起止 [N01]。
4. 241 GPU1 所需显存的实测值与它的出处；所在盘的可用空间读数 [N01]。

我收到后读两份脚本，按摘要批准；批准件到了你再挂等待脚本。如果链在批准之前就结束了，卡先空着，不抢跑 [N01]。

交付位置：`T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\`，末尾附 claims 块并通过 commit_gate [N01]。

**工程问题** [N01]：路径、环境、传输、你自己脚本和检查的毛病，自己修了接着做，逐次列出。停下来报的：G-1 不过；要碰访问块之外的路径；原因说不清。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪些地方。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C12]。允许用子代理和工作流；代理的结论要由保存下来的脚本重新推出才能写进交付 [N01]。

## 3 我读了什么，没读什么

读了：我那三份原件与补充 01 里关于机器和卡的各行；241 占卡读数报告；读取线输入清单里 06 所在位置那两行 [C01][C02][C03][C08][C05][C07]。没读：你的生产程序与队列脚本、Wayformer 那条链的结束标记写在哪里、241 上 06 检查点的确切路径、`/home` 的空间。所以这几项都写成由你读出并写明出处，访问块按整棵 MTR 目录列 [N01]。

```access
READ   | pc  | T5\cl1138_supp_mtr_womd_s06_leg_on_241_gpu1
READ   | pc  | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\*
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/mtr_formal_241
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1
FORBID | 142 | *
FORBID | 118 | *
FORBID | 243 | *
```

```claims
C01 | sha | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | e62b1c882cf96021f816c4b3c93c1b052aef2b381f952457f1502e730800ff6c
C02 | sha | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | f4e4b1ed9ef2bd89ec843ec25834cfe4a2369ca366e84acd9e4aefdcf3359b7b
C03 | sha | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k\DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r3.md | adcd14c2fea31f726d7403788d1ac932c4407e510456b43f82394c43b341c04d
C04 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 13 | contains "估计到 12-14 06:44 前后"
C06 | line | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1519_FOUR_RULINGS.md | 7 | contains "每张卡都要有"
C07 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1132_answer\M6_MTR_INPUTS_r3.md | 20 | contains "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal"
C08 | sha | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md | 90dba0e144d7daa78293d3d0a5f73fd4d5749783475e8b17b5a2b5f70ad2401a
C09 | line | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md | 26 | contains "同一台机器、同一张卡、同一个环境包、同一份检查点与配置"
C10 | plan | CL1138.G-1:G-5
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 57 | contains "两个的目标都是 GPU1，都在等放行文件"
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```
