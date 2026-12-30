# 近邻能否约束误差方向，以及第十五版签前审阅

Tier 1 - 负责人内部讨论。省掉一条有效先验列会改变第三项审计的比较对象。建议修正文稿后再签，已签的补充 02 不动。〔[C01][C04][C05][C43][N01]〕
Action: none

**我的判断。** 保留同权重学生、双向同配方换菜单、无门方向比较和加强对手。把 ρ 限为解释改善所需的最低强度。近邻不进本次读数。MTR WOMD 依负责人决定单列为第五格，另行登记，同一科学口径。此次没有签署、下发、放行、接站、查逐窗文件或读评价真值。〔[C01][C02][C17][N01][N02]〕

## 一　先分离可以计算的移动和没有看见的变化

固定一颗模型和一个外折的训练结果。用 X 表示查本窗候选以前已知的完整先验，含固定直接部分 d、学生 f 和权重 a 所需的全部输入。U 是目标减校准输出，S 是本窗教师执行的位移，关门取零。以下长度 J 是逐帧二维欧氏长度的均值，内积和平方长度都先对帧平均。定义〔[C01] 64–68，[C03][C04] 47–61，[N02]〕

$$
c=d+af,\quad Z=U-c,\quad R=a(S-f),\quad \Delta=J(Z)-J(Z-R),\quad \Gamma=E\Delta=F-V .
$$

逐帧取 $r(z)=z/\|z\|$，零帧取零。令 $b(x)=E[r(Z)\mid X=x]$。D≤g 给出 $\Delta\le\langle r(Z),R\rangle$。若给定 X，菜单和未来独立，则条件于 X,R，投影的期望为 $\langle b(X),R\rangle$。这是要控制的方向。后文成对比较用这个较强零假设。仅有教师在给定未来后条件均值不变，也足以推出下文的总体 ρ 界。〔[C03][C07][N02]〕

**可算的部分。** 训练好后直接算两窗 c 的差即可。若学生采用标准化输入上的余弦随机特征，写成 $f(x)=B^\top\sqrt{2/m}\cos(W^\top x+\phi)$，则 $\|f_i-f_j\|\le\sqrt{2/m}\|B\|_{\rm op}\|W^\top(x_i-x_j)\|$。这是该实现的例子，已签页尚留特征约定待写死。折、速度档、门、离散赢家改变时要把跳变也计入。即使算得完全精确，仍只量到参考轨迹。〔[C04] 55–60，[C25][C26][C42][C43][N02]〕

**还缺什么。** 逐帧设 $D_{ij}$ 为两处 U 条件分布间的最小平均搬移距离，即在所有配对分布中使两处 U 距离均值最小的下确界。设 $p_i(\tau)=E[(1-\|Z_i\|/\tau)_+\mid X_i]$。对任意正半径 τ 有〔[C42][C43][N02]〕

$$
\|b_i-b_j\|\le\min\{2,\ p_i(\tau)+p_j(\tau)+(D_{ij}+\|c_i-c_j\|)/\tau\}.
$$

因为 $z/\max(\tau,\|z\|)$ 等于先除以 τ 再投到单位球，放大率至多 $1/\tau$。恢复单位向量的代价至多是上面的 p。把两份 U 任意配对，取期望再取下确界即得。算法能提供 c，不能提供 $D_{ij}$，也不能控制多少概率落在零误差附近。网络输出的多模态概率要替代真实条件分布，需要额外的条件校准误差保证。〔[C42][C43][N02]〕

**反例逐项隔离。** 预测器基准和学生取常数。两窗的先验只差 $10^{-9}$，未来取正负单位向量，正向概率为 $(1+\tanh(Kx))/2$，取 $K=4\times10^{10}$。在正负 $5\times10^{-10}$ 处，方向均值的距离几乎是上限 2，且远离零误差。若未来直接等于 x，移动满足单位 Lipschitz，方向仍能翻转，但每窗最多只值 $5\times10^{-10}$。即使两个条件均值都被精确预测成零，一处以 0.9、0.1 取 +1、−9，另一处反号，b 仍相差 1.6。故均值校准也不够。〔[C42][C43][N02]〕

若要求参考轨迹已经是条件几何中位数，且原点无原子，那么 b 已经为零。这就预先排除了先验仍可改进的可能。较可信的外部依据应独立于待比较的增益，例如有物理耦合保证的重复条件、外部验证的条件分布误差上限。只有轨迹平滑或训练折平均拟合好，均不足以作此保证。〔[N02]〕

## 二　可以反过来算。先验要变化多大才解释得了

固定一折 n 个相互独立的场景，按不会接触评价结果的规则作不重叠配对。以下先取偶数 n、等权、同一训练结果。以每对的 $d_p=J(R_i-R_j)$、$\delta_p=\max_t\|b_{it}-b_{jt}\|$，和全体分母 $C=\sum_p J(R_i+R_j)/n$ 记账。〔[C03][C42][C43][N02]〕

把一对的投影写成方向均值乘动作之和，加方向之差乘动作差的一半。第一项逐样本至多为 $J(R_i+R_j)$。第二项条件期望至多为 $\delta_p d_p/2$。每个独立场景的差项取值区间长度至多 $d_p$，故由 Hoeffding 不等式，在完整条件独立下，给定先验与残差动作，概率至少 $1-\eta$ 有〔[N02]〕

$$
\widehat\Gamma\le C+\frac{\sum_p d_p\delta_p}{2n}+
\frac{\sqrt{\log(1/\eta)\sum_p d_p^2}}{n}=C+\frac{\sum_p d_p\delta_p}{2n}+e .
$$

因此先验解释需要的加权方向变化至少为 $2n(\widehat\Gamma-C-e)_+/\sum_p d_p$。若动作差全为零，配对不提供额外限制。这给一个敏感性问题，不能从同一次观察中再把所需变化设为不可能。跨折训练共享、同场景的不同种子都不能直接拼成上式的独立观测。〔[C03][C04][C42][N02]〕

**还可以直接限毫米。** 任取两处 Z 条件分布的耦合 u,v。由三角不等式，固定两个动作有〔[C42][C43][N02]〕

$$
[J(u)-J(u-R_i)]+[J(v)-J(v-R_j)]\le J(R_i+R_j)+J(u)+J(v)-J(u+v).
$$

末三项的和介于零和 $J(u-v)$ 之间。逐帧等于 $\|u\|\|v\|\|r(u)-r(v)\|^2/(\|u\|+\|v\|+\|u+v\|)$，分母为零取零。条件独立下对任意耦合取期望，最后取下确界即可。这样同向异长也能给零代价，几乎无误差时方向大变只付很少毫米。这个界避免了除以微小误差，却仍需要两地真实分布的关系。对一万组有限耦合，数值复核未发现违反。〔[C42][C43][N02]〕

## 三　独立复算和新压力测试

- **原来的两对世界。** 每批 3,247 窗，四种情形各 400 批。按组内和、平方和重新算异窗内积。四状态乘积、另抽符号、256 状态固定函数、同值另抽的平均上端依次为 1.000、0.046、0.287、0.039，原分类错误均为零。异窗内积估计的是条件均值向量的平方长度，必须是同条件的独立重复。先平均平方再开方给的是均方根，不能直接称为平均长度的无偏估计。〔[C02][C12][C13][C18][C19][C40][C41][N02]〕
- **近邻的错觉。** 构造 80 窗、40 对，单帧，改善均为 1。先验乘积决定正负时，同先验配对 C 为 1。另抽符号的一个对内平衡实现 C 为零，取单侧 0.025，e 为 0.30368，需要方向变化至少 1.39264。若改为先验的极小正负差决定同一批符号，C、改善和门槛不变，真实方向变化却为 2。用近邻替代重复并假定无变化会判反。平衡实现是手例，没有用它估功效。〔[C42][C43][N02]〕
- **上端自身的覆盖。** 只有一个先验，学生为零，教师取正负 1，正的概率为 0.51，未来恒为正 1。真实条件均值距离与改善都为 0.02。原方案的删组估计加 1.96 倍标准误后截零开方，用同分布的分组二项计数复算。两万批有 4,399 批上端小于 0.02，比例约 22%。最终联合判正为零批。这里失准的是单个上端的覆盖，不能把 22% 叫作最终误判率。〔[C18][C40][C41][N02]〕
- **原程序的合成选择。** 沿用造数中的菜单、尺度、门与学生，六帧，取信息 0.3 的相同 20 批，五折内用 60 维 z 和标准化对数尺度贪心配最近邻，余下一窗按整个长度计。前四批改善均值 3.058 毫米。二十批均值为改善 3.635、动作差长 H 为 29.504 毫米、逐批 ρ 平均 6.288%。逐批正部平方均值为 0.004105，开方 6.407% 是均方根。供稿中另一个名为 rho 的程序量要按其定义读。〔[C20][C21][C22][C23][C24][C44][C45][N02]〕
- **先看乐观极限。** 即使把方向变化和抽样罚项都设为零，上述 20 批没有一批改善大于 C。任意顺序配对的 C/H 平均 79.45%，近邻为 77.40%。这只是指定配法和造数的辨别力。折内学生取自造数脚本，不能把它当作正式流程或严格独立检验。〔[C44][C45][N02]〕

还有一个事先能算的限制。对全部配成对的 n 窗，$\widehat H-C\le\sum_p d_p/n$，用平方和不等式，$C+e\ge C+\sqrt{2\log(1/\eta)/n}\,(\widehat H-C)$。若取合成的 3.63/29.5 作比例，单折独立窗数假设为 649 或 994，单侧 0.025，即使方向差等于零也要求 C/H 分别低于约 1.84%、4.04%。这里用奇数 649 表示数量级，若有单窗则把它的整个长度加进 C，配对数少一个也保持此必要条件。这不是实测折大小，也没有宣称所有配法都无效。〔[C08][C42][C43][C45][N02]〕

## 四　ρ 的准确读法及论文取舍

令 $Q=E\|R\|^2$，$t(X)=E[R\mid X]$。若未来给定 X 后不改变动作的条件均值，投影再用一次柯西不等式得到〔[C01] 67、164、275，[C03][N02]〕

$$
\rho_+=\Gamma_+/\sqrt Q\le \sqrt{P_R P_b},\qquad P_R=E\|t(X)\|^2/Q,\quad P_b=E\|b(X)\|^2 .
$$

$P_R$ 是非中心平方长度份额，$P_b$ 以单位长度为上限，二者都不超过一。每边只能推出不低于 $\rho_+^2$。若有零帧，第二份仍以单位能量归一。先验恒定、未来恒为正单位，动作正负六四开，ρ 为 0.2，两份为 0.04 和 1。即使没有任何跨场景差异，常量偏向也可以产生正门槛。所以不要称为先验还须额外解释的方差，或真实贡献百分比。〔[C42][C43][N02]〕

若要问的是窗间差别，可作如下理论说明，不要求增加实验。预定分组 G 为 X 的函数，$t_G=E[R\mid G]$，$C_G=EJ(t_G)$，$W_G=E\|R-t_G\|^2$。把 $E\langle b,t\rangle$ 分成组均值和组内中心化两项，用单位方向约束第一项，得到〔[N02]〕

$$
\frac{(\Gamma-C_G)_+}{\sqrt{W_G}}
\le \sqrt{\frac{E\|t-t_G\|^2}{W_G}\ E\|b-E[b\mid G]\|^2}.
$$

这样先让组内恒定的偏向尽量解释改善。上面六四开的例子左端为零。对合成的 20 批只按折取样本组均值，左端平均约 3.05%。这是样本代入值，非覆盖保证。分母为零时不报比例。论文主读保留原 ρ 就够，明确针对包括常量在内的总体可解释强度。〔[C44][C45][N02]〕

**用词。** 对固定规则、可积、独立场景，若零假设允许任意多的离散先验，可以从无原子先验的备择分布先抽 K 个点，固定后视为均匀总体。几乎必然每个先验唯一，因而先验决定未来和动作。再抽 n 个，重复索引的概率不超过 $n(n-1)/(2K)$。平均于第一步，没碰撞时与原抽样同分布。让 K 趋大，统一控错的检验无额外功效，固定规则下总体均值距离上界也会受总体 H 限制。它不保证每批的上端必大于该批样本 H。真实数据未数过完整先验的重复，不能从“连续”推出所有已知结构的分布都不可识别。〔[C02][C03][N02]〕

[Kim 等定理一](https://arxiv.org/pdf/2112.11666#page=10)最直接对应重复抽样论证。[Shah 与 Peters 定理二](https://arxiv.org/pdf/1804.07203#page=6)处理其规定的连续联合分布族，门关闭造成的原子须另说明。[Lee 与 Barber 定理一](https://arxiv.org/pdf/2105.14075#page=4)讨论有界回归的新点条件均值区间，样本量平方是相应的有效支持量尺度，不是本研究检验的直接切点。只核相关定理和附近讨论。〔[N03]〕

## 五　签字稿应作的三处局部修订

**第一处会变动胜负。** 第 54 行五折倍率全同的说明只在相应的未过门先验确实已给对手时成立。第 35–36 行只在 CG 与 N6 都关闭时给两轴 $p_G$。第 120 行已正确指出另有 CG 关闭、N6 出手的窗，第三步的删除规则却可能又把这个缺口放回来。〔[C01] 34–36、43、54–58、118–121、180、255–256、304，[C07][C42][C43][N02]〕

手例取同速度组，五折都复制以下三类行。$p_G$ 依次为 (2,2)、(0,1)、(0,0.5)，$p_S=p_G/2$。CG 按长度大于 1.5 出手，N6 三行都给 (0,1)。令教师、目标位移都为 $p_S$，其余直接列不扩张原空间，借菜单列为零。S 横轴恰是已过门 CG 横轴的一半，故同时加两列后内积矩阵奇异。可是纵轴在后两行有 0.5、0.25，原来只有同一个可调的数 t。两行误差和至少 0.25，三行均值至少 1/12 毫米，完整族为零。〔[C42][C43][N02]〕

每类每折 20 行、总计 300 行，固定列重抽 2,000 次。删减族的精确最优误差差每抽为正，2.5% 分位为 0.06833 毫米。完整族每抽为零。这是按列的解析反例，未声称整条训练程序会产生这组行，也未模拟求解器的下界。缩小后的族若被如实命名，可以报它自己的结果。〔[C42][C43][N02]〕

**建议替换文句。** 第三步始终以含 $p_S$ 两轴的完整可行集合为目标。按实际送入的列逐列证明删前删后可实现的位移集合相同，方可省略。自由符号列须核正反两个方向可由余列按约束实现，不能只看倍率或近似相关。否则保持完整族，按原规则将不能证明的块的误差下界取零。可以另外描述删减族，但不得为整族代言。某块取零后若完整族的总下界仍严格过线，全体结论仍有效。性质 33 加上本手例。〔[C01] 43、54、104–106、304，[C43][N02]〕

**第二处是供窗掩码。** 令 I 表示有供窗。纯交换对账写成 $E[I(W_2-V)]=E[I(W_2-F)]+E[I(F-V)]$，都除以全部可替换窗。另列缺供窗部分。全体学生主行仍是 $E(F-V)$。比较 B₃ 时用包含缺供窗零动作的全体误差。两窗例 V、F 均为 (0,0)，W₂ 为 (0,1)，I 为 (1,0)，纯菜单差为零，全体拼账是 0.5。第 63 行虽已规定另列缺供窗，第 66 行和性质 37 仍须指明使用哪笔。〔[C01] 57–67、305–308，[C42][C43][N02]〕

**第三处是门槛及证据口径。** ρ 及每抽分母均按实际 a 先逐颗逐窗逐帧平方，再按原权重汇总开方，不把三颗位移先平均。若 Q 为零，核 Γ 为零，ρ 记无定义并计次。事先写明未定义抽次如何处理，不以删除未定义抽次后得到的下端判正。原始比可保留符号，作必要条件时只读正部。将“任何数据都定不了”改为“现有汇总与这些结构不保证严格区分，额外识别需要独立依据”。〔[C01] 67、149–165、275、308、320，[C04] 47–52，[C41][N02]〕

## 六　放回五个模型

以下只读既有 WOMD 可替换窗口径，单位为毫米。并表以同一条件定义为前提，种子和共用的场景都不当作新的独立样本。台账对审计贡献和领域范围的定位仍合适。〔[C08] 54–68、78–89，[C09] 414，[C17] 33、36，[N02]〕

| 模型 | 现有对照和此次读法 |
|---|---|
| Wayformer | S 减 CG 为 1.773，普通带 [0.707,2.841]。这里最值得区分同权重学生损失与重配可追回量。两者均不测量条件方向。〔[C08][N02]〕 |
| AutoBot | 各自 4,972 窗差 2.721，共同 3,247 窗点差约 0.84。保持各自与共同分母并列。逐折倍率也不能替代按真实出手状态逐列核验。〔[C01][C08][N02]〕 |
| NDPNet | 对 N6 差 0.908 [0.166,1.638]，对 CG 差 0.525 [−0.117,1.165]。对照一换，结论强度就变了。〔[C08][N02]〕 |
| DenseTNT | 既有可替换窗表里 CG 的点改善大于 S。按原正控例外解读。即使学生损失为正，也不能推出 S 优于强直接对照。〔[C08][N02]〕 |
| MTR | 对借菜单 1.065 [0.396,1.746]，对 CG 为 0.220 [−0.377,0.815]。匹配本窗优于这份借法，直接修正仍可能做到相近误差。这里没有等效检验，也没定位信息来源。〔[C17][N02]〕 |

建议 MTR 第五格按相同定义另行登记，并标出首次结果已见、机制结果未见。它能检验相同设计在第五个预测器上的表现。不要把旧四格的许可或形成问题以前的证据等级沿用到新格。论文把同配方替换、已签学生的重配、加强对手放在三个层次。它们分别衡量查询的替换代价、能否由指定学生方案补回、给定直接方案能否复制。没有实测 F、ρ，不能把这些假说写成读到的结论。〔[C01][C04][C05][C08][C17][N01][N02]〕

## 七　核对、范围和自扫

第零步先核随件。首次本机检查把无后缀回执当成本稿回执，读到旧摘要，保留第一次输出与原值诊断。按实际版本核明后缀 _2 回执绑定本稿，正文、判断件等 16 件复核通过，相关补充脚本绑定亦核。没有变动原判据、源文件或旧回执。差异和原始输出见索引。文稿本身的论点另行独核，不把文证通过当成论证成立。〔[C27][C28][C29][C30][C31][C32][C33][C34][C35][C36][C37][C38][C39][N01]〕

本次仅核提问、签前影响和对应反例，没有通审全部旧例、主表或候选程序。台账为历史快照。没有实测重复率、权重、条件方向或新读数。这里是科学审阅，不含执行派发或新的验收计划。脚本先存后核摘要运行。自扫源为本线程第 25572–25945 行，共 48 次调用，列出的输入无破坏性关键词命中。原始清单见 C47。嵌套及截点后补列本机技能、上述点名件、公开定理、原始输出读取、本文新建和文证核对。补查差异文件时误指 records 子目录，实际所在处已在 C35 原绑定写明。没有外发、启动实验、更改权限或删除文件。〔[C10][C11][C35][C46][C47][N01]〕

## 前提、背景与工具逐件索引

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md 前提，待签口径，第一至六节〔[C01]〕

SUPERSEDED-OK JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.md 前提，本轮主张和模拟，第三、四节〔[C02]〕

SUPERSEDED-OK OOF_MEAN_BOUND_20261228.md 前提，上轮反例及固定权重，第一至四节〔[C03]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提，已签学生与门，第一、五节〔[C04]〕

SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提，签署范围，第一、六节〔[C05]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md 背景，旧稿仅对比新增项〔[C06]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提，原门与对手，第一、五节〔[C07]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 前提，主表历史口径，第六节〔[C08]〕

SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景，贡献范围台账快照〔[C09]〕

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 工具，核对纪律〔[C10]〕

SUPERSEDED-OK gate_all.py 工具，文证核验〔[C11]〕

SUPERSEDED-OK worlds.py 背景，前次双世界代码〔[C12]〕

SUPERSEDED-OK worlds.txt 背景，前次双世界输出〔[C13]〕

SUPERSEDED-OK consult_checks.py 背景，前次理论检查程序〔[C14]〕

SUPERSEDED-OK consult_checks.txt 背景，前次理论检查记录〔[C15]〕

SUPERSEDED-OK PRIOR_AND_MENU_20261228.md 背景，上轮菜单讨论〔[C16]〕

SUPERSEDED-OK READING_MTR_S_CG_20261227.md 前提，MTR 可换窗对照，第六节〔[C17]〕

SUPERSEDED-OK fit_bound.py 前提，原上端程序，第三节〔[C18]〕

SUPERSEDED-OK fit_bound.txt 前提，原上端输出，第三节〔[C19]〕

SUPERSEDED-OK prior_share.py 前提，原合成学生，第三节〔[C20]〕

SUPERSEDED-OK prior_share.txt 前提，原合成读数，第三节〔[C21]〕

SUPERSEDED-OK prior_share_exact.py 背景，原四批条件均值脚本〔[C22]〕

SUPERSEDED-OK prior_share_exact.txt 背景，原四批条件均值记录〔[C23]〕

SUPERSEDED-OK menu_worlds.py 前提，原合成菜单，第三节〔[C24]〕

SUPERSEDED-OK cl298_core.py 背景，岭回归和尺度实现〔[C25]〕

SUPERSEDED-OK cl259_core.py 背景，速度分层直接臂〔[C26]〕

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES_2.txt 前提，实际版本回执，第七节〔[C27]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.txt 前提，判断件回执，第七节〔[C28]〕

SUPERSEDED-OK basis.py 工具，旧自查仅记录首次回执定位，已由 basis_02.py 修正〔[C29]〕

SUPERSEDED-OK basis.txt 工具，旧首查输出仅为审计保留，已由 basis_02.txt 接替〔[C30]〕

SUPERSEDED-OK raw_headers.py 工具，原值定位〔[C31]〕

SUPERSEDED-OK raw_headers.txt 工具，原值记录〔[C32]〕

SUPERSEDED-OK receipt_family.py 工具，版本回执定位〔[C33]〕

SUPERSEDED-OK receipt_family.txt 前提，实际版本定位，第七节〔[C34]〕

SUPERSEDED-OK basis_diff.txt 工具，自查定位修改差异〔[C35]〕

SUPERSEDED-OK basis_02.py 工具，修正版首查〔[C36]〕

SUPERSEDED-OK basis_02.txt 前提，核对结果，第七节〔[C37]〕

SUPERSEDED-OK refs.py 工具，补查绑定〔[C38]〕

SUPERSEDED-OK refs.txt 前提，补查结果，第七节〔[C39]〕

SUPERSEDED-OK replay.py 工具，计数独立复算〔[C40]〕

SUPERSEDED-OK replay.txt 前提，第三节覆盖及上端〔[C41]〕

SUPERSEDED-OK directions.py 工具，方向及签前反例〔[C42]〕

SUPERSEDED-OK directions.txt 前提，第一至五节手例和界〔[C43]〕

SUPERSEDED-OK toy_policy.py 工具，原菜单模拟再测〔[C44]〕

SUPERSEDED-OK toy_policy.txt 前提，第三、四节模拟〔[C45]〕

SUPERSEDED-OK scope.py 工具，本线程自扫〔[C46]〕

SUPERSEDED-OK scope.txt 前提，扫描原输出与工具摘要，第七节〔[C47]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md | 8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.md | 98f1bad475abbef4218d4bd5934349c38732fb33e249796faa58ae20402d37f7
C03 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\OOF_MEAN_BOUND_20261228.md | 7fc73cff786a323190065c05bc817d6790c1e3c02ab894b0109537c284e612cf
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C05 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md | cd2d3c04c8f7997c6a75c987c56f45bbe5f7e233abe789ccfb7900744907e3e1
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C08 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C09 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C12 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\worlds.py | a5ba083d34a5ab65455e474634a5689b78cf86bc10c830dfa732d3f10652f0ab
C13 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\worlds.txt | 2577825451feafd5941600efc81b546a22e59b7bfc8d85b52419383de8b7275f
C14 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\consult_checks.py | 912883469fb858134c445a32e3e92d3f8c64fcec23cbe14d154597c79cde17ae
C15 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\consult_checks.txt | 9b8a6633476b9612bcd42963c32c4d5c0350a661baf543deb0a7a2620fb3ad42
C16 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 8c826fd93ad082d75c32e20207a2c8131bc3db6ef9862646b9b1cd8469b6327a
C17 | sha | T5\cl_mainline_private_20261226\cl_mtr_womd_1227\READING_MTR_S_CG_20261227.md | e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17
C18 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.py | a226beca5f15ea33b2a8857cbbde2d0fbd0f69eb752d160c3c493d9a94100e81
C19 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 066dbc4904a7ed3f8d4663bc9837600d2879957414d70d590e08374cc5f4d5a4
C20 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share.py | 8aeea4cbc2e547be0352558ef03d806376a212edbcb1ce05a09b130c5cadb866
C21 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share.txt | c0e5726ec878964d9630959c5133726400307625f7d7cdfdf9138c544132a628
C22 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share_exact.py | 34a9c936a8c7268a7a6bd54b63ccb1cf33ce4c66997c429c91cf3f380e1b3b46
C23 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share_exact.txt | 1c4ac71f336e5032eee7db6a0fae99eb50eb53ea2a8de047b5c31a3cec33adab
C24 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds.py | 79160a0b0346d3e4376ed6dedcd704b9588fa21dd7cd615c15093601f7a56c46
C25 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C26 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C27 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES_2.txt | 4c7e1d72daff8d21b59ed6bf93d679e7b69ed6ee34f310c61de8df39c5ee9c5e
C28 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.txt | 48177daa1657c9d4c67af142ce1a302d656f8f8da108bb6c1f9760f3fbf75d4d
C29 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\basis.py | 998902eef571f621eb99c6969d25b3e7455fd74330dbb08773521cb45619eb39
C30 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\basis.txt | 07bb424380ed73b65261362c6c4e0941c27934722cdd174f5dea5f38cea3ae2d
C31 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\raw_headers.py | d6155363b1eef342f6a237854d2356b413a2c3b09bd7c891d85e98e4a7c10de1
C32 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\raw_headers.txt | 067de0ae13a864d5f99506a6fcbf871db13a808d07dd2e5cc226fcddd967351c
C33 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\receipt_family.py | 973469e17e95047be7cb5b970b054b5873f6c512f6dcfe6bbbae6ef6a0e20a75
C34 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\receipt_family.txt | f7f5d0a353dd9406f14f316644de7a73fe82caea5ee2236af55155b6e27ea0e1
C35 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\basis_diff.txt | 29094f5e2fdc8517d7a93657dcb98ff088390478cd4c5619e68a34f0a0efe12a
C36 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\basis_02.py | 195b751a78267d53d21edb079a1d0dd04265b07e0060e02078eabd72d24dc3f4
C37 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\basis_02.txt | f76535fd0cc210cf427a9322375283d675c7c548a8313ff25825517d561d4883
C38 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\refs.py | 020de517a3c5543f8b1015d3574f985c45f71fe36a684c5e83475ec9867d3bba
C39 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\refs.txt | 7a65c23f66493b50046cfa1d07b955b08eda3419c278ceb0c82505581d10ee79
C40 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\replay.py | 899f2f5a6ed5d0d3e8bc175ce615f571c8251b463f4c463db4f46554bd628538
C41 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\replay.txt | 4bbf22ec8758a8e3b2b499d067aab4dc7141a9f7b6f7297a16fd950bf9162267
C42 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\directions.py | 526908ca83075c82a1e73491b56fc9cde53777527d3cb39b3989a696752ff321
C43 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\directions.txt | ab23ec45bcc98655e7a7479773c83ec7c736c916f089208fc2e06bf1c52265ea
C44 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\toy_policy.py | 130e829be20e03a99b7338168d1cc00a50b459cb4087bdbe956c930afb6c3a82
C45 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\toy_policy.txt | 29b2146788578935c5a0fe5dcfbb4bc20659668c97c71ad77d967222eb399c9d
C46 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\scope.py | d1753cb84d88298bf5de97a27ca1d0570a8012dd533432379d3b522dfa47605a
C47 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\scope.txt | 73730d58774ce920eb1ad3d1848fc6bd2b34e32cd3b889e1d594da7d8a31926d
N01 | nocode | 本轮操作、本人最新决定、独立阅读及核对范围。
N02 | nocode | 本文独立推导、合成反例说明与论文建议。
N03 | nocode | 公开论文的核读范围与解释。
```