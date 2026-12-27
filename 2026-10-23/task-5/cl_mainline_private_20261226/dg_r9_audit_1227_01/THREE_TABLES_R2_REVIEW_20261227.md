# 本窗候选的增量从哪里来？对补充 02 第九版和补充 03 第二版的独立复核

Tier 1 - 给负责人的内部科学意见。若把跨折权重限制或优化后的抽样偏差误当成候选信息，会改变第三项审计的结论。可在补充 03 签前收窄判据。〔[C01][C02][C03][N01]〕
Action: none

**补充 02 第九版按签署件保留。补充 03 保留三张表，建议修订后再签。** 同意取消单独预看，直接算最近代表。表一从折外底出发。最值得修改的是表三第 36–40、55–57 行。跨折共用权重可以作对照，无法继承原来逐折对手的全部含义。每次重抽都重解仍可能在总体打平时判出优势。〔[C01] 4–17，[C02] 47–52、69–86，[C03] 15、35–40、55–57，[C33][C40]〕

**论文主线。** 预测时查候选值不值得，先看第九版甲、乙。用自己的菜单是否好过借来的菜单，先看己。表三回答另一件事，同一批已经评分的样本里，限定能调几套权重，哪组输出能把误差压得更低。三问各有实证价值，不能拿最后一问代替前两问。〔[C02] 65–86，[C03] 7–13、35–40，[C11] 14、217–224，[C12] 15、370–371，[N02]〕

![两组独立合成反例。左图为权重共用引发的排名变化，右图为两条最优策略在总体打平时的重抽判定。](folds_boundary.png)

## 一　怎样防止逐折调权把 S 的优势盖住

你的顾虑合理。评价答案给得越多，事后对手越容易压低同一批误差。若要判断实际使用的收益，我不要求 S 赢过这样一个对手。若要断言“连原来那一族直接修正看答案也追不上”，就得把原先能取的权重保留在比较里。这两种读法要各自限定对手。〔[C04] 45–64，[C05] 112–129，[C06] 25–36，[C02] 47–52，[N02]〕

记 B、V、W 分别为第九版的底、底加本窗、底加借来的折外误差。记 $R_0,R_1,R_D$ 为三者在评价样本重调非负权重的最优误差。P 表示同一颗、同一速度组跨外折共用权重，F 表示同一颗、同一速度组按外折分别配。各折原有预测、门、切点和有效窗不变。各块按窗数加权，三颗共用场景。〔[C02] 37–52，[C03] 19、35–40，[C06] 66–68，[C16] 191–204、274–302〕

**第一条区别是可行范围变了。** 逐折时原先学到的每组权重都能原样代入，所以 $R_0^F\le B,\ R_1^F\le V,\ R_D^F\le W$。跨折时，只能保证同一套最优化内部 $R_1^P,R_D^P\le R_0^P$，以及逐折最优不高于跨折最优。第 39 行的等式仍对，$B-R_0^P$ 等项却可以为负，改称“折外误差与共用权重最优误差的有符号差”。〔[C03] 36–39，[C05] 114–116，[C32][C33][N02]〕

**第二条区别直接连接第九版己行。** 令 $\Delta=R_D-R_1$，$G=R_0-R_1$。下式对两种分组分别成立。〔[C02] 69、74，[C33] 8–10，[N02]〕

$$\text{甲}=B-V=G+(B-R_0)-(V-R_1),$$

$$\text{己}=W-V=\Delta+(W-R_D)-(V-R_1).$$

因此，表三主行正而己行不正完全可能。前者指本窗列在限定重配后能达到更低的样本误差，后者才比较训练端实际拟合出来的两条路径。借用臂也有自己的选择程序，不能拿“随机打乱一列”的合成结果代替它。〔[C02] 43、74，[C04] 58，[C16] 298–302，[C54][C55][N02]〕

### 一个没有靠小样本噪声的五折反例

构造 3,250 个等权场景，五折，每折有两类场景各 325 个。一个速度组，可复制到其他组及训练种子。每个场景前 30 帧相同。以下是一组给定的列和残差，用于检验权重口径，不声称是真实模型产生的场景。〔[C32][C33][N02]〕

- 目标残差为 $(t,0.1)$ 毫米，$t$ 取 0.95、1.05。所有列只沿水平轴改变输出。廉价三列只有一条有效方向。外折版本的尺度 a 在前三折是 1，在后两折是 1.5。廉价列为 a，本窗列为 1，借用列为 $at$。可以把 t 理解为可见的两类场景特征。每次外折拟合的训练行和评价行使用同一版本的尺度，故折外权重可以吸收 a。〔[C32][C33] 1–8，[N02]〕
- 训练端常数最优为 1，借用列乘 $1/a$ 正好拟合横坐标。本窗列只会加一个常数。所以 $B=V=\sqrt{0.05^2+0.1^2}$，$W=0.1$。甲为 0，己为负。〔[C33] 4–7，[N02]〕
- 共用时，廉价列的最优权重为 0.8，横坐标分别为 0.8 和 1.2。对每个 t 单独求解，允许的最优跨折预测为 $0.8t,1.2t$，借用臂可以达到。两组样本数比 3 比 2，乘上各自尺度后导数相抵。只有本窗列能在各折都给出同一常数 1。〔[C32][C33] 4–8，[N02]〕

| 对照 | 样本点差，毫米 | 2,000 次场景配对重抽的中间 95% 范围，向外取整〔[C33]〕 |
|---|---:|---:|
| 共用权重 $R_D^P-R_1^P$ | +0.111848 | [0.110943, 0.112092]〔[C33] 13〕 |
| 逐折权重 $R_D^F-R_1^F$ | −0.011803 | [−0.011800, −0.011748]〔[C33] 14〕 |
| 共用权重 $R_0^P-V$ | +0.112965 | [0.111260, 0.114372]〔[C33] 15〕 |
| 逐折权重 $R_0^F-V$ | 0 | [−0.000055, −0.000003]〔[C33] 16〕 |

两种事后对照的方向在所有抽次中相反。我也把借用列的两个 t 分开自由拟合并丢掉纵向残差来给它额外优势，所得保守差仍为正。把所有类型的频数成倍复制，点值反转照旧。这里的共用权重偏爱跨折尺度稳定的列。你的八次模拟能说明逐折过度贴合会降低分辨力，不能排除这个相反的问题。〔[C04] 47–58，[C32][C33] 8–20，[N02]〕

### 建议的最小取舍

1. **沿用共用权重的主行。** 同报甲、己，明确“每颗每速度组跨五折共用”。若 $R_0^P-V>0$ 而甲不正，不能写胜过已拟合的底。用 $\min(B,R_0^P)-V=\min(\text{甲},R_0^P-V)$ 就能看出样本上是否同时胜两者，无需再拟合。〔[C02] 69、74，[C03] 36–39，[C33][N02]〕
2. **想保留更强的句子时，逐折只算原样本。** 设 $g_j=R_j^P-R_j^F$。则 $\Delta^F=\Delta^P-(g_D-g_1)$，$R_0^F-V=R_0^P-V-g_0$。这两式直接量出有多少差距随权重限制而变。每格三颗、两速度组、五折、三套目标，至多 90 个小问题，只做廉价对手则为 30 个。无需给这项敏感性另做重抽。若不做，删去更宽的主张即可。该建议未纳入任何派发。〔[C03] 36–40，[C32][C33][N01][N02]〕
3. **不扣一个通用“过拟合补偿”。** 你的约 0.7 和 1.9 毫米来自特定构造，不能平移到四个模型。逐折对手胜出也只说明它在这批答案上能达到这个数，并不代表训练端能找到。〔[C04] 47–58，[N02]〕

## 二　表三重解是必要的，百分位带仍不能直接判优

上次我指出把评价权重固定再重抽，测到的是固定解的表现。你改成每次都重解，这个改动是对的。但原有按场景取 2.5% 与 97.5% 分位的做法，直接用于优化前后差时，在非负权重的边界上会失效。这里给出无需依赖软件精度的反例。〔[C03] 40、55–57，[C14] 49，[C18] 27–33，[C39][C40][N02]〕

**构造。** 每个场景有三个训练实例输出，同一场景一起抽。两个等概率速度组。前 15 帧三条廉价列在互不重叠的帧上拟合共同目标，两个新增列都不动。后 15 帧廉价列不动，目标是 $(t,1)$ 米，种子 k 的本窗列为 $(s_k,0)$，借用列为 $(s_k,-2)/\sqrt5$。四个符号独立且正负等概率。两列等长、各多一个非负系数。场景不提供可预测的 t。〔[C39][C40] 1–4，[N02]〕

- 借用列沿目标的投影总为负，最优权重为零。本窗列的总体平均投影为零，按凹性最优也在零。两条路径总体最优相同。这是 $D\le g$ 在这个问题上直接有用的地方。〔[C09] 17–24，[C39][C40][N02]〕
- 每块令 $m$ 为抽到的 $ts_k$ 的均值。本窗列系数 r 的后半段平均误差如下。零处右导数是 $-m/\sqrt2$。只要任一块的 m 为正，它就能挣一点。偏负的块可取零，不会抵消这点收益。六块为三颗乘两速度组，不是六份独立的真实数据。〔[C39][C40] 1–7，[N02]〕

$$f_m(r)=\frac{1+m}{2}\sqrt{1+(1-r)^2}+\frac{1-m}{2}\sqrt{1+(1+r)^2},\quad r\ge0.$$

**样本点值恰好打平的检验。** 造一份 3,200 场景的平衡样本，各组的八种乘积符号组合等频。原样本 $\Delta=0$。给定某速度组抽到 l 个场景，一个符号和非正的概率为 $p_l=1/2$（奇数）或 $(1+\binom l{l/2}2^{-l})/2$（偶数）。令 K 服从参数 3,200 与 1/2 的二项分布，重抽后仍相等的概率正好是〔[C39][C40] 3–7，[N02]〕

$$E[(p_Kp_{3200-K})^3]=0.0166078661<0.025.$$

所以即便抽无限多次，这个百分位区间也能把真正的零排除。实际 2,000 抽有 42 抽为零，未取整的下端约 +0.000203 毫米。这个特例的下端很小，单看它还不足以排除精度影响。〔[C39][C40] 4–7，[N02]〕

**再独立生成 256 批总体仍打平的样本。** 每批各 2,000 抽。用上述凸目标的精确符号条件判定下端，另用直接求解交叉复核平衡样本和前两批。212 批的下端为正。再用明确可行的系数 $r=\max(m,0)$ 给本窗收益作保守下界，仍有至少 175 批的下端超过 0.002 毫米。后一个数只用于检验两次求解各留 0.001 毫米数值误差时问题是否仍在。以上频率仅属于该边界构造，不能当作真实模型的误报率。〔[C39][C40] 8–17，[N02]〕

**替换第 55–57 行的建议。** 用原始样本的最优值区间判这批案例谁低。若保留重抽，标作“本批场景改变权重并重新优化时的描述范围”，不据下端单独判总体优势。候选是否在预测时带来可复现改善，回到第九版各自的折外配对差和既有限定。这个反例没有推翻第九版固定预测的配对比较。〔[C02] 52、69–86，[C03] 55–57，[C40][N02]〕

## 三　平滑的证明成立，写清怎样交上下界

记每帧残差 $v=u-X\beta$，长度 $r=\|v\|$，$y=v/\sqrt{r^2+\varepsilon^2}$。对精确的平滑最优解，原权重非负，每列 $m_j=E\langle X_j,y\rangle\le0$、$\beta_jm_j=0$。每个块内的期望取该次重抽的实际权重。以未平滑 ADE 为目标，任意这样可行的 y 给出下界。〔[C03] 82–84，[C05] 97–110，[C41][C42][N02]〕

$$L=E\langle u,y\rangle\ \le R\le\ U=E\|u-X\beta\|.$$

精确解因互补条件有 $U-L=\varepsilon E[h(r/\varepsilon)]$，$h(t)=t-t^2/\sqrt{1+t^2}$。极大点满足 $t^4+t^2=1$，取 $\varphi=(1+\sqrt5)/2$，则 $t=\varphi^{-1/2}$，$h(t)=\varphi^{-5/2}=0.300283106\ldots$。我独立核了十组二维三十帧对称构造。因此你写的 $0.31\varepsilon$ 界成立，条件是上界回代原 ADE，且下界确实可行。〔[C03] 82–84，[C41][C42] 1–17，[N02]〕

**数值检查要落到两个端点。** 核各列可行性、每帧向量范数、权重非负及上下界间隙。反例 $u=X=1,\beta=0$，若直接代平滑方向，表面间隙约 0.0000005，但该方向列内积为正，真最优为 0。这也解释了为什么只看间隙会放过错解。旧的二分之五手例仍应拒，采用平滑方向时其下界约为 −0.000000593，不应要求字节等于原来用符号算出的 0。〔[C03] 70、82，[C41][C42] 18–22，[N02]〕

判本窗相对借用的差用 $[L_D-U_1,U_D-L_1]$，判加强行用 $[L_0-V,U_0-V]$。这类区间只反映数值求解的不确定性，不是抽样带。若重抽也解三套，三者共享场景抽号，每颗每速度块分开优化后按该抽次的场景质量加权。按 2,000 抽、三颗、两组、三套计约 36,000 块。向量化可一次并行处理多块。没有实测整格用时。〔[C03] 19、40，[C06] 66–68，[C42][N02]〕

**平滑只用于表三求解。** 别带进第九版训练时的并列继承，也别带进表一的真实右导数。后者在零残差帧扣去整段方向的该帧长度。原来的第二组三窗在起点 11 处真实导数为 −3，用平滑方向会变成约 −0.667。〔[C02] 49，[C03] 23、78、82，[C31] 11–19，[C42] 22，[N02]〕

## 四　表一与表二各修一处读法

**表一。** 你算的两组 −3 正确。从 CG 的 10 出发是 −1/3、+5/3，从常数最优的 11 出发都是 −3。我上次已写出常数 11 可达到相同最优误差，漏掉的是把新起点的斜率实际算出来。我赞成改用折外底为主，CG 共同出手作旁证。性质 20 的手例出处是上次审稿第四节，补充 03 第二版的第四节是距离界，建议把交叉引用明确指向前稿。〔[C03] 23–25、78，[C04] 28–30，[C05] 77–84，[C31] 11–17〕

但折外底不一定就是这批样本的最优。斜率受限于固定起点、已执行的 S 位移和统一步长。即使在样本最优底上，起点斜率非正也不排除加入 S 之后联合调权会更好。〔[C02] 37–52，[C03] 48–51，[N02]〕

- 目标 $(2,3,4)$，常数底为 3，S 为 $(2,3,4)$。固定底沿 S 的斜率是 −1/3。允许把底权重调到零，S 权重取一，误差却能少 $2/3$。〔[C31] 20–21〕
- 排除零误差帧的疑问。两组目标均为 $(1,3)$，底均为 2，S 依次为 $(0,1)$ 和 $(3,0)$。统一斜率 −1/2，按组调权可让第一组完全拟合，另一组不动，总误差少 1/2。故第 49 行应写“在这个折外底固定时，沿所执行的 S 位移，以一个共同的非负比例叠加，没有正的样本改善”。若只据区间写总体，沿用固定预测的名义证据边界。〔[C03] 49，[C31] 22–23，[N02]〕

**表二。** 上轮最近距离界只是数学保证，我没有证明它在实测量级有用。既然同次可直接求两个差，赞成不再预看。保留校准起点的 $L_S$ 与 Q、原先验和原门槛。若 $H_A>0,S_A>0$，$Q/S_A$ 才是两个保留率之差。没有事先给出“几乎不变”的容许量时，直接报损失和带，不宣称等效。旧原生口径两个比例复算为 69.74% 和 4.78%，不代替校准结果。〔[C03] 15、28–31、52–54、69，[C04] 32–43，[C13] 23–36，[C14] 133–137，[C17][C31] 6–10〕

**性质 23 必改。** 原动作 d、最近代表 n、正式重选动作 b 在同一校准起点计算。对任何 n，下式都成立。它能查总数，查不出 n 被错选。〔[C03] 30、81，[C31] 24–26，[N02]〕

$$D(d)-D(b)=[D(d)-D(n)]+[D(n)-D(b)].$$

手例取不动和 1、4、8、12、16、20、24、28。按原程序的贪心法压缩后删 1。先验目标 1，实际目标 4，门槛 0。原动作 1，重选关门。含不动的最近项为 0，两截是 $(1,0)$。漏掉不动取 4，两截变成 $(-3,4)$，总和仍是 1。两个菜单的 H 都是 4。第一截只能叫“把原选择替成最近保留项的收益变化”，不能当作删除的不可避免损失。〔[C06] 28–36，[C15] 86–99、123–136，[C16] 292–293，[C31] 24–26，[C51][C52][C53]〕

**建议改为独立核最近项的编号和距离。** 在不动加七代表中按三十帧平均距离穷举，固定原编号破并列，核实两截各自的金额。S 重新打分只在合法替换里进行，关闭才退回不动。用上述漏掉不动的手例要求拒收。总和保留作第二道检查。〔[C03] 78–83，[C06] 30–36，[C15] 86–99，[C31] 24–26，[N02]〕

**投影赢家那一行可因预算删，但不能说答案已知。** 旧引文给的是 AutoBot 开发集替换动作的窗内秩相关。取 50 个替换，位移依次为 0.01 至 0.48、10、19，目标 10。投影与改善仅前两名交换，Spearman 约 0.999904，投影赢家只赚 1，实际最优赚 10。若只想精简表格，我不坚持恢复它。若要写“方向几乎足够选中赢家”，旧证据不够。〔[C03] 32，[C20] 23、31、35，[C31] 27–29，[N02]〕

## 五　建议直接采用的论文读法

| 证据 | 可写到哪里 |
|---|---|
| 甲、乙和己 | 甲检验相对廉价组合，乙检验再给这个学生后的查询增量，己检验相对指定借用列。按原带逐格报告。没有哪一个差能单独说明替换带来了先验之外的信息。〔[C02] 69–86〕 |
| A 正、整步负 | 固定底后沿已执行位移有小步改善的方向，整步走过头。不能说新增了廉价组合无法实现的方向。〔[C03] 48–51，[C31] 11–23〕 |
| Q 正、全菜单 S 明确为正 | 这项压缩下 S 的整体保留率低于事后上界保留率。不据此判具体哪个对象最有信息。〔[C03] 52–54，[C17] 26–37〕 |
| 本窗事后最优低于借用 | 写明共用还是逐折、样本范围与间隙。己也正时，才并列陈述这条差别在实际折外策略上也有相应证据。〔[C02] 74，[C03] 55，[C33][C40]〕 |
| 逐折廉价对手的可行下界仍高于 V | 本批场景上，指定三列即使按颗、按折、按速度组用答案重配，也达不到折外本窗组合的样本精度。若只做共用版本，限定为跨折共用。〔[C03] 56–57，[C33][C42][N02]〕 |

**优先级。** 建议保留三个问题。若资源紧，我会先减掉表三重抽判档，保留原样本的上下界和表二的两截。表二能直接观察已选择的动作被移除后，保留菜单是否还能兑现。表三重复优化的分位数没有解决本文的边界反例。〔[C03] 86–92，[C40][N02]〕

**五模型范围。** 按第五版，第九版配套的四格为 AutoBot、Wayformer、NDPNet、DenseTNT。保留各自可替换窗、三颗场景内配对、DenseTNT 的正控例外。MTR 的正式主表和拟议机制读取分开。本次理论可在第五格检验，当前签语没有把 MTR 纳入。不能把新增设计追记为各格首读前已定。〔[C01] 7–17，[C02] 82–87，[C06] 25、66–69、146–153，[C10] 3–7，[C11] 14、26–37，[N01]〕

## 六　证据和复现范围

**第零步。** 负责人的原话为签补充 02 第九版、补充 03 再交 Codex 审查。核了本轮四件和上次审稿，逐字比较第八与第九版。辛行方向以及性质 16、18 的改动层级已改清，五种拟合未变。第九版等式在 16,807 组有理数组合上核符，学生参数与正控合格线仍按原件在评价前落实。未代签或派发，不批准真值访问。〔[C01] 4–17，[C02] 9–11、47–61、75、107–110，[C07][C27][C29][C31][C48][C49][C50]〕

- **前提和背景。** 全读四件。本次另核前稿、第五版及历史对照、总表（六）、十二月二十五日台账快照、两批汇总、相关程序的所引部分。程序按原折生成训练特征和各自选参，实算仍须原臂同一批身份。旧稿和旧验算只作版本与来由核对。未读新封存预测、标签、逐场景件或其他私表，未复跑来稿列出的外部模拟，未估算真实求解用时。〔[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C50][C51][C52][C53][C54][C55][C56]〕
- **本机复算。** 目录内各脚本由 Python 以 -B 运行，固定种子和版本见记录。主要材料为[符号与手例](records/identity.txt)、[五折重解](records/folds.txt)、[边界模拟](records/boundary_v2.txt)、[平滑界](records/smooth.txt)和[图](folds_boundary.png)。模拟并非五个预测器的实验读数。〔[C28][C29][C30][C31][C32][C33][C39][C40][C41][C42][C43][C44][C45]〕
- **首次问题与修正。** 本机自检先按无编号文件名误配旧稿回执。保留[首次输出](records/intake.txt)、[原因](reason.txt)、[诊断与差异](records/diagnose.txt)、[修正输出](records/intake_v2.txt)。原稿的两份历史拒收不变，本次指定的补充 03 和判断件均按各自摘要匹配既有第二份回执，所有核对项不变。〔[C21][C22][C23][C24][C25][C26][C27][C48][C49][C50]〕
- **合成计算修正。** 独立程序首次在二项式系数转浮点时溢出，改为先作整数间的比值。保留[首次输出](records/boundary.txt)、[诊断](records/bigint.txt)、[单行差异](boundary_cause.txt)、[修正输出](records/boundary_v2.txt)。种子、样本、比较和判据未变。〔[C34][C35][C36][C37][C38][C39][C40]〕
- **命令扫描。** [本会话扫描](records/trace.txt) 覆盖第 16363–16636 行的 36 次工具输入，词法未见命中。另人工核对嵌套动作。截止后补读出处、计算本目录文件摘要、写内部文稿和作本机文证核验。不接站、不转送、不改原件、审批、台账或登记。〔[C46][C47][N01]〕

### 版本用途

SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 核对本次签署的实际范围。〔[C01]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 以负责人签署的第九版为准。〔[C02]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r2_THREE_TABLES.md 本轮未签的送审对象。〔[C03]〕
SUPERSEDED-OK JUDGEMENT_CODEX_MENU_SCALE_20261227.md 复核此次来稿的三点不同判断。〔[C04]〕
SUPERSEDED-OK MENU_SCALE_REVIEW_20261227.md 上次复核的原问题与反例。〔[C05]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版主设计保留口径和原范围。〔[C06]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r8_MERGED_FINAL.md 只为核实第九版相对第八版的变动。〔[C07]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md 仅作第二版修订及第五节沿用意见对照。〔[C08]〕
SUPERSEDED-OK MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md 历史方向投影的定义。〔[C09]〕
SUPERSEDED-OK OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt 只定位主比较与先前权限。〔[C10]〕
SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 回查历史总表的理论口径。〔[C11]〕
SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 历史台账快照，不用它证明后来的进度。〔[C12]〕
SUPERSEDED-OK B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md 当批代表菜单原生口径。〔[C13]〕
SUPERSEDED-OK B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md 当批动作号、原生口径与抽法。〔[C14]〕
SUPERSEDED-OK null_core.py 当批已绑定的代表计算。〔[C15]〕
SUPERSEDED-OK cl298_core.py 当时的折内预测和两臂选参路径。〔[C16]〕
SUPERSEDED-OK compression.txt 引上轮原生份额验算。〔[C17]〕
SUPERSEDED-OK weights.txt 上次固定权重手例。〔[C18]〕
SUPERSEDED-OK oracle.txt 上轮折分手例，仅作背景。〔[C19]〕
SUPERSEDED-OK PROMPT_CL474_projection_sign_deletion_minade6.md 指向早期的秩相关，未接触受保护路径。〔[C20]〕
SUPERSEDED-OK intake.py 首次核对器只用于故障追溯，修正版见 C26。〔[C21]〕
SUPERSEDED-OK intake.txt 首次误配的现场记录，修正输出见 C27。〔[C22]〕
SUPERSEDED-OK boundary.py 旧版合成二项式转浮点溢出的原脚本，使用 C39 修正版。〔[C34]〕
SUPERSEDED-OK boundary.txt 首次溢出记录仅作审计，完整输出见 C40。〔[C35]〕
SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.txt 与第九版给定摘要一致的收据。〔[C48]〕
SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r2_THREE_TABLES_2.txt 只对应第二版指定摘要的编号回执。〔[C49]〕
SUPERSEDED-OK CLAIMS_JUDGEMENT_CODEX_MENU_SCALE_20261227_2.txt 本次判断件与此次摘要一致的编号回执。〔[C50]〕

```claims
C01 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r2_THREE_TABLES.md | 8de2e651cba8241ae64c1069569b0bf2fb149373884e60ca018f3584cd414c48
C04 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_MENU_SCALE_20261227.md | 3b5772584271e876c9e96e381934cd275f0f4fc939d31abd3ec1fb9192827c23
C05 | sha | T5\cl_mainline_private_20261226\dg_revisit_1227_a1\MENU_SCALE_REVIEW_20261227.md | 09cc5e28d4cf53d3489feb25b29de25b301194b3c6ccb8da49865715f9ea4c7f
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r8_MERGED_FINAL.md | 3383d392790f93f9e19f37b171481d7ec0b84e7505d0ff9070ba870f0c9702d2
C08 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md | beaa5ec03db9c55361724e53c7e043ec0d54a51ef938d297db7a41801e3877ba
C09 | sha | T5\cl_mainline_second_use_20261226\MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md | a573d4e6cb272e1b732be09bd9fecb303ab7ba806b7e8d70d26bf582d921dd7d
C10 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C11 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C12 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C13 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md | b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1
C14 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C15 | sha | T5\cl1329_keyan11\b2_1226\null_core.py | 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6
C16 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C17 | sha | T5\cl_mainline_private_20261226\dg_revisit_1227_a1\records\compression.txt | ea30106bf1cb38fc5711c2381059fe5172a882ad45f4007c6f6ad413062d038d
C18 | sha | T5\cl_mainline_private_20261226\dg_revisit_1227_a1\records\weights.txt | d3075245749fb4f3bae69b7174c494e0119753c0024616fdbc213fff48a37a4e
C19 | sha | T5\cl_mainline_private_20261226\dg_revisit_1227_a1\records\oracle.txt | 65fd56b4ee7f2b718a20dce5e0e80abedb31a68c69a3fa18a28a7efa85ab7249
C20 | sha | T5\cl474_projection_sign_deletion_minade6\PROMPT_CL474_projection_sign_deletion_minade6.md | 929aeb9754e5801b3b6a5aa07a9b25360dec66e6156667dc7549c3be5a143ddb
C21 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\intake.py | 666fa2b40522d4ef540b6e587f6d8b94f88ea491dbf9997c5d2f5ff7e10ba69f
C22 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\intake.txt | 6f59c4d6058ba375448074eb4b83467b1c44327099248a2d74a208105cf5c9ef
C23 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\reason.txt | f2f5fcb18d03d08d83c529d262d8e82b84bdfdae78e4de5e76485e25373458df
C24 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\diagnose.py | 03fad878fae4f827aebf1ae5340de3dbdeb909b82fef81c07c96235e509f747e
C25 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\diagnose.txt | c0f89e80dda87b3fb8ce5880a01d9400c0fbea4227d8b48fda149afec4f72d76
C26 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\intake_v2.py | 350de4b0177bac94d8436242f8c7480af23f79048c9ce376eb6c82950c99312c
C27 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\intake_v2.txt | 196c1fd82ae849ba25fdf3c88ea58cc88c22cfb6904d26541d2eb20c75187fa6
C28 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\sources.py | 693a2b3ded033fbafb54ce616032a5143b94cf7237c2154758c7c2566a2de5cf
C29 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\sources.txt | 08890452cb9d132272743ffc3aee7529614b52f3bd3939b82ddd73178c1d76c2
C30 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\identity.py | bb0289282e7ae73b2024e9999dc498284b9a6f7ef98e1566d9c3f68eaa76c5fd
C31 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\identity.txt | eaf7545e21c3590a2ac7639b743056fbf63532c459cc49c5d6cd60a1fea2cc46
C32 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\folds.py | 1c580501a9cd6ce3cd5a5c01a28d97f058292a57762650b2e79c1b07a9eb4c56
C33 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\folds.txt | 283f58615459d34f394e8ba8c422deffb0686cafd433fc0f41872f2df82587af
C34 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\boundary.py | c357226ab1ad3afeedf2c84d19faa6b4af4469b4c7da23568c32084488f98471
C35 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\boundary.txt | a977acdafccbedb0186f59149d44951cda724c741498f60eded0970852c23efc
C36 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\bigint.py | 2582f3db7fcf04a14ff185557c59de2079a8dd70d126b9d887fb444631b0bf1c
C37 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\bigint.txt | ee14851646b2d5720de3608bb40efb1d14453bb13156475771de52391986f3b5
C38 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\boundary_cause.txt | 8274abfac14f8faea32f33225145b5adc72af86fef89a145222806305bac236c
C39 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\boundary_v2.py | 7da5ce05547a03d7d70c1bc79facbf4330c42e4bc4b2fd6647ebbb9a084c90d1
C40 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\boundary_v2.txt | 7b44200e3ab4972ffa647d8f2e49bd5cb6ef05a82f62aa96ab19fc550b0b7744
C41 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\smooth.py | fa1828f1813b75d5ea6ade116f952b197c0b17c7fc6d08713cbd01cbdf813901
C42 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\smooth.txt | f462b27c01d6cbe277d74c03002cb6ba7696b6ac4d09963c5e0b367a82a2e13c
C43 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\figure.py | df7e9e1dcf062a65791b6f202e1f6cb4361b95015068aeb8d8aa6880a8e2a6d9
C44 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\figure.txt | 4b42245f64fea805b1bef971320a08650527a08d87cd87d0d936db7d60bf29d6
C45 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\folds_boundary.png | 5cdb5115f4802c12e1f94202ea14ce7f88e6b8d7ea71bd2461e0fdcff7be122d
C46 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\trace.py | b5308c4de3cac60f791939ec6e7f15d06436021141126de5625147d24c8a001d
C47 | sha | T5\cl_mainline_private_20261226\dg_r9_audit_1227_01\records\trace.txt | 8096502c3523af792b9a2cd6e0229efe48998c0e00b845e5332d7c67f7161406
C48 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.txt | e5cc1661b790058f460bb18bcc7f2a32d0affc3b4508a524e7f2dd8c91d48fd4
C49 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r2_THREE_TABLES_2.txt | 1e8025d6b74b1a00f0bd42b9421ce9163ede97bd9f3ec3040542d5af3d0167c7
C50 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_CODEX_MENU_SCALE_20261227_2.txt | 1ac2473051336b7252614b208220e15c4d5cf92c6c4cea538f467af4d3613087
C51 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 86 | contains "def greedy(P, k):"
C52 | line | T5\cl1329_keyan11\b2_1226\null_core.py | 133 | contains "reps = greedy(T, NREP)"
C53 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 292 | contains "s_[te] > ch['tau']"
C54 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 298 | contains "K5.select_joint3(cs, tol)"
C55 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 300 | contains "K9.select_s(cs, tol)"
C56 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 201 | contains "ph[mb] = pred(Z.model_key(a, b), alpha, tr[mb])"
N01 | nocode | 本轮科学意见的范围、未执行事项与核对方法
N02 | nocode | 原创手算、条件性科学建议与论文解释范围
```