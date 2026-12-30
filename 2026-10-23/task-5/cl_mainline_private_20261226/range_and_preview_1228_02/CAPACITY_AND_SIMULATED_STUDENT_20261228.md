# 哪些场景能换对象，模拟演练能检验学生的哪种损失

Tier 1 - 误把可替换资格当成共同的场景属性，或把模拟代价当成真实偏差，会改变稿件解释。可从原口径重建。〔[C01][C05][C07][N01]〕
Action: none

**两项都赞成。** 负责人已另行同意并授权转达，统筹确认收到。甲限 WOMD 与 nuPlan 开发集的获准历史输入，乙只搭原本另已获准的各格模拟演练。MTR WOMD 维持独立手续。本件为本人科学讨论稿，不作新授权，也不报告新一批实测结果。〔[C26][C35][N01]〕

## 一　可以先写硬的结论

同一批 WOMD 窗上，按 AutoBot 和 NDPNet 的可换资格分成三组。即便未拿到每窗对象数，速度低于 0.5 m/s 的占比也必然按这三组递增。数据来自原表 B3-2、H 补及其交集核对，低速定义沿三档表。〔[C03][C04][C15][C19][C20]〕

| 两模型资格 | 总窗数 | 低速窗数范围 | 低速占比约 | 依据 |
|---|---:|---:|---:|---|
| 都不能换 | 886 | 130–212 | 14.7%–23.9% | [C03][C15] |
| 仅 AutoBot 能换 | 1,725 | 463–614 | 26.8%–35.6% | [C03][C15] |
| 两者都能换 | 3,247 | 1,219–1,288 | 37.5%–39.7% | [C03][C15] |

原程序第 882 行取四格交集。AutoBot 4,972 个可换窗扣掉交集外的 1,725 个，等于 NDPNet 的全部 3,247 个可换窗。所以在这两格，嵌套有集合依据，不能仅由总数相等来推断第五格。我枚举两格各自低速人数上下界内的 5,810 对整数，未强求每一对能同时达到。两端组的低速占比至少相差 13.61 个百分点。上下界来自汇总计数，不能当成置信区间。〔[C03][C04][C15][C22][N02]〕

**对象数解释要加一项前提。** 如果截断前的有效周边对象池相同，且所有位内和位外配对均允许，单换数 Rₖ=K·max(N−K,0)。三组才分别对应 N≤14、15≤N≤31、N>31。对象数还受历史有效性、筛选范围和类型规则影响。其单调关系只针对这一个低速阈值，不能推广到每档均速、拥堵成因或急刹频度。上一稿把资格构成差笼统归到模型，确实遗漏了输入预算这一条可核机制。〔[C01][C03][C04][C12][C15][N02]〕

共同可换时 R₁₄−R₃₁=17(45−N)。N=32 时为 252 对 31，N=45 时两者各 434，N=46 时为 448 对 465。即使固定在同一批窗，搜索次数也会随预算和场景构成变化。稿件中应把覆盖范围与可供择优的动作数分开讨论。图见[可换资格和单换数](scope_and_capacity.png)。〔[C15][C22][C23][C24][C25][N02]〕

甲有两种不同的结果值得区分。若急减速等场景在全窗已少，主要限制在样本覆盖。若全窗不少、进入某格可替换集却少，需说明模型输入预算及候选定义怎样筛掉了它们。至少同时给各组场景数、可换数和缺失数。对象数轴原已列为单项，本次扩为分组。另把同一现象在可换窗中的频度和该现象中能换的比例分开。只用锚点及之前，nuPlan 不套用 WOMD 的预算。后续若要判断 S−N6 是否随动态强度改变，仍需单独的效应比较。〔[C05][C06][C21][C26][C35][N02]〕

## 二　后七层的异质性

我重建了作者的两个检验。每层标准误暂用原配对区间宽度除以 3.92，假定独立正态及方差固定。Q 是七层等均值的逆方差加权检验。扫描量是后七层六个连续切点中按窗数加权的两组均值差的最大绝对标准化值。两种检验问法不同，第二项不能称作对第一项 p 值的多重校正。〔[C03][C15][C16][C17][C22][N02]〕

| 模型 | Q，6 自由度 | 近似 p | 重现原 2 万次扫描 | 独立 100 万次扫描 | 依据 |
|---|---:|---:|---:|---:|---|
| AutoBot | 19.127 | 0.00395 | 0.0029 | 0.002396 | [C15][C17] |
| NDPNet | 4.131 | 0.6590 | 0.7087 | 0.705699 | [C15][C17] |

AutoBot 最强切点在第四至七层与最高三层之间，后者的 S−CG 比前者高 13.591 毫米。该模型有值得报告的探索性反转迹象。原表是逐层重抽分位带，分层窗不重叠有助于固定预测下的近似，但不能把带宽当成已知方差，或保证重新训练时各层独立。扫描只涵盖固定后七层的六个切点。假设所有标准误同时放大 25%，Q 的近似 p 变成 0.0568，说明结论依赖所用近似。该倍数只为敏感性示例，没有估计实际放大量。〔[C03][C04][C15][N02]〕

第九版第 91 行定的是甲、乙、丙三行的分段描述，不能替代此处全窗 S−CG 的组间比较。若论文要正式强调反转，宜先获得同一抽号下直接计算的组间差，保留读后性质。也不能据两格 p 值分处两侧推出模型之间不同。〔[C08][C15][N02]〕

## 三　四个诊断数如何使用

按原 28C 的记号，B 为底、V 为底加本窗、J 为底加学生、F 为把 V 内的 S 换成学生动作并沿用 V 的权重，均为误差。四个数为相对猜零的折外模仿平方误差降幅、(B−J)/(B−V)、丁=J−V、F−V。先按所报的窗、种子和帧口径汇总再取比。模仿分母为零、恢复分母不正时相应比值缺失。小正分母也要连同既有的甲行一起读，不把恢复限制到 0 与 1 之间。〔[C07][C08][C09][C10][C11][C26][N02]〕

已有两笔差可直接得到 J−F=丁−(F−V)。正值说明换成学生后再配权在该评估组继续增加误差，负值说明重配挽回一部分。这个恒等式不增加拟合。仅看最后赔多少，可能误把重配不稳归到学生没学会。〔[C08][C09][C11][N02]〕

**恢复界的范围。** 对 B−V>0，设 α 是 V 给 S 的系数，d 是 S 与学生的逐帧位移差。相同支持和同一权重下，三角不等式给出〔[C09][C11][N02]〕

> 固定权重恢复 = 1−(F−V)/(B−V) ≥ 1−√平均‖αd‖²/(B−V)。  
> 折外重配恢复 = 固定权重恢复 − (J−F)/(B−V)。〔[C09][N02]〕

在底不动、目标被 S 完全命中、系数为 1、开窗每帧等长且比例为 m、平方误差比为 r 时，第一行化为 1−√(r/m)。它也适用于在同批评价样本上能够取原权重的最优值。原复算代码注释注明 V=0，正文只写底不动、步长相同，条件有遗漏。即使满足 V=0，正式折外重配也不能假定 J≤F。〔[C01][C08][C15][C16][N02]〕

**反例。** 各折、各组开窗率相同，开窗 S 与目标都为 1，关窗均为 0。学生在两折开窗预测 1+√0.1，在另三折预测 1−√0.1。各类型的预测对重新选择训练折保持不变。学生在关窗也为 0。五折等大，直接修正全零。固定原系数的恢复为 68.38%。留出高估折时，其余四折选约 1.4625，留出低估折时选约 0.7597，两者都放大留出误差。逐个枚举绝对值损失的折点，重配后只恢复 34.17%。m 取 75% 与 35% 都一样。这是对代数保证的反例，未假定任何真实格已有此行为。〔[C15][C22][N02]〕

**第二个限制。** 当 S 不是完美目标时，即便在总体上最优重配也没有原来的保证。例中 51% 目标为 1、49% 为 0，S 恒为 1，学生对应预测 1−√0.1 与 1+√0.1。平方误差降幅为 90%，最优 S 系数为 1，学生系数为 0。B、V、J 依次为 0.51、0.49、0.51，恢复恰为零。〔[C15][C22][N02]〕

**模拟参照不当作零点。** 原 MTR 演练以 06 的 S0 为锚，三颗共用一份模拟目标。仅植入直接修正信号时，方向用 36 个特征构造，部分格的主输入却为去除六个分数及差距的 29 列。对其他种子，还可能叠加本颗与锚点预测之差。生成式没有显式用菜单挑动作，仍不足以保证给定该学生输入后菜单与目标条件独立。因此四个数可以说明真实输入结构下的指定模拟表现，不得从真实丁行中减去模拟丁行，也不能将其定成第二道验收线。各格采用什么输入与锚点应按原演练实际定义解释。〔[C07][C11][C12][C13][C14][C15][N02]〕

**一处口径更正。** 表 H 补的 0.7884 和 0.3174 仅为最小菜单档。用整表三档窗数还原，AutoBot 约 76.94%，NDPNet 约 43.62%，Wayformer 约 35.17%。Wayformer 的计算程序第 503–505 行用增量非零作代理，不能视为已核的实际门标记。模仿降幅可以比较同口径的复现程度，不能按它给模型的恢复能力排序。〔[C03][C04][C15][N02]〕

## 复核范围

第零步初查无编号回执，其对应的是上一摘要的拒收版本。保留该输出，另核同名编号 2 的回执，原稿摘要、末行和指定版本一致。没有修改来稿。仅使用已交内部汇总、程序与合成反例，未接站或打开真实逐窗记录、标签和留出数据。没有将私人稿外发。〔[C01][C02][C29][C30][C31][C32][C33][C34][N01]〕

命令为本机 Python -B -u，数值环境、种子、检查项与原始输出见相邻记录。会话扫描自本次请求至第 29643 行，31 条工具输入。词面命中两处是查询工具名称和说明。另手工列明本轮实际代转一次，只向原统筹发负责人决定与范围。扫描后核对这次通信接收状态，保存转达与确认，完成本稿文证核验和回复。〔[C15][C22][C26][C27][C28][C35][N01]〕

## 前提、背景和工具索引

SUPERSEDED-OK JUDGEMENT_CODEX_RANGE_AND_PREVIEW_20261228.md 来稿及所提读法。〔[C01]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_CODEX_RANGE_AND_PREVIEW_20261228_2.txt 对应本稿摘要的第二张回执。〔[C02]〕

SUPERSEDED-OK B3_ITEM4B_SPEED_LAYERS_R2_20261226.md 乙部原表，窗口、菜单、出手率和速度区间。〔[C03]〕

SUPERSEDED-OK b2_item4b_01.py 乙部计算程序，交集、代理字段及分位带。〔[C04]〕

SUPERSEDED-OK NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md 初始范围表的指标和时点。〔[C05]〕

SUPERSEDED-OK OWNER_REPLY_WORDING_H11_20261224.txt 面谈问题只涉及 S 与 N6 分场景比较。〔[C06]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版第 90 行的模拟安排。〔[C07]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 补充 02 第九版，学生与各行定义。〔[C08]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 补充 03 第十六版，同权重替换。〔[C09]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 签署附页，范围及优先次序。〔[C10]〕

SUPERSEDED-OK PLAN_STUDENT_28C.md 28C 的学生及恢复定义。〔[C11]〕

SUPERSEDED-OK WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md 主视图与单换计数定义，限合同适用格。〔[C12]〕

SUPERSEDED-OK DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md 首演模拟真值的来源与信号说明。〔[C13]〕

SUPERSEDED-OK PLAN_DIGEST_r2_231601.txt 仅引用第 2 行的模拟生成程序身份，代码已静态核对。〔[C14]〕

SUPERSEDED-OK capacity_review.txt 本轮独立复算原始记录，含模拟程序摘要及反例。〔[C15]〕

SUPERSEDED-OK crowding_check.py 原稿所附近似算法与假设。〔[C16]〕

SUPERSEDED-OK crowding_check.txt 原稿所附计数及近似值。〔[C17]〕

SUPERSEDED-OK prior_ablation_check.txt 原稿的三批特征消融，仅作背景。〔[C18]〕

SUPERSEDED-OK STUDENT_RANGE_OPINION_20261228.md 上轮自己复算的十层汇总，沿用分母。〔[C19]〕

SUPERSEDED-OK cl240_core.py 既有速度切点源码。〔[C20]〕

SUPERSEDED-OK AUX_REGISTER_20261228_r3.md A04 旧登记的范围背景。〔[C21]〕

SUPERSEDED-OK capacity_review.py 本次复算和 100 万次模拟程序。〔[C22]〕

SUPERSEDED-OK scope_plot.py 画图程序。〔[C23]〕

SUPERSEDED-OK scope_plot.txt 绘图记录。〔[C24]〕

SUPERSEDED-OK scope_and_capacity.png 双图。〔[C25]〕

SUPERSEDED-OK owner_relay.txt 本轮原话代转和送达编号，非派发件。〔[C26]〕

SUPERSEDED-OK scan_current.py 本次扫描程序。〔[C27]〕

SUPERSEDED-OK scan_current.txt 本次扫描原始输出。〔[C28]〕

SUPERSEDED-OK source.py 首查默认回执名，已被编号核对替代，保留过程。〔[C29]〕

SUPERSEDED-OK source.txt 首次输出只解释旧稿回执，已由编号回执替代。〔[C30]〕

SUPERSEDED-OK receipt_status.py 同题回执并列查询。〔[C31]〕

SUPERSEDED-OK receipt_status.txt 并列诊断，保留首次拒收的旧稿摘要。〔[C32]〕

SUPERSEDED-OK source_receipt_2.py 编号回执与指定摘要的身份核对。〔[C33]〕

SUPERSEDED-OK source_receipt_2.txt 指定原稿及其回执核对输出。〔[C34]〕

SUPERSEDED-OK coord_status.txt 仅本次转达的统筹回应，不作执行凭据。〔[C35]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_RANGE_AND_PREVIEW_20261228.md | dcfe90e9f3acbcb4d8a60cfdca0642480e5793f7e01aa62f51937da8a393b200
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_CODEX_RANGE_AND_PREVIEW_20261228_2.txt | 8beeadab29b0234b10cb8d4efa6e69e1afb050b5e26e6274a01d6356187b98ae
C03 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C04 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C05 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C06 | sha | T5\cl_mainline_owner_20261224\OWNER_REPLY_WORDING_H11_20261224.txt | efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C08 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C09 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C10 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C11 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\PLAN_STUDENT_28C.md | 7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\PLAN_DIGEST_r2_231601.txt | 77c813352cdcb307d5870a957df05a14dc3bf1715eff31b28a3903416cad15e4
C15 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\capacity_review.txt | af0807dd55f487125ea393b324770a02c9fcf2520b5640fa0cca9a3d793d2a87
C16 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.py | 4834a0a5637a354035b85f24136689c093d9ee94f47e1b5cae625483c1c595c4
C17 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 367ed6e3b1ae17714dd4618aa76cf1f79f9ad7576ecd8e4e880d012d996d6792
C18 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\prior_ablation_check.txt | d95870385122af5b41890a17a4081611e92a8cd8bf6199ebd92f919fbb5b886b
C19 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\STUDENT_RANGE_OPINION_20261228.md | a0d91ff07555ec20dcd843338cc7f5007b27a409fafa60f913b392d3cc41c4f9
C20 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001
C22 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\capacity_review.py | 0c4074318172ee18eb537862804f7de447aacaa1510ff7a2037add2a4f5cb683
C23 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\scope_plot.py | bc4661be440e93a49d742bb887a0d8ee5aa4ddba17928b4f1defa4dc0e1dad42
C24 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\scope_plot.txt | dd682e61e4ff8c6c2913b8ceb9c5ec064685896a6c24e1e3975e58932aade5e1
C25 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\scope_and_capacity.png | 039c2539a82da361dc550c2d0fb3f86f4595ff568f0997a0965bf9b72b202b41
C26 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\owner_relay.txt | 9a78020bd49a56d292c89bc0183bf4d49018f4c607fb1b80b67a134e960dcac7
C27 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\scan_current.py | 3203217d94e7c609bbf5b5afe9c53d4c14a95960ba13b031ee7cc44b59c32cfa
C28 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\scan_current.txt | 96ccfbed712b98f30ebff1e385cf5ee02a025a2d5ceacee44cafcb99c09fbd11
C29 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\source.py | 960ae1b57df5b8c88c9b8dcdbbac11dacc2201edf613d37c79d8da9b85e5f184
C30 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\source.txt | 6a96aa1f43333fd2aa6706af2d00e5674fb865ad57dd0f12254a28933c0922f2
C31 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\receipt_status.py | 85005ce94a731a39afffce9de218ea3856288aadf347f48e0d99c6396227a8ac
C32 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\receipt_status.txt | 7de18d4a0dc86fc42d6dc78a0f3b08ec1d4bd227056d6ee88339c54cbd8427f9
C33 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\source_receipt_2.py | 7b0c6da78358a046e22b5a087bab7292145445fd07b63d360d287aec5500b402
C34 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\source_receipt_2.txt | 6e41111d20408487ff174d05c73d8705fca8f751e672a8932f9ca74e37c76039
C35 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\records\coord_status.txt | c0159194d12244f34c6a522aa414840379d2f7accf15f460fa090809927f77d1
N01 | nocode | 内部意见、负责人原答与本轮阅读范围。不另发执行许可。
N02 | nocode | 独立推导、反例及统计解释。
```