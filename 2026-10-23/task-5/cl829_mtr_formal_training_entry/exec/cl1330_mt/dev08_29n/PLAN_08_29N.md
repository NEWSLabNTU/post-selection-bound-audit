# MTR nuPlan 开发 08 原行政件装配事前计划 29N [C01][C07]
Tier 1 - 混用重建证据和生产回执会让未核收的前件进入申请。保留首次不符，回到原出具岗核清 [C01][C03][C35]。
Action: none

## 0　第零步 [C01][C02][C03]
本岗只办第 2 项。派单回执存在，末行通过、填时后摘要和正文相符，两件均与指定摘要一致。第 07 版 research-core 和 research-analysis 已从实际技能文件核到发布表。首核原输出见 records/intake_n.txt [C01][C02][C03][C04][C12][C46]。
本人签的是原判断第三节两句，仍保留判定和评分分批审批。原生产报告在先，查因交接时合判尚待，后来的判断件含合判依据，时点可区分。旧适配器覆盖模拟，未补足实权。原正式账、两份装配建议、适配交接与本单所述独立准备相符，未见相反原据。只在本机接普通行政件及静态接口，实发归原岗 [C01][C06][C07][C08][C09][C10][C14][C15][C32][C34][C37]。

## 1　事前验收与手表 [C03][C47][C48]
脚本相对本目录。装配程序 assemble_n.py 与独立核对程序 check_n.py 分开。手表从原双账回读的动作总数和窗数核 I01，按第 24 行空操作、删除、替换次序相加，空操作应等于窗数。次序查因按判断件第 77 和 84 行，双精度第一和第四项保留通过，第二和第三项仍未过。已署处置只有原判断件第 37 和 41 行，以原答限定权限。全账支持不能填入匹配名单的支持位 [C06][C08][C14][C15][C24][C25][C37][C47][C48]。
正例是来源逐项能复核、真凭据空位完整的本机候选。拒例在其独立内存副本只改一处，必须且只应命中该项，不出具虚拟票。两个正例均须通过，所有原件按版本核，生成物独占写入后逐字节读回。旧验收不重做，不开行政引用所指的现场件 [C01][C03][C07][C10][C47][C48]。

| 性质 [C01] | 检查脚本与 SHA-256 [C48] | 正例与预期 [C47][C48] | 单改须拒 [C48] | 来源 [C01] |
|---|---|---|---|---|
| 正式账索引 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 判定从同颗 I01 索引接 formal，账体与账头另核 | 只把索引换为账体摘要 | [C14][C19][C30][C37] |
| 证书账索引 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 评分专接同颗证书索引，两账作业各对生产页与发布件 | 只把证书索引换为正式索引 | [C14][C16][C19][C30][C31][C37] |
| 缓存及检查点 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 判定缓存与同颗完成件相符，检查点与生产页、原账一致 | 只将缓存换成输入回执摘要 | [C14][C19][C22][C30][C31][C37] |
| 窗序 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 登记的窗标识摘要照记，规范窗序摘要留空 | 只拿完成件的 windows 补规范窗序 | [C19][C37] |
| 实际支持 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 判定接生产全账，三类手算之和与回读动作数相等 | 只将总动作数加一 | [C14][C19][C37] |
| 名次回执 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 重建有据，判定保留生产回执空位 | 只把重建摘要升为 RANK 生产票 | [C34][C35][C37] |
| 次序超线 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 判定保留原 B10 超线与未出证 | 只改原状态为通过 | [C34][C35][C36] |
| 查因结论 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 原最近邻四项、双精度四项原样保留 | 只把双精度第二项改为通过 | [C06][C32] |
| 处置分句 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 判定只取句一，与原答、原记录、裁定及第二回执相符 | 只把次序引文换为装批摘录摘要 | [C06][C13][C15][C21][C23][C24][C25][C29] |
| 登记 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 沿预定检查点选择依据，生效登记独立留空 | 只拿生产页摘要填生效登记 | [C17][C18][C31] |
| 匹配范围 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 保留同颗匹配数和身份空位，要求分组覆盖 | 只用全账窗数填匹配数 | [C08][C17][C22][C37] |
| 判定依赖 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 判定只接基本父件 | 只多放未来判定回执空位 | [C08][C10][C19][C29] |
| 装批处置 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 评分沿句二和原保留状态，独立处置回执留空 | 只用虚构摘录标记填独立回执 | [C06][C09][C19][C20][C25][C34] |
| 评分前件 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 评分必须等本颗判定核收，原引用空缺 | 只填虚构异颗判定引用 | [C09][C17][C19] |
| 分权 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 评分要求两笔独立原批，均留空 | 只在评分位放虚构占位记号 | [C09][C15][C18] |
| 只问缺件 | check_n.py 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898 [C48] | 共用项一次列明，评分另加条件及单独临发核验 | 只把评分缺项列表换成判定列表 | [C01][C07][C08][C09][C10] |

## 2　前提和扫描范围 [C01][C03]
第零步据派发、回执和首核。第一节各前提见同行，汇总只落 PC_F3_08.json、PC_SCORE_08.json 与 GAPS_08.tsv。工具 intake_n.py、paper_n.py 和本机文证门。首跑先固定本计划及配对回执，核对前后固定输入与脚本，原输出在 records/check_n.txt。Codex 本次操作、逐文件前提与覆盖界线随交接。无服务器调用、费用或其他岗动作 [C01][C03][C05][C12][C45][C46][C47][C48]。

SUPERSEDED-OK DISPATCH_PRIMARY_29N.md 仅认本单第 2 项和共用条款 [C01]。
SUPERSEDED-OK CLAIMS_DISPATCH_PRIMARY_29N.txt 核本单编号及填时后摘要 [C02]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单指定的第 4 版纪律 [C03]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 按本单锁定两份技能的发布版本 [C04]。
SUPERSEDED-OK gate_all.py 仅沿本单文证工具 [C05]。
SUPERSEDED-OK DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md 只取开发颗第三节及既有查因依据 [C06]。
SUPERSEDED-OK HANDOFF_DEV08_29M.md 只取原两句的行政绑定和原验收边界 [C07]。
SUPERSEDED-OK REQUEST_DEV08_F3_29M.md 只取判定需求，不作授权 [C08]。
SUPERSEDED-OK REQUEST_DEV08_SCORE_29M.md 只取评分需求，不作授权 [C09]。
SUPERSEDED-OK HANDOFF_ADAPTER_29M.md 只取两种用途的父件分工 [C10]。
SUPERSEDED-OK CLAIMS_HANDOFF_ADAPTER_29M.txt 只作对应历史件的配对回执 [C11]。
SUPERSEDED-OK CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt 只作对应历史件的配对回执 [C13]。
SUPERSEDED-OK REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md 只取原生产与出证时点的同颗依据 [C14]。
SUPERSEDED-OK OWNER_MTR_08_SIGN_29M.txt 只用本人签署两句及保留逐笔审批的原答 [C15]。
SUPERSEDED-OK RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md 只沿原生产作业版本 [C16]。
SUPERSEDED-OK scoring_entries.py 仅静读共用接口，不移植其他颗的绑定 [C17]。
SUPERSEDED-OK access_io.py 只沿两笔用途和登记接口 [C18]。
SUPERSEDED-OK preconditions.py 只沿生产绑定和阶段接口 [C19]。
SUPERSEDED-OK packing_gate.py 只沿装批处置接口 [C20]。
SUPERSEDED-OK order_gate.py 只沿次序处置接口 [C21]。
SUPERSEDED-OK f3_inputs.py 只沿匹配与缓存接口 [C22]。
SUPERSEDED-OK RECORD_DEV08_29M.txt 只接原话出处 [C23]。
SUPERSEDED-OK ORDER_08.in.json 句一摘录只作引证 [C24]。
SUPERSEDED-OK PACKING_08.in.json 句二摘录只作引证 [C25]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_29M.txt 只作对应历史件的配对回执 [C26]。
SUPERSEDED-OK CLAIMS_REQUEST_DEV08_F3_29M.txt 只作对应历史件的配对回执 [C27]。
SUPERSEDED-OK CLAIMS_REQUEST_DEV08_SCORE_29M.txt 只作对应历史件的配对回执 [C28]。
SUPERSEDED-OK adapter08.py 仅取适配器的原父件划分，模拟不重做 [C29]。
SUPERSEDED-OK DIGESTS_S08.txt 仅接双账生产摘要，历史装批摘要不代新回执 [C30]。
SUPERSEDED-OK PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md 仅接同颗生产输入依据 [C31]。
SUPERSEDED-OK HANDOFF_CAUSE_118_28.md 只保留查因过程与旧错，后续处置沿原签字 [C32]。
SUPERSEDED-OK CLAIMS_HANDOFF_CAUSE_118_28.txt 只作对应历史件的配对回执 [C33]。
SUPERSEDED-OK REPORT_DEV08_T01_P01_B01.md 只取现场旧结算及中止边界 [C34]。
SUPERSEDED-OK REPORT_B01_SCOPE_02.md 沿结算后原审查的超线边界 [C35]。
SUPERSEDED-OK REPORT_DEV08_PREP.md 只核原出具条件 [C36]。
SUPERSEDED-OK REPORT_DEV08_I01_r2.md 仅用订正交接所载同颗合流和原支持 [C37]。
SUPERSEDED-OK CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt 只作对应历史件的配对回执 [C38]。
SUPERSEDED-OK CLAIMS_RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.txt 只作对应历史件的配对回执 [C39]。
SUPERSEDED-OK CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt 只作对应历史件的配对回执 [C40]。
SUPERSEDED-OK CLAIMS_REPORT_DEV08_T01_P01_B01.txt 只作对应历史件的配对回执 [C41]。
SUPERSEDED-OK CLAIMS_REPORT_B01_SCOPE_02.txt 只作对应历史件的配对回执 [C42]。
SUPERSEDED-OK CLAIMS_REPORT_DEV08_PREP.txt 只作对应历史件的配对回执 [C43]。
SUPERSEDED-OK CLAIMS_REPORT_DEV08_I01_r2.txt 只作对应历史件的配对回执 [C44]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C06 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C07 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\HANDOFF_DEV08_29M.md | 41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705
C08 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b
C09 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_SCORE_29M.md | 75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea
C10 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\HANDOFF_ADAPTER_29M.md | 18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199
C11 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\CLAIMS_HANDOFF_ADAPTER_29M.txt | 066e0d0894f2f936c7b79b688ed4ec8410d9fb7c4a3d3cc9ed90d20f0c201499
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\intake_n.py | 5b018d6352f2224c00919d893e139ca1ac7924fe80193abc251ad828ac1d2f77
C13 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt | facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69
C14 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C16 | sha | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C18 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C19 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C20 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C21 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C23 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\RECORD_DEV08_29M.txt | 97e273f838452bd70040e48b7e811f139f2d6d31b585e24365cc78b756aa63ab
C24 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\ORDER_08.in.json | 0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c
C25 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\PACKING_08.in.json | 6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db
C26 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_HANDOFF_DEV08_29M.txt | 69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1
C27 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_REQUEST_DEV08_F3_29M.txt | 53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd
C28 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_REQUEST_DEV08_SCORE_29M.txt | 9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148
C29 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9
C30 | sha | T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt | b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca
C31 | sha | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4
C32 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_reconcile01\HANDOFF_CAUSE_118_28.md | 5f69a75d746736a16e67793bd540cfb5e490d07c3551ae2f180b1736317bb152
C33 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_reconcile01\CLAIMS_HANDOFF_CAUSE_118_28.txt | ef9162d461a8a5946b6f62e86fb0ff7beaf59a8e806b60bf4e54cca6fe9d2183
C34 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7
C35 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\scope02\REPORT_B01_SCOPE_02.md | 936b5a0db9244843970ca23f538025a00708f5cddefe53200373fa370faaf08e
C36 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\REPORT_DEV08_PREP.md | b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810
C37 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_I01_r2.md | 25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77
C38 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt | b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8
C39 | sha | T5\cl1346_mtr_nuplan08_release_20261225\CLAIMS_RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.txt | dc4768fcf3801ca9d5c3d39afb204d8b597e83bf21d36e2c083b95f095522396
C40 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt | ae724b3b11944c469bf0303c8b1fa46de95a80c96787ddbf07fcc97abe62c44f
C41 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_T01_P01_B01.txt | 69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d
C42 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\scope02\CLAIMS_REPORT_B01_SCOPE_02.txt | c234e11355160449af81f20caaca0cfe9390956ee4995eac9a42667fdee65ea3
C43 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\CLAIMS_REPORT_DEV08_PREP.txt | c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80
C44 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_I01_r2.txt | e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\paper_n.py | f440eb5a58794cfb2295906df9dc10d9649fb8211e93317a9ed8b2436a68b8ca
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\records\intake_n.txt | ffd12414852954b30d7c43ac229e8db5205900eedd72ee9255a530c2f41e91f1
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\assemble_n.py | a359490b7cd8dce40c015a1177b779c1e737c931a232ee2c02b5ce4cdeb1af3a
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\check_n.py | 7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898
```
