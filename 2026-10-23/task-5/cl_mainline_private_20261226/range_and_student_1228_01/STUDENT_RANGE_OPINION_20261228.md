# 动态范围看哪些窗，学生预看能回答什么

Tier 1 - 把覆盖率误当效应、把减配的学生误当正式学生，会改变稿件解释。可在真实分析前按原设计纠正。〔[C01][C07][N01]〕
Action: none

给本人内部讨论。保留原九成合成检查和已签的两份补充。建议先做甲，乙只提前计算能够按原定义恢复的模仿误差。没有按本稿发单、调取真实逐窗材料或新增读取许可。〔[C01][C02][C07][C19][C20][N01]〕

## 一　为什么现在值得做范围表

施教授的原问题是复杂场景下 S 与 N6 的相对表现。先数有多少强减速、急转或近距离交互的窗，且各模型中有多少真的能替换。表能说明这些现象在评测样本中出现的频度。要判断它们是否改变策略差，还需要同一比较下的分组效应。没有对照总体，也不能据频度断言数据集比真实交通温和。〔[C11][C18][N02]〕

**同一批窗仍有可量出的选择差异。** 我从乙部的表 B3-2 和 B3-3 复算了两个模型各十层。两格 5,858 窗的锚点速度逐窗相同，低于 0.5 m/s 的都是 1,963 窗，占 33.51%。下面是同一速度界线在两格可替换窗内的计数界。只由汇总推出，不是统计区间。〔[C09][C14][C15][C30][C31][N02]〕

| WOMD | 最低三层全窗 / 可换 | 第四层全窗 / 可换 | 低于 0.5 m/s 的可换窗 | 占全部可换窗 | 依据 |
|---|---:|---:|---:|---:|---|
| AutoBot | 1,626 / 1,496 | 570 / 488 | 1,751 至 1,833 | 35.22% 至 36.87%，分母 4,972 | [C09][C31] |
| NDPNet | 1,492 / 975 | 540 / 313 | 1,219 至 1,288 | 37.54% 至 39.67%，分母 3,247 | [C09][C31] |

各折第三个切点都低于 0.05，第四个都高于 0.5。于是低于 0.5 的窗一定包含前三层，余下 k 个全在第四层。这一层共 n 窗、有 e 个可换，交集至少 max(0,k+e−n)，至多 min(k,e)。例如 NDPNet 剩 471 个，最多 227 个不可换，所以还要加上至少 244 个。脚本也逐个枚举了所有满足计数的交集。考虑切点四舍五入的误差后，两格界限仍分开。〔[C09][C14][C30][C31][N02]〕

同理，NDPNet 的其余七层中至少有 134 窗低于 0.05 m/s。把最低三层和其余七层直接命名为停车与行驶会错分。三档速度的全窗计数也不控制档内构成、可换比例或车日权重。nuPlan 留出的 34.0%、24.7%、41.3% 是转录，本轮核到登记口径，未独立取其原计数。不能把它用作开发集的比例。〔[C08][C09][C10][C16][C31][C40][N02]〕

**另一层容易忽略的相抵。** 下表单位为每窗毫米。用各层全窗数加权，S−CG 直接用原表差额列，S−N6 用已舍入的两臂增量相减。主对照 CG 带门。中间四层与最高三层仅为读后的算术展示，没有合并配对带。〔[C08][C09][C30][C31][N02]〕

| 比较 | 最低三层 | 第四至七层 | 最高三层 | 后七层合计 | 依据 |
|---|---:|---:|---:|---:|---|
| AutoBot，S−CG | +8.293 | −6.133 | +7.457 | +0.010 | [C09][C31] |
| NDPNet，S−CG | +1.102 | +0.040 | −0.015 | +0.013 | [C09][C31] |
| AutoBot，S−N6 | −1.038 | +0.933 | +3.453 | +2.072 | [C09][C31] |
| NDPNet，S−N6 | +1.097 | +0.323 | +0.275 | +0.300 | [C09][C31] |

AutoBot 最低三层相对校准，S 为 −1.113，CG 为 −9.407，优势来自少亏。NDPNet 同一分层规则下分别是 +1.112 和 +0.010。两格 S−CG 的全窗净差有约 99.7% 与 96.6% 落在各自最低三层。这不能写成只有低层有差异。尤其 AutoBot 其余七层的两个分量折回全窗是 −2.428 和 +2.435，正负几乎抵消。NDPNet 的 S−N6 净差也有约 55.5% 在最低三层，且其余七层点值为正。〔[C09][C31][N02]〕

**甲的最小范围。** 对 WOMD 评测窗和 nuPlan 开发窗，先复用能核实口径的历史汇总，补缺项。12 月 24 日原便条指的是 nuPlan 留出，现提的开发集单列。原文同意写说明，辅助表把动态范围列成待核证。本件不触及留出或任何分层误差读取。〔[C01][C06][C11][C12][N01]〕

- 锚点及以前，统一历史秒数、差分间隔、角度跨界、极低速噪声、有效帧和缺失记法。保留原稿的最强减速、纵向绝对峰值、转向速率、侧向加速度近似、近车距离、邻车数、固定阈值与分位数。近车距离注明几何定义，不能直接当作险情。近静止另列速度严格小于 0.05 m/s。〔[C01][C10][C11][N02]〕
- 给全窗及各模型可换窗的分子、分母与缺失数。窗清单与口径相同可共用全窗列。nuPlan 另看尾部来自多少采集记录和车日。近车的极端是距离小的一端。若急减速不少、可换窗却稀少，局限落在可实施替换的覆盖上。若两者都多，才有理由另定 S−N6 分层比较。届时比较组间效应差，不能靠一组过零、一组没过。〔[C11][C18][C31][N02]〕

## 二　乙能提前看什么

**登记正控通过。** 原 28C 报恢复 99.7305%，只证明配对二值门的简单世界。原稿的另两批宽输入合成里，按先验大小开门者恢复 60.98% 至 63.96%，动作平方误差相对猜零下降 90.36% 至 91.85%。两个量的分母、目标与是否重调都不同。保留正式通过记录，后者只作压力例。〔[C02][C03][C05][C13][C17][N02]〕

第一个限制是特征定义。新稿第 66 行拟去掉 S 的 60 维先验。补充 02 第九版第 50–61 行要求 F0、这份先验和速度层。即使先验由其余输入线性生成，加入它也能改变随机余弦特征看到的距离。例如标准化后两坐标等幅变化时，重复第一坐标 60 次会把两种变化的平方距离比从 1 变成 61。统一调一个带宽消不掉这种差异。〔[C01][C07][C30][C31][N02]〕

第二个限制是训练示范来自哪一折。外折 a 上评价时，训练行 f 的预测应按原程序排除 a 和 f，选参限于非 a 折。若仅保存了一套每窗各排自己一折的 S，拿来训练时，f 的动作可能用过 a 的训练信息。即便本次不开真值也可能发生。两类存件是否齐全要分别核明，不能从“有 S 动作”推定。〔[C07][N02]〕

一个五折手例。每折有独立的正负一信号，示范取其他折信号的平均，学生只学示范均值。预测第 0 折时，复用其余四折的普通折外示范，平均后恰含第 0 折信号的四分之一。若每个训练示范再排除第 0 折，就只剩其余四折的均值。我枚举全部 32 种符号，学生与第 0 折信号的平均乘积从 1/4 降到 0。此例说明复用风险，不推断任一真实模型发生泄漏。〔[C30][C31][N02]〕

## 三　把预看当成诊断，不能当成删结果的门

**独立配对试算。** 在原作者的合成生成器上另取 4,000 窗，沿用其学生拟合函数。我单独组织排折、预测与汇总。两臂共用数据、示范、分折、随机相位和保留列的随机投影，减配臂只把第 30 至 89 列置零，等效去掉先验，各自选带宽与岭系数。保留生成器的零基准及分组单一路径配权设置。每格一批，仅检验删除输入是否可能改变诊断。该例没有真实动作或真值，不能套用为正式学生的效应量。〔[C13][C32][C34][N02]〕

| 合成规则 | 完整输入的模仿 / 恢复 | 去掉先验的模仿 / 恢复 | 依据 |
|---|---:|---:|---|
| 先验长度过中位数 | 91.21% / 62.23% | 85.64% / 52.10% | [C32][C34] |
| 二值开关 | 99.83% / 96.39% | 99.90% / 97.30% | [C32][C34] |
| 连续开关 | 87.39% / 58.51% | 87.44% / 58.64% | [C32][C34] |

先验长度例中去掉这 60 列低估约 10.13 个百分点，而二值例中高估约 0.90 个百分点。单批试算足以反驳方向必然一致的说法，不能估计真实差距或跨样本胜率。这三组都没有改变注册正控。〔[C02][C17][C32][C34][N02]〕

**原文要收窄的地方。** 宽输入是压力测试。这个合成的 29 维向量含六个分数及差距，登记的 WOMD 主视图恰好不取这七列。合成的 60 维先验来自四个系数，本次居中后矩阵秩为 4。按先验大小开门的例子有一列置零，另 89 列有变化，且直接按先验长度是否过中位数开门，没有在真实菜单中择优。它提供了先验即可生成动作、学生却可能学不全的反例。真实各列是否变动、相关程度和恢复率均未测。〔[C01][C04][C05][C13][C31][N02]〕

**判线与模仿分数都是百分数，两者可以差很多。** 每一折、速度组和种子的四类合成窗都等权，每帧同一轴。令直接修正为零，目标与 S 都是 (1,1,0,0)，只凭先验可识别类别。两名学生相对猜零都让平方误差下降 90%。下列恢复是相对底的平均绝对误差降幅比例，与九成正控的量纲一致，只作手例。〔[C07][C35][C36][N02]〕

- 学生一把 S 放大为 (1+√0.1)S。重新拟合乘回倒数即可，恢复 100%。〔[C35][C36][N02]〕
- 学生二给出 (1+e,1−e,e,e)，其中 e=1/√20。目标损失是分段线性的，最优非负权重为 1/(1+e)，恢复 (1−e)/(1+e) = 63.45%。四窗平均损失约 0.182744，底为 0.5。逐个折点和区间斜率都已核。第一名学生只差尺度，学生二还在本该不动的窗产生了位移。两个世界都不用本窗菜单提供新信息。〔[C35][C36][N02]〕

**模仿误差能给一个同权重的界，不能决定输赢。** 令 α 为底加本窗里该折该组的 S 权重，d 为逐帧 S 位移减学生预测。在同窗、同权重、同单位下，由三角不等式可得 |F−V| ≤ 平均‖αd‖ ≤ √平均‖αd‖²。没有 α，仅知道相对猜零的平方误差降幅，不能给出这条毫米界。即使一维 S 推 1、学生推 0.9，模仿误差降幅都为 99%，当目标在 0 或 1 时，同权重替换的代价分别为 −0.1 和 +0.1。〔[C19][C20][C31][N02]〕

- F−V 衡量冻结底加本窗配方后替换动作的代价。丁行衡量两边各自重配后改用学生的代价。按原规则在全部可换窗上，丁 =（底加学生误差 − F）+（F−V）。两笔可能相抵。前面的界只管后一笔。即使丁行和 F−V 同时为正，也只说明这两种替代方案在该批评测上有代价，无法推出先验之外的信息。〔[C07][C19][C20][N02]〕
- 逐格若已获准且具备完整特征、先验、按折示范及训练所需的既定折内信息，可在原域提前按原法报模仿。缺项就在既定流程能构造完整学生时先报模仿、再看误差。仅有普通折外动作时，不能用减配版的分数给正式丁、乙、戊、辛分配正文或附录。统一准则并报五个模型中实际可比的结果，缺项写明。只看主问题与支持范围决定篇幅，避免按成绩取舍。〔[C01][C07][C19][N02]〕

## 复算与阅读范围

- 第零步核了来稿摘要、相邻回执和正文，未见来稿身份矛盾。证据限制为本稿第 1、2 节所列。原速度复算程序只打印两格各两行合并均值，另两行三档构成取自所附文本，WOMD 本轮另对原表。主线表第六版只查有无相应比例出处。临时查阅的相关原话、登记片段与工具均未作为新分析结果。〔[C01][C08][C09][C21][C22][C23][C24][C40][C41][N01]〕
- 核算均为本机 Python -B -u，OpenBLAS、MKL、OMP 各一线程。版本与种子见合成输出。交集推导与 20 层计算没有读取逐窗记录。首次五折自检含三分之一，浮点与数学零相差约 2.08×10⁻¹⁷。独立诊断后只把手例均值换为精确分数，严格等号不变，首次记录与变更单均保留。未改科学判据。〔[C25][C26][C27][C28][C29][C30][C31][C32][C33][C34][C35][C36]〕
- [速度层图](WOMD_speed_layers_20261228.png)只画原表逐层点值和相应区间，两图横轴刻度不同。分组后不拼区间。图与独立数值复算分别从同一张原表读取。〔[C09][C31][C37][C38][C39]〕
- 扫描限本会话记录第 28929 至 29347 行，共 60 次工具输入，词法命中为零，见旁附原始输出。截止后的工作是轮询本轮本机配对计算、核取摘要、整理本稿、跑文证核验及答复。记录中读取技能及原会话、脚本写入、局部索引、展示图形和命令文本供核对，不据词面命中判定执行。本件没有远端命令、对外传递或独立执行请求。没有打开逐窗动作、真实标签或留出数据。〔[C42][C43][N01]〕

## 前提、背景和工具索引

SUPERSEDED-OK JUDGEMENT_STUDENT_PASS_AND_DATASETS_20261228.md 前提。用户原稿，两项提议和原文第 66 行。〔[C01]〕

SUPERSEDED-OK HANDOFF_STUDENT_28C.md 前提。合成正控范围与记录。〔[C02]〕

SUPERSEDED-OK PLAN_STUDENT_28C.md 背景。原合成样本的构造。〔[C03]〕

SUPERSEDED-OK WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md 前提。第 29 行区分主输入与敏感性输入。〔[C04]〕

SUPERSEDED-OK real_width_check.txt 前提。另两批压力测试的来源。〔[C05]〕

SUPERSEDED-OK AUX_REGISTER_20261228_r3.md 背景。A04 原登记状态，仅引用该行。〔[C06]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提。已签学生定义、排折、模仿与比较。〔[C07]〕

SUPERSEDED-OK speed_mix_check.txt 背景。用户原分组估计及转录，nuPlan 未追到原计数。〔[C08]〕

SUPERSEDED-OK B3_ITEM4B_SPEED_LAYERS_R2_20261226.md 前提。两格 20 层、计数和切点的唯一数源。〔[C09]〕

SUPERSEDED-OK OPINION_STATIONARY_MTR_WOMD_20261226.md 背景。两种近静止口径。〔[C10]〕

SUPERSEDED-OK NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md 前提。原范围稿的指标、支持与时间边界。〔[C11]〕

SUPERSEDED-OK OWNER_AGREE_MEMO_AND_RANGE_TABLE_20261224.txt 背景。当日同意撰写说明的文字。〔[C12]〕

SUPERSEDED-OK real_width_student.py 前提兼工具。压力例的生成器与随机特征拟合。〔[C13]〕

SUPERSEDED-OK cl240_core.py 前提。固定速度切点定义。〔[C14]〕

SUPERSEDED-OK cl243_core.py 前提。三档函数调用。〔[C15]〕

SUPERSEDED-OK HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md 背景。只用第 232 行先前留出登记的计数与权重定义。〔[C16]〕

SUPERSEDED-OK result28c.json 前提。合成正控读数。〔[C17]〕

SUPERSEDED-OK OWNER_REPLY_WORDING_H11_20261224.txt 前提。面谈问题的原范围。〔[C18]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提。冻结权重替换和两种拆分。〔[C19]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 背景。签署附页。〔[C20]〕

SUPERSEDED-OK review0.py 工具。原稿及相邻回执核对。〔[C21]〕

SUPERSEDED-OK review0.txt 工具。原稿核对输出。〔[C22]〕

SUPERSEDED-OK read_registered.py 工具。原文定位。〔[C23]〕

SUPERSEDED-OK read_registered.txt 工具。原文核对输出。〔[C24]〕

SUPERSEDED-OK audit_window_student.py 工具。首次自算稿，数学手例后由分数版接替，保留首件。〔[C25]〕

SUPERSEDED-OK audit_window_student.txt 工具。首次输出，仅解释自检中的浮点差，已由分数版接替。〔[C26]〕

SUPERSEDED-OK diag_fraction.py 工具。自检原始量诊断。〔[C27]〕

SUPERSEDED-OK diag_fraction.txt 工具。逐例浮点与分数诊断输出。〔[C28]〕

SUPERSEDED-OK change_audit_window_student.txt 工具。分数版与旧稿差异，仅用于复现。〔[C29]〕

SUPERSEDED-OK audit_window_student_exact.py 工具。按窗数复算、交集边界、五折反例。〔[C30]〕

SUPERSEDED-OK audit_window_student_exact.txt 前提。分数版脚本的完整复算。〔[C31]〕

SUPERSEDED-OK paired_feature_ablation.py 工具。独立配对消融循环。〔[C32]〕

SUPERSEDED-OK inputs.json 工具。原始输入索引。〔[C33]〕

SUPERSEDED-OK paired_feature_ablation.txt 前提。新配对消融输出。〔[C34]〕

SUPERSEDED-OK same_imitation.py 工具。两种学生的精确例。〔[C35]〕

SUPERSEDED-OK same_imitation.txt 前提。枚举全部折点的输出。〔[C36]〕

SUPERSEDED-OK plot_speed_layers.py 工具。原表点值与区间绘图。〔[C37]〕

SUPERSEDED-OK plot_speed_layers.txt 工具。图的汇总值和来源。〔[C38]〕

SUPERSEDED-OK WOMD_speed_layers_20261228.png 背景。对应图件。〔[C39]〕

SUPERSEDED-OK speed_mix_check.py 背景。旧脚本只打印由十层合并的四行。〔[C40]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 背景。总表第六版仅供目录对照，不作新增结果来源。〔[C41]〕

SUPERSEDED-OK scan28.py 工具。本人会话工具输入扫描代码。〔[C42]〕

SUPERSEDED-OK scan28.txt 工具。本人会话扫描原记录。〔[C43]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_STUDENT_PASS_AND_DATASETS_20261228.md | 0e49f8ba0a2e3f147b6645ab5378404a493b5c5b533bde29e01fc1f579d9c6d1
C02 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
C03 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\PLAN_STUDENT_28C.md | 7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C05 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_check.txt | 1fe4e8bb805c5222ab442fc5714bcf075015daed0ba4900d201b8cab748246d6
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C08 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\speed_mix_check.txt | 31aed8a4913aac2d3bcc166287f73f8f0b88132528a555c91e79b7dc8c4d6e1e
C09 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C10 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 756a2cafd6838b2f634359d4970af5347655dea19d76663b6939d19170942420
C11 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C12 | sha | T5\cl_mainline_owner_20261224\OWNER_AGREE_MEMO_AND_RANGE_TABLE_20261224.txt | a186aaef64cf5140215f315fff04621a46d5408cd2a3aedc9e2cb5ed40c10d02
C13 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_student.py | 84b4c40f62d886fb97eda5a8be4feb4f2640a0c2a3d4509f53fd81d92ad9d3a8
C14 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C15 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C16 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C17 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\result28c.json | 322cf54240a3fb12a97276fb3d66be2ad9f1799d1b63c48d660deac77601f2a3
C18 | sha | T5\cl_mainline_owner_20261224\OWNER_REPLY_WORDING_H11_20261224.txt | efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4
C19 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C20 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C21 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\review0.py | b0a874f9365b5fd141c631fdad55d712a1b48a50359a17793a252bfe4905ccd3
C22 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\review0.txt | b83f2401b74e36458eac6cea3e4c7187ec2415b303b6bc4e44694553652e8330
C23 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\read_registered.py | 3b84d237195f705bb765a1236da9c27df4c9eab788114be19038875a7600f26b
C24 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\read_registered.txt | 703473b29af889afa896d6c2a606057744c284aebff9fb0493e0ab539cd9ddcd
C25 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\audit_window_student.py | 48b300dd390d9c73f37af5130982547ce8ec8063d127feac617ab9372560c610
C26 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\audit_window_student.txt | 07547aa87c50013dd30c88d97afe1f72a8a79366842fd2674403f28362c5bdbb
C27 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\diag_fraction.py | 7ecf23876e476885493675b4cfd30e72f3b47f86abed69b9b3eefbf73b82eac1
C28 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\diag_fraction.txt | a70e6fed0d8122368a09dc653ca7ece726f4143a85218cb57b7ad867433fe6ce
C29 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\change_audit_window_student.txt | 8c17cf69d6ab3a182fa7ff4d1d3f32fb3bfe896870b03872afff0d84f0052a3d
C30 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\audit_window_student_exact.py | ce5d6db0bc8d05696e12ab381a54b1ca0509024a106b5b503e5aad64164e4446
C31 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\audit_window_student_exact.txt | 4cfeeabe77cbd12892d5b7c61f4e5d54694d3f2ff1dc46c3c8397d7dd3ef20bf
C32 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\paired_feature_ablation.py | 2ce01272d9e2a2a02926232af67d14b18dae3c4b4e1e00bb39bfaec6d2f71bfd
C33 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\inputs.json | c4187b27d79f54ca4bd71c258dddddcc1a0d7d0f6075c47299c1c2e89cce51e3
C34 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\paired_feature_ablation.txt | 92b131ec001bf0c9ec318b2c1be4302c9441b507e49a3dc8f28cc0b8d9d3e422
C35 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\same_imitation.py | d107ab74f68d83e6d27a4d0009e8f38f7a77aabbd0b3f0dca1b53170b5b5cb82
C36 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\same_imitation.txt | 9c7f4d8d7ec6ffb085ed24021e92d1157794a71c885b18dbda9d828075153fa2
C37 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\plot_speed_layers.py | 2cfe7318b19a014280982a7110d902c322206b0f9c5dd477b96ccb08cd770033
C38 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\plot_speed_layers.txt | 4bc79ab0def37a4ad3030f2d62c5d60ec157d79a9f6198f56be0c75b7adecccd
C39 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\WOMD_speed_layers_20261228.png | cd6c32933d0ec4c091c09e4ac3845f7d3b396c0bc2e62c1974533b8994104607
C40 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\speed_mix_check.py | adb3a4050099fdcb7f899c5f9177d6e5716caa91448cdb7e06c01af315cbd422
C41 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C42 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\scan28.py | fd17ffb782f7ee0795d54915b06bc7605334eee899ebc84aae2f4151e537dff8
C43 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\records\scan28.txt | 433f4b922411cc531be0149d89f4b7222dbaf575696abbdcb65b9274d12ab266
N01 | nocode | 本轮本人交流、阅读和内部审阅范围。不授权任何执行。
N02 | nocode | 推演、反例、证据解释与科学建议。
```