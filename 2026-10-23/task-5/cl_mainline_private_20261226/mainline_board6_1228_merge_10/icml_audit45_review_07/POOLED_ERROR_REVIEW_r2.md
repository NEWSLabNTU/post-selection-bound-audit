# 同中心共用误差能回答什么，按车速取供窗又能回答什么

Tier 1 - 若判断有误，会把一次策略比较写成车速透露了未来，或漏掉能翻转策略优劣的出手差。可用下列确定性手例和模拟程序复核。〔[C01][C28][C31][C35][N01]〕
Action: none

给负责人，限本机内部讨论，含已按原等级保护的五格汇总。审阅补充 04 第三版，未签署、未下发，未改变任何已签件、真实数据权限、程序或台账。新算的都是合成例。〔[C01][C04][C08][C24][N01]〕

**建议保留同中心的全池对照，也保留原中心全池对照。** 上轮我担心它无法识别真实条件分布。这个限制仍成立，但它改变了一句可以检验的论文主张。仅与最近动作比，只知道换了排序有无收益。再与一个训练折里所有速度共用的打分法比，才知道本套局部规则是否胜过这一具体对手。〔[C01][C02][C10][C24][C28][N02]〕

**第三版按现有文字先不签。** 主比较不动。建议用一页澄清门槛、中心、数值口径和可写结论。若真要写“按车速取供窗使策略多赚多少”，补印同一数值门槛下的对照收益。若只问原出手窗内的排序，改字即可。〔[C01][C32][C36][N02]〕

## 一　两道问题共用一个对照

记 W 为多未来选择臂，R 为多未来直接修正，S 与 CG 为原有的两条策略。每颗、每个外折分别固定 W 的先验、参数、可换菜单和出手标记 A。同一窗的动作是一整条轨迹。G 是相对校准起点的真实改善，按帧平均平面距离算。V(d) 是全部可换窗上的 A·G(d) 均值，未出手填零。合并沿原场景和三颗权重。〔[C01][C05][C11][C12][N02]〕

| 记号 | 决策用的中心 | 动作怎么挑 | 依据 |
|---|---|---|---|
| M | 局部中心 m | 取离 m 最近的合法整条替换 | [C01] |
| Cc | 局部中心 m | 全池误差减去全池自己的逐帧几何中位数，再平移到 m，按平均距离择优 | [C01] |
| Q | 局部中心 m | 保留局部 201 份未来的原来选择 | [C01] |
| P | 全池中心 m₀ | 全池误差直接加回先验，按平均距离择优 | [C01] |

用 T=V(Cc)−V(M)，H=V(Q)−V(Cc)，K=V(Cc)−V(P)。本节 H 只表示形状比较，与总表原生事后上界不同。建议定稿写作 Δ形。〔[C01][C04][N02]〕

- **同中心排序**为 T+H=V(Q)−V(M)。T 是在局部中心改用共用分布打分的差。H 是局部形状与拟合全池形状之间的差。〔[C01][C32][N02]〕
- **原出手窗内局部与全池之差**为 H+K=V(Q)−V(P)。K 是在共用形状下换中心引起的离散选择差。两个对比起点不同。H 在两条等式里各出现一次，三笔相加没有对应的主比较。〔[C01][C32][N02]〕
- **与旧 S 比的 F2**还含调参和出手变化。F2=(T+H)+[V(M)−旧 S 的均值]，也等于 (H+K)+[V(P)−旧 S 的均值]。仅因 T 为正、H 与 K 各自含零，不能说 F2 来自打分，更不能说只有打分有用。两项之和要在同一批场景重抽中直接算带。〔[C01][C05][N02]〕
- **论文主读仍是 F1**。W、R 采用同一套构造与调参规则，参数分开选，实际使用的情景未必逐窗相同。I=F2−F3 才对应相对位置是否改善。F4 比本窗与借来菜单，另含借法与调参差。供误差和供菜单是两套索引。〔[C01][C02][C04][C07][N02]〕

## 二　按车速选供窗还会改变出手

保留 W 选中的原始数值门槛 τ，取全池原中心动作 P 自己的平均改善分数，同样严格大于 τ 才出手，记作 Aₚ。沿 W 同一参数，局部与全池各用自己的分数做决定，差额恰好为下式。〔[C01][C11][C13][C35][C36][N02]〕

**局部减全池 = H + K + E[(A−Aₚ)G(P)]。** 这里 τ 是训练时选出的那个数，不能拿它在新分数中的分位重新算门槛。最后一项可用已经打过分的 P 与不动得到，不调新参。它只比较固定配方的两种取供窗方式，不能宣称胜过所有另行调过的全池策略。〔[C11][C13][C35][C36][N02]〕

取三组等权，每组 201 个完全相同的供窗，标量可放在平面同一轴重复 30 帧。先验零，菜单为 2 与 8，门槛零。局部未来分别为 8、0、2，评价未来为 5.2、2、2。全池选 2，每组的预测改善都是 2/3。局部只在第一、三组出手。〔[C35][C36]〕

| 何处变了 | 固定出手窗 H+K | 出手差 | 同阈值各自决定 | 依据 |
|---|---:|---:|---:|---|
| 第一组换人更好，第二组错过好动作 | +2/15 | −2/3 | −8/15 | [C36] |
| 四种动作完全相同，第二组避免坏动作 | 0 | +2/3 | +2/3 | [C36] |

第二行把局部未来改成 4、0、2，评价未来改成 4、−2、2。即使再报强制出手比较，第二行也看不到这一收益。最小补救就是直接报上述同阈值之差和配对带。若不加，删去“总作用”，把 H+K 限定在 W 原出手标记下。〔[C01][C35][C36][N02]〕

## 三　回到上次三个世界

沿用原中心 (2,2)，合法动作是中心加 (1,0) 或 (0,0.8)。每帧相同，两组等权，都出手。X 在横向 −1、0、+1 处分别有 80、41、80 份，Y 转到纵向。预测库固定为第一组 X、第二组 Y，共用库各半。决定先作完，再按不同的真实合成分布积分。〔[C02][C14][C16][C18][C31][C32]〕

| 评价未来 | T | H | K | 相对本例中最佳固定动作 | 同参 Q 减直接取中心 | 依据 |
|---|---:|---:|---:|---:|---:|---|
| X、Y，正确匹配 | 0 | +0.09129 | 0 | +0.09129 | −0.18358 | [C32] |
| X、X，真正同律 | 0 | +0.09129 | 0 | −0.09129 | −0.29527 | [C32] |
| Y、X，正好相反 | 0 | −0.18526 | 0 | −0.18526 | −0.46013 | [C32] |

单位为合成毫米，最佳固定动作是两组必须选同一条且可看总体分布后的数学参照。只有这个手例有相同菜单。沿上次原概率精确枚举，H 依次为 +0.09225、+0.09225、−0.18569。改成 101 份后三项为 +0.09035、+0.09035、−0.18484。〔[C16][C17][C31][C32]〕

为什么前两行一模一样？Q 在两组选第一条、第二条。M、Cc、P 均选第二条。只有第一组会改变 H，而两行第一组的真实未来完全相同。第二组的真实分布如何改变都不影响 H。仍然评价 X、X，若把共用库校准为真正的 X，T 变为 +0.18259，H 变成 −0.09129，T+H 完全不动。这就是加入共用对照的价值和局限。〔[C31][C32][N02]〕

**第三版的窄命题成立。** 记 J_c 为拟合共用分布下的预期距离。固定决策时信息，若每窗真实的中心残差确实服从该分布，则 H 的条件期望为 E[A·(J_c(Cc)−J_c(Q))]≤0。要得到这个符号，其实只需 Cc 在两动作间按真实条件平均损失更好或持平。H 为正可指向相对这份拟合全池的排序改进，不能排除别的共同分布。固定训练产物的场景带也不含重新拟合的波动。〔[C01][C05][C31][C32][N02]〕

**不要求训练和评价来自不同总体。** 设各速度都从同一分布独立取样，横向和纵向两种分量按 0.7 和 0.3 混合。两组各 201 份，供窗在左右、上下、原点的计数分别为 (58,58,22,22,41) 和 (48,48,32,32,41)。两个几何中位数严格都在原点。全池仍选第二条，真实同律下第一条更好，H 为 +0.00833。〔[C33][C34]〕

在同一造法下，13 组各 201 份，10 万次抽训练库里有 16,944 次同时满足“所有中位数严格在原点”和“固定这次训练库后，新未来上的 H 期望为正”。把混合权重改为 0.75 时为 584 次，改为 0.9 时为 0 次。它们是这个造法的联合计数，没有算置信带或重跑五折，绝非误报率估计。反复训练的平均和某次训练后的条件表现要分开。〔[C33][C34][N02]〕

![保持动作不变时，对调评分残差能揭示的差异](matched_or_pooled.png) 〔[C39][C40][C41]〕

## 四　分清“这个全池恰好弱”与“误差放到对应窗时更合用” 〔[C32][C37][N02]〕

这是对解释的进一步诊断。我做了手例和全合成核算，未将它列为正式任务。交换两套训练误差库也有缺点。在两组真实误差都是 X 时，只要第二组的菜单不能换赢家，或只让第一组出手，局部相对随机分派两套库仍能得 +0.04565。〔[C16][C17][C28][C31][C32][N02]〕

**另一种查法只换计分对象。** 每颗、每个外折独立处理。先决定所有动作和出手标记，设 vᵢ=uᵢ−mᵢ。把第 j 窗的整段中心残差平移到第 i 窗，算 Dᵢⱼ=Aᵢ[L(mᵢ+vⱼ−Ccᵢ)−L(mᵢ+vⱼ−Qᵢ)]。只在相同坐标口径中做。j 取同折全部可换窗，含未出手窗，不改 i 的菜单、中心、动作、权重或门。两个下标不跨折，不给拟合、排序或选参回传任何结果。〔[C31][C32][C37][N02]〕

- 实际 H 是对角平均。混排均值是所有 i,j 组合的平均，含 i=j，等价于均匀随机排列的平均。两者的差等于所有二窗组合中 [Dᵢᵢ+Dⱼⱼ−Dᵢⱼ−Dⱼᵢ]/2 的平均。若给定已经冻结的输入与训练产物，每窗 v 的条件边际律都相同，差的条件期望为零。这个期望等式不用假定真实共同律等于拟合全池，也不要求菜单一样。〔[C31][C32][C37][N02]〕
- 三个世界按 201 份算，这个差依次是 +0.13828、0、−0.13828。它能把同律那行分出来。第一行实际只有 +0.09129，因为混排下同一批局部决定要亏 0.04698。因此不能把 +0.13828 当成能赚到的收益。〔[C31][C32][C39][C41]〕
- 同速分层内再作全配对，就能把上述差拆成“同速混排减全体混排”和“原配减同速混排”。若两组只在已知菜单类型的构成上有差别，前一项也可能为正。若两组真实未来各为一个确定点、预测中心却没有跟上，原配减混排也能为正。这里只问拟合中心剩下的误差与决策是否匹配。不能声称识别了真实方差、车速的独立信息或因果效应。〔[C33][C34][C37][N02]〕
- 这比为每窗重算整套新菜单便宜，但仍是新的配对用途，且成对分数共用行列。若要正式做，须在读前另定目标、坐标、支持和权限，不能把 n² 个配对当独立样本。当前优先同门槛的策略差，不以本节作为签字前置。〔[C01][C05][C35][C37][N02]〕

## 五　要接回 §4.5，最值得写的是局部打分究竟改变了什么

以 Q 与 Cc 共享的精确 m 为起点。令 h=d−m，r=t−m。对每帧的 r≠0 取单位方向 s，r=0 用单位球内的向量补齐，使各自分布下 E s=0。几何中位数的最优性保证可行。设 B(r,h)=‖r−h‖−‖r‖+s·h≥0，此处 B 是实际余量，总表的 B_余 是它的上界。于是对每一种居中分布 F 都有下面的关系。〔[C01][C04][C67][C68][N02]〕

**J_F(d)−J_F(m)=逐帧平均 E_F B(r,h)。** 中心相同，连续修正的最佳动作相同。离散菜单还要比较偏离中心时的损失。局部规则与共用规则选择不同，说明它们对这些偏离代价的排序或并列处理不同。真实 H 再问这种改变是否有用。此处不需要把真实误差也当成模拟分布。近似中心仍按第三版性质 47 保留相应线性项。〔[C01][C04][C26][C67][C68][N02]〕

**这条机制有明确的看不见的部分。** ADE 是每帧平面距离的平均，故任一完整合法动作 d 的期望损失只取决于每帧的二维边际分布。固定先验和供窗集，在每个帧内独立打乱未来的归属，所有候选分数和门槛比较均不变。这里没有把不同替换的输出逐帧拼接。〔[C01][C67][C68][N02]〕

- 手例中相邻帧的中心乘积均值从 +0.79602 变为 −0.79602，六条候选的分数一字不变。即便速度能区分两种完全不同的时间依赖，也可能无法帮助这个决策。〔[C67][C68]〕
- 另一个手例只改高误差出现在哪几帧，均值和几何中位数相同。局部排序比全池多赚 0.09440。换成逐帧平方距离，两条动作偏离最优点的期望代价恒为 0.125 和 0.18。这是对照几何的解释，不是建议改主指标。〔[C67][C68][N02]〕

可用于方法节的英文如下，数学本身不作首创宣称。〔[C04][C67][C68][N02]〕

> At a common framewise geometric median, the two scenario distributions agree on an unrestricted optimum. They may still rank the available swaps differently because they assign different costs to departures from that optimum. Under mean displacement error, only the framewise spatial marginals enter these costs [C67][C68][N02]. Changes in temporal dependence alone cannot change the expected ranking [C67][C68][N02]. [C01][C67][C68][N02]

## 六　两个会错读中心的例子

**中心移动有利于离散选择，可能有害于直接修正。** 先验 4，局部 201 份残差均为 3，全池另有 402 份 0。菜单为 2 与 8，实际未来 5.1。全池中心是 4，局部中心是 7。按共用形状移动中心后，选 8 代替 2，K=+0.2。直接输出中心却由误差 1.1 变成 1.9，改善为 −0.8。第 122、199 行应改为“在共用形状下，换成局部中心使选出的替换多赚 x，直接使用该中心的收益另看”。R 参数另选，不能把 K 计给 R。〔[C01][C31][C32][N02]〕

该例 Q 与 Cc 相同，H 的距离上限是零，H+K 却为正。第 200 行若要说“没余地”，应另取 E[A·L(Q−P)]。H 的上限是 E[A·L(Q−Cc)]，两者分母都是全部可换窗。出手窗内均值还要乘出手比例才与原账同口径。κ 全零或所有比较动作相同时，只说规则间没有产生可量的变化。〔[C01][C31][C32][N02]〕

**全池中位数要有确定选法。** 先验 3，201 份局部残差全是 +1，另 201 份是 −1。全池中位数可以是 [−1,1] 任一点。合法输出 3.6 和 4.6，实际未来 3.6。取左端时 (T,H,K)=(−1,+1,−1)，取右端时均为 0，两项总差仍全为 0。建议全池恰有一段最优线段时取线段中点，与标签、菜单无关。计算 P 直接用原全池，不从两次重新居中的浮点数还原。〔[C01][C31][C32][N02]〕

还有顺序问题。先换中心、再换形状是可复现的路径。同一份全池，若固定局部形状移动中心，赢家可能不变。故将 K 写成“在共用形状下”的差即可，不必增算所有换序。〔[C31][C32][N02]〕

## 七　第三版三组造数的独立复算

只复用原程序的造数函数、种子和原折序，另写岭回归、供窗排除、距离计算、中位数迭代与计分。每种 12 批，各 1,500 窗、6 帧、12 个候选，五折，κ 固定为 1。原程序调参用 67 份，外折用 201 份，网格简化。没有把这次复现称为正式程序验收。下表是合成单位，主表九个格子按原小数位全部相符。〔[C25][C26][C37][C38][C69][C70]〕

| 合成条件 | 打分 T | 形状 H | 中心 K | H+K | H 减混排 | 同速混排减全体混排 | 依据 |
|---|---:|---:|---:|---:|---:|---:|---|
| 同律，后几帧散 | +0.009685 | +0.000043 | −0.000125 | −0.000082 | +0.000076 | +0.0000005 | [C38] |
| 散布所在帧随车速变 | +0.000005 | +0.006909 | −0.000632 | +0.006277 | +0.013470 | +0.014040 | [C38] |
| 偏斜随车速变 | +0.004371 | +0.000287 | +0.005455 | +0.005743 | +0.000624 | +0.000353 | [C38] |

同速采用造数本身在 0.5 的分界，只用于这批人工信号。第一行 T、第二行 H、第三行 K 均为 12 批全正。偏斜行 H 的批间均值标准误约 0.000348。固定原出手标记，直接把全池中心换成局部中心，三行平均改善另为 −0.002818、−0.002014、+0.048552，不能用 K 代替。〔[C25][C37][C38]〕

**程序有一处口径错位。** 原模拟第 91–96 行的 c 与 o 是按速度次序系统抽 201 份，cf 与 of 才是全池。第 105 行的三笔全池差正确。第 100、106–108 行换人、动作距离及两个 t 仍用抽样版。原“换人上限”三行分别约 0.01084、0.13150、0.03833，独立按全池重算为 0.00743、0.12937、0.03243。它们是不同对照的数。第二种世界里约 0.83% 的合成窗出现全池形状差绝对值大于抽样版动作距离。正式实现需用同一动作核差和界。〔[C25][C26][C37][C38][C71][C72][C73][C74]〕

**已有手例的盲点。** 性质 50 两个例子 K 都为零。若把 P 误接为 Cc，K 会恒为零，性质 49 两条加法照过。可直接用本稿第六节 K 为正、H 为零的例子补一项核对，不改变研究问题。若列同阈值各自出手的差，再用第二节翻号例。其余已修的单调性限定、近似解的线性项与偏差方向按第三版保留。〔[C01][C02][C26][C32][C36][N02]〕

**时间要按分母报告。** 一分钟量的是单核、单颗、3,247 窗、2,600 供窗、20 个替换、30 帧的一种全池动作。朴素全扫时两次全池评分的距离项数是一次选好参数后 201 份局部评分的约 25.87 倍。这一比值不含嵌套调参，也不是整项用时倍数。以每窗 923 个候选的假想规模为例，两次全池约 4,675 亿次平面距离，不能把 20 个候选的时间直接搬过去。原定全尺寸替身计时有必要，不以实测前的计算量替代。〔[C01][C26][C31][C32][C75][N02]〕

## 八　五格各能改变哪一句话

以下是已交总表的旧比较，单位为每可换窗毫米。按总表所列原带摘记。动作、供窗和参数没有按第三版重新计算。五格共用许多场景，不能用一格含零、另一格不含零来判架构差异。〔[C04][C05][C27][N02]〕

| WOMD | 已有 S 减 CG(F0) | 最值得问什么 | 依据 |
|---|---|---|---|
| Wayformer | +1.773 [0.707, 2.841] | 唯一在这份同口径有带对照中已见正差。先看 F1 能否维持、I 是否改变领先幅度，随后解释 H 与 K。F1 正而 I 含零也可能只是保留旧优势。〔[C04][N02]〕 | [C04][N02] |
| NDPNet | +0.525 [−0.117, 1.165] | 同速残差排序和共用打分能否拉开。若 T 正而 H 含零，能写前者的单点对照有改善，不能写局部用法多赚。 | [C04][N02] |
| AutoBot | +2.721 [−0.375, 6.147] | 自身可换 4,972 窗，共同 3,247 窗只有 +0.84 点差。优先区分原出手窗与同阈值各自出手，别把构成和开门变化归给误差形状。 | [C04][C36][N02] |
| DenseTNT | −80.09，未交这一格的带 | 可以出现 T、H 为正而 F1 仍为负。原生菜单的限制不能代替校准后菜单的计算。沿用 K6 限定及原保护，不能把原生界搬到这里。 | [C04][N02] |
| MTR | +0.220 [−0.377, 0.815] | 本窗相对速度借菜单为 +1.065 [0.396, 1.746]。先看 F4 和 F1 是否仍分开，再看 T、H、K 和门。原来借的是候选菜单，本轮按速度取的是供窗误差。 | [C01][C04][N02] |

MTR 是最能说明这几道问题彼此独立的一格。若 H 正、F4 正而 F1 含零，最多说明局部打分改进了本菜单内的选择、本窗策略好过这份借法。直接到达中心可能仍有更低的距离代价，选参与出手也可能抵消。若只见 T 正，不能以 F4 为证把收益归给速度。若 F1 正仍要看 I，避免把旧优势归给新方法。MTR 按原决定另列，不随四格自动放行。〔[C01][C04][C32][C36][N02]〕

## 九　两份英文咨询里，哪些建议值得采纳

**我最赞成的反例同时出现在两份咨询中。** 设三个速度组的未来相对点预测必为 (−1,0)、(0,0)、(1,0)，组内没有任何波动。各组菜单为自身中心加 (1,0) 或 (0,0.8)，真实未来正好为当地中心。局部和最近两法都取第二条。全池只扣一个中心，于是速度组之间的平移被当作了组内散布。平移到局部中心以后，它选第一条。〔[C49][C50][C85][C86]〕

按 Claude 等权例，T=−0.20，H=+0.20，K=−0.06667。按 OpenAI 的 4:2:4 权重，前两项相同，K=−0.08。后一例若先换形状再换中心，两步变成 +0.04 和 +0.08，总和都是 +0.12。两个例子里所有局部居中形状都相同。把 H 当作“车速让我们知道了散布”，会给出一个明显错误的肯定回答。〔[C49][C50][C85][C86]〕

**因此保留比较，收窄命名。** 全池是原始误差混合后统一居中，并非各速度组先居中后混合。H 要明确为“局部居中排序相对全池统一居中排序”。不能靠这三笔把真实机制一一归因。两端和 T+H、H+K 都不依赖 Cc 的选法，单项会依赖。全池中位数的定义尤其重要。〔[C01][C32][C49][C50][C86][N02]〕

**谁的计算建议值得留。** 两边都倾向优先错配完整局部误差库。Claude 建议按速度序转半圈，OpenAI 建议同折独立重派。两组等权且菜单相同时，半圈差的一半与独立重派的差相等，多组时没有这个保证。即使预测的全池律恰好等于真正的共同律，只让第一组的菜单没有选择空间，第二组仍可选择，半圈差的一半也可达 +0.02336。错配比较能量“这套分配是否胜过那套分配”，不能取代 P。〔[C31][C32][C49][C50][C85][C86][N02]〕

我不采纳撤 P、K 或把错配改成门槛。正文先要回答用本法还是用全池。删 P 会漏掉共同打分不变、仅换中心就能改变决策的情形。若要研究同律假说，第四节的计分残差混排更省，也允许菜单不同。OpenAI 同样提出此法作为备选。两种混排不必全上。〔[C28][C32][C36][C38][C49][C50][N02]〕

**不要写“全池一定更难赢”。** OpenAI 的例子可以直接用二项分布核对。共同误差取 1 的概率为 0.005，否则取 0，候选相对先验偏移是 −0.9902 和 +1。后者在遇到 1 的经验频率超过 0.0049 时获选。201 份只要出现 1 次，2,001 份至少需 10 次。获选概率约为 0.634877 与 0.543011。小样本平均反而多赚约 0.00001837。只用符号反驳必然性。〔[C49][C85][C86]〕

**最近动作是否通过原门。** Claude 倾向按原 W 的情景分数，OpenAI 在把它当作独立点策略时倾向按点分数。沿上一稿已讨论的问题，我建议明写 B=1{J_Q(0)−J_Q(M)>τ}。这使 B≤A，比较的是在原来的门下选中 M 能否出手。若另用点分数，可能出现 M 开而 Q 关，须另计这一侧。P 的同阈值读数用 P 自己的分数，回答另一道问题。〔[C02][C20][C21][C49][C50][C76][C77][N02]〕

## 十　建议直接替换的读法

> 在固定局部策略的参数、候选菜单与出手窗后，我们分别比较局部中心上按点距离、按全池统一居中的误差和按速度邻域误差排序的收益。另将全池中心与局部中心放进同一全池打分规则，量出动作改变带来的差。另报按同一数值门槛各自决定是否出手时，局部取样相对全池取样的收益。所有比较都以同一批可换窗为分母。〔[C01][C32][C36][C80][C81][C82][N02]〕

若不保留同门槛各自出手的差，删第三句。若 H+K 的带跨零，写“在原出手窗和配方下，两种排序没有分出”。若该带全在零以下，写全池排序更好。若同门槛结果反号，正文先报实际规则比较，再说明排序与出手贡献相反。不拿强制出手、错配、旧 S 的差代替主读 F1。〔[C01][C32][C36][N02]〕

## 复核范围和记录

核对第三版及上一稿相邻回执、版本链与负责人原话，查第七版总表、第五版与两个已签补充相关处、原拟合选择路径、供方造数原程序及摘要。另读[假设与推理台账](https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit)和[研究日志](https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit)中已经取回的相关条目。前者在 12 月 25 日标有容量上限，续件见 C27。日志首次限流后已读到有关原设计和口径的条目，未取到在线台账（二）的本次新条目。重开与本次提问用 C09、C10、C24 定界，第三版以提交摘要为准。未打开真实账本、保护标签、原始逐窗数或封存预测，未把模拟读成新实测。〔[C01][C02][C04][C05][C06][C07][C08][C09][C10][C24][C27][C29][C30][C78][C79][N01][N03]〕

咨询前的独立判断在 before.txt。两路同一英文正文，未发送路径、摘要、模型实数或原私件。本机核验初稿有五处标记缺失，已只补标记。OpenAI 首次经通用脚本的请求被自动审批拦下，理由是本机核验稿含路径与摘要。改用不读取本机材料的独立脚本，所发纯英文与 Claude 逐字相同。每方一次成功，均为 max 和 128,000 输出上限。OpenAI 记 52,533 输出，结束状态 completed，Claude 记 113,169，结束原因为 end_turn。这些数含推理计量，均未截断。两份咨询是讨论意见，决定依本稿复算。〔[C28][C42][C43][C44][C45][C46][C47][C48][C49][C50][C51][C52][C53][C54][C55][C56][C59][C60][C66][N03]〕

**我自己的两处辅助错误。** 绘图时手抄摘要少一位，原值诊断后另存绘图稿，图中数据与统计量未改。核 Claude 例的附加手算中，我把三个组的直接中心平均写成 1，正确为 (1+0+1)/3=2/3。该草算停在额外自检，未跑后半段，已保留原件，此处不称其通过。三笔用两份咨询对应的两种权重分别做离散期望另算，见 C85、C86，旋转例亦见 C31、C32。〔[C31][C32][C39][C40][C61][C62][C63][C64][C65][C85][C86][C87][C88][C89][C90]〕

复算在本机用 python -B -u 及下列脚本，输出在相邻 records 中。记录内列版本、随机种子或无随机性。第三版七种批量造数仅重算负责人点名的三种，未覆盖其余四种与真实程序性能。扫描覆盖本会话 36014 至 36961 行，135 次工具输入，命中为英文接口程序。扫描后仅汇整本机引用、整理由本人阅读的文稿和核验。无接站、下发或改签。〔[C29][C30][C31][C33][C35][C37][C38][C57][C58][N01]〕

<details>
<summary>前提、背景与工具逐项底单</summary>

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r3_PAIRED_FUTURES.md 被审第三版。〔[C01]〕

SUPERSEDED-OK MEDIAN_RANKING_REVIEW.md 前次审阅，原手例与原立场。〔[C02]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r2_PAIRED_FUTURES.md 被接替的第二版，仅比较差异。〔[C03]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261228_r7_4.md 第七版唯一总表与 §4.5。〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版分析母件。〔[C05]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 原学生及直接修正对照，只界定原范围。〔[C06]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 原补充 03，未修改。〔[C07]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 其签字限定。〔[C08]〕

SUPERSEDED-OK OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt 撤下的原由。〔[C09]〕

SUPERSEDED-OK OWNER_REOPEN_SELECTOR_0017_20261229.txt 同意重开的原话。〔[C10]〕

SUPERSEDED-OK cl298_core.py 既有选择器及过门。〔[C11]〕

SUPERSEDED-OK cl253_core.py 既有直接修正与选参。〔[C12]〕

SUPERSEDED-OK native.py 数值阈值网格。〔[C13]〕

SUPERSEDED-OK rank.py 上轮距离手例程序。〔[C14]〕

SUPERSEDED-OK rank.txt 前件输出。〔[C15]〕

SUPERSEDED-OK common.py 上轮共用分布例。〔[C16]〕

SUPERSEDED-OK common.txt 前件输出。〔[C17]〕

SUPERSEDED-OK new_panel.py 上轮三世界图算法。〔[C18]〕

SUPERSEDED-OK new_panel.txt 前件输出。〔[C19]〕

SUPERSEDED-OK gate_split.py 上轮出手分解。〔[C20]〕

SUPERSEDED-OK gate_split.txt 前件输出。〔[C21]〕

SUPERSEDED-OK fable52_max_body.py 既有 Claude 请求构造工具。〔[C22]〕

SUPERSEDED-OK consult_once.py 之前的接口脚本，仅作模板。〔[C23]〕

SUPERSEDED-OK OWNER_COMMON_ERROR_CONTROL_0143_20261229.txt 同中心问题的原话。〔[C24]〕

SUPERSEDED-OK supp04_r3_sim_20261229.py 本次供方造数程序。〔[C25]〕

SUPERSEDED-OK supp04_r3_check_20261229.txt 本次供方造数摘要。〔[C26]〕

SUPERSEDED-OK LEDGER_ENTRY_20261225_2126.md 原台账续件，口径背景。〔[C27]〕

SUPERSEDED-OK before.txt 咨询前个人判断。〔[C28]〕

SUPERSEDED-OK inputs.py 原件核验程序。〔[C29]〕

SUPERSEDED-OK inputs.txt 原件核验记录。〔[C30]〕

SUPERSEDED-OK worlds.py 三世界独立枚举。〔[C31]〕

SUPERSEDED-OK worlds.txt 枚举原数。〔[C32]〕

SUPERSEDED-OK common_law.py 同律训练库模拟程序。〔[C33]〕

SUPERSEDED-OK common_law.txt 同律训练库结果。〔[C34]〕

SUPERSEDED-OK gate_exact.py 出手差精确手算程序，仅改未运行草稿的一行注释。〔[C35]〕

SUPERSEDED-OK gate_exact.txt 出手差验算结果。〔[C36]〕

SUPERSEDED-OK pilot.py 独立重写的三组试算。〔[C37]〕

SUPERSEDED-OK pilot.txt 批次和均值。〔[C38]〕

SUPERSEDED-OK plot_r2.py 更正抄录后图程序。〔[C39]〕

SUPERSEDED-OK plot_r2.txt 作图读回。〔[C40]〕

SUPERSEDED-OK matched_or_pooled.png 合成示意图。〔[C41]〕

SUPERSEDED-OK CONSULT_POOL_r2.md 仅补标记的本机英文底稿。〔[C42]〕

SUPERSEDED-OK CLAIMS_CONSULT_POOL_r2.txt 通过的底稿回执。〔[C43]〕

SUPERSEDED-OK question_en.txt 两路实际外发英文正文。〔[C44]〕

SUPERSEDED-OK consult_once.py Claude 发送与接口演练程序。〔[C45]〕

SUPERSEDED-OK consult_once.txt 双接口离线演练。〔[C46]〕

SUPERSEDED-OK english_only.py 只含英文正文的 OpenAI 定稿发送程序。〔[C47]〕

SUPERSEDED-OK english_only.txt 单接口离线演练。〔[C48]〕

SUPERSEDED-OK openai_answer.md OpenAI 评议原文。〔[C49]〕

SUPERSEDED-OK claude_answer.md Claude 评议原文。〔[C50]〕

SUPERSEDED-OK openai_wire.json OpenAI 请求口径。〔[C51]〕

SUPERSEDED-OK claude_wire.json Claude 请求口径。〔[C52]〕

SUPERSEDED-OK openai_usage.json OpenAI 用量。〔[C53]〕

SUPERSEDED-OK claude_usage.json Claude 用量。〔[C54]〕

SUPERSEDED-OK receipts.py 响应核对工具。〔[C55]〕

SUPERSEDED-OK receipts.txt 响应核对记录。〔[C56]〕

SUPERSEDED-OK trace.py 本轮工具调用盘点程序。〔[C57]〕

SUPERSEDED-OK trace.txt 本轮工具调用盘点。〔[C58]〕

SUPERSEDED-OK CONSULT_POOL.md 初版缺标记留档，由英文底稿修正本接替。〔[C59]〕

SUPERSEDED-OK packet_gate.txt 初版拒收记录。〔[C60]〕

SUPERSEDED-OK plot.py 绘图稿缺一位本地摘要留档，由图程序修正本接替。〔[C61]〕

SUPERSEDED-OK plot.txt 第一次图自检。〔[C62]〕

SUPERSEDED-OK plot_diag.py 原值诊断程序。〔[C63]〕

SUPERSEDED-OK plot_diag.txt 原值输出。〔[C64]〕

SUPERSEDED-OK plot_change.txt 图稿修改缘由及差异。〔[C65]〕

SUPERSEDED-OK packet_gate_r2.txt 英文底稿通过记录。〔[C66]〕

SUPERSEDED-OK marginal.py 逐帧边际例程序。〔[C67]〕

SUPERSEDED-OK marginal.txt 逐帧边际例输出。〔[C68]〕

SUPERSEDED-OK external_cases.py 独立枚举咨询的两种组权重、稀有事件、换库反例。〔[C85]〕

SUPERSEDED-OK external_cases.txt 枚举结果。〔[C86]〕

SUPERSEDED-OK pooling.py 咨询例首版手算辅助，保留未通过的额外自检。〔[C87]〕

SUPERSEDED-OK pooling.txt 原始手算辅助输出，未把未跑的段落作为证据。〔[C88]〕

SUPERSEDED-OK pool_diag.py 附加期望错因的只读诊断。〔[C89]〕

SUPERSEDED-OK pool_diag.txt 三个组的原始数与实际分母。〔[C90]〕

</details>

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r3_PAIRED_FUTURES.md | 6fe1e7b84852d3a1e970b6d8081602cb1e8a1c14de34cc11363ce298ccf5663a
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\MEDIAN_RANKING_REVIEW.md | 436eaf3ac03716a3ada2cb182ea20d04fdaf45f180a1b6e44c14ff0649781e3c
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r2_PAIRED_FUTURES.md | 1fd5cb7565f5f90b4ee1212300aed365ec6cc6982f5557d192ea6700fdb17898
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
C14 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\rank.py | 4f92628c2337ee903a08405b57210fd00d8b2d89e1526ec520da9b649e16c86a
C15 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\records\rank.txt | e2d56bbecf8a31a6dad61dd718fd960dd00420e0d2d388dc379b407a3a405563
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\common.py | 91ebaedb770f23bd14901c28b6a5fccef871bc72f56e3a1b387800a039513bd3
C17 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\records\common.txt | ac2244319325cffc5a56cd2f30ac36b374f9ac1b76ae3a03a04d2d903b90760c
C18 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\new_panel.py | 74e5d5bfd086aba389056ebfb37622b84104c034a02cfb1e540a0ba2f33d0f36
C19 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\records\new_panel.txt | c75a13a0fa174326cf358117266324ac9ea0b98eb63b4d49bb96e489e3020fd5
C20 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\gate_split.py | 44ded59eb81570ca96d00129e07fdfcf893160142dde418dec1964664c0dd3e1
C21 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\records\gate_split.txt | 3072584df4bc811b6acef9dce26c054a66a8faceccb5257b0dce1158ef3c5176
C22 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\fable52_max_body.py | ce77e66d5394ad775277e087e21f4b945656e0e2831bcd524179a346d3ce9d33
C23 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_06\consult_once.py | c6f55734b8da482fa0992344c1cdead89f5175f2def482c0354768f85a484d24
C24 | sha | T5\cl_mainline_owner_20261227\OWNER_COMMON_ERROR_CONTROL_0143_20261229.txt | e11f47618ae5b27795fbba6d6692b0db69e1a55e85fec5bb2e9ba8afa8729207
C25 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_sim_20261229.py | 5deb37e46a18f7e62e3e02bbd5b0f76042724666d5eb40f079b5da0082b832f1
C26 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_check_20261229.txt | e48a170112e7edf7c628d4a3a33cbdf7d48474b6897a7531f3e670e6efc7e3ab
C27 | sha | T5\cl_mainline_ledger_overflow_20261225\LEDGER_ENTRY_20261225_2126.md | b25d2368d93cba83d3cb149f285b9cd0ad0916eee6746c9941eb1cc728a71836
C28 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\before.txt | b1110dfd87a8daf2e3274e3ee892868d7984b1d175569b2216cf80fbfe8dddb4
C29 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\inputs.py | cae13eaed9f45de681becf469477e4a24ea87f10d60439ce5bef2da02fbce94c
C30 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\inputs.txt | 452f0e4dc422e81bc5334d04548f0e617270f7fb49ca8e162f32b08f1c188fea
C31 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\worlds.py | ebaaf9254127195a326ed7a52f541d577be300ec2bce9ecc0e1c100c79a96e48
C32 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\worlds.txt | 710af82ed7d5bc0500e8b9a9d8d6fcccaa1204359fabc033c8805de4fccb5e04
C33 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\common_law.py | d487976faffebb0e9ebe2f5b9b2848fbe1ceccb26b0792ecb0c7e72906164dde
C34 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\common_law.txt | ce1ed17148f9cc5f0be4b1aa85f3c8f5346e1068a6d77e4822e371ac92714879
C35 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\gate_exact.py | a7ecbc13bcbeb768a800e39f5e92ef3811dc44619289ef0c1a6548df18e7f06d
C36 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\gate_exact.txt | 9a941203d725ce0139865c9a63f9a4d4e033cd2b39b7ff9422e16e6e8384b0a0
C37 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\pilot.py | e521059cd9b3593e7c0fa5ec136271fda6e54e138660d4fea4a285496b8333c6
C38 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\pilot.txt | 6ade7c9dfc6dd9400d8be2772289f779ae85c7e9f8f7552b0ec043c5a0e1fc17
C39 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\plot_r2.py | b5506b1d02d68dfa64c5a987b43400faf547a3d49adb0fd01d8132ecfce92776
C40 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\plot_r2.txt | 6e711101106f97c70b8a1fd2aa5649a326f6967b211e146b36ed5fc336330c7f
C41 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\matched_or_pooled.png | e4b4f04bbc28b12d7013340c2e2adfd204960323776c4ee822f85667f7c980db
C42 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\CONSULT_POOL_r2.md | 68132129367ffd7d516ed371fc73e7b0e3eb7f3034e638628c6a8b7b959b46b5
C43 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\CLAIMS_CONSULT_POOL_r2.txt | 08c4cdf607f042401ced7918aae37dbb6c693875189941309fff743f7f383a85
C44 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\question_en.txt | 4e45b28a847241007f50912032d0ab708806b8fe1848d5e18e167631474aea73
C45 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\consult_once.py | a98405c5f7e247169ee41b56bbff4406f5e89ed1f6666d30582620a2e17eea23
C46 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\consult_once.txt | 6f14922441baf6193f9bb71bf2abf3f618f05006775603f6a3f71f6a46f9310e
C47 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\english_only.py | 890c774846afd5f8235d2dfa083662fde41263f3e192cd3f7cf7a498d3d8a037
C48 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\english_only.txt | 707320d99ccdd44a1ce9a64c6e1f003b3b5d8d4eecbdcbd48350bd40a9943272
C49 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\openai_answer.md | 05979c5466685d3acd634dbf6c8c42586d89a04215f25cdef76ac770b083b23e
C50 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\claude_answer.md | 38b6eda9d26df97066176c496fef064a6e95526b0caf182f26ab5e921aa79ac6
C51 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\openai_wire.json | 5cbedf5c4fc9451d3663fb9c0af5ea2f0e83a894baf9009686daf59be89f6e1c
C52 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\claude_wire.json | 4dd19f2b94f396ba6cea3c5d2a5d3382a51fef2c8654085dc2ca064067583e2d
C53 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\openai_usage.json | 92d5fe95b41719edcfca55d2f8194cf476153287857560c6ffdaaf84b6c13150
C54 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\claude_usage.json | 1070b4c9ecc191a541c493413462b56850c426358ba73d53f7f7151ee1b24215
C55 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\receipts.py | 1e251db1d5d29205c470e2498f9025908e12155c2a9259830cfddf17d472d3ee
C56 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\receipts.txt | 34e828b6561f270668c8cdcf55693d2fd076c8681f1ec9224b097c04b7c83cfa
C57 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\trace.py | 614206993c1013962f7f8181591f00101b8549aadf8fafb82c861f0f16168b9e
C58 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\trace.txt | 62cd9c3e110a290a57b24b2a323fde450c525ffffbf33fe0f2bd085f57943f04
C59 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\CONSULT_POOL.md | fca5de4af2c38717a30633caf3e9bffe5de02ec3555e31417a6228fc63d2a1b3
C60 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\packet_gate.txt | de351a455c486a34444cf7e9f6c3aac8c75f757308ea94c7682def9a81f865ea
C61 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\plot.py | 7de60eac3ef4dc1949151525ab4155856652bf3ebec8ebde9d90b7aa60e86f6e
C62 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\plot.txt | c1193c1954f2542c927f086bf02be8567e9f4211f970bbbfd28722eb6f508bb5
C63 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\plot_diag.py | 386712ca2786423d93d4d89051809494828ca6fce0f43cd1cce48d3140bd66bf
C64 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\plot_diag.txt | 3fe19e4b1383eb1ea9caef47e4eeaa6e89a25ca4dea6ec000ba647a1cb0a2b14
C65 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\plot_change.txt | 5251571fe00ea3cabf8de83a8cf6e9566886ff378aee97e80b2f1e43ad99a6c1
C66 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\packet_gate_r2.txt | e6374885553a559b2febf4558d58dafc6da5c7860d8c81fbba34f72ffc09c903
C67 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\marginal.py | 0b489b2866b23c19c0d49f5ffec85947e096bac97812ae484182a80ce6c28bbd
C68 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\marginal.txt | fedc369a36762a4e33df5ef15327779b30d57cf1bf1ad0e31023509ec396862c
C85 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\external_cases.py | 7a2736a3fb49e6cbed3bdadc08e684e12432fb97ef997d7e5838823a74dc6dcc
C86 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\external_cases.txt | 3a2badbe64a90c8fed947f0ca5715a7ee577383619f6d9deca0c2692ddc6916c
C87 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\pooling.py | 7f213e861889f6c5205f27b7c968e0434cf7406c98200d1ff98cf970a419403a
C88 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\pooling.txt | dfb74459b891da0e75f82350c91d1412e68b527cb30b17d1a0c07155b0868cc3
C89 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\pool_diag.py | 7adaf6776ccc4dc66432c5e1449ccda87e6350bd4bc2936e8879f3c3f6ace307
C90 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_07\records\pool_diag.txt | 91aeaa721817f714a9719f1e7dda37dea6aa9104c9deb40cb1708df31b041135
C69 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_sim_20261229.py | 75 | contains "eps[nb[:,::3]]"
C70 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_sim_20261229.py | 82 | contains "mode==0 or q[2]==1"
C71 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_sim_20261229.py | 94 | contains "acts['cf']=scores"
C72 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_sim_20261229.py | 100 | contains "res['dis'][te]=acts['Q']!=acts['c']"
C73 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_sim_20261229.py | 105 | contains "res['Q']-res['cf']"
C74 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_sim_20261229.py | 106 | contains "res['Q']-res['c']"
C75 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_check_20261229.txt | 14 | contains "一条动作约 1.0 分"
C76 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 292 | contains "s_[te] > ch['tau']"
C77 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 121 | contains "[math.inf]+md+[-math.inf,0.]"
C78 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 298 | contains "K5.select_joint3(cs, tol)"
C79 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | 121 | contains "c['rate'], c['grid']"
C80 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r3_PAIRED_FUTURES.md | 121 | contains "按车速挑供窗的总作用"
C81 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r3_PAIRED_FUTURES.md | 199 | contains "按车速挑供窗把中心挪对了"
C82 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r3_PAIRED_FUTURES.md | 220 | contains "四条动作用同一组参数"
C83 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r3_PAIRED_FUTURES.md | 222 | contains "两个手例"
C84 | line | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_r3_sim_20261229.py | 96 | contains "acts['of']=scores"
N01 | nocode | 本轮用户提出的讨论和权限范围。
N02 | nocode | 本人推导、判断和建议，未代批、派发或变更已签内容。
N03 | nocode | 咨询和台账的回读边界，未写入共享来源。
```
