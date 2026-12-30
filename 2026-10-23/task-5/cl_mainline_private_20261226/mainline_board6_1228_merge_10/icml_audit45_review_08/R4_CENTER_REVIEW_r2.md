# 补充 04 第四版复核　中心不动时，这笔收益从哪里来

Tier 1 - 若判断有误，会把打分分布改变带来的动作改善归到中心移动。用以下合成手例、独立重算和原设计可以复核。〔[C01][C33][C34][C36][N01]〕
Action: none

供负责人内部讨论。本轮核第四版的科学读法，未改签、未代签、未发给统筹。没有启动站上作业、打开真实标签或增加读取用途。〔[C01][C10][C14][C55][C56][N01]〕

**我建议保留第四版的构造、F1 和两项总差，修正“中心”一行的解释后收口。** 两项核心问题都可以用现有四个动作回答。若只要求这两项答案，不需要新增动作、重跑正式模型或再开一轮咨询。第 216 行这句“用同一份误差打分”按第四版定义已经不成立。〔[C01][C02][C03][C60][C61][C62][C63][C64][N02]〕

## 一　同一手例的中间组就能推翻第 216 行 〔[C63]〕

三组车速，误差分别恒为 (−1,0)、(0,0)、(1,0)，每组 201 个供窗。先验取 (4,0)，把每组局部中心记作 m。菜单为甲 m+(1,0) 与乙 m+(0,0.8)。评价目标恰为 m。数值是造数单位，每帧重复同一二维构造，门槛为 0，两边都出手。平移先验是为了让出手不构成解释。〔[C02][C24][C25][C33][C34][N02]〕

![两边中心完全相同，两个打分分布选出的动作不同](same_center.png) 〔[C34][C39][C40][C41]〕

中间组的局部中心与全池中心都是 (4,0)。原始全池的三个点在横轴 3、4、5。按原始全池算，甲的平均距离为 1，乙为 (2√1.64+0.8)/3，约 1.1204，故选甲。逐供窗先扣局部中心后，所有残差都重合。此时甲、乙的距离为 1 和 0.8，故选乙。评价时乙也比甲少 0.2。第四版的“中心”因此得到 **+0.2，实际没有移动中心**。201 份中取奇数位的 101 个同组近邻仍成立。〔[C33][C34][C60][C61][N02]〕

更直接地看第四版性质 50 第三例。三个速度组等权时，按第三版保留原始全池的形状只移动中心，收益是 −1/15。改用第四版去掉组间位置差的形状并固定它，只挪中心得到 +1/15。第四版写作“中心”的数却是 +2/15。三者各有明确含义，只有前两种固定了分布的形状，且结论依赖固定哪一种。〔[C01][C03][C25][C33][C34][C65][N02]〕

## 二　为什么主读和两笔总数都能留

记 Q 为局部取样选出的动作，M 为离局部中心最近的动作，N 为逐供窗居中再混合、放回局部中心的动作，P 为原始全池动作。O 是第三版那条用原始全池的形状、放回局部中心的动作。A、Aₚ 分别按 Q、P 自己的分数和同一数值门槛决定是否出手。V(d)=E[A G(d)]，G 是相对校准的评价改善，分母为全部可替换窗，按原场景和颗权重配对。〔[C01][C03][C05][C24][C89][C90][C60][C61][C66][C67][C68][C69][N02]〕

| 要问什么 | 建议主报的对比 | 可以解释到哪一步 |
|---|---|---|
| 给定同一中心，用一批未来排序有没有用 | 打分 + 形状 = V(Q)−V(M) | 保持原出手窗与参数，比局部打分和最近动作。两者都用局部中心。〔[C01][C34][C36]〕 |
| 按车速挑供窗是否优于原样全池 | 形状 + 原“中心” + 出手 = E[A G(Q)−Aₚ G(P)] | 原门槛数值，双方自行出手。包括供窗数、借法与估计误差的差别。不能推广到独立调参的全池策略。〔[C01][C34][C36]〕 |
| 两条新策略谁领先 | F1，选择臂减几何中位数修正臂 | 各自选参。用 I=F2−F3 区分原有优势与相对变化。两笔总差都不代替 F1。〔[C01][C04][C05][N02]〕 |

第三版到第四版，只换了上式中间经过的 O 与 N。令 Δ=V(N)−V(O)，则打分变动 +Δ，形状变动 −Δ，原“中心”变动 +Δ，出手不动。两项总差中，Δ 分别精确抵消。**所以形状少掉多少，“中心”就会机械地多出多少。这一变化本身不能验证中心移动的价值。** 它也解释了为什么逐窗恒等核对都能过。〔[C03][C24][C33][C34][C35][C36][C69][C70][N02]〕

## 三　复算你给的两组合成数据

保留原生成函数、批号与折序，另算训练折先验、供窗残差、内折选参、中位数与候选距离。每种 8 批，每批 1,500 窗，6 帧，12 个动作，五折，固定 κ=1。原模拟内折从 201 个近邻每三份取一份，外折用全 201 份。两组各八个均值按原精度均吻合。这次独立复现的范围仅为这两组，未把简化网格和迭代次数视作正式求解验收。〔[C24][C25][C35][C36][C71][C72][C73][C74][C75][N02]〕

| 造数 | 打分 | 形状 | 原“中心” | 出手 | 局部减全池，按各自出手 | 依据 |
|---|---:|---:|---:|---:|---:|---|
| 中心跳变 | −0.000022 | −0.007002 | +0.125255 | +0.009654 | +0.127906 | [C25][C36] |
| 偏斜随车速变 | +0.003748 | +0.000636 | +0.005331 | +0.000784 | +0.006751 | [C25][C36] |

| 造数 | 固定原全池形状，只移中心 O−P | 固定局部中心，只换形状 N−O | 两者相加 N−P | 固定新共用形状，只移中心 | 依据 |
|---|---:|---:|---:|---:|---|
| 中心跳变 | +0.107438 | +0.017817 | +0.125255 | +0.134948 | [C35][C36] |
| 偏斜随车速变 | +0.005892 | −0.000562 | +0.005331 | +0.005346 | [C35][C36] |

各列用未取整值闭合。最后一列是本轮诊断，局部中心与全池中心共用第四版那份居中误差。你的跳变世界确实存在很大的换中心收益，两种固定形状的做法都给出正数。该世界里这个定性判断保住了。问题在于，直接用 N−P 会把另一步也算进去，三组常数例证明甚至可能改变符号。〔[C33][C34][C35][C36][N02]〕

## 四　建议只动这些读法

**我优先选不增加计算的版本。** 保留第四版逐供窗居中。第 120、133、136、158–160、216–218 行把“中心”改称“从原始全池转到局部中心和共用残差的合计差”。性质 50 的数可留，只改名称。下列文字可以直接放入读法页。〔[C01][C60][C61][C62][C63][C64][C65][C76][N02]〕

> 在局部策略原有的出手窗上，我们把全池原样打分改为先将供窗误差分别居中，再把共用残差移到目标窗的局部中心。两种打分选出的动作相差 x 毫米。这个差同时包含中心移动和共用残差分布改变，不单独归因给中心。按车速取供窗的总体比较另报双方以同一数值门槛各自出手后的配对差。〔[C01][C34][C36][N02]〕

**只有要写“移动中心本身赚了多少”，才值得再算一步。** 在全池中心 m₀ 也放一遍第四版的共用残差，选出 N₀，始终用 A。把原“中心”拆为 V(N)−V(N₀) 和 V(N₀)−V(P)。前一项回答固定这份残差只移动中心，后一项回答在全池中心改造分布。相同中心时前一项必须消失。原有总差与 P 的出手都不改。代价按每窗再做一次全池菜单评分计，前两项问题已能回答，我不把它列为签字条件。〔[C01][C33][C34][C35][C36][N02]〕

**“没余地”要用对应的上限。** 对局部与全池各自出手的总差，逐窗用反三角不等式，得 |A G(Q)−Aₚ G(P)| ≤ L(AQ−AₚP)。第 137 行的 A L(Q−P) 只约束共用 A 的差。旧手例里两边每窗动作都相同，一边避开坏窗，前一个界为 2/3，后一个为 0，总收益仍为 2/3。第 218 行若保留“没余地”，用实际执行的位移算界。总差含零只表示没有分出。〔[C01][C18][C19][C33][C34][C77][C78][N02]〕

**同律那 73 批。** 原记录第 8 行是固定参数、门槛取零的窗级带。若仅作独立同率二项参照，单侧名义率 2.5% 时，73 批中至少 3 批过正线的概率约 0.275。这个计数不出奇，也不能给调参后的场景带校准。上一轮手例回答固定一份拟合库后会不会判正，你的模拟问反复训练平均怎样。两者相容。无需增加混排。第 135 行的后半句建议删去，带含零时只能说未能分出。〔[C02][C16][C17][C25][C37][C38][C79][N02]〕

## 五　接回总表 §4.5

令 J(d)=E_Q L(t−d)，m 是这批模拟未来逐帧的精确几何中位数，h=d−m。每帧残差 r=t−m 非零时取 s=r/‖r‖，重合的样本从单位球内选向量，使 E_Q s=0。几何中位数的最优性保证这样的选择存在。采用总表的逐帧平均内积，便有〔[C01][C04][C37][C38][C80][C81][N02]〕

> J(d)−J(m)=E_Q[L(r−h)−L(r)+⟨s,h⟩]。〔[C01][C04][C37][C38][N02]〕

等式成立。每份的实际余项非负，受总表 B_余 约束。3,000 组每组 201 份、7 帧、5 个动作，含不等长反向点对、三个方向及过半重合点。等式最大绝对误差小于 1e-14，未见上下界越界。总表单行动作的零帧约定不能机械照抄到此处。例有 101 份在 0、100 份在 2、动作 1，模拟代价为 1/201。重合点方向照取 0，会把余项均值算成 101/201。重合处取 −100/101 后恢复等式。第四版第 90 行已经说到这件事，建议把这句和等式一起保留。近似解按性质 42、47 保留线性项。〔[C04][C37][C38][C80][C81][C82][N02]〕

菜单最小代价是 c，取最近动作的代价是 c+b。因此，分布排序收回 b，仍比同批未来的直接最优修正多损失 c。菜单重新排序有用与菜单仍受限制可以同时成立。**它统一了两项审计，没有保证实际 F1 的符号。** 在同参比较里选择臂不开门时两边都不动，计入 F1 拆账的是 A·c。未过门前的 c 可以单列。例如 m=1、唯一动作 3、模拟未来都为 1，c=2，实际同门两臂差为 0。〔[C01][C04][C33][C34][C83][N02]〕

第 92 行限定在固定各帧二维边际时，改变时间相关不会改变平均距离排序。若再对照平方距离，其排序不变要求逐帧均值固定。只固定几何中位数不够。101 份在 0，另 100 份从 +2 移到 −2，两边中位数都在 0，候选 0 和 1 的平方损失赢家会交换。〔[C01][C37][C38][N02]〕

**建议的方法句。** 〔[C01][C04][C37][C38][N02]〕

> At a framewise geometric median of the simulated futures, a balanced choice of subgradients cancels the mean linear term. The excess mean displacement error of each admissible swap then equals its mean remainder. Two scenario distributions can agree on the optimal unrestricted correction and still rank the same swaps differently. We evaluate those decisions against the observed future separately. [C01][C04][C38][N02]

## 六　五个模型与批准范围

总表第七版里，同一模型的 S 减 CG(F0) 与 S 减借菜单回答不同问题。Wayformer 先看原来的正差在 F1 中是否保留，再用 I 查优势有没有增加。AutoBot 尤其要分清原出手窗和两边各自出手。NDPNet 要分开同中心排序与同门槛策略。DenseTNT 原生菜单的上界不约束校准后的候选，保留原 K6 限定。MTR 原来胜的是借菜单那一臂，和主对照没有分出，不能把借用候选的结果当成局部借误差的证据。五个模型都不从这次模拟预告效果。〔[C01][C04][C05][C06][C07][C08][C15][C84][C85][N02]〕

P12 与岗位问题已经有负责人原答。四格只批模拟目标，首批 Wayformer 与 AutoBot，先量一格，MTR 另案。P06 的 241 环境由 118 原岗量、统筹核，统筹管共用日志。P09 由 Wayformer nuPlan 142 原岗负责主机和写端，CL812 独立回读。职责和模拟授权不延伸到 P06 四笔、P09 评分或第二次读取。本轮没有新申请或发令。〔[C26][C27][C28][C29][C30][C31][C51][C52][C53][C54][C86][C87][C88][N01]〕

## 七　核对范围

第四版及对应回执、依赖的旧方案与原问、总表、第四版合成程序和记录、上一轮的手例与两份咨询、统筹原批与岗位件按下列底单分开。沿用该摘要下已核过的内容。回看旧台账、日志的已取片段和 12 月 25 日溢出条目，未取得线上台账（二）的这一条。当前提问和重开范围按两份负责人原话，新内容按第四版。未另请外部模型，未重算全部八组、同律 73 批或正式规模耗时，不以模拟替代正式验收。〔[C01][C02][C09][C10][C14][C15][C22][C23][C24][C25][C32][C48][C49][C50][N03]〕

首轮文件核查按同名回执定位到了旧稿的拒件，未取作本版证据。保留首轮脚本与输出，按实际摘要查三份原回执后只把本版的路径改成后缀 _3，检查项、预期和设计原件不变。复核通过 23 件，另核两份合成依据和行政身份。记录和差异见 C42–C54。〔[C32][C42][C43][C44][C45][C46][C47][C48][C49][C50][C51][C52][C53][C54]〕

本机运行 python -B -u，数值库单线程。输出在本目录 records 中，各脚本标版本、种子或固定手例。会话自扫原记录第 37049–37396 行，50 次工具输入，风险词命中 0，扫描后的动作限本机标注、原稿和图的核查、文证核验与交付。本稿在 research-core、research-analysis 及 v4、v6 文证环境下整理，技能摘要附于扫描。〔[C33][C35][C37][C39][C48][C55][C56][N03]〕

<details>
<summary>前提、背景与工具逐项底单</summary>

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md 前提 §一至六，被审的方法和预定措辞。〔[C01]〕

SUPERSEDED-OK POOLED_ERROR_REVIEW_r2.md 背景 §一至五，第三版的先前复核，固定原例。〔[C02]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r3_PAIRED_FUTURES.md 前提 §二，旧的共用分布和替代关系。〔[C03]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261228_r7_4.md 前提 §五六，唯一总表的指标、边界和主对照。〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 背景 §二，分母和重抽的原方法。〔[C05]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 背景 §六，补充 02 仍按原签范围。〔[C06]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 背景 §六，补充 03 仍按原签范围。〔[C07]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 背景 §六，补充 03 签字附页。〔[C08]〕

SUPERSEDED-OK OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt 背景 §七，原问题的撤下理由。〔[C09]〕

SUPERSEDED-OK OWNER_REOPEN_SELECTOR_0017_20261229.txt 前提 §七，负责人同意重开讨论。〔[C10]〕

SUPERSEDED-OK cl298_core.py 前提 §二，原有选参与开门的对应处。〔[C11]〕

SUPERSEDED-OK cl253_core.py 背景 §二，旧选择路径。〔[C12]〕

SUPERSEDED-OK native.py 背景 §二，旧门槛。〔[C13]〕

SUPERSEDED-OK OWNER_COMMON_ERROR_CONTROL_0143_20261229.txt 前提 §二，负责人对共用误差的原问。〔[C14]〕

SUPERSEDED-OK LEDGER_ENTRY_20261225_2126.md 背景 §六七，台账溢出和供窗概念。〔[C15]〕

SUPERSEDED-OK worlds.py 背景 §四，上一轮三个世界。〔[C16]〕

SUPERSEDED-OK worlds.txt 背景 §四，三个世界原手算。〔[C17]〕

SUPERSEDED-OK gate_exact.py 前提 §四，上次同参出手例。〔[C18]〕

SUPERSEDED-OK gate_exact.txt 前提 §四，上次出手例结果。〔[C19]〕

SUPERSEDED-OK pilot.py 工具 §三，先前自写的拟合与评估。〔[C20]〕

SUPERSEDED-OK pilot.txt 背景 §三，旧模拟的复核范围。〔[C21]〕

SUPERSEDED-OK openai_answer.md 背景 §七，上次英文咨询，仅作既有讨论。〔[C22]〕

SUPERSEDED-OK claude_answer.md 背景 §七，上次英文咨询，仅作既有讨论。〔[C23]〕

SUPERSEDED-OK supp04_r4_sim_20261229.py 前提 §二三，供方模拟及种子。〔[C24]〕

SUPERSEDED-OK supp04_r4_check_20261229.txt 前提 §三四，供方造数记录。〔[C25]〕

SUPERSEDED-OK owner_primary29h.json 前提 §六，负责人原答，行政范围。〔[C26]〕

SUPERSEDED-OK P12_FIRST_PAIR_29H.md 前提 §六，P12 首批登记。〔[C27]〕

SUPERSEDED-OK CLAIMS_P12_FIRST_PAIR_29H.txt 前提 §六，P12 回执。〔[C28]〕

SUPERSEDED-OK P09_P06_APPOINTMENTS_29H.md 前提 §六，P09 和 P06 的岗位指定。〔[C29]〕

SUPERSEDED-OK CLAIMS_P09_P06_APPOINTMENTS_29H.txt 前提 §六，岗位回执。〔[C30]〕

SUPERSEDED-OK PRIMARY_STATUS_29H_r2.md 前提 §六，统筹确认，限原记录时点。〔[C31]〕

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES_3.txt 前提 §七，匹配第四版摘要的唯一有效回执。〔[C32]〕

SUPERSEDED-OK paths.py 工具 §一四，有限分布复核。〔[C33]〕

SUPERSEDED-OK paths.txt 前提 §一四，中心未动和出手两例。〔[C34]〕

SUPERSEDED-OK pilot.py 工具 §三，独立复算两组及两种路径。〔[C35]〕

SUPERSEDED-OK pilot.txt 前提 §三，逐批输出和均值。〔[C36]〕

SUPERSEDED-OK median.py 工具 §五，余项和区间参照。〔[C37]〕

SUPERSEDED-OK median.txt 前提 §四五，公式检验与同律参照。〔[C38]〕

SUPERSEDED-OK figure_print.py 工具 §一，印刷版图。〔[C39]〕

SUPERSEDED-OK figure_print.txt 工具 §一，印刷版图输出。〔[C40]〕

SUPERSEDED-OK same_center.png 前提 §一，反例图。〔[C41]〕

SUPERSEDED-OK inputs.py 工具 §七，旧回执定位失败，现用 C47。〔[C42]〕

SUPERSEDED-OK inputs.txt 工具 §七，旧回执定位失败记录，现用 C48。〔[C43]〕

SUPERSEDED-OK receipt_diag.py 工具 §七，回执原值。〔[C44]〕

SUPERSEDED-OK receipt_diag.txt 前提 §七，三份回执身份。〔[C45]〕

SUPERSEDED-OK receipt_change.txt 工具 §七，首次自检修复理由和单行差异。〔[C46]〕

SUPERSEDED-OK inputs_r2.py 工具 §七，输入核对修正版。〔[C47]〕

SUPERSEDED-OK inputs_r2.txt 前提 §七，输入和技能的复核结果。〔[C48]〕

SUPERSEDED-OK supp_source.py 工具 §三，模拟依据核对。〔[C49]〕

SUPERSEDED-OK supp_source.txt 前提 §三，模拟依据身份。〔[C50]〕

SUPERSEDED-OK admin.py 工具 §六，行政核收定位。〔[C51]〕

SUPERSEDED-OK admin.txt 前提 §六，总状态凭据。〔[C52]〕

SUPERSEDED-OK roles.py 工具 §六，岗位及原批核对。〔[C53]〕

SUPERSEDED-OK roles.txt 前提 §六，角色原批的核符记录。〔[C54]〕

SUPERSEDED-OK trace.py 工具 §七，本会话自扫。〔[C55]〕

SUPERSEDED-OK trace.txt 前提 §七，工具调用扫描原输出。〔[C56]〕

SUPERSEDED-OK figure.py 工具 §一，试排版，印刷版见 C39。〔[C57]〕

SUPERSEDED-OK figure.txt 工具 §一，试排记录，印刷版见 C40。〔[C58]〕

SUPERSEDED-OK fixed_center.png 背景 §一，旧试排图，印刷版见 C41。〔[C59]〕

</details>

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 66ace6ee7889ae70313824b01a0886d7913ce893c63ed02a06f94ec553149fcd
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\POOLED_ERROR_REVIEW_r2.md | d3ca08e9dcaac8266de62e5f3ef44510c120db3b402e6ed137454f4ec1b6210b
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r3_PAIRED_FUTURES.md | 6fe1e7b84852d3a1e970b6d8081602cb1e8a1c14de34cc11363ce298ccf5663a
C04 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C08 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C09 | sha | T5\cl_mainline_owner_20261225\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt | f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa
C10 | sha | T5\cl_mainline_owner_20261227\OWNER_REOPEN_SELECTOR_0017_20261229.txt | 7e53b55c3c9e480c5056d5b5525796576ad341bf936c91d979950dd1151bdb69
C11 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C12 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | b257d36d25b39739ec431b0573a8361c1cda4973c1afdbfe819011e1c58d44ed
C13 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C14 | sha | T5\cl_mainline_owner_20261227\OWNER_COMMON_ERROR_CONTROL_0143_20261229.txt | e11f47618ae5b27795fbba6d6692b0db69e1a55e85fec5bb2e9ba8afa8729207
C15 | sha | T5\cl_mainline_ledger_overflow_20261225\LEDGER_ENTRY_20261225_2126.md | b25d2368d93cba83d3cb149f285b9cd0ad0916eee6746c9941eb1cc728a71836
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\worlds.py | ebaaf9254127195a326ed7a52f541d577be300ec2bce9ecc0e1c100c79a96e48
C17 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\worlds.txt | 710af82ed7d5bc0500e8b9a9d8d6fcccaa1204359fabc033c8805de4fccb5e04
C18 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\gate_exact.py | a7ecbc13bcbeb768a800e39f5e92ef3811dc44619289ef0c1a6548df18e7f06d
C19 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\gate_exact.txt | 9a941203d725ce0139865c9a63f9a4d4e033cd2b39b7ff9422e16e6e8384b0a0
C20 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\pilot.py | e521059cd9b3593e7c0fa5ec136271fda6e54e138660d4fea4a285496b8333c6
C21 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\pilot.txt | 6ade7c9dfc6dd9400d8be2772289f779ae85c7e9f8f7552b0ec043c5a0e1fc17
C22 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\openai_answer.md | 05979c5466685d3acd634dbf6c8c42586d89a04215f25cdef76ac770b083b23e
C23 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\claude_answer.md | 38b6eda9d26df97066176c496fef064a6e95526b0caf182f26ab5e921aa79ac6
C24 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 4d8cce658b4d5db4a4eba56de104453c451d43626cac0180aa3793aaa915d8fd
C25 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_check_20261229.txt | 7a8650830ea62cdbb5a057787f53d4138f6cacdead8728beaa1ecea5dcdcfb84
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIRST_PAIR_29H.txt | 84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c
C29 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C30 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C31 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29H_r2.md | 276aa5195df2b8f01cb6bf0f637d6532cf5af1d599e6455f7296d925d64b0b20
C32 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES_3.txt | 421109e778a4460f71fb15c7fb415b4b41115f2a1ba6e2e5e3ffe6fd0fba2b92
C33 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\paths.py | 5f4e8bb169a6a41c66cc1c24a116b78762dce7b96a9c0ef14ff05ae57838d068
C34 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\paths.txt | 701b5832f8fd5800752dcbf9ae67e4ea285c7755af560f8a984ba7845984a941
C35 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\pilot.py | 2c2017411baff5244648f6823da4eb35c883fc69dba6930e1cfac2242565884c
C36 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\pilot.txt | b502e379c48f01626f82d654bc434bb3faae1bdeb22df8de6454490b37641c47
C37 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\median.py | 42cb03b9092f8d1b808fa15b38b34c55a04cd66f89bec42cc59435a300ed3701
C38 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\median.txt | 80cce85d7becbde5863aec9c6d54612db8a27644fa2119caf53bd5b72661d7f6
C39 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\figure_print.py | f7d38c6d198cf87bbcca61fbdce43570684c1a85f258626e953811bc9a0a367c
C40 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\figure_print.txt | 03a897445d150cc17f459380d524a67e2380e054fb32fc255354fdc041e49bd5
C41 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\same_center.png | 27cfd6337d45fd1e70e6ce92f5879b385f9ad9b76d9b563a03858980a31cb888
C42 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\inputs.py | 5e0bf762bb202466f2578bcbe118e0660344a2efeebfb3bced8759aba46c9a21
C43 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\inputs.txt | 074e0ac3becc3087710e128476300e226b020ba49d3b3569435b0109a3a55e5e
C44 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\receipt_diag.py | 6dc46686dfdd21e1797c45263af3473a8ff50368f5a46b5a02b36db39de30c51
C45 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\receipt_diag.txt | 8320278616a5798201c3a2775bf36e46d2c16be50ae5a52a17bf8fcef1bda2dc
C46 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\receipt_change.txt | c0a4aa3db5492135b1f288e7db69cc60760428aa8a07a6b6ef5dcb38a7aa90b0
C47 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\inputs_r2.py | 2d7b2192653fcca8db36d59ff97fb7ac72bffa05bd92d114c2bb4b63744f7094
C48 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\inputs_r2.txt | 8bc8ce528384063486f285b381e489d0ca448e516e56ebbe23cc8b2dc478ecde
C49 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\supp_source.py | 83b82c2025dbc04e5acb8a94ab9e1dcd3294dd8d033194118d7ddb5aa42da172
C50 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\supp_source.txt | 4fc09fe4bc97524d34a18de0b8fa1851cf925c95c05f66537ef051bafe8ece75
C51 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\admin.py | 3164e9b8a6f6275d30621d1ea10e59da3212d1847ecb3e26351a2a8a7f373144
C52 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\admin.txt | 3ebc523c04dbc70bb285e616b8faab1ca664d10b6d2a2c875e325d78a8c50975
C53 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\roles.py | 6abf1745d2bfed37e25a1352ce775ac9e4e01cf64098e57e98e2197771079227
C54 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\roles.txt | 773b086ff59c269377a90a123966aa13225335b03340b589e57809dd7912041a
C55 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\trace.py | 315c34a724cb8d31bbc712adbc00d116f9dd98a0b3fa11f4ca4f86c5454e3f54
C56 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\trace.txt | 1dbc5aece7c41706bbac8f69f969e26b25d65e2ee3bd4f41834336cdb69c4cb6
C57 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\figure.py | beeadd629ca45ed24b2d42801ed197a7532c183a586a5b78dc616d796da450c9
C58 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\figure.txt | d12a441de754998f52d372ceeadc9b21183da325e004fbb61d89416467906600
C59 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\fixed_center.png | 6e46e6ddf7703c6c2078574504c13fdc5d6e96fd3f28d961a85542601e2366e9
C60 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 110 | contains "先减去它自己车速最近 201 个供窗"
C61 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 112 | contains "全池误差原样，不居中"
C62 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 120 | contains "按车速挑供窗，把中心挪得对不对"
C63 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 216 | contains "用同一份误差打分"
C64 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 159 | contains "改了以后好处全归中心"
C65 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 241 | contains "三组误差各为常数"
C66 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 69 | contains "en=eps-loc_center(vd,eps,J)"
C67 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 70 | contains "sp=scores(p,eps[None],D,60)"
C68 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 72 | contains "'N':scores(m,en[None],D,60)"
C69 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 75 | contains "'中心新':f(A*(g['N']-g['P']))"
C70 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 76 | contains "'中心旧':f(A*(g['O']-g['P']))"
C71 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 95 | contains "[near(v[te],v[idx],J)[:,::3]]"
C72 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 104 | contains "outer(p,eps,v[te],v[idx],D[te],1,J)"
C73 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 60 | contains "nb=near(vd,vd,J)"
C74 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 61 | contains "gmed(eps[nb[s:s+ts]],40)"
C75 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py | 81 | contains "[41229201,seed]"
C76 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 133 | contains "好处归到中心"
C77 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 137 | contains "形状加中心，用 d_Q 与 d_池 的"
C78 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 218 | contains "先看上限与 κ 取 1 的折数"
C79 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r4_check_20261229.txt | 8 | contains "不调参 门槛零 共 73 批"
C80 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 414 | contains "残差为零的帧取零"
C81 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 90 | contains "与 m 重合的份，用长度不超过 1 的向量补足"
C82 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 238 | contains "命题对精确的 m 成立"
C83 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md | 79 | contains "菜单代价 c"
C84 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 123 | contains "S − CG（主对照）"
C85 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 163 | contains "S 减借菜单（各自可换窗）"
C86 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | 10 | contains "P12 批准四格原域造数演练"
C87 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 8 | contains "统筹指定 CL812"
C88 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "118 原岗量 241 环境"
C89 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 292 | contains "s_[te] > ch['tau']"
C90 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 298 | contains "K5.select_joint3(cs, tol)"
N01 | nocode | 本轮用户提出的讨论和权限范围。
N02 | nocode | 本人推导、判断和建议，未代批、派发或变更已签内容。
N03 | nocode | 咨询和台账的回读边界，未写入共享来源。
```