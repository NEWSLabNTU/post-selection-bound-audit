# 等量抽取能说明多少，十层车速能排除什么

Tier 1 - 若把预算差当成模型差，或把计数关联当作分层收益检验，会改变论文主张。可由现有汇总和合成计算复核。〔[C01][C06][C07][N01]〕
Action: none

内部科学复核。沿第 07 版研究规则，使用 research-core 和 research-analysis。只读指定的本机文稿、既有汇总与计算原文，写本机复算、图和审阅稿。另受托代转决定。没有新增实测、标签读取、拟合或付费咨询。〔[C02][C09][C22][C23][C25][C42][N01]〕

**结论。** 同意四表，表二先交，加入逐窗成对等量抽取与十层交叉计数。以十层差作主描述，三档核方向。撤回将“抵消”当作研究发现的提议。长度、候选收益幅度和小预算能拿到的份额需要分开读。克莱姆系数 V 衡量分组的关联，论文要检验的量是同速层两端收益差。〔[C01][C19][C23][C29][C31][N02]〕

## 一　菜单长度的影响

**先换到同一批窗。** AutoBot 已交 4,972 个可换窗平均 471.5004 条，共 2,344,300 条。旧乙部逐窗核过，最小档 1,725 窗恰好是共同窗之外的可换窗，菜单为 14 至 238 条。把首尾各至少一次也算上，余下 3,247 窗的平均长度必在 595.6187 至 714.4830 条之间。这一界不需要假设两家用相同对象池。〔[C06][C07][C28][C29][C44][C45]〕

沿来稿同一外推式，NDPNet 从抽 15 条到完整菜单每翻倍约增加 2.269 个百分点。把 AutoBot 的长度从本格全体换为共同窗约束，粗算的 2.20 个百分点变成约 0.84 至 1.43 个百分点。只演示代入长度的敏感程度。实际的最后一段增幅与共同窗上的误差分母都未确定，不能拿这个范围再去除以异窗的 4.28 个百分点。上轮 16.413% 的界只适用于每窗都恰好 930 条的假定。〔[C03][C04][C17][C19][C29][N02]〕

**等量抽取的精确定义。** 两个模型在共同窗 w 的合法替换数是 nᵢ、nⱼ，取 K = min(nᵢ,nⱼ)。每侧在各自菜单中无放回均匀抽 K 条，取事后最佳且允许不动。原算法对排序后的正部按组合概率取期望。短菜单全取，长菜单随机缩短。相同模型与不同对手比较时 K 可能不同，不能跨对拼出统一排名。〔[C08][C23][C46][C47][N02]〕

设 Rᵢ(b) 是同一支持上 Hᵢ(b) 的总和除以本模型原生误差总和，b 可逐窗变。令 Lᵢ = Rᵢ(全) − Rᵢ(K) ≥ 0。两模型的完整份额差恰等于等量后的份额差加上 Lᵢ − Lⱼ。只要两边都有完整与等量列，就能直接量出均匀缩短菜单改变了多少，无需对平均长度作外推。若一侧在某档逐窗都较短，该侧的 L 必为零。只有在两家池相同且均为完整单换笛卡尔积时，14 与 31 个输入位置的长度次序才恰在对象数 45 反转，实表应以各自合法条数为准。〔[C01][C04][C08][C23][C29][N02]〕

**比“每条同分布”更准确的结论。** 给定任意一份有 n 条的有限菜单，若 m≤K≤n，先均匀抽 K 条再从中均匀抽 m 条，任何指定 m 子集入选的概率都是 C(n−m,K−m) / [C(n,K) C(K,m)] = 1/C(n,m)。所以随机缩短后重新抽 15 条的期望严格不变，条件是 K 至少 15。这里无需独立同分布。固定两份不同的菜单时，单条边际相同仍不够。若每个动作以一半概率赚 1，其余赚 0，15 条完全同步的期望最佳为 0.5，相互独立时约为 0.99997。〔[C28][C29][N02]〕

**两种容易混淆的结果。** 合成单窗，原生误差为 100，K 为 30。下表的“前段保留率”为 H₁₅/H_K，实表同样先汇总后相除。〔[C28][C29][N02]〕

| 候选收益 | 等量后占原生误差 | 前段保留率 | 核算 |
|---|---:|---:|---|
| 仅一条赚 20，其余为零 | 20% | 50% | 〔[C29]〕 |
| 仅一条赚 10，其余为零 | 10% | 50% | 〔[C29]〕 |
| 全部赚 20 | 20% | 100% | 〔[C29]〕 |

前两行等量后的占比相差一倍，有限搜索保留率完全相同。第一和第三行相反。只看等量占比，最多写同一查找次数下的事后改善幅度。若要判断少查能拿到多少，直接从表二已有列看 H₁、H₃、H₇、H₁₅ 各占 H_K 多少。分母不正就留空。这个比例仍由各窗的机会大小加权，不能定位到少数对象或具体因果机制。〔[C23][C28][C29][N02]〕

现实中候选身份也会变。旧核对中，NDPNet 与 Wayformer 的 06 在 115 窗里名册及窗外候选数逐窗相等，但窗外集合不相交，一条共同替换键都没有。等量能控制每侧看的条数，无法让两份候选完全一样。做本项只需证明每窗原生误差与全部合法替换评分的归属、重数和配对，无须把模型间的动作逐一配成相同对象。该性质不放松原域的资格与身份核对。〔[C06][C08][C29][C43][C48][C49][N02]〕

## 二　关联门槛取决于要排除的解释

**重算。** 旧合成例 V 为 0.7632，v1 里 99.40% 进最小档，v2 里 99.07% 进最大档。这个构造确实极端。来稿的 0.25 是一个有用的条件界。下面区分三种问题，均针对 NDPNet 旧菜单分档，换成新对象数分档前须先核支持和档位。〔[C01][C04][C05][C16][C27][N02]〕

一、如果每个速度层的**三个菜单档收益都相等**，只要求复现两端差。令 zᵥ 是速度层内可换窗的 S−N6 均值，p_L、p_H 是两端档占比，σ 是 zᵥ 按层窗数加权的标准差。将联合频率与独立频率的相对偏差同居中层均值及两端对比系数作内积，由柯西不等式得到两端差绝对值至多为 V σ √[2(1/p_L+1/p_H)]。其系数为 3.32270 毫米，要复现 0.82913 毫米，故 V 至少约 0.24953。这个界用的是已观察均值，描述一张列联表能否配出既有数字，不量总体显著性。〔[C05][C06][C07][C27][C29][C50][N02]〕

二、同一个假设下，再要求复现中间档的低谷。仅用线性等式求极小值会给出一个约 −64.32 窗的格，无法作为窗数。把 30 格约束为非负，最小化相对独立计数的卡方距离，固定两边边际以及各档的加权均值，用原文证里的高精度十进制值复算。对应最小 V 约为 **0.44360**。允许分数窗数，因此这是整数表的必要下界。三个零格的乘子非负，原始和对偶目标以有理数核到相等。为闭合两张表最后一位舍入，总均值差统一平移约 −1.3×10⁻¹⁶ 毫米。〔[C03][C04][C06][C07][C27][C28][C29][N02]〕

三、论文实际比较的是**最挤与最空**。允许中间档不同，0.25 就不适用了。我构造的整数表保留十个速度层与三个菜单档的边际窗数及高精度均值。每个细层里最挤和最空的均值严格相同，中间档另取使全层合计对上的均值。合成表 V 只有 **0.12540**，每个十层交叉格至少 63 窗。任何单个速度层落入某一菜单档的比例不超过 47.87%。〔[C29][C30][C31][C39][N02]〕

| 合成反例的最挤减最空 | 每窗毫米 | 核算 |
|---|---:|---|
| 不作调整 | +0.829 | 〔[C31]〕 |
| 物理低速、中速、高速档内 | +0.629、+1.322、+0.712 | 〔[C31]〕 |
| 三档标准化 | +0.832 | 〔[C31]〕 |
| 十层标准化 | 0，逐层恰好相等 | 〔[C31]〕 |

构造方法是给两个端档共用 yᵥ = α + β zᵥ，两条边际方程定 α 和 β，再由层合计反求中间档。原程序的可换数与速度层均值沿不可换窗记零的口径还原。合成例未复现真实交叉窗数、协方差、各臂区间或其他研究结果。它允许中间档有差别，所以没有推翻前两条界。它排除的是“V 低于 0.25 就可以保证两端同速比较为正”这一读法。〔[C06][C29][C30][C31][C50][N02]〕

**关于噪声。** 来稿的同质性粗算能复现，但用的是各层全窗的臂带，且假设臂间相关。按同一近似，设相关 0、0.5、0.9，统计量分别为 5.50、8.82、24.34，横跨 9 个自由度的参考线 16.92。未测真实相关。分层收益的配对结果直接回答问题，无需先通过一项同质性检验。〔[C03][C04][C07][C27][N02]〕

## 三　论文读法与办理状态

表二先交。表一增十层与对象数档的计数，报告共同支持。表三、四用同一批场景、同一对象数两端和同一组公共车速层。对 S−CG(F0) 与 S−N6 分开，在各层内算 ≥65 个对象减 32–44 个对象，按共同窗的速度构成调整，三格同一场景同步重抽后等权。以十层为主，固定物理三档作方向核对。三档取调整合并点的方向，不要求每个粗档各自过线。缺共同支持时不能把部分层冒充全体。〔[C09][C10][C11][C23][N01]〕

只在某一对照的十层合并名义配对 95% 下端大于零、三档合并点也为正时，写“在这三个已训练系统平均意义下，按共同车速构成调整后，S 相对该修正的优势在高对象数档更大”。若异号，写“方向随分层方案改变”。若十层含零，交代幅度与不确定性。两套分层都使用原场景，属于事后分析。不能推出查询的因果效应、每个模型都成立、所有激烈驾驶场景都成立或五模型泛化。〔[C01][C19][C23][C31][N02]〕

按本人明确答复已一次代转。统筹已报表二正式派给科研（11），另核原评分与菜单的依据。未把投递或派发记为实算完成。未转私人判断件，不重开 DenseTNT、MTR、nuPlan 或 Wayformer 原速度停点。〔[C23][C40][C43][N01]〕

## 核对和复现范围

第零步先核指定稿和相邻回执，再对本轮使用的原汇总、程序、授权范围与上轮依据核摘要。复算直接取已交正文及其文证中的数，不读取原站逐窗数据。检查未发现来稿或原表字节与所列摘要矛盾。来稿中用于对照的非负约束遗漏是数学读法问题，未改动原件。未独立查阅各站、真实四表、原始重抽矩阵、其他数据集、私有逐窗或尚未出具的凭据。〔[C01][C02][C12][C13][C14][C20][C21][C22][C24][C25][N01]〕

本轮数值脚本先保存并记摘要，本机用 python -B -u 加同目录相应脚本路径运行，输出在 records 的同名文本内。关联计算从打印均值出发，随后用两份文证绑定的更高精度输入独立复核。反例的整数分配、均值约束和有理数恒等式在脚本中列明，不需要随机种子。〔[C26][C27][C28][C29][C30][C31][N01]〕

首份绘图脚本只接受 LF，读取 CRLF 的合成文本时返回 IndexError。首份脚本与输出仅保留作审计，已由修正版替代。原始字节诊断、差分和两次输出皆留档。修正只统一换行，同一份合成结果未变，成图已检查。〔[C32][C33][C34][C35][C36][C37][C38][C39][N01]〕

自己的工具输入扫描覆盖本会话 30564 至 30835 行，37 次输入。两处词法命中来自代转所附的检索范围和抽样字段名，扫描不识别嵌套工具调用的全部语义。另按授权记录核对跨会话代转一次及后续只读状态，截点后的读回、文稿和本机核验单列。没有接站或破坏性命令。〔[C23][C40][C41][C42][C43][N01]〕

## 前提文件与工具索引

SUPERSEDED-OK JUDGEMENT_CODEX_FOUR_TABLES_20261228.md 前提，指定的过门稿，第一至三节的待判意见。以本次实际核对的版本留证。〔[C01]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_CODEX_FOUR_TABLES_20261228.txt 前提，来稿核验回执。以本次实际核对的版本留证。〔[C02]〕

SUPERSEDED-OK offset_and_layer_check.py 背景，来稿算术与近似检验程序。以本次实际核对的版本留证。〔[C03]〕

SUPERSEDED-OK offset_and_layer_check.txt 前提，第二节比较的模拟和负格记录。以本次实际核对的版本留证。〔[C04]〕

SUPERSEDED-OK least_association.txt 前提，第二节仅两端的计算。以本次实际核对的版本留证。〔[C05]〕

SUPERSEDED-OK B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md 前提，第一、二节的原菜单、点值、窗数及全精度文证。以本次实际核对的版本留证。〔[C06]〕

SUPERSEDED-OK B3_ITEM4B_SPEED_LAYERS_R2_20261226.md 前提，第一、二节的十层、交叉核验与全精度文证。以本次实际核对的版本留证。〔[C07]〕

SUPERSEDED-OK b2_item4b_01.py 前提，第一、三节的抽取公式与合法替换行。以本次实际核对的版本留证。〔[C08]〕

SUPERSEDED-OK DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md 前提，第三节原计数任务边界。以本次实际核对的版本留证。〔[C09]〕

SUPERSEDED-OK NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md 前提，第三节原速度条件四。以本次实际核对的版本留证。〔[C10]〕

SUPERSEDED-OK cl240_core.py 背景，三档车速定义。以本次实际核对的版本留证。〔[C11]〕

SUPERSEDED-OK CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt 前提，菜单报告回执。以本次实际核对的版本留证。〔[C12]〕

SUPERSEDED-OK CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt 前提，速度报告回执。以本次实际核对的版本留证。〔[C13]〕

SUPERSEDED-OK CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt 前提，原计数单回执。以本次实际核对的版本留证。〔[C14]〕

SUPERSEDED-OK layer_example.py 背景，上一轮的极端构造。以本次实际核对的版本留证。〔[C15]〕

SUPERSEDED-OK layer_example.txt 前提，第二节原例的整数表。以本次实际核对的版本留证。〔[C16]〕

SUPERSEDED-OK moments.txt 前提，第一节等长菜单假定下的界。以本次实际核对的版本留证。〔[C17]〕

SUPERSEDED-OK review.txt 背景，上一轮的指标。以本次实际核对的版本留证。〔[C18]〕

SUPERSEDED-OK FIXED_SEARCH_AND_SPEED_REVIEW_20261228.md 背景，本次修订旧解释。以本次实际核对的版本留证。〔[C19]〕

SUPERSEDED-OK CLAIMS_FIXED_SEARCH_AND_SPEED_REVIEW_20261228.txt 背景，上轮核验回执。以本次实际核对的版本留证。〔[C20]〕

SUPERSEDED-OK source.py 工具，指定稿首检。以本次实际核对的版本留证。〔[C21]〕

SUPERSEDED-OK source.txt 前提，指定稿与其回执绑定。以本次实际核对的版本留证。〔[C22]〕

SUPERSEDED-OK owner_relay32.txt 前提，第三节主人直接授权的原话和转送回执。以本次实际核对的版本留证。〔[C23]〕

SUPERSEDED-OK inputs.py 工具，来源摘要与核收记录比对。以本次实际核对的版本留证。〔[C24]〕

SUPERSEDED-OK inputs.txt 前提，核对范围和摘要绑定。以本次实际核对的版本留证。〔[C25]〕

SUPERSEDED-OK association.py 工具，打印精度下关联界、非负验证及敏感性。以本次实际核对的版本留证。〔[C26]〕

SUPERSEDED-OK association.txt 前提，第二节关联强度、同质性粗算。以本次实际核对的版本留证。〔[C27]〕

SUPERSEDED-OK budget.py 工具，抽取恒等式、共同窗范围、全精度有理数推演。以本次实际核对的版本留证。〔[C28]〕

SUPERSEDED-OK budget.txt 前提，第一、二节的预算与非负界。以本次实际核对的版本留证。〔[C29]〕

SUPERSEDED-OK endpoints.py 工具，三档和十层的整数反例。以本次实际核对的版本留证。〔[C30]〕

SUPERSEDED-OK endpoints.txt 前提，第二节的反例逐项核对。以本次实际核对的版本留证。〔[C31]〕

SUPERSEDED-OK speed_figure.py 工具，仅存首次失败的旧绘图程序，已由 speed_figure_r2.py 取代。以本次实际核对的版本留证。〔[C32]〕

SUPERSEDED-OK speed_figure.txt 背景，仅存首次失败的旧输出，已由 speed_figure_r2.txt 取代。以本次实际核对的版本留证。〔[C33]〕

SUPERSEDED-OK plot_readback.py 工具，原始分隔符读取。以本次实际核对的版本留证。〔[C34]〕

SUPERSEDED-OK plot_readback.txt 前提，复现记录的诊断。以本次实际核对的版本留证。〔[C35]〕

SUPERSEDED-OK plot_reason.diff 前提，绘图工具修正范围与差分。以本次实际核对的版本留证。〔[C36]〕

SUPERSEDED-OK speed_figure_r2.py 工具，按同一输出绘图的修正版。以本次实际核对的版本留证。〔[C37]〕

SUPERSEDED-OK speed_figure_r2.txt 前提，修正版读数和图片摘要。以本次实际核对的版本留证。〔[C38]〕

SUPERSEDED-OK equal_budget_speed.png 前提，第二节合成例图。以本次实际核对的版本留证。〔[C39]〕

SUPERSEDED-OK coord_status.txt 前提，第三节统筹收悉与实际派发反馈。以本次实际核对的版本留证。〔[C40]〕

SUPERSEDED-OK scan_current.py 工具，本会话命令记录扫描。以本次实际核对的版本留证。〔[C41]〕

SUPERSEDED-OK scan_current.txt 前提，审阅记录和两技能摘要。以本次实际核对的版本留证。〔[C42]〕

SUPERSEDED-OK coord_status_progress.txt 前提，第三节统筹的后续身份核查状态。以本次实际核对的版本留证。〔[C43]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_FOUR_TABLES_20261228.md | c0a1a2a6148a792ee5890825a4e1a9bc319c3767965e48c53f1165fe7f695b00
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_CODEX_FOUR_TABLES_20261228.txt | 28426b02274540a037dbe258d64218fa4c1f9d530222ceac8bad5a676dc5f589
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.py | eec22b380acdef46fd3a65239927693b5f5df68261dd8f04fb3846b39f480863
C04 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 07cfba8d1f0cdfd8fe4c8bbd4f2f223bd863931423ef32bac23a10aa96dc2a43
C05 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\least_association.txt | 77312877f6e59818a6e0c75051c6f43fbe06484f861d16eed47029c89613f1a2
C06 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C07 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C08 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f
C10 | sha | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md | c3340fe4bf25f79d2b14db608d09002985baaedb3818c63515e77eea04877295
C11 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C12 | sha | T5\cl1329_keyan11\b2_1226\deliv\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt | 7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f
C13 | sha | T5\cl1329_keyan11\b2_1226\deliv3\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt | 74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4
C15 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\layer_example.py | dabde0a63a8f35b8da5e8c240167427e59bcd91c144e9e3b31467d5318b4dcff
C16 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\layer_example.txt | f1442ecbb56153483c549015c51c770d8806d484265abf86a54df5e442d549f6
C17 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\moments.txt | d0465d1f90a1de1cf4a1911bb40e2fb0a728af3ed15df2881e0db9b3ba41de72
C18 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\records\review.txt | d79880459a7d487f2d51572aa12923dcfc7704ffab20013bf555658ff1e40911
C19 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\FIXED_SEARCH_AND_SPEED_REVIEW_20261228.md | 094f08492b4fe7fab6296ff31d146a6c35cd4eb0f64dde4cbabaf0b91dff0284
C20 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\CLAIMS_FIXED_SEARCH_AND_SPEED_REVIEW_20261228.txt | 42b5fbb0b39f9af3a668156176d411af8c9cfb6dba715a312f9e8d517a870b9c
C21 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\source.py | 92ccabbc9f16e47c9a81741be94b02e3471450ea8d286e01bb515964810468f5
C22 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\source.txt | c52fee16a321b147353d083c870d7485703d038356e24cb54775395ba10c8aa5
C23 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\owner_relay32.txt | a3fb30d68bdd70bbaf29392dd360c6fbc17a2ed46f342cd870c8090ad4d87759
C24 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\inputs.py | b70bf79047d770e20e87c1fef1a3c697cb4813e0dca47965df82c43fcd3001e8
C25 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\inputs.txt | b9d10a04faaaf820d1b66171d113cd9f2c8fde46ecc7a84b62005800e6cb8b82
C26 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\association.py | 3b4fe7f1a8a9410a5c197eea12d6aafb2b827c3b2df6763e179200e73d0975c0
C27 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\association.txt | 838d169e554a6c3fc5ae6262a0df4bc1d6a6e6414341a1a5a7e90e17d5e1d279
C28 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\budget.py | 3d31909769d88fccf9259e3df5fb8e8db7dda9e7ec18448700683bd8d8a7e96f
C29 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\budget.txt | fd3e25f35f40d262db5f26e77e6b574187a1458c1585a49d2b70de7eaca9d1fa
C30 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\endpoints.py | 39aadd7127ea9b4a012470e4b944e9756081a78b9dec9e2d90e7e52608880f28
C31 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\endpoints.txt | 8aa1d80044f39fbb71dede55f4cd30a285e09293a774caf8ed0475b5aabd819b
C32 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\speed_figure.py | 21d79171041be70e42a8e027a6ea384b915c3a3b35a96cc5d207ae86d38f3beb
C33 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\speed_figure.txt | 159fd6f4a8ba90dff8fcafd7e3b29a656261c4d892f659cca0129e9623095ab5
C34 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\plot_readback.py | 742d7170df8574ca8c29bb446275dca394952d3aab87f3a51f0ca3585848ecf6
C35 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\plot_readback.txt | 70676da9943f134f4a2cd58aa08c21c34c24e8584c2ace85fff082e609f4a5dd
C36 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\plot_reason.diff | 4d91660a14a3e503a9949254936301005367e7814f43da43b80c8db4a4793287
C37 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\speed_figure_r2.py | f0cf07b4e840b954db4f22744bd8b1d2082c12f0a15e2a1e86aebdb209dc33fb
C38 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\speed_figure_r2.txt | ad8474a6df92d97944fc04a381958af68be8e8c81fe661616e9b7244c3342850
C39 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\equal_budget_speed.png | 530cb9f2390f375a424f9b35c253f2956e8855bb6a53ba715077d0622260b1a3
C40 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\coord_status.txt | b09c2d7c3aab76e14b251793688850b7eea58a8e9e700f0583e6de549ebdb21d
C41 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\scan_current.py | e799b258eec53c96e72e30bcaa8780c6bbad10c3fa287265d7f5ee0588332c54
C42 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\scan_current.txt | 5288734cf00116b91934e4f642f887c89b72c5cc6bfa5d0f94aae1ba39666344
C43 | sha | T5\cl_mainline_private_20261226\equal_budget_speed_1228_05\records\coord_status_progress.txt | 39458baf9bbfd7ddb6e21c216355fd544bc30b884e6fa1b03de34f92da067917
C44 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 191 | contains "14 至 238"
C45 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 186 | contains "other=1725 ter0=1725 both=1725 same_set=yes"
C46 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 168 | contains "def rand_m(g, m)"
C47 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 175 | contains "if m >= N:"
C48 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 18 | contains "没有共同键的 115 窗"
C49 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 20 | contains "名册、窗外、并集的大小逐窗相同"
C50 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 50 | contains "没有替换的窗记 0"
N01 | nocode | 内部独立复核范围及负责人决定的状态记录，本稿不放行。
N02 | nocode | 科学判断、数学解释及论文建议，未新增执行要求。
```
