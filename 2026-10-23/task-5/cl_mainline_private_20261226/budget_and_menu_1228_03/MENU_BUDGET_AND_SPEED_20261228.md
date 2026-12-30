# 同样抽十五条，事后空间仍有多大差别？

Tier 1 - 本人内部科研审阅。若把不同的可换窗混为一谈，会把场景构成写成查候选的效果。问题可用既有汇总和模拟复核。〔[C01][C04][N01]〕
Action: none

**同意补两处。** 甲回答哪些组合实际有样本。乙让模拟方向只使用本模型正式主视图中能看到的特征，逐颗报告，保留三颗合并。负责人已分别同意，原话及边界已代转。统筹回复两项并行核对，交叉计数只补缺项，模拟先核已锁定的规则。此处不认定已实算。〔[C20][C21][C38][C39]〕

## 一　先把搜索次数固定

我此前从预算反转点推到模型上界差异，少了一个条件。只有在同窗、同预测器、旧动作和收益仍全部保留时，扩充候选集才保证最大值不下降。换模型会改变每个动作的收益，连同一次替换能否出现也会变。NDPNet 和 Wayformer 有 115 个共同可换窗在已核的那颗上没有共同替换键。〔[C04][C06][C22][N02]〕

下表取 WOMD 三格共同的 3,247 窗，每窗三颗平均后窗等权。H 为允许不换的原生单换事后改善。H₁₅ 为从各自菜单均匀无放回抽 15 条再择优的期望，也允许不换。单位为毫米。均系已交汇总的点值或其算术界。〔[C04][C06][C07][C08][C26]〕

| 模型 | 平均替换数 | H | H₁₅ | 依据 |
|---|---:|---:|---:|---|
| NDPNet | 922.8 | 65.743 | 34.832 | [C04][C26] |
| Wayformer | 922.8 | 79.693 | 41.428 | [C04][C26] |
| AutoBot | 595.47 至 714.63 | 90.482 | 至少 40.314 | [C04][C07][C26] |

AutoBot 的 4,972 窗中，余下 1,725 窗恰好是最小档，逐窗替换数在 14 至 238 之间。记余下组平均为 r，共同组平均为 (4,972 × 全部可换窗均数 − 1,725 × r) / 3,247。将全部均数按 471.5 ± 0.05 向外放宽，得到表中区间。即使完全不假设对象池相同，平均替换数至少少 22.55%。同池且全配对时估算的 654.75 可以保留作核对。〔[C03][C04][C07][C25][C26]〕

更关键的是，余下组 H₁₅ 不会超过它自己的完整 H。用平均值的舍入余量做最不利扣除，得到〔[C04][C06][C25][C26]〕

> H₁₅(共同组，AutoBot) ≥ (4,972 × 55.7275 − 1,725 × 84.7395) / 3,247 = 40.314595… mm。〔[C26]〕

所以统一抽取次数以后，AutoBot 仍比 NDPNet 至少高 5.48 mm，Wayformer 比 NDPNet 高约 6.60 mm。不能据此排 AutoBot 与 Wayformer 的先后，也不能宣称两组总体差异显著。这里等化的是替换条数，未等化算力、对象身份、误差尺度或候选质量。没有使用或推断真实策略能拿到这些毫米。〔[C04][C25][C26][N02]〕

**对翻倍的反例。** 用长度 930 的两个合成菜单，以前 k 个收益各增加同一正数的方式构造有序收益。抽 m 条命中该段的概率是 1 − C(930−k,m)/C(930,m)。两条曲线都复现 NDPNet 抽 1、3、7、15 条和完整菜单的五个显示均值。由 465 条到 930 条，一条几乎不再增加，另一条增加 15.71%。这里没有拟合真实菜单长度分布。五个均值不能单独确定翻倍效应，约一成只宜标作幂律外推。〔[C03][C04][C27][C28][C29][C30]〕

![等次数事后改善与两个合成反例](menu_at_fixed_budget_r2.png)

图中斜纹仅画出下界。右图的点用来约束构造，曲线为合成展示。〔[C28][C30][C31]〕

## 二　能否分开对象数和车速

表 H 的三个最大档内，S 减 N6 的名义带下端都为正。最大减最小的点差按 NDPNet、AutoBot、Wayformer 排列为 +0.830、+3.915、+2.162 mm。用边际带宽作正态近似的三条区间均跨零，未取得直接重抽差带。NDPNet 中间档比最小档低。论文可写三格的两端点差同向，不能写收益单调增加、独立复现，或已控制自车速度。比较对象也只限 N6。〔[C03][C04][C26]〕

AutoBot 最小档全部落在另两格之外。在共同可换窗里它只剩中、最大两档，相差 2.678 mm，不能直接拿 3.915 mm 当共同窗内的差。若截断前对象数为 N、预算为 K 且有完整的 K(N−K) 个合法替换，AutoBot 的大档从 52 个对象起，另两格从 65 个起。分档仍以实际对象数和实际可换标志核清为准。〔[C04][C07][C08][C25][C26]〕

**已有汇总足以排除共同窗全是慢车。** 全部窗中有 2,456 窗速度达到 5 m/s。NDPNet 的每套折切点都把 5 落在第七个速度层内（从 v0 编号为 v6）。v7 至 v9 全部属高速，合计 2,106 窗，977 窗可换。v6 有 614 窗，其中 328 窗可换，另有 350 窗必须为高速。因此高速且可换至少有 977 + max(0, 350 + 328 − 614) = 1,041 窗，至多 1,305 窗。按 0.5 m/s 分界，至少 1,959 个可换窗不属于低速档。以上都是由边际推出的计数范围。〔[C07][C08][C09][C25][C26]〕

但 NDPNet 最大档只有 1,043 窗。由这些边际推得它与高速档相交可能少至 0 窗，多至 1,043 窗。故主表保留三档对象数与三档速度相交，WOMD 再把超过 31 的部分按 32–44、45–64、≥65 展开。全窗与每格实际可换窗分报。这样能看到关键交集，无需重开标签。nuPlan 只在开发集沿用本域口径。〔[C07][C09][C10][C26][C38]〕

**计数只能判定有没有可比样本。** 我用 NDPNet 的三个档人数与 S 减 N6 显示点值构造三种情形，固定相同的九格计数、各对象档均值、各速度档均值。按同一速度分布标准化后，最大减最小分别为 +0.141、0、−0.141 mm。速度档均值和九格计数在这里都是自造。若有共同支持，后续值得比较同速下的 S 减 N6 和其大档减小档的直接配对差；没有共同支持就限定适用场景。该收益分析不在这次授权里。对象数也不能替代急刹、急转和近距离。〔[C10][C11][C27][C28][C38][N02]〕

## 三　模拟目标的可见信息

NDPNet 与 DenseTNT 的主视图保留 29 列，敏感性视图另外放回六个数值分数和前两名差距。旧模拟调用把同一特征矩阵送给 A 和 B 两个方向生成器。生成器会去掉常数列、标准化、截断、按随机系数投影，并在速度层内过中位数。B 还要在本窗取最近动作。换主视图时要保持四种情形内部对应的信号一致。其余模型沿各自正式主视图，MTR 独立手续照旧。〔[C12][C13][C17][C18][C19][C24][C25][C26][C38]〕

在理想独立高斯、等坐标能量和零阈值下，保留 29/36 投影能量的符号分歧率是 arccos(√(29/36))/π ≈ 14.54%。随机方向取 20 万次，平均为 14.19%。原稿的 14.3% 在这个假设下有合理量级。真实特征相关、可见列能推断不可见列、去常数后有效维数及层内阈值都能改变它。这个数不能当作真实错侧率，更不能直接换算成学生多赔的毫米数。〔[C01][C03][C17][C25][C26]〕

同一格保留一个共同模拟目标。若以第 06 颗预测为锚，在仅有先验信号 A 的情形，忽略存储舍入，第 k 颗面对的残差为 A(X₀₆) + 噪声 + P₀₆ − Pₖ。逐颗报告可把锚点差异显出来，但其幅度仍与各颗特征和拟合差异混在一起。锚点颗也只保证 A 的构造没有显式借用多给的分数列，学生仍可能漏学复杂函数。〔[C01][C12][C17][C19][C24][C26][N02]〕

逐颗、三颗合并均沿原分层报告模仿降幅、戊/甲、丁、F−V。合并先汇总分子与分母再相除。分母非正时该比值未定义，保留其余金额。丁是重新拟合后的替代代价，F−V 固定权重，两者之差为 J−F。诊断不改九成门槛，也不从真实收益中扣除。若已锁定生成规则有冲突，先报冲突，不重开已经做过的演练。〔[C12][C13][C14][C15][C16][C20][C38]〕

## 四　核验范围与更正

本次只采用指定的过门稿及其配套通过记录。甲部原报也配到与现文相符的第二份回执。早版拒件只用于辨识版本。既有的速度放宽倍数属于合成敏感性；上次算得放宽 1.25 倍时近似 p 约 0.057，不能据此校准真实区间。Wayformer 的动作率实现是增量非零代理。未重新运行上次的五折反例或正控，未读取标签、逐窗实物、留出或任何新模型研究值。〔[C01][C02][C04][C05][C06][C22][C23][C34][C35][C36][C37]〕

本机在任务根目录以 python -B -u 运行本目录各脚本。输入身份、代码及对应原始记录列在下方。生成器源文只作静态阅读，依据旧清单的摘要核对。会话扫描覆盖 29759 至 30034 行的 39 条工具输入，唯一字面命中是查询跨会话工具说明。扫描后另有本次获批的两项合并转达、核对本次答复与编制本件。未向统筹发送私人材料。〔[C19][C24][C25][C26][C27][C28][C29][C30][C32][C33][C38][C39]〕

## 前提、背景与工具逐件索引

SUPERSEDED-OK JUDGEMENT_CODEX_BUDGET_AND_MENU_20261228.md 前提，本次指定判断件〔[C01]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_CODEX_BUDGET_AND_MENU_20261228_2.txt 前提，只认与本次判断件匹配的通过回执〔[C02]〕

SUPERSEDED-OK menu_bound_check.txt 背景，作者的算术和近似检验〔[C03]〕

SUPERSEDED-OK B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md 前提，甲部表 B、E、H 原始汇总〔[C04]〕

SUPERSEDED-OK CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt 前提，甲部该版对应的通过回执〔[C05]〕

SUPERSEDED-OK b2_item4_03.py 前提，正部最大值、无放回抽样和模型标记〔[C06]〕

SUPERSEDED-OK B3_ITEM4B_SPEED_LAYERS_R2_20261226.md 前提，十层计数、可替换与共同窗身份〔[C07]〕

SUPERSEDED-OK b2_item4b_01.py 前提，交集的实现〔[C08]〕

SUPERSEDED-OK cl240_core.py 前提，物理速度档定义〔[C09]〕

SUPERSEDED-OK NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md 背景，范围表原设想，数据范围以后续授权为准〔[C10]〕

SUPERSEDED-OK OWNER_REPLY_WORDING_H11_20261224.txt 背景，面谈所问的比较对象〔[C11]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提，原域模拟的四种情形〔[C12]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提，学生输入和重配后误差〔[C13]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提，同权重替换的口径〔[C14]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 前提，签字补充定义〔[C15]〕

SUPERSEDED-OK PLAN_STUDENT_28C.md 前提，正控与诊断数分开〔[C16]〕

SUPERSEDED-OK WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md 前提，两个模型的主视图与敏感性视图〔[C17]〕

SUPERSEDED-OK DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md 背景，旧模拟走过的范围〔[C18]〕

SUPERSEDED-OK PLAN_DIGEST_r2_231601.txt 前提，原模拟函数和调用方的历史摘要〔[C19]〕

SUPERSEDED-OK owner_relay.txt 前提，上一轮两项本人裁定和转达〔[C20]〕

SUPERSEDED-OK coord_status.txt 背景，原转达的接收状态〔[C21]〕

SUPERSEDED-OK CAPACITY_AND_SIMULATED_STUDENT_20261228.md 背景，上一轮场景选择与学生分析〔[C22]〕

SUPERSEDED-OK capacity_review.txt 前提，上一轮速度界和敏感性计算〔[C23]〕

SUPERSEDED-OK try53.py 前提，旧模拟调用方，仅静态阅读〔[C24]〕

SUPERSEDED-OK calc.py 工具，独立还原和外界核算〔[C25]〕

SUPERSEDED-OK calc.txt 前提，固定次数下界、对象分组和可行计数的原始复算输出〔[C26]〕

SUPERSEDED-OK examples.py 工具，两个构造均不读逐窗实物〔[C27]〕

SUPERSEDED-OK examples.txt 前提，菜单曲线与混杂构造的数值结果〔[C28]〕

SUPERSEDED-OK figure_r2.py 工具，移开标签后的成图程序〔[C29]〕

SUPERSEDED-OK figure_r2.txt 前提，图形数据来源、曲线及摘要〔[C30]〕

SUPERSEDED-OK menu_at_fixed_budget_r2.png 附图，替代原标注与曲线交叠的初稿〔[C31]〕

SUPERSEDED-OK scan_current.py 工具，本会话输入扫描〔[C32]〕

SUPERSEDED-OK scan_current.txt 工具，扫描原样记录〔[C33]〕

SUPERSEDED-OK source.py 工具，指定判断稿与回执绑定〔[C34]〕

SUPERSEDED-OK source.txt 前提，指定版本核对，旧拒件只供辨别版本〔[C35]〕

SUPERSEDED-OK index30.py 工具，甲部回执和配套文件身份〔[C36]〕

SUPERSEDED-OK index30.txt 前提，核对甲部原件版本及静态调用方摘要〔[C37]〕

SUPERSEDED-OK owner_relay30.txt 前提，本轮负责人两项原答及本人授权转达，未发私人稿〔[C38]〕

SUPERSEDED-OK coord_status30.txt 前提，统筹对本次转达的直接回复，只证处理范围〔[C39]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_BUDGET_AND_MENU_20261228.md | 2822bf949c9e496cb870167cf4a82edad764e49b39e52936fb2a22ead8d3b985
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_CODEX_BUDGET_AND_MENU_20261228_2.txt | 7671a8d0e09e838d2451f192f91c1e14270876673101337eb93a05b2dda3dcae
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 7af0f5fe1e0b45409793b8e3920e241abb0138ea05882191e2938182fcbae802
C04 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C05 | sha | T5\cl1329_keyan11\b2_1226\deliv\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt | 7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f
C06 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C07 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C08 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C09 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C10 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C11 | sha | T5\cl_mainline_owner_20261224\OWNER_REPLY_WORDING_H11_20261224.txt | efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4
C12 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C13 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C14 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C15 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\PLAN_STUDENT_28C.md | 7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\PLAN_DIGEST_r2_231601.txt | 77c813352cdcb307d5870a957df05a14dc3bf1715eff31b28a3903416cad15e4
C20 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\owner_relay.txt | 9a78020bd49a56d292c89bc0183bf4d49018f4c607fb1b80b67a134e960dcac7
C21 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\coord_status.txt | c0159194d12244f34c6a522aa414840379d2f7accf15f460fa090809927f77d1
C22 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\CAPACITY_AND_SIMULATED_STUDENT_20261228.md | dbbb9bffd95a5451b641cc3f6081d0e5670233dcbb4e047736037756e52d5b5b
C23 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\capacity_review.txt | af0807dd55f487125ea393b324770a02c9fcf2520b5640fa0cca9a3d793d2a87
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\try53.py | 881603808cdfaa912b755bd8712c93a2f72d39d2efc44408303618bcd58cd6d9
C25 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\calc.py | aa2d3a1c7229acfbcd1ea73b6765e84afd4878991fedf02d502b89c767cfa686
C26 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\calc.txt | d28de3503e6daa30864ca0374b597957795573cdb8a3ff6d9144747130c52dc0
C27 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\examples.py | 5aadd2c544ca286915621a9f001a66fc7e629eba044e05793460ef3a20ced652
C28 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\examples.txt | ef102f2f167b8624beaf40973ec9d6296480494fe5abb043933931de0a569158
C29 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\figure_r2.py | b96f83e13a8adf5817c84097c10fa7bf57cb38c1c5c4ca6e7bed1995d718c0a6
C30 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\figure_r2.txt | c080d84a248550d8c98b63a30b3d7222bb52bdb91f3caf2ff86bd1fa899a781e
C31 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\menu_at_fixed_budget_r2.png | 1ed5efd61b424ce68f9a27caad55a59a4992f68010054679a8c3e9f0c4825786
C32 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\scan_current.py | e3b6843d5eae9f9f8c0778c570f7bb9e951357b9e93104d9014308690e02876a
C33 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\scan_current.txt | 231083d1a93196a8b2dd05face5696426c62645ebb75cb4858109685c11c7106
C34 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\source.py | 145a90dcdb82aa2cc30af12b1b7ab1c71cbe01861eb4d0cb269084424d487cd8
C35 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\source.txt | bcae905d10e55eff7fae28eadcdf6d8ec831b1d3e3dc20e2ccf96661662f06c8
C36 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\index30.py | 522a0a58c5a129c663b2d641fb74bb21e8e5fb8d61ef75b99a1aa443716a8c79
C37 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\index30.txt | 1035a0ffac4eb8907ea219d2c0e0a5c0aef8b8aa418d18ae1cd1ac15c8426f84
C38 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\owner_relay30.txt | 36eb1f00a1670e458c0df9f4da72ec0baac5529f8b158c74884af33a26f5b4f0
C39 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\coord_status30.txt | 61dc27a97420d5be33426191b538350fe6d4f858493ce4ecb9d98334e1018fb4
N01 | nocode | 本轮内部审阅与用户原话，无放行效力。
N02 | nocode | 数学推导、证据边界与科学建议。
```