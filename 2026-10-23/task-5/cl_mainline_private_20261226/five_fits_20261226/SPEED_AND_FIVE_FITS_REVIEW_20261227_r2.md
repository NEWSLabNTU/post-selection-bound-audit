# 低速下的修正、学生和本窗候选的额外价值

Tier 1 - 独立科学复核。若比较对象或拟合规则弄错，可能把一列重复预测写成查询收益。可在提议定稿前修正。〔[C01][C02][N01]〕
Action: none

供负责人内部讨论。审阅 12 月 26 日 23:47 的补充 02 第四版，沿用研究规范第 07 版。仅用获准汇总、本机代码和自造手例。本文只给科学建议，不变更设计、读取范围或调度。〔[C01] 5，[C02] 3–5，[C30] 5，[C46][N01]〕

**我的取舍是保留五种组合、保留两组速度权重、保留四个合计，修正后收口。** 有三件会改论文判断的事。低速下 AutoBot 的差额无法只用出手次数解释。分速可能削弱也可能放大本窗增量。即使学生逐窗完美复现 S，原并列规则也能在折外造出正差或负差。最后一项值得现在就改，五种组合足够。〔[C02] 20–31，[C40] 9–17，[C52] 6–19，[C54] 5–54，[N02]〕

## 1　先回答低速出手多不多

**实收与复算。** 原表给了各颗的 S 出手数和各层可替换数。AutoBot 取记录的动作行，NDPNet 取记录的出手位。速度表每窗先作三颗等权平均。这里的一次指一个训练实例在一个窗上出手，同一窗最多计三次。分母用该格历史速度最低三个 P10 层内的可替换窗数乘三。〔[C17] 74–77、99–117，[C18] 305–330、395、705–716、991–992、1080–1089，[C19] 118–132、222–224、243、253〕

设每颗有 L 个低速可替换窗、H 个其余可替换窗，整颗共出手 a 次。低速次数落在 $[\max(0,a-H),\min(a,L)]$。先逐颗限界再相加，避免把一颗的出手挪给另一颗。只用计数边际，未主张端点与其他所有约束同时相容。〔[C49][C50] 6–15、60–69，[N02]〕

| WOMD | L 与 H | S 出手数，06／07／08 | 低速次数下限，逐颗 | 三颗低速次数范围 | 低速可替换窗上合计出手率 |
|---|---|---|---|---|---|
| AutoBot | 1,496／3,476 | 4,230／3,733／3,513 | 754／257／37 | 1,048 至 4,488 | 23.35% 至 100% |
| NDPNet | 975／2,272 | 2,397／698／1,154 | 125／0／0 | 125 至 2,648 | 4.27% 至 90.53% |

AutoBot 06 至少出手 754/1,496，即 50.40%。三颗的精确比例、S 是否比 CG 少出手仍未定。换成含不可替换窗的全部低速分母，AutoBot 的计数下界为 1,048/4,878，NDPNet 为 125/4,476。〔[C50] 6–15、60–69，[C52] 6、20〕

### 1.1　一个比出手率更有用的界

AutoBot 低速三层的 S 和 CG 相对校准的改善总和为 −5,430.170 和 −45,885.511 毫米，按行均值乘窗数再乘三还原。两个分子的全体总和与各自可换窗汇总回核一致。关门增量为零，CG 仅在可换窗执行。〔[C13] 207–232、274–302，[C18] 1142–1147，[C19] 650–652，[C51][C52] 6–11〕

- S 按自身出手次数算，平均净亏 1.209 至 5.182 毫米。取整向外。这是先抵消赚亏再除以出手次数。〔[C52] 6–11〕
- 即使让 CG 在所有 4,488 个低速可换机会都出手，平均也至少净亏 10.224 毫米。**两者按各自出手集计算，S 每次至少少净亏 5.042 毫米。** 放宽到 CG 可在所有低速窗动作，差仍至少 4.225 毫米。〔[C52] 11–17〕
- 若只有频率变化，且两边每次净亏相同，S 至多能出手 531 次，和至少 1,048 次相矛盾。可以去掉“同样的平均损益，仅仅出手更少”这一解释。仍可能是 S 避开了更差的窗、在同窗改变了位移，或两者兼有。这些界只针对这三批配对点值，不能当作共同窗优势、负部损失差或抽样置信下界。〔[C52] 12–19，[N02]〕

NDPNet 的低速 S 每次出手平均净赚至少 1.879 毫米，三层各自相对校准的名义带下端都为正。CG 合计也略赚。AutoBot 的三个低速层 CG 带均全负，S 三个点均负，只有第一个层的 S 带全负。两格都表现为低速贡献集中，损益形态不同。〔[C50] 56–59、90–92、110–113，[C52] 20–26〕

### 1.2　固定关门、分速重学、复杂度是三个问题

以全体 5,858 窗为分母，单位毫米。下表均为已有金额的读后重组，没有为新规则构造区间。〔[C11] 270–281，[C50] 36–55、90–109〕

| 对比或分解 | AutoBot | NDPNet |
|---|---:|---:|
| 原 S 相对原 CG | +2.309 | +0.291 |
| 其中最低三层的贡献 | +2.302 | +0.281 |
| 原 S 相对低三层直接回到校准的 CG | −0.302 | +0.293 |
| 若两臂都在低三层回到校准 | +0.007 | +0.010 |

AutoBot 的余七层有利项合计 +2.435，反向项合计 −2.428，净额接近零不表示各层都接近零。原 S 对固定关低速的 CG 若改用各自可换窗分母，两格分别是 −0.355、+0.529。第四版的重学底包含固定关门这个可行解，但学习者会另选权重，还能用 N6。训练时可行不保证折外更强。回答固定关门应直接用那条规则的差，第四版回答灵活调权后查询还剩多少价值。〔[C02] 22–31、64，[C50] 53–55、107–109，[N02]〕

**纠正我此前的范围。** 施教授的 H11 只涉及按场景或窗口复杂度比较 S 和 N6 时，激烈交互覆盖不足是否遮住规律。负责人原话和台账都明确了这一点。速度不能代替复杂度，CG 也不能代替 N6，H11 仍未检验。〔[C33] 3–8，[C32] 410–412，[C01] 31–36〕

还有一个分母问题。来稿第 34 行的四个数是对全体均值的贡献。问每个窗的差异应除以各组窗数。S 相对 N6 的**组内**均值在 AutoBot 为低三层 −1.038、余七层 +2.072，在 NDPNet 为 +1.097、+0.300。NDPNet 两组同号，也有约 0.797 毫米的点差。不能写它“没有差别”。两格第三切点各约 0.0144–0.0261 和 0.0018–0.0049 m/s，组间配对差的区间均未从现有汇总得到。〔[C01] 34，[C17] 108–117，[C50] 36–52、90–106〕

## 2　分速会不会吃掉 S 的真收益

**会改变大小，方向不能预判。** 第四版第 28 行给每一路都加了分速权重，包括本窗 S。设 B 是带门整段修正两轴及 N6，T 是 B 加学生，X 是 B 加本窗，D 是 B 加借来的菜单，J 是 B 加学生和本窗。R 是相应预测的平均误差，越低越好。首问量为 $I=R_T-R_J$。以下下标 0 指全体共用权重，v 指两套速度权重。〔[C02] 18–31、48，[N02]〕

$$I_v-I_0=(R_{J,0}-R_{J,v})-(R_{T,0}-R_{T,v}).$$

同一批行、同一套特征，求总体最优或训练最优时，分开使两边误差都不会上升。谁降得多决定 I 的方向。两组独立无惩罚拟合时，分组后的最优 I 是各组最优增量的加权和，每组 J 都能令 S 的权重为零。若某组相对分速学生确有严格可实现的平均优势，另一组的最优差不能抵消它。有限样本折外预测没有这个保证。〔[C02] 28–31，[N02]〕

**独立反例。** 把一个坐标在三十帧重复，ADE 简化为绝对误差。两组等大，CG 位移恒为 1、N6 为 0，学生恰好给出本窗位移 X 在各组的均值 1。学生组合能取任意非负常数，合用能取 $a+bX$，$a,b\geq0$。下面用 (X, 所需位移) 描述，分数精确求所有折线交点的最小误差，单位任意。只演示权重问题。〔[C53][C54] 5–28〕

| 世界 | 低组 | 余组 | 统一 I | 分速 I |
|---|---|---|---:|---:|
| A | 12 个 (0,0)、3 个 (4,0)、1 个 (4,4) | 16 个 (1,1) | 3/16 | 0 |
| B | (0,0)、(2,2) | (0,2)、(2,0) | 0 | 1/2 |
| C | 3 个 (0,0)、1 个 (4,4) | 4 个 (1,1) | 3/4 | 1/2 |

A 中看到 X=4 才有机会见到所需位移为 4，条件分布确实变了。但低组无论看到哪个 X，最优中位数都是 0。分速消除了查询在当前损失下的额外价值，不能推出没有额外信息。B 中分速后低组可以使用 X，余组可忽略它，优势才显现。C 中分速学生追回一部分，查询仍有用。来稿的 41.0、−0.2、142.5 是另一组模拟的报告值，未取得原程序，未声称复现。〔[C01] 22、74，[C54] 5–28，[N02]〕

**我的决定建议。** 同意分速作为较强对手。删除“只加强对手，所以无偏”及“折外重学就能正式验证原假设”的意思。事后挑分组与在训练折上学权重是两层选择。前者已用到已读格的表现。四格明确列为读后机制分析，即使配对带全正仍须保留这一属性。〔[C01] 25、40–41，[C02] 28–31，[C09] 25、67–74，[N02]〕

## 3　原来我也同意的并列规则，现在应改一处

我上次赞成按权重平方和最小破并列，考虑的是每个组合都有确定答案。漏掉了同一个预测多放一列时，破并列本身会改变折外预测。〔[C03] 106，[C02] 29，[N02]〕

**五折反例。** 同一速度组，每折一行或等量复制，别的速度组可放相同的零误差行。学生与 S 每行都输出 1。其余底只留一个 CG 方向。前四折 CG 也输出 1，所需位移为 1。末折 CG 关闭，所需位移取 1 或 0。〔[C53][C54] 29–54〕

- 末折留作评价时，训练只要求权重和等于 1。最小平方和使 T 两列各占 1/2，J 三列各占 1/3。CG 在末折关闭，两个预测成为 1/2 和 2/3。其余四次留一折预测都正确。〔[C54] 29–40、42–53〕
- 末折目标为 1 时 I 为 +1/30，目标为 0 时 I 为 −1/30。**两次都没有一行需要查候选。** 这说明拟合程序的差可能来自重复列的权重分配，尚未表明实际数据出现并列。〔[C54] 39–54，[N02]〕

**最小修法。** 第 29 行在 J 的训练误差同为最优时，取离本折 T 已拟合权重（末尾补零）欧氏距离最近的解。先求平均误差最小，再破并列，不往主目标加有限惩罚。可行域凸，平方距离严格凸，最优集合非空时该投影唯一。T 只要已经同样好，就原样继承。两例的 I 都变回 0。这一规则有意优先回答“已有学生还需要查吗”。它不能保证近似重复、泛化误差或所有缩放问题都消失。〔[C02] 29、48，[C54] 40–41、53–54，[N02]〕

在性质 17 同一组手例中检查重复列即可。固定权重的原手例只验物理位移和符号，抓不到重复列导致的重分配。原第 17 条的目标残差为 3、已有位移为 2 与 1、再加 1 的改善为 −1，N6 翻号后为 +1，原手例仍有效。不增加科学问题、拟合组合或读取。〔[C02] 66–72，[C03] 106，[N02]〕

## 4　给第四版的最小文字修订

| 原行 | 建议采用的文字与理由 |
|---|---|
| 28–30、35–37、70 | 定义低组三层为指定 P10 层 0–2，用外折 a 之外可换窗定切点，边界沿原程序归右。区分组合层的分组与上游每个排除集自己的切点。对给 f 的学生，若称严格排除 a、f，训练教师示范、S 参数选择、学生标准化、带宽与调参均不能经训练回到 f。原程序只保证固定岭强度下给 f 的预测排除了 a、f，S 选门仍用全部非 a 折。〔[C13] 160–172、193–204、274–302，[C18] 705–716、802–813〕 |
| 37–40、70–72 | 对原性质 16 区分两次检查。改 a 的标签，训练结果不动。只改 f 的标签，交给组合层的 f 折学生预测也应不动，只检查该预测，最终组合权重可以变。性质 18 在训练状态固定时移去评价菜单和 S 开门信息。抹去候选后重算，须从决策前输入开始，不能把已混入菜单的缓存当作先验。〔[C02] 35–40、70–72，[C03] 96–104，[N02]〕 |
| 48–49 | I 是在学生之上加本窗；$G=R_T-R_X$ 是替换本窗版的代价。两者可以不同。$I-G=R_X-R_J$，表示已有本窗时再加学生的增量。原始的单用 S 与重学后的 X 分开。〔[C02] 20–31、48–49，[N02]〕 |
| 52 | 预先指定合用 J。按误差报告 $R_{CG}-R_J$、$R_{\mathrm{原S}}-R_J$。两条配对带下端均大于零才称优于这两个指定策略。原文的减法方向会把差的方案报成好方案。不可先看外折再选“最强”。若要称学生也给 X 增益，就用现有误差逐场景形成 I−G，不能直接减区间。〔[C02] 31、52、56，[C09] 67–68，[N02]〕 |
| 48、49、55、62 | 删除“含零比为正更硬”“学生够用”。同时给点值和配对带，报与数据相容的正向余量上端。若全负，按方向报告。没有事先的可接受损失标准就不宣称等价。固定权重的场景重抽不能代替重训不确定性或校正读后分组。〔[C02] 31、48–55、62，[N02]〕 |
| 36、39、63 | “15”至多说明一次 3×5 参数网格的规模。若按五折逐外折各备四个训练折预测器和一次重训，就是 25 次学生拟合任务，复用与内部选择另计。五种组合各五折各两组对应 50 个可分的权重问题。实际算时、精度和资源待测。造数验收前写明恢复标准，不能事后挑选学生。〔[C02] 20–40、63，[C13] 193–204，[N02]〕 |

**学生在真实数据上学得多像，当前不能填数。** 已交材料没有这位学生的真实折外预测。真实复现程度用原第 40 行的折外平方误差，目标为 S 的实际位移，关门记零；表明相对全零预测改善多少，避免大量零目标让绝对数显得漂亮。只在训练阶段查询候选作示范，部署输入含 F0、S 的先验及速度层。平方损失以条件均值为目标，有限随机特征岭只能逼近它。真正决定论文句子的是折外 ADE 差 I 和 G。〔[C01] 43–47，[C02] 35–40，[C16] 62–71，[N02]〕

## 5　补位的四个合计与五模型安排

**更正已到统筹，毋须重复派发。** 23:55 更正及 23:59 原批清单已撤回“挑窗”解释。保留原第一差全窗带下端严格为正才解读同窗行的顺序。该行仅比较选中窗的两份位移。新增段按颗、按折、在平均前汇总原列，在静态代码中看到了这四项。此次没有看到相应的新实算结果。〔[C04] 9–25，[C05] 11–13，[C30] 5–17，[C31] 39，[C40] 5–21，[C41] 1–8，[C42] 183–228〕

设 O 是本格可换且 CG 关闭的窗口，U 是其中 S 开的窗口。令 n、k 为两集合大小，T₀、V 分别为 O、U 上不带门整段修正 C(F0) 的有符号增量之和。四个合计够算同折同颗内等量均匀选窗的期望差额。〔[C40] 15–17，[C42] 199–215，[C54] 55–59〕

$$V-(k/n)T_0=k(1-k/n)(\bar g_U-\bar g_{O\setminus U}),\qquad 0<k<n.$$

已核空集、全选、全不选和正负差手例。真实空集合或没有选择余地时该块记零，未获证据留缺。按原颗、折汇总总额后，除以纳入颗数与相应窗分母之积。若只拿非零代理，结论限于该代理。四数不能恢复场景重抽带。表中正差也可能来自只看先验的门；零或负点值最多说明在这一对手上没观察到正差。不同意“非正就排除”或只为正向结果补带。〔[C04] 21–25，[C40] 15–17，[C42] 185–225，[C54] 55–59，[N02]〕

- **AutoBot 与 NDPNet 的 WOMD。** 本轮可用两个已读格说明全体点差相近的来源占比如何掩盖低速上绝对损益的相反方向。S 对 CG 的可换窗原带两格都含零。读后分析不能改写原胜负。〔[C11] 77–89、270–281，[C50] 36–59、90–113〕
- **Wayformer 与 DenseTNT 的 WOMD。** Wayformer 的原 S 对 CG 可换窗配对带全正，最有价值的是看加强对照后还剩多少。既有速度表未给这一格，机制读取需依原程序恢复真实层与门。DenseTNT 保留原正控限制及反向对照，不向本稿抄受限数。不存在用弱底胜负替换原主对照的理由。〔[C11] 31–39、77–89，[C16] 64–71，[C18] 1135–1140，[C03] 163–164〕
- **MTR WOMD 与三个 nuPlan 格。** 第五版机制范围为上列四个已读 WOMD 格。MTR 补位四合计随原批，不能由此增列学生分析。AutoBot、Wayformer、MTR 的 nuPlan 保留自己的研究设计和权重。〔[C09] 25，[C08] 10–14，[C40] 15–17，[C03] 165〕

**MTR WOMD 只核行政事实。** 台北 12 月 26 日，07 在 22:14:00 首开，23:16:45 退出码 0，四项交接均为真，重读 0。08 同秒起，23:18:50 首开。第 12734 号原始行政回执截到 23:53:37，进程在，重读 0，只有 F 标记，未见 F_product 或退出。以上不是跨颗验收或科学读数。〔[C34] 7–19，[C36] 2，[C38] 2，[C43] 2、7–8、14–22，[C40] 16〕

## 6　复算依据和边界

**第 0 步。** 两份来件的正文摘要与对应回执相符。判断件用与来件摘要一致的 _2 回执。统筹的补位更正与机制提议分开，前者已写入同批清单，后者在标题和第 5 行仍标提议。本稿只作独立评议，未签批或改变任何原件。〔[C02] 1–5，[C40] 5–17，[C46][C48][C56][C58][N01]〕

**前提。** 来稿、主表、第五版和纠正沿革见 [C01]–[C05]、[C09]–[C12]、[C20][C21][C29]–[C33]。记录和参考实现见 [C13]、[C16]–[C19]、[C40]–[C42]。MTR 截点只采用明确绑定的本机行政原件 [C34]–[C39]、[C43][C44]。其余程序和较早回执作背景。未核四格实际部署全树，未看私表、逐窗件、保护输入、封存预测或新研究数。原统筹的公开进度仅用作定位，不作为新数来源。〔[N01]〕

**工具与验收范围。** 本机研究复算，无执行端验收派单。研究规范的两个技能摘要见[初核](records/bases.txt)。[二十层原汇总](records/marginals.txt)、[按出手计的界](records/exposure.txt)与[有理数手例](records/choices.txt)分别由 [marginals.py](marginals.py)、[exposure.py](exposure.py)、[choices.py](choices.py) 生成。均用本机 Python 标准库，无随机抽取。手例不验证正式拟合实现。〔[C45]–[C58]〕

**会话扫描。** [首段](records/session_scope.txt)到上下文切点。另用[连续扫描](records/context_audit.txt)覆盖本轮自身记录 12626–12942 行的 46 次工具调用，未命中列明的破坏性词。其后为只读进度及文件定位、组织本稿和文证核验。命令文本扫描不覆盖内嵌工具实现。未接站，未外发或付费咨询。〔[C59]–[C62][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版主体管辖原四项。〔[C09]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md 原门检验仍适用。〔[C10]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r3_SWAP_WEIGHT_AND_STUDENT.md 仅作第三版历史背景，审阅对象为第四版。〔[C02][C29]〕
SUPERSEDED-OK NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md 四差定义不变。〔[C20][C40]〕
SUPERSEDED-OK NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md 同窗行沿用，解释以更正为准。〔[C21][C40]〕

**文稿版本。** 本件接替同目录初稿。首次文稿核验指出两对同名前缀的辅助文件缺少先后说明，见[原始提示](records/review_gate.txt)。核对两个程序末行，前者单独核统筹清单，后者绑定相同清单并补核四个来源。本版保留全部原核对项及判据，增列以下说明和首次输出。〔[C55]–[C58][C63]〕

SUPERSEDED-OK queue.py 只作单独核统筹清单的第一步工具记录，最终来源核对另见 queue_sources.py。〔[C55][C57]〕
SUPERSEDED-OK queue.txt 只作第一步回执，最终五件依据另见 queue_sources.txt。〔[C56][C58]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_STUDENT_AND_FALLBACK_20261226.md | d451ae436a5e5b1d37776066b1e704384f475f426de651463385e37571cfb987
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r4_FIVE_FITS.md | 2005758c73b99617a1743b324dd646d6d7a43ae9e4f41eb00120c781c850470e
C03 | sha | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 0cb70d410ca6efa3e23aa99377c3ae6ebd25fe955437ddeb04d4ccca3299fc7c
C04 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP02_READING_FIX.md | a19d4276d330ae8247f7c02fdafbda2453ddba6b05bc1627d86b4585e09de910
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_FALLBACK_SAME_WINDOWS_20261226.md | 14959e8c5d93e4ff85fe133b4b5de860a2886731977f9aeb26d6437ab5a263aa
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_FALLBACK_COLUMNS_AND_QUEUE_20261226_r2.md | 958900592f94672278fe60c86f468251bc2cf963f6bc182c0887ce46b54f0770
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\HANDOFF_DONOR_AND_MTR07_START_20261226.md | 8b90ee7340c99cd6bc131e103903852f65136817c85c7d30ee90e9ead39fe0ea
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.md | afb6f0f802b2535aaad7eee2654c17f424d8e5b0c759f48ca7c4426d015e535c
C09 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C10 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C11 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C12 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C13 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C14 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C15 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C16 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C17 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C18 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C19 | sha | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b
C20 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md | 7891d3aec209916b00def29e4a2e852c43d615f6414afe2980601d755ddb6e1a
C21 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md | e0565715d8ac5b6b234dfd9d92b73f0adccf5cfee2524b5f8ced3486ce1ef073
C22 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | b257d36d25b39739ec431b0573a8361c1cda4973c1afdbfe819011e1c58d44ed
C23 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C24 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C25 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\features.py | 3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a
C26 | sha | T5\cl_mainline_private_20261226\student_value_20261226\speed.py | acc18be8f32718353150521e075af574c7a545b4efac0f5e5a1c9e2c9a7dab45
C27 | sha | T5\cl_mainline_private_20261226\student_value_20261226\records\speed.txt | 3a079df57fb1122112ecebb7c74f0f4df4491a8fb9046e9dcbafe28e74f2de5e
C28 | sha | T5\cl_mainline_private_20261226\student_value_20261226\records\examples.txt | e86edfaeefcfd20cb50f35e1c9fc7f665e0d84b1e2a3d95acaa2605f95d7da2a
C29 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r3_SWAP_WEIGHT_AND_STUDENT.md | d6b68d69092fa996b254358cff3eb0d5f82fc554fb43e469fb4761f4a883f0b5
C30 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CORRECTION_AND_PREP_FALLBACK_SUPP02_20261226.md | ab006ab2d41b2d41e5c3b29b81d3b09c419dd610d3c138484dece24dd44f7901
C31 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\HANDOFF_ONE_SAME_WINDOW_PC_20261226.md | 28f0bcfc7c8ba31ceecdbbcab6499c550d75cd240241a69d0808cfe25c530942
C32 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C33 | sha | T5\cl_mainline_owner_20261224\OWNER_REPLY_WORDING_H11_20261224.txt | efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12728_10.4.42.241\stdout.txt | 475cb7e43038af3c95b3d3d81de790bf363d50642bafdc8d2bc108b63f3b984b
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12728_10.4.42.241\meta.json | 38c29f8772dfddc7cec4955a14eab677e66d9e89ed9cd38ea61c3526854c418c
C36 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12729_10.4.42.241\stdout.txt | 554d73926d10fe77cda5b9d4acc7af250461ee2a4ff953a892359b85125d1590
C37 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12729_10.4.42.241\meta.json | 5c878cb6f2dec4d80990b2d959759c814ca27665e7920ee3a1a07c7cc2da7a88
C38 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12730_10.4.42.241\stdout.txt | 4cb51898c5c4d5f1c49c2c6e83e34aa06d87760e2725c6f13636d9fabae6ec86
C39 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12730_10.4.42.241\meta.json | 98806a50122a9127fad42cd8f87cd837f9be85fdcaef9ec9ac383536d5918fdd
C40 | sha | T5\cl_mainline_coord_resume_20261226\takeover\QUEUE_FALLBACK_SUPP02_20261226.md | 97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\CHECKLIST_FOLD_TOTALS_PC_20261226.md | 69d6919d02eae9a3e71691c13e056e535c6c1c0ae39f9c70ed34d911f4de753e
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C43 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12734_10.4.42.241\stdout.txt | d264a94d8a15903724588e397b5842e055758702df99d2aef38a1107e06a58d7
C44 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12734_10.4.42.241\meta.json | f3bc1684100518583a0c77cab27a6e385aea5b9b1ce8d397c3ab478bad979663
C45 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\bases.py | efd52e95f5431e554511e784a4df2fd4ff128743fd3bd7ebc9c6c1a43e17aad1
C46 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\bases.txt | e673c0309c04f9ddf2223ef1bf60cad30049a1acafa48fb76715478ce0c73c21
C47 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\later.py | c9b1ce42ca5078cf7f1e8a956c7b12aceace967a51f0af22f762f313c6a8f4a1
C48 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\later.txt | 533877e6d90dc094927484cc06156b99eff588eef61ffab047b14623c3610aa3
C49 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\marginals.py | 44212a52af4304d887f07b4688eddb7008a0e1d8b14f3029d69da71627e064d2
C50 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\marginals.txt | b19f88d6d6d959ded9f73c09bc899175054a71aa39c8edbcb66958fbbf7f6733
C51 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\exposure.py | 88b90d14ad5cb0a96c2cecbd8524dde0bb3fa040464def2bc23fb4d55d22485e
C52 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\exposure.txt | 763a121bfd27af713bcb40140a110788e978b4315e221b23a453a4c9d1d1bbf3
C53 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\choices.py | cd799eb6f36801903d7586073e02cae9c86875888eb8ac289f355d1897c34cdc
C54 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\choices.txt | 2226598f097cbc8706c21f6f5cbc305defd05eea638e75883b84369fc74fb7aa
C55 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\queue.py | 0e7b79866ea4c53b47973b57c990e24f25c675698c3ddb21b2ede1747fcb330c
C56 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\queue.txt | cf0acc70bcba7ba9d72937b67f06e83d044999dc66df2f221cedf17b92d6fcbf
C57 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\queue_sources.py | 204b09cd7bdf4798560598086c3e79ec2d74397602ea47e92792c4ba8190b074
C58 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\queue_sources.txt | 559796400e680c6b4bb0e273272d1ecc56885f491935e8a7602c60bdd4461154
C59 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\session_scope.py | 29061a0e9ebcfaee150766d8511c4263e276513afb84cc01a380db5929420520
C60 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\session_scope.txt | 2e45aefe07b5a244baaeedfc6a61d2511bf0684621f76d104ab4f1f6be859a9e
C61 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\context_audit.py | c82cadfbbbb12eadc3488005b221b831117273db1d31b5211cde9b2a661dba0c
C62 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\context_audit.txt | 1f1fd023608a4237fcfde445291ba50bb1e9024bd6dc687c9c5500dd57aa1aad
C63 | sha | T5\cl_mainline_private_20261226\five_fits_20261226\records\review_gate.txt | 6f115e23ede47f888c90afb7a8c55dc1b3f061e5bc8d206e1c1f390dd410be38
N01 | nocode | 本次审阅范围、身份、未做事项和时序说明。
N02 | nocode | 独立推导、反例的解释及修改建议，不作为既有实测或授权。
```
