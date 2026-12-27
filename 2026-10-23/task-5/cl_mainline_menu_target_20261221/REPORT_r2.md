# 换入者、出手门与输出修正的价值

Tier 1 - 论文解释与下一步研究建议。供负责人讨论，未签发实验、受限取件或重读许可。
Action: none

2026 年 12 月 21 日，按 cl635_skills_release_active 及 research-core、research-analysis 复核。只用已交付的汇总、原登记、程序和既有行政回执。未连接计算服务器，未打开逐窗件、真值、私表、封存件，未调用外部模型。以下增量均为复算、推导或反例，没有新增正式模型读数。[C35][C47][C158][C170][C340][C425][C426][C427][C428]

本版替代初稿。初稿在 Wayformer 表格中把来源标记放在相邻栏，未通过检查。本版把代码出处补在相应单元格，数字和判断未变。[C350][C429]

## 结论先行

**第一问有一个比均值更清楚的发现。** 在两颗旧探针各自的 2,061 窗内，至少 1,031 窗在最优删除位随机换入的条件平均表现差于只删不补。另一方面，从随机一名换入者扩大到全部换入者，按这项增量排序的前 515 窗至少承载 51.6% 和 51.2% 的增量。前一项固定最优删除位，后一项允许对每位换入者重选换出位。不能把后一项归给同一个固定槽位。[C338][C339][C340][C342][C427][C428]

**第三问要把调参也算进去。** AutoBot WOMD 的 S 比 M1 多 0.689 mm，比 CG 多 2.309 mm，均为点差。S 和 CG 共用候选参数网格，逐折分别选参数。即使被选轨迹恰好等于 S 的伪目标，差距仍可全部来自参数变化。更有辨别力的比较是把 CG 原有修正固定住，问只换成 S 的门，收益可能改变多少。[C47][C405][C409][C427][C428]

**建议采纳第七节的研究方向，分已有工件能支持的范围做。** 三个新模型主读优先。之后先查已有正式 K2 和描述臂汇总，再从 AutoBot WOMD 的选中动作开始。若拿不到原折的拟合输出，仍可做位移分层和部分界限。不得用评估真值重拟合来兑现“无标签”。[C59][C60][C170][C331][C346][C401][C405][C424]

## 一、随机换入相对只删不补，能断言到哪一步

### 1. 先校正证据和取整

CL197 是用 nuPlan 权重在 WOMD 做的探索性探针，种子 07、08。只比较同一批 L≥32 的 2,061 窗，场景等权。U1 为每位候选先在所有换出位取最佳，再对换入者求均值。U32 为每窗 100 次无放回抽 32 名后的最佳值均值。Uall 为完整菜单最佳值。后三者的换出位都可随换入者改变。原表给的是场景重抽的 95% 带。[C338][C339][C340][C341][C342]

下表单位为毫米。点值按最近值显示，区间一律从原表向外取三位小数。上轮含弃权的两条上端及 07 的一条下端向内取整，在这里更正。该更正不改变原判读。[C340][C400][C427][C428]

| 读数 | 07 | 08 | 证据 |
|---|---:|---:|---|
| 含弃权 U1−D | −0.217 [−1.322, 0.595] | −0.062 [−1.060, 0.722] | [C340][C428] |
| 含弃权 U32−U1 | +30.971 [27.747, 35.008] | +33.820 [30.762, 37.551] | [C340][C428] |
| 不含弃权 U1−D | −0.822 [−1.915, −0.017] | −0.884 [−1.874, −0.114] | [C340][C428] |
| 不含弃权 U32−U1 | +31.607 [28.375, 35.654] | +34.677 [31.603, 38.434] | [C340][C428] |
| 不含弃权 Uall−U32 | +8.689 [7.296, 10.398] | +8.867 [7.538, 10.515] | [C340][C428] |

### 2. 不等式正确，反方向不成立

以下均不含弃权。对一个窗口，令 \(D=\max_o D_o\)，\(o^*\) 是一个最优删除位。\(G_{oc}\) 是替换相对原生的改善。令 \(\bar e=L^{-1}\sum_c(G_{o^*c}-D)\)。逐窗有下式。[C339][C342]

\[
 U_1-D=\bar e+\frac1L\sum_c\{\max_oG_{oc}-G_{o^*c}\}\ \geq\ \bar e .
\]

右端余项是看过换入者并知道真值后重新挑换出位的好处。因此，样本内固定最优删除位的平均插入效应至多为 −0.82233 和 −0.88392 mm。参照是**知道真值后的最优删除**。相对原生，允许重选换出位的 U1 本身仍为正，分别为 49.263 和 51.287 mm。这里没有估计实际可部署的随机替换相对原生的损害。[C339][C340][C342][C428]

这条界还给出均值以外的结论。两颗 U1−D 的中位数为 −0.06894 和 −0.04360 mm，下四分位为 −2.24992 和 −1.95731 mm。由逐窗支配，每颗至少 1,031 窗的 \(\bar e\) 严格为负，至少 516 窗的 \(\bar e\) 分别不超过 −2.249 和 −1.957 mm。每窗先平均换入者。没有推出每窗过半对象有害，也没有证明两颗在同一批窗口上为负。[C339][C340][C427][C428]

对相同重抽行，该不等式仍成立。原带上端可作未知效应对应重抽分位数的保守上界，原带下端不能照搬。0.82 和 0.88 是样本平均损害下界的近似值，不能说总体损害至少这么大。[C339][C340][C428]

**可证伪性须分开写。** 设删除收益为 (2,1)，下面两张替换收益矩阵按行列出换出位、换入者。两表的 \(U_1-D\) 都是 +0.5，第一表固定最优删除位的平均插入效应是 −2，第二表为 +0.5。若将第一表的 5 改成 3，则 \(U_1-D=-0.5\)，\(U_{\rm all}-D=+1\)，固定最优删除位的两个替换却都比删除差。全菜单赢家完全可以来自另一换出位。[C427][C428]

\[
 \begin{pmatrix}0&0\\5&0\end{pmatrix}
 \qquad
 \begin{pmatrix}5&0\\0&0\end{pmatrix}
\]

你的负号预测可以原样计分。若 U1−D 为正，它否定的是“随机给一名换入者，即使允许事后重选换出位，平均仍输给最优删除”。它不能推翻固定最优删除位的平均损害。跨模型从 14 到 31 个槽位，两个最优值都可能上升，差值没有一般单调性。[C170][C339][C347][C427][C428]

### 3. 同一支持上，事后搜索的增量确实集中

不借用全体 5,949 窗的 H。设 \(X=U_{32}-U_1,\ Y=U_{\rm all}-U_{32},\ Z=X+Y\)。原表四分位数来自线性分位法。对 2,061 个升序值，三个分位恰落在第 516、1,031、1,546 位。因此任一变量最小的 1,546 项之和至多为 \(516q_{25}+515q_{50}+515q_{75}\)。用总和相减，得到最大 515 项之和的下界。[C339][C340][C427][C428]

| 最大 515 窗占该项样本总和的下界，向下截断 | 07 | 08 | 证据 |
|---|---:|---:|---|
| X，随机一名到抽 32 名 | 65.9% | 64.3% | [C340][C428] |
| Y，抽 32 名到全部 | 88.5% | 86.7% | [C340][C428] |
| Z，随机一名到全部 | 51.6% | 51.2% | [C340][C428] |

最后一行用的是 \(Y_i\ge0\)，故最大的 515 个 Z 之和至少等于按 X 选出的那 515 窗的 Z 之和，后者至少为这些窗的 X 之和。没有把两组前列窗口强行对齐。X、Y 对应已报抽样实现，X 可能有抽样误差。Z 消去 U32，直接比较完整菜单和随机一名。所有下界均为同批样本的代数界，已对刊出表末位留余量。能说搜索增量集中，尤其最后一段。不能据此推出最优删除位上的插入收益、W2 或全体 H 也符合相同比例。[C339][C340][C427][C428]

## 二、AutoBot WOMD 的同信息对照，到哪一项还剩多少

原研究的问题依旧是相同信息下的单对象替换相对已登记输出修正的增量。表中 V 为相对 C-eval 的改善，单位 mm，按三颗合并。区间属于各行自己的 V。最右列由未舍入点值相减，不能用前一列的带代替配对带。[C47][C344][C402][C428]

| 臂 | V | 原 95% 带，向外取整 | S−该臂 | 依据 |
|---|---:|---:|---:|---|
| C(F0) | 8.846 | [6.924, 10.760] | 7.768 | [C47][C428] |
| N1 至 N5 | 9.437 至 9.690 | 各臂分别见复算 | 6.925 至 7.178 | [C47][C428] |
| S_donor | 9.943 | [8.493, 11.377] | 6.672 | [C47][C428] |
| CG(F0) | 14.305 | [11.119, 17.249] | 2.309 | [C47][C428] |
| N6-1se | 14.889 | [12.726, 17.025] | 1.726 | [C47][C428] |
| **N6** | **15.406** | [13.006, 17.788] | **1.209** | [C47][C428] |
| M1 | 15.926 | [13.540, 18.282] | 0.689 | [C47][C428] |
| S | 16.615 | [14.385, 18.889] | 0 | [C47][C428] |

这张表值得进论文，但应分为原比较、同门同幅的方向对照、另拟合的策略、供体对照。S_donor 需要供体菜单，S 需要真实替换前向，二者不属于零额外前向的修正。M1 的合并点值在所列直接修正中最高。N6 已是有竞争力的参照，选择它比选择 M1 留给 S 更多增量，比选择 CG 留给 S 更少增量。不能说 W2 对所有合理参照都偏保守。[C47][C170][C344][C405][C428]

M1 固定 N6 的出手集合和步长，方向换成完整预测残差，模长为零时回退。M1−N6 已有配对结果 +0.520 [0.258, 0.780] mm。M2−C-eval 为 −16.603 mm。M2 保持数值阈值，但同时用供体预测重算投影符号和是否过门。该结果支持这一特定置换损害收益，不能推出所有有效方案都必须使用本窗的这一个残差预测器。[C47][C344][C405][C428]

### 一个可以从旧带推出的新界

S−M1 的直接配对带未交付。仍可利用同一组 20,000 行场景重抽的逐行恒等式 \(S-M1=W2+(N6-M1)\)。原联合程序对三个种子先在同场景平均，再对两个差量调用同一个矩阵和相同的行数。这里没有用独立性或正态近似。[C345][C402][C403][C404][C419][C428]

- W2 原 95% 配对带为 [−0.574, 3.071] mm，方向未定，原两项判读均为「丁」。本次推导改用同一文件中更宽的 AF，单尾比例 0.05/6。[C47][C404][C428]
- N6−M1 使用已交付的 98.75% 伴随带，单尾比例 0.00625。对线性分位数，每个方向严格越过各自端点的行数至多为 167 与 125。和越过端点和时至少有一项越界，因此每侧至多 292 行，少于每侧 2.5% 对应的 500 行。[C47][C402][C403][C404][C428]
- **若按原行计算 S−M1，经验 95% 百分位带必被 [−1.837, +3.277] mm 包住。** 这是两个端点的外包范围，至少 19,416 行在其中。它的上端低于原来的 \(\Delta_W=3.789281\) mm。外包跨零，不代表实际配对带必跨零，也不能把它当成新增正式区间、选择最强基线后的校正推断或推广到其他模型。[C47][C427][C428]

这个结论比只说点差 +0.689 mm 更有用。即使读者要求与该组输出修正中点估计最高的一项比较，按同批重抽和原效应尺度，仍不支持 S 比它多出一个预设幅度。对 S−CG 没有在这里得到同样的保证。[C47][C428]

## 三、伪目标的距离成立，怎样才能把“何时动”单独分出来

### 1. 看实际打分程序

对同一个合法窗口，以共同的 C-eval 轨迹为起点。记 \(\rho\) 为 30 帧欧氏距离均值，统一用毫米。S 所选动作的位移 \(d=y_{a^*}-y_0\)，S 的直接修正为 \(p_S=-\lambda_S\hat r_{\alpha_S}\)。打分时原生伪目标为 \(y_0+p_S\)，实现收益时两项均要带同一校准偏移。比较 S 与一条未校准伪目标会错位。记 S 出手为 A，写 \(V(x)\) 表示全体权重下以 C-eval 为起点施加窗口位移 x 的平均改善。[C170][C401][C405][C406][C407][C410]

\[
 s^*=\rho(p_S)-\rho(d-p_S),\qquad
 |V(Ad)-V(Ap_S)|\le b_S=E[A\rho(d-p_S)]=E[A(\rho(p_S)-s^*)].
\]

这条界正确。若 \(b_S<2.30939388\) mm，使用 S 的参数与出手集合直接修正，点估计必优于原 CG。它不能单独判定出手门贡献。两臂共用拟合程序、网格与同分处理，但 S 和 CG 分别选择 \(\alpha,\lambda,\tau\)。CG 按修正模长过门，S 按最佳预测改善过门。原件未给出两者逐折选出的参数完全相同的证据。[C47][C405][C408][C409][C410][C428]

反例取单帧一维，也可复制到每帧。起点为 0，真值为 3，两者全出手。令 S 的伪目标与所选位移均为 3，CG 修正为 1。此时 \(b_S=0\)，S 多赚 2，纯门差严格为零。单独看 \(b_S\) 再小也不能排除此情形。[C427][C428]

### 2. 第一种比较，冻结 CG 的动作，换到 S 的出手窗

令 \(G\) 为原 CG 门，\(p_G\) 为原 CG 在合法窗拟议的修正，含其没有出手的窗口。记 \(\delta=V(Ad)-V(Gp_G)\)，以及 \(\Gamma=V(Ap_G)-V(Gp_G)\)。这样 \(\Gamma\) 才是“对 CG 这条动作，换门有什么用”。它不回答另一条动作上的门效应。[C405][C408][C409][C427]

\[
 B_a=E[A\rho(d-p_G)],\qquad B_g=E[|A-G|\rho(p_G)] .
\]
\[
 \max(-B_g,\delta-B_a)\ \le\ \Gamma\ \le\
 \min(B_g,\delta+B_a).
\]

两次使用反三角不等式即可。若 \(B_a<\delta\)，则固定 CG 修正后换成 S 的门有正的样本净贡献。若 \(B_g<\delta\)，则仅换门不足以解释点差。如果区间覆盖零，应承认现有信息不足。界的两个半径只需要策略输出，中心 \(\delta\) 取自已交付给主线的含真值汇总。这是点值分解，没有新增置信带。[C47][C405][C427][C428]

### 3. 第二种比较，直接检验“看到菜单后会不会放弃一部分修正”

在同一合法支持上固定 S 的拟合参数和阈值，定义 \(H_S=1\{\rho(p_S)>\tau_S\}\)。由于 \(s^*\le\rho(p_S)\)，必有 \(A\le H_S\)。所以，同一参数和数值门槛下，菜单只能筛掉原来按伪目标幅度会做的一部分动作。它没有能力在幅度门明确拒绝的窗口反过来开启。相对另行调参的原 CG，没有这种嵌套保证。[C405][C407][C408][C409][C410][C428]

由此把 S−CG 分成三段，依次是替换轨迹偏离伪目标、菜单筛除、直接修正规则变化。[C405][C427][C428]

\[
 \delta=\{V(Ad)-V(Ap_S)\}+
 \underbrace{\{V(Ap_S)-V(H_Sp_S)\}}_{\Psi}+
 \{V(H_Sp_S)-V(Gp_G)\}.
\]

令 \(B_t=E[\rho(H_Sp_S-Gp_G)]\)，\(B_v=E[(H_S-A)\rho(p_S)]\)。则 \(|\Psi-\delta|\le b_S+B_t\) 且 \(|\Psi|\le B_v\)。如果只保存 S 侧数据，仍可能判断菜单最多筛掉多少位移。若 \(B_v=0\)，这个机制在该规格下没有净贡献。如果 \(B_v\) 很大，也不能证明筛对了。筛去的是本会修正的窗，\(\Psi\) 为正才表示那些修正合计有害。[C427][C428]

**优先取哪个量。** 若两臂预测都齐，首报 \(\Gamma\) 的上下界，并列 \(b_S\) 与 \(B_v\)。前者回答换门能否救回 CG，后两者区分轨迹贴近伪目标与菜单筛除。计算半径不需要新真值，不意味着特征来源不依赖过去的拟合。不能把以 S 为条件的伪目标方案称为无需菜单的独立部署方案。[C405][C427][C428]

## 四、第七节的可行性与最小计算量

### 1. 正式程序当时算过和今天能否恢复要分清

我用原预签清单核了 AutoBot 的 14 个程序文件。ARM_GAINS 表确实写了场景、折、可替换性和 S_F0_action_row，弃权记为 −1。同一行也存有依赖真值的字段。公开的 READINGS 里只有汇总。原保管方若能按已允许的范围提供纯策略投影，按选中行关联原轨迹和 L 可以做位移表。这里没有打开那张逐窗表。[C47][C345][C401][C427][C428]

逐折选择参数有写出位置。产生预测的 BASEB 源自校准残差和岭回归，参数网格的获选值不能恢复回归系数。正式接收回调只复制了最后一帧的指定量，常规写表没有同时保存逐窗的完整 \(\hat r\)、最高分与每列得分。由此只得出“已核路径未证明可恢复”，无法排除原域另有可用缓存。若要重新使用评估标签来补拟合，停止这项补算，保留能直接得到的部分。[C346][C401][C405][C427]

| 实际可取材料 | 能做的分析 | 不能借此声称 |
|---|---|---|
| 原选中行、L、原菜单路径 | S 位移按 L 分层，原赢家保留概率，子菜单位移上下界 | 已知重选后的确切动作或收益 [C401][C410][C411][C428] |
| 另有 S 伪目标向量，或完整可用的折模型和原特征 | \(b_S\)、同参数幅度门、精确缩小菜单后的决策分布。仅算 \(b_S\) 时，出手标志、原伪目标模长和最高分已足够 | 知道换门对真实收益的方向 [C405][C407][C409][C428] |
| 再有 CG 在所有合格窗上的拟议修正和门 | 固定 CG 动作的区间、三段分解的半径 | 直接实测了反事实收益 [C405][C408][C428] |

### 2. 缩小菜单可以直接算期望

固定原支持、上下文、原始 L、先验、参数及阈值，仅减少允许换入的对象。F0 中含 \(L/100\)，若把它也重写，就同时改变了决策特征。保留每个入选对象的全部换出位。按每列最佳预测分降序，列内外并列均按原动作行先后。随机抽取 m 列时保留原行序。[C401][C405][C407][C410][C411]

设从 1 到 L 的列排名为 \(j\)，能过门的列数为 \(r\)，第 j 列最佳动作的位移为 \(d_j\)。从 L 列等概率无放回保留 m 列，有下式。组合数无可行选择时取零。[C427][C428]

\[
 w_j(m)=\frac{\binom{L-j}{m-1}}{\binom Lm},\qquad
 \Pr(A_m)=1-\frac{\binom{L-r}{m}}{\binom Lm},\qquad
 E[M_m]=\sum_{j\le r}w_j(m)\rho(d_j).
\]

理由是该列必须入选且其余列全部排在它后面。只要知道每列第一名和门槛，就无需反复抽样，更无需模型前向。同窗比较使用相同的 L≥32 支持，列数取 1、32、全部。这里精确求的是策略侧的期望，原登记 K2 的事后 U32 仍沿用原实现。含并列的 1,080 组小例已与全部子集枚举核符。[C339][C347][C348][C410][C427][C428]

**若只剩获选行。** 原窗弃权，缩减后也弃权。原窗出手，原赢家被保留并继续中选的概率恰为 \(m/L\)。设 \(d_*\) 为其位移，\(d_{\max,-*}\) 为其余列所有动作位移模长的最大值，无其余列时为零。则该窗有界。[C405][C410][C427][C428]

\[
 (m/L)\rho(d_*)\le E[M_m]\le(m/L)\rho(d_*)+(1-m/L)d_{\max,-*}.
\]

只看原赢家是否留下，得到的必然是 \(m/L\)，没有机制辨别力。真正要报的是原赢家缺席后，剩余动作能否过门，位移是增是减。最好同报全体加权位移与出手率，分开看出手频率和出手后的幅度。例子取伪目标 2，原菜单仅有位移 3，再加入 2.5。最佳分从 1 升到 1.5，所选位移反而缩小。因此“菜单越大，所选位移越大”有实际被推翻的可能。[C427][C428]

### 3. 对机制解释的两项补充

**低误差窗。** 若问题是 S 与校准 C 的差，同窗起始误差要取 \(J_C\)，位移要取从 C 到 S 的距离 M。反三角不等式给出 \(-M\le V_S\le\min(J_C,M,2J_C-M)\)。所以 \(M>2J_C\) 是必亏的充分条件，仅凭原生误差分位不能计算亏损中有多少来自过冲。[C158][C420][C427][C428]

在留出实际误差最低档的九格中，原生均值范围为 1.713 至 3.425 mm，换到 C 为 1.172 至 2.916 mm。08 的 L=27–52 格尤其值得看。按原权重 \(EJ_C=1.506697\)，\(EV_S=-3.039115\) mm，所以 \(E[(M-2J_C)_+]\ge |EV_S|-2EJ_C=0.02572\) mm。至少有一些窗口进入了必亏区。这个下界很小，既不能估算过冲频率，也不足以把大部分亏损归给它。该颗中间 L 档亏损还大于两端，只报低高之差会漏掉它。[C158][C420][C427][C428]

**DenseTNT 随机补位。** 本地 B1 绑定清单与核到的配置、目标 NMS、解码器及网络程序一致。NMS 比的是目标网格点。最后一步强制写回目标点的代码被注释了，解码轨迹端点可以偏离目标。因此第 30 帧或第 60 帧两端点很近，都不足以把窗口标为发生补位。原生产构建和接续构建在模型初始化时设置 NumPy 种子，随机追加依赖实际调用次序。这里没有证据指明某一窗因此改变了输出。[C312][C314][C363][C412][C413][C414][C421][C422][C428]

更有用的候选诊断是原序六路对数分数。在确认账本保留了该分支的原生顺序且分数有限的前提下，正常贪心入选的前缀必非升序，随机项追加在尾端。若出现相邻的严格回升，则至少发生过一次补位，首次回升的后一个位置及其后各项均属追加。反过来没有回升仍可能补位。这个计数只给发生率下界。若已有 NMS 计数或选择轨迹，优先用直接证据。不要把此诊断塞进首读。[C170][C314][C363][C412][C413][C421][C422]

## 五、哪些模型能检验新解释

| 模型 | 本次核到的范围 | 对两条预测的处理 |
|---|---|---|
| AutoBot WOMD | K2 使用正式计数实现，D11 有公开的臂汇总。原先选中行与逐窗收益混存。 | 先利用已交付汇总。不给旧表增加默认访问次数。[C47][C345][C346][C347][C348][C401] |
| Wayformer WOMD | 冻结包的 native 调用 score_ext，contrast 声明 CG 等臂，并按通过条件保留。主线现有摘要没有这套完整表。[C49][C349][C350][C428] | 只确认原有汇总能否按范围交付，不能把冻结程序当成已经交付的结果。[C49][C349][C350][C428] |
| DenseTNT、NDPNet WOMD | 两份候选均含 CG 等臂的计算，联合程序对其他臂有相对 C-eval 的汇总分支。 | DenseTNT r4 只交主表八列和补表 33 列。NDPNet 候选接线仍待正式执行。不能承诺开读即能给出 S−CG。[C59][C60][C351][C352][C354][C355][C384][C415][C416] |
| MTR WOMD | 拟合候选调用同系核心并返回 fit，双基线表只提取指定字段。 | 保留科学锁，已有定位与读数界合并判断。未核到完整描述臂可直接交付。[C357][C417][C418][C423] |

保留你的两项原预测，不按本轮讨论改阈值。第一项只在不含弃权、支持和定义可核的 K2 上计分。第二项使用同颗、同折、同支持、同校准、同一通过名单的 \(S-CG(F0)<5\) mm。没有交付时记待核，不能用 N6 替代 CG。两项都不参与冻结主判。[C47][C170][C344][C400]

### 当前交接

- **DenseTNT** 沿用负责人条件批准。12 月 21 日 01:37:27，241 回执选择完整 107 组，44 个进度标记，进程在跑。原优先交接时段为 21 日 22 时至 22 日 10 时，按实收调整。这是交接安排，不能当成正式出数时间。没有据此改变 K6 或 T1。[C59][C331][C424][C425]
- **MTR** 的 01:40:45 是采样时刻，06 单行 O_CERT 当时记录 1,500 窗、38,109 个动作。原 139 的 08 C 与 07 定位按原条件接续。首选未换号不等于轨迹没有受到内部地图选择的影响，六例不外推到全部超线动作。[C423][C426]
- **NDPNet** 保留无噪声主读与噪声 V 分开的安排。继续解决原账环境证据、本模型 K6 及读者条件，不用新机制分析代替主读。Wayformer nuPlan 留出保持关闭。[C170][C384][C400]

**给论文的一句话。** 在旧的跨域探针中，只给一名随机换入者，即使允许事后挑选换出位，平均表现仍逊于最优删除。扩大搜索后，事后改善明显增加，最后一段搜索收益尤其集中。在正式 AutoBot WOMD 上，固定修正参照的出手集合和幅度、只改变修正方向，就能把替换的相对点差从 1.209 缩到 0.689 mm。这两组结果分别说明了搜索宽度和参照构造的重要性，尚不能判定菜单究竟帮助筛掉了哪些错误修正。[C47][C338][C340][C344][C428]

复算程序为 [verify.py](verify.py)，输出为 [CHECKS.txt](CHECKS.txt)。使用公开数字、代码清单及本机静态材料，另以一维反例和精确枚举核对推导。复算初次遍历将跨颗汇总误当成种子，遇到缺少 cells 键即停止。改为跳过该汇总并核对九格支持后运行两次，输出逐字节一致。没有改变上游文件。[C158][C420][C427][C428]

```claims
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C47 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C49 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C59 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C158 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
C170 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C312 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\densetnt.yaml | b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d
C314 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
C331 | sha | T5\cl1330_keyan10\t1\DECISION_T1_r4.md | d5f47d3f3a8ef842fcabbf8168880eba4224caa28b9988e4f7fdb936488e7979
C338 | sha | T5\cl197_womd_probe_stage1\REPORT_CL197.md | dc6f0316094190e9903fd52666224f7863f055db6d26bac43ef5de96c1896836
C339 | sha | T5\cl197_womd_probe_stage1\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C340 | sha | T5\cl197_womd_probe_stage1\NUMERIC_TABLES_CL197.md | d46ceb55c63734046052b77c49a25692cc6412e24a7e8229e255d363f2d90237
C341 | sha | T5\cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md | 2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f
C342 | sha | T5\cl197_womd_probe_stage1\score_and_analyze.py | 6ea7478d606f39a66ac384f98ca1ceef09d4385aeaf1f7af2ecbd04d65e22589
C344 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C345 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C346 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C347 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C348 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C349 | sha | T5\cl1328_keyan10\wf\freeze28.json | f1d86178f6a5e55453ea12062045b8b45f5c64450c135240dbebe22f7d544fc6
C350 | sha | T5\cl1328_keyan10\wf\cpu28\wf24\WF21_tree.zip | eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871
C351 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C352 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
C354 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C355 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 9b8a0f7507b62f51b6a1ee7480e460da2121d653c9e72c4769632689f7aaffa6
C357 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C363 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C384 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\s5_adapter.py | d734646ce605329b689bb598e2eedde6e835b8aea85d824c8f0707077425f6a4
C400 | sha | T5\cl_mainline_k2_20261221\REPORT_r2.md | 442cc2dda737ac522ba2322d06c84e98464da190b2036b9f0e072dff88d872db
C401 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C402 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C403 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\draws.py | 526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85
C404 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4
C405 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C406 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C407 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C408 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C409 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C410 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C411 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C412 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\cl1306_keyan10\dense\b12.py | 77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411
C413 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\cl1306_keyan10\dense\b12.py | eb516e4b12b84715528458b16e5376fc1753d21ffd20464798aa8bea36da199e
C414 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C415 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C416 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C417 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C418 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C419 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\joint_main.py | e2547ec8907933bf18fec7f066ecb37785a5c6919312cb0f0102242a87973710
C420 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C421 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\native\modeling\vectornet.py | 7fa94037aa2226fcb83f60705bdf47a920e1f166c7be63cd34061bfbbbab26eb
C422 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\sources.json | 51dccb6d2ed55f6a5de2d408b60d095509d44a4ae53be96b9bc42a9fa4e997b6
C423 | sha | T5\cl1330_keyan10\mt\primary30\CURRENT.md | 20859d2fb5947ba4545fe583706679d5997c11c4857f65f7b5041e395ad663c6
C424 | sha | T5\cl1330_keyan10\t1\HANDOFF_r4.md | b9c116e2ac5e58658474dfa1f9d00d3685a88f19517add75ff6f300b7a864f61
C425 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10296_10.4.42.241\stdout.txt | ece0d6ea00049849b028bfe34b6b2633f037aaa1555aaa11c044dbb840ca6f66
C426 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10297_10.4.42.241\stdout.txt | 29cb3027f450eda8f047b8d51c02ee9c8ecc7e0d5d4428edd4da8c0e0b8b22e1
C427 | sha | T5\cl_mainline_menu_target_20261221\verify.py | 05b6e4bba991c3ed57e4284d54fce961d45f60c63181a8f33ebbfbee67c1cf77
C428 | sha | T5\cl_mainline_menu_target_20261221\CHECKS.txt | ea91d6a533646d83a53f6bc54195f0678d1a2b7c9ad45b33c4cdc7eed2d8c9dd
C429 | sha | T5\cl_mainline_menu_target_20261221\CLAIMS_REPORT.txt | 12b2d6dc25b79e9e7ed4c8d42eaefc04110e2ba03ec691eef066b6efe6bfffa3
```
