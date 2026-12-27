# 排程 CL1113：五块主线的倒排表、用卡重排、要负责人签字或裁定的单子

Tier 1 - 判错的代价：五块里某一步排错先后或漏排，读数晚到一两天；恢复途径：本件不放行任何运行、读真值或占卡，每一步另有放行件，排错了改排即可 [N01]。
Action: none

写于 2026-12-13 21:15，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：主聊天（中转）与负责人 [N01]。本件是统筹的排程记录，取代 `T5\cl1082_mainline_priority_and_card_schedule` 里那份记录的第 3、5 节（优先级与用卡），其余各节不动 [C02]。

## 0 依据

- 负责人 21:09 的原话已存快照 [C01]。五块：AutoBot 全部、Wayformer nuPlan 全部、MTR WOMD 全部、DenseTNT WOMD、NDPNet WOMD [C01]。
- MTR nuPlan 和 Wayformer WOMD 不在这句话里，我把它们排在五块之后；它们在 142 上的训练不占五块要用的卡，照常进行 [N01]。
- 服务器上的状态全部来自执行方的交付或我以前的把关记录，我没有连服务器 [N01]。
- 下面的日期都是我的估计，不是实测；每个估计后面写了它靠什么 [N01]。

## 1 倒排表

### 1.1 AutoBot（两格登记读数已开；剩多对象的两次补充读取）

| 步 | 谁做 | 卡 | 卡在哪 | 最早 |
|---|---|---|---|---|
| 多对象 WOMD：开标签前的走查表、证据清单、签字单 | 统筹（我欠的） | 无 | 我没写。交付在 12-12 已到，我一直没把关 [C03] | 12-14 12:00 交负责人 [N01] |
| 多对象 WOMD：正式运行（开一次 WOMD 标签） | 交付 CL1020-29 的会话 [C03] | 241 GPU0，约 30 到 45 分钟（执行方交付里的估计，我没有核）[C03] | 负责人签字 | 签字当天 [N01] |
| 多对象留出集：派发 | 统筹（我欠的）[C04] | 无 | 我没写；设计页定的次序是 WOMD 在留出集之前 [C05] | 12-14 夜里写出 [N01] |
| 多对象留出集：演练、前向、读一次 | 7b 线的会话 [C06] | 241 一张卡，2 到 3 小时不含演练（该线自己的估计）[C06] | 上一行；负责人签字（留出集访问） | 12-16 到 12-17 [N01] |

12-29 前：能，余量大。风险在我写件的速度和签字 [N01]。

### 1.2 Wayformer nuPlan（链最长）

| 步 | 谁做 | 卡 | 卡在哪 | 最早 |
|---|---|---|---|---|
| D2 正式读取 | 已做完并接受 [C07][C08] | 无 | 无 | 已完成 |
| 盲终拟合替身（两遍一致；241 CPU 上实测用时与内存） | Wayformer nuPlan 执行会话 | 无（CPU） | 12-12 已派 [C09][C10]；该线交付目录里我没有见到这一段的报告（我列了目录里的报告文件名）[N02] | 12-14 白天 [N01] |
| 暴露普查的两项核对、L 切点搜查 | 同上 | 无 | 同上 [C09] | 12-14 白天 [N01] |
| 盲终拟合放行件（走查表、证据清单、GPT 一侧复核、访问预留） | 统筹 | 无 | 等替身报告；负责人签字 | 12-14 夜里交签 [N01] |
| 三颗全开发集盲终拟合 | 执行会话 | 241 一张卡或 CPU，11 到 21 小时 [C11] | 签字 | 12-15 夜里结束 [N01] |
| 7b 第 1 到 12 项核对，负责人签第 13 项 | 统筹备料，负责人签 | 无 | 12 到 36 小时的审查窗口 [C12] | 12-16 到 12-17 [N01] |
| 受保护构建 | 执行会话 | CPU，2 到 5 小时 [C13] | 7b 签字 | 12-17 [N01] |
| 留出账本前向 | 执行会话 | 一张卡，8 到 14 卡时 [C14] | 上一行 | 12-17 到 12-18 [N01] |
| 无标签套用与封存 | 执行会话 | CPU，2 到 4 小时 [C15] | 上一行 | 12-18 [N01] |
| 接留出标签（一次） | 执行会话 | 未定 | 负责人签字 | 12-18 到 12-20 [N01] |

- 中转附言里问的两项：开发集上的供体比值在 12-08 作为探索性读数读过，见该交付 [C16]；留出集上的 ρ 随上表末行那一次读。Wayformer nuPlan 的正对照做没做，我没有查到记录，未核；我在 12-14 12:00 前查清，没做就排进替身那一步之后 [N01]。
- 12-29 前：能，如果签字不拖；上表各段相加约 4 到 6 天，余量 9 天左右 [N01]。12-20 前拿到留出读数要每一步都顺 [N01]。

### 1.3 DenseTNT WOMD

| 步 | 谁做 | 卡 | 卡在哪 | 最早 |
|---|---|---|---|---|
| 三颗主账本 | 已齐 [C17] | 无 | 无 | 已完成 |
| 读取器规格修订候选（E-8）把关；全规模正对照方案（E-9）审定 | 统筹（我欠的）[C18][C19] | 无 | 我还没读完读取器规格 v0.3 与 R1 七条 | 12-14 12:00 [N01] |
| 241 上真值来源的指定（文字我写） | 统筹写，负责人指定 | 无 | 我没写 | 12-14 交 [N01] |
| 账本的无标签抽取件从 133 运到 241；服务器上的真规模预检与埋入信号的演练 | 读取线与 DenseTNT 账本线 | 无（CPU） | 上两行 | 12-15 [N01] |
| 首次主线读取的放行件（走查表、证据清单、GPT 一侧复核） | 统筹 | 无 | 上一行；负责人签字 | 12-15 夜里交签 [N01] |
| 读取（三颗，各一次） | 读取线 | 无（241 CPU） | 签字 | 12-16 [N01] |

12-29 前：能。卡不是瓶颈，瓶颈是我欠的三份文件 [N01]。

### 1.4 NDPNet WOMD

| 步 | 谁做 | 卡 | 卡在哪 | 最早 |
|---|---|---|---|---|
| 08 主账本跑完并交读回 | NDPNet 账本线 | 243 | 在跑；我上午的估算是 12-14 04:07 到 07:01 结束 [C20] | 12-14 上午 [N01] |
| 三颗账本的摘要表与读回核对（照 DenseTNT 那三轮做） | 同上，统筹派 | 无 | 上一行 | 12-14 [N01] |
| 读取器适配（NDPNet 的账本格式） | 读取线，统筹今晚派 | 无 | 派发件我还没写 | 12-15 [N01] |
| 正对照服务器段、放行、读取 | 同 1.3，接在 DenseTNT 后面 | 无（241 CPU） | 负责人签字 | 12-17 [N01] |

12-29 前：能 [N01]。

### 1.5 MTR WOMD

| 步 | 谁做 | 卡 | 卡在哪 | 最早 |
|---|---|---|---|---|
| 登记 | 已签（附录 W，签字 B）[C21][C22] | 无 | 无。我上午排程里写“登记不存在，我写”是错的，已在 CL1108 更正 [C23] | 已完成 |
| 08 证书账本（139） | MTR WOMD（241）会话 | 139 | 在跑，执行方外推 12-14 01:19 结束 [C24][C25] | 12-14 凌晨 [N01] |
| 三颗正式与证书账本的验收与摘要表 | 同上 | 无 | 上一行 | 12-14 [N01] |
| 读取器适配（MTR：64 条原始查询与实际六条的存法） | 读取线，统筹今晚派 | 无 | 派发件我还没写 | 12-15 到 12-16 [N01] |
| 正对照服务器段、放行、读取 | 读取线、统筹 | 无（241 CPU） | 负责人签字；下面一条未定的问题 | 12-17 到 12-18 [N01] |

- 附录 W 的主终点是 W4，W2 是关键次要 [C26]。阈值 Delta_MTR_W 在三颗的可用性判定之后、端点带之前算定 [C27]。
- **一条我还没读清的约束：** 附录 W 写每颗种子一次获准的评估读取，正式与证书的原始量在同一进程里 [C28][C29]。噪声对照的读取是否也要并进这一次，我没有读完相关条款，未核 [N01]。如果要并，133、139 上的噪声队列（执行方外推 12-14 14:32 到 17:51 算完 80 行 [C30]）就在这一格的关键路径上；如果不并，主线读取不等噪声 [N01]。我在 12-14 12:00 前读完并写出结论；需要裁定再提 [N01]。
- 12-29 前：能 [N01]。

## 2 用卡重排

| 卡 | 现在（执行方报告） | 重排后 |
|---|---|---|
| 241 GPU0 | 未核 | 归五块：先多对象 WOMD 正式运行，再 Wayformer nuPlan 的盲终拟合（若定在卡上）、留出前向、多对象留出前向 [N01] |
| 241 GPU1 | Wayformer WOMD 的账本链 | Wayformer WOMD 现在排在五块之后：五块里有任务要第二张卡时，它在段间让卡；没有时照跑，不空卡 [N01] |
| 241 CPU | D2 已结束 | 三个 WOMD 格的正对照与读取、盲终拟合替身都在这里；同一时刻不超过两条线，先 DenseTNT [N01] |
| 133、139 | MTR WOMD 证书与噪声队列 [C24] | 五块里没有能放到这两张卡上的 GPU 任务（WOMD 读取在 241 的 CPU 上做，真值不出 241）[N01]。队列照跑；附录 W 那条约束读清后再定它算不算主线 [N01] |
| 118 两张 | DenseTNT 零幅噪声 | 不动（负责人 12-13 中午说过 118 不停）。留出前向能否放 118 以缩短 1.2 的链，要到 7b 定机器时才能定 [N01] |
| 243 | NDPNet 08 主账本 | 跑完后五块里没有 GPU 任务给它 [N01] |
| 142 GPU0、GPU1 | MTR nuPlan 08（今晚按实验室借卡停下）、Wayformer WOMD 08 训练 | 不在五块里，五块也用不到这两张卡；照原安排 [N01] |

结论：五块的 GPU 需求集中在 241 的两张卡，合计约 25 到 45 卡时 [N01]。其余几张卡闲不闲不影响五块的日期；影响日期的是我欠的文件和签字 [N01]。

## 3 今晚就能动的（不需要签字）

这三条不含新的授权，是已发派发件里没交的部分或各线本来要交的东西，转给对应会话即可 [N01]：

1. **Wayformer nuPlan 执行会话：** 派发 CL1025 第 4 节（盲终拟合替身，含 241 CPU 上三颗的用时与内存）、第 3 节（暴露普查两项核对）、第 5 节（切点搜查）还没交，现在做，先替身 [C09][C10]。该件的范围与约束不变 [C09]。
2. **MTR WOMD（241）会话：** 139 上 08 证书结束后，在下一次报告里加上三颗证书账本的读回结果与整库摘要，和已有的正式账本表放在一起 [C24]。
3. **NDPNet 账本线：** 08 主账本结束后照 DenseTNT 08 那份的格式交最终交付（窗数、行数、读回）[C17]。

要我先写件才能动的，按这个次序写 [N01]：
- 今晚：给读取线的派发（MTR 与 NDPNet 的账本适配，PC 上做，不连服务器，不读真值）[N01]。
- 12-14 12:00 前：E-8 把关与 E-9 审定；多对象 WOMD 的走查表、证据清单、签字单；附录 W 那条约束的结论；Wayformer nuPlan 正对照的现状 [N01]。
- 12-14 夜里：241 真值来源指定的文字；多对象留出集派发；盲终拟合放行件（等替身报告）[N01]。

MTR nuPlan 08 的甲步交回件（约 22:06 以后到）我照收照审，排在上面“今晚”那一件之后；续训放行件要等卡还回来，不挤占五块 [C31]。

## 4 要负责人签字或裁定的

| 事 | 我什么时候交到你手上 | 请在什么时候前回 |
|---|---|---|
| 多对象 WOMD 开标签的签字 | 12-14 12:00 | 12-14 晚 [N01] |
| 241 上 WOMD 真值来源的指定（DenseTNT、NDPNet、MTR 三格共用） | 12-14 夜里 | 12-15 上午 [N01] |
| Wayformer nuPlan 盲终拟合的放行签字 | 12-14 夜里 | 12-15 上午 [N01] |
| DenseTNT WOMD 首次主线读取的放行签字 | 12-15 夜里 | 12-16 上午 [N01] |
| 多对象留出集那一次读取的签字 | 12-15 | 12-16 [N01] |
| NDPNet WOMD 首次主线读取的放行签字 | 12-16 | 12-17 [N01] |
| Wayformer nuPlan 7b 第 13 项 | 12-16 | 12-17 [N01] |
| MTR WOMD 首次主线读取的放行签字 | 12-17 | 12-18 [N01] |
| Wayformer nuPlan 接留出标签的签字 | 12-18 | 12-18 到 12-19 [N01] |

现在不需要你裁定的：卡的调度（你交给我了）；142 上两条训练线的先后（已定）[N01]。可能要你裁定的一条：1.5 节那条约束，如果读下来是“噪声要并进同一次读取”[N01]。

## 5 读了什么，没读什么

- 读了：负责人原话；我上午的排程记录全文；Wayformer nuPlan 到 12-29 的服务器清单的任务表；派发 CL1025 全文；交接件第 0 到 4 节；12-11 倒排表第 2 到 4 节；已签 MTR 登记的附录 W；我对 D2 正式读取、读取线戊段、MTR WOMD 共用表的三份把关记录 [N01]。
- 没读：多对象 WOMD 交付的部署包与结果；7b 线清单除多对象几行以外的部分；读取器规格 v0.3；附录 W 引的 C12 原文；NDPNet 账本线 12-13 的各份报告原文 [N01]。这些都在 PC 上，是我接下来写各件之前要读的，不是本件可以略过的 [N01]。

```claims
C01 | line | T5\cl1113_mainline_five_blocks_backward_plan\USER_INSTRUCTION_20261213_2109_FIVE_BLOCKS_FIRST.md | 7 | contains "Autobot的要全部做完"
C02 | sha | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 35d7e357d0a7239689e0838ee5ecfb80b34691f780f26e99bd196fe51e07ea0e
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C04 | line | T5\cl1021_handoff_keyan_8\HANDOFF_CL1021_KEYAN_8.md | 77 | contains "多对象留出集那一次读取的派发"
C05 | line | T5\cl999_heldout_protected_build_prep\SERVER_TODO_7B_LINE_BEFORE_1229_20261211.md | 24 | contains "设计页定的次序是开发集、WOMD、留出集"
C06 | sha | T5\cl999_heldout_protected_build_prep\SERVER_TODO_7B_LINE_BEFORE_1229_20261211.md | 26d43f0227f7490fc1ddd2b63a77411e50765a5f0188a46d5029101831341e9f
C07 | sha | T5\cl1088_gate_cl1085_wf_d2b_formal_return\GATE_CL1088_CL1085_WF_D2B_FORMAL_RETURN_r2.md | 861b091d9b14bee443084f8e6086897b6270ad7cb9daa9716c13caf6a5fc5847
C08 | line | T5\cl1088_gate_cl1085_wf_d2b_formal_return\GATE_CL1088_CL1085_WF_D2B_FORMAL_RETURN_r2.md | 12 | contains "开发标签表读了一次，退出码 0"
C09 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C10 | line | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 74 | contains "丙：盲终拟合替身"
C11 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 27 | contains "11–21 小时"
C12 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 28 | contains "12–36 小时"
C13 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 29 | contains "2–5 小时"
C14 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 30 | contains "8–14 卡时"
C15 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 31 | contains "2–4 小时"
C16 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_SUPP02_FDE_r2.md | fe82a27c10e96d7ad8557035188b50ed551514e48a93cb3023ae37d02e069735
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
C18 | sha | T5\cl1090_gate_cl1084_reader_stage_e_return\GATE_CL1090_CL1084_READER_STAGE_E_RETURN.md | d5f897b5d613bac0726da2edd57c7651698ba98cd7e3f1180ccbb9e8fc6b1e8e
C19 | line | T5\cl1090_gate_cl1084_reader_stage_e_return\GATE_CL1090_CL1084_READER_STAGE_E_RETURN.md | 11 | contains "E-8（规格修订候选）本件不把关"
C20 | line | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 77 | contains "12-14 04:07 到 07:01"
C21 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C22 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 8 | contains "The owner signs Annex W"
C23 | line | T5\cl1108_ruling_mtr_nuplan_s06_first_and_correction\RULING_CL1108_MTR_NUPLAN_S06_FIRST_AND_CORRECTION.md | 12 | contains "这句是错的"
C24 | sha | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | a07798f0bd41917fdcaffc431b49ea05db4a2a6c25f77142f0135c510a51f1c2
C25 | line | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | 20 | contains "12-14 01:19"
C26 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 320 | contains "Primary: J(C-eval)"
C27 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 305 | contains "Calculate it after all seed usability dispositions and before endpoint bands/statuses"
C28 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 289 | contains "preserve one authorized evaluation read per seed after preparation"
C29 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "one-process-per-seed rule governs the combined authorized WOMD reading"
C30 | line | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | 27 | contains "12-14 14:32 到 17:51"
C31 | sha | T5\cl1112_gate_mtr08_delivery03_five_points\GATE_CL1112_MTR08_DELIVERY_03_FIVE_POINTS.md | cf84bdb1385123d43a47ead590e68f22b52cd59d147ef9f7cda38a28d4fe6ccc
N01 | nocode | 统筹的排程、估计、判断、欠件清单与未核说明
N02 | nocode | 统筹对交付目录里报告文件名的观察，目录见同一行的派发件
```
