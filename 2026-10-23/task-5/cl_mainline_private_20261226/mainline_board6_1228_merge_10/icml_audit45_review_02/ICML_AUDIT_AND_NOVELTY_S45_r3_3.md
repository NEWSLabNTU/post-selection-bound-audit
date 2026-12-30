# 换对象比直接修正预测多带来什么？三项审计与 §4.5 专项查新 · 第三稿
Tier 1 - 把事后机会当成可部署增量会改变论文主张，可通过限定比较对象与证据范围纠正。〔[C01][N01]〕
Action: none

**内部讨论稿。** 本稿补齐第三稿英文摘要的就近引文，接替[第二稿](../icml_audit45_review_01/ICML_AUDIT_AND_NOVELTY_S45_r2.md)，回应[本轮判断](../../cl_dg_1227/JUDGEMENT_ICML_AUDIT_S45_20261228.md)。只以[第七版定稿](../MAINLINE_BOARD_6_20261228_r7_4.md)为总表，沿用原保护范围，不改总表、台账、登记和读取权限。表中真实读数均来自该版，合成手例独立于实际数据。〔[C01][C17][C18][N01]〕

## 一　审稿人最关心的是哪一个差额

**我建议写成一篇评估方法论文。** 对一个冻结的轨迹预测器，输入邻车名额固定。研究者已经掌握一份预测误差的先验。用它挑一换一候选，与直接用它修正预测相比，究竟多得到多少？这能改变领域里评价对象选择器的方式。按 [ICML 2027 贡献类型说明](https://icml.cc/Conferences/2027/ContributionTypes)，最贴合 Datasets, Evaluations, and Benchmarks，审计及评估设计本身可以构成贡献。当前最有力的证据是换对照会改变哪些结论成立，单独依靠凸性公式或毫米级平均提升，论证会弱得多。〔[C01][N02][N03]〕

**三项审计，两条贡献，一条识别边界。** 方法贡献是给同一候选搜索同时设立事后参照和同先验的直接修正对照。实证贡献是区分“本窗比借来的好”和“查本窗比不查更好”。最优的无约束输出规则一旦也看到候选，能完全复制换人。因此要问的是，在明确的可见信息、查询成本和修正规则下，查候选多提供多少可用改善。〔[C01][C02][C03][C17][N02]〕

### 推荐的论文标题与贡献句

> **What Does Agent Selection Add Beyond Direct Forecast Correction?**
>
> We audit fixed-budget agent selection in frozen trajectory forecasters by separating hindsight gains from gains attainable by a specified decision rule. We use the same predictive prior design both to score agent swaps and to correct the forecast directly, and report the additional candidate queries required by selection.
>
> Across three WOMD forecasters, seven swaps chosen from their predicted trajectories retained 98.2–98.8% of the mean hindsight gain. In four forecasters with paired donor controls, using the focal scene’s own candidates outperformed borrowing candidates from a speed-matched scene. 〔[C01] §§2.2、4.1〕
>
> 〔[C01][C25]〕 Only Wayformer showed an advantage over all ten fixed corrections in the four systems with simultaneous comparisons [C01][C25].
>
> In the fifth system, DenseTNT, the registered principal-axis correction outperformed selection. 〔[C01] §1.1〕 On swap-eligible windows, gated full correction achieved 1.477 times the mean gain of the hindsight oracle over native swaps, subject to a positive-control qualification. 〔[C01] §§1.1、2.1–2.3〕
>
> We use residual projections and distance to a prespecified family of corrections to bound how much of a proposed forecast change can improve upon that family. 〔[C01][C03][N02]〕

末句是方法陈述。正式摘要先写几何保留和实证对照，若篇幅不允许交代 DenseTNT 的原生起点、可换窗和 K6 例外，就把倍数留在正文第一张表。建议正文用 MTR 说明为何需要同先验对照，再用 DenseTNT 说明如何排除一个完整菜单。〔[C01][C17][N02]〕

## 二　目前证据能支撑到哪

### 审计一　事后上界给选择器标出了什么机会

- **可写。** WOMD 五格的原生单换事后改善 H 在全窗为 36.440–75.106 mm。看过未来、可以不动。NDPNet、AutoBot、Wayformer 在各自可换窗上，先取最大位移、再按输出距离选出的七个替换保留了完整均值的 98.2%–98.8%，等概率七个保留 35.0%–43.6%。两边最后都看未来。该菜单的事后价值能由少量候选保留，筛选本身用了全量前向。〔[C01] §4.1、§4.3〕
- **对解释有约束的证据。** 保留候选和误差幅度，在平面上平均旋转方向、指定线性时间形状，前三格零模型上界与实测上界均值之比分别为 0.480、0.478、0.480。对称且隐藏方向时，理论上的最优决策收益可为零。这个构造足以反驳“事后数值大就一定能选到”，比例不等于真实上界里由随机性造成的份额。〔[C01] §4.3、§4.5 [N02]〕
- **保留在小图和图注。** 共同可换窗按对象数分组，NDPNet、Wayformer 的完整搜索份额差为 +5.85、+6.28 个百分点，固定抽十五条时为 −0.22、+0.23。固定次数仍可能重复换入同一对象。逐格的十层车速调整未分出拥挤带来的策略优势。没有“多样性本身造成全部保留”“前向可省到七次”或“拥挤提升选择价值”的证据。〔[C01] §4.4、§7.3〕
- **要等。** H 从原生 P 起算，W1 从校准 C 起算。不能将 W1/H 称为兑现率。相同起点的 H_C、固定规则在七个候选上重新选择的收益、两类保留的差异，才回答事后压缩对实际规则有多大代价。固定最远首步后随机补六席是另一问，现有比较未隔离它。〔[C01][C03][C05]〕

### 审计二　为何直接修正是必要的科学对照

S 以 L(p)−L(p−d) 给位移 d 评分。固定先验给出的 p，放开候选约束，代理分数在 d=p 达到最大。这自然导出不带门的整段修正 C(F0)，允许按规则放弃时对应带门整段修正 CG(F0)。这只对代理分数成立。真实未来下，直接修正可能在菜单之外，不能拿它当菜单内最佳决策的上界或下界。校准起点 C 与修正臂 C(F0) 也要分开。〔[C01] §§0、2 [N02]〕

共用特征、折分和先验建模方式，各臂独立选参。S 另见候选输出并支付查询代价。用 **same prior design**，不用 **identical information**。登记 W2 始终是 S 对主轴修正 N6。CG 是论文解释的主对照，不能把它追写成原登记终点。〔[C01] §§1、2、8 [N02]〕

**全窗配对比较。** 同一批 5,858 个 WOMD 窗，各窗先平均三颗训练实例。单位为 mm，正值表示 S 的前三秒 Top-1 ADE 更低。前三列沿用逐项名义 95% 配对带。末列是模型内十项同时带对最小优势的投影，最高者按整批均值选，不能逐窗选。〔[C01] §§1.1、2.2–2.3〕

| 模型 | S − 借菜单 | S − N6 | S − CG(F0) | S − 十条固定修正中最佳者 |
|---|---:|---:|---:|---:|
| MTR | +0.590 [0.219, 0.972] | +0.591 [0.225, 0.962] | +0.122 [−0.209, 0.452] | +0.122 [−0.281, 0.525] 〔[C01]〕 |
| NDPNet | +0.393 [0.027, 0.761] | +0.503 [0.092, 0.909] | +0.291 [−0.065, 0.647] | +0.291 [−0.132, 0.714] 〔[C01]〕 |
| AutoBot | +6.672 [4.918, 8.500] | +1.209 [−0.574, 3.071] | +2.309 [−0.318, 5.211] | +0.689 [−1.566, 2.943] 〔[C01]〕 |
| Wayformer | +1.499 [0.856, 2.147] | +1.445 [0.828, 2.086] | +0.983 [0.391, 1.577] | +0.983 [0.299, 1.666] 〔[C01]〕 |
| DenseTNT | 本版未列 | −3.739 [−5.182, −2.301] | 本处全窗带未引，可换窗见下 | N6 已胜过 S，排除十项全胜。缺十项同时带，保留 K6 例外 〔[C01][C25]〕 |

**分母和问题要同时交代。** 上一稿把 AutoBot 可换窗的上端 3.477 误抄到全窗。全窗是 +0.689 [−1.566, 2.943]，可换窗是 +0.811 [−1.854, 3.477]。两处均未分出。〔[C01] §2.3 [C17][C18][C25]〕

- 看均值，四个完整格的最小点差都为正。按已定的十项同时带，只有 Wayformer 的最小差下端为正，其他三个未分出。〔[C01][C25]〕不能把“只有一个模型有证据”简写成“只有一个模型的点值更高”。〔[C01][C25]〕
- DenseTNT 的十条里包含事先指定的 N6。〔[C01][C21]〕最小优势不超过 S−N6，后者全窗原配对带已全负。故可写“五格只有 Wayformer 显示全面优势”，再明说四格有同时带、另一格有直接反证。不能写“五格均做了同一套同时检验”。也不能把 N6 的带当成十臂最小差的双侧带。〔[C01][C21][C25][N02]〕
- **DenseTNT 可换窗，S−CG = −80.09 [−96.32, −65.31] mm。** 第七版 §2.1 原留空可在论文引用时注明等价来源。§2.4 的“据其余外折选臂”五折都选 CG。原程序第 390、398 行先固定每折选臂并构造逐窗差，第 587–591、615–617 行才按原抽号取带。故每一抽的输入差都等于固定 CG 的差。这个数沿用原事后描述口径，不能挪入全窗列、严格嵌套内折列或十项同时带。〔[C01][C19][C21][C25][C29][C30][C31][C32]〕

**值得突出的一次交叉核对。** 四格点值均为 S 优于 CG、CG 优于借菜单。第二个次序直接由同窗的 S−借菜单大于 S−CG 得到，不能相减两个区间来断言 CG 显著胜过借菜单。MTR 尤其清楚，借菜单和主轴修正给出的 S 优势十分接近，带门整段修正把点差缩至 0.122 mm。换一个基准，核心主张就从“胜过这个策略”变为“尚未证明需要查询”。〔[C01][N02]〕

五格 W2 的原区间上端各低于本格参照 Δ。这是额外改善幅度的单向判断，负向结果也满足，不能推出绝对差小于 Δ、两者等效或所有应用中都不重要。DenseTNT 的 CG 相对原生增益为原生菜单 H 的 1.477 倍 [1.241, 1.736]，说明输出臂能超出原生单换集合的平均能力。K6 的 P1 未认证，P2 只支持特定植入被打断后衰减。还要等同起点 CG 对 H_C。〔[C01] §§1、2、5 [N02]〕

**能否提前排除校准菜单？** 设 G 是 CG 相对原生的改善，H 是原生单换事后上界，B 是校准增益，ρ_cal=L(C−P) 是同窗校准位移均长。H_C 从 C 起算，所有动作包括不动都随起点整体平移。逐个动作的误差变化受 ρ_cal 限制，取最小后仍成立。把两边的 B 消去，校准菜单与 CG 的窗口平均差满足下式。此 ρ_cal 与学生的解释门槛不同。〔[C01][C17][C20][N02]〕

> E[G−H] − Eρ_cal ≤ E[(G−B)−H_C] ≤ E[G−H] + Eρ_cal。〔[C20][N02]〕

表中可换窗的显示值给出 97.72−66.140 = 31.58 mm。若同一支持、颗权、折外校准和单位的位移均长低于未舍入差，可提前排除该校准菜单在本批均值上追平 CG。只知道 B=2.55 mm 不够，绝对增益给的是位移下界。靠近门槛时用全精度或带舍入余量的差。若要原配对下端，对每次共同重抽求 G−H−ρ_cal 的均值，下分位为正是充分条件，边际带不能直接相减。已定的同起点实测仍保留。〔[C01][C05][C17][C20][C25][N02]〕

**门槛能有多紧。** 用同一帧重复的手例，原生误差设为 250，取校准位移 c 长度 t 并令校准后误差为 247.45。让唯一替换的原生剩余误差向量为 ±(250−66.14)c/t，另可不动。〔[C24][C25]〕两种菜单的 H、B 及给定直接修正收益 97.72 都一样。取 t=40 时，CG 对校准菜单的优势可为 −8.42 或 +71.58，恰达上式两端。t=31.58 时下端可取零。这证明仅据这些量，一般无法提高该门槛。手例不拟合 DenseTNT 其他统计量。真实 ρ_cal 本轮未取。建议先利用原保管端已有同口径汇总，若没有就与同起点机制读取衔接。这不是增加访问的授权。〔[C24][C25][N02]〕

### 审计三　增量在哪里，能排除哪些解释

已有的部分拆分足以让审稿人警惕把总差读成选得更准。各自可换窗上，只有 S 出手时对 S−N6 的贡献，NDPNet 为 +0.729 [0.206, 1.252]，AutoBot 为 +3.085 [2.246, 3.927]。共同出手部分点值约 −0.008 和 −1.741，缺直接配对带。Wayformer 是非零代理。这些不能代替 CG 的出手标记。〔[C01] §3.1〕

AutoBot 的 nuPlan 留出提供一项不同的正证据。固定 S 开门窗、校准起点和菜单，S 胜同菜单均匀替换 7.076 mm，日带 [4.776, 9.376]、聚类带 [3.918, 10.234]。这说明选哪一条有价值，参照限均匀替换。该格 W2 的两种区间都含 Δ。另两格留出没有本版可引读数。五个模型共享场景，某格过零另一格未过，不能据此写成跨模型差异。〔[C01] §§1.1、6、7.2 [N02]〕


## 三　§4.5 的数学究竟给了我们什么

### 先区分两个最大值，再说可预测性

记 u=y−x，U 为逐帧单位残差，零帧取零。L 为平均欧氏长度，内积使用同样权重。对整条位移 d，有 D=L(u)−L(u−d)≤g=⟨U,d⟩。负投影足以判有害，正投影不保证整步有利。非零帧可由平方根切线和三角不等式取较小余项。AutoBot 有害删除超过 1 mm 者，Top-1 下 g<0 的平均比例为 0.975，登记伴随点值。0.893 属于事后选模态的 minADE6。它们是条件于已经有害的删除比例，不能代替换人收益或事前判别准确率。〔[C01] §4.5 [C11][C12][N02]〕

令 A 是当时信息 I 已知、含不动的整条候选位移集合，b=E[U ∣ I]，h_A(w)=max_{d∈A}⟨w,d⟩。下面的 O 和 V* 只在这一节指同起点同菜单的两个最优值，不是机制读取的臂名。〔[C01][N02]〕

- 看完未来再选，O=E max D(d) ≤ E h_A(U)。每个动作先用凸性，再取最大。〔[C01][N02]〕
- 只能用 I，V*=sup_π E D(π(I)) ≤ E h_A(b) ≤ E h_A(U)。先对已选位移取条件期望，后一个不等号来自条件 Jensen。不能每帧选不同动作。〔[C01][N02]〕
- b=0 时 V*=0，因为可不动。要使同样结论约束直接修正，条件信息要涵盖其实际输入。若完全不限制连续修正的步长，非零 b 的线性支持上界可为无穷。没有把 E h_A(b) 当成实测，也没有以训练出的先验 p 替代 b。〔[C01][N02]〕

### 同信息的极限和实际比较必须分开

**命题。** 固定起点和三秒 Top-1 ADE，预测时信息 I₁ 包含先验和全部候选输出。每个选择器给出的位移都是 I₁ 的可测函数。因而任意菜单策略的最优期望改善不超过看到 I₁、允许任意逐帧输出修正的最优期望改善。后者可以直接复制前者。若期望有限、可测选择存在且无跨帧可行性约束，最优位移可逐帧取残差的条件几何中位数，未必唯一。若要求整条轨迹符合动力学，逐帧最优未必可行。参见 [Chaouch 与 Laïb，式 (1)–(3)](https://arxiv.org/pdf/1304.4300#page=4)。〔[C01][C17][N02][N03]〕

这个对手也要看到候选，不能据此省掉候选查询。更适合论文的是把固定策略 q 与 S 的总体差写成以下恒等式。令 I₀ 为廉价对照实际可见的特征及先验，I₁ 在此基础上再看候选。r₀、r₁ 分别是两套信息下无限制修正的最小期望误差，r_A 是 I₁ 下限于菜单的最小期望误差，r(q)、r(S) 是给定策略的期望误差。所有项基于同一支持和损失。〔[C01][C17][N02]〕

> r(q)−r(S) = **[r(q)−r₀] + [r₀−r₁] − [r_A−r₁] − [r(S)−r_A]**。〔[N02]〕

四个方括号均非负。依次是直接修正未用好已有信息的损失、增加可见信息的最优风险下降、只能选菜单的损失、具体选择器没选好的损失。若 I₀ 已含所有原始输入、固定预测器及其所需状态，候选可由 I₀ 确定，第二项为零。计算上得到一种好用的表示仍可有价值。若 I₀ 限于先验特征，第二项才可能为正。候选再有用，菜单限制也可能抵消它。这个分解用于说明不能识别什么，四项不是现有表可以分别估计的实测量。〔[C01][C17][C25][N02]〕

**同样的比较结果，两种信息来源。** 一帧二维，符号 s 等概率取正负，直接修正 q=p=(4,0)，本窗可选不动或 (4,3s)。借菜单用独立符号，双方均按同一先验打分，因此都出手。真实残差是 (4,as)。便宜特征中有一位 X，世界甲的 X=s，世界乙的 X 与 s 独立。直接修正都忽略这位。〔[C24][C25]〕

| 手例 | S 比直接修正多赚 | S 比借菜单多赚 | 新增候选的最优风险下降，甲 / 乙 |
|---|---:|---:|---:|
| a=1.5 | 0 | 1.5 | 0 / 1.5 〔[C25]〕 |
| a=3 | 3 | 3 | 0 / 3 〔[C25]〕 |

第一行给出与 MTR 相似的读法困境，实测的区间含零当然也允许非零效应。第二行说明即便两种比较都判正，也不能识别新信息。两世界在给出的比较上相同，若能获得完整条件分布当然可以区分。它们是逻辑手例，不能据此判定某个真实模型的成因。〔[C01][C24][C25][N02]〕

**我建议在论文证明后补的一步，不增加读数。** 对任何事先可执行的直接修正 q，令 b_q=E[单位方向(u−q) ∣ I]，I 包含 q 和可见的菜单。在 q 处再用一次同样的不等式，就得到〔[C01][N02]〕

> V* − E D(q) ≤ E max_{d∈A} ⟨b_q,d−q⟩。〔[N02]〕

这一步解释了对照应当怎样改变科学问题。要胜过修正，需要替换相对修正还沿着**修正后**可预测的误差走。原生误差方向可预测，本身不够。选择 q 仍可能不够好，因此还要问一族 q 是否追得上。这里的总体上界与下文看完答案重配的经验比较不同，也不能用共同行动那一行“再加原位移”代替 d−q。〔[C01][C05][N02]〕

**两个界减出来的量不可充当未兑现的毫米数。** 只看一帧、一维、两种等概率未来，菜单是 0 或 3，事前看不见未来。下表用精确分数枚举，与真实读数无关。〔[C13][C14]〕

| u 取值 | 事后投影上界 | 事前投影上界 | 实际事后最优 | 实际事前最优 |
|---|---:|---:|---:|---:|
| 1 或 4 | 3 | 3 | 1.5 | 1 〔[C14]〕 |
| −1 或 1 | 1.5 | 0 | 0 | 0 〔[C14]〕 |

第一行没有方向不确定性，但知道幅度仍能避免走过头。第二行知道方向也救不了过大的步长。两上界之差只等于线性化问题中知道未来的价值，在原损失下既非普遍上界也非普遍下界。〔[C14][N02]〕

### 整族修正能排除什么

同一批窗、种子、帧和评价权重，固定实际产生的各路位移。u=y−C，v 为底加本窗相对 C 的位移，K 为指定分组和系数约束下的修正锥。记 d_K(w)=inf_{k∈K} L(w−k)，R=d_K(u)−L(u−v)。这里 R 比较本批输出与重调后的最小误差。v 不是单用 S。〔[C01][C03][C04]〕

取 z 满足每帧范数不超过 1，且对所有 k∈K 有 ⟨z,k⟩≤0。令 ε=d_K(u)−⟨z,u⟩。加减同一内积得到〔[C01][N02]〕

> R = ⟨z,v⟩ + ε − [L(u−v)−⟨z,u−v⟩]。当 ε=0 时，**R ≤ ⟨z,v⟩ ≤ d_K(v)**。〔[C01][N02]〕

括号非负。极锥约束给出 ⟨z,v⟩≤d_K(v)。三角不等式单独给 R≤d_K(v)，这半边甚至不需要凸性。固定输出、允许目标任意变化时令 u=v 即达到等号，所以仅凭输出无法统一压低这个上限。若存在非唯一的最优 z，瞄准数可变，须报告宽度。数值可行不等于精确最优，ε 不能抹去。〔[C01][C03][N02]〕 近似证书只在附录写 R≤min{d_K(v),⟨z,v⟩+ε}。例如 K 只含零，u=3，v=1，取可行 z=0，两个上限分别为 1 和 3，R=1。〔[C25]〕精确时取小多余，近似时有实际作用。d_K(v) 在给定各路输出和列身份后无须目标坐标，但不能因此推断所有折外位移都能免标签重建。〔[C01][C03][C25][N02]〕

**正文最值得保留的解释。** 精确最优时，d_K(v)−R 恰等于两个非负差之和。前一个 d_K(v)−⟨z,v⟩ 量出难以模仿的幅度有多少没有投向剩余误差，后一个 L(u−v)−⟨z,u−v⟩ 量出线性投影对真实改善高估多少。第二项可含步幅和方向变化，不能单独叫“步长损失”。这两项随所选最优 z 改变，总和不变。K 只含不动且 z=U 时回到 D≤g。〔[C01][N02]〕

手例取 K 为横轴，v=(0,3)。u 依次为 (0,4)、(0,1)、(0,−4)，新动作距离都是 3，瞄准为 3、3、−3，实际 R 为 3、−1、−3。即使知道动作有多难模仿，甚至知道瞄准得一样好，仍判不了收益的符号。上界负责排除，判正要靠真实损失和可行的对手误差下界。〔[C13][C14][N02]〕

## 四　拿到机制读数后，什么会让我改写结论

| 想写的句子 | 必须看到什么〔[C01][C02][C03][C04][C05]〕 | 若未分出 |
|---|---|---|
| S 的优势主要发生在共同出手的窗 | S−CG 分开报只有 S、共同、只有 CG 的同分母贡献，按原方案看配对带和量级。若差来自补位，要看原来关门的 CG 若出手会怎样。〔[C01][C05]〕 | 只报总差，不写选择动作更准。〔[N02]〕 |
| 当前整个校准单换菜单仍不及直接修正 | 同窗同起点 CG 改善减 H_C 的带下端为正。即使知道答案也追不上才适用。〔[C01][C05]〕 | H_C 较大不等于有决策时能达标的选择器。〔[N02]〕 |
| 修正已重新配权，加入本窗查询仍改善 | 补充 02 甲为正。乙检验已用学生后再加查询。丁允许两边各自重配，F−V 固定原配方换学生。〔[C01][C02][C03]〕 | 只限定本次拟合的分辨率。丁或 F−V 为正都可能由学生漏学造成。〔[N02]〕 |
| 指定修正和借菜单组合看完答案重调也追不上 | 补充 03 在实测位移上逐步给足权重、补出手、完整 p_S 两轴和三种借法。B₃−V 的保守左端须为正，报告数值误差。〔[C03][C04]〕 | 只用可达到的权重说明能追至何处。证不出不等于已追平。〔[N02]〕 |
| 本窗比指定借法好，差异不只出在选参 | 同一规则与同一权重，两套配方分别只换菜单，按签署附页处理无供窗。无门、同长度的朝向比较只量平均投影。〔[C03][C04]〕 | 不把己行的单个正值写成依赖本窗的必要收益。〔[N02]〕 |

**最有判别力的检验是嵌套比较。** 精确优化且支持一致时，指定对手组合的剩余 B₃−V 不高于补出手后的剩余，也不高于甲或己。若甲为正而最后一层证不出，仍可写“这套折外策略获益”，不能升级到“指定组合无法替代”。若最后一层有保守正下端，也须限定为这批窗上列明的组合和选参规则。这种事后压力测试不能替代新场景泛化试验。〔[C02][C03][C04][N02]〕

**五格值得分工，但不能预写答案。** Wayformer 查固定十臂优势能否经受重配。MTR 查本窗优于借法为何与主对照未分出并存。NDPNet 查相对 N6 的补位是否保留到 CG。AutoBot 查不同速度段的正负抵消与真实共同窗。DenseTNT 查 CG 对同起点 H_C 的强排除。前四个原定机制格与另案 MTR 需区分，学生在合成正控恢复 99.7305% 不等于真实格可替代。〔[C01] §§3–5、7.2、9.3 [C02][C03][C04][N02]〕


## 五　专项查新，数学先例与对象选择分开判

**查的是什么。** 沿[早期台账](https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU)的先例分级、[研究日志第 185 条](https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk)及[科研总表台账（二）](https://docs.google.com/document/d/1iYTes7bJ0gYXw1yy0DCWM6__uN9Mq4m3VkyTuQWdV5U)中关于冻结、相同先验与候选访问的修订，先找能推翻窄主张的例子。本文不把旧查新对实验配对的结论当成数学优先权证据。〔[C06][C07][C08][C09][N03]〕

本次按公式的同义表述检索公开网页、arXiv 摘要及正文、会议和期刊原稿，再按历史卡片回查。数学检索词包括 conditional spatial median、mean unit direction、support function value of information、Frank–Wolfe gap、distance to convex cone、polar cone certificate、forecast combination、norming functional。应用检索将 motion forecasting 或 trajectory prediction 与 agent selection、leave-one-out、oracle、fixed capacity、swap、counterfactual sensitivity、forecast correction、residual projection、frozen 交叉组合。核到公式或表格的给定位，仅有项目页或摘要的降低证据等级。未做全数据库系统综述，未重复扫描旧名单全部正文。〔[C06][C07][C08][C09][N03]〕

### 数学先例

| 关系 | 直接先例和对应关系 | 判断 |
|---|---|---|
| 单动作 D≤g，及两种投影上界 | [Jaggi，ICML 2013，§2 式 (2)](https://proceedings.mlr.press/v28/jaggi13.pdf#page=2) 用凸目标在当前点的线性化给最优差上界。〔[N03]〕对每个给定菜单取凸包，在零位移分别线性化实现损失和条件风险，线性极值与原菜单相同。〔[C01][N02]〕 | 原问题仍只能选离散动作。〔[C01]〕投影上界对应标准 Frank–Wolfe 间隙。可写命题和证明，不称新优化界。〔[N02][N03]〕 |
| 条件平均误差方向 b | [Chaouch 与 Laïb，式 (3)–(5)](https://arxiv.org/pdf/1304.4300#page=4) 给条件几何中位数风险的梯度。[Yang，命题 2.1 与定理 2.2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9B6842019836B4D0A572EB9EF28BA764/S1461157020090531a.pdf/div-class-title-riemannian-median-and-its-estimation-div.pdf#page=4) 处理原子质量。 | 无零点质量时是负梯度。零帧取零仍给合法次梯度，有原子时不能将它说成所有方向的精确导数，也不能说 b=0 必要。〔[N02][N03]〕 |
| 先择优还是先取条件均值 | [De Lara 与 Gossner，命题 3.1、式 (A.16)](https://gossner.me/assets/papers/payoffs-beliefs-duality-and-the-value-of-information.pdf#page=16) 用支持函数表达信息价值。[Bertsimas 与 Kallus，式 (22)](https://arxiv.org/pdf/1402.5481#page=21) 区分知道未来、用特征决策和无特征基准。 | 前者原文在信念空间。本文对条件已知的菜单、线性化的轨迹收益应用同一结构，不能声称首创信息差。〔[N02][N03]〕 |
| 整族 K 的最短距离与投影 | [Kwon，JMLR 2021，命题 4](https://www.jmlr.org/papers/volume22/20-1019/20-1019.pdf#page=5) 直接给任意范数下闭凸锥距离的极锥表示。[Luenberger，§5.13 定理 1](https://math.oregonstate.edu/~show/old/142_Luenberger.pdf#page=156) 给更一般的凸集最小范数对偶。 | 取本文的帧平均范数和带权内积即可。近似对偶缺口由弱对偶得到。R≤d_K(v) 仅用三角不等式。〔[C01] §4.5 [N02]〕无独立数学首创主张。〔[N02][N03]〕 |
| 用拟合后残差评价新方向 | [Dereventsov 与 Temlyakov，第 11 页](https://arxiv.org/pdf/1801.06198#page=11) 讨论赋范泛函与贪心逼近。[LPBoost，算法 4.1 前](https://eprints.soton.ac.uk/259005/1/mlj.pdf#page=12) 用对偶变量检验新增列。 | 已有相近方法动机。本文的 v 是固定的完整输出位移，R 的问题不同于加入新列后再任意调步长。〔[N02][N03]〕 |

### 应用先例，哪些主张已经不能写

- **知道答案选人，已有直接实验。** [Urano 等，表 2](https://arxiv.org/pdf/2506.18291#page=4) 在行人预测中逐人遮蔽、选最好的预测，明确作为不可部署上界。[Jost 等，§III 与结果表](https://arxiv.org/pdf/2604.03463#page=3) 用未来结果评价邻车子集并作 Shapley 分析。不能声称首次量化对象选择的事后上界或首次发现邻车可能有害。〔[N03]〕
- **冻结预测器和固定名额也不够新。** [Peisen Yang 的预印本记录](https://doi.org/10.5281/zenodo.23137015)仅核到[公开索引摘要](https://benchmark-radar.org/records/zenodo/23137015/)，已有冻结模型、固定邻车预算、逐车敏感度蒸馏和在线选择。实验全文待核。它是最值得优先核查同先验输出对照的一篇。〔[C07][N03]〕
- **跨模型审计和上下文干预已有基础。** [Beyond Accuracy 项目页](https://beyond-accuracy.github.io/)与[代码说明](https://github.com/beyond-accuracy/beyond-accuracy)已覆盖多模型邻车依赖及跨训练实例稳定性，仅据项目材料。〔[C01] §4.3 与项目材料对照 [N03]〕[CausalAgents，§4.1](https://arxiv.org/pdf/2207.03586#page=7)已有删除控制和速度分析。均不足以支持我们独占“多模型审计”这个说法。〔[N03]〕
- **先验在输入端还是输出端使用，已有跨领域比较。** [DeFeeNet，CVPR 2023，§4.6 表 5](https://arxiv.org/pdf/2304.04496#page=8)比较人体动作预测中反馈偏差与输出修正。[Rolf 等，AISTATS 2020](https://proceedings.mlr.press/v108/rolf20a/rolf20a.pdf#page=8)比较利用结构信息的方式。旧卡片 A24 [R²-VLA](https://arxiv.org/abs/2612.30211) 与 S-A01 [Plans Are Not Executions](https://arxiv.org/abs/2610.22041) 是驾驶规划里的邻近对照，改变的是条件表示或自车规划候选。不能主张首次比较先验使用位置。〔[C06][C07][C08][N03]〕
- **更直接的冻结预测器先例。** [Liang 等，ICLR 2026，§5.1 表 1、3](https://proceedings.iclr.cc/paper_files/paper/2026/file/6f7d90b1198fec96defd80b5ebd5bc81-Paper-Conference.pdf#page=7) 已并列比较冻结时间序列主干的输入软调整 Ada-X 与输出残差修正 Ada-Y，主干固定，适配器仍可训练。[命题 2.1–2.2](https://proceedings.iclr.cc/paper_files/paper/2026/file/6f7d90b1198fec96defd80b5ebd5bc81-Paper-Conference.pdf#page=3) 还涉及修正、输入响应和残差的局部对齐。[§5.2 图 3 与表 4](https://proceedings.iclr.cc/paper_files/paper/2026/file/6f7d90b1198fec96defd80b5ebd5bc81-Paper-Conference.pdf#page=9) 比较学得掩码与随机保留或移除，另列无预算时与原预测比较的结果。未在这些比较中见到同一对象选择先验的输入换人与输出臂、逐窗未来择优及整族检验。该文应与 DeFeeNet 并列，排除“首次在冻结预测器上比较输入与输出调整”。〔[C17][N03]〕
- **输出侧与更广义的事后选择。** [FutureLift，表 4](https://arxiv.org/html/2610.22215v1)在冻结候选上做关系修正。[Miss-Rate-Oriented Candidate Scoring，表 1](https://arxiv.org/html/2612.40600v1)比冻结预测器的输出候选打分。[临床策略的 oracle gap](https://arxiv.org/abs/2612.00931)和[世界动作模型的 Selectable Headroom](https://arxiv.org/abs/2610.37196)已直接质疑事后最优与可用收益的距离。后两项按预印本论点引用，具体随机性和动作机制与本文不同。〔[N03]〕
- **未排除。** 旧 Crossref 未读名单有 143 条，后续索引记录取得并查相关章节 15 条。[IPF-RNet](https://doi.org/10.1109/ICUS70319.2026.11801745)与[ARNet](https://doi.org/10.1109/CVCI63518.2024.10830267)仍按历史摘要线索看待，未取得全文。不能由摘要未写某臂断言没有，也不据此断言联合训练。〔[C09][C10][N03]〕

**专项查新的结论。** 在核到的材料中，尚未确认有轨迹预测工作把同一先验设计的固定预算输入换人、直接输出修正和事后修正族的残差投影检验放在一起。更有意义的优先权判据是前两项能否在冻结预测器上直接配对。不能为了保住首次而不断追加数据集、模型数和求解细节。即使明天找到相同配对，仍可陈述本研究自己的实证结果，理论公式的数学归属也不变。〔[C06][C07][C08][C09][C10][N02][N03]〕

如果保留优先权句，只放相关工作，表明检索边界。摘要优先用上文的肯定式贡献句。〔[N02]〕

> In the work we reviewed on agent selection for trajectory prediction, we found no direct comparison between using the same prior design to select fixed-budget agent swaps and using it to correct the output of a frozen forecaster. 〔[N02][N03]〕

## 六　审稿建议

我的取舍是正文用一张图说明事后保留和随机方向对照，一张配对表同时列借菜单、N6、CG 与固定族。用短命题解释为什么两类方法要比较。机制数据到齐时，把最有判别力的同起点排除或整族比较移入正文，所有已定行仍按原方案交代。若最强对手下界未分出，主张停在“这几种对照回答不同问题，且会改变结论”。若上界很松、真实格也排除不了解释，保留结论边界，长证明和数值细节放附录。〔[C01][C02][C03][C04][C05][N02]〕

审稿人最有力的质疑是“只证明你手里这一种 S 不够好”。能回答它的是同起点下 CG 直接越过 H_C，或在相反方向上，一个实际方案胜过已明确界定的强对手。若这两种证据都没有，论文仍有对照设计与评估证据，但不能升级成对象选择或直接修正普遍更好的结论。〔[C01][N02]〕


<details><summary>阅读范围、复核与版本依据</summary>

结果只据第七版汇总及方向登记读数。机制按正文、条款和附页核定义，旧查新材料定向读有关章节，公开文献的覆盖层次见 §五。未开逐窗材料、留出原件或标签，未重算真实收益和区间，未改动登记。第零步见本版回执及绑定记录，手例以 Python 标准库精确分数验证，无随机抽样。〔[C01][C11][C13][C14][N01]〕

上轮手例与工具记录见[前次原始验算](../icml_audit45_review_01/records/premises.txt)，查新及背景证据沿同一底稿，另核 Liang 等正式论文。〔[C13][C14][C15][C16][N03]〕

本轮用本机 Python 3.9.13 的标准库，分别以 python -B -u 运行 sources.py、review.py、trace.py。已核[源件与回执](records/sources.txt)，对照判断稿九项行引文与原方法，另用有限枚举与确定性二维构造[独立验算](records/review.txt)。未重跑他方随机测试。原程序只查文本相关段，不执行。〔[C17][C19][C21][C22][C23][C24][C25][C28]〕

[本轮扫描](records/trace.txt)覆盖本会话记录第 33786–33982 行的 28 条外层输入，未见扫描词命中，工具版本摘要见扫描末尾。嵌套工具未展开。截点后仅核对本轮材料、编写与核验本稿。公开文献有并行核阅。〔[C26][C27][N01]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261228_r7_4.md 前提。§一至六的唯一结果底本。〔[C01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提。§四的折外比较定义。〔[C02]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提。§三、四的修正集合与强判据。〔[C03]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 前提。§四按签署解释补足等价与缺供窗定义。〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提。§二至四的五行定义。〔[C05]〕

SUPERSEDED-OK REPORT_NOVELTY_DEEP_20261223.md 背景。§五首轮查新。〔[C06]〕

SUPERSEDED-OK GATE_NOVELTY_SUPP01_20261224.md 背景。§五补查核定的旧口径。〔[C07]〕

SUPERSEDED-OK REPORT_NOVELTY_DEEP_SUPP01_20261223.md 背景。§五补查对照卡片。〔[C08]〕

SUPERSEDED-OK INDEX_CROSSREF_20261226.md 背景。§五未读全文的覆盖边界。〔[C09]〕

SUPERSEDED-OK OWN_LOOKUPS_SUPP01_20261224.md 背景。§五摘要线索。〔[C10]〕

SUPERSEDED-OK PROJECTION_SIGN_FIELDS_20261211.json 前提。§三已收的有害删除方向读数。〔[C11]〕

SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 背景。§三登记指标的历史定义，候选文本不作放行依据。〔[C12]〕

SUPERSEDED-OK premises.py 工具。§三手例和原件绑定。〔[C13]〕

SUPERSEDED-OK premises.txt 前提。§三手例原始输出。〔[C14]〕

SUPERSEDED-OK trace.py 工具。本会话记录扫描。〔[C15]〕

SUPERSEDED-OK trace.txt 工具。本机扫描的原始输出。〔[C16]〕

SUPERSEDED-OK JUDGEMENT_ICML_AUDIT_S45_20261228.md 本轮判断件，提供复核问题。〔[C17]〕

SUPERSEDED-OK ICML_AUDIT_AND_NOVELTY_S45_r2.md 第二稿，保留误抄处供对照。〔[C18]〕

SUPERSEDED-OK DELIV_SEC4_20261226_r4.md 原方法交付，核 §二选臂与配对。〔[C19]〕

SUPERSEDED-OK CALIBRATION_COSINE_REVIEW_20261222_r2.md 历史推导，核 §二整体平移界。〔[C20]〕

SUPERSEDED-OK deep_sec4_01.py 原程序文本，核 §二配对次序。〔[C21]〕

SUPERSEDED-OK sources.py 工具，稿件与回执身份核对。〔[C22]〕

SUPERSEDED-OK sources.txt 前提，第零步观察值。〔[C23]〕

SUPERSEDED-OK review.py 工具，源文对读和有限手例。〔[C24]〕

SUPERSEDED-OK review.txt 前提，§二和三验算结果。〔[C25]〕

SUPERSEDED-OK trace.py 工具，本轮调用扫描。〔[C26]〕

SUPERSEDED-OK trace.txt 工具，记录本轮扫描范围。〔[C27]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_ICML_AUDIT_S45_20261228_2.txt 本轮判断稿的配套回执。〔[C28]〕

</details>

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C06 | sha | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 8779889d864e9bdab9410ad633ae246f611555d0e8058b5279bec38c0730d6b0
C07 | sha | T5\cl_mainline_novelty_gate_record_20261223\GATE_NOVELTY_SUPP01_20261224.md | 7ea142caaed81d66771a566cc5a6e146045142042504c2f8f0bb8a6bb16dfb7e
C08 | sha | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | f9ac23918d17384c8970e1518095f51d26d8b0fd09c25d57337958943d01ad46
C09 | sha | T5\novelty_crossref_20261226\INDEX_CROSSREF_20261226.md | 558fcaa7298a63c85466a0970ac960a9f8f25b1d3ec44376c7b3ffec39fc577e
C10 | sha | T5\cl_mainline_novelty_gate_record_20261223\OWN_LOOKUPS_SUPP01_20261224.md | 92ad068c6de22a5ee7b8fcb45d331a9b194180c114c3ef15bbb6a4d25cf346b9
C11 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 487a8aff3e71ba8055643060ab8b471dc71c0caef4fd00631ed7e10c0691d481
C12 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C13 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_01\premises.py | 960319de17c67faea247bc0c19dccdf6f9e537e8e4077e78bee70157d67a3e84
C14 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_01\records\premises.txt | ea21b0cbaa84deead7f0cc4e4027fa6ad97b392f289193c7ff0af067334dc5e0
C15 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_01\trace.py | 1017eb68409abb408d83f26c686859c2f9bfdb5a12d02ec95685a4a4517cb758
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_01\records\trace.txt | cb67d074903e3d4571ffb395ff9627f81eb63deb27a63ebdc256f1f38a8b59bb
C17 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_ICML_AUDIT_S45_20261228.md | 22e254c621e1d859548594531954c477006b362ddae7e1aa5cafa9b0b4bc1d24
C18 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_01\ICML_AUDIT_AND_NOVELTY_S45_r2.md | f3bc7cc123084832dfc678bb786f4cb484c2aaf55b3af7c05b8144cd863a0931
C19 | sha | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013
C20 | sha | T5\cl_mainline_operations_20261222\CALIBRATION_COSINE_REVIEW_20261222_r2.md | 96a9d6190e283a2c40f25754f7b4f13901cf8ef7312abff088cdb0ca49ddc633
C21 | sha | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0
C22 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\sources.py | d2aabcc9a6205c06317c287b83b3e6f260bbad54b8dfc6310f046f30abfd7254
C23 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\records\sources.txt | 162bb9bf8a2aca21b6938b2127501e49105d81094ddbdc3f731f064640cdedef
C24 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\review.py | a2578d6e5437e37a6d4c5f01b8b199e7c45a39d4ce0fc8b0dde542cdbe6aebd4
C25 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\records\review.txt | 664251f087fb51ccd69a9782a79f7bbd4fb0a7e4264a4f250dec6b5dbb753e72
C26 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\trace.py | 0ebe9f3be14776c0ce2e6fe2fddd6d410eeeca5db6a85b407c3af0ef3914fd62
C27 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\records\trace.txt | b0950ba2d2a5a5387eaf87f43b20e45f87e14aed0ee4ca709461ee389860b93f
C28 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_ICML_AUDIT_S45_20261228_2.txt | f358045521a3e97e3a90b1929c0350b5a41b6f015b29d01e3cb05e3c4298d947
C29 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 390 | contains "c_oof ="
C30 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 398 | contains "S[m] - G[TEN[c_oof[f]]][m]"
C31 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 589 | contains "addcol((m, sup, 'oof'), d, U)"
C32 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 591 | contains "D.draw_means(M, np.column_stack(cols))"
N01 | nocode | 审阅范围、论文建议与未做的工作。
N02 | nocode | 本文数学推导、解读与英文草拟。
N03 | nocode | 公开文献原文或摘要与台账摘意，见正文链接及位置，未用作实验执行声明。
```