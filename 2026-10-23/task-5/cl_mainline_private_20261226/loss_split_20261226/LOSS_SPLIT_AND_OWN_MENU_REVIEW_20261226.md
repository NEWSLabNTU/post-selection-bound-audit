# 主线总表（六）科学补记　看过未来几乎总能换好，选中本窗动作究竟多知道什么？

Tier 1 - 内部科学复核。若用错误判据给机制定性，会把对照欠拟合当成新信号。更正途径是保留实收表和反例，在放行前收窄补充问题。〔[N01]〕
Action: none

2026 年 12 月 26 日，主线总表（二），供负责人原账户内部讨论。接[总表（六）](../../cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md)、[上一版科学补记](../what_transfers_20261226/WHAT_TRANSFERS_REVIEW_20261226_r2.md)、[本轮判断](../../cl_mainline_threeway_20261226/JUDGEMENT_CODEX_LOSS_SPLIT_AND_CLAIM_20261226.md)及[机制提议](../../cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_OWN_MENU_INFORMATION.md)。下文分清两个同号补页。〔[C01] 7–13，[C02] 5–25，[C34] 9–15，[C46] 9–14〕

## 一　我的建议

**同意改正文顺序，反对按机制补页 02 第四节给“信息”下结论。** 最能改变论文判断的是三件事。〔[C01] 9–13、25–47，[C02] 40–51，[N01]〕

1. 第一项审计先写“有多少窗能换好、随便换一次会怎样”。我上次把损失下界放得太靠前，现移附录。计数仍不能替代金额。NDPNet 有两个方向可以直接定位全部损失，六方向可证明的比例也可提高到 **至少 68.00%**。〔[C05] 20–38，[C29] 102–112，[N02]〕
2. 第三项审计把本窗、借菜单和直接修正并列。最醒目的是**同样胜过借菜单，三格中只有 Wayformer 对主对照 CG 的全窗配对带也在零以上**。AutoBot 的 81.9% 随修正臂而变。〔[C06] 72–88，[C09] 3，[C29] 55–61、80–86、113–119〕
3. 两套合成数据对补页所有核心回归读数完全一致，其中一套用先验本身就能重建选中位移。继续保留第五版四项及补充 01。最值得讨论的窄增量，是借菜单也沿用 S 的参数时，优势还剩多少。回归若单列，问题限于指定预测规则的折外误差。〔[C02] 25–60，[C03] 38–84，[C04]，[C31] 5–40，[N02]〕

**时序影响解释。** 台账 21:32 条仍写贡献句待定。负责人 21:42 同意冻结预测器的边界，21:51 条记录备忘已改，MTR 增补一行，机制提议待定。此处以负责人原文判权限，以台账判讨论先后，未另行核备忘正文。〔[C07] 2，[C08] 2–4，[C09] 3–4，[C46] 4–15〕

## 二　第一项审计　正上界、随机一次和可用选择

### 2.1　正文能放的表

以下是 WOMD 原生首选的三秒 ADE。减小误差为正，单位 mm。先对可替换场景与训练实例等权，再在该菜单内等概率取一次合法单换。计数的单位是场景与拟合的组合，三次训练共用场景。不是把所有候选堆在一起等权。〔[C13] 144–160、665–679，[C14] 141–160，[C17] 103–117、210–211、312、431–432、552–553，[C28][C29]〕

|模型|存在严格改善的单换|均匀一次改善概率|成功时平均改善|未改善时平均改善，含平手|均匀一次净改善|另列全 5,858 窗净改善|
|---|---:|---:|---:|---:|---:|---:|
|AutoBot|14,902 / 14,916|50.52%|+18.691|−22.240|−1.560|−1.324〔[C29] 45–54〕|
|Wayformer|本次汇总未见|50.03%|+15.082|−17.814|−1.357|−0.752〔[C29] 77–79〕|
|NDPNet|9,740 / 9,741|49.56%|+11.231|−14.911|−1.955|−1.084〔[C29] 102–112〕|

**新增的可核读法。** 令 $X$ 为这次随机单换的改善，$f=\Pr(X>0)$，$V=E[X_+]$，$U=EX$。成功和未改善两侧的条件均值即 $V/f$ 与 $(U-V)/(1-f)$。三格中，未改善一侧的平均损失都更大。这解释了改善次数接近一半而平均变差。它没有指出哪一次会成功。〔[C13] 156–159，[C28][C29] 45、77、102，[N02]〕

原英文第 55 行把非空菜单的改善概率与空窗记零的全窗金额挨着写。若用全窗，相应概率依次是 42.88%、27.73%、27.47%。正文优先统一用非空菜单，末列仅供与总表核口径。Wayformer 的计数输出受模态字段可用性制约，未见该行不等于没有改善动作。〔[C01] 55，[C13] 665–689，[C29] 45、77、102〕

**“几乎总能找到”是实测事实，不能从候选多推出。** 每窗一半候选赚、一半亏，与一半窗所有候选赚、另一半窗所有候选亏，都给出 50% 的边际成功率，存在改善的窗占比却为 100% 和 50%。不引入候选独立性。事后有改善动作、跨拟合能照搬、在不知道未来时能识别，是三个不同问题。〔[C01] 31–35，[N02]〕

### 2.2　附录应保留的金额结论

令 $m_j$ 为目标训练实例 j 最好的强制单换改善，可为负，$h_j=(m_j)_+$，$b_i=1\{m_i>0\}$ 表示来源 i 看过未来后是否出手。F 照搬同一次替换，D 匹配位移，P 匹配轨迹。三种做法沿用同一来源出手决定，出手时均从目标的真实单换里选，空菜单各项为零。〔[C05] 20–30，[C15] 569–598，[C16]〕

对每方向 $i\to j$，三法共同的前两项为 $G_{ij}=E[(1-b_i)h_j+b_i(-m_j)_+]$。余项为出手后所选单换相对目标强制最优的差额，逐窗非负。因此 $G_{ij}\le U_{ij}=H_j-\max(F_{ij},D_{ij},P_{ij})$，这里各字母均指全窗平均改善。来源出手而目标所有候选都亏时，余项仍可能大于零。平手目标的强制最佳为零时，分歧的金额可为零。〔[C05] 22–38，[C15] 576–598，[N02]〕

**先比次数。** AutoBot 三颗分别有 5、6、3 个非空菜单没有严格改善。一个窗若三颗意见混合，产生四个有向分歧，故分歧在 12 至 56 个之间，共 29,832 个方向窗。NDPNet 只有 06 有一个此类窗，所以 19,482 个方向窗中有四个分歧。〔[C17] 103–117，[C29] 47–54、104–112〕

**再比金额。** 即使用最多的分歧数，两项合计若要占损失一成，每个分歧平均也需承担至少约 2.753 米和 26.404 米。若假定分歧的平均代价不超过各自可替换窗平均 H 的十倍，其占比才有 3.22% 与 0.25% 这两个向上舍入的上限。旧松界对应的 17.75 米和 128.67 米是尺度演算，没有证明这些均值能实现。不能把十倍假设当作已测上限。〔[C01] 26–29，[C28][C29] 52–54、109–112，[N02]〕

**NDPNet 可免去十倍假设。** 在两批汇总共用原生首选误差、替换键、严格正号及场景权重的口径下，07 和 08 在每个非空菜单上都出手。07→08 的损失 31.595 mm、08→07 的 29.280 mm 全是选哪一次单换的差额。照搬到 06 时，两个来源都出手，故 $G_{07,06}=G_{08,06}$。〔[C13] 144–151、665–675，[C15] 569–598、647–653、697，[C17] 104–106，[C18] 570–577，[C29] 108–112〕

$$
\bar G\le\frac{U_{06,07}+U_{06,08}+2\min(U_{07,06},U_{08,06})}{6}
=9.613208\ldots\ \mathrm{mm}.
$$

六方向平均 $H-F=30.048870$ mm。出手后的选择差额比例下界由 51.268% 提高至 68.008%，保守写至少 68.00%。这是已评样本的金额比，未给总体置信下限。若两批输入、定义或支持不一致，就撤回这一步，退回原表内界。没有为此打开逐窗记录。〔[C18] 570–577，[C28] 31–60，[C29] 103–112，[N02]〕

这组量描述看过未来的来源赢家能否搬到另一颗。它不能回答 S 是否挑对了出手窗。AutoBot 的 S 出手率为 85.1%、75.1%、70.7%，NDPNet 为 73.8%、21.5%、35.5%。实际门仍有大量取舍。〔[C29] 51、108，[C03] 40–47〕

## 三　第三项审计　同一先验设计下，哪条对照真正改变判断

表中借菜单记作 B借，指速度匹配的另一场景提供替换位移，仍在受体场景打分，按原臂另行调参。不同于换误差目标后择优的供体比，也不同于跨训练实例复制赢家。全窗与总表每可替换窗另列，均不移用对方的参照。〔[C05] 78–89，[C06] 23–38、72–91，[C10] 273–303，[C19][C20] 368，[C24]〕

|WOMD 全窗，mm|S−B借|S−CG，主对照|S−N6，登记 W2|CG−B借|N6−B借|
|---|---:|---:|---:|---:|---:|
|AutoBot|6.672 [4.918, 8.500]|2.309 [−0.318, 5.211]|1.209 [−0.574, 3.071]|+4.363|+5.464〔[C29] 55–61〕|
|Wayformer|1.499 [0.856, 2.147]|0.983 [0.391, 1.577]|1.445 [0.828, 2.086]|+0.517|+0.054〔[C29] 80–86〕|
|NDPNet|0.393 [0.027, 0.761]|0.291 [−0.065, 0.647]|0.503 [0.092, 0.909]|+0.102|−0.110〔[C29] 113–119〕|

每个方括号是该列自身的配对名义 95% 带，端点向外取。末两列以全精度点值相减，没有直接的配对带。NDPNet 的 N6−B借 为负，CG−B借 为正。Wayformer 的 N6 接近 B借，不能据此说直接修正一族都接近它。三个域内结果各自判断，不能凭一格过零、一格没过零推断架构间差异显著。〔[C17] 245–252、363–370、493–500，[C28][C29] 55–61、80–86、113–119，[N02]〕

**撤掉“直接修正拿走八成”的机制读法。** 任取一条修正臂 R，有 $(R-B借)/(S-B借)=1-(S-R)/(S-B借)$。AutoBot 对 N6 是 81.89%，对 CG 是 65.39%。对应 Wayformer 为 3.62% 与 34.46%，NDPNet 为 −27.94% 与 26.04%。这是带符号的相对位置，可出区间、可因分母小而失稳。把 S 写成在修正之后又加一次替换会改变实验。第五版第 48–53 行另定义了真正的叠加。〔[C01] 41–47、59，[C03] 48–53，[C29] 61、86、119〕

即便只做端点投影，AutoBot 的 N6−B借 下端约为 1.847 mm，而 CG−B借 的为 −0.293 mm。前者由两条边际带同时覆盖推出，若仅接受各自名义 95% 覆盖，联合保证按并集界计为至少 90%，不称直接 95% 配对带。投影含零也不能反证真实差为零。〔[C01] 47，[C29] 56–60，[N02]〕

**五模型八格的边界。** 总表保留 W4、W2、W1 和原尺度。WOMD 已收四格 W2 原带上端低于各自参照，包含跨零、正、负三类结果，DenseTNT 保留 K6 的 P1 例外。AutoBot nuPlan 留出 W2 为 3.794 mm，两种带均高于零且含 3.185 mm。Wayformer 与 MTR 的 nuPlan 留出本件无新获准结果。三格借菜单结论只管这三个 WOMD 格。〔[C06] 23–39、72–91，[C08]，[C42] 9〕

原开发规格 E7 和 K6 的联合读法仍保留。E7 单项有利、K6 未达到同一要求，不能把三格借菜单差都正倒推成当初全组判定通过。原生事后上界、校准菜单上界与决策增益也分开写。〔[C01] 20，[C21] 77、100–105，[C22] 27–35，[C03] 79–84〕

## 四　机制补页 02 的核心检验为什么失效

### 4.1　两种世界在整张拟报表上相同

沿提议，$u=y-C$ 是待修正误差，$p=p_S$ 是 S 的预测修正，d 是本窗、b 是借菜单在同一 p 下打分第一的位移，均在过门前取。按两轴分别校准 p，再给整段 d 或 b 一个线性系数。下面用无截距实现，每个例子重复 30 帧，长度单位 mm。是对判读的反例，不拟合任何一个真实模型。〔[C02] 25–32、42–50，[C03] 27–36，[C30] 6–54〕

每折穷举四个独立等概率符号 $x,r,s,t\in\{-1,1\}$。设 $p=(x,w),\ d=(xr,0),\ b=(xs,0),\ u=p+d$。每份菜单有一个合法动作即可。可在同速场景中用互换 r、s 的场景提供 b，两者相同处换另一份同值副本。此处只检验已选向量所含的信息，不声称重建真实供体生成链。〔[C30] 11–32，[N02]〕

- **甲取 w=r。** 此时 $d=(p_xp_y,0)$。只看 p 就能写出 d 和 u，任何依赖 d 的规则都可以改写成仅用 p 的规则。两轴各乘常数的基线却没有乘积这一项。〔[C30] 11–23，[C31] 6–10，[N02]〕
- **乙取 w=t。** 给定 p 后 r 仍未知，$u_x$ 有两个可能值。看到 d 就能唯一确定它。乙确实多带了一条关于 u 的信息。〔[C30] 11–27，[C31] 11–15，[N02]〕

从甲换到乙，每行只可能同时翻转 p 与 u 的纵向符号。两轴分开回归所用的逐行内积、分数、实际距离和所有范数不变。因而固定任一组场景权重，拟合和评分都分不开这两个世界。增加样本、改用提议里的范数加权或提高重抽次数都不能修复这个反例。〔[C30] 28–54、68–95，[C31] 7–15、31–40，[N02]〕

|同一套 80 个合成场景，五折，20,000 次场景配对重抽|甲和乙的点值|两边相同的合成 95% 带|
|---|---:|---:|
|本窗系数|1|[1, 1]〔[C31] 34–37〕|
|本窗系数减借菜单系数|1|[0.7797, 1.2205]〔[C31] 38〕|
|加入 d 后折外 ADE 降幅|1 mm|[0.9480, 1.0299]〔[C31] 39〕|
|加入 d 的降幅减加入 b 的降幅|1 mm|[0.9312, 1.0437]〔[C31] 40〕|

两套数据甚至有相同的本窗减借菜单实际差，强制替换为 +0.437016 mm，共用零门槛后为 +0.309017 mm，而平均预测分数之差为零。故即使把第四节第一行加严到“回归方向、配对毫米、两版权重全部通过”，仍会误判甲。补页作者的七个世界是有用的测试集，未覆盖这一种失配。〔[C02] 34–38、44，[C31] 7–15、31–40〕

### 4.2　另外三行也没有一一对应的解释

|试验|合成结果|对读法的影响|
|---|---|---|
|令乙的 $u=p-d$|本窗系数 −1，折外仍改善 1 mm|信息的方向和是否有信息是两问。当前 S 未必利用得好。〔[C31] 16–20〕|
|令乙的 $u=p+p_y d$|两系数和两项额外降幅均为零，交互规则能准确还原 u|线性项没检出，不能写“更合身就足以解释”。〔[C31] 21–25〕|
|改变两种位移剩余尺度|本窗系数 2，借菜单 0.792。折外 ADE 分别改善 0 和 0.600 mm|大系数不代表更有用。范数加权后的方向也没救回这个排序。〔[C30] 20–22、65–67，[C31] 26–30〕|

两侧系数相似还可能是共用先验的非线性、位移相关或精度不足。线性系数等于将位移及误差各自对指定基线取残差后的内积除以位移残差平方和，既依赖分母，又依赖基线。把甲中的乘积加回基线，d 的剩余方差为零，系数变成不可识别，不能填零。乙仍可受益。这里的乘积只说明缺项有多简单，未建议把它作为万能校准。〔[C02] 44–49，[C30][C31]，[N02]〕

**可保留的最强正句。** 在预先指定的两轴线性校准之外，加入本窗所选位移，在未参与拟合的场景上比只用该校准、也比加入借来位移的版本更能降低 ADE。只有两项实际折外差都支持时才这样写。系数有助解释方向。即使成立，也没有分开“先验的非线性再表达”和“先验以外的新信号”，更不能推及未选候选、整份菜单或原 S 的利用率。〔[C02] 25–32、49–51，[C03] 84，[N03]〕

## 五　如果只能留一个增量，我会比较什么

**优先保住同一 p 下的借菜单赢家 b，但不照现稿给回归判因。** 负责人同意的四项和五行不改。下面是供讨论的选择，不是执行单。若没有额外同意，就按第五版和补充 01 的界限写“现有比较未区分原因”。〔[C02] 5–21、51，[C03] 79–84、168–171，[C04][C09] 3–4，[N01]〕

### 5.1　一个中间点就能分清比较里换了什么

记 $V(M,\theta)$ 为在菜单 M 上按参数 $\theta$ 实际执行后的平均改善，含关门和无供体时的原回退。自有菜单记 O，借来菜单记 B；$\theta_S,\theta_B$ 分别来自两臂原调参，含岭强度、尺度、门槛。现有差只给了对角两格。〔[C10] 118–138、273–303，[C05] 80–89，[N02]〕

$$
V(O,\theta_S)-V(B,\theta_B)
=\underbrace{V(O,\theta_S)-V(B,\theta_S)}_{\text{固定 S 参数，换菜单}}
+\underbrace{V(B,\theta_S)-V(B,\theta_B)}_{\text{固定借菜单，换参数}}.
$$

**只缺中间那一个量。** 在同一个 $p_S$、同一门槛下给借菜单打分，按它自己的分数决定是否出手。相同门槛允许不同出手窗。把两臂都限制在 S 已经开门的窗，会改成另一个问题。第一项包含出手和赢家的变化，第二项含重新选参和抽样误差，符号不限。原配对总差照报。〔[C10] 118–138、245–254、283–303，[N02]〕

- 若第一项大且为正，换菜单在这套固定规则下有实际代价。不能进一步认定是额外误差信息。〔[N02]〕
- 若优势主要落在第二项，就不能说原来的差主要来自固定规则看到的候选。两项反号时列金额，不算贡献百分比。〔[N02]〕
- 这是沿 S 选参的一条路径。S 的参数为本窗训练，不能称两侧中立的最优规则。若用另一条路径做敏感性检查，应另列，不能在看数后选更大的路径。〔[C10] 273–303，[N02]〕

**与“合身”最接近的无门描述。** 在有供体的可替换窗上令 $L$ 为三十帧平均二维距离，$Z=L(p-b)-L(p-d)$ 为先验所见优势，$Y=L(u-b)-L(u-d)$ 为同一对位移的实际优势。两个差都可以配对，正数均偏向本窗。三角不等式在 p 与 u 两端、以及 d 与 b 两端各用一次即得〔[C02] 25–30，[C03] 27–36，[N02]〕

$$
|Y-Z|\le 2\min\{L(u-p),L(d-b)\}.
$$

例如 $Z>2L(u-p)$ 时实际排序同向。这个条件要看到误差，不能用来开门。$Y-Z$ 也不能命名成“额外信息”，甲中平均 Z 为零、平均 Y 已经为正。第五版的 $q_{\min}$ 是到 $p_G$ 最近的位移距离，不能拿来代替这里的 $p_S$。〔[C03] 33–36，[C04]，[C31] 6–9，[N02]〕

### 5.2　若仍研究线性校准，放行前应先解开的四个问题

1. **外折泄漏。** 测第 a 折时，不能直接拿其余四折各自最终的折外赢家来训第二层。第 g 折的最终预测可能已学过 a。合成例只改 a 的响应，g 的特征从 0 变 1；排除 a 与 g 后保持 0。沿原程序的外折 a，训练行用同时排除 a 与 g 的修正、先验和两种赢家，测试行只排除 a。岭强度、尺度选择全留在 a 的训练侧。u 的符号是程序残差的相反数。这是新增拟合的风险，未发现既有首读发生这类泄漏。〔[C10] 160–173、184–215、235–254，[C03] 27–28，[C31] 44–46〕
2. **平方和不够重算 ADE。** 交叉乘积能重解最小二乘。固定 $p=(0.5,0),d=(1,0),b=(-1,0),u=(1.5,z)$，z 全为 1 或一半为 0 一半为 $\sqrt2$。两者设计和响应的回归内积一致，从 p 改为 p+d 的 ADE 降幅却为 0.4142 和 0.6589 mm。若带针对已拟合规则，就固定折外得分作场景配对重抽，明说条件范围。若每抽重拟合并重算 ADE，需另证同次评分内有足够信息和资源，不能许诺几个平方和就够。〔[C02] 30–32，[C31] 41–43，[N02]〕
3. **分母与可比性。** 分颗分外折拟合，两种扩展和只用 p 的基线在同一可比较支持上算误差。主报基线减本窗误差、借菜单减本窗误差，再按原场景配对。无供体、零范数、秩不足分别记明。归一化版若基线权重也随 d、b 改变，须分别列出它们，避免把基线变化计入菜单差。帧、轴和三颗都不当成独立场景。〔[C02] 27–32，[C03] 25–36，[N02]〕
4. **性质 16 与 17。** 保留 16 的目的。核供受体身份、折、参数、赢家键、位移向量与符号、实现金额；等收益不同位移也要分清。参考代码的最终选择序号只在开门后填，原中间数组随后释放，另调的 Sdonor 不能直接顶替 b。17 可作构造检查，不能要求某个有限样本区间含零来证明判据正确。让甲乙都通过原表的数值条件，且解释仍能区分“线性改进”和“信息识别”，才是应有的读法检查。〔[C02] 53–60，[C10] 124–138、245–254、288–303，[C30][C31]〕

上述是针对所引参考实现的纸面意见。四格的实际树、字段、先验和选参可获得性仍按各自原件核，不能从一个副本推出全格零成本，不能把两项拟议性质变成第五版其余工作的放行条件。〔[C03] 160–171，[C10][C11][C12]，[N01]〕

## 六　给统筹的纸面核对　区分两份补页 02

**MTR WOMD 多算一行已获同意。未找到已点名、能同时给出两臂同层点值的另一张主表。** 事先页第 19 行与补页 01 的可用颗规则没有指定这样的表。原八列含 S_S0、W1、W2、W4 等，没有 Sdonor。表名清单也未直接列出两个逐臂字段，表名本身不足以判定表内字段。现有代码能定位的是同层数据来源。〔[C08] 4，[C34] 11–15，[C35] 19，[C36] 20–21，[C37] 7–8，[C40][C41][C43][C45]〕

- **可行口径。** 通过可用性检查时，F_statistics 原程序保留逐臂相对原生 S0 的总改善，S|F0 与 Sdonor|F0 各有对应项。choice 是序号。原始联合汇总未因此获得两个总量向量。未过门不能按零补。〔[C38] 77–82、458–461、535–540，[C39] 190–199、367–378〕
- **建议将 MTR 补页第 14 行的核对对象写准。** 在同一支持、同一颗集合、同一基线和权重下，先按场景作差再平均，与同源两臂分别平均后相减进行核对。全窗 S 一侧再与同口径 S_S0 核对。可替换窗另算，不能用全窗主表充当第二份证据。带按原同抽配对差计算。此为同源代数校验，不宣称独立复现或两行均与首读主表核符。若原文要求独立表且未找到，应保留缺口并由管辖方澄清，不能悄悄放宽验收。〔[C34] 13–15，[C35][C36][C37][C38][C39]，[N01]〕
- **时序。** 统筹行政件记载 06 于 20:32:27 开读，21:15:18 见主件封存，21:29:46 退出。MTR 增补在此后，作者声明未见读数。可称在作者见数前提出的补充分析，不称开读前原登记。这里没有 MTR 科学结果。末句“原因由机制读取的补充 02 回答”宜撤回，后者仍待决定且不能判因。〔[C34] 25、29，[C42] 9，[C46] 12–14〕
- **DenseTNT。** 原脚本有该比较的生成路径，普通输出只有受限文件标记。现有证据解释了为什么这份汇总看不到该行，尚不能证明受限文件中该行完整可用。无需为看不到数据造模型解释。若原保管端在原权限内向本人核交，则同列任何方向。这里不取值、不转交。〔[C08] 3，[C13] 586–599、748–749、811–832，[C17] 569，[C29] 121，[C46] 13〕

## 七　可直接采用的英文及翻案条件

**审计一。** 以下两句均按可替换窗。比例与损益同一分母。〔[C29] 45、51、77、102、108，[N03]〕

> With the future observed, at least one swap reduced top-1 ADE in 14,902 of 14,916 eligible scene–run pairs for AutoBot and 9,740 of 9,741 for NDPNet. Choosing uniformly within each eligible menu reduced error about half the time for AutoBot, Wayformer and NDPNet, yet increased mean ADE by 1.56, 1.36 and 1.96 mm, respectively. Hindsight availability alone leaves open whether an improving swap can be identified at prediction time. 〔[C29][N03]〕

**审计三。** 逐格写对照，保留修正一族与原 W2。〔[C06] 72–91，[C29] 55–61、80–86、113–119，[N03]〕

> In all three WOMD comparisons with paired estimates available here, selection from the scene’s own menu outperformed selection from a speed-matched donor menu. Against gated direct correction, the paired 95% interval for the selection advantage lay above zero for Wayformer and included zero for AutoBot and NDPNet. For AutoBot, the estimated advantage was 6.672 mm over the donor policy, 2.309 mm over gated direct correction and 1.209 mm over N6. 〔[C29][N03]〕

**贡献句。** 依负责人决定，我撤回上一版“matched pre-query information”的写法。用同一先验设计、各臂分别调参、候选输出可见性不同三个限定。〔[C05] 128–138，[C07] 2，[C08] 2，[C09] 3，[C10] 210–227、273–301，[C46] 11〕

> With the trajectory predictor frozen, we compare agent selection against matched-prior, one-forward-pass corrections of the original prediction. The policies share a decision-time prior design and are tuned separately. Selection additionally evaluates forecasts under candidate swaps. 〔[N03]〕

若保留优先权判断，限一句 “To our knowledge, no earlier study of agent selection for trajectory prediction has compared these two uses of a matched decision-time prior with the same trajectory predictor held frozen.” 本件未新核两篇待取全文，不将其训练方式当成已知。若出现同口径先例，撤掉优先权句，实证比较仍成立。若后续任一格借菜单差反向，撤回跨格同向概括；若带含零，点值与不确定性分开写。〔[C01] 61–75，[C05] 116–138，[N03]〕

## 八　复核位置、底单与边界

- **第 0 步。** 本轮来稿、第五版及有效补充、前稿和总表六件分别核对相邻通过回执、收件摘要及本机原文。MTR 纸面补页和行政记录另核。未见来件身份冲突。MTR 第 14 行有核对对象缺口，保留原文待澄清。〔[C26][C27] 4–35，[C32][C33] 4–17，[C44][C45]〕
- **前提。** 第一、三、七节用 [C01]–[C09] 及[台账定位](records/ledger.md) [C46]。第二、三节取 [C13]–[C18] 和[原表复算](records/counts.txt) [C28][C29]，三格十八个照搬方向、九个配对差及六项相对位置。第四、五节用 [C02]–[C04]、[C10]–[C12] 及[合成结果](records/witness.txt) [C30][C31]，五个构造、二万次配对合成重抽、等平方和例与外折依赖例。第六节按 [C34]–[C43] 核题名、字段和程序，未验任何封存数值。原规格与前次证据 [C19]–[C25] 只作判读背景。〔[N01]〕
- **验收范围。** 本轮是科学审阅，没有交付可启动程序或新增执行端性质。脚本与逐项输出成对绑定。实际数按未舍入值运算，反例的正确值见第四节与脚本的显式预期。未运行用户的七个合成世界，未用真实数据拟合新回归或计算新策略。〔[C26]–[C33]，[C44][C45]，[N01]〕
- **调用扫描。** [本线程底单](records/scopelog.txt) 源自本轮自身记录第 11307–11699 行，共 54 次调用。第 11684 行命中 del 是对参考代码内存释放语句的文本定位。工具内部与截点后调用不在扫描内，后续限纸面核引、生成内部稿及按设计读取所绑原件的本机核验。独立的权限探针在 Windows PowerShell 加载阶段被策略拒绝，已停在[首份记录](records/make_probe.txt)，未换路执行。本稿未改台账、未接站、未发令，未打开逐窗件、标签、保管私件或封存判断，未外发或调用付费咨询。〔[C47][C48][C49][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 机制补充 02 是提议，第五版四项仍据本件。〔[C03][C02]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md 门和距离按原补充，未被提议取代。〔[C04]〕
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 低速规则的母件，与相邻补页并用。〔[C35]〕
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md 可用颗数的读法仍引用本件。〔[C36]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_LOSS_SPLIT_AND_CLAIM_20261226.md | 3df88f4a3159a9d0ee4bf9341db754ca3e0f3342c47a67fd59d9fdbb6e387a64
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_OWN_MENU_INFORMATION.md | 9d97d5f397963bb241e8735e0e227ce85bc4579557a65b57c58d0b845e32c2f4
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C05 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\WHAT_TRANSFERS_REVIEW_20261226_r2.md | 4a90388971ca79582f557f249f0b3edf66a22bb19defa8b5c4e27bbb86ffbb1e
C06 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C07 | sha | T5\cl_mainline_n6_method_check_20261223\OWNER_N6_1043_20261223.txt | a0320626c6ad7c8b0cec6c01ec7067de0d5e0aa2b9e5d5cc9f2c1cf3e2d0ff70
C08 | sha | T5\cl_mainline_owner_20261226\OWNER_CLAIM_DENSETNT_ROW_AND_MTR_ROW_2142_20261226.txt | b487d69bb9f3bfb0375aff466fbc36ac4c3b4a1e9b37c94ae39bb5f28a6fd7b6
C09 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C10 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C11 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C12 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C13 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C14 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C15 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C16 | sha | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463
C17 | sha | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 99aba69998f8237f10df7fe2fa059f3ce5e57e204dba579ffd846605359b0715
C18 | sha | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 34f5fe497fe12cc4e63e25f1e32cc34ada0b40d80246b9d53ca44d02d6da23d4
C19 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C20 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C21 | sha | T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md | bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254
C22 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C23 | sha | T5\cl_mainline_meeting_20261223\SUPPLEMENT.txt | 78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C25 | sha | T5\cl_mainline_private_20261226\transfer_review_20261226\records\science.txt | b4ebde821ace15a57c9cb8cffcf21b0b94dbdd623cf2b925a813138bcdf63c46
C26 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\intake.py | 331cacd7210730c1316b0c046a1babb2d05c317956ffa75072fd3408581dadf1
C27 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\records\intake.txt | e94fb215acf414c7920d271ce523ab35b40116a6034025778c565e8fa3c6b3dd
C28 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\counts.py | 537afa84fda1bf2f507f6712fa2550c08589c555363dcf444314c179400ef924
C29 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\records\counts.txt | 93b4263f7d989c504f5b9f8cae49fc25de2dd6a234fea53b85682978185ad10a
C30 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\witness.py | 9245e104848102c2080a7f89f2c707253d03c544d70e0bfa8517854eb895362f
C31 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\records\witness.txt | 61080e037b7d94ce8e14950d7ec6404e5074aed1ed02e950e9cd0d1e73f5323c
C32 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\paper_links.py | c96ef92044e7b596a9fae764e30ec9acf4f69eddaf2e8b6ad733251ecec585f8
C33 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\records\paper_links.txt | c81a48f2f1f11ebdb234fae6bcd2a0ded2863d22fac07c33e54a30a6fbf1004d
C34 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md | eecf4388106061f0e83c170106333822b23ad78bafbb2a77c74d810932cf4847
C35 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C36 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fields31.py | 9afe86357372a422dd013dca13798efc6e5d9b4ae5d1f3ebab5d214d6af74649
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_statistics31.py | b8e171e34b6cf5364dd5328801a6bd03437653ebcdd9bc5c36acdbd20db57646
C42 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_AFTER06_20261226.md | 106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\TABLE_NAMES31.txt | b522eeaf1a17f8fd7099d1b33296f46ead9ba06c8af8e47efcb126f0ba948b66
C44 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\paper_sources.py | ab0e446fd1cb9e0bda37045db8d68f93baa701eabe12a2655c6091393715967a
C45 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\records\paper_sources.txt | 848f0f28799ad67e5cd9dd45a09e9e186d68b78ae184d4e214c4cc8b1fc01f2e
C46 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\records\ledger.md | 962f9d6006dbef5eaef356eb91e18c47c31f26ff0903a689a9f251e86219ff74
C47 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\scopelog.py | 52ed92180e3b3cf659427860b80422b04a142efa2d58237ac5cd4d078e704dff
C48 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\records\scopelog.txt | f12d80432aad825b3ecc9f1ad1db522519a938d3711179c56775b45a1f37d896
C49 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\records\make_probe.txt | a46dbab9894b2f27db347e889c99149b1bbda722204a1e3ed63a2564935a4ba3
N01 | nocode | 研究判断与内部使用范围，不授予许可。
N02 | nocode | 数学推导、合成例与适用条件。
N03 | nocode | 论文措辞及竞争解释，非登记终点。
```
