# 先核清能否排除整族，再解释换对象的作用

## 补充 03 第九版独立审阅与 MTR 读法更正

Tier 1 - 只供负责人内部审议。若把搜索到的下端当成全族下界，论文的胜负句可能翻转。下文给出可直接替换的文字，签署和读数另由负责人裁定。〔[N01]〕
Action: none

**建议保留三张表，改完下端判法再签。** 三笔记账、按折再调一笔、两种模仿距离、压缩菜单问题均可保留。第九版第 41–44 行用正态近似挑一套权重，再报它的重抽分位数。即使近似目标已经全局最优，仍会选错正式分位数的最坏对手。下文的同一批合成数据在两种权重下，一条下端正，另一条负。性质 27 的检查可以全过。〔[C01] 32–60、116、145，[C26][C27][N02]〕

### 1　先把上轮例子讲准确

我收回拿旧混合权重的负号说明稳定翻号。沿原来 2,000 抽号，名单最低与固定混合为 +0.000633、−0.000633 毫米。独立用同一套新抽号，汇集 600,000 次后才取一次分位，原名单选中者、混合、公式选中者依次为 +0.000962、+0.001004、+0.000862 毫米。原负号随抽号消失。这次固定三个见证，不声称找到了连续整族的精确最小值。随件程序另用八组各 50,000 抽的分位数均值，和合起来一次取分位略有差别。〔[C02] 22，[C03] 35–53，[C04] 6–9，[C14][C15][C24][C25]〕

随件 30011 号格的 +0.0180 和 −0.0066 也复现了。但两者都是均值减 1.96 倍标准误。随件第 73–76 行用 13 个起点，名单列包括重调均值解、底及 60 套重调解。它没有用第九版的 43 个起点出最终的 2,000 抽配对下端。该格六帧、一个模拟拟合，不能当作三颗三十帧的计算计时依据。〔[C03] 16、66–86，[C04] 19–23，[C21] 100–124，[C25][C32][C33]〕

我保留原 60 套名单，按稿件再作 43 起点搜索，并固定所得权重查看三组各 2,000 抽的实际分位。抽号 30011 时，名单最低 +0.01205，公式挑出的对手 −0.01962，确实找到名单漏掉的对手。同样权重换抽号 20261227，起点中已有 −0.09495，公式挑中者却只到 −0.08471。故按实际分位检查性质 27 有时连“低于所有起点”都不满足。后者是抽号敏感性检查，决定性反例见下一节。〔[C32][C33]〕

### 2　精确反例。全局最小化搜索公式，仍然会错

**判据。** 固定补充 02 的折外输出。令 $a_i(w)$ 为第 i 个场景中对手减 V 的误差，正号有利于 V。$q(w)$ 为配对重抽均值的 2.5% 分位数。要排除整族，目标是 $L=\inf_{w\in K_1}q(w)$。第九版搜索的是 $f(w)=\bar a(w)-1.96\,\mathrm{sd}_n(a(w))/\sqrt n$。任意搜索所得 $\hat w$ 都只给 $L\le q(\hat w)$。这个方向足以找反例，不能据它判整族全过。〔[C01] 41–44、79、116，[C03] 16–27，[N02]〕

**构造。** 一场景一窗，3,247 窗中有 8 个稀有窗，其余是普通窗。取一个速度块，三颗同值。只需一列有符号直接修正，另两列取零。前十五帧只有直接修正，后十五帧只有 S。下表给出每半段折算到三十帧 ADE 后的长度，逐帧长度均为表值的两倍，沿同一坐标轴。校准残差按目标减校准定义。两类型可由输入区分，预测不依赖抽号。只在给定输出列这一层检验算法，不推断实际模型输入的分布。〔[C06][C07] 37–52，[C26][C27][N02]〕

| 类型 | 前半段目标 | 前半段直接列 | 后半段目标和 S |
|---|---:|---:|---:|
| 普通 | 0 | 1.375 | 0.0125 |
| 稀有 | 323.325 | 323.325 | 0.0115 |

五折大小 650、650、649、649、649，稀有窗数 2、2、2、1、1。每个训练子集上，直接列在零点向右的损失斜率至少 0.50，向左也会变差。原始 ADE 的底和 V 的直接部分均精确取零，V 另取 S 的权重 1，训练收益超过继承容差。于是加到对手里的两列不扩大此例的直接空间。〔[C07] 47–51，[C26][C27]〕

抽中稀有窗的次数为 $K\sim\mathrm{Binomial}(3247,8/3247)$。在 $0\le w\le1$，一抽的平均差直接化成下式，单位毫米。〔[C26][C27][N02]〕

$$a_K(w)=0.0125-\frac{0.001K}{3247}+0.1(13.75-K)\,w.$$

公式 f 相当于把 K 换成 $8+1.96\sqrt{8(1-8/3247)}=13.536884$。斜率为 +0.021312，故选 0。真实分位数用 K 的 97.5% 分位。$P(K\le13)=0.966002,\ P(K\le14)=0.982868$，故取 14，斜率为 −0.025，反而选 1。区间以外两类损失各自随远离区间而上升。公式用到的有效次数介于 2.463116 和 13.536884 之间，权重均非负，连截断都没有触发，区间外亦不可能更低。〔[C26][C27][N02]〕

| 合成直接系数 | 差的均值 | 搜索公式 f | 精确配对下端 |
|---|---:|---:|---:|
| 0 | +0.012498 | +0.012496 | +0.012496 |
| 1 | +0.587498 | +0.033807 | −0.012504 |

即使抽号无限多，两个符号仍相反。原始 ADE 的加权最优只由有效次数是否超过 13.75 决定。公式更新从任何起点都走到 0。若前 80 抽均未到 14，重调起点也全是 0，其概率约 6.28%。按 1 到 200 顺序查找，种子 12 给出实例。前 40、80 抽最高均为 13，2,000 抽的两个下端和精确分位一致。单调、不高于起点、加倍无变化，全不能证成整族下端。这是可复查的反例，6.28% 不是实际模型的误报率。〔[C01] 145，[C26][C27][N02]〕

[Duchi、Glynn 与 Namkoong 原文第 12 页](https://arxiv.org/pdf/1610.03425#page=12)讨论分布权重约束下的最优值区间，明确提示下端通常非凸，并给出依赖条件的渐近办法。其式 (4b) 与本稿固定 2,000 抽的分位数目标不同。即使重加权内层能精确求解，也没有导出两个目标的有限样本等价。〔[C01] 79，[N03]〕

### 3　改动最少的判法

**不增加求解预算。** 把第 41–45、116–117、145 行的“整族最低下端”改成“搜索到的固定对手的配对下端”。任一见证不高于零，可以直接说整族正下端条件未满足。搜到的都为正，只报本批最优差额及该搜索结果，删去排除全族的重抽句。保留性质 24 对本批点值的证书。甲与三笔记账均不受影响。〔[C01] 35–45、116–122、131、142–145，[N02]〕

**如果必须判整族。** 在同一组已定抽号上，令 $a_j(w)$ 为第 j 抽的差，$\ell_j$ 是该抽对手最优误差的可行对偶下界减该抽 V 的误差。对任意非空已查权重集 $\mathcal W$，逐抽单调性直接给出以下夹逼。〔[C01] 142，[N02]〕

$$Q_{.025}(\ell_j)\ \le\ Q_{.025}(\inf_w a_j(w))\ \le\ \inf_w Q_{.025}(a_j(w))\ \le\ \min_{w\in\mathcal W}Q_{.025}(a_j(w)).$$

左端正，才有全族证书。右端不正，有一套固定权重已使条件不成立。其余记未定。逐抽下界必须随抽号重新满足性质 24 的约束，直接代入一次优化得到的误差会给出相反方向的界。可先检查固定见证，遇到不正便省去后续求证。若沿用线性插值分位数，2,000 抽中至少 1,951 抽已有严格正的有效下界就足够判正。未求解的抽次用保守下界，不能删掉。此法只证固定抽号的符号，不把逐抽重调当作部署对手，也不宣称重训后的覆盖率。计算量需要另估。〔[C01] 131、142、155，[N02]〕

### 4　这条链能再往前走一步

把三颗、场景和帧按同一权重平均的长度写为 $\|\,\cdot\,\|$。$u$ 是校准残差，$K$ 是一族直接位移，$b$ 是底，$v=x_V+tS$ 是实际加权后的组合。写 $d_K(u)=\min_{x\in K}\|u-x\|$，$R=d_K(u)-\|u-v\|$，$M=d_K(v)$。签过的补充 02 在每个颗、折、速度块固定 t 和直接部分。故逐块核清实际执行列后，$b,x_V\in K_1\subseteq K_5$。$B_5\le B_1\le B$ 比的是同一颗同一速度组内合并五折的误差，不要求共用解在每个折单独胜过底。〔[C01] 35–40、146，[C05] 60–70，[C07] 37–52，[N02]〕

**瞄准量的严格版本。** 用性质 24 的对偶向量 z，各帧长度不超过 1，与全部自由列正交，与非负列的内积不大于 0。精确最优时它还满足 $\langle z,u\rangle=d_K(u)$。由于 K 是凸锥，互补性给出 $\langle z,x^*\rangle=0$。于是 $G=\langle z,v\rangle=\langle z,v-x^*\rangle$。由范数界及极锥条件，$R\le G\le M$。零残差帧的方向必须联合满足上述条件。底只允许不动时回到冻结的投影界，二次余项用原始非零残差长度，零残差按两倍位移处理。〔[C01] 51–54、66–74、142，[C12] 27–38，[N02]〕

**比“上限很松”更有用的结果。** 固定这些预测列、动作和权重，在不知道评价目标的情况下，M 是最紧的一致上界。对任何 u，三角不等式给 $d_K(u)\le\|u-v\|+d_K(v)$。取 $u=v$ 即取等。故有下式。〔[C01] 49–52，[N02]〕

$$\sup_{u}\{d_K(u)-\|u-v\|\}=d_K(v)=M.$$

这个等式对任意固定预测器的任意给定动作表都成立。它说明可如何排除过大的增益，也说明为什么只看轨迹不可再把该界普遍收紧。这里允许目标向量任意变化，输出列不随目标重学。若限定物理可达未来，仍有上界，取等未必可能。固定 V 以后算距离不再调用评价目标，但 V 的折外系数来自其他折的拟合，不能把该结论改写为整道计算无需训练标签或已经获得读取许可。〔[C01] 49–53、154，[C07] 47–52，[N02]〕

**落到实现。** 性质 24 已有可行对偶与原始目标上下界，可直接复用。取任一可行 z，$\hat x\in K$，令 $\delta=\|u-\hat x\|-\langle z,u\rangle$。对偶可行与原始可行给出如下关系。〔[C01] 142、147、149，[N02]〕

$$R=\langle z,v\rangle + [d_K(u)-\langle z,u\rangle]-[\|u-v\|-\langle z,u-v\rangle].$$
$$0\le d_K(u)-\langle z,u\rangle\le\delta,\qquad R\le\min\{M,\langle z,v\rangle+\delta\},\qquad\langle z,v\rangle\le M.$$

建议用这个 z 出瞄准量，另报求解缺口。若保留平滑解的投影，明确标为近似，不能只凭误差容差写成精确链。随件代码用 $e/\sqrt{\|e\|_2^2+\epsilon^2}$。举一帧 $K=\{0\},u=v=(0.001,0)$ 毫米，$\epsilon=0.001$，真实 R 与 M 都是 0.001，平滑 G 仅 0.000707。它会通过 0.002 的数值容差。再如四个一维残差为 0、0、0、1，动作都为 0.25，零处方向取零得到正投影，实际右侧收益斜率却是 −0.125。投影上界不能复活为方向检验。〔[C01] 53、147、149，[C03] 61–62、75，[C26][C27][N02]〕

**怎样解释“模仿不出”。** 按折的 $K_5$ 各块是线性空间。块 j 的直接部分可以平移消去，故 $M_5(v)=\sum_j p_j |t_j|\,d_{K_{5j}}(S_j)$。这里 $p_j$ 是该块的原始平均权重。可以复用各块距离核对实际 V，不能拿未加权的单用 S 距离替换它。共用权重的锥一般不能这样消去。〔[C01] 36–37、49–53，[C07] 47–49，[C30][C31][N02]〕

设 Z 为 CG 和 N6 都没出手的窗，此处所有直接列都为零。对两族都有严格恒等式，第二项仍用全体分母。〔[C01] 35–37、49–53，[C07] 37–45，[N02]〕

$$M_K(v)=E[1_Z\|v_i\|]+\min_{x\in K}E[1_{\bar Z}\|v_i-x_i\|].$$

若第一个数大，至少一部分模仿距离来自原门没有提供动作。两项之和不能自动读成共同出手时有新方向。合成的两窗例里，直接列与 S 分别为 (0,1) 与 (2,0)，或 (1,1) 与 (1,−1)。两者 M 都是 1，门外贡献分别为 1 和 0。即使总瞄准量为零，逐窗也可能有正负抵消。上式是解释及可选分账，不要求本轮增列。〔[C30][C31][N02]〕

### 5　对主线总表的读法

**临界倍数只作为压力测试。** 按 $k=x/(x-L)$ 放宽下侧宽度时，$x-k(x-L)=0$。六个普通带的算术均复现，向下保留两位。Wayformer 对 CG、N6 为 1.66、2.34，NDPNet 对 N6 为 1.22，MTR 对 N6、借菜单、M1 为 1.61、1.59、1.29。前两模型用总表的可换窗显示值，MTR 用全窗原值。〔[C02] 40–51，[C09] 87–88，[C13][C28][C29]〕

| 审稿人实际要问的句子 | 点值 | 原下端 | 碰零倍数约 | 假定下侧宽度乘 1.6 后 |
|---|---:|---:|---:|---:|
| Wayformer 可换窗，S 对指定 CG 的普通带 | 1.773 | 0.707 | 1.663 | +0.0674 |
| Wayformer 可换窗，十臂最小差的同时投影 | 1.773 | 0.540 | 1.438 | −0.1998 |
| NDPNet 可换窗，S 对 N6 的普通带 | 0.908 | 0.166 | 1.224 | −0.2792 |
| MTR 全窗，S 对 N6 的普通带 | 0.5914 | 0.2257 | 1.617 | +0.0063 |
| MTR 全窗，S 对 N6 的同时带 | 0.5914 | 0.1419 | 1.316 | −0.1278 |

以上后两列是算术敏感性。十臂行直接放宽最小差投影的下侧宽度，未重算十个相关区间。它与普通 CG 行回答不同问题。不要把 1.6 当成真实上限，也不据此改登记等级。[Bates 等原文](https://arxiv.org/pdf/2104.00673#page=11)说明共享训练数据会影响区间覆盖，不能由此确定本研究各模型的放宽系数。即使正负两个模型的估计受同一折影响，配对差的方差还取决于二者的协方差。建议对所有判正行统一列示原带与临界倍数，不只挑低于某个模拟切点的行。〔[C01] 81–85、125，[C09] 108–116，[C16][C17][C29][N03]〕

**MTR。** 全窗 S−CG 为 +0.1221 毫米，十臂同时带向外取整为 [−0.281, 0.525]。普通带为 [−0.209, 0.452]。同一组十臂最小差的同时投影上端向外取整为 0.525。相对校准的 CG/S 点值比为 86.51%，相对原生为 95.81%。未分出 S 胜 CG，也未做等效检验。不能拿 V 对重调族的将来读数直接归因原来的单用 S 对单用 CG。〔[C05][C13][C18] 5、14、63–65、122，[C29][N02]〕

**可以再走一步的计数。** 原 51.01% 是三颗合计 5,315 次 S 出手中，仅 S 相对 CG 出手的比例下界，范围为 51.01% 至 87.22% 左右。2,711 是下界，不是实计。07 的 1,876 占合计下界的 69.2%，实际的 07 份额仅据边际可在 43.73% 至 72.69% 左右。〔[C02] 58–60，[C13][C18] 125–134，[C29]〕

再把 N6 排除。07 有 2,901 个 S 出手窗、1,025 个 CG 出手窗、923 个 N6 出手窗。由并集上界，至少 $2901-1025-923=953$ 个窗落在 Z 且 S 出手，占该颗 S 出手窗至少 32.85%，三颗合计至少 17.93%。这使“原门没有动作”成为实际存在的竞争解释。出手指示不保证位移非零，更不能给位移或收益下界，现有总数也不能认定它解释了差额。〔[C07] 37–45，[C13][C30][C31][N02]〕

**给五模型论文的建议。** 指定 CG、十臂同时投影、可重调的两族要分开。AutoBot 的支持集改变就会改变对照差，NDPNet 与 Wayformer 不能从一个对照外推到整族。DenseTNT 保留正控例外和未交同口径同时带的限定。MTR 可作为第五格候选单列，判断仍归负责人。本文不替代主表，不更改已签的补充 02，也未触发新读数。〔[C01] 131，[C07][C08][C09] 12、74、87–91、108–116，[N01]〕

### 6　复算与边界

**第零步。** 通过 research-core 与 research-analysis 按内部审阅处理。四个来件摘要和两份文稿相邻回执均核符。台账为既有历史摘录，当前判断以收件、总表、获准 MTR 汇总和本机复算为准。上轮修订只补第 42、137 行的引用，原件保留。〔[C01][C02][C03][C04][C05][C09][C10][C13][C20][C22][C23][N01]〕

**复算。** 工作目录为任务目录，按下方脚本路径分别调用 python -B -u，线程环境 OPENBLAS_NUM_THREADS、MKL_NUM_THREADS、OMP_NUM_THREADS 为 1。Python 3.9.13，NumPy 2.0.2。保留脚本、抽号种子和原始打印。targeted 运行随件第 9–76 行及 30011 号，q30011 沿用函数和配置取出实际权重，另算下端。原程序 2,000 组随机验算通过，另用加权中位数独立核了 3,000 个共线特例，正交、对偶、距离缩放、门外拆分与缺口恒等式误差不超过 6×10⁻¹⁵。未整跑其余 36 个格、40 批继承、全尺寸计时或文中另述的大批重训，未用合成格估真实误判率。〔[C03][C04][C21][C24][C25][C26][C27][C28][C29][C30][C31][C32][C33][N01]〕

**验收建议。** 性质 27 要按正式下端检查。用第 2 节同一构造，差的常量统一增加 0.025 毫米时，全族下端确实为正。撤去该常量后，若仍报整族下端为正须拒。性质 29 保留手算，加入可行对偶与缺口，并把零误差例和符号相反例分开。此为科学审阅意见，未替执行方签发。〔[C01] 145–149，[C25][C27][C31][N02]〕

**前提与扫描。** [扫描底单](records/trace.txt) 覆盖本线程 20422–20798 行共 50 次工具输入，词法模式未命中，不展开解释器。截点后为本地读回、编稿、核验和交付。公开文献只查所引两篇的摘要和有关原文段落。未发送研究材料，未开研究服务器、标签、逐窗或封存判断，未发实验指令、更新台账或原登记。下列绑定按前提、工具与背景注明用途，旧件只用于追溯。〔[C19][C34][C35][N01][N03]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r9_THREE_TABLES.md 审阅前提。第九版设计原文。〔[C01]〕
SUPERSEDED-OK JUDGEMENT_CODEX_DEBT_20261227.md 审阅前提。含原主张与读法。〔[C02]〕
SUPERSEDED-OK chain_and_floor_check.py 复算前提。第九版合成程序。〔[C03]〕
SUPERSEDED-OK chain_and_floor_check.txt 复算前提。随件合成输出。〔[C04]〕
SUPERSEDED-OK REVIEW_DEBT_AND_MTR_20261227_r2.md 背景。上轮引用修订与最初判读。〔[C05]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r8_THREE_TABLES.md 背景。上一版的记账与约束来源。〔[C06]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提。已签补充 02 的外折拟合及继承。〔[C07]〕
SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提。界定原批范围。〔[C08]〕
SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 前提。主表六的普通带和同时投影。〔[C09]〕
SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景。台账历史摘录，追溯关于比较对象的争议。〔[C10]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 背景。第五版原分析设计。〔[C11]〕
SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 前提。冻结的投影恒等式和余项定义。〔[C12]〕
SUPERSEDED-OK tail.json 前提。MTR 获准全窗与可换窗汇总。〔[C13]〕
SUPERSEDED-OK list.py 背景。上轮混合权重构造。〔[C14]〕
SUPERSEDED-OK list.txt 背景。上轮混合权重核算。〔[C15]〕
SUPERSEDED-OK dependence.py 背景。上轮折相关的造数程序。〔[C16]〕
SUPERSEDED-OK dependence.txt 前提。上轮折相关的反例。〔[C17]〕
SUPERSEDED-OK mtr.txt 前提。上轮主表与出手交叉核对。〔[C18]〕
SUPERSEDED-OK trace.py 工具。原会话扫描模板。〔[C19]〕
SUPERSEDED-OK repair_two_refs.txt 工具。获准的两处引用修补经过。〔[C20]〕
SUPERSEDED-OK debt_ledger_check.py 前提。第九版程序绑定的旧合成函数。〔[C21]〕
SUPERSEDED-OK basis.py 工具。摘要和回执。〔[C22]〕
SUPERSEDED-OK basis.txt 前提。第零步核对结果。〔[C23]〕
SUPERSEDED-OK targeted.py 工具。定点复跑与独立加抽。〔[C24]〕
SUPERSEDED-OK targeted.txt 前提。复跑输出及六十万抽号。〔[C25]〕
SUPERSEDED-OK family_check.py 工具。有限样本反例。〔[C26]〕
SUPERSEDED-OK family_check.txt 前提。精确二项分布与反例输出。〔[C27]〕
SUPERSEDED-OK pressures.py 工具。带的读法和计数边界。〔[C28]〕
SUPERSEDED-OK pressures.txt 前提。临界倍数与支持界。〔[C29]〕
SUPERSEDED-OK support.py 工具。双门计数及几何恒等式。〔[C30]〕
SUPERSEDED-OK support.txt 前提。已收计数与合成核验。〔[C31]〕
SUPERSEDED-OK q30011.py 工具。原例四十三起点与重抽分位。〔[C32]〕
SUPERSEDED-OK q30011.txt 前提。三组抽号对照。〔[C33]〕
SUPERSEDED-OK trace.py 工具。本轮会话输入与前提底单扫描。〔[C34]〕
SUPERSEDED-OK trace.txt 工具。扫描输入、摘要和截点。〔[C35]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r9_THREE_TABLES.md | bce8b8ab218a8257831f777595833151caaa405fa667bd7c48ca9b94ccb452ce
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_DEBT_20261227.md | c828bc63a85a9bff247bb6e7a964c936af8b7c1f5e3d433543380deb8978b451
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\chain_and_floor_check.py | 38f5b1ee65a246c3a77e23c1fc46f7707253a38d72e28aa2afb2f4366a2de86c
C04 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\chain_and_floor_check.txt | a968b54ce7f7e5325c6ea29b6f0f62c63af83e2d622a02528fc3e461d764c1fd
C05 | sha | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\REVIEW_DEBT_AND_MTR_20261227_r2.md | 703a224593c15d9b3c790f4f096d3c1547b8867504f699330ecded0be9400d2e
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r8_THREE_TABLES.md | 2ca6081111f830713aed896892dea94cc05ac7ca003e18c0dce864955de57f68
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C08 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C09 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C10 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C11 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C12 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C13 | sha | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8
C14 | sha | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\list.py | 5bacc1ffe36a5e2dce15ad6c7963e031b94ffc224e0c553d7fbaff855cd7698c
C15 | sha | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\list.txt | 1d1a48d99bc448cfc13c0d44e4a887dadea49d49914479f97c6d65fa2a069032
C16 | sha | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\dependence.py | 238f26ba7444b705a148969eb36f0bc626a01fba4b650c07bb9813cdac28e8cb
C17 | sha | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\dependence.txt | 18744dd1bd2231d3bd408687ff8728d7a235496b82fb9aca4f79f65cd9dc03b9
C18 | sha | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\mtr.txt | 596399565c6ec01aae800ea762458a305de8f3c0f8ff7d8b4fe58c6f90a9729b
C19 | sha | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\trace.py | b5d4b6d40f6aadab2e3ef91f40a9fd86b7151da258f7322dfc4bc8215a4a4f2b
C20 | sha | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\repair_two_refs.txt | df12477d47dfd1fe8b266190f039a386a4563fd00b4ca88390decdd9156211e0
C21 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.py | 79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f
C22 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\basis.py | 6d9f4c57ca8d0189fc35441259b2bd7d4e908bea49ef981cd5a1cfdb37c132cc
C23 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\basis.txt | 601f07945c1d4e583c6cc04c1a56ef598e510a655d55797cf73cc18f487818db
C24 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\targeted.py | d9c80f6a2446c6c9903e44d99b92a70737ff6125bf1d347759e000179817a057
C25 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\targeted.txt | 5b0efb9a754b7702a04430625c3a4c26e537fb1da7d570a54036893ef8608793
C26 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\family_check.py | 5bd9480e73529c97a8c2ac5a04ba4bfbe01e3a960b054fbc6aebbc607195179e
C27 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\family_check.txt | 90ce375bff23efaf150ab49f9746d1734d0f398e1d1ffdbb66c9fde1726991e0
C28 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\pressures.py | 8d10413b6c1addfeaf3c120f554561bd70eed01de5b737ca0434f5869e598ff1
C29 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\pressures.txt | a9fb5ac1dc60c53184fb28053eabd6027e4d489f752c7e228b1bf17bfeb008d5
C30 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\support.py | ea397cdd0bd6ea597e7e94b51a796156070770602e4d1277a116ac234dc3cc6a
C31 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\support.txt | 0310662cb0506dc13c629c78c8d29c34a598b107d3713f5c5148ac10243c7e96
C32 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\q30011.py | b92db3b9a1e958013a3eec52cdc158c0d5a7e6bd9ce05b5b1d0895cc82b07310
C33 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\q30011.txt | afe4baa73f5a9dae641bf99960f2030ef11bcebb0f8b301ae582f58df0544e66
C34 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\trace.py | 800a111fbc60eb1dbb77810bb692d8b5f126854cef8f80fd758ae9b904b7257b
C35 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\trace.txt | efd87b3228859ff99e0c8106d09374d25322e722a88e3968559462f795d96bb8
N01 | nocode | 审阅用途、阅读范围、操作边界和未执行事项。
N02 | nocode | 由给定定义、推导、模拟或计数得到的研究意见与建议口径。
N03 | nocode | 两篇公开论文的原文及摘要仅用于方法边界，文中附链接。
```