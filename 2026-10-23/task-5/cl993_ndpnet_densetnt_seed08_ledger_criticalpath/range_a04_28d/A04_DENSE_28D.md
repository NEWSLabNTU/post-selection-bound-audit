# 28D　DenseTNT WOMD 历史范围表的身份和接口 [C01]
Tier 1 - 混用对象池或有序窗会改变范围表分母。本件只列原程序定义、原行政出处和待核条件 [C01][C05]。
Action: none

## 0 第零步和结论
派发与相邻回执、历史便条与相邻回执、原答记录共五件与所给摘要相符，两回执填后摘要均与原文一致，末行 PASS。新答限定的历史范围优先。只接 DenseTNT 的 WOMD 部分，未见与派发理由冲突的证据。沿第 07 版两技能和纪律 v4，复用 AD、AD2 所指普通工程件，旧拒与噪声停点不动 [C01][C02][C03][C04][C05][C06][C07][C08]。
可复用正式 B 的来源指向、菜单及有序窗核对规则。现有普通文证不能认证完整 A04 汇总、跨模型同序、独立纯历史件的实际字段或本次可读性。不得复调 B4、E9 或 T1 来补证 [C01][C09][C10][C21][C22][C25]。

## 1 正式 B 与两种顺序
沿 28C 第 23 至 26 行，06 原批、07 原前缀加核验后缀、08 双盘整窗。241 的 anchors22 第 19 至 37、72 至 86 行与 reader 第 87 至 111 行说明如何用各颗 B1 关闭记录、B3 接收和成员逐段核对。旧流、相同窗数及单颗同名均不能代替正式 B [C09][C10][C19][C21]。
118 生产原序由 b12.layout 第 22 至 37 行保留。241 transfer.roster 第 35 至 46 行要求窗与场景身份一致，锚点在原帧 20，槽首为自车。B1 动作身份还带模型、颗、权重和位姿。transfer 第 158 至 172 行同时维护物理身份与较短的读者键，不能将两种摘要直接相等作为验收条件 [C12][C20][C23][C42]。
241 评测序由 ledger.roster 第 24 至 49 行和 r9_input.roster 第 18 至 43 行给出。按窗与场景联原菜单和缓存，检查状态及唯一索引，再按 superset_index 升序。lexical 是窗键按 UTF8 字节升序的名次。B4 分开核菜单原序及评测序，后者逐窗绑定窗键、索引、字节序名次，另核折序。正式读端核到同一 order_sha。不能按三颗堆叠为三倍窗，也不能按键集合相同合并模型 [C21][C23][C24][C25][C26][C43][C44]。
持有人为 118 原生产保管岗及 241 原 B3、B4 受理岗。最短衔接是就地沿用已核原分支和本模型 B4 签收，在原域把有序身份与拟用历史的同窗、自车、位姿、轨迹有效位和物理菜单逐项对应，再向共用岗确认同序及定义是否一致。跨模型只共用有据相同的历史归约，DenseTNT 可换位另核。此处只定位规则，未核受限签收正文 [C01][C09][C12][C19][C21][C25][C26]。

## 2 原域交给共用程序的最小历史字段
- 同帧轴。原帧 0 至 20 共 21 帧，20 为锚点，时间为帧号减 20 后乘十分之一秒。原始有效位逐对象逐帧使用，自车在锚点必须有效。118 的 control 第 78 至 82 行核 SDC、槽首及位姿，原输入适配第 230 至 235 行列中心坐标、航向、速度分量和有效位。不得把送入模型前的归一化坐标当世界坐标 [C11][C13][C15][C28][C32][C45]。
- 241 的 main_candidate 第 48 至 76 行按槽和外部候选分别接历史张量、布尔掩码及原物理 ID。原槽为 32 行，外部为实际 L 行，各有 21 帧和 39 列。只取有登记身份的行，去掉填充。位置第 0、1 列按米接入，时间第 32 列，航向正弦和余弦第 33、34 列，列号从 0 起。航向以弧度接共用环绕规则，距离以米计，自车与对象须同一坐标系 [C11][C25][C27][C28][C32][C46]。
- 速度以米每秒计。原读端检查 speed 非负有限。随包 cache_build 第 131 至 138 行的定义是有效锚点第 35、36 列速度分量的模，但其 common 第 11 行给的是别的槽预算。该定义可作核对参照，仍需 K31 历史生产岗确认本版 speed、速度列和时间列的写出对应。不能拿末两帧位移率替代锚点速度，也不能只靠标量恢复历史速度 [C23][C25][C28][C29][C30][C47]。
- 最近距离须覆盖真实原槽及外部对象。锚点距离只用锚点同时有效的对象，历史最小距离按同帧自车与对象都有效的中心位置求取。排序用的无效大值不作距离，历史固定原点距离不等于运动自车的同期距离。近静止严格低于每秒五厘米，另列且不改变原速度三档。纵向绝对峰值和最强减速、横摆角速度与侧向加速度绝对峰值按共用岗事前固定的差分与缺失规则，缺失不补零 [C01][C03][C05][C17][C18][C28][C31][C48]。

## 3 计数与真实替换资格
历史至少一帧有效的对象才进入原登记池。剔除自车，截断前 N 等于有身份的原非自车槽数 n 加外部对象数 L。核完整池的唯一身份、原槽和外部顺序，不能剔除锚点无效但历史有效的对象。边界并列沿登记，禁止按新距离重排。分组用 N 不多于 14、15 至 31、大于 31 [C01][C11][C17][C18][C23][C26][C49]。
DenseTNT 有 31 个非自车槽。外部非空时原槽须满。正式生成器按每个真实非自车槽与每个外部对象枚举 R，移除后压紧并将入选者追加到末位。原物理核对须与原动作键、换出换入和实际消耗序列相符。S0、删除和原对象移尾均不算 R。只有完整已验菜单且有合法 R 才记可换，完整菜单无 R 记不可换，缺证记未知，键序或身份冲突停报。近邻特例要求的末帧有效性不限制全体 R [C12][C14][C16][C20][C23][C24][C27][C50]。
全窗保留原评测窗，不按未来有效性或已出手筛窗。N 三档分别与资格交叉并核分组合回，另列可换窗与近静止。若同窗只有计数，仍缺 241 正式 B 有序菜单与合法动作的一致性确认。具体身份只在原域内使用 [C01][C05][C21][C23][C25][C27]。

## 4 可复用范围与前件
旧 profiles 用的是末一秒纵向位置二次拟合。旧评分还要按未来有效性选窗，无法用其汇总恢复本次全窗历史峰值、最近距离、缺失、分位和二维计数。既有尺子表和响应表也未证明覆盖 A04。不能据此判定原域没有其他合规汇总 [C01][C03][C25][C32][C51]。
最短工程接点是 241 原保管岗对已获准独立历史和原 B 有序签收做内存关联，只沿用第 1 至 3 节的字段和核对规则。需要该历史件不混入未来或标签的写出及版本证明、本次用途权限、同序和合法菜单实证。118 的 history_only 读入整件后验身份，函数名或标签置空不能证明源件自身纯历史。241 原 B4 是一次性核收，通用读者仅接受 E9 或 T1，原 provider 访问未来。均不能直接充当 A04 入口，混存件不得打开后再切片 [C01][C05][C14][C15][C21][C22][C25][C29][C33][C52]。
共用岗核齐历史定义和合成验收后，统筹依原授权核原域接点及当次手续。缺证前不作真实归约，不输出逐窗身份，不衔接任何评分。未接站，未取原日志、实物、标签或留出，未复查噪声 [C01][C05][C37]。

## 5 前提与本轮扫描
只交已有工程定义与缺项，共用算法、手例及反例由另岗负责。未跑既有实验或旧验收。records/operations.tsv 按节次列出前提、背景与工具。本会话本轮可见操作归并为 14 组，计划先存，扫描退出 0，前后摘要相符，所列命令中无破坏性及联网项。未覆盖系统调用、工具内部或存档。编排、扫描本身与其后新增文证、原工具引证读取及相邻回执另列 [C01][C06][C37][C38][C39][C40][C41]。
纪律 E 留痕。补取技能说明时，命令的行号参数为嵌套数组，绑定失败。首错、原始类型及差异见 records/read_E.txt。另名脚本按相同 15 个行号取文成功，未更改核对对象及判据 [C34][C35][C36]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C03 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C04 | sha | T5\cl_mainline_range_table_20261224\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt | dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C06 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md | 1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_ENGINEERING_WOMD_28A.md | c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w09_origin28\W09_W12_HANDOFF_28C_r3.md | aa3d37ff3ceec5c1c82b0d05024c4d5495d91100c2073fef1a048622c53a81ca
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w09_origin28\CLAIMS_W09_W12_HANDOFF_28C_r3.txt | 25586006f5414f86766c5f615fd526c513680a296062c91f829134970f6affd3
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\b12.py | 77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\control.py | b916b20cc4ea3081c828b5d3d6d58d5fd2d83413ba14d12e82bb50af49368a3e
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\site118.py | d1148dc6e74a44a1062eff644ab3c0d8bfdb5a37e2267d892dce3892d4838499
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\entry\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\entry\registered_pool.py | 220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\entry\womd_roster.py | b46d21d9cb7b74051b8b768170430544a74023842fb31643733f164baa663761
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\bridge\anchors22.py | 3557cd679d76de6b6e1f08c8b6f524d5c7f2527f324f6cfa3525b1ff29d0d8b3
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\bridge\transfer.py | c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\bridge\reader.py | 8f2c53e73df5139130c93025d1262664d3deb7ce97e4af0fe7d2b322f74a08c8
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\bridge\admission.py | 82d759cadb365d07d2d09c7d5037902a4354fa6f73319a66690203570a0dfa46
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\features_v1.py | 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl247_core.py | 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\provider24.py | 17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\records\read_E.txt | 272052cfb6861afcbcc800898559fea3c67085c37e0b3c2777794e77d942ff4c
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\read_skill.ps1 | 59466bb2f340fefca0a9004949c52d9a31fb4436133e980ecc84d814f328c016
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\records\read_E.post | 875bc2a22f511392d917753bae370fe9f1c68cbd29affc0921224db8f3f26f27
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\records\operations.tsv | 70c9b0007ca9c9f4cb027c6c50f2c55c3cd5cb13f8c4a5f55f463866721bd65f
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\check28d.py | db562e1293f84a58024a9e9772c23beff71cdb4fae6d5f716f81c91c2784c1ae
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\check28d.plan | 659de645d10f62d5bdb088aadb43f5d3824860d9982334a2d4e3d2cbf443e459
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\records\evidence.pre | 606ea4a202443094509669a60f42b3edc9527bfe330cbc8aec1336720e838967
C41 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\records\evidence.post | bdcc50c6dcba95c46d7c7ad16f892183be1f46b02751f2e0b90710c6c4040918
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\bridge\transfer.py | 159 | contains "Legacy CL1257 key hash differs from the physical B1 identity digest"
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\bridge\reader.py | 134 | contains "need(list(menu)==[r['window_id'] for r in rows])"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\bridge\reader.py | 135 | contains "m['id'],m['index_number'],m['lexical']"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\features_v1.py | 15 | contains "anchor 20, t_k = 0.1 (k - 20) s."
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\features_v1.py | 30 | contains "COL_SIN, COL_COS = 33, 34"
C47 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl131\cache_build.py | 133 | contains "np.hypot(t[CUR, 35], t[CUR, 36])"
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | 25 | contains "SPEED_CUTS = (0.5, 5.0)"
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\entry\registered_pool.py | 8 | contains "any(s.valid for s in t.states[:21])"
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\entry\shared_actions.py | 10 | contains "base[:i]+base[i+1:]+[actor],base[i],actor"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl247_core.py | 16 | contains "A0_FRAMES = tuple(range(10, 21))"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\bridge\reader.py | 126 | contains "cfg['scope'] in ('E9','T1')"
```
