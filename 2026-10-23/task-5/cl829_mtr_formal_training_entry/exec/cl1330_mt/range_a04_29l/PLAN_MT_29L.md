# MTR WOMD · A04 汇总联接事前验收计划 29L [C01][C28]
Tier 1 - 原序或分母有误会使分组失真。按签收和手表定位，首次意外保留并停报 [C01][C03]。
Action: none

限本机普通方法和独立人工字段。工作目录 range_a04_29l，只有本目录新增脚本、说明和 records 下输出。供统筹核对本格联接，零外部调用费用，不授予现场或真实读取权限 [C01][C23][C24][C25][C28]。

## 0　第零步与既有边界 [C01][C02][C26]

先核相邻回执存在、末行通过、填时摘要与正文逐字节摘要一致，并核实受派两件与指定值。第 07 版 research-core、research-analysis 两份实际技能及 v4 和文证工具均经本机对照，记录在 records/intake_l.txt [C01][C02][C03][C04][C05][C15][C26]。
负责人要求并行见原答第 8 行，分工见历史表第 24 行。前单本格第 28 至 32 行只接到适配，共用端第 27 至 32 行只核字段复用，原计数有独立验收。与第 3 项所述尚需联接相符。仅接 MTR WOMD 这一格，原实办手续、停点和成批要求保持，未见本岗证据与本次理由相反。无权据本次补看原物或改动其他任务 [C01][C06][C07][C11][C12][C13][C14]。

## 1　手算与验收计划 [C03][C24][C25][C28]

正例共用一个新造批。首槽自车，另有三十一个可用槽位，补空不计，超额候选留在原排名。以末两拍或末三拍的自车历史和锚时原向量分别核动态和锚速。人工速度精确取每秒五厘米的窗不在严格近静止内。三档分界每秒半米和五米各进右档。无速度单列。资格须有实际类型二动作与独立物理对，缺任一证记未知 [C08][C14][C16][C17][C24][C25]。
手表与程序分开写。可换四窗中末距三项有效、历史最近四项有效。全体按二、五、十、二十米的累计数分别为一二四六与六七八八。自车无效而对象有效的早帧不能贡献距离，主槽有远对象时仍需查槽外。末距只在锚时，历史最近包含锚时。按自身有效数做分母，空分母留未定义。三子档相加只与父档核对。旧向量只在手算对账时使用，不从复用符号还原数据 [C09][C10][C13][C18][C19][C20][C24][C25]。
表内脚本路径相对于本计划。每个反例相对相应正例只动一个字段，预期拒绝或明示报缺才合格。输出反例在同一份内存结果上逐个单改，不再调用计算。不可用既有单件验收冒充联接证据 [C01][C03][C23][C24][C25][C28]。

| 性质 [C01] | 脚本及 SHA-256 [C28] | 必过手例和预期 [C24][C25] | 单改必须拦下 [C23][C28] | 口径和手表出处 [C25] |
|---|---|---|---|---|
| 同格、同主视图、原序与全窗 | check_l.py b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2 [C28] | 批次同源，十窗的顺序与字典位相反，比较通过且全体为十 | 只换本批池指纹拒 input-scope。另单改签收批名拒 original-batch、单改提交键拒 order、只短一窗报 all-windows | [C08][C14][C17][C23][C24][C25] |
| 截断前全池去自车 | check_l.py b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2 [C28] | 池最小、中位、最大依次为零、三十二、六十五，三个粗档各态按手表合回 | 只从独立名单移走一个槽外成员，须拒 full-pool | [C08][C16][C17][C18][C24][C25] |
| 合法替换与资格 | check_l.py b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2 [C28] | 全体十、确能换四，确认不能换四，未知二。同样三十二个对象的两窗分别为能换和未知 | 只漏末个替换键拒 action-cover。只把可换总数改为六拒 aggregate-only | [C08][C16][C17][C18][C19][C24][C25] |
| 锚速、近静止和动态 | check_l.py b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2 [C28] | 锚速四列为四、二、二、二，近静止三且可换二，单时刻缺动态。手表 HEAT 与 GE 逐格相同 | 只把近静止纳入等界窗拒 aggregate-only。只把一个缺速并到首档也须拒 | [C08][C17][C18][C19][C24][C25] |
| 双掩码距离与分母 | check_l.py b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2 [C28] | 末距有效六缺四，历史最近有效八缺二。全体两套九分位、四支持中位、格点与各有效分母比率按手表 | 只把末距缺失数写零拒 aggregate-only。只撤槽外轨迹须报 outside-history 且不交残表 | [C09][C16][C17][C18][C19][C24][C25] |
| 计数增量与复用 | check_l.py b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2 [C28] | 原粒度二十四个向量中仅新出二十二，另两项用独立手算数核父子及全表合回。原粗档速度其余分量仍交 | 只将父档全体向量翻倍拒 aggregate-only。只补回已签向量也拒 | [C10][C11][C13][C19][C20][C24][C25] |
| 同口径签收去重 | check_l.py b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2 [C28] | 同签重复仅取一项，另有一项已签、一项待核，一百四十四组中仅交一百四十一组。原全签则无须输入 | 只换重复项绑定拒 conflicting-fields。仅换定义拒 definition。只撤整组原序证，原全签无可复用 | [C12][C13][C21][C23][C24][C25] |
| 前件缺失与汇总边界 | check_l.py b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2 [C28] | 未获独立签收的保留待核，缺速和未知各自列示。只交定义和数值汇总，正常字节可确认 | 只撤历史独立位报 isolated-history。只缺输入报 history-batch。只加一列明细拒 aggregate-only。单缺锚速或资格来源时相应字段不可复用 | [C08][C12][C13][C17][C21][C23][C24][C25] |
| 只跑新组合 | check_l.py b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2 [C28] | 本格适配、共用归约、增量在正例各一次，所有用例合计归约和增量各一次 | 全签例只撤全套增量凭据，余项应报 intact-base，只有字段描述时不得再做原表 | [C01][C10][C13][C20][C23][C24][C25] |

## 2　前提与记录安排 [C01][C03][C26][C28]

前提第零节见首核及派发。前提第一节为本格适配、共用距离与汇总、计数、字段路由及其方法原文。程序用 wiring_l.py 限定模块版本和导入位置，工具为 intake_l.py、paper_l.py 及第 07 版配套门。先核本计划和相邻回执，首跑前后查验脚本与手表，首次核对输出固定为 records/check_l.txt。本会话本单命令的扫描、前提底单及覆盖说明随交班。没有服务器命令 [C01][C03][C04][C05][C15][C17][C18][C19][C20][C21][C22][C23][C24][C25][C26][C27][C28]。

SUPERSEDED-OK DISPATCH_AUX_PARALLEL_29L.md 只认本轮点名的第 3 项和共用条款，按相邻回执核定 [C01][C02]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单明确指定的纪律 [C01][C03]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 沿本单点名版，技能实摘要逐件对照见首核 [C01][C04][C26]。
SUPERSEDED-OK AUX_35_ASSIGNMENTS_28K_r2.md 仅用第 24 行旧分工判明本格职责 [C01][C07]。
SUPERSEDED-OK DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md 沿甲项的原序、全窗与实际资格，距离按续单 [C08][C09]。
SUPERSEDED-OK HANDOFF_MTR_WOMD_A04_28D.md 仅用本格原格式边界，适配取本格后续版 [C16][C14]。
SUPERSEDED-OK DISPATCH_A04_DISTANCE_28D_01.md 沿 WOMD 双方同帧有效的定义 [C09][C18]。
SUPERSEDED-OK DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md 沿计数分解 [C10][C20]。
SUPERSEDED-OK RECEIPT_A04_COUNTS_AND_VIEWS_28E.md 只作计数历史验收范围依据 [C11]。
SUPERSEDED-OK DISPATCH_RANGE_AND_SOURCES_28H.md 仅沿第 9 至 11 行的去重与适配要求 [C12]。
SUPERSEDED-OK HANDOFF_ROUTE_H.md 只沿逻辑字段拆分及复用前提 [C13][C21]。
SUPERSEDED-OK DELIVERY_MTR_WOMD_28H.md 只沿本岗 A04 接口和已验边界 [C14][C17]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_35_ASSIGNMENTS_28K_r2.md | 5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_DISTANCE_28D_01.md | bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C13 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\DELIVERY_MTR_WOMD_28H.md | debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\intake_l.py | 19077edda0142d1c55029e33b6582c867e55732dd49fd275de4fce81ff2f135e
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\HANDOFF_MTR_WOMD_A04_28D.md | de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\mtr_projection_h.py | 8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8
C18 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C19 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C20 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C21 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\paper_l.py | e04064332795a24c06013f8c68f0da30f94e83c51133fc2db4c49f54ca633582
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\connect_l.py | 314e50834aacff8767ba41727ed45f06446906271e0d9f9eaf3397b0e0a927ab
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\example_l.py | 97d18c0930ff1a6ed109bddcc4777f2ff2c58bf067d53c9c86a9ee6b9fd35f9d
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\manual_l.py | 09d3284c48177f1b2370b6a4913c6063984d8be4b53dc06db0f4b24719168127
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\records\intake_l.txt | bb6d466aa2a6512daf4d5c8be97d6106a58fbd10ac2dc653295624906da95ec4
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\wiring_l.py | f58f6c80f0af0a12a694f2ef598359c4f317c833d9294e680ce391d305755527
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\check_l.py | b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2
```
