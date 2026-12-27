# CL1034：Wayformer WOMD 模块 v0.4 冻结启动——离科学冻结还缺什么 [C01]

Tier 1 - 判错的代价是漏掉一项冻结前提，或把已定的事再拿去问负责人；恢复途径：本件只是清单，草稿和各冻结件都没有改，重读即可更正 [N01]。
Action: none

写于 2026-12-12 20:55，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
同目录无后缀的那一稿没有过审查门：6 条声明的引文里带竖线，解析器读不了；另有 3 行引了行号却没挂声明。本稿只改这 9 处的写法，内容没有改 [N01]。
本件是统筹的记录，对应主聊天 12-12 20:48 转来的次序第 1 项“模块 v0.4 冻结启动” [N01]。不要求任何执行方现在做事，不连服务器，不读真值或封存件 [N01]。
封存的先验 `T5\cl992s_wayformer_womd_sealed_prior\SEALED_PRIOR_CL992.md` 没有打开 [N01]。

## 0 结论

1. 模块 v0.4 仍是 11-21 的草稿，标题写明未冻结 [C02]；它的 25 个来源文件我用脚本逐个重算，摘要全部与来源登记表相同 [C03][C04][C05]。
2. 草稿不能照原样送签。有三类问题：已被后来签过的文字定下、只需照录的（第 1 节，6 处）；与负责人后来的话相抵、必须改写的（第 2 节，3 处）；仍要负责人裁定、而我还没读完依据的（第 3 节，5 项，现在不提请裁定）[N01]。
3. 关键路径上有一步目前没有着落：模块规定训练侧逐记录数组要在科学冻结之前私封（第 4 节）[C06][C07]。执行方 12-11 的待办表写这一步没有找到派发 [C08]。
4. 我的打算（不是指令）：12-13 20:00 前写出 v0.5 草稿（新文件，不改 v0.4），送 GPT 一侧做冻结前的跨家族复审，再请负责人批准确切字节、推送取时间戳；目标是在 08 的主账本做完之前完成，按 CL1033 的估算那是 12-14 22:53 到 12-15 01:47 [C09][C10][N01]。

## 1 已经定下、v0.5 只需照录的

- 第 5 行“是否及如何执行尚未裁定” [C11]：签字包 r3 第 1.3 节已给出替换文本“无条件实施。”，并删去“晚签时披露届时已见信息” [C12][C13]。r3 的第 1.4 节由负责人签 S1 后冻结为训练登记 v1.0 [C14]；r3 第 1.3 节的标题写“签字后进入模块下一版” [C15]。
- 第 11 行（训练总体）、第 12 行（训练目标与缓存）、第 13 行、第 14 行（种子及配置）[C16][C17]：r3 第 65–68 行逐行给了替换文本 [C18][C19]。
- 第 7 行“模型专属训练登记在开训前单独冻结并取时间戳” [C20]：已做，训练登记 v1.0 冻结于 12-08 09:08:28 [C21]；它写明分析、预测与读取顺序由模块 v0.4 的科学冻结另签 [C22]。v0.5 的来源登记表要加上这份冻结件和 r3 [N01]。
- 第 141 行“若签署模块，在训练前先签” [C06]：已经做不到。训练登记先冻结，三颗随后开训；执行方 12-11 15:07 的读数是 06 已完成 131/150、07 已完成 52/150 [C23][C24]。v0.5 照实写先后，并按训练登记第 5 节的做法注明登记时间与届时已知的结果 [C25]。
- 次要指标：训练登记第 4 节照录了负责人一方 12-08 的要求，minADE6、Top-1 FDE、minFDE6（3.0 s）作未登记的描述性指标 [C26]；该节写明计算细节留给读取或分析文本 [C27]。v0.5 要有这一条 [N01]。
- 第 143 行末句“两架构 WOMD 读者之间的先后尚无条款” [C28]：AutoBot WOMD 的登记读数 12-06 已打开 [C29]，先后已成事实，v0.5 改成陈述并披露 [N01]。

## 2 与负责人后来的话相抵、必须改写的

- 第 143 行“每颗只读一次……零二次读取” [C30][C31]。负责人 12-11 19:27 的原话是噪声不拖主线读数，噪声和三条大幅度曲线仍要做，只是调整优先级 [C32]；12-12 19:44 的原话是“同意曲线另读一次真值” [C33]。每颗三次（主读数、0.1 m 噪声、曲线）是统筹的建议，经负责人同意，不是他的原句 [C34]。
- 第 142–143 行继承了增订 04 的次序：全部正幅封存之后才读任何一颗的评估真值 [C35][C36]。主读数先读之后，这条次序对主读数不再成立。v0.5 要写成：噪声那次读取之前，P/T/U/K/R/V 各闸与该次读取所用的正幅集合封存齐全；曲线那次同理 [N01]。
- 由此带出一个科学上的要求，是我的建议，写进 v0.5 交复审：第二、三次读取的分析代码、读法和逐字句子，要在第一次读取之前随模块一起冻结；主读数出来之后只允许做前向生产和封存，不允许改读法 [N01]。理由：不然噪声读法是在看过主读数之后才定的，算不得事先 [N01]。
- 第 142 行“四＋四＋二个正幅集合……三颗共 30 套” [C37]：套数不变，但要写明哪几套属于第二次读取、哪几套属于第三次。N2 的 0.01 m 那一幅归哪一次，我还没有依据，见第 3 节第 5 项 [N01]。

## 3 仍要负责人裁定的（现在不提请；先欠阅读）

下面各项的依据文件我只读了与次序有关的几段（增订 04 第 198–203、551–574、595–613、643–647 行），其余没有读，所以现在不提请裁定 [N01]。每项读完后按四部分写（我的决定、理由、风险、至多一个备选）[N01]。

1. 预测表 A1–C1、P1–P15 共 25 行，全部“待” [C38][C39]。草稿把它留给 Open 10：在本模型事先采用同一预测，还是只列与 AutoBot 原预测的对照 [C40]。要先读 `WOMD_PREDICTIONS_v1_0.md` 全文和增订 04 第 487–512 行 [N01]。
2. Δ_W 与 m_mm 在 Wayformer 上的取值规则（草稿第 7 节的开放项）。要先读增订 04 第 387–411 行，并对照 nuPlan 一侧 Δ_WF 的锁定做法 [C44][N01]。
3. 第 7 项三行、第 10 项方案 C、第 11 项两行，共 6 行“待” [C41][C42]。要先读增订 04 第 213–236、305–310 行 [N01]。
4. 第 6 节的状态与辅助读法、两句拟签的英文句子 [C43]。要先读增订 04 第 413–485 行 [N01]。
5. 噪声三套幅度在三次读取之间怎么分，尤其 N2 的 0.01 m。要先读合同 r3 第二稿和 MTR 附录 W 的写法，三条线保持一致 [N01]。

## 4 关键路径：训练侧数组的私封

- 模块第 141 行的步骤①：每颗训练 ego 原生误差／位移的逐记录数组私封，只交计数、v₀ 分布、SHA；步骤②的批准与时间戳在它之后 [C06]。增订 04 第 8 节第 9 条的五步次序相同，第 2 步在第 1 步之后 [C07]。
- 执行方 12-11 的待办表第 5 行：这一步在 142，是否要卡不确定，耗时估不了，没有找到派发 [C08]。之后有没有派发，我没有查到记录，写作未核 [N01]。
- 我的处置：把这一步写进给「Wayformer WOMD」会话的主线先行指令（12-13 12:00 前要发的那一份），请它报这一步现在的状态、要不要卡、要多久 [N01]。07 训练结束后 142 的 MIG 那一份空出，执行方估在 12-13 13:01 之后 [C24]；能不能用它做 06、07 两颗的私封，等执行方回报再定 [N01]。

## 5 程序与日期（我的打算）

1. 12-13 12:00 前：读完第 3 节所列各段，写出五项的四部分建议 [N01]。
2. 12-13 20:00 前：v0.5 草稿（新文件）加一页 DESIGN，过审查门 [N01]。
3. 之后：GPT 一侧做冻结前的跨家族复审一次；负责人批准确切字节；推送取时间戳。按负责人 12-12 的话，这条线只有真值读取（P9）要他签字；模块的科学冻结是登记的冻结，按 research-core 属 Tier 3，我仍请他批准确切字节 [N01]。
4. 真值读取之前另出 WALK 与 EVIDENCE，读取器一侧由 CL1027 那条线承接 [N01]。

## 6 读了什么，没读什么

- 全文读过：模块 v0.4 草稿（202 行）；训练登记 v1.0 冻结件正文（第 1–104 行，claims 块没有逐行读）；12-11 18:55、12-11 19:27、12-12 19:44 三份原话快照；11-21 00:08 与 00:30 两份裁定记录；执行方待办表正文 [C01][N01]。
- 读了一部分：签字包 r3 第 36–80 行与章节目录；增订 04 第 198–204、549–575、595–614、643–648 行；第 34 轮问询的阅读记录中匹配到的 3 行 [C35][N01]。
- 没读：增订 04 其余各节；`WOMD_PREDICTIONS_v1_0.md`；CL306/CL308 两份执行修订；读取器规格；合同 r3 第二稿；来源登记表里除上面几份以外的 20 份文件的内容（只核了摘要）[N01]。
- 核对脚本 `check_sources.py` 只算摘要并列出同目录较晚的 .md 文件名，不读内容 [C04]。

```claims
C01 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C02 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 1 | contains "草稿，未冻结，须另行裁定"
C03 | output | T5\cl1034_wfwomd_module_v0_4_freeze_start\CHECK_SOURCES_01.txt | regex ^RESULT ALL_SAME \(0 of 25 rows not SAME\)$ | exactly 1
C04 | sha | T5\cl1034_wfwomd_module_v0_4_freeze_start\check_sources.py | 7133ccb841fa3c3185b76cfb67bbc9e6717aa0a4bb395fda9e3eddb16a791904
C05 | sha | T5\cl1034_wfwomd_module_v0_4_freeze_start\CHECK_SOURCES_01.txt | 965104eac149d82fe34de8bbbc97082c2deb50aee76235fb7d7d5d7fa819d4f1
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 141 | contains "若签署模块，在训练前先签并时间戳绑定本模型训练范围、种子、流程和精确文本。W 的五步顺序另有科学冻结：①每颗训练 ego 原生误差／位移逐记录数组私封，只交计数、v₀ 分布、SHA；②逐项裁定、独立复审、批准确切字节并取得时间戳"
C07 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 567 | contains "本补充说明冻结并打时间戳（科学冻结）。它在第 1 步与"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | 31 | contains "yes, uncertain which form (no dispatch located)"
C09 | line | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | 6 | contains "12-14 22:53 (1000/s) to 12-15 01:47 (233/s)"
C10 | sha | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | a9e14724573d4ab2337bdc442a5cecbdb183417c05301ee9273843095ef4c9dd
C11 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 5 | contains "是否及如何执行尚未裁定，尚无获批的结果依赖规则"
C12 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 63 | contains "改为“无条件实施。”"
C13 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 64 | contains "同一行的“晚签时披露届时已见信息”删去"
C14 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 13 | contains "签字文本是签字包 r3 [C200] 的第 1.4 节"
C15 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 61 | contains "模块行替换文本（签字后进入模块下一版）"
C16 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 11 | contains "另一规模须独立裁定；本稿不选比例"
C17 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 14 | contains "是否承诺同三颗及复用 nuPlan Wayformer 原生训练配置须裁定"
C18 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 65 | contains "第 11 行（训练总体与比例）"
C19 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 68 | contains "第 14 行（训练种子及配置）"
C20 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 7 | contains "模型专属训练登记在开训前单独冻结并取时间戳"
C21 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 3 | contains "冻结于 2026-12-08 09:08:28"
C22 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 27 | contains "分析、预测与读取顺序由模块 v0.4 的科学冻结另签"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | 14 | contains "131 of 150 epochs done"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | 15 | contains "12-13 13:01 to 12-14 02:37"
C25 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 80 | contains "本节注明实际登记时间与届时已知的结果，引用带时间的台账条目，不倒签"
C26 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 72 | contains "minADE6 与 FDE（Top-1 FDE、minFDE6，3.0 s）作为未登记的次要指标、描述性报告，不进任何确认性读法"
C27 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 76 | contains "在相应的读取或分析文本里写定，本登记不定"
C28 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "两架构 WOMD 读者之间的先后尚无条款"
C29 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 83 | contains "AutoBot WOMD：登记读数已于 12-06 12:58 打开"
C30 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "每颗只读一次，真值留该进程内存"
C31 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "跨种子只交获准的键和标量，零二次读取"
C32 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数，但是不代表噪声不做了，也不代表三条大幅度曲线不做了，而是调整优先级"
C33 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C34 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "三次读取的次序写成统筹的建议经负责人同意"
C35 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "全部正幅预测封存并取 SHA 之后，才读任何一颗种子的评估真值"
C36 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 147 | contains "先过门再钉死生产者，逐颗 4+4+2 正幅全部封存，真值留在单颗读取器"
C37 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "四＋四＋二个正幅集合取 SHA、签总根（三颗共 30 套）"
C38 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 104 | contains "A1 全表可加拟合 R²（均值），每颗种子"
C39 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 129 | contains "待。N6-1se−N6 点在"
C40 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 100 | contains "Open 10 区分“在本模型事先采用同一预测”与“只列与 AutoBot 原预测的对照”"
C41 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 32 | contains "待。场景／动作键对齐，冻结包装；只有成对过门才读"
C42 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 46 | contains "待。对平均 E 的五分位×L 三分位按窗数加权"
C43 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 153 | contains "待。逐终点执行第 4 节甲至戊、缺数、描述臂及方向读法"
C44 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 120 | contains "待。W1 点≥Δ_W，0.65。"
N01 | nocode | 统筹的清单结论、打算、建议和阅读范围说明，不是对代码或他线状态的断言
```
