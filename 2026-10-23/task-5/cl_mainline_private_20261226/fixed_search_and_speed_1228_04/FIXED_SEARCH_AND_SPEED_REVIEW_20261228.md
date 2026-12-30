# 固定抽取次数后还有多少事后空间，怎样比较拥挤场景

Tier 1 - 误用分母或错配场景会改变论文判断。可从现有审定材料和本轮合成计算复核。〔[C26][C27][N01]〕
Action: none

内部科学意见。按 research-core 与 research-analysis 复核，采用第 07 版工作规则。输入为用户指定的过门稿、已交汇总和程序文本。只在本机写独立推导、验算输出和配图。无新增实测、主读变更或取数指令。〔[C11][C26][C27][C44][N01]〕

**建议做四表，优先给共同窗的分母。** 固定查候选的次数后，各模型的毫米差距仍在。我收回把这种差距直接写成模型间选择空间差异的提法。相对误差的占比接近是可检验假说，值得说明何时出现、何时消失。〔[C18][C26][C29][N02]〕

## 一　三个比值要一起看

每窗以原生输出为起点。E 是原生误差，H 是可不换的完整菜单事后最佳改善，Hₘ 是均匀不放回地抽至多 m 条、允许不换时的期望最佳改善。下表用已交均值复算。表内毫米均指每个可换窗。比例均为先汇总再相除，Hₘ/E 也就是按原生误差加权的改善比例，不能读成典型窗的百分比。〔[C01][C04][C28][C29][C45][N02]〕

| 模型 | 各自可换窗 | E 毫米 | H₁₅ 毫米 | H₁₅/E | H/E | H₁₅/H | 根据 |
|---|---:|---:|---:|---:|---:|---:|---|
| NDPNet | 3,247 | 229.239 | 34.832 | 15.19% | 28.68% | 52.98% | 〔[C01][C29]〕 |
| AutoBot | 4,972 | 362.704 | 55.728 | 15.36% | 24.40% | 62.98% | 〔[C01][C29]〕 |
| Wayformer | 3,247 | 251.879 | 41.428 | 16.45% | 31.64% | 51.98% | 〔[C01][C29]〕 |

H₁₅/E = (H/E) × (H₁₅/H)。AutoBot 相对 NDPNet 的完整占比低 4.282 个百分点，抽取保留率高约 10 个百分点。以 NDPNet 为起点，先换完整占比，再换保留率，两步为 −2.269、+2.439 个百分点，合计只多 0.170 个百分点。这是按指定次序拆的算术，不能归因于架构。AutoBot 有长度仅 14 的菜单，还包括 1,725 个另两者无法换的窗。〔[C01][C29][C45][N02]〕

抽 1、3、7、15 条时，三格占比的最大值除以最小值为 1.234、1.129、1.087、1.082。占比极差却从 0.567 升到 1.253 个百分点。完整菜单的倍数为 1.297。即使只看已经同窗的 Wayformer 与 NDPNet，抽 15 条和完整菜单的占比点差也分别为 1.253、2.961 个百分点。没有共同重抽的差值带，不能说等同，也无法声称差异可靠。没有事前的实用容差，直接报差的大小和范围。〔[C01][C29][C42][N02]〕

我建议检验在同样的窗上，误差较大是否足以解释固定次数的毫米差，而完整菜单的占比与有限抽取的保留率又是否抵消。若共同窗上仍出现两项反向、乘积接近，就有一条可放进审计一的观察。若乘积拉开，保留每个模型的曲线，撤回“固定预算下相近”的概括。〔[C26][C29][N02]〕

## 二　粗速度档内同向，也可能完全来自细层构成

沿已报的各模型低三层与其余七层，保持两段内的均值，低三层比重增加 10 个百分点时，S 相对 N6 的差在 AutoBot 上约减 0.365 毫米，NDPNet 上约增 0.110 毫米。换成 CG 则分别增 0.900、0.166 毫米。这里低三层是各格自己的速度层，不能直接等同于物理速度小于 0.5 m/s。〔[C01][C03][C16][C29][N02]〕

仅改变两段比例，连本模型的三个菜单档点值也配不齐。AutoBot 最大档的 3.644 高于任一段允许的均值上沿 2.524。NDPNet 中档的 0.255 低于任一段允许的下沿 0.574，最大档的 1.661 也超过把低三层全部放入该档后允许的约 1.609。已计原表舍入。这个排除只针对两段均值在各菜单档严格不变的描述模型，不是统计检验。〔[C01][C03][C28][C29][N02]〕

**反例，交叉窗数全部为合成。** 我固定 NDPNet 十层的可换窗数和从已交表还原的 S−N6 均值。把每个细层内所有菜单档的均值设成相同，再在低、中、高速三列内分配整数窗数。每个菜单档都几乎是同样的粗速度构成，且 v3 到 v5 合计仍为 +1.117 毫米。〔[C03][C30][C31][N02]〕

| 菜单档 | 低速 | 中速 | 高速 | S−N6 毫米 | 根据 |
|---|---:|---:|---:|---:|---|
| 最小 | 433 | 282 | 418 | 0.831 | 〔[C31]〕 |
| 中间 | 409 | 266 | 396 | 0.255 | 〔[C31]〕 |
| 最大 | 398 | 259 | 386 | 1.661 | 〔[C31]〕 |

最大减最小在三个物理速度档内各为 +0.737、+1.610、+0.405 毫米，按共同速度构成加权是 +0.831 毫米。十层内每一项都是零。反例同时满足上述已印均值与计数，未拟合原逐窗分布、原区间和其他臂。它解释为什么只交三乘三计数和三个档内差，还不足以声称排除了车速。〔[C30][C31][C42][N02]〕

## 三　四张表各回答一件事

**范围与依据。** 12 月 26 日的原程序有各臂评分、误差、替换个数及随机抽取成绩。AutoBot 的共同窗分支只列 H、W4、W2、W1。原程序还载入了 DenseTNT，不能照原入口把四格全开。建议单独派生三格程序，只沿原域既有评分和获准历史量做事后汇总。28E 限本机合成和计数，不能据此复用实存评分。原跑 80.5 秒只说明旧流程开销，新增比例带、配对及身份核对没有计时。〔[C03][C04][C08][C09][C10][C11][C47][C49][C50][C51][C55][N02]〕

**表一，先定场景。** 5,858 窗中核三模型实际可换标志和共同交集。按锚点截断前非自车对象数分 ≤14、15–31、>31，末档再分 32–44、45–64、≥65，与车速低于 0.5、0.5 至不足 5、至少 5 m/s 交叉。原程序可利用在列非自车数加窗外数。要先核它与所称对象池的关系，未证同池便标参考池。保留缺速与未知资格。能复用原计数就不重复。此表不替代急刹、转向与近距的范围表。〔[C04][C10][C11][C14][C15][C16][C46][N02]〕

**表二，共同窗上的搜索。** 用实际场景键、资格交集和过门颗，旧表对应 3,247 窗。在共同窗总体及三个细对象档内按同一支持重报 E、H、H₁、H₃、H₇、H₁₅，附相对 E 的比例、成对跨模型百分点差。保留 H₁₅/H 以解释抵消。每次重抽都重新算分子、分母和差，分母无效按原规则留缺。若另表未就绪，优先交这张。〔[C01][C04][C29][C48][C49][C51][N02]〕

**表三，同速的差。** 在同一批共同窗，最挤定义为 ≥65，最空为 32–44。两个对照分别比较 S−CG(F0) 与 S−N6，正值表示 S 好。对每一模型和每个速度层，先算最挤档均值减最空档均值，再按全部共同窗含中间档的固定速度层权重加总。并列同一支持上的未调整差。不能直接用 AutoBot 原最小档，它恰在共同窗外。〔[C01][C03][C14][C29][C50][N02]〕

三档作主描述，以同一组场景的 NDPNet 外折十层复查。它是统一的外部场景分组。Wayformer 自己的拟合速度在条件四仍停，不能将场景分组说成已还原其拟合分层。正权重层缺少任一端时，全支持的目标未定。列明缺层、覆盖，若只描述有重叠的层，另标支持和归一后的权重。两种调整方向冲突则保留分歧。〔[C03][C12][C13][C31][C52][C53][N02]〕

**表四，三个固定系统的平均。** 每窗先按原口径平均过门颗，每次沿同一张 20,000 行场景重抽表在三格和两种对照上同步抽取。各档重算条件均值，沿同一目标分布加权，再在抽次内对三格等权。分别给两种对照的名义 95% 带。不能平均三条带的端点。先前 2.302 毫米混用了不同人群的原分档。即便沿旧分档作近似敏感性计算，相关系数从 0 换成 0.3 就能让下端从 +0.193 变为 −0.235 毫米。这里未量真实相关，也不将模拟中的区间放宽倍数套用到真实格。〔[C01][C03][C17][C29][C54][N02]〕

**读法。** 合并下端高于零且敏感性一致，最多支持“这三个已训练系统平均而言，在所选速度构成下，S 相对指定修正的优势在高对象数档更大”。检查分格方向后再决定能否说同向。带含零就报幅度和不确定性，反向就按实写。对照在拥挤窗中变弱也会产生正差。不能写查候选的因果效果、激烈驾驶的效果、五模型普遍规律或各架构彼此不同。〔[C14][C15][C17][C29][C31][N02]〕

## 四　附录，最后一倍的边界

假设每窗恰 930 条。把截为非负、降序排列的收益作相邻差 dₖ，末尾接零。抽 m 条择优的均值为各 dₖ 的均值乘以命中前 k 条的概率再求和，概率为 1−C(930−k,m)/C(930,m)。以抽 1、3、7、15 条和完整菜单的五个均值约束这 930 个非负数，最小化抽 465 条的均值。〔[C04][C26][C32][C33][N02]〕

NDPNet 的打印均值下，原始可行解与对偶下界都给 56.49518 毫米，有理数逐项核了所有约束。最后一倍相对半份至多增 16.36922%，计入各均值 0.0005 毫米的打印误差后安全上界为 16.413%。31.4% 是有效的宽界。增长可接近零。严格为零要求所有非零间距在 k≥466，继而单抽占完整比例至少 466/930，与约 0.08466 不符。〔[C26][C32][C33][N02]〕

真实菜单长短不一。按每档最小菜单长先抽子集，令 J 为入选的前 k 项数，则小预算命中率仍可由子集的超几何概率平均表示。向上取整抽半份的命中率至少为 1−2⁻ᵏ，也至少为 1−2^(-max(1,J))。结合各档 H 和小预算均值给出保守界。NDPNet、AutoBot、Wayformer 各为 40.311%、53.414%、41.444%，不保证紧，更不是实测增幅。以上仅为界的推演，不建议为此加一次计算。〔[C01][C34][C35][N02]〕

## 核对范围和复现

第零步核指定稿和回执，复算用原表 B、E、H 与速度层表，按作用列在下方。程序核到实际字段与原范围约束，未核新的现场状态，未开逐窗、真值、封存物或受限原产物。旧数据来源核对与过门稿核对结果相容，新增成绩分析须另批。〔[C01][C03][C11][C21][C22][C26][C27][C37][C39][N01]〕

本轮本机计算均先写脚本再记摘要，用 python -B -u 加对应脚本路径，输出在本目录 records 的同名文本。复算基于已打印精度，构造与界为确定性计算，软件版本见输出。配图已看成图，左图为已交边际，右图是反例。没有新增实验或实物验收。本稿只供内部讨论。〔[C28][C29][C30][C31][C32][C33][C34][C35][C40][C41][C42][N01]〕

扫描仅限本会话第 30157 至 30454 行，共 36 个工具输入，原样留在 records 的 scan_current.txt。截点内的发送字样是查询工具说明。截点后的复核稿编写、静态回看、核验和本轮授权状态单列，扫描不证明跨会话交付。未执行破坏性操作或接站。〔[C43][C44][N01]〕

## 前提、背景与工具逐件索引

SUPERSEDED-OK B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md 前提，原表 B、E、H 和重抽口径，支持第一至四节。仅绑定本次核对的原版本。〔[C01]〕

SUPERSEDED-OK b2_item4_03.py 背景，前批菜单计算。仅绑定本次核对的原版本。〔[C02]〕

SUPERSEDED-OK B3_ITEM4B_SPEED_LAYERS_R2_20261226.md 前提，速度层、已有速度核对与原耗时，支持第二、三节。仅绑定本次核对的原版本。〔[C03]〕

SUPERSEDED-OK b2_item4b_01.py 前提，正式汇总的列、分组及停点，支持第一、三、四节。仅绑定本次核对的原版本。〔[C04]〕

SUPERSEDED-OK scale_and_mix_check.py 背景，来稿的复算方法。仅绑定本次核对的原版本。〔[C05]〕

SUPERSEDED-OK scale_and_mix_check.txt 背景，来稿的比例与速度结果。仅绑定本次核对的原版本。〔[C06]〕

SUPERSEDED-OK main_comparator_mix.txt 背景，来稿对 CG 的计算。仅绑定本次核对的原版本。〔[C07]〕

SUPERSEDED-OK HANDOFF_A04_28D.md 前提，范围表的合成边界，支持第三节。仅绑定本次核对的原版本。〔[C08]〕

SUPERSEDED-OK HANDOFF_COUNTS_28E.md 前提，增量的合成范围，支持第三节。仅绑定本次核对的原版本。〔[C09]〕

SUPERSEDED-OK owner_relay30.txt 前提，历史计数与诊断许可，支持第三节。仅绑定本次核对的原版本。〔[C10]〕

SUPERSEDED-OK DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md 前提，前单禁止收益及新增实读，支持第三节。仅绑定本次核对的原版本。〔[C11]〕

SUPERSEDED-OK ORDER_TONGCHOU_B2_GATE_ANSWERS_R4_20261226.md 前提，原速度作业范围，支持第三节。仅绑定本次核对的原版本。〔[C12]〕

SUPERSEDED-OK NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md 前提，模型自己速度的条件四和替代限制，支持第三节。仅绑定本次核对的原版本。〔[C13]〕

SUPERSEDED-OK OWNER_REPLY_WORDING_H11_20261224.txt 前提，原假说的对照，支持第三节。仅绑定本次核对的原版本。〔[C14]〕

SUPERSEDED-OK NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md 背景，原范围表目的。仅绑定本次核对的原版本。〔[C15]〕

SUPERSEDED-OK cl240_core.py 前提，锚速三档，支持第二、三节。仅绑定本次核对的原版本。〔[C16]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提，交叉拟合宽度模拟的边界，支持第三节。仅绑定本次核对的原版本。〔[C17]〕

SUPERSEDED-OK MENU_BUDGET_AND_SPEED_20261228.md 背景，上一轮意见，第一节更正其概括。仅绑定本次核对的原版本。〔[C18]〕

SUPERSEDED-OK examples.txt 背景，旧合成例供比对。仅绑定本次核对的原版本。〔[C19]〕

SUPERSEDED-OK calc.txt 背景，旧预算与速度推算。仅绑定本次核对的原版本。〔[C20]〕

SUPERSEDED-OK CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt 前提，原菜单表文证，支持第一节。仅绑定本次核对的原版本。〔[C21]〕

SUPERSEDED-OK CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt 前提，速度表文证，支持第二节。仅绑定本次核对的原版本。〔[C22]〕

SUPERSEDED-OK CLAIMS_HANDOFF_A04_28D.txt 背景，范围表交接核验。仅绑定本次核对的原版本。〔[C23]〕

SUPERSEDED-OK CLAIMS_HANDOFF_COUNTS_28E.txt 背景，增量交接核验。仅绑定本次核对的原版本。〔[C24]〕

SUPERSEDED-OK CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt 前提，前单范围核验，支持第三节。仅绑定本次核对的原版本。〔[C25]〕

SUPERSEDED-OK JUDGEMENT_CODEX_FIXED_SEARCH_AND_SPEED_20261228.md 前提，用户指定的过门稿，支持全稿。仅绑定本次核对的原版本。〔[C26]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_CODEX_FIXED_SEARCH_AND_SPEED_20261228.txt 前提，用户稿核验回执，支持核对范围。仅绑定本次核对的原版本。〔[C27]〕

SUPERSEDED-OK review.py 工具，均值、比例、两层混合及配对敏感性复算。仅绑定本次核对的原版本。〔[C28]〕

SUPERSEDED-OK review.txt 前提，第一、二、三节的复算原样输出。仅绑定本次核对的原版本。〔[C29]〕

SUPERSEDED-OK layer_example.py 工具，在既有边际下构造整数交叉表。仅绑定本次核对的原版本。〔[C30]〕

SUPERSEDED-OK layer_example.txt 前提，第二节合成反例的支持和结果。仅绑定本次核对的原版本。〔[C31]〕

SUPERSEDED-OK moments.py 工具，等长菜单原始及对偶可行性。仅绑定本次核对的原版本。〔[C32]〕

SUPERSEDED-OK moments.txt 前提，第四节等长菜单的有理数核对。仅绑定本次核对的原版本。〔[C33]〕

SUPERSEDED-OK real_menu_bound.py 工具，实际菜单长度混合的保守上界。仅绑定本次核对的原版本。〔[C34]〕

SUPERSEDED-OK real_menu_bound.txt 前提，第四节变长菜单的核对。仅绑定本次核对的原版本。〔[C35]〕

SUPERSEDED-OK source.py 工具，指定稿及回执核对。仅绑定本次核对的原版本。〔[C36]〕

SUPERSEDED-OK source.txt 前提，指定稿及回执核对记录。仅绑定本次核对的原版本。〔[C37]〕

SUPERSEDED-OK bindings.py 工具，来源绑定。仅绑定本次核对的原版本。〔[C38]〕

SUPERSEDED-OK bindings.txt 前提，原交付物与程序的绑定记录。仅绑定本次核对的原版本。〔[C39]〕

SUPERSEDED-OK figure.py 工具，配图生成。仅绑定本次核对的原版本。〔[C40]〕

SUPERSEDED-OK figure.txt 前提，输入和图值记录。仅绑定本次核对的原版本。〔[C41]〕

SUPERSEDED-OK fixed_search_speed.png 前提，实测边际和合成反例分图展示。仅绑定本次核对的原版本。〔[C42]〕

SUPERSEDED-OK scan_current.py 工具，本会话记录词法扫描。仅绑定本次核对的原版本。〔[C43]〕

SUPERSEDED-OK scan_current.txt 前提，本轮工具记录范围及两项技能摘要。仅绑定本次核对的原版本。〔[C44]〕

```claims
C01 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C02 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C03 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C04 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C05 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.py | f01b4c28565b15df273758ecc754c8d96123d81069d2262148912bb3b01443b2
C06 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | a31fa182a54fb8973d76bf9f23cb9f15ec2286e0501c8c6258ffe71529875ae8
C07 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\main_comparator_mix.txt | 7eb9f552d23f1ff8038d355177dfd11f386b0c9f6c609ac8609b7bc1fb15827c
C08 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C09 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C10 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\owner_relay30.txt | 36eb1f00a1670e458c0df9f4da72ec0baac5529f8b158c74884af33a26f5b4f0
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f
C12 | sha | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_GATE_ANSWERS_R4_20261226.md | 6efd7aef545a2cc71afdbd47ce2a360c0df90199f4373cbe0c7dbba09f549149
C13 | sha | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md | c3340fe4bf25f79d2b14db608d09002985baaedb3818c63515e77eea04877295
C14 | sha | T5\cl_mainline_owner_20261224\OWNER_REPLY_WORDING_H11_20261224.txt | efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4
C15 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C16 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C17 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C18 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\MENU_BUDGET_AND_SPEED_20261228.md | 7986049ba56735014d7dfe11e3ed62daf642929347426ea40ae452b21cb2fb3d
C19 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\examples.txt | ef102f2f167b8624beaf40973ec9d6296480494fe5abb043933931de0a569158
C20 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\calc.txt | d28de3503e6daa30864ca0374b597957795573cdb8a3ff6d9144747130c52dc0
C21 | sha | T5\cl1329_keyan11\b2_1226\deliv\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt | 7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f
C22 | sha | T5\cl1329_keyan11\b2_1226\deliv3\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3
C23 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C24 | sha | T5\cl1329_keyan11\range_a04_28e\CLAIMS_HANDOFF_COUNTS_28E.txt | ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt | 74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4
C26 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_FIXED_SEARCH_AND_SPEED_20261228.md | 652959101ad6bcdfc96b323c747059f419391f4287f9faff86d3cd07c53f9bef
C27 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_CODEX_FIXED_SEARCH_AND_SPEED_20261228.txt | 83b412af8ff8c46da1b9c8e8b7b46d663a67e1fe234eb7e26c174de1999018fe
C28 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\review.py | 71ed63168d0b3cdb317b67284a7a79b2288d076e0899bb5b89a07eb570d087ea
C29 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\review.txt | d79880459a7d487f2d51572aa12923dcfc7704ffab20013bf555658ff1e40911
C30 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\layer_example.py | dabde0a63a8f35b8da5e8c240167427e59bcd91c144e9e3b31467d5318b4dcff
C31 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\layer_example.txt | f1442ecbb56153483c549015c51c770d8806d484265abf86a54df5e442d549f6
C32 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\moments.py | faedd3507da00bf9c6767d1d56dd0d9516cb834b08b901ac7eedf5a78815903d
C33 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\moments.txt | d0465d1f90a1de1cf4a1911bb40e2fb0a728af3ed15df2881e0db9b3ba41de72
C34 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\real_menu_bound.py | 70562ceca59b3a272480805594d68fd834959365df0aef540d5858e030ba6c8f
C35 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\real_menu_bound.txt | ab6a8a99bb410490dc88db29239ff008964c98f3dff5a5d8515e9f7968500a51
C36 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\source.py | ab42310b1db67215266429636dc899fc0595ac764cc6bb54eabc66c12fd62b0c
C37 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\source.txt | 173ddc82ee6c1f93cdd1238c1a84b7a4f8f8d4169be340a143729db40a7c1d5e
C38 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\bindings.py | 00278645abf04137d802156a302d6cace28e0bc349e8b064b71d83d00a98b802
C39 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\bindings.txt | 9d11199fc9b5cbc23bf16e97edf1d3bd5ccbb5935f48b35846624764a310a620
C40 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\figure.py | 7a6e4d3c95976be61c1cddfcbad16df33776593d68cbc7d2131a073a44e348ff
C41 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\figure.txt | 168ad3cdc3e0e495c1ede43915d969a05a0fd7b2b98dab070d74b0b6bec85e19
C42 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\fixed_search_speed.png | 675d7746d5d50cdc45c061a733b86d72f95fa227d01494b4c9f40602353746d5
C43 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\scan_current.py | 6a82146fa74da78038eea0dbb763ed0b4899e46591682a5c80afd3a2fe2d4b05
C44 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\scan_current.txt | ad5c1e365a266ca000ff2433f462ff7d09f39c84ef6c49218b0068b670ce9c79
C45 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 175 | contains "if m >= N"
C46 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 280 | contains "len(d['slots']) - 1"
C47 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 860 | contains "for m in ('NDPNet', 'DenseTNT')"
C48 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 882 | contains "common = np.logical_and.reduce"
C49 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 902 | contains "'rm1', 'rm3', 'rm7', 'rm15'"
C50 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 994 | contains "p['S-' + k]"
C51 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 1037 | contains "for k in ('H', 'W4', 'W2', 'W1')"
C52 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 1055 | contains "vk = np.array"
C53 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 1135 | contains "condition_4_stop no_speed_read"
C54 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 1161 | contains "Tb = D.draw_means"
C55 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | 9 | contains "禁止逐窗、身份、收益与新数据读取"
N01 | nocode | 本件为内部核对，范围与操作记录，无派发效力。
N02 | nocode | 独立推导、科学解释和建议，未作为登记判据。
```
