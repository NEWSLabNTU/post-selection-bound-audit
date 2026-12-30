# 科研（11）R16 合成表首次回读差异与结案范围 [C01][C02]

Tier 1 - 若单位归因错误会误收合成证据。保留首拒、原稿及新旧读数，回到原表逐项核对 [C01][C14][C15][C21]。
Action: none

## 0　范围与第零步 [C01][C03][C10][C11]

28B 和原单的正文、相邻回执、登记摘要与末行 PASS 已核。第 07 版 research-core、research-analysis 的实读摘要逐项见底单前置记录，与发布清单相符。沿核对纪律 v4，仅办 R16。未发现原记录与派发给出的首错及分工矛盾 [C01][C02][C03][C04][C10][C11]。

## 1　按发生顺序分列 [C12][C13][C15]

首轮合成主件退出码 0，原验收计划和原输出保持。随后附加回读器首组 AutoBot 空白世界可替换支持退出码 1。其记录是组内最大偏差，未逐字段定位。两项保留各自原判定 [C12][C13][C14][C15][C18]。

## 2　首组与全表定位 [C19][C20][C21]

按第十六版的两截定义与签字附页，缺供位、逐颗窗数和缺供金额各有量纲。造例的中速负窗缺供，CG 和 N6 都关，每折贡献一个缺供位。三颗对同一指示取平均，频率不随位移变。原点三种分母对应关窗频率 5/45、5/50、5/30，开窗频率为 0。每抽按同一抽号重取分母，只有毫米项才乘三颗平均尺度 9/8 [C05][C06][C16][C17][C19]。

独立推导先存。诊断在载入原表数值之前分别构造期望与旧参照。records/locate28b.txt 中 original_group 和 all_groups 分列，逐项保留原观察、旧参照、独立期望及量纲。首组原 42 项有 3 项旧参照偏差，首差是 offmissing 点值，最大差是该项上分位。全部 36 组共 1512 项，旧参照的 108 处差异全部是该项的点值、下分位和上分位。与独立期望逐项相符，额外 648 项两截金额、缺供总频率和逐颗计数也相符。这只证明本单覆盖的合成字段 [C14][C15][C19][C20][C21][C28]。

## 3　原范围一次更正回读 [C22][C23][C24][C25][C26][C27]

原回读器第 55 行给毫米量定义尺度，第 82 行误用于关窗缺供频率。先写明原因和范围，再另存 readback16_28b.py。只把该项改为缺供次数除同抽分母，反向替换逐字节还原。原始文件和首次拒件留存，差异见 records/readback16_28b.diff [C14][C15][C22][C23][C24][C25][C26]。

新版在同批 17 件存档上独立回读一次，退出码 0，原 1512 项均在 1e-9 容差内。抽号、支持、正反编号、原比较和学生保留状态均维持。原主件未重跑。学生恢复专测和判读仍保留，未验证一般二维求解或原域适配，不据此作全链验收或启动决定 [C01][C03][C18][C26][C27][C28][C30]。

## 前提底单和命令扫描 [C29][C30][C31]

records/audit28b.txt 为本轮可见工具记录按命令类转录、执行模板及具名脚本扫描原件，逐行列前提、背景和工具，前提数字对应本稿节号。未读其他会话、实物或受限材料，未接站。未覆盖的会话存档、解释器内部和操作系统调用不作为结论依据。手工核字节替换只在内存进行，两个新增输出均独占创建。没有需补取的本轮诊断输入 [C10][C23][C24][C29][C30]。

扫描截止后补记查阅 v6 规则、另建本稿、提交本稿和相邻文证及 records/gate28b.txt。原工具按设计核本文申明，最终交接据有效回执。旧合成计划的保留项不变 [C18][C30][C31]。

SUPERSEDED-OK readback16.py 本次定位第一次拒件所需的旧字节，以新版回读记录交接 [C14][C26][C27]。
SUPERSEDED-OK readback16.txt 原始拒件按本单原样保留 [C15][C27]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 与指定签字附页合读，冲突按附页 [C05][C06]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_RECEIPT_CHECK_28B.md | 89f9ca488ff25ebc3fafd6839763c7249b3c70a6f616b5e477b5e56fb31e96b2
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_RECEIPT_CHECK_28B.txt | ca76cfe49feb6c675cb4b9ca1503634796e72a85e934fa5787e19be50c988a03
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C10 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\zero28b.py | 01bee47ebc3496d50637a7fc04e7adee580e803fe88425267e03983bb8acc038
C11 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\zero28b.txt | 6f34a9afaeccb9cbb99cfa88cf5a26e5f5f57193ce45c6d51fb42491f6685851
C12 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\first16.txt | 6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f
C13 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\launch16.txt | daa5de7064d4ecf093bb109d4a666eab453e53a3edcfb9a3f8fe0e151c798bc7
C14 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\readback16.py | 0d68f8ec7321641e5edfe7cada466946cdf7a0a4aecbce1946241117567a3d41
C15 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\readback16.txt | 211e2045ca86e67245626a6f40c22f2abd981975d43a20566a908026a0c8af9b
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C17 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\account16.py | 0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde
C18 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\PLAN_R16.tsv | bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097
C19 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\DERIVE_28B.txt | 96c6e4525fe9f49d830ea9400fa592b13f0a6a41ac234d0b74517b07a246c08d
C20 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\locate28b.py | 2c83f72e343e502b2bbccc37237ec11df89efe020a86a70de32f49b9e1b900d6
C21 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\locate28b.txt | 02a2daa18b28b42885dc359375fd1c36a7a25bc8443c56fc7590af2f8826e2da
C22 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\CAUSE_28B.txt | 55c56777e17e9c90e27312023cbc68b2c2536e8ef0afd2569082deb42822554b
C23 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\delta28b.py | 7bf03ede19255aee85b4f402a24339926ad46980c645f289c3be38201a03d4ce
C24 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\delta28b.txt | 8fbe0b4f52dc281caf0568ba25e2729cb09b94dfc44f3f30fd716cf39ff5d932
C25 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\readback16_28b.diff | c2cfbf459f9fc47223146473853a6e4ecc2225eec69f41c38877623ea63867ee
C26 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\readback16_28b.py | 5535412e5da8d36a86773f0a2a9f3f756e8baf85829f0c6a3072512eb52dc9a8
C27 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\readback16_28b.txt | bf97588ec15aa017fbd13ad2d5ec4273097d477994b2e5a068d7f68d54e65174
C28 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\tables16.json | 2ac91cfe64459d3d69adf3accc57c34b4dd6b3080bf9598ba52def8ed5d8f29b
C29 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\audit28b.py | 808da93f29ad213973d714f79c33b318cf51a0195be6a627245bb27ca16706a8
C30 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\audit28b.txt | 74759431f88c8c3ead6662366d1b50550a0bfccd59e6d3263748a1cece7f9089
C31 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\receipt16.py | 464a03783baf0cb6e13ac67f8be369eeabc41d31aa95767757e1b4f9513fad4d
```
