# 把关 CL1117：读取线 CL1114 甲、乙两部分接受为“PC 合成阶段完成”；MTR 噪声按已签文本要和主读数在同一次访问里；三个 WOMD 格的新日期

Tier 1 - 判错的代价：把合成短步的通过当成可以放行读取，或把 MTR 噪声排错先后，损失一颗种子的那一次读取；恢复途径：本件不放行任何读取，结论可在放行前改 [N01]。
Action: none

写于 2026-12-13 21:45，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件取代同目录未交出的首稿 GATE_CL1117_READER_STAGE_H_AND_MTR_NOISE_ORDER.md（提交门因“没读”那一行缺一个标签拒绝，回执保留；实质与判据未改）[N01]。
收件：交付 `T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md` 的会话（读取线），并抄负责人与主聊天 [C01]。

## 0 结论

1. **两份交付接受**，接受的范围是：在 PC 上、合成输入上，派发的十二条都做了，各有会判不过的反例 [C01][C02][N01]。它们不是读取放行的依据 [N01]。
2. **还没有做的**（报告自己写明，我核对属实）：策略拟合是短步；全规模正对照没有做；真实的三库、历史特征、来源、访问接口都没有接；W3 缺训练表；MTR 真实分片字段头和 08 合并实例没有核 [C03][C04][C05][C06][N01]。
3. **MTR 噪声的先后**：已签的附录 W 写的是每颗一次读取，把原生、策略、噪声三类计算放在同一个进程里，并且写明不引入另外的噪声访问 [C07][C08][C09]。照这份文本，主读数一开，这颗的噪声读数就没有第二次机会 [N01]。所以 133、139 上的噪声队列对 MTR WOMD 不是可有可无的辅助，它在这一格的路径上，除非负责人签一份修订 [N01]。
4. **我的决定**：现在不请负责人改登记。先向 MTR WOMD 线要一张噪声账本齐备表（下面第 3 节）。噪声账本在读取程序可放行之前齐，就照原文一次读完，不改任何东西；齐不了，我带着缺口和天数请负责人定是否照 DenseTNT、NDPNet 合同的分次读法签修订 [N01]。
5. **新日期（我的估计，取代 CL1113 里那三个）**：DenseTNT 第一颗主读数最早 12-16 到 12-17；NDPNet 12-17 到 12-18；MTR 12-18 到 12-20 [N01]。卡住它们的不再是读取程序，是收件、241 真值源指定、全规模正对照的机器时间、和放行的签字 [N01]。

## 1 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 两份报告的摘要 | 本机重算 [C01][C02] | 与主聊天转来的相同 [N01] |
| 两份回执 | 回执文件 [C10][C11] | 末行 PASS [N01] |
| 计划先于首次运行（甲）| 文件时间：计划回执 21:31:49，首次集成输出 21:31:56；策略与投影各有先行计划 [C12][C13] | 先于 [N01] |
| 计划先于首次运行（乙）| 文件时间：计划回执 21:30:32，首次输出 21:30:37 [C14][C15] | 先于 [N01] |
| H-1 覆盖表 | 集成输出第 2 到 55 行，逐删 54 行都报错 [C16] | 属实；语义对照是人工的，报告自己写了 [C17] |
| H-2 三颗串行与联合 | 集成输出第 119 到 169 行 [C16] | 三颗依次、60 次读、独立复算 2500 项相同、七个单字段反例都报错 [N01] |
| H-3 拒绝先于预留 | 集成输出第 98 到 116 行 [C16] | 17 个缺项都拒绝，预留记录为空 [N01] |
| H-4 流读实测 | 实测记录第 1 行 [C18] | 102,400 行，每十万行 3.94 秒，峰值工作集约 48.8 MB；只量了读库 [C19] |
| H-5 选中动作的键 | 集成输出第 131、140、149、151 行 [C16] | 每颗 20 个都对；换成另一个有效键会报错 [N01] |
| H-6 NDPNet 收件清单 | 清单全文 [C20] | 12 行；位置取自启动脚本，是当时的安排 [N01] |
| 策略独立检查 | 输出末行 [C21] | 36 项通过；单颗、短步 [N01] |
| 投影独立检查 | 输出末行 [C22] | 通过 [N01] |
| M-1 到 M-3 | 乙段首次输出 [C15] | 两种装批各 159 个合成动作；改槽、改摘要、换名单、套错人口都被拒 [N01] |
| M-5 原文表 | 我用脚本把 14 行逐行与已签文本比 [C23][C07] | 14 行全同 [N01] |
| M-6 收件清单 | 清单全文 [C24] | 15 项 [N01] |

反例的判法我有一处没有核：集成输出里反例都写“观察到 ValueError，应为 ValueError”，判的是异常类别 [C16]。别的原因抛出的同类异常会不会也算通过，要读检查器才知道；我没有读，下一段交付时请在输出里加上异常的原因文字 [N01]。

## 2 十二条逐条：做完的和只是合成的

| 条 | 做了什么 | 还差什么才算对真实输入成立 |
|---|---|---|
| H-1 | 合同 46 行、R1 七行、K31 冲突行逐行对应到函数 [C17] | 无 [N01] |
| H-2 | 主读取各模块在两模型、三颗、每颗 20 个合成窗上走通 [C17] | 真实三库与历史特征接入；策略拟合的正式预算；嵌套拟合没有独立重写 [C03][C17] |
| H-3 | 缺任一绑定即拒绝，且在预留之前 [C16] | 真实的授权核验与持久预留由现场接口给，这次是内存替身 [C17] |
| H-4 | 读库吞吐与内存 [C18] | 全流程峰值、真实分片若不是同构整库的传输与解码 [C19] |
| H-5 | 非弃权选择的键 [C16] | 无 [N01] |
| H-6 | NDPNet 清单 [C20] | 收件 [N01] |
| M-1 | 用生产写出段在合成输入上写出两种账本，适配器读回 [C04] | 真实分片字段头；08 的两部合并实例 [C04][C06] |
| M-2 | 64 路与保留六路两套口径分开，套错被拒 [C04] | 无 [N01] |
| M-3 | 正式装批与证书装批分开，证书不能当主账 [C04] | 证书敏感性估计没有做 [C05] |
| M-4 | 附录 W 实质原文 51 行列表 [C25] | 算法翻译是人工对照 [C04] |
| M-5 | 原文表 14 行 [C23] | 无；结论见第 3 节 [N01] |
| M-6 | MTR 清单 15 项 [C24] | 收件 [N01] |

关于“三到六人日，二十分钟交回”：读取线这次交的是派发里要的 PC 合成阶段，上表右栏那些它没有声称做了 [C03]。它新给的人力估计是 DenseTNT 两到四人日、MTR 三到六人日，不含等待和服务器运行 [C03]。按它这次的实际速度，程序本身不是卡点 [N01]。

## 3 MTR 噪声与主读数的先后

**文本怎么写** [N01]：
- 正式原语先于证书原语，各有回执，在同一个按颗的进程与访问里；合并的 WOMD 读取受“每颗一个进程”规则管；不引入 nuPlan 的十五次噪声访问 [C07]。
- 准备完成后每颗保留一次获准的评估读取 [C08]。
- WOMD 先例把获准的原生、策略、噪声计算合在每颗一个评估标签进程里 [C09]。

**我的读法** [N01]：三处说的是同一件事。噪声原语要和主读数在同一次访问里读；主读数开了以后，这一颗没有登记过的第二次访问可以补读噪声。

**和另外两个模型的差别** [N01]：DenseTNT、NDPNet 的冻结合同把主读数写成没有噪声前置，噪声另开一次读取 [C26]；那份合同自己记着，这个分法是统筹提出的，负责人的原话只到“同意曲线另读一次真值” [C27]。MTR 的附录没有这个分法。

**所以** [N01]：
- 照原文走：MTR 每颗的噪声账本要在该颗读取之前齐。齐了就一次读完，不需要任何裁定。
- 要让主读数先走：得由负责人签一份附录 W 的修订，写明分次、各自的放行与访问条目、披露偏离。这是登记修订，要过 GPT 一侧复核。
- 哪条路省时间，取决于噪声账本什么时候齐。MTR WOMD 线报的是共用表 80 行在 12-14 14:32 到 17:51 之间算完 [C28]。这 80 行是否就是登记要的全部噪声读数子集，三颗各缺什么，我不知道；清单里噪声一行写的也是“另账位置和齐备性待报” [C29]。

**我向 MTR WOMD 线要的一张表**（写进今晚的收件派发）[N01]：按颗、按登记的噪声项（N1、N1b、N2 各幅值；曲线各幅值）列出已算完、在算、未排，各自的结束估计；共用表 80 行对应其中哪些。

**要负责人定的**：现在没有 [N01]。表回来后如果噪声齐得比读取程序晚，我再带四项（决定、理由、风险、一个备选）来 [N01]。

**这条对排卡的后果** [N01]：133、139 上的 MTR WOMD 噪声队列不能为别的任务让出去，除非负责人改了上面这条。我在 CL1115 里把留出前向的第三张卡写成“133 或 139”，那一条要等这张表 [C30]。

## 4 三个 WOMD 格的新日期（我的估计）

| 格 | 最早的第一颗主读数 | 路径上按先后排的事 |
|---|---|---|
| DenseTNT | 12-16 到 12-17 | 收件（三库整库摘要与读回签收、历史包、排除表、折表）；241 真值源与新根的指定（负责人）；无标签件从 133 到 241 的传输；全规模正对照；候选修订把关（我）；放行材料、GPT 复核、负责人签字 [N01] |
| NDPNet | 12-17 到 12-18 | 08 主账本算完；逐颗 S0 抽取与原生分数约定核对；其余同上，复用 DenseTNT 的根与正对照做法 [N01] |
| MTR | 12-18 到 12-20 | 真实分片头与 08 合并实例；噪声账本齐备（第 3 节）；证书三套；正式资格与拟合接入；其余同上 [N01] |

这些日期没有实测的全规模吞吐作依据，读取线自己也写了不能给首颗日期 [C03]。全规模正对照的机器时间出来后我改一次 [N01]。

## 5 接下来

- 读取线：下一段我另发派发。内容是用真实的无标签件做全规模正对照的准备，等收件 [N01]。
- 我欠的：候选修订与正对照的把关，原定 12-14 12:00 前，不变；241 真值源指定的文字，12-14 夜里，不变 [N01]。

## 6 读了什么，没读什么

- 全文读：两份报告；甲的验收计划；NDPNet 清单；M5、M6；实测与建库记录；DenseTNT 集成输出第 1 到 171 行（其中动作明细三行只看了行首）；乙段首次输出去掉来源行后的前 60 行；已签文本第 354 到 360 行与 M5 所列各行；DenseTNT、NDPNet 合同第 97 到 106 行与 R1 第 9 到 15 行 [N01]。
- 没读：候选代码与检查器（main_r3、accept_r3、fixture_r3、policies、projected、adapter、check 等）；NDPNet 的集成输出（只核了行数与末行）；M4 全表；两份工具范围记录与封包记录；乙段首次输出第 61 行以后 [C15][N01]。这是 Tier 1 的 PC 合成阶段，我按报告和原始输出接受；到放行读取那一步，这些要全读 [N01]。

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 4362ca9a7fd56a29bdbd0c2530b8118adf6f6aa3825737b6a823aa9d3d3176ed
C03 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | 112 | contains "估读取线还需两至四人日"
C04 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 21 | contains "未执行训练、GPU、真实NMS、签收和生产启动前检查"
C05 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 5 | contains "未做正式读取、证书敏感性估计、噪声或曲线分析"
C06 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 23 | contains "合并实例未验"
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "one-process-per-seed rule governs the combined authorized WOMD reading"
C08 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 289 | contains "preserve one authorized evaluation read per seed after preparation"
C09 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 355 | contains "combines authorized native, policy and noise computations in one evaluation-label process per seed"
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\CLAIMS_REPORT_CL1114_H_r3.txt | c7fc3fc6a143ebb443d9995e2455bda05bda3f6c517988d51c085708ac5f8954
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\CLAIMS_REPORT_MTR.txt | 260862e86bac8c835ccb97f340f188cc8a8c53fd0e7923a12ce166a4f6134121
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\CLAIMS_PLAN_H.txt | a1fe227966518866d287939ed809928744deac2d0e6233093197e577b9f8a539
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\integration01.txt | f6dfa0b9a88834f34a668e6529325c4be919fd2b36fdf42cd5dd6c03a353c6d3
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\CLAIMS_PLAN_r2.txt | bed6b5010a3f54fcb2feaf8ffd12bc31d758e698169257b2f748f1e6d5f1d8c9
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\records\FIRST.txt | 43e42aaa871590e058b27403376a218c9b3c94c15f35fc307732dce7d49ec6ef
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\integration03_DenseTNT.txt | 34a5bd684cf9ac8c1825509b211afae7f9b8255488f2bd12a181cce6e0be0247
C17 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | 19 | contains "未独立重写全部嵌套拟合"
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\measure.txt | 5f1faad05b3387a72f069331c0cf80b08bd09252e99caf2ac45901e339d519ba
C19 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | 24 | contains "上述工作集不能外推为全流程峰值"
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | f68fbc996d355e2db296010c0e9ad824dd15e9bda9f9a644116af7657f1c9652
C21 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\records\POLICIES_01.txt | 42 | contains "PASS 36 checks"
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\records\test_01.txt | a78a13037e1c51dc4a37b96b3e8ecee0eddb0e42eee0b167d31b535685ce1577
C23 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\records\first\M5.tsv | 7d6fe66b6be15861d7a3de02d8b77555311bdbb5479a6f05967a7c212b159ec5
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M6.tsv | 6d62ccdb7c19075e1172ea3cfc951a805ba9afd25c4bc68afeaa1e1d2e271035
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M4.tsv | 643e4278eddbb443123812a704c61b3cbb30077ed7c5aefb466c531b339461b5
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "it has no noise-product prerequisite"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 106 | contains "是统筹提出"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_SHARED_ROWS_133_139_20261213.md | 1 | contains "80 行预计 12-14 14:32 到 17:51 算完"
C29 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M6.tsv | 16 | contains "另账位置和齐备性待报"
C30 | sha | T5\cl1115_answer_can_133_139_243_share_five_blocks\ANSWER_CL1115_CAN_133_139_243_SHARE_FIVE_BLOCKS.md | b19c8858378dac2b08d624b3518c8a831fb1397eea8f9a56448dc37762f2b19c
N01 | nocode | 统筹的核对结果、读法、决定、估计与未读说明
```
