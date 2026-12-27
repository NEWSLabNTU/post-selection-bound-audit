# 派发 CL1114：31 槽 WOMD 读取器己段——DenseTNT、NDPNet 主读取剩下的程序现在就做完，MTR 的账本适配同时起；都在 PC 上，不读真值

Tier 1 - 判错的代价：主读取的程序到签字那天还没写完，三个 WOMD 格的读数各晚几天；恢复途径：本段全部在 PC 上用合成真值做，不连服务器，不读真值，可以重做 [N01]。
Action: run [C02]

写于 2026-12-13 21:20，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\REPORT_CL1084_G_r2.md` 的会话（读取线）[C01]。
转发即可执行。本件不含读真值、写访问记录、连服务器的任何授权 [N01]。

## 0 为什么现在做

- 负责人 12-13 21:09 定：有检查点、要写进论文的几块现在推到底，其中有 MTR WOMD、DenseTNT WOMD、NDPNet WOMD [C03]。这三格的读数都要经过你这条线 [N01]。
- 你在戊段报告里估：到 DenseTNT 第一颗正式读取，正式配置、生产分片读法和剩余模块要三到六人日 [C04]。这一步不依赖签字，也不依赖我还欠的 E-8、E-9 结论，所以现在就做 [N01]。
- 戊段之后你停着等我，是我的延误：我 13:41 接受了 E-1 到 E-7，却没有接着派下一段 [C05]。
- 允许用子代理和工作流，建议甲、乙两部分并行。代理的结论要由保存下来的脚本重新推出才能写进交付；交付附代理工具调用的范围记录；代理同样受检查纪律和下面“不做”的约束 [N01]。
- 期望值由你的验收计划从条文、代码或原始输出读出，我只写性质 [N02]。

## 1 甲：DenseTNT、NDPNet 主读取剩下的程序（先做）

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| H-1 | 覆盖表：冻结合同和 R1 里主读取（T1）要产出的每一行，逐行写候选里哪个函数产出、在哪次合成运行里验过；还没有的写“未做”和原因 [C06][C07] | 正式那次不会才发现缺一个登记的量 [N02] | 从覆盖表里删掉任一登记行 [C30] |
| H-2 | 你报告第 2 节第 4 步列的剩余模块全部做出并在合成真值上验过：原输入第二轮、适用的策略与控制、第 12 项之后的投影、三颗联合、独立重算、正式控制器、披露边界 [C04] | 同上 [N02] | 每个模块各一个单字段改动，例如联合时一颗的窗口名单少一个窗；独立重算与主算故意差一个动作 [C30] |
| H-3 | 正式配置：身份没有填全（三颗检查点、账本回执、名单、折、代码摘要任缺一项）就拒绝，且拒绝发生在访问预留之前 [C07] | 配置不全不占用一次读取 [N02] | 留空任一项 [C30] |
| H-4 | 生产读法按流读真实布局的整库，不一次装进内存；在 PC 上用按真实建表语句造的合成库量出每十万行的用时和内存峰值，写明量的是多大的库、外推到整库靠什么 [C08] | 241 上那一次不因内存或用时失败 [N02] | 无；这是测量，我拿到数再定要不要设界 [N02] |
| H-5 | 选择臂 S 非空时选中的动作键正确：造一套 S 不弃权的合成算例来核。戊段两套算例里 S 全部弃权，这一条没有被碰到过 [C09] | W2 的含义 [N02] | 选中键换成同窗另一个动作 [C30] |
| H-6 | NDPNet 的输入清单，格式照戊段 E-7 那份，逐行写现在在哪、缺什么；另写明 NDPNet 要不要像 DenseTNT 那样先取一份真实无标签的 S0 行来验适配，要的话写清取哪些列 [C10] | 我一次向 NDPNet 账本线要齐 [N02] | 无 [N02] |

说明 [N01]：
- 训练侧 C-train 表仍然没有。W3 照戊段的做法记为待定，不挡 W4、W2 和安慰剂比值 [C05]。
- E-8（规格修订候选）和 E-9（正对照方案）我还没有把关，12-14 12:00 前给结论。本段的程序按你的候选写；我若改条文，你再跟着改，这部分返工算我的 [N01]。
- 噪声读取、曲线读取仍不在本段 [N01]。

## 2 乙：MTR WOMD 的账本适配（与甲并行）

你在甲段附表里写“未定位独立 MTR 复现登记及 WOMD 附录”[C11]。它存在并已签字，现在给你 [N01]：

- 登记正文，WOMD 部分是附录 W [C12]。
- 负责人对附录 W 的签字记录 [C13]。
- 三颗正式账本的清单表（MTR WOMD 线交的）[C14]。证书账本 06、07 已读回，08 还在 139 上跑，执行方外推 12-14 凌晨结束；我没有连服务器 [C15]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| M-1 | 适配读 MTR 真实写出的分片格式：按你附表 M2 的对照，用生产写出程序本身造合成分片来验，不用仿造字段 [C16] | 适配没有碰过真实格式就去读真值 [N02] | 动作身份向量错一位；分片摘要与清单不符；窗口名单次序换两个 [C30] |
| M-2 | 两套输出分开算：Top-1 与切换按原 64 条查询，最高分并列取最小下标；概率加权的量用全部 64 条的原概率，不重新归一；minADE6 用实际保留的六条 [C17][C18] | 附录 W 定的输出约定 [N02] | 造 64 条与保留六条故意不同的合成例，把两套互换 [C30] |
| M-3 | 正式（窗内连续 128 一组）与证书（单动作）两套装批的身份都保留；读数取正式账本，证书只做登记允许的敏感性 [C19] | 正式账本为准这一条 [N02] | 把证书账本当正式账本喂入 [C30] |
| M-4 | 逐行适用表：附录 W 的每一条（W.1 到 W.5，含来源对照表的每一行），写适用、怎么算、缺什么输入；拿不准的写“待统筹定”，不要自己定 [C12] | 读数与已签登记逐条对得上 [N02] | 从表里删掉任一条 [C30] |
| M-5 | 单列一张表：附录 W 里所有说到“每颗种子几次读取、哪些原始量在同一进程、噪声在不在这一次”的句子，给行号和原文，不下结论 [C20][C21] | 我要据此定噪声队列在不在 MTR WOMD 主读取的前面；这是我欠负责人的一条结论 [N02] | 无 [N02] |
| M-6 | MTR 的输入清单，格式照 E-7：账本与回执、SELECTION 与名单、历史与地图输入、折、真值源、阈值 Delta_MTR_W 所需的量、C-train 表 [C10][C22] | 我一次向 MTR WOMD 线要齐 [N02] | 无 [N02] |

说明 [N01]：
- 你附表写“实际 dtype 待一份正式 NPZ 字段头确认”[C23]。PC 上有没有正式分片我没有查。没有的话写进 M-6，我向 MTR WOMD 线要一份只读的字段头读回；你不要自己连服务器 [N01]。
- 阈值、端点的判读句、带的水平都以附录 W 为准，本段只在合成数上验算法，不产生任何真实读数 [C22]。

## 3 先后与交付

- 甲先交，乙随后；哪一部分先好先交，不必等齐 [N01]。
- 每份交付：验收计划（上表每条一行，摘要记在第一次运行之前）；候选与检查器的摘要；原始输出；自行修复清单；末尾附 claims 块并通过 commit_gate [C30]。
- 交付位置：`T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\` [N01]。
- 每份交付末尾写一句：到 DenseTNT 第一颗、到 MTR 第一颗正式读取，你这边还差什么、各要多久、依据什么 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C24]。

**不做** [N01]：不连服务器；不读、不列真值、封存件、访问日志和受禁目录；不改 dev35、冻结的合同与 R1、已签登记、任何已签或已推送文件的字节；不删任何东西；不产生任何真实读数。

**工程问题** [N01]：路径、环境、你自己的脚本和检查的毛病，自己修了接着做，次数不限，逐次列出。停下来报的只有：要改判据或登记的量；要碰上面“不做”里的东西；原因说不清。

## 4 我读了什么

- 全文：你的戊段报告 r2；E-7 输入清单；甲段 MTR 附表；乙段设计页；已签 MTR 登记的附录 W（第 259 到 354 行）；我对戊段的把关记录 [C01][C10][C25][C26][C12][C05]。
- 没读：你的候选代码；E-8 修订候选与 E-9 方案页（我欠，12-14 12:00 前读完并给结论）；读取器规格 v0.3 正文；合同 r3 冻结件除控制表与读取次序表以外的部分；附录 W 所引的 C12 原文；MTR 的生产写出程序 [N01]。H-1、M-4 两张表正是为了让这些地方逐条对上，表交回后我逐行核 [N01]。

SUPERSEDED-OK check_pc_r2.py 同目录的 check_s0.py、check_docs_r2.py 是别的检查器，不是它的新版

```access
READ   | pc  | T5\cl1114_dispatch_reader_stage_h_main_read_rest_and_mtr
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\rows
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ   | pc  | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult
READ   | pc  | T5\cl783_mtr_design_r10
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
READ   | pc  | T5\cl436_womd_reader_implementation
WRITE  | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\*
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\REPORT_CL1084_G_r2.md | e9d146ef15cfacd93e444613a77bfca90f99435acca69034536bec78f698475b
C02 | exec | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_pc_r2.py | e71ea93069708cebea6fc35102eeba6dec8bac35666250d248caa8fc4e83c1bb
C03 | line | T5\cl1113_mainline_five_blocks_backward_plan\USER_INSTRUCTION_20261213_2109_FIVE_BLOCKS_FIRST.md | 7 | contains "DenseTNT和NDPNet的全部做完"
C04 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\REPORT_CL1084_G_r2.md | 45 | contains "初估三至六人日"
C05 | sha | T5\cl1090_gate_cl1084_reader_stage_e_return\GATE_CL1090_CL1084_READER_STAGE_E_RETURN.md | d5f897b5d613bac0726da2edd57c7651698ba98cd7e3f1180ccbb9e8fc6b1e8e
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C08 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\REPORT_CL1084_G_r2.md | 45 | contains "PC 快照不能直接外推整库峰值"
C09 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\REPORT_CL1084_G_r2.md | 53 | contains "两套 21 窗中 S 均全弃权"
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 8 | contains "未定位独立 MTR 复现登记及 WOMD 附录"
C12 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C13 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 8 | contains "The owner signs Annex W"
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C15 | line | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | 20 | contains "12-14 01:19"
C16 | line | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 18 | contains "side_json"
C17 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "Store 64 raw-query trajectories/probabilities and the actual six NMS-returned IDs/order per forward"
C18 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 293 | contains "without renormalization or NMS truncation"
C19 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "formal consecutive groups of 128 actions within each window"
C20 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "one-process-per-seed rule governs the combined authorized WOMD reading"
C21 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 289 | contains "preserve one authorized evaluation read per seed after preparation"
C22 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 305 | contains "Define Delta_MTR_W = 0.01 times the mean native scene-equal Top-1 ADE over the usable designated fits"
C23 | line | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 19 | contains "实际 dtype 待一份正式 NPZ 字段头确认"
C24 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 647a4eadfe18c1bff4e61aa887494899298b6a38065545e04cf014708780e562
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\DESIGN_CL1027.md | 01a062ac6f57d01a5c332733940c4a3f214c2efb074364a2a3435ad506470f85
C30 | plan | CL1114.H-1:M-6
N01 | nocode | 统筹的决定、要求、范围、延误说明与阅读说明
N02 | nonacceptance | 此句说明性质的用途或分工，不是验收条目
```
