# 论文主线总表（六）科学讨论　候选输出比先验多知道什么？

Tier 1 - 若把额外输入、算法改进和条件信息混为一谈，论文会夸大机制证据。可在实读前用反例和原表修正解释。本件仅为内部科学讨论，未改变原设计。〔[N01][C01][C02]〕
Action: none
Kind: supplement

2026 年 12 月 26 日，主线总表（二）。接[本轮判断](../../cl_mainline_threeway_20261226/JUDGEMENT_CODEX_OWN_MENU_AND_FALLBACK_20261226.md)、[补充 02 第二版](../../cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md)、[上一轮反例](../loss_split_20261226/LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md)和[总表（六）](../../cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md)。按[台账（二）22:32 条](records/sources.md)的时序，第一版提议已撤回，第二版和补位方案在讨论中。本件不批新取数。〔[C01] 5–14，[C02] 5，[C29] 3–7〕

## 一　先定论文要回答的对象

**我的判断是保留信息问题，分开做两个实验。** 当可以找到先验完全相同的独立场景时，检验本窗所选输出与本窗未来是否特别匹配。当先验几乎不重复时，先研究只看先验的非线性规则能把候选策略复现到什么精度。加权组合本身回答实际效果问题，值得研究，但无法替代这两项。〔[C01] 9–12，[C02] 18–40，[N01]〕

**最值得先做的纸面修改。** 补位先沿第五版原有的四组账，把“会开门”与“门开后需要用哪一种位移”拆开。第二版保留实际 ADE 和折外比较，改写表中两条正面结论，补上权重不唯一和性质 17 的盲点。额外信息只在有辨别力的支持上议定实验，不把新对照接入既有流程。〔[C04] 38–53、117–120，[C05] 7–24，[C08] 3–4，[N01]〕

### 哪一种“先验”〔[N02]〕

|条件量|能问的问题|局限|
|---|---|---|
|完整场景、模型参数及全部生成条件|模型输出还能引入新的外部观测吗|若计算是确定的，输出已经由这些量决定。这不说明无需计算它就能低成本作出同样决策。〔[C01] 10，[N02]〕|
|S 的 60 维修正场 $p_S$，固定训练实例和拟合物|所选动作相对于这个压缩表示，是否还与未来误差相关|是对上轮两个世界最直接的问法。不能把结论自动扩大到原始特征。〔[C03] 78–109，[C04] 27–36〕|
|候选前向前允许使用的输入 Z|候选输出在完整的一次前向对照可见量之外还带来什么|需列明 F0、原生与校准侧可用量、速度层和门、可替换性等。只给带门后常为零的两个向量，会把没给基线的先验本身也算成新增价值[N10]。〔[C06] 72–104，[C07][C10] 160–173、206–232、308–379，[N02]〕|

本轮判断第 10 行关于完整场景的说法成立。由此停止对 $p_S$ 或 Z 的研究，逻辑上跨了一步。反过来，也不能从维数猜 $p_S$ 丢失了多少信息。参考程序先对 F0 标准化再以仿射映射输出 60 维预测。固定模型和非零尺度时，若线性部分在有效输入空间上是单射，场可以保留全部有效线性输入。实际秩、数值精度与其他先验变量覆盖范围本轮未测。〔[C10] 181–204，[C12] 59–81，[C13] 60–69，[N02]〕

下文 $u=y-C$ 为相对校准的未来残差，$A$ 为某个待审计的修正位移，$L$ 为三十帧二维范数的平均，$R(A)=E L(u-A)$。A 可以是实际 S 位移，也可以是训练侧定好的组合输出，两者分开报告。先验以外的信息、最佳 ADE、指定算法的 ADE 分三层。〔[C04] 27–36，[N02]〕

- **条件信息。** 检验 $u\perp A\mid Z$。若 $A=f(Z)$，独立成立。反向不成立，A 可以包含与未来无关的额外噪声。看见同一 Z 配到两个不同动作，至多说明动作没有被 Z 唯一决定。〔[N02][C03]〕
- **决策价值。** 比较只看 Z 和看 $(Z,A)$ 的最优预期 ADE。若两者的最优位置一样，额外信息可能没有毫米价值。固定一条候选策略的价值与所有利用候选的最优策略也不同。〔[N02][C02]〕
- **算法价值。** 第二版比较指定的三个线性组合，直接报告折外毫米数，最容易贴近真实任务。它不覆盖所有 Z 的非线性函数。这一区分与 [Williamson 等的变量重要性框架](https://arxiv.org/abs/2004.03683)一致[N17]。〔[C02] 18–39，[C29] 8–12，[N03]〕

## 二　一个能把甲乙分开的实验

### 2.1　把整段动作放到先验相同的另一个窗里〔[N02]〕

在同一训练实例、同一外折、同一套已拟合参数和同一预定支持内，取独立场景 i、j，要求 $Z_i=Z_j$。配对不看未来。各自保留自己的校准起点。将整段预测修正互换，弃权是零位移[N11]。两窗交叉使用同一坐标约定。定义每对的平均损失增加〔[N02]〕

$$
T_{ij}=\tfrac12\{L(u_i-A_j)+L(u_j-A_i)-L(u_i-A_i)-L(u_j-A_j)\}.
$$

如果两次修正都只是同一先验的任意确定函数，则逐对 $T=0$，哪怕这个函数非常复杂。再放宽到条件独立，给定相同 Z 和两份动作，两个未来残差仍可交换，故期望为零[N12]。持续的正差表示各自动作与各自未来更匹配，负差也可提示反向联系。零均值不能证明条件独立。这里交换的是位移，不要求它在另一窗可执行；它是统计诊断，不能冒充改换对象的部署收益。〔[N02]〕

**怎样检验。** 优先用独立评价集或一个事先定好的外折，训练和调权全在其外。对不重用场景的配对，条件于已拟合规则、Z 与动作，按对交换两个未来的归属，等价于对 $T_{ij}$ 独立翻号。只有在独立单位和条件可交换性成立时才这样解释。m 个有非零差的独立对，一侧精确检验最小可能概率为 $2^{-m}$。这只说明分辨率，五对不代表功效足够。若使用所有相同 Z 组内的配对，一次置换整个组的归属，不能把所有两两组合当独立样本。〔[N02]〕

同一场景的三颗共用未来，训练集交叠的五折也不能简单合成一个精确检验。可分别报告，若需要多颗联合检验，要共同保持场景与条件量，或另用未参与任何拟合的独立集。用场景级条件重抽报告既定算法的差与做条件独立检验是两种任务。〔[C06] 35–38，[C02] 25–27，[N02]〕

**门与动作。** 先固定 Z，再固定 $(Z,m_S)$，其中 $m_S$ 是 S 的实际门位。第二次仅在开门时比较，或按原支持将关闭贡献记零。第二次仍有信号，就有证据表明门位本身没概括全部关系。第二次消失可能因为门已足够，也可能因为组更小或统计量不敏感。两次之差没有天然的因果解释。若要更直接审计门，可单独让同一先验修正按本门或同组换来的门执行。〔[C04] 33–45，[N02]〕

### 2.2　我做了三套精确穷举

每套 32 个等概率配置，在五个相同分布的折里复用。三十帧重复同一向量，单位 mm。$x,r,s,t$ 为独立等概率正负号，k 独立取 1 或 2。固定 $p=(x,w)$、$x_G=p$、$x_6=(kx,0)$，用 $Z=(p,k)$。S 和借菜单各一项，预测改善严格大于零才出手。所有条件重配取同一条件下两次独立抽取的精确均值，没有用真实数据。〔[C25][C26] 5–61〕

|世界|本窗动作 d、未来残差 u|真实区别|
|---|---|---|
|甲|$w=r,\ d=(xr,0),\ u=p+d$|$d_x=p_xp_y$。一项先验乘积就能复现。〔[C03] 81–90，[C25]〕|
|乙|$w=t,\ d=(xr,0),\ u=p+d$|给定 p，r 未知。但出手标记正好透露 r。〔[C26] 24–42〕|
|丙|$w=t,\ d=(x(1+r/2),0),\ u=(d_x,w)$|每次都出手。门位恒定，所选位移大小仍提供 r。〔[C26] 43–61〕|

借菜单把 r 换成独立的 s。第二版的底只按轴线性缩放 $x_G$ 并加一份 $x_6$，允许重学实数权重。横向预测除以 x 后只依赖 k，加入借菜单后最多再依赖 s，因而两者都达不到按 r 变化的目标。甲乙取横向两倍实际 S、纵向原 p，丙取横向一倍实际 S、纵向原 p 即可零误差。用条件中位数给出最优下界，再由这组权重取到，不依赖求解器。〔[C02] 18–27，[C25][C26] 5–11、24–30、43–49〕

|合成结果，mm|甲，非线性重表达|乙，额外信号在门里|丙，额外信号在位移里|
|---|---:|---:|---:|
|整段相加，按所有配置平均|+0.500|+0.500|−0.500〔[C26] 11、30、49〕 [C40][C41][C42]|
|重学权重后，本窗相对底的降幅|+1.000|+1.000|+0.500〔[C26] 5–9、24–28、43–47〕 [C43][C44][C45]|
|借菜单相对底的降幅|0|0|0〔[C26] 6–8、25–27、44–46〕|
|交换实际 S，固定完整 Z|0|+0.309017|+0.207107〔[C26] 13、32、51〕 [C46][C47]|
|交换学出的组合，固定完整 Z|0|+1.000|+0.500〔[C26] 14、33、52〕 [C48][C49]|
|交换学出的组合，再固定门位|0|0|+0.500〔[C26] 16、35、54〕 [C50]|
|只看 Z 的最优规则比组合多出的 ADE|0|1.000|0.500〔[C28] 9、22、35〕 [C51][C52]|

**我因此赞成保留加权提议的科学动机。** 丙的整段相加为 −0.5，重学后为 +0.5[C53][C54]。甲乙的重学结果完全相同，只有同先验比较把它们分开。乙若只给线性底再加一个由真实门位调制的横向先验，就已拿回整份改善。即便证实菜单有用，也还要问它帮在门还是帮在动作。〔[C26] 9、28、47，[C28] 14、27、40〕

**零、正与最优 ADE 的区别。** 取 Z 恒定，A 等概率为 ±1。u 以 3/4 概率为零，另 1/4 为 A[N13]。交换损失是 +0.25，但无论看不看 A，最佳绝对误差预测都是零，风险 0.25，直接执行 A 的风险反为 0.75[C55][C56][C57][N21]。交换能指示联系，不能独自证明策略值得用。〔[C26] 72–75，[N02]〕

## 三　真实先验不重复时，还能支持多强的句子

### 3.1　为什么先不按距离最近硬配〔[N02]〕

在甲里，若把纵向先验漏掉，只匹配横向和速度层，交换实际 S 也会读出 +0.309017，与乙相同[C58]。再把乙的 $w$ 改成 $t+\epsilon r$，其中 $0<\epsilon<1$，r 完全编码在 w 中。令两窗的 x、t 相同，r 相反，学出的组合准确预测 u。$\epsilon=0.001$ 时，先验距离仅 0.002 mm，交换损失仍约 2.000001 mm[C59][C60][C61]。只用先验对 w 作一次阈值判断就能零误差。把近邻门限继续缩小也不能根治这个问题。〔[C26] 17、36、62–71，[N02]〕

若所有 Z 都不同，有限样本逐点查表总能复现 A。取整后配组，检验对象变成取整后的先验。若有独立证据能准确生成 $A\mid Z$，可对每窗重新抽取同条件动作作对照；仅凭速度接近，不能当作来自该条件分布。对连续条件量且分布不受限的情形，不能同时许诺有限样本统一有效和一般检出力。参见 [Shah 与 Peters 定理 2](https://arxiv.org/pdf/1804.07203#page=6) 与 [Berrett 等定理 4](https://arxiv.org/pdf/1807.05405#page=12)[N18]。这些限制不排除有结构的具体实验。〔[C29] 8–12，[N03]〕

### 3.2　一个可计算的下界和一个不看未来的上界

**下界。** 先固定待评估的候选策略 A。将 Z 相同的窗归组。允许只看 Z 的竞争者看完评价结果后，在每组、每帧挑一个最好的公共二维点，即几何中位数。它可以按任意非线性函数从组标识映射到轨迹。用这份异常宽松的最小 ADE 减 A 的 ADE。结果为正时，在这批重复支持上，任何只看 Z 的单值输出都无法匹配 A。结果非正时不说明现实中能学到那份最优输出。单例组使这个检验几乎没有辨别力。〔[C27][C28] 5–43，[N02]〕

这是关于已评场景的界。若要外推，需评价独立性和相应的不确定性。对于同条件两次独立抽取，任何公共预测的期望损失至少是两残差平均距离的一半。正的成对下界在总体上得以确立时，也给出超越最优先验规则的充分条件。单纯观察 T 为正达不到这个要求。〔[N02]〕

**近邻版明确限制对手。** 若问题改成“所有在指定距离下变化速度不超过 K 的规则能不能匹配 A”，令 $\delta_{ij}$ 为事先约定的先验距离，$e_i=L(u_i-A_i)$。对任意满足 $L(f_i-f_j)\le K\delta_{ij}$ 的规则，成对平均误差相对 A 的下界为〔[N02]〕

$$
J_{ij}(K)=\tfrac12\big([L(u_i-u_j)-K\delta_{ij}]_+-e_i-e_j\big).
$$

因为两项预测误差的和加两预测的距离至少是两残差的距离。对于单个孤立对，沿连接两残差的直线取点可达到该最小值。全体用不重叠的配对在相同权重上加总，不允许把不同对各自最优视为同一全局函数。不能只挑下界为正的对保留。若有单例，其相对下界是负的实际损失。对同 Z 的对，$\delta=0$，无需 K。〔[C27][C28] 45–47，[N02]〕

**先看有没有机会。** 再用三角不等式，得到完全不含未来的上限〔[N02]〕

$$
J_{ij}(K)\le \tfrac12[L(A_i-A_j)-K\delta_{ij}]_+.
$$

如果该上限已经为零，读标签也不能让这对给出正的证据[N14]。若实际门存在跳跃，不能凭方便给整个修正族假定小 K。前述 $\epsilon=0.001$ 例在 K=1 时下界约 +0.999 mm，可是一个斜率约 1,000 的先验规则就能匹配这对[C62][C63]。除非有独立依据，只把 K 曲线用作敏感性分析。〔[C26] 62–71，[C28] 45–47，[N02]〕

**上界。** 用训练侧的候选策略输出作拟合目标，训练一个只看 Z 的非线性模拟器 h。测试时它看不到任何候选输出。无论 h 拟合得怎样，针对同一批场景都有〔[N02]〕

$$
\inf_{f\in\mathcal F_Z} R(f)-R(A)
\ \le\ R(h)-R(A)
\ \le\ E\,L(h(Z)-A),\qquad h\in\mathcal F_Z .
$$

右端无需用评价未来，只需两份预测。若主张针对 K 限制的对手，上界里的 h 也要属于相同限制。否则上下两端描述不同的对照。目标 A 若是重学的组合，它的权重本身需要训练侧误差，不能把组合训练说成无需标签。这个上界只约束复现该条策略的代价，管不到菜单中其他未选动作或最佳菜单策略。〔[N02]〕

**在甲乙丙上单独检验。** 用组合输出的横轴作模拟目标，仅学 $a p_x+b p_x p_y$，纵轴取 $p_y$。在训练侧拟合，按同分布的完整有限总体评分。三个世界只看 Z 的最优误差差额为 0、1、0.5 mm[C64]。模拟器的输出距离上界也为 0、1、0.5 mm[C65]。三个例子恰好把两边闭合。只随机抽一对的下界期望较松，为 0、0.5、0.25 mm[C66][C67]。再允许使用门位，乙的最优差额降到零，丙仍为 0.5[C68]。〔[C27][C28] 5–43〕

### 3.3　现有五模型我会怎么用〔[N01]〕

1. **第一个值得知道的量是重复支持。** 在允许的无标签统计内，按颗、外折和同一参数查完整 $p_S$ 或 Z 的重复组数、覆盖率、组内动作确有差异的组数，以及上式的位移上限。先验的精度、分层和可用量按原定义保留。若几乎没有有效重复，不把匹配升级为实读项目。没有查现有逐窗件，也不假定这些字段已经留存。〔[C10] 178–232、273–303，[C13] 60–83，[N01]〕
2. **没有足够重复时，优先做模拟而非近邻冒充。** 对原 S 固定一个简单的非线性 Z 对照，在训练侧学它的实际位移，关闭也记零。评价侧比较位移距离和现有同口径 S 对 CG 的差。若距离小于正的 S−CG 点值，三角不等式就保证这个模拟器在该样本也胜过 CG，且部署时不查候选。若距离大，可能只是学生没学好。训练时用候选作老师同样有成本，不能称完全不需要替换前向。〔[C06] 72–91，[N02]〕
3. **量级须对齐。** WOMD 各自可替换窗的 S−CG 点值，AutoBot 2.721、Wayformer 1.773、NDPNet 0.525 mm[C69][C70][C71]。它们是上述充分条件的示例尺度，不能拿它们当新设显著性阈值，也不能把点值比较写成配对区间结论。DenseTNT 已收同表方向相反且有 K6 例外，更值得核门与重复修正。MTR 增补的借菜单行依统筹第 3、4 条核同层差，不能当成相同先验交换检验。〔[C06] 23–38、78–88，[C18] 11–14，[C19] 13–29〕
4. **其他三格。** AutoBot nuPlan 留出保留原带和日权。Wayformer、MTR nuPlan 不据 WOMD 给未收格补结论。若未来另案研究，独立单位和匹配须考虑车日、录制等依赖，不能把 WOMD 场景翻号照搬过去。〔[C06] 31–37，[N01]〕

当前最稳妥的论文结论是对已实现策略和明确对照报告成对差。若另做信息检验，写清所给的先验、所用的候选信号和适用的场景支持。不能由“未检出”改写成“只是先验重表达”。〔[C01] 20，[C06] 72–104，[N03]〕

## 四　补位比固定参数优先，但要保留真正的门

### 4.1　原记录支持多少〔[C06][C14][C24]〕

从乙部原获准汇总逐一核了三格全窗的组合差，先按每颗的门分流，同窗平均可用颗。以 R 表示 N6 优先、关闭时用 S 的组合，数值为 ADE 改善差，单位 mm，配对名义 95% 带[N19]。〔[C14] 75、159–170，[C15] 935–941、996–1002、1229–1231，[C16] 107–117，[C17] 324、449、577〕

|WOMD 全窗|R−N6|R−S|两列点差回核 W2|出手依据|
|---|---:|---:|---:|---|
|AutoBot|+2.619 [1.908, 3.337]|+1.410 [−0.324, 3.085]|+1.209|非零代理，另有等势证据〔[C06] 151，[C24] 34–41〕 [C72][C73][C74][C75][C76][C77][C78]|
|NDPNet|+0.404 [0.114, 0.693]|−0.099 [−0.367, 0.174]|+0.503|原记录门位〔[C15] 301–306，[C24] 26–33〕 [C79][C80][C81][C82][C83][C84][C85]|
|Wayformer|+0.165 [−0.025, 0.353]|−1.280 [−1.880, −0.696]|+1.445|非零代理〔[C15] 500–505，[C24] 42–49〕 [C86][C87][C88][C89][C90][C91][C92]|

这是对已给端点与恒等式的核对，没有重做真实重抽。没有一格的两列带都在零以上。NDPNet 已展示“补上原修正会有收益”与“组合胜过单用 S”有不同答案。Wayformer 的后一列原代理甚至显著偏向 S，不能作为实际门的确认结论。〔[C06] 143–153，[C23][C24] 26–50〕

### 4.2　用第五版第一项直接多回答一个问题〔[C04] 38–47，[N02]〕

写 $h,m$ 为 CG、S 的实际出手标记，$g(v)=L(u)-L(u-v)$。CG 出手用 $p_G$，关闭时可按 S 补位。以下对同一支持零延拓求均值，先逐颗分流。〔[C04] 27–47〕

|比较|可直接计算的量|回答的问题|
|---|---|---|
|组合减 CG|$E[(1-h)m g(d)]$|第五版“只有 S 出手”一行就给了它。〔[C04] 40–44〕|
|组合减 S|$E[h(g(p_G)-m g(d))]$|把另两组按符号合起来，组合是否也胜单用 S。〔[C04] 40–44〕|
|组合减沿同一个 S 门执行 $p_G$ 的组合|$E[(1-h)m\{g(d)-g(p_G)\}]$|保持补位的窗完全一样，真实位移比本会用的预测修正强多少。〔[C04] 43–44，[C28] 48–49〕|

第三行最有区分力。若第一行正而第三行不正，补位窗可能挑得有用，具体用 S 位移未显示更好。若两者都正，则在这批补位窗上有直接的位移优势。第三行的对照借用了 S 的门，本身也看过候选，不能宣称是一次前向的替代策略。第五版报各组假想量，点值有来源；若要配对带，需同抽保留差，不能把两条边际端点相减。〔[C04] 43–46，[N02]〕

借菜单与 N6 也分别补位时，计算 $E[(1-h)(g(x_S)-g(x_B))]$ 和 $E[(1-h)(g(x_S)-g(x_6))]$。这里用实际位移，关闭记零。若都支持本窗，结论限于“在 CG 关闭的窗上，S 优于这两条已列补位”。这不能排除其他直接修正，不能自动证明组合优于 S，本窗补位带跨零也只约束 CG 关闭处。〔[C01] 35–42，[C02] 18，[N02]〕

**能否现在由旧总量精确恢复？** 只有 CG 的实际门可核时才行。首步目录对四格都没有给出完整门证据。总改善减 C 等于零可能是弃权，也可能出手恰好零增益[N15]。若此窗 S 改善 3 mm，两种解释会把组合贡献从 3 改为 0。先查既有的门位或同源门分数与参数，再决定是否与第五版同次归约。〔[C05] 9–15，[C13] 62–69，[C20] 259、343、445，[C26] 79〕

若只能知道某颗某折有多少个零增益窗真关闭，可再做一次有限界。设这些未判窗中恰有 q 个关闭，则补位贡献的下、上端是候选补位增益中最小 q 项和、最大 q 项和，除以原分母。比较两种补位时先逐窗作差再排序。若连 q 都不知，取所有负项与所有正项分别相加，通常只能得到含零界。此处没有申请取任何旧私表。〔[N02]〕

### 4.3　修订我对固定参数的优先级〔[C01] 26–31，[C03] 113–129〕

我原先优先推荐固定 S 的参数再换菜单，因为它能分离换菜单和换参数这两步。现在优先补位。理由是第五版已有相同门下的直接比较，且回退本身能部署。固定 S 参数是一个局部干预，不宜替代各自调参的主表。不过“借菜单一定变差”不成立，内折最优不保证外折仍最优。若将来研究这一交互，两个方向都固定一次，若排序反转，能写“菜单优势依赖哪套调参”，否则不另立科学主张。〔[C10] 273–303，[C03] 113–129，[N01]〕

## 五　加权第二版的取舍

**建议保留为单独的探索性问题，修改读法后再决定是否纳入。** 第五版原来的整段相加忠实回答是否值得直接叠加，负值不等于重复修正是唯一原因。第二版的共同重学允许整体缩小、取消甚至反向使用某一臂。若允许负权重，收益可以来自反着用 S。论文应分别写出两种策略。〔[C01] 48–50，[C02] 18–40，[C04] 48–53、132–134〕

### 5.1　修正结果表的判读〔[C02] 29–40〕

设 $R_0,R_S,R_B$ 是底、底加本窗、底加借菜单的折外 ADE。报 $\Delta_S=R_0-R_S$、$\Delta_B=R_0-R_B$ 和 $\Delta_S-\Delta_B=R_B-R_S$ 三个逐窗配对差。〔[C02] 20–27，[N02]〕

- $\Delta_S$ 和两扩展之差都在零上，写“加入本窗后优于底和借菜单扩展”。不能写“借来的做不到”。例如底 10、加本窗 7、加借菜单 9，两者都改善。〔[C02] 33，[N02]〕
- $\Delta_S$ 为正、两扩展之差含零，写“本窗相对底改善，两种扩展间尚未分清”。若差带全负，直接写“借菜单扩展更好”。两种读法不能合并成“不必来自本窗”。〔[C02] 34，[N02]〕
- $\Delta_S$ 带含零只说相对该底未分清，不能说“直接修正已用足”。若带全负，先报折外退化，再查选参和权重不稳定，不能预设原因。〔[C02] 35–36，[N02]〕
- 如果要写“更强的合用策略”，还需对原 CG、单用 S 做同窗比较。底和加入 S 后的两份直接修正权重不同，S 没出手的窗也可能出现差额。总差不能逐窗归给替换。〔[C02] 20–23，[N02]〕

### 5.2　实现前有三个明确问题〔[C02] 20–27、42–49〕

1. **性质 17 的反例无效。** N6 权重为零时，取反 N6 对输出没有影响[N16]。若权重可为负，重拟合还能以系数反号吸收符号错误。保留原固定权重核对，另用一次 N6 权重非零的固定手例。取一维 $u=3,x_G=2,x_6=1,x_S=1$，三权重取 1。加入 S 的改善正确为 −1，翻转 N6 后为 +1。另取 S 与借菜单非同位移、非同损失，避免互换也过关。〔[C26] 77–78，[C02] 47〕
2. **目标凸仍可能有多个最优解。** 训练时两臂相同，部署时相反，两份零训练误差的解在新窗可差 2 mm。先定是否允许负权重、权重上限、单位及并列处理。保留原凸目标时可在最优集合中取最小欧氏范数，并在合成数据检查重复列与全零列。若另加惩罚，承认优化目标已变。〔[C26] 80–81，[C02] 20–24，[N02]〕
3. **训练侧已有原料，仍须按外折重建真实执行位移。** 参考实现为外折 a 准备了排除 a 与内折的岭预测，但最终四条臂按各自选择在测试侧写执行结果。训练侧需按 a 的选择重新取分数、门和位移，不能拼其他外折的最终预测。检查基于保持训练条件不变的合成反事实，不在真实数据上改值。固定权重重抽给出条件区间，不能涵盖重新训练的变异。〔[C10] 178–232、235–254、273–303、352–379，[C13] 75–83，[C02] 25–27、46〕

原第二版说每窗多存三项误差，可作为最终归约输入，不等于算权重只需三个数。需用训练行的二维向量、门和误差，按外折解决凸优化。实际是否能沿原一次授权路径完成，仍取决于各格实装，本稿未做资源或权限判断。〔[C02] 13、18–27，[C13] 58–83，[N01]〕

### 5.3　两个写作细节〔[C01] 24、54–55〕

- 距离凸性确实给出一对相反等长位移的合计改善不为正。随机菜单并未证明具有这种对称性。误差为 1，分别移动 +1、−0.1，改善是 +1、−0.1[N20]。即使位移严格对称，胜负次数不同时，合计不赚也不推出两侧条件均值的排序。三格损益不对称留作描述，不给几何原因下定论。〔[C03] 22–34，[C26] 82，[N02]〕
- 支持用 “We introduce” 引出本文构造的对照，另写清共用先验设计、各自调参和候选额外前向。避免让方法的介绍承担未经核实的首次主张。本轮没有重新查新。〔[C01] 55，[C07][C08][C09]，[N03]〕

> We introduce a family of matched-prior corrections that operate on the original output of a frozen trajectory predictor. We tune selection and correction separately. Selection also evaluates the predictor under candidate agent swaps. The comparison measures the additional benefit of selection over the specified corrections. 〔[N03]〕

## 六　复核范围和交付性质

**第 0 步。** 两件来稿的实际摘要与所给相符，判断稿采用相邻后缀 _2 的通过记录。上轮补记、母件、有效补充 01 和总表一并核源。第二版明确取代机制补充 02 第一版。文中分歧是推理、适用范围和拟议手例的区分力，不是对已执行实验的违规认定。〔[C21][C22][C23][C24]〕

**前提与背景。** [C01]–[C09] 为本轮议题、原对照、边界和实收主表，[C10]–[C13] 为先验、实际门、嵌套预测及字段缺口。[C14]–[C17] 为乙部核对的原表、生成与汇总路径。[C18][C19] 说明 MTR 核对来源已经澄清。[C20] 只佐证臂总量的取法。[台账及方法出处](records/sources.md)只载本题相关段落定位、原判断和三篇方法论文的引用范围。未核其他作者的合成程序，未读新真实数据、私表、封存预测或受限输出，未验证实际可用匹配数。〔[C29][N01]〕

**本机复算。** [来稿核验](records/sources.txt)、[三格配对原表核算](records/compare.txt)、[交换实验](records/swap.txt)、[先验规则上下界](records/bounds.txt)分别与脚本绑定。合成是有限总体穷举，不是五次独立测试。近邻下界另用 3,125 个一维配置检验，补位恒等式核了 36 个配置。未另立执行验收计划。〔[C21]–[C28]〕

**工具。** [本轮会话扫描](records/scan.txt)覆盖自身记录 11801–12025 行的 28 次调用，未命中脚本所列破坏性关键词，不覆盖工具内部。其后仅核行号、整理说明、在原账户内部目录生成稿件及调用绑定原件的本机 v6 核验。使用 research-core、research-analysis，版本摘要见 [C22]。未接站、派发、解封或改写既有研究件。〔[C30][C31][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 引用第五版母件的第 1、2 项原定义与五行，未把补充提议当作替代。〔[C04][C02]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md 门位与出手审计沿用有效补充 01。〔[C05]〕


本版为总表的科学补充，替代本目录同题首稿。首轮文稿核验指出文件类型缺失和三处科学解释的来源标注不足。依原规则保留首稿及[首次核验输出](records/paper_gate.txt)，本稿声明补充件类型、补足原文引用和数值绑定。方法、数据和实验判据不改。〔[C32][C33][C34][N01]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_OWN_MENU_AND_FALLBACK_20261226.md | c2aa2c259f5738cb92cc342b9a17ddd195eb758730b93e42443c9ec32f4be81f
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md | 8c8d744fc0e59f1bb6d6cfa644ed0bf8aef648012b5bac7f277ea06035965489
C03 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 7d7a5c3867867261b89b7425b67ddc3a010306f91015cb4f95cc930ec48f3d0e
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C06 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C07 | sha | T5\cl_mainline_n6_method_check_20261223\OWNER_N6_1043_20261223.txt | a0320626c6ad7c8b0cec6c01ec7067de0d5e0aa2b9e5d5cc9f2c1cf3e2d0ff70
C08 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C09 | sha | T5\cl_mainline_owner_20261226\OWNER_CLAIM_DENSETNT_ROW_AND_MTR_ROW_2142_20261226.txt | b487d69bb9f3bfb0375aff466fbc36ac4c3b4a1e9b37c94ae39bb5f28a6fd7b6
C10 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C11 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C12 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C14 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C15 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C16 | sha | T5\cl1329_keyan11\b2_1226\make_b3_tables_03.py | 138ce74c24b07654bbb2feb049159c1806c0b08885b7cef5c6a1acb50ae30ef0
C17 | sha | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md | b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d
C19 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md | eecf4388106061f0e83c170106333822b23ad78bafbb2a77c74d810932cf4847
C20 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C21 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\sources.py | 65d90e6c62f0f355095be9a723129ff3d74f66994cf103c5ed9363114c85eb9d
C22 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\records\sources.txt | 0da77a7c9e15a6ec5f965caa9b4608eb1e7f38df704e8fbaaf1ceea737423b65
C23 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\compare.py | 3038ea1c880ecc6cc26ff3af9f0f47d5fc28ac5e35d6426a06eb66012f112dc1
C24 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\records\compare.txt | a4315a710839db45f985d317c95877f6032cea373a19b47b56f558d8c3d3c967
C25 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\swap.py | 4638f57b362d934bb23b5c2fdb76fc80ac2ef594d4a8704e0f353f9d329fedd1
C26 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 3bfc9745b0fa825ac31b5e5929c8961b6591a5f455eaa809d57ed925a5f671d8
C27 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\bounds.py | 296252f069c6e3773e364c074fe6ac9bceba8099893d6331792e67a396ca7419
C28 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\records\bounds.txt | 069e2996d909bed316a577505822df449e813661473053b6e3e4a710f5d1130a
C29 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\records\sources.md | 5154293bead5ddc06375876f3e6d149487a15b1f53577015a5bc56ea43a76660
C30 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\scan.py | 9f0a2ea6c4247ee973e0dae2f620b8ace592001a75940e1bb8f1b1c1cd8d0bf5
C31 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\records\scan.txt | fec4bd63f31d812668024c0b1d773bdaf22d33045c08581b3462e5fac19dc0df
C32 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\records\paper_gate.txt | 6b56ca57e615ee44a921b146cc009ead5ef15f598d3970016bd36e8c348ae0fb
C33 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C34 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
N01 | nocode | 内部讨论的范围、建议和优先级，无新增行动许可。
N02 | nocode | 本文数学推导、手例、拟议检验的假设与解释。
N03 | nocode | 论文措辞及公开统计方法文献的适用范围。
N10 | nonvalue | 零 | 假设对照关闭时的向量定义
N11 | nonvalue | 零 | 弃权的定义
N12 | nonvalue | 零 | 条件独立与可交换性推导的空假设值
N13 | nonvalue | 零 | 构造的离散概率质量位置
N14 | nonvalue | 零 | 上限退化的数学条件
N15 | nonvalue | 零 | 门位歧义的假设情形
N16 | nonvalue | 零 | 指定的零权重反例条件
N17 | nonvalue | 2004.03683 | 预印本标识
N18 | nonvalue | 1804.07203,1807.05405 | 方法论文的两个预印本标识
N19 | nonvalue | 95% | 沿乙部第75行的区间名称，不是观测覆盖率
N20 | nonvalue | −0.1 | 一维反例给定的有向位移和等幅损失
C40 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 11 | ^gain of literal sum over p ([-+0-9.]+) gate | +0.500 | point | single
C41 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 30 | ^gain of literal sum over p ([-+0-9.]+) gate | +0.500 | point | single
C42 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 49 | ^gain of literal sum over p ([-+0-9.]+) gate | −0.500 | point | single
C43 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 8 | own observed ([-+0-9.]+) | +1.000 | point | single
C44 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 27 | own observed ([-+0-9.]+) | +1.000 | point | single
C45 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 46 | own observed ([-+0-9.]+) | +0.500 | point | single
C46 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 32 | Pr\(diff\) ([-+0-9.]+) | +0.309017 | point | single
C47 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 51 | Pr\(diff\) ([-+0-9.]+) | +0.207107 | point | single
C48 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 33 | Pr\(diff\) ([-+0-9.]+) | +1.000 | point | single
C49 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 52 | Pr\(diff\) ([-+0-9.]+) | +0.500 | point | single
C50 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 54 | Pr\(diff\) ([-+0-9.]+) | +0.500 | point | single
C51 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\bounds.txt | 22 | pair ceiling ([-+0-9.]+) | 1.000 | point | single
C52 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\bounds.txt | 35 | pair ceiling ([-+0-9.]+) | 0.500 | point | single
C53 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 49 | ^gain of literal sum over p ([-+0-9.]+) gate | −0.5 | point | single
C54 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 46 | own observed ([-+0-9.]+) | +0.5 | point | single
C55 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 73 | T observed ([-+0-9.]+) | +0.25 | point | single
C56 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 74 | d observed ([-+0-9.]+) | 0.25 | point | single
C57 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 75 | risk observed ([-+0-9.]+) | 0.75 | point | single
N21 | nonvalue | 零 | 已给定分布的总体中位数，不是实测 ADE
C58 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 17 | Pr\(diff\) ([-+0-9.]+) | +0.309017 | point | single
C59 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 66 | Kcrit (?:\S+ ){0}([-+0-9.]+) | 0.001 | point | single
C60 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 66 | Kcrit (?:\S+ ){1}([-+0-9.]+) | 0.002 | point | single
C61 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 66 | Kcrit (?:\S+ ){2}([-+0-9.]+) | 2.000001 | point | single
C62 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 66 | Kcrit (?:\S+ ){0}([-+0-9.]+) | 0.001 | point | single
C63 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 66 | Kcrit (?:\S+ ){3}([-+0-9.]+) | +0.999 | point | single
C64 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\bounds.txt | 35 | pair ceiling ([-+0-9.]+) | 0.5 | point | single
C65 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\bounds.txt | 34 | displacement bound ([-+0-9.]+) | 0.5 | point | single
C66 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\bounds.txt | 22 | pair ceiling \S+ ([-+0-9.]+) | 0.5 | point | single
C67 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\bounds.txt | 35 | pair ceiling \S+ ([-+0-9.]+) | 0.25 | point | single
C68 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\bounds.txt | 40 | pair ceiling ([-+0-9.]+) | 0.5 | point | single
C69 | value | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 87 |  (2\.721) \[ | 2.721 | exact | single
C70 | value | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 87 |  (1\.773) \[ | 1.773 | exact | single
C71 | value | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 87 |  (0\.525) \[ | 0.525 | exact | single
C72 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 449 | comb_minus_corr=([-+0-9.]+) | +2.619 | point | single
C73 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 449 | comb_minus_corr=\S+ A95=([-+0-9.]+), | 1.908 | lower | single
C74 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 449 | comb_minus_corr=\S+ A95=[^,]+,([-+0-9.]+) | 3.337 | upper | single
C75 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 449 | comb_minus_S=([-+0-9.]+) | +1.410 | point | single
C76 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 449 | comb_minus_S=\S+ A95=([-+0-9.]+), | −0.324 | lower | single
C77 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 449 | comb_minus_S=\S+ A95=[^,]+,([-+0-9.]+) | 3.085 | upper | single
C78 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\compare.txt | 40 | \S+ ([-+0-9.]+)$ | +1.209 | point | single
C79 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 324 | comb_minus_corr=([-+0-9.]+) | +0.404 | point | single
C80 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 324 | comb_minus_corr=\S+ A95=([-+0-9.]+), | 0.114 | lower | single
C81 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 324 | comb_minus_corr=\S+ A95=[^,]+,([-+0-9.]+) | 0.693 | upper | single
C82 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 324 | comb_minus_S=([-+0-9.]+) | −0.099 | point | single
C83 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 324 | comb_minus_S=\S+ A95=([-+0-9.]+), | −0.367 | lower | single
C84 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 324 | comb_minus_S=\S+ A95=[^,]+,([-+0-9.]+) | 0.174 | upper | single
C85 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\compare.txt | 32 | \S+ ([-+0-9.]+)$ | +0.503 | point | single
C86 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 577 | comb_minus_corr=([-+0-9.]+) | +0.165 | point | single
C87 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 577 | comb_minus_corr=\S+ A95=([-+0-9.]+), | −0.025 | lower | single
C88 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 577 | comb_minus_corr=\S+ A95=[^,]+,([-+0-9.]+) | 0.353 | upper | single
C89 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 577 | comb_minus_S=([-+0-9.]+) | −1.280 | point | single
C90 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 577 | comb_minus_S=\S+ A95=([-+0-9.]+), | −1.880 | lower | single
C91 | value | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 577 | comb_minus_S=\S+ A95=[^,]+,([-+0-9.]+) | −0.696 | upper | single
C92 | value | T5\cl_mainline_private_20261226\menu_value_20261226\records\compare.txt | 48 | \S+ ([-+0-9.]+)$ | +1.445 | point | single
```
