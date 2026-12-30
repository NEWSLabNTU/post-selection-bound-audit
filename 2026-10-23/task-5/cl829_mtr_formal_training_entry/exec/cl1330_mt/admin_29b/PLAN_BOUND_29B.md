# 29B　MTR WOMD 原 241 岗行政核对计划 [C01][C02]

Tier 1 - 错认任务责任或发件身份会导致错误转交和重复用次。仅在具名普通文本中核出具范围，缺证到此记缺 [C01][C03][C13]。
Action: none

## 0　第零步 [C01][C02][C03][C04][C07]

本岗接单与前件的成对摘要及末行、纪律和第 07 版工具见 records/intake_b.txt。本人答复与前轮第十九行支持按岗一次和保留旧证。原核收只说明交班和本机准备，未见理由相反的证据。主线只核 P06 共用日志职责，辅助只办 A16。两者均不接日志或实物，不接站，不重算 [C01][C02][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C58]。
第 07 版 research-core 与 research-analysis 的摘要依次为 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2、c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f [C07][C58][C62][C63]。两项分别绑定本机原技能目录 research-core 和 research-analysis 中 SKILL.md 的原字节留档 [C07][C58][C62][C63]。

## 1　预期与单字段反例 [C01][C03][C57]

|项|同目录检查脚本与 SHA-256|来源及必须成立的例子|只改一个字段后必须不成立 [C03][C57]|
|---|---|---|---|
|P06 责任边界|confirm_b.py `cf3ccddf428b53281da383b9d23f92dac5e198b066dae78be53bb191f0c37cc0`|看守说明第六节的写入任务和文字所指文件应与原派发第八十五行相符。另比对两张原单的包装器引用，只认工具身份 [C40][C41][C45][C49][C51][C52][C57]。|内存中只将看守说明的 WOMD 任务改为 nuPlan，任务身份须不同 [C49][C51][C57]。|
|A16 原指定版本|confirm_b.py `cf3ccddf428b53281da383b9d23f92dac5e198b066dae78be53bb191f0c37cc0`|原交班的便条与验收计划引用须对上。便条程序清单的摘要须同时匹配旧核对已存的发件及读回常量，按前次出具身份核，不打开被引清单 [C21][C38][C42][C43][C48][C57]。|内存只换首个常量的首字符，双端同时相符须为假 [C43][C48][C57]。|
|A16 整件和片段|confirm_b.py `cf3ccddf428b53281da383b9d23f92dac5e198b066dae78be53bb191f0c37cc0`|将先前已核候选的片段身份对回两份交班与归档核对，再识别整件名。实发和部署另看原登记，不从名称判断 [C21][C23][C43][C57]。|只将候选整件摘要换为片段摘要，整件身份须不相等 [C23][C43][C57]。|

岗位指派、b02 出具、部署、植入和空白交接、各项次数与纯行政来源的检索只记命中行再审原义，不以未命中作通过条件。无具名合法来源直接报未查到，不生成现场指令。已耗用途与仅缺签收的情形分开 [C01][C04][C05][C12][C13][C16][C23][C25][C27][C30][C31][C35][C37][C50][C57]。

## 2　前提与留存 [C01][C03][C57]

首跑前用原本机文证门核本计划与相邻回执，固定填后摘要。首次输出存 records/identity_b.txt。底单、命令扫描和手工补列随交班，旧件仅取绑定文字，未跟随日志、授权表或研究材料路径 [C03][C08][C56][C57][C58]。
本配套版取代 r2 的首跑脚本绑定。第十五至十七行和 C57 只换同一脚本的文件名与摘要，r2 及其回执仍是程序读取的底本。新脚本只改原第一百六十八、一百六十九行的两处文件名，理由和精确差异随附 [C57][C65][C68][C69][C70][C71][C73][C74]。
本配套版须先由原门核符。仅执行这一次本机核对，不重试首拒或运行旧程序，原三项比较与反例保持原文 [C03][C56][C57][C65][C68][C73][C74]。

SUPERSEDED-OK AUX_35_ASSIGNMENTS_28K_r2.md 仅用上单责任和缺项，不作现场许可 [C04]。
SUPERSEDED-OK RECEIPT_AUX_28K_r2.md 仅用原接收范围和前件绑定 [C12]。
SUPERSEDED-OK HANDOFF_MTR_WOMD_28J.md 仅照旧对照表绑定核对程序，不另验旧样 [C21]。
SUPERSEDED-OK DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md 仅用历史交班版本、引文及行政范围 [C38]。
SUPERSEDED-OK ACCEPTANCE_PLAN_PRE06_20261225_r2.md 仅用原文证引用及历史登记边界 [C42]。
SUPERSEDED-OK NOTE_TO_MTR_SESSION_PRE06_RUN_20261225.md 仅对回原造数范围和程序清单引用 [C48]。
SUPERSEDED-OK WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md 仅对原岗分工，旧首读权限不延用 [C49]。
SUPERSEDED-OK DISPATCH_MTR_FIRST_READ_PREP_20261223.md 仅用历史写入分工，不调用该旧派发 [C51]。
SUPERSEDED-OK SUPP01_MTR_FIRST_READ_PREP_20261223.md 仅为同一历史分工的补充 [C52]。
SUPERSEDED-OK HANDOVER_TO_CODEX_COORDINATOR_20261226.md 只核历史任务划分 [C35]。
SUPERSEDED-OK DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227.md 仅对主表批的包装器与原域限制 [C41]。
SUPERSEDED-OK DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md 仅对接续批包装器与保管范围，旧口不复用 [C40]。
SUPERSEDED-OK MAIN_HELD_PC_CUSTODY_20261227.md 仅核当时的可读范围及工具身份 [C45]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_ONCE_BY_KEEPER_29B.md | 54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt | 81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_35_ASSIGNMENTS_28K_r2.md | 5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\HANDOFF_MTR_WOMD_28K.md | a4d061e777454972ae0fb9055aa647aad9419813b510dfb15dca77e046720299
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\CLAIMS_HANDOFF_MTR_WOMD_28K.txt | 3a2f09d96da07a11a2181cf1fc801f4a97c1678499a5a514ffbc1b93c616360a
C07 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C08 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\intake_b.py | 7439084ec04ea9ba8ff0c6ba89b6268ec2b555a3789702e513f2c6bf4db549ec
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pending_owner_28k.json | 1f53cae4ea945fb06bc9c6abdf1c7b45231a1005338c7403da5c5e0545192172
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28K_r2.md | af7014d38578c747a7ceea8d3ec8321b8ff21c32e8503ef8d1fe190586d74ec3
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\HANDOFF_REMAINING_28.md | d37643b6cc2ae7125403743e227eafc393cc2e21a77853dbf5eae8e189a8fa8e
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\HANDOFF_MTR_WOMD_28J.md | 5b389baf7aac62f156ac1bc5d0dbfcb969aa9bde6e07ca65ae2c094e5f3e0a46
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\ROOT_VERSION_HANDOFF_28.md | 264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\RELAY_AND_PATH_28.md | 3397e9f51d306ee42c98b30b1b5b9d532fad74633e8879cb1e5c55607dfe880f
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SPEED_FRONT_PC_20261228.md | 0dcedb9d21d2bb6a8d97fdc9d06a8d9f288d56f26e560a5322a1dedd4d52f369
C30 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CUSTODY_AND_ROOT_CONTINUE_20261228.md | 20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b
C31 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.md | 029141929ed4619c60b17e59a42274c6a8c8a79ddd25872e3d2ec50a9c28ed7b
C35 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\records\authority_k.txt | c6941fc60e7f863fd540c6c2894bfef2151de26d2411908357dd267076439666
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C40 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md | 8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227.md | 05d3dbb169471eb3abbff85e245c2414996c687bf017aafd8eed63d5ec70f35a
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\ACCEPTANCE_PLAN_PRE06_20261225_r2.md | 26557dd4302e867a09a81175c7a36cdb563f3844d6b7f389b32b672332700c2d
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\lineage_j.txt | 0ca9a24f361494a6b5dc7d44106a6b79da113c4197427a14dbb8e0a8a314b67e
C45 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MAIN_HELD_PC_CUSTODY_20261227.md | 53ed20a56eb4de24d92f85c5bc4c9f5d313834550df036e2f014cd8c3073ac69
C48 | sha | T5\cl_mainline_mtr_correction_20261225\NOTE_TO_MTR_SESSION_PRE06_RUN_20261225.md | 6bcb8c2f654bd2a187722558e54892885fc997d4cc63b131eee23f96277a282c
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C50 | sha | T5\cl_mainline_threeway_20261226\DECISION_LOCAL_ACL_20261226.md | 3a3ff4b13b4ef384fbb3c44b427b5d7d28234ec9f521f1b7256c1652a3e9b7d7
C51 | sha | T5\cl1341_mtr_first_read_prep\DISPATCH_MTR_FIRST_READ_PREP_20261223.md | 8326dc288b175cd50c537676748637dddf7e7d9ce2b2678bb3fa7e0432c9a3ff
C52 | sha | T5\cl1341_mtr_first_read_prep\SUPP01_MTR_FIRST_READ_PREP_20261223.md | 49d8f150877d61a1c0415801ab58e069373f6b827f722f9c187c221a0f147c43
C56 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\doc_b.py | b4784d393adca07c1ecdee1a1e1b3f359446f93234a98b9f7cb339ffe1a2f376
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\confirm_b.py | cf3ccddf428b53281da383b9d23f92dac5e198b066dae78be53bb191f0c37cc0
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\intake_b.txt | c6fff0d98f52ea47fbd867187f79e5ab39ff6077487203ec72b5c96350c6a4fa
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\research-core_SKILL_07.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\research-analysis_SKILL_07.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\PLAN_ORIGIN_29B_r2.md | e0adbdc868ca0f9f793124a8850f1ffba5d5880ab3a3d3968f79b2b09f163b56
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\CLAIMS_PLAN_ORIGIN_29B_r2.txt | bdf58b35693734f772c668f84fbf68b7a6e90420317c978d73f61be66868ec1d
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\gate_plan_b_r2.txt | 90926c6d99d14b5e8138bccd341c594e2679676c275d94868d259c7a6499c90b
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\reason_b.txt | ffeb91093a018e8a296710054ee05c27c74703b912854d4fab0356a73d1b8bcf
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\anchor_b.py | 5241a99f94cf8cfe9ce60af0f8c9cecf94d09e43973a598ff38640478ad7ba50
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\reader_b.diff | 524aa8e9ed40bfa693e6b6ba333f0295e7217b70f117c794f6d79bbff3e2efd7
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\anchor_b.txt | 1c4248c4604025e70f05752dedfdc9d19f88287f69a3b3cfbcb8c29ee8201471
```
