# 同次数下，选择哪些窗口和采用哪个动作各有什么证据

Tier 1 - 证据排序与跨模型解释会改变论文主张。适用冻结登记和已放行汇总。本文只作主线复核和建议。
Action: none

本件为更新版，含台北时间 12 月 21 日 00:07 接到的两份原始进度。初稿在核源时检出 139 有新版接线，已换用真实完成回执。第二稿表头缺引用，现已补齐。旧稿不再适用。[C244][C247][C248][C254][C255]

## 主线判断

**第三问的实证顺序应改。** 先讲注册的动作排序和两种难度匹配，再用事后上界说明哪些解释已经不够。上轮把后者放得太靠前，也漏掉了已交付的难度分层。本轮核到原表、计算函数和登记条款，留出集无需复开。[C156][C158][C122][C168][C189]

**我对“收益全部来自选候选”有保留。** 在 AutoBot nuPlan 留出集，保留 S 的出手窗而改成均匀替换，S 相对校准的 +6.324 mm 会变成 −0.752 mm。排序对这条具体策略至关重要。同时，在录制内保持各自次数、改按同一难度分排序，S 仍有 +4.716 mm，N6 降至 −1.337 mm。恢复各自的选窗规则，受益更多的是 N6。这三句话分别约束排序、选窗和参照策略的解释。它们没有给“对象身份本身”标出一个价值。[C43][C156][C202][C233]

**两个最有区分力的补充。** 08 颗原策略只相差 85 次出手，实际至少 1,299 窗决定不同。把两边都改为难度排序后，即使允许按天故意给 S 挑较差分配、给 N6 挑较好分配，只要每臂三颗共用当天的分配方式，S 的样本优势仍至少 1.454 mm。第 6.9 节的 45 个原格也已全部核到。以上点值和数学界没有新增的总体区间。[C158][C203][C238][C241][C243]

**当前最值得推进的实证是新增模型。** DenseTNT、NDPNet、MTR 的 WOMD 正式读数检验同信息对照后还剩多少。Wayformer nuPlan 才有与这组留出消融直接相应的方案。两条问题应并行处理。本文未新增模型读数，也未做任何实验签发。[C157][C170][C193][C194][C200]

## 一、重建登记的比较

这里用三秒首选 ADE，单位 mm。臂名间的减号表示相对后者的改善，正值表示前者误差更小。C 为共同校准 C-med。S 在替换菜单里打分选动作，N6 在固定速度层主轴上作带符号修正。二者各有弃权门。未出手时对 C 的增量为零，对另一臂的差仍可能非零。按登记在录制内按窗、车日内按录制、再按车日等权，最后三颗等权。本批每车日只有一段录制，共 243 天、4,817 窗。点值在全体分母上计算，不能拿条件均值替换。[C41][C43][C120][C121][C156][C192][C202]

登记的全批难度匹配 W 先去掉相应臂的门槛，保留该臂原来的可用动作和资格，再按冻结的 P_diff 对候选排序，取该臂原次数。P_diff 在开发集拟合原生误差，输入包括 18 个上下文特征、对象数和槽位外对象数。录制内 W 改成每段各取原次数。两个 W 使用各自的候选池和名额。A-S 只在 S 已出手处对每个合法动作的**收益**等概率精确求均值，未先平均轨迹。没有新增随机试验。[C156][C208][C209][C166]

| AutoBot nuPlan 留出，三颗等权 | 点值 | 日带 | 车辆与日期聚类带 |
|---|---:|---:|---:|
| N6 − C | +2.530 | [0.396, 4.663] | [0.738, 4.321] [C43][C202] |
| S − N6 | +3.794 | [1.981, 5.607] | [1.755, 5.833] [C43][C202] |
| S − C | +6.324 | [3.973, 8.675] | [3.287, 9.361] [C43][C202] |
| S − A-S，同窗换选法 | +7.076 | [4.777, 9.375] | [3.919, 10.233] [C43][C202] |
| S − W-S，整批 | +1.989 | [0.956, 3.022] | [0.804, 3.174] [C43][C202] |
| S − W-S，录制内 | +1.608 | [0.693, 2.522] | [0.547, 2.668] [C43][C202] |
| S 的 W，录制内减整批 | +0.381 | [−0.153, 0.916] | [−0.138, 0.901] [C43][C202] |
| N6 − W-N6，整批 | +3.600 | [1.964, 5.237] | [1.484, 5.717] [C43][C202] |
| N6 − W-N6，录制内 | +3.867 | [2.380, 5.354] | [2.041, 5.693] [C43][C202] |
| N6 的 W，录制内减整批 | −0.266 | [−1.097, 0.564] | [−1.074, 0.541] [C43][C202] |

几项边界会直接影响论文措辞。

* W2 的两条带都在零以上，也都包含预定量级 Δ 约 3.185 mm。方向有支持，不能保证真实增量达到 Δ。动作和选窗五项是看过开发集收益后、接留出标签前确定的次要描述，名义 98.75% 带对这些对比未验证，措辞受较宽带约束。分配差别只对零判断。下文所有相减、极值、计数和上界均为读后复算，不享有原带。[C43][C156][C202]
* 第 6.4 节明确指定**整批匹配**作“胜过难度挑窗”的标题对照，应写“相同干预次数”。第 6.5 节录制内匹配才可称“匹配开窗率”，用于解释。第 6.7 节同窗排序单列。不能因为车日内更容易讲机制就调换预定主次。[C156]
* 逐颗看，08 的 S 对两种难度门均含零。该颗 N6 相对录制内门的日带为 [0.101, 2.919]，聚类带为 [−0.065, 3.085]，也不能下稳定方向结论。两项合并分配差都未定，不等于已证明分配无关。两条加法恒等式须在舍入前核算。[C43][C202]

| 种子与臂 | 各方案出手数，分母均为 4,817 | 原门及录制内的日权率 | 整批日权率 | 录制内 W 漏选数及比例 | 整批 W 漏选数及比例 |
|---|---:|---:|---:|---:|---:|
| 06 S | 3,104 | 64.60% | 64.56% | 562 (18.11%) | 620 (19.97%) [C41][C159][C202][C238] |
| 07 S | 2,056 | 42.73% | 42.97% | 735 (35.75%) | 780 (37.94%) [C41][C159][C202][C238] |
| 08 S | 3,100 | 64.51% | 64.49% | 561 (18.10%) | 622 (20.06%) [C41][C159][C202][C238] |
| 06 N6 | 1,349 | 27.95% | 28.26% | 825 (61.16%) | 877 (65.01%) [C41][C159][C202][C238] |
| 07 N6 | 2,971 | 61.66% | 61.83% | 746 (25.11%) | 804 (27.06%) [C41][C159][C202][C238] |
| 08 N6 | 3,015 | 62.50% | 62.73% | 757 (25.11%) | 801 (26.57%) [C41][C159][C202][C238] |

两种 W 互相之间的选窗重合率，S 为 89.1%–93.1%，N6 为 80.7%–92.5%。例如 06 的两种 N6 难度分配互换了 260 个名额，而原门与录制内难度门互换了 825 个。分配比较和选窗比较实际改动的窗口数量很不一样。相同次数也不保证相同查询成本，W-S 仍需替换菜单，按整批或录制排序还需知道本批的名额。[C41][C159][C156][C202]

## 二、排序值多少钱，哪一臂更受益于自己的选窗规则

### 把同窗对照接回 W2

令 $X=J(C)-J(S)$，$Y=J(C)-J(N6)$，$A$ 为 S 的出手指示，$U$ 是 A-S 相对 C 的逐窗平均收益。按原权重，$X=AX$ 且 $U=AU$。取自已获准的同窗贡献 $D_A=E[A(X-Y)]$，不需要另取交集标签。[C43][C44][C156][C201]

| 同一批 S 出手窗，对全体贡献 | 06 | 07 | 08 | 等权 |
|---|---:|---:|---:|---:|
| 均匀动作对 C | −0.432 | −0.743 | −1.082 | −0.752 [C43][C202] |
| 原 N6 对 C，保留它自己的弃权 | +1.774 | +3.603 | +3.200 | +2.859 [C43][C44][C202] |
| 均匀动作对原 N6 | −2.206 | −4.345 | −4.282 | −3.611 [C43][C44][C202] |
| S 对原 N6，即 $D_A$ | +4.814 | +3.808 | +1.773 | +3.465 [C43][C44][C202] |

恒等式是 $E[U-AY]=D_A-E[X-U]$。从 −3.611 到 +3.465，正好相差 +7.076。S 弃权处另有 +0.329，才是全体的 +3.794。于是，**在 S 的实际出手窗上，用已登记的均匀替换代替排序，会把相对原 N6 的优势翻为劣势，三颗点值同向**。这比只说“平均候选略有害”更直接。不能由此推断所有候选、每个窗口或每种简易排序都会亏。也没有测把 N6 强制施加在全部 S 出手窗的效果。[C43][C44][C202]

### 两臂都用难度分，差距反而扩大

下表每个数字均相对 C。每一列都是整套已测策略的点值或它们的差。横向相减用同一颗同一分母，没有把两臂的出手集合强行对齐。[C41][C43][C156][C202]

| 种子 | S 原门 | S 录制内 | S 整批 | N6 原门 | N6 录制内 | N6 整批 | 最低 S 减最高 N6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 06 | 6.588 | 4.981 | 4.501 | 1.587 | −4.013 | −4.152 | +2.913 [C202][C207] |
| 07 | 7.411 | 4.937 | 4.082 | 2.866 | −1.624 | −1.148 | +1.216 [C202][C207] |
| 08 | 4.973 | 4.230 | 4.422 | 3.136 | 1.626 | 2.088 | +1.094 [C202][C207] |
| 先合并再比较 | 6.324 | 4.716 | 4.335 | 2.530 | −1.337 | −1.071 | +1.805 [C202][C207] |

若两臂分别改用各自名额的录制内难度排序，S 对 N6 的差为 +6.053 mm。整批口径为 +5.405 mm。恢复两边自己的门，差距分别缩小 2.259 和 1.611 mm，回到 +3.794 mm。两种缩小在三颗上方向都一致。对照式为 [C202][C232][C233]

$$
S-N6=(W_S-W_N)+\{(S-W_S)-(N6-W_N)\}.
$$

这排除了一个具体的点值解释，即 S 靠“比 N6 更善于超越各自的难度门”才领先。固定各臂候选规则，甚至从表里给 S 挑最差一列、给 N6 挑最好一列，每颗仍有正差。若每颗各挑最不利组合再平均是 +1.741 mm，与先合并再挑的 +1.805 mm 不同。所有组合共用原测量，不能逐个算作独立证据，也不能把这些点值当作总体差的置信下限。[C206][C207][C233]

**这还没有识别出 S 的增量究竟来自门还是动作。** 例如 06 的 S 和 N6 名额差了 1,755 窗。P_diff 匹配同时保留了各自的配额和去门动作。S 的门也可能特别适合它自己的动作。对照没有提供两种动作在相同窗口、相同配额、相同出手要求下的直接比较。[C41][C156][C159][C202]

### 资格表新增的约束，最接近同窗的一颗

从实际去门资格看，**三颗的合格池在本次留出集恰好完全相同**。每颗 N6 的空桶、非有限投影和恰零投影都是 0/4,081，有限非零为 4,081/4,081，条件零率为 0。原封存只存前三项总计，未存其日权字段，不能把原件的空字段说成实测零。S 的非有限最高分和 P_diff 缺分也都为零。代码把同一个难度数组交给两次匹配，平分时也用相同的窗口 ID 字节序。因此**整批** W-S 和 W-N6 是同一序列的两个前缀，较短者完全包含在较长者中。这不适用于两臂原门，录制内也只能逐段说包含。[C156][C162][C208][C209][C236][C237][C238]

| 种子 | 两套整批 W 共用窗 | 仅 W-S | 仅 W-N6 | 共用窗数除以并集 | W-S 减 W-N6 [C238] |
|---|---:|---:|---:|---:|---:|
| 06 | 1,349 | 1,755 | 0 | 43.46% | +8.652 mm [C238] |
| 07 | 2,056 | 0 | 915 | 69.20% | +5.230 mm [C238] |
| 08 | 3,015 | 85 | 0 | 97.26% | +2.334 mm [C238] |

08 提供了很具体的反证条件。令 $g$ 为额外 85 窗中 W-S 对 C 的**原日权归一化**平均收益。按全体分母，共用窗贡献恰为 $2.334266-0.017626886\,g$ mm。要使共用窗上 S 的动作没有净优势，这 85 窗须平均贡献至少 **132.43 mm**。原分组未返回这个量，不能因其看起来大就假设达不到。06 的对应界仅为 +23.84 mm。07 则需要额外 915 窗的 N6 平均至多 −27.74 mm。这些是现有结果要求某种解释付出的量级，尚无同窗胜出的直接判决。没有据此开启新访问。[C41][C43][C237][C238]

### 确切缺的是哪一格

就 S 内部，记 A 为原出手门，B 为录制内难度门，R 为原排序，U 为均匀选择。已有的相对 C 收益为 $AR=6.324$、$AU=-0.752$、$BR=4.716$，未知 $BU=z$。因此交互 [C156][C202][C207]

$$
I=(AR-AU)-(BR-BU)=2.359874+z.
$$

只要未知的均匀菜单收益跨过 −2.360 mm，交互就能换号。整批难度门下分界是 −2.741 mm。两窗反例固定同一套菜单、预测和门，只改变第二窗的目标方向，三格与原生误差和最优改善不变，交互却可为 +0.25 或 −0.25。它只证明从这三格不能普遍识别交互，未试图拟合全部真实数据。[C206][C207]

如果按两种替换顺序平分交互，排序的平均边际减去选窗的平均边际恰为 $BR-AU$，录制内 +5.468 mm，整批 +5.087 mm，未知项会抵消。这个比较限于选定的难度与均匀参照，分摊方式由人约定。不能由此给 W2 标注“多少百分比来自排序”。也不能把 S 内部缺的 BU 与跨臂缺的“S 门配 N6 动作”混为一格。[C206][C207]

## 三、第 6.9 节已有完整交付，规模问题还能往前走一步

找到了。登记把 P_diff 五分位与槽位外对象数 L 交叉列为主分层。实际执行中，十二项对比所在的程序只负责其中一部分。另一路由 join_registered.py 的分层函数生成，接入已登记的汇总流程。原件在 [difficulty.json](../cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/difficulty.json) 的 P_diff 键。本次按原清单验摘要，核逐格分母、可用标志、同名格等权和边际，没有打开标签或逐窗件。[C120][C122][C156][C158][C166][C169][C189][C201]

* 每颗 4,081 个可替换窗，另有 736 个 L 为零的窗不入表。三颗共 45 个格子均有值，无压格。最小格有 191 窗，最低车日数为 120。每格按本格的有效车日重新平均，各颗分箱的窗口可不同。因此不能把格均值按窗数还原到整批，也不把同名格当同一批窗的逐颗配对。[C158][C192][C202][C203]
* 看三颗同名格平均，15 格的 W2 全为正。回到单颗是 35/45 为正。从低到高五档，每档 9 格中的正值数为 5、5、8、8、9。只报合并热图会遮住异质性。分层是登记项目，统计符号、单调性及突出哪几档是看表后的描述，没有格间检验。[C158][C202][C203]
* 在最高难度档，L 从 1–26 到 27–52 再到至少 53，三颗同名格平均的原生 H 为 67.63、103.02、130.28 mm，W2 为 7.47、5.02、6.83 mm。甚至最高 L 减最低 L 的 W2，三颗分别是 +3.00、+6.26、−11.18 mm。事后可选空间随对象增多而扩大的现象，在这一档没有转成一致的额外收益梯度。[C158][C202][C203]
* 全部 15 个种子与难度档组合里，随 L 严格递增的 H 有 10 个，W2 有 3 个。只看较难三档则为 9/9 和 2/9。原生 H 以未校准输出为基准，W2 比较两种校准后的策略，不能拿二者相除当兑现率。[C156][C158][C206][C207]

![登记难度与槽位外对象数分层，三颗同名格均值](cells.png)

[逐颗格子和边际表](CELLS.tsv) 同时列窗数、天数、原生误差、H、校准、出手数、日权出手率、N6 和 W2。图为已放行表的再表达。[C203][C204][C205]

**对规模解释的限制。** P_diff 和实际原生误差的秩相关三颗为 0.290、0.305、0.279。含规模特征的误差排名并不等于最优的动作收益排名。现有证据能排除“这一种难度排序在相同次数下已能复现各自原门的收益”作为合并点值描述。即使多种尺度代理都在输入里，也不能据此排除其他代理，或认定 S 使用了对象身份信号。分层里登记的终点不含逐格 W-S、W-N6、A-S。它能看 H 与 W2 如何随规模变化，不能看同一格内门为何胜出。[C156][C158][C162][C202]

还有一处需纠正时间顺序。留出补充登记已定义 S 出手窗中按位移严格超过本颗第 80 百分位的组。**原组定义有冻结依据**。后续据此截断 N6、解释异域优劣或提出一种可部署的门才是事后延伸。原组贡献按位移份额比较时，S 相对 N6 的超比例量三颗分别是 −0.454、−0.558、−0.642 mm。组内正贡献与按位移份额衡量的超比例可以反号。均放在主要对照之后。[C42][C50][C168][C241]

## 四、用已登记的分配差别，约束整天换一条规则能做到什么

以下均为这批样本的事后数学约束。若每天只可对整天挑一条策略，令 $Z$ 为日平均的第一臂对第二臂改善，$w=E Z$，$v$ 为这批天的总体方差。相对固定第一臂，额外收益为 $E(-Z)_+$。由 Cauchy 不等式 [C109][C120][C121][C201]

$$
E(-Z)_+=\tfrac12(E|Z|-w)\ \le\ \tfrac12\{\sqrt{v+w^2}-w\}.
$$

这里 $v=(243-1)c_3$，$c_3$ 是原双向聚类公式中扣去重复计算的交叉单元项。这个等式依赖本批单位与权重。未用带宽反推，未假设总体正态。城市界还扣掉了由城市内解析方差保证的同城不同日之间的变动，得到的是保守上界。[C109][C120][C121][C202]

| 固定第一臂与备选 | 逐窗改选精确余量 | 各颗逐日独选的上界均值 | 两列的上界占比 | 当天三颗共选的上界 | 同城三颗共选的上界 |
|---|---:|---:|---:|---:|---:|
| S 与 N6 | 16.318 | 6.299 | 38.60% | 3.966 | 0.338 [C43][C44][C202] |
| S 与 C | 14.891 | 6.433 | 43.20% | 4.756 | 0.432 [C43][C44][C202] |
| N6 与 C | 18.150 | 6.994 | 38.54% | 5.490 | 0.577 [C43][C44][C202] |

表中的城市指五个登记层，含未认证层。这里的百分比按上界均值除以逐窗金额均值。逐颗取比后再平均则为 39.26%、43.20%、39.90%。保留下来的说法是“**对已经实现的输赢，整天换一臂只能利用部分逐窗机会**”。例如 S 与 N6，即使各训练实例知道当天真值、各选一臂，只靠整天切换，也至少损失逐窗改选余量的 61.4%。不能据此推出这些窗口在决策前可以辨认，更不能给可学习价值分配日内份额。[C202]

### 本轮独立加强，让两边每天都选对 S 最不利的难度方案

这一问更贴近分配之争。先只保留难度排序，两臂都不准用原门。记 $R_j,G_j$ 为策略 $j$ 在当天用录制内和整批难度分配的收益，先按三颗等权。现在**对 S 每天选更差者，对 N6 每天选更好者**，两臂可作相反选择，允许看真值。对同一臂，当天三颗必须共用一种分配方案。由最小值、最大值恒等式 [C43][C120][C121][C242][C243]

$
\begin{aligned}
E[\min(R_S,G_S)-\max(R_N,G_N)]
&=\tfrac12 E[R_S+G_S-R_N-G_N-|R_S-G_S|-|R_N-G_N|]\\
&\ge \tfrac12\{\overline R_S-\overline R_N+\overline G_S-\overline G_N-r_S-r_N\}\\
&\ge 1.454\ {\rm mm}.
\end{aligned}
$

两个固定差分别约 6.053199、5.405482 mm。$r_S,r_N$ 是两个分配差的均方根，分别约 3.262560、5.287557 mm。实际计算保留全精度。不需要假设两臂独立。**这是对“是否只因难度门的跨日分配方式没挑对”的直接限制。** 逐天拼接即使破坏整批次数也准许，故限于仍保次数的子集时同样成立。这里约束的是已经得到的两种 W 输出，不包括未测的其他分配、更换动作生成器或逐窗选择。若允许每颗每天各自选，按同法只能给出 −1.147 mm，不能保证正差。此界不替代原登记配对带。[C232][C233][C242][C243]

### 把 N6 的原门放回可选项

让 N6 每天在自己的门与录制内难度门间二选一，可以看真值，但当天三颗共用一个选法。两个备选都保留每颗当天的干预次数。用登记的 N6 减录制内难度门得到 $w=3.866773$、$v=84.634202$。即使这样，最多只能给 N6 加 3.056256 mm，低于原差 3.794163 mm。**固定 S 至少还领先 0.737907 mm。** 这是样本内约束，不是留出总体的置信下限。若各颗分别选，平均上界达 5.583 mm，不能再下这个结论。[C43][C202][C207][C232][C233]

再给两条难度门一个更宽松的机会。每天事后在整批与录制内难度门之间挑表现好的一个，三颗共用选择，甚至允许拼接后不再满足整批次数。记原门对两个难度门的平均优势为 $a,b$，二者分配差别的均方根为 $r$。由逐日取最小值的恒等式和 $E|Z|\le r$，原门相对该择优规则的优势至少为 $(a+b-r)/2$。S 的下限为 +0.167 mm，N6 为 +1.090 mm。**即使允许事后按天决定用哪种难度分配，仍不足以复现相应原门的合并点值。** 这是对“只是两种配额分法没选好”的具体反驳。它不证明其他分配规则无效。[C43][C232][C233]

不能把前两段的二选一约束拼成三选一。保持原始 N6 相对两种 W 的合并日均值、方差和二者协方差相同，可以构造两批日值。把原门也加入当天可选项后，相对 N6 的择优增量分别为 2.697 和 4.746 mm，分居 W2 两侧。这个合成例仅检验这些矩能否决定答案，没有冒充与全部登记带、逐颗集合和菜单同时相容。[C206][C207]

## 五、OpenAI 外审提出了什么，哪些结论经得起复算

本轮用 [OpenAI 模型目录](https://developers.openai.com/api/docs/models) 所列旗舰 GPT-6.3 Astra，推理强度 max，输出上限 100,000 tokens。一次付费生成完成，输入 71,337 tokens，输出 85,252 tokens，其中推理 59,229。按请求体、受理号、终态和正文原字节复核，状态 completed，无截断。材料含不同意见、登记段落、汇总、实施函数和前轮反例。无密钥、真实标签和逐窗记录。外审是意见来源，未独立取得新样本。[C151][C152][C153][C154][C227][C228][C229][C230][C231][C240][C241]

[咨询材料](QUESTION.md) · [答复原文](ANSWER.md) · [用量回执](RECEIPT.json) · [独立复核程序](recheck.py) · [复算明细](RECHECK.txt)

我先按原件独立计算，再核外审。双方在两点上得到相同方向。保留原排序、换掉选窗仍有相对优势，保留选窗、改用均匀替换就反号。两臂各自的选窗帮助了自己，其中 N6 获益更多。以下分开说明新增证据和推论限制。[C202][C207][C230][C233]

### 甲　最值得写进正文的补充，原门与难度门要区分

外审用难度分层计数给出 08 原门的交集上界 2,824 窗。我逐格重算成立，再用已有**单独的速度边际表**把该上界压到 **2,408 窗**。另一路整批难度门，外审给出交集至少 2,954 窗，前文用去门资格表和匹配函数将其确定为 **3,015 窗**。前者约束两套原策略，后者是两套难度匹配策略。这是不同的观察对象。[C156][C158][C208][C230][C236][C238][C239][C241][C243]

| 08 的原门 | S 出手数 | N6 出手数 | S 减 N6 |
|---|---:|---:|---:|
| 静止 | 551 | 1,158 | −607 [C239][C241] |
| 低速 | 1,003 | 786 | +217 [C239][C241] |
| 行驶 | 1,546 | 1,071 | +475 [C239][C241] |
| 合计 | 3,100 | 3,015 | +85 [C41][C241] |

同一速度档内，不同决定的窗数至少等于两臂出手数之差的绝对值。相加得 $607+217+475=1,299$，占全部 4,817 窗的 **26.97%**。至少 692 窗仅 S 出手，至少 607 窗仅 N6 出手。相反，两个整批难度门恰好只差 85 窗。没有拼接格均值、没有把速度与难度在逐窗层面交叉、没有假设某个速度层的动作效果。**相近的总出手率可以掩盖很大的出手集合差异。** [C41][C156][C238][C239][C241][C242][C243]

同理，按难度与 L 分格，格内窗数为 $m$，两臂出手为 $a,b$，则交集在 $\max(0,a+b-m)$ 与 $\min(a,b)$ 之间。逐格加总给 06、07、08 的界分别为 [493,1349]、[959,2049]、[2034,2824]。另用实际原生误差与 L 的登记边际约束，各自为 [773,1169]、[1163,1991]、[2098,2520]。三种分组各自针对同一个总交集，取这些区间的交集给出 [773,1169]、[1163,1991]、[2098,2408]。这些是原始计数的必要条件，没有推断原权重的交集收益。[C158][C203][C230][C239][C240][C241]

### 乙　难度最高组中的局部反例

外审指出，在 P_diff 最高五分位，比较 L 最高档和最低档，三颗的 H 与 S 出手率都升，S 相对 C 的实际改善却都降。按第 11.13 节不另印 S−C 格表。我从本格已列的两项增量复算方向，06、07、08 的变化分别为 −3.37、−3.65、−8.85 mm。**这项三方向组合在五个难度档里分别仅有 0、0、1、0、3 颗满足。** 它是能驳倒简单单调直觉的局部例子，没有资格当作全局规律。最高档里 S 对 N6 的变化也并非三颗一致。[C156][C158][C202][C230][C240][C241]

进一步，若仅按 L 从高到低选同样多的窗，哪怕同档内任意作最有利排列，三颗仍至少漏掉 S 原出手中的 677、773、659 窗。按 L 从低到高则至少漏掉 541、841、563 窗。这排除了两条严格规模排序恰好生成 S 选窗的假说。没有排除它们的收益恰好相等，更没有排除规模与速度等特征组合。[C158][C230][C241]

### 丙　能从已存方差分量恢复哪些统计量

令 $T_r$ 为原门减录制内难度门，$T_g$ 为原门减整批难度门，$a=T_g-T_r$ 为分配差。对 $K=T_r-a$，由于同一批天、固定权重和线性中心化，对每个方差二次型 $c$ 有 $c(K)=2c(T_r)+2c(a)-c(T_g)$。我核过原代码的日层、车辆、日期及交叉项。对同一批日值，这里能恢复解析标准误，从边际区间本身则做不到。[C43][C109][C120][C121][C230][C240][C241]

| 新的读后线性对比 | 点值 | 解析日标准误 | 聚类标准误 |
|---|---:|---:|---:|
| S 的录制内优势减分配差 | +1.226 | 0.432 | 0.438 [C241] |
| N6 的录制内优势减分配差 | +4.133 | 0.710 | 0.697 [C241] |

外审套用原临界值得到 S 的聚类侧下端约 +0.050 mm，数字复现。**我不把它提升为通过检验。** 原学生化重抽日带不能恢复，这个假设又是读后提出。正文只说录制内匹配后仍有优势，分配差未定。[C121][C156][C230][C241]

### 丁　对五个登记层的加强成立，优先级低于日级直接比较

原五层按日数为 19、21、22、40、141，包含未认证层。对日差值 Z，记解析日标准误为 $s$，则层间日均值的方差至多为 $B_Z=242c_3-(18/19)243s^2$。这是从总方差扣除由层内样本方差必有的部分。令 $u(Z)=(\sqrt{B_Z+\mu_Z^2}-\mu_Z)/2$，则允许每颗、每层在 C、N6、M1 中事后选最优，最多比 N6 多 $u(N6-C)+u(N6-M1)$。这里的 M1 指登记中的具体修正。[C43][C109][C120][C121][C230][C241]

给 S 每颗固定选其两个 W 中较差的一种，三颗平均相对上述择优仍至少领先 0.474 mm。再允许逐层故意给 W-S 挑更差版本，保守下限还有 0.089 mm。若把择优占比限制到五层日数的实际子集和，对应下限约 0.479 和 0.095 mm。后者很薄，07 单颗甚至不能保证为正。不能外推到逐日或逐窗挑选，更不能泛化到所有输出修正。[C230][C240][C241]

另一个外审核算也成立。计入回退 C 后，逐窗三选一相对固定 S 的精确余量为 $E(Y)+h_N+p-E(X)$，其中 $p=E[(X_+-Y_+)_+]$，$h_N=E[(-Y)_+]$。对日均量，$\max(0,X,Y)\le(X+Y)/3+\sqrt{2(X^2+Y^2+(X-Y)^2)/9}$，再对根号用 Jensen。逐颗后平均，逐窗余量为 23.939 mm，逐日最优余量至多约 10.875 mm。两者约束已实现的择优空间，建议只留附录。[C43][C44][C61][C230][C241]

### 戊　对“需要什么信息”的理论处理

我采纳外审建议，用同配额的动作收益而非原生难度定义选窗目标。设各窗权重为 $\alpha_i$，去门后动作收益为 $Z_i$。在给定动作、资格和名额时，若可选集合只有次数约束，则最优规则按 $\alpha_i E[Z_i\mid I]$ 排序。录制内权重相同，整批未必。预知哪个窗口误差大，也可能完全不知在哪个窗口这次动作会有用。[C156][C208][C230]

若两个信息集嵌套、可行集合相同，记相应最优值与实际值之差为 $r$，那么实际优势 $V_F-V_P=(V_F^*-V_P^*)+r_P-r_F$。即使信息相同也可能因使用方法不同取得正差。例子很简单，等权两窗只可改一次，原生误差为 1、4，拟议动作的收益为 +1、−1，按完全准确的难度选恰好挑错。**登记对照回答特定规则换掉后会失去什么。要从它推出某类信息不可替代，还缺同信息最优策略的约束。** [C230]

如将来已有独立授权的开发分析，最有价值的单一补充仍是双方同时出手窗的 S 贡献 $Z=E[ABX]$，B 在这里指 N6 的实际出手。外审建议的 $z=E[(1-B)X]=E[X]-Z$ 与它等价，不是第二个待办。两臂都出手时的差对全体贡献为 $D_A-z$。前面得到的交集数量约束不能给它定号。继续关闭留出，三个 WOMD 首读都不为它加列。[C43][C44][C59][C168][C200][C230]

## 六、论文怎么写，什么结果会迫使我们改主句

我建议用三个问题组织正文。不以同一批数据上又推导出多少比例来衡量证据强度。[C156][C168][C200]

你撤回的三处解读也需保留条件。出手部分的 1.492 与完整差的 1.346–1.581 对应不同点值和零协方差情景，不能混用。小于 1.92 的另一条界依赖协方差和非负及原重抽概率假设。金额相关不能给赢家迁移下判决。非零差比例对真实抵消份额的约束，也不能直接套给分位带换算的宽度。[C47][C48][C168][C200]

**第一问，事后上界在量什么。** 给定决策信息、固定可行动作和相同时间权重，一次事前选择的期望 ADE 由各帧条件边际决定。先看整条未来再从菜单选最优，一般还受帧间依赖影响。逐帧条件中心对称使弃权最优，是充分条件，不是对真实数据的噪声份额估计。若 $d=J(N6)-J(S)$，两条固定策略之差由正负金额相减确定。允许按信息集 $I$ 再选一臂，优于最佳固定臂的量是 [C167][C168]

$$
G(I)=\tfrac12\left\{E|E(d\mid I)|-|Ed|\right\}.
$$

事后逐窗选择给它上界。登记的 S−A-S 与 S−W-S 考察现有规则的具体替代，不估计 $G(I)$，也不识别“最少需要几比特”。跨颗差值的金额协动不能替代对赢家复现的检验。[C156][C168]

**第二问，同信息输出修正之后还有多少增量。** 三格应连同原判读一起摆。AutoBot WOMD 的 +1.209 mm 是方向未定的点估计，Wayformer WOMD 的 +1.445 mm 有正向支持，两格原带上端均未到各自 Δ。AutoBot nuPlan 留出 +3.794 mm，两带均高于零且包含 Δ。三格没有给出跨架构效应相等、差异显著或一切一次修正的上限。[C43][C47][C49][C168][C200]

**第三问，换掉哪一步会损失收益。** 建议把下段作为 AutoBot 个案正文段落，按登记先后与证据强弱分层。[C43][C156][C202][C233]

> 在 AutoBot 的 nuPlan 留出中，固定原出手窗口，按模型排序挑选替换比对合法替换取均匀平均改善 7.076 mm。在各自相同干预次数下，两种策略自主选窗均优于预先指定的原生误差难度排序，S 和 N6 分别改善 1.989 和 3.600 mm。即使在每段录制内匹配出手率，两项优势仍为正。两种分配方案之间的差异方向未定。这些次要对照表明，动作排序和选窗都有可观测的作用，但没有单独识别对象身份相对于同窗输出修正的贡献。[C43][C156][C202]

放宽对象预算时继续分开写参照。留出上允许替换 2、3、5 个对象相对 N6 分别为 +3.437、+3.188、+2.671 mm，前两档达预定阳性。相对单换 S 分别为 −0.358、−0.606、−1.123 mm，日带及聚类带都跨零。不能将前两档的通过写成增加替换数有稳定额外收益，也不因后者未定改判前者。[C44][C139]

### 在另三格看到什么就改口

[读前判读表](READ_AHEAD.md) 在本轮新咨询返回前已单独保存。它记录既有预测及解释顺序，非新增确认性终点。三个模型共用 WOMD 的场景，检验新模型上的外推，有别于三个独立的新评估集。通过同一模型的全部口径后再谈跨架构。逐颗名单、原缺格、双基线、原带和反向结果先于事后计算。[C200][C235]

* 新增模型任一 W2 带的上端达到 Δ，就撤回“所有已测 WOMD 模型都能排除该量级”。下端为正、点值达到 Δ 是直接的实质点值正例。若整带在零下，则明确该格支持同信息修正更好。上端超过 Δ 且跨零只能说分辨率不足。[C170][C193][C194][C200]
* W4 是原主终点。结合 B−W3 检视校准参照，不靠两条边际区间相减给新差值判方向。W2 分解中各颗的正负部、出手贡献与弃权处可补空间若不一致，明确保留。没有同口径可用字段就不评分。真精度和按分位带宽换算的近似值分列，避免将正态等效量视为严格方差。[C59][C60][C61][C64][C65][C66][C187][C198][C200]
* 若 Wayformer nuPlan 复现同窗排序，W2 却未定，两者都报。若只有 N6 的门保持优势，就保留该基线的选窗结果，缩小 S 门主张。若登记消融连方向也未复现，限回 AutoBot。原三个 WOMD 表不能替代这次检验。[C157][C184][C185][C200]

### 在结果未知时押一个可能失败的模式

外审另建议两项具体外推。我把它们与较早的读前表分开记在这里。撰写时尚未接触三架构的正式新读数和 Wayformer 留出结果。它们只用已规定的汇总，作为本次讨论后的读前预测，不追认成最初登记，也不为它们新增输出。[C200][C230][C235]

* 逐个新 WOMD 架构预测 $W4>0$ 且 $0<W2<\Delta$。在共同支持上 $W1=W4+W2$，故 W1 正不另算一次命中。设强预测为三者都成立，任一有资格的合并点值落在区域外即失败。未定义者保留缺格，不能宣布全体复现。点值预测与原置信判读分开。[C170][C193][C200][C230]
* 对 Wayformer nuPlan，记 $R=S-(A\text{-}S)$，$T^S_k=S-W_{S,k}$，$T^N_k=N6-W_{N,k}$。预测对整批和录制内均有 $0<T^S_k<W2<R$ 且 $T^S_k<T^N_k$。若 $T^S_k\ge W2$，该种难度门下不再保持对原 N6 的正点差。若 $R\le W2$，均匀替换相对 N6 的点差非负。若 $T^S_k\ge T^N_k$，两边恢复原门缩小差距的模式失败。按项逐个报告，不把一条原带挪给这些新差值。[C157][C185][C200][C230]

不再为这些聚合量继续安排下一轮外审。若只有一个可推进的工作块，优先落实新架构的正式读取。[C200][C265]

## 七、优先取得三个新增模型的正式结果

[一页推进建议](PRIORITIES_r2.md) 供负责人和科研（10）使用。我已就实际工程阻塞向科研（10）反馈，并核对它回传的接续与收表文件。以下是有时间戳的凭据，我没有重新登陆服务器，更没有发起实验、批准读数或新增定时任务。[C247][C248][C254][C255][C222][C223][C265]

**DenseTNT 最接近第三个架构的正式读数。** 台北时间 12 月 21 日 00:07:23，241 的 K6 a03 已有 39/107 个组标记，原进程运行中，尚无终态。12 月 20 日 15:51、22:37、23:22 依次为 15、35、37。按较长区间每标记约 1,239 秒、最近四个约 1,351 秒线性推算，分别到 12 月 21 日 23:32 和 22 日 01:39。它们只估最后标记，不含完整验收，也不构成置信区间。[C211][C140][C183][C244][C245][C246]

若正控实收过关、现场能接、专用权限已落实，T1 训练代理另需 12–16 小时。**顺利情景是台北时间 12 月 22 日下午至晚间争取正式表，验收、交接、扫描、评分或资源等任何一项延后，都可能到 23 日或更晚**。T1 申请的 48 小时是时限，不能当作完成保证。原 K6 与正式读取主要走 CPU，空闲 GPU 不能直接换算成提前量。[C59][C183][C195][C244][C246]

我赞成提前审定 r4 的不变量。仍然要把“通过后允许按原方案做”与“正控已经符合合同”分开。第 6 项明确 K6 不覆盖的真值安慰剂和全预算训练在 T1 同次完成，不能先做一次真值试跑。第 9 行仍写送审前补证，原批也保留 T1 另批。若负责人改为条件授权，应同次覆盖谁核实触发条件、仅这次三颗私表及真值、进程 32 GiB，收尾后只核事实。PC 只需承担获准的初始加密交接，随后由 241 自主完成。**本报告未替负责人批准。** [C59][C170][C195][C196][C197][C199][C226][C265]

**MTR 的新证据改变了排程，也缩小了数值分歧的解释范围。** 241 训练校正 6/6 验收完成。139 的 07B 已保全，原 C 退出 1、末态未知、首补验失败及选例回传退出 120 全部保留。06、07 超 1 mm 分别 1,615、1,442 个动作。C 用于单行敏感性对照，现令仍要求该臂无标签验收，不能用 F 通过替代。[C139][C171][C172][C174][C176][C178][C188]

我要更正“必须等 08 交还”的判断。初算把 08 的 24,576 MiB 检查线当作全程不可分的占用，再加 07 的 12,288 MiB，因此看成冲突。原票写 shared，负责人已准定位与无标签生产并行，要求 08 优先。新接线把 C 当前驻留 6,444 MiB 与给它保留的增量 5,844 MiB 分开算，另留 07 的 12,288 MiB。采样空余 25,656 MiB，扣两项新负担后余 7,524 MiB。08 末检的 24,576 MiB 要求保留，完算时仍须实际检查。原始窗口和科学字节不因调度改变。[C171][C172][C173][C212][C213][C214][C215][C247][C248][C249][C250][C251][C259][C260][C264]

**已发生的事。** 本机台北时间 12 月 21 日 00:05:29 已见 07 提交，00:07:10 收到 CLOSED、退出 0、无新 HOLD、science=false。主机 08 C 的前后观察为 731 → 751 窗，438,340 → 447,892 动作，同一个启动身份。它确实在 08 尚未交还时完成了 07 定位。先前的“必须等空卡”和“仍在等 08 才能定位”均不应留在执行建议中。仍未证明共卡完全无吞吐影响。[C249][C250][C252][C253][C254][C255][C256][C257][C264]

| 实例 | 选例角色 | 首个有效分岔层，原编号 | 原批对单行最大坐标差 | 固定该层的原批候选后 |
|---|---|---|---:|---:|
| 06 | 全同号最大、触达首选、触达六路但不触达首选 | 1 / 1 / 1 | 538.647 / 25.188 / 353.660 mm | 0.041 / 0.042 / 0.061 mm [C171][C261][C262][C264] |
| 07 | 同一顺序 | 3 / 1 / 2 | 237.511 / 24.401 / 216.434 mm | 0.022 / 0.065 / 0.060 mm [C171][C254][C258][C264] |

两机仪器代码摘要相同。代码先核原批和单行各自复现存量轨迹、分数、首选与保留项，再在单行计算中把首次分岔的动态地图候选索引换成原批该层索引，核之前记录没有变化。六例的最早被记录连续差均在 poly，未报告近邻变化。**小的连续差经离散候选边界放大，是这六例得到干预支持的解释。** 它没定位所有连续差的最初数值根因，也不能把六个特意选的极端例子当作随机样本。它不证明未选例、所有模式、正式收益或历史环境等价。原顺序、失败和科学锁不改，不必重做已完成的选例。[C171][C174][C248][C254][C258][C261][C262][C264]

**08 当前时间估计。** 08 F 的 5,858 窗已产读。C 从 139 机钟 12 月 20 日 15:53:14 首次观察到 21 日 00:03:32，累计约 15.22 动作/秒，按动作已完成 14.22%。若维持平均速度，按动作或窗数直推分别到 23 日 01:22 或 07:38 左右。按同机钟算，有约数分钟的时差，未计回读、定位和科学验收。不能把两次短采样之间的加速延伸到整段，更不能据此预告正式出数日期。[C139][C173][C177][C250][C256][C263][C264]

**NDPNet 有机会先于 MTR，也可能更慢。** 无噪声 T1 不以 V 通过为条件。独立问题是三颗实际生产进程对应的构建和精度没有得到证实，原环境令仍约束发前判断。原核查已结束。科研（10）新增的 k31 与 paper29 同次汇总已用合成数据贯通，含 0–3 颗和保留主表路径。它未解决历史缺证、未实收该模型最终读者的 K6，也未获真值授权。优先把现有证据能支持的最小可用范围、科学风险和替代成本交负责人一次裁定。全量严格重建曾估 414.68–547.44 卡时，不能以此代替最小代价，更不应默认重建。现在没法断言 MTR 一定最慢。[C170][C179][C180][C181][C182][C222][C223][C224][C225]

**Wayformer nuPlan 是第三问最直接的跨架构机会。** 已核冻结计划与修订对应的条文，明列两臂整批和录制内对照、分配差、A-S 与 P_diff × L，并按本模型开发集确定 L 切点。241 的三颗开发盲拟合后来都已收货并锁定，不能算留出数。r5 所述另一路 MIG 实例和第 13 项构建权限不能凭拟合收货推定解决，第 13 项也不等于留出评估授权。沿原许可并行准备，不为机制解释提前开留出。[C17][C139][C157][C184][C185][C186][C200]

## 核验材料与边界

* [实测汇总的复算程序](audit.py) 和 [逐项复算](MEASURES.txt) 保留登记清单核对、直接对比、完整点值及时间样本。最新调度估计以 [更新的四个时点](TIMING.txt) 为准。[C189][C201][C202][C245][C246]
* [交互与反例](INTERACTIONS.txt) · [匹配前缀](PREFIX.txt) · [分配差与逐日对抗选择](DAILY.txt) · [外审复核及交集界](RECHECK.txt)。均为对已放行聚合量的计算或明确标注的数学构造，无新增真值访问。[C206][C207][C232][C233][C237][C238][C240][C241][C242][C243]
* [MTR 已有诊断复算](MTR.txt) 核的是聚合回执、时钟和仪器逻辑。首次本机核对曾误把复测身份行当作含 PID，改为核原票的启动标识和两项进程起始刻度，再与初始记录核 PID，未重新请求实验。[C177][C250][C256][C263][C264]
* 我对外审按关键命题、公式、数值与反例抽核，没有逐句背书。分析只覆盖给出的策略集合与已核实支持。未改动正式分析代码、登记与原账户，也未新增实验权限。[C35][C230][C265]

```claims
C17 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C41 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\action_rates.json | 6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001
C42 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d
C43 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C44 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | d1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf
C47 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C48 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\POST_READ_STDOUT.txt | 14a61ec5a52b27ed37c345ec1227124e457b5e4a8420736d2f3b554fcafba5b6
C49 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C50 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C59 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\gain20.py | 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a
C64 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
C65 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C66 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\tables29.py | 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827
C109 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C120 | sha | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C121 | sha | T5\cl965_heldout7b_apply_entry\exec2\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C122 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C139 | sha | T5\cl1330_keyan10\REPORT_CL1330_r5.md | 70701c301a9fe94ac3a9972fcf486f6ba1c0fb281db979ed7174850e7734062c
C140 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10282_10.4.42.241\stdout.txt | f0d2b4d8d02af31ca90a3f3dc5f7281c78a9ec8fabc7237382d1259992016100
C151 | sha | T5\cl_mainline_registered_controls_20261220\BRIEF.md | 5fb4530e128394c82cd0f740441f62129481473217f5bb49ab6b04d73756b0dc
C152 | sha | T5\cl_mainline_registered_controls_20261220\pack.py | a8165372f8379a6ac2ee2de937cb1fe5f1a9715a3f1690853099c105706141f0
C153 | sha | T5\cl_mainline_registered_controls_20261220\QUESTION.md | 1f8043dfe2ee1e456d1dfbd29ce5658f51fa18b3a7948f060663266ffc0cbf37
C154 | sha | T5\cl_mainline_registered_controls_20261220\request.json | 77f0384813132a9e65f011f4784820654800a34ae3984ccba819772ff5a51896
C156 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C157 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C158 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
C159 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\matching_rates.json | f5a5e0d69176493afefb77605ca382aa04be7bdada43d9800a302fbaff4f1b90
C162 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o10.json | 4a5aa89dd57884e80855490ccc2da6884ce64fc5088c31240bf7998173f6f703
C166 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C167 | sha | T5\cl_mainline_reproducibility_20261220\QUESTION.md | bc930c5edc939c22f826c1fd943030055566153761340eccc7bb94a6c170eb8f
C168 | sha | T5\cl_mainline_reproducibility_20261220\REPORT.md | 954257010812b39fd224df86e3603dd24671e7ca2e129685481b07afae0a452b
C169 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_entry.py | a7ada609a47539c7a81753bad55889052fc9669e280a27dad9a9e3542e33fbf3
C170 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C171 | sha | T5\cl1330_keyan10\mt\DECISION_07B.md | bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb
C172 | sha | T5\cl1330_keyan10\mt\OWNER08P_r2.txt | aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2
C173 | sha | T5\cl1330_keyan10\mt\PRIORITY139_08.md | 97a432d6400ae97eac15bdc4f3b665ba9a799afbc435e0ed84465570362fd39b
C174 | sha | T5\cl1330_keyan10\mt\DIAG07_HANDOFF.md | aab43cfd8174cdce744d1af29c082d550d7867550f8cc99bfc9126174694bf38
C176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C177 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\startC08.out | 4191993c4da7e45c15cb4e992e4ea1c833375bc75a0fb2c169e9602776225551
C178 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C179 | sha | T5\cl1305_keyan10_mainlines\readers\READERS_CL1305.md | efd21584f2486bd22c4c6aff6fa27d1e546122b4eff1a5f69c172a73ab23d504
C180 | sha | T5\cl1303_keyan10_mainlines\womd\NDP.tsv | 42e919dca085732ec1273ab76e5d40a5150ca54a36a7c4e60574ea0c24af99e0
C181 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C182 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C183 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10285_10.4.42.241\stdout.txt | dcd9320bddfa7ffda7865a02776c80818bf6635db7fc5b2f521fca02b8742bd0
C184 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C185 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C186 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C187 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\executed29.py | c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278
C188 | sha | T5\cl1330_keyan10\mt\CLOSED_241_MT_CL1308_a02.md | c47448c2ca4428649eae307738f921503b080d92d7d7f5f1e115765a536da4b4
C189 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5
C192 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\coverage.json | 567f97c7d5684a67641f10dd1e33fef2710260a2bd44f4cd1f9debf60c651b3e
C193 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C194 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C195 | sha | T5\cl1329_keyan11\OWNER_RULING_K6_A03_20261219.txt | c0881f690d2e2fe5b96ec958ee51f45275b9268505e10339426a84782632a68a
C196 | sha | T5\cl1330_keyan10\records\layout.txt | c99ed4ca7d7dc557fe831fe467a2352027a5ece5bf435c25043368baeec63ff1
C197 | sha | T5\cl1330_keyan10\records\audit30.txt | 641f90038c5c027f2f23f2a9105c6faa5a1f63ddf83ffab9a3dd8d8b75c8b3be
C198 | sha | T5\cl1329_keyan11\da29\r2\mtr_sink29_r2.py | db8c0dec10316fbf8bfc60a21bac12ca4de002a743bc5482c889efc04212b6be
C199 | sha | T5\cl1330_keyan10\records\fields30.txt | add58b7d9b021df0d1ebd913374e54aadfd679eb13640b629687b3b3c50e8e75
C200 | sha | T5\cl_mainline_registered_controls_20261220\READ_AHEAD.md | e6978fb701347e6564ccaaf95660a33251f3d02e93f4f0d73948c0a0816b03fd
C201 | sha | T5\cl_mainline_registered_controls_20261220\audit.py | 504c87bba2384e738f918e8fcc554ed1f63025ad8a4f66948ea6abeb37e736de
C202 | sha | T5\cl_mainline_registered_controls_20261220\MEASURES.txt | 75ac486466204a67628adb6871ec818fe727600d4b7c275b7e85e15f4dcf6337
C203 | sha | T5\cl_mainline_registered_controls_20261220\CELLS.tsv | a15be661b8e552d29cee8a1b2e8b65f5882ab506802f71650223a338e047c651
C204 | sha | T5\cl_mainline_registered_controls_20261220\figure.py | 5780f0029270777804fe9e06a3e1ae0b1a17efd44e1e4631ba6fb07cc5bfa8da
C205 | sha | T5\cl_mainline_registered_controls_20261220\cells.png | 1b95526a8f9d0799586a0402cda626f58d6c3f0fe3ada5db1dd8f8bc38641138
C206 | sha | T5\cl_mainline_registered_controls_20261220\interactions.py | 077ce77f436827933602aecacc4808eca2f2aced46455573e1754b5f1c1ab51e
C207 | sha | T5\cl_mainline_registered_controls_20261220\INTERACTIONS.txt | 1761ebc54f0eb540abf778d75749f00b2b9e3e22416c44b9e8da67e3608c8edc
C208 | sha | T5\cl965_heldout7b_apply_entry\exec\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C209 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
C211 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10203_10.4.42.241\stdout.txt | 50383593da99c7b7a7543e64051817f5df651e3115394e07ab105e1748557f7b
C212 | sha | T5\cl1330_keyan10\mt\decision08p\resource.json | 27257236365373bd58a5631eafe9a40346ba007d6522f88d341a067ede8bd62d
C213 | sha | T5\cl1330_keyan10\mt\shared08p.py | 4d27801f54fb088a0ef39e3a77a96076594b0336b4874ccb2f1970bd6ed970d0
C214 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\startnow08.out | 305cd70b44d5495ca4c131867343c47ed91b9f57bbc61b10734ef34c83f44d9d
C215 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\control.py | 2d40db552e072c715c0cb128b16aae1c28272be6b4ea8e7948310f39c640fdbb
C222 | sha | T5\cl1330_keyan10\ndp\receive30.py | 7965694977e1efcec6f67f980d20be2c77e15e90024a28acbe46651018a70e9b
C223 | sha | T5\cl1330_keyan10\records\ndp_join30.txt | ddb040eabb8927d8fee32b1c1ea62d3e863e54ec4e3ca48d2efa66708322bcdd
C224 | sha | T5\cl1279_ndpnet_version\REPORT_CL1279_NDPNET_VERSION.md | d7bf1884e0455774582138915d1bcb10577cfbd86f9758005ddb1f8d216682b1
C225 | sha | T5\cl1290_ndpnet_rebuild_estimate\ESTIMATE_CL1290_NDPNET.md | 1379dc37d1e1f550c4f785e4de33f0ef2773fd34b6b99c78ba5b4ec7ab4b57bd
C226 | sha | T5\cl1330_keyan10\records\join01.txt | 73fbe8fd68da4b2c44627555dd9d1902a04f8324d1f1cd7e5df9ca5295bdbf96
C227 | sha | T5\cl_mainline_registered_controls_20261220\SENT.json | 18b3bd6660e756c7e9f395fb0b545ade5b7e91463841f7c87b9a8e655f620d61
C228 | sha | T5\cl_mainline_registered_controls_20261220\ACK.json | 2fb6f911ef6548efef5d73d92acdbba29e250ec39ab1f5d608606162843937a2
C229 | sha | T5\cl_mainline_registered_controls_20261220\CLAIMS_SCOPE.txt | e3fba7a77a106e43d1d75869b89e6aa78e657648da0df8867c8c94815c4094e2
C230 | sha | T5\cl_mainline_registered_controls_20261220\ANSWER.md | 413c60a47fbd2d8563521ac7260e44a152ffd2d26a68bce073afe5890450cc25
C231 | sha | T5\cl_mainline_registered_controls_20261220\RECEIPT.json | 2e2bb745740a4d0cb135c2851aa88d0199b6dfc83624f58ac3aa9f6eb409a408
C232 | sha | T5\cl_mainline_registered_controls_20261220\schedules.py | b6442bf24df4fd6c91112c0d1e9a5919d1059ab406091d3eba8bc3742234ca12
C233 | sha | T5\cl_mainline_registered_controls_20261220\SCHEDULES.txt | 8cb687211ee140720a211e52dc79b8043ae84425b7847af81994cb5a1b2e7739
C235 | sha | T5\cl_mainline_registered_controls_20261220\CLAIMS_READ_AHEAD.txt | 5fcd4c9ef5c1de209a1c6dcd5b0a925eb1f1b98b8ccd6c569ea6373ed9aa7f29
C236 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o16.json | a7bffafeccdc87513ac49803df41f4b9c2d5193cebc66818c701df7e28a0a105
C237 | sha | T5\cl_mainline_registered_controls_20261220\prefix.py | 1aae58d6620e679ab33925a95d6d58fa80268933364f0f45497e53736fccdf59
C238 | sha | T5\cl_mainline_registered_controls_20261220\PREFIX.txt | df9e66201d2b7fda7ee12a604c4f45afc180add6dc61adbee6174bccd1be35bb
C239 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\speed.json | 2b7af28e662b820e9ad306f79267e8b61072d8b9c60a36084a65a86c5aaba10f
C240 | sha | T5\cl_mainline_registered_controls_20261220\recheck.py | 897f32691817436540f2a72c5fe3bdb67fe5e46afd5205e633a76b6b2f30a848
C241 | sha | T5\cl_mainline_registered_controls_20261220\RECHECK.txt | 8148b0ee9bece004726793bcc018e557b3883356b2112dbcf3085f7a8b481ad8
C242 | sha | T5\cl_mainline_registered_controls_20261220\daily.py | 8ccaaf0ce9cade79042bab6e0f32bb4d7f84da5448aac449fb9fd32e896f1d85
C243 | sha | T5\cl_mainline_registered_controls_20261220\DAILY.txt | 1c88c893a9ca1cee83c2744983268c52878121c38479eec55b4d8076afe41171
C244 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10286_10.4.42.241\stdout.txt | c1f1dde89b2d8380f0b9c643fa791eebc5ca22d6850f6d9500c43f3fd0d3c045
C245 | sha | T5\cl_mainline_registered_controls_20261220\timing.py | 019c1c96263be5095118782056097f924c694bb676122231c3056461210a39ad
C246 | sha | T5\cl_mainline_registered_controls_20261220\TIMING.txt | a5c6fc76ef622e3dd9ac067eb2bfac064d5a2b1c591677bdb8bcada2b86dc52e
C247 | sha | T5\cl1330_keyan10\mt\slot_trace07_139c.py | a1643d8cd67d2eb02c01edf4193e8b261e10dbdbb4c886df8a9301c548c5b09f
C248 | sha | T5\cl1330_keyan10\mt\review_trace139r2.json | cc338a94281408a4e6822856c15acdfeac742133b10953888ff800c8c81e7d3b
C249 | sha | T5\cl1330_keyan10\mt\slot_trace07_139c.json | 802c11c417f002813019614705bcb1eb35a4f0f487d6832af08d023472790131
C250 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_joint.out | 4e1317db361ede3bcc0a00908f2284fb99d6473b1d48db21f42afb49f6e0b232
C251 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_joint.status | 14747aa62d853993348dc96b5ebcba2051108e9d966ff0dffc07e0b343ecc193
C252 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_issue.out | fd0111bd6f52042bd584d53d8d8a9bf4f32b6e931095f92888d981e7e1292393
C253 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_issue.status | dc5bb90ca4fc1810cac79614462a60ebaf83421e0813be70a7c1aed93441fd0a
C254 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_collect04.out | 5b5b0ec35b16206ae44f7e1eabbbd35326b4f4e718dec4d3e2ded1ee0bd75d39
C255 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_collect04.status | 92844da370b2fe5bd699af0135e1d405b91e3f9e90b76cfba6dc4b6189836599
C256 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_after.out | a6ded1b82e4179d21119fd6889c8120d7029645766d45e89c8bbc5c4ce804185
C257 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_after.status | 34d98a51e67bd6800c68b8912f596e009a747ce53b86876aab74492ef57ce7ba
C258 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\trace139r2\instrument.py | e7abb1d342f19900c65d67f72472dfa1b7d76fd23202a8331ebd88d4e219b4fc
C259 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\trace139r2\sharing139.py | f0b8e6d9853e962eeb2cb4d33077b84c1215424af83da2a13b835a42c1cf0a68
C260 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\trace139r2\outer30.py | 2faabba2faef0a18d5ba66dd02e1ffe608b69d8b996fcfa5de447729bb20a8dc
C261 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10235_10.4.42.241\stdout.txt | 19cb222c179cd55baba9628d054dd04a8bb5ebcabced8b76ffd9bf970fe108b6
C262 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\trace241r6\instrument.py | e7abb1d342f19900c65d67f72472dfa1b7d76fd23202a8331ebd88d4e219b4fc
C263 | sha | T5\cl_mainline_registered_controls_20261220\check_mtr.py | 2c3f088e18fbe6220e5a9c18378a61565b4dd2839042b265ed838ddcf41913c9
C264 | sha | T5\cl_mainline_registered_controls_20261220\MTR.txt | 1e3f17e58f038b72057755846e48227676a09641163d392b10e8ba1dba552b24
C265 | sha | T5\cl_mainline_registered_controls_20261220\PRIORITIES_r2.md | e92d4fe713c2e51d6bb552e090b6362154963eddc1f75146db6cafae0713e3eb
```
