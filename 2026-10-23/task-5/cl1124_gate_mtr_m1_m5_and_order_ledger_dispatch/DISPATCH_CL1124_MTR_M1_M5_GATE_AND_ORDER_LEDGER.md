# 把关并派发 CL1124：MTR WOMD 输入清单 M-1 至 M-5 接受；登记的顺序对照账本三颗都补，它在主读数那一次里读，所以要在每颗读取之前齐；08 证书合并是 08 读取的前置，今夜自己会完成

Tier 1 - 判错的代价：顺序对照算错或漏算，主读数那一次里缺一项登记读数，只能少报或另开一次没有登记的访问；恢复途径：本件的运行不读标签，可重算 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-13 22:12，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
两个收件会话 [N01]：
- 甲节：交付 `T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M1_M5_MTR_INPUTS_20261213.md` 的会话（MTR WOMD 执行）[C01]。
- 乙节：交付 `T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md` 的会话（读取线）[C02]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C03]

转发即可执行，发出即为对甲节运行的批准 [N01]。本件不含读真值、打分、往 241 传输、停别人进程的授权 [N01]。

## 0 把关结果

| 项 | 出处 | 结果 |
|---|---|---|
| 交付摘要 | 本机重算 [C01] | 与主聊天转来的相同 [N01] |
| 回执 | 回执文件 [C04] | PASS，回执里的摘要等于交付 [N01] |
| 核对脚本的结论 | 核对输出末行 [C05] | 31 项，0 项不同 [N01] |
| M-1、M-2、M-4 | 交付正文 [C01] | 接受；三台的原始读数、分片头文件、事实表我没有打开，按报告与核对输出接受 [N01] |
| M-3 | 交付正文 [C01] | 08 证书 A 部在算，合并身份等它算完由服务器脚本写出；执行方凌晨读一次补交，同意 [N01] |
| M-5 | 核对输出 [C06] | 没有顺序对照账本，属实：三类动作之和等于正式账本动作数 [N01] |

两处自行修复（241 读取超时后补读、核对脚本漏填占位符）都是工程问题，处理得当 [C01][N01]。读取范围超出访问块列的根：都是本线自己的无标签目录，是我在 CL1118 里列少了，不算越界 [N01]。

## 1 两个判断

**顺序对照必须补。** [N01]
- 已签附录 W 把它列为每颗都报的一项，并把它写进签字 B 的范围 [C07][C08]。
- 它出自 WOMD 训练登记的第 6 项，定义在 CL197 第 3 节 A [C09][C10]。
- 读取线的输入清单里已经有这一行，写的是“需独立订单和回执” [C11]。
- 它不是噪声。负责人 12-11 说的是噪声不拖主线读数 [C12]；顺序对照是主线登记读数，在主读数那一次里读。所以三颗的顺序对照账本都要在各自读取之前齐 [N01]。

**08 证书合并是不是主读数的门：是 08 那一颗的。** 附录写正式原语先于证书原语，在同一次按颗的访问里 [C13]，所以 08 读取之前证书要齐并读回通过。按执行方的外推它今夜算完并自动合并 [C01]，比读取早几天，不占日期 [N01]。

**MTR WOMD 最早读数不变：12-18 到 12-20** [C14]。顺序对照每颗 148,468 次前向，外加写一个新程序 [C06]；零幅两臂 12-14 夜里算完 [C14]。卡住日期的仍是读取程序的真实输入阶段和放行件 [N01]。

## 2 甲节（MTR WOMD）：三颗的顺序对照账本，不读标签

允许用子代理和工作流；代理的结论要由保存下来的脚本重新推出才能写进交付，交付附代理工具调用的范围记录 [N01]。

| 性质 | 保护什么 | 必须失败的情形 [C15] |
|---|---|---|
| O-1 对每个窗口的每个占用槽位 o：把对象 o 取出、其余压紧、再把同一个 o 放进最后一个占用槽；内容不变，变的是槽位 [C10] | 登记的动作定义 [C07] | o 的历史改一个值 [N01]；o 没有放在最后一个占用槽 [N01] |
| O-2 每个动作送进模型的对象集合（历史、掩码、位置一起）与该窗原生输入相同，差别在次序 [C16] | 对照的是次序，不是内容 [N01] | 少一个对象 [N01]；掩码与历史错开一位 [N01] |
| O-3 检查点、代码、配置、装批规则与该颗正式账本相同：窗内每 128 个动作一组，实际的不满尾批，不加陪跑行 [C17] | 顺序对照与正式账本可比 [N01] | 换一种分批 [N01] |
| O-4 每个动作绑定窗口、槽位、原对象；键集合与独立枚举的清单相同，无重复 [N01] | 读取线按键接这本账 [C11] | 少一个键 [N01]；一个键出现两次 [N01] |
| O-5 存储的字段与正式分片相同：64 条原始查询的轨迹与概率、实际保留的六个编号与次序 [C16] | 读取线用同一套取数 [N01] | 少存一个字段 [N01] |

- o 本来就在最后一个占用槽时，这个动作的输入与原生相同。这类动作算不算进账本、有多少个，请按 CL197 原文定并在验收计划里写明依据；你报的 148,468 是按删除动作数算的，两者是否相同请核 [C06][C10]。
- 你写验收计划：每条性质一行，检查脚本的路径与 SHA-256、判据及其出处、一个必须通过和一个必须失败的例子 [C15]；计划的摘要在第一次运行之前记下 [N01]。
- 你那边读到的登记原文与上表有出入时，以原文为准，停下把行号报我 [N01]。
- **先后：** 与 CL1123 的零幅两臂一起排在共用表 80 行之后，三项之间的次序你定；不打断现有队列 [C18][N01]。
- **写之前先看磁盘**，不够就停下报我，不删东西腾地方 [N01]。落点见访问块，目录名是我指定的新名字，已有同名目录就停下报我 [N01]。算完照正式账本的做法读回，并在 NAS 留一份核对回执 [N01]。
- **关于 CL1123：** 06 的零幅两臂如果要读 241 上的 06 正式账本，本件访问块里 241 的只读条目同样适用于 CL1123 [C18][N01]。

**停下来报的** [N01]：性质检查不过；要碰访问块之外的路径、标签或真值。连接、路径、工具、脚本、调度的毛病是工程问题，自己修了接着做，逐次列出 [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C19]。

**交付：** 每颗的动作数、位置、大小、四件摘要与读回结果，验收计划，claims 块，过 commit_gate；08 证书的合并身份凌晨读到后一并交 [N01]。交付后停下 [N01]。

## 3 乙节（读取线）

1. MTR WOMD 线交回的输入清单在 [C01]，噪声齐备表见 CL1122 [C14]。你在 M6 里要的正式分片头、输入名单的根、08 两部证书的身份都在里面；请据此更新你的输入清单，不动代码 [N01]。
2. 加一个只读问题，和 CL1123 乙节的三问一起答 [C18]：顺序对照要不要像主账本那样另算一本单动作的证书账本。附录写了正式与证书双算覆盖哪些读数 [C17]，我读不出顺序对照在不在里面，请按原文给行号 [N01]。要的话每颗是 148,468 次单动作前向，我再派 [N01]。
3. 真实无标签输入阶段的派发我还欠着，等三条线的输入回齐后发 [N01]。

## 4 我读了什么

- 读了：交付全文；核对输出的末六行；附录 W 开头到访问边界的各条；WOMD 训练登记顺序对照那一项；CL197 第 3 节 A；读取线的 M6 输入清单 [C01][C05][C07][C09][C10][C11]。
- 没读：三台的原始读数；分片头文件与事实表；生产程序与编辑器代码；CL197 引的判读规则文件 [N01]。所以上表只写性质，不写具体数值 [N01]。

```access
READ   | pc  | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch
READ   | pc  | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k
READ   | pc  | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction
READ   | pc  | T5\cl829_mtr_formal_training_entry
READ   | pc  | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep
READ   | pc  | T5\cl205_womd_training_registration
READ   | pc  | T5\cl197_womd_probe_stage1
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1124_order\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206
READ   | 139 | /var/tmp/thsxw_mtr_womd07_139_20261210
READ   | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212
READ   | 133 | /var/tmp/thsxw_mtr_womd08_133_20261212
READ   | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_order_20261214/*
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_order_20261214/*
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_order_20261214/*
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_order_20261214/*
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd07_139_order_20261214/*
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd08_139_order_20261214/*
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h
WRITE  | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\*
FORBID | 142 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M1_M5_MTR_INPUTS_20261213.md | 4ad07f918261de968d1251d17cef4b91278ccb24f8f50c42e0e4cc1199182c29
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 4362ca9a7fd56a29bdbd0c2530b8118adf6f6aa3825737b6a823aa9d3d3176ed
C03 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\CLAIMS_DELIVERY_CL1118_M1_M5_MTR_INPUTS_20261213.txt | 2597466be906d9e7a8305d0592b29ca195305b4fc0ed6bff505e1bad0384f637
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 52 | contains "TOTAL checks 31, different 0"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 49 | contains "an order ledger would need 148468 forwards per seed"
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 265 | contains "restore that same object to the last occupied slot, changing order but not content"
C08 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 399 | contains "own order comparison"
C09 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 70 | contains "顺序对照（CL197 第 3 节 A）"
C10 | line | T5\cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md | 38 | contains "再把同一个 o 放进最后一个占用槽（内容不变，只变槽位）"
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M6.tsv | 15 | contains "需独立订单和回执"
C12 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数"
C13 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "formal primitives precede certificate primitives with separate receipts in the same later-released per-seed process/access"
C14 | sha | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction\GATE_CL1122_MTR_M0_NOISE_LEDGERS_AND_CL1117_CORRECTION.md | b1fe68337446d301a5e1752b9710678447f0a445d0c746e600daff8b764edb1b
C15 | plan | CL1124.O-1:O-5
C16 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "Keep object histories, masks and positions together. Store 64 raw-query trajectories/probabilities and the actual six NMS-returned IDs/order per forward"
C17 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "formal consecutive groups of 128 actions within each window with the actual partial tail and no companion rows"
C18 | sha | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k\DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r3.md | adcd14c2fea31f726d7403788d1ac932c4407e510456b43f82394c43b341c04d
C19 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的核对结果、决定、要求、范围、约束与阅读说明
```
