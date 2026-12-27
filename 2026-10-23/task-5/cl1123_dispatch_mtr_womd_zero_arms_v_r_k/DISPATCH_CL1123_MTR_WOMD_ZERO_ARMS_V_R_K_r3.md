# 派发 CL1123：MTR WOMD 三颗补登记的零幅两臂（闸 V、闸 R）和 K 键往返，接在共用表 80 行之后；另问读取线一个只读问题

Tier 1 - 判错的代价：零幅臂算错或漏算，读了真值才发现重测读法的前提缺账本；恢复途径：三项都不读标签，可重算 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-13 22:04，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件取代同目录未交出的首稿 DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K.md 与第二稿 DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r2.md（提交门两次都因标注拒绝：性质表与验收计划缺 plan 声明、一处措辞未标、一个标签位置在分号之后；两份回执保留；实质与判据未改，性质编号改为 Z-1 到 Z-5）[N01]。
两个收件会话，各做自己那一节 [N01]：
- 甲节：交付 `T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.md` 的会话（MTR WOMD 执行）[C01]。
- 乙节：交付 `T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md` 的会话（读取线）[C02]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C12]

转发即可执行，发出即为对甲节三项运行的批准 [N01]。本件不含读真值、打分、往 241 传输、停别人进程的授权 [N01]。把关与理由见 CL1122 [C03]。

## 0 统筹的错（两个会话都请记下）

我在 CL1117 里写 MTR 的噪声要在每颗读取之前齐。错了：负责人 12-11 已经定了噪声不拖主线读数 [C04][C05]。CL1122 做了更正 [C03]。MTR WOMD 线指出这一点，是对的 [C01]。

## 1 甲节（MTR WOMD）：三项，都不读标签

允许用子代理和工作流；代理的结论要由保存下来的脚本重新推出才能写进交付，交付附代理工具调用的范围记录 [N01]。

| 性质 | 保护什么 | 必须失败的情形 [C13] |
|---|---|---|
| Z-1 N2 零幅，按正式账本的分批重做完整账本；每个动作与正式账本同键的动作逐位一致 [C06] | 重测读法第 1 步的前提 [C07] | 改一个动作的一个值的一位；少一个键 [N01] |
| Z-2 重做出来的键集合与该颗正式账本的键集合相同，无重复 [N01] | 比的是整份账本，不是其中一部分 [N01] | 多一个键；一个键出现两次 [N01] |
| Z-3 N1、N1b 零幅，走正幅的生产路径与分批，全部抽取都前向；每一行与正式账本的 S0 比：6 个模态全部 60 帧 x、y 的最大绝对差不超过 1e-3 m，Top-1 相同；模态概率的最大差照报；另记最大差，超过 1e-4 m 要查明原因写进报告 [C08] | 正幅各臂走的那条生产路径在零幅下还原得出正式预测 [N01] | 轨迹都在容差内但 Top-1 变了；最大差 2e-3 m [N01] |
| Z-4 R 用的程序、检查点、配置与正幅各臂相同，差别只在幅度为零 [N01] | R 核的是生产路径，不是另一条路径 [N01] | 换一种分批 [N01] |
| Z-5 K 键的往返：给每个计划中的输入行一个标记，经生产代码的装批、原样返回标记的替身预测器、正常存储再读回；键到标记的完整映射与独立枚举的清单相同，含后面的批与不满的尾批 [C09] | 窗口内的行错位，这是零幅前向查不出的 [C09] | 同一批里两行对调；丢掉尾批 [N01] |

- N1 与 N1b 的零幅输入相同，装批与存储走同一段代码时 R 做一遍即可；是否走同一段代码请在验收计划里给出依据 [C08]。
- 你写验收计划：每条性质一行，检查脚本的路径与 SHA-256、判据及其出处、一个必须通过和一个必须失败的例子 [C13]；计划的摘要在第一次运行之前记下 [N01]。
- **先后：** 排在共用表 80 行之后，接着用 133、139 两张卡；不打断、不挤占现有队列 [N01]。程序先在 PC 上写好并用合成样例跑通 [N01]。K 不用卡，什么时候做由你定 [N01]。
- **写之前先看磁盘：** 每台写入前读一次可用空间，报出每颗两臂的落盘大小；不够就停下报我，不要删任何东西腾地方 [N01]。
- **落点：** 见访问块。目录名是我指定的新名字，服务器上有没有同名目录我没有核；已有同名目录就停下报我 [N01]。算完照现有各段的做法在 NAS 留一份并核对回执 [N01]。

**停下来报的**（不改任何东西重跑）[N01]：
- V 有任何一个动作不是逐位一致；
- R 有 Top-1 不同，或最大差超过 1e-3 m；
- K 的映射与清单不同；
- 要碰访问块之外的路径、标签或真值。

R 的最大差在 1e-4 m 与 1e-3 m 之间不用停：照登记查明原因，写进报告 [C08]。

**工程问题** [N01]：连接、路径、工具、脚本、调度的毛病自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C10]。

**交付：** 每颗一行的结果表（V 的动作数与不同数；R 的行数、最大差、概率最大差、Top-1 不同数；K 的结果），各产物的位置、大小与摘要，验收计划，claims 块，过 commit_gate [N01]。交付后停下 [N01]。

## 2 乙节（读取线）：一个只读问题，不改代码

你在 CL1114 乙部分做的 MTR 适配件，是照“每颗一次读完，噪声在同一次里”核的 [C02]。负责人 12-11 的话是噪声不拖主线读数；科研（7）据此记的执行方式是每颗两次读取，主线一次，噪声一次 [C05][C11]。

请答 [N01]：
1. 现在的 MTR 适配件与检查，在某一颗的噪声产物不齐时，能不能单读主读数；不能的话卡在哪几个文件、哪几项检查。
2. 要同时支持两种读法（噪声齐了一次读完；不齐则主读数先读、噪声另读），要改什么，几个人日。
3. 两种读法各自在访问记录里是几条。

回答放访问块写的 PC 目录，带 claims 块，过 commit_gate。不改任何代码，不连服务器 [N01]。按现在的外推，噪声在 12-14 夜里就齐，早于读取程序，所以我倾向一次读完；这一问是为了万一某个噪声闸没过时主读数不被拖住 [C03][N01]。

## 3 我读了什么

- 读了：MTR WOMD 线的齐备表交付全文与数表；CL1018 全文；噪声登记补充说明 01 的零幅各条；WOMD 补充说明 04 重测第 1 步 [C01][C11][C06][C07]。
- 没读：生产噪声程序与调度脚本；133、139 的原始读数；正式账本与检查点在两台上的位置；读取线 MTR 适配件的代码 [N01]。所以上表只写性质，不写具体数值；访问块里没有列正式账本、检查点、缓存的路径，它们照现有噪声队列所依据的派发读，范围不变 [N01]。

```access
READ   | pc  | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k
READ   | pc  | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction
READ   | pc  | T5\cl829_mtr_formal_training_entry
READ   | pc  | T5\cl275_noise_controls_v0_2
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | pc  | T5\cl1018_womd_noise_after_main_reads
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/*
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_zero_20261214/*
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_noise_zero_20261214/*
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/*
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd07_139_zero_20261214/*
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd08_139_zero_20261214/*
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h
WRITE  | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\*
FORBID | 241 | *
FORBID | 142 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.md | 606a2b364d8187cff85e3834f7b7d8f88a23d6d2a2304ded10f0753da5756c71
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 4362ca9a7fd56a29bdbd0c2530b8118adf6f6aa3825737b6a823aa9d3d3176ed
C03 | sha | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction\GATE_CL1122_MTR_M0_NOISE_LEDGERS_AND_CL1117_CORRECTION.md | b1fe68337446d301a5e1752b9710678447f0a445d0c746e600daff8b764edb1b
C04 | line | T5\cl1117_gate_reader_stage_h_and_mtr_noise_order\GATE_CL1117_READER_STAGE_H_AND_MTR_NOISE_ORDER_r2.md | 71 | contains "MTR 每颗的噪声账本要在该颗读取之前齐"
C05 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数"
C06 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "零幅时按正式账本的分批重做完整账本，每个动作与正式账本同键的动作逐位一致"
C07 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致（闸 V"
C08 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "6 个模态全部 60 帧 x、y 的最大绝对差 ≤ 1e-3 m，Top-1 相同"
C09 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 18 | contains "零幅前向查不出窗口内的行错位"
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
C12 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C13 | plan | CL1123.Z-1:Z-5
N01 | nocode | 统筹的决定、要求、范围、约束、更正与阅读说明
```
