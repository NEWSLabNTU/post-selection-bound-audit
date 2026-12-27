# 保持原首选编号，还剩多少事后空间
Tier 1 - 若把删去动作的损失当作重新打分的收益，会误写论文第一项贡献。可由原汇总复算纠正。[C01][C02][N01]
Action: none

主线总表（二）科学复核 · 2026-12-26 · 供负责人内部讨论。输入为两本台账的相关条目、总表（六）r6、第 17:29 判断件、登记、代码及已交汇总。只在本机新建本文及复算依据，无外部计费、无新读取批示，不改既有方案。[C01][C02][C03][C51][C57][C64][N01]

## 一　建议给正文加一段，保留审计主线

> 在 AutoBot 的 nuPlan 开发集上，排除所有会改变最高概率候选编号的单换后，三次拟合分别保留了 85.71%、85.30% 和 80.49% 的事后最大改善。限制带来的损失集中在少数窗口。由此可见，即使首选编号保持不变，替换输入对象仍可产生很大的事后改善空间。〔复算，[C04] 269–274、307–316，[C50] 104–108，[C55] 26–38〕

**我支持先查原表，暂不把论文改写成“主要靠连续轨迹响应”。** 新判断第 32 行把“有 B4 约定”读成了“已有数值”。上轮原文第 65 行说的是约定。本次在可核的同口径交付中，确实能并排的是一个模型的一个开发集、三颗拟合。这些点值排除了该开发集上“多数空间必须靠换首选编号”，还不足以把同编号解释成意图不变，也不覆盖五个模型。[C01][C02][C04][C05][C30][C50][C51][N01]

**总表第一问增加口径限定，第二、三问继续按实际策略回答。** 按原生输出算的事后单换空间，不能充当校准后策略的共同分母。WOMD 仍列 W4（N6 对校准）、W2（S 对 N6，连本格参照）、W1（S 对校准）和 S 对带门整段修正 CG。这里的 H 是事后择优，下面的旧策略也不同于主表 S。〔总表 8–14、24、50–70、243–251，[C03][C04][C32][C52][N01]〕

## 二　先把原表的两个量放在一起

原生 Top-1 的 3 秒平均位移误差（ADE） 减编辑后 Top-1 的 ADE 为改善，正号有利。每窗允许不动，H 在全部合法单换中取最大，$H_s$（登记的 $H^{same}$）只在编辑后首选编号不变的动作中取最大。没有可取的正改善就记零。AutoBot 开发集三颗用同一批 2,915 窗、40 车日。先在录制内平均，再在车日内对录制等权，最后车日等权。以下金额均按全体分母计，单位 mm。合并行按三颗的金额等权平均再相除，没有合并成独立样本。〔[C04] 71、269、309–315，[C24] 238–261，[C31] 8、65，[C50] 53–108〕

| 拟合 | H | 同编号 $H_s$ | 删去切换动作损失 L | 保留率 | 换编号赢家所在窗贡献 W | 这些窗可补回 W−L | 补回率 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 06 | 57.354 | 49.160 | 8.194 | 85.71% | 11.218 | 3.024 | 26.96% |
| 07 | 63.994 | 54.588 | 9.406 | 85.30% | 12.837 | 3.432 | 26.73% |
| 08 | 70.349 | 56.627 | 13.723 | 80.49% | 19.748 | 6.026 | 30.51% |
| 三颗等权 | **63.899** | **53.458** | **10.441** | **83.66%** | **14.601** | **4.160** | **28.49%** |

原数来自三份 B1 第 2 行和 B4 第 2–8 行。T4 第 2、23 行独立对回两列。L、补回额及各比值为本次据实收汇总推导的点值，不相减两条边际带。〔06 [C15][C16][C17]，07 [C18][C19][C20]，08 [C21][C22][C23]，核算 [C49][C50] 104–108〕

**为什么整体保留八成，局部却只补回三成。** 设 s 表示全菜单的正收益赢家换了编号。其余窗原赢家仍可选，所以 $H-H_s=s(H-H_s)$。用 B4 的日等权收益份额乘回 H 的均值，得 $W=E[sH]$。由此 $E[sH_s]=W-L$，这里 $L=E[H-H_s]$。合并后的三部分均按全窗分母计。〔[C04] 311–313，[C24] 251–261，[C50] 105–108，[N02]〕

| 事后最佳改善的来源 | 金额 | 含义 |
|---|---:|---|
| 本来就由不切换的赢家取得 | 49.298 | 占全部 77.15% |
| 赢家切换，删除后另选同编号动作能补回 | 4.160 | 占原切换赢家所在窗收益的 28.49% |
| 删除后补不回 | 10.441 | 占那些窗的 71.51%，占全部 16.34% |

这个分组看了未来，不能当作开门条件。最后一项超过两条历史折外策略各自的**全部**改善，称作“很小”会淡化量级。它衡量删除动作的代价。被删动作如果仍能输出原编号轨迹，可能补回更多。[C30][C31][C50][N01]

**按窗数再核一次。** 下面以各颗 2,455 个可替换窗为范围。三颗的正收益最大值均无并列。07 的正 H 窗为 2,454 个，故这里的比例与 B4 以正 H 窗为分母的比例略有差别。〔[C16][C19][C22] 2–6，[C26][C27] 163–179、225–226，[C50] 61、78、95，[C55] 26、30、34〕

| 拟合 | 至少一个替换能换编号 | 任何替换都不能换编号 | 事后赢家换编号 | 历史中位数先验实际换编号 | 历史均值先验实际换编号 |
|---|---:|---:|---:|---:|---:|
| 06 | 295 | 2,160 | 126 | 50 | 94 |
| 07 | 324 | 2,131 | 137 | 47 | 69 |
| 08 | 468 | 1,987 | 182 | 57 | 133 |

在没有切换机会的窗上，下面三种上界逐窗相等。即使存在切换机会，**只有赢家换编号的窗才可能从重新选首选中净获益**。三颗各自至多 126、137、182 窗。表中最后两列与事后赢家的交集未知，不能按两列相除算命中率。〔[C26][C28][C29][C50] 61–103，[C55][N02]〕

## 三　固定原编号后重新择优，现有证据能判到哪里

### 3.1　上界还可以限制正贡献总额

令 $q_0$ 为原生首选编号，$q_a$ 为动作 a 后的首选编号。$M_a=E_0-E_{a0}$ 是编辑后仍报原编号轨迹的改善，$K_a=E_{a0}-E_a$ 是对该动作改报新首选带来的改善。固定原编号、仍允许所有合法单换和不动得到 $H_Q=\max_a M_a$。这条**输出规则**要求推理时能取出编辑后的原编号轨迹，择优算上界仍需未来。金额是 ADE 的改变，不能解释成几何位移。〔[C07] 144–159，[C08] 11–29，[C53] 52–60，[N02]〕

用 $Q_B$ 表示仅在原本会换编号的动作上强制输出原编号所能取得的最佳改善，允许不动。逐窗有 [C04][C07][N02]

$$
 H_Q=\max(H_s,Q_B),\qquad V=H-H_Q=(H-H_s)-(Q_B-H_s)_+ .
$$

因此 **$E[V_+]\le L$**。这个不等式处理了正负抵消的疑问。即使把所有重新选首选造成的损失都抹去，只加正贡献，三颗等权也至多 **10.441 mm，至多占 H 的 16.34%**。反过来，$V$ 的均值是否为正，取决于被删动作按原编号重新打分后超出同编号菜单的金额是否小于 L。只看 W 不够。〔[C50] 108，[C55] 38，[N02]〕

**负向的约束很宽。** AutoBot 的原编号确实在编辑后的六条里。可替换窗上，即便能随意选动作和其中任一条轨迹，最优改善也等于“原生六路择优”加“按 minADE@6 重新择优的单换增量”。不可换窗两项都置零。因此 $E[H_Q]\le165.908\text{（约）}+25.673\text{（约）}$。计入第一项的显示精度，保守外界为 $-127.683\le E[V]\le10.441$ mm。此为宽松的确定性约束，不是置信区间，也没有证明两端可达。MTR 的原查询可能落在 NMS 留下的六条之外，这条反向界不照搬。〔[C31] 63–65，[C17][C20][C23] 20，[C25] 98–107、194–205，[C55] 35–38，[C53] 52–60，[N02]〕

### 3.2　同一批赢家换指标，差距明显收窄

T4 固定两套按 Top-1 ADE 挑出的赢家，一套允许全部单换，一套禁用切换动作。对同一对赢家换指标评分，表中给出前者比后者多改善多少，单位 mm。〔[C17][C20][C23] 2、4、6、23、25、27，[C25] 258–267，[C50] 105–108〕

| 拟合 | Top-1 ADE | 概率加权 ADE | minADE@6 |
|---|---:|---:|---:|
| 06 | 8.194 | 0.672 | 0.947 |
| 07 | 9.406 | 0.923 | 0.080 |
| 08 | 13.723 | 2.329 | 0.984 |
| 三颗等权 | **10.441** | **1.308** | **0.670** |

这使得“Top-1 评分下的机会”成为更合适的表述。原赢家针对第一列优化，后两列未重新择优。差距收窄不证明概率跳变是唯一原因，也不能把第二列当作概率加权指标下删动作的最优损失。B4 第 315–316 行所说的换指标重算是另一项。〔[C04][C25][C50][N01]〕

### 3.3　接回论文最关心的事后与决策差距

对 MTR 计划第 148–159 行的两张表，记 h 为事后赢家，g 为固定的嵌套折外 G_direct 动作，$G=M_g+K_g$。同窗同权，均含弃权。令 $U=\min\{\bar K_h,L,\bar H-\bar M_g\}$。横杠表示同权均值。上轮给出 $\bar V\le U$，因为固定原编号可以复用未切换菜单、h 或 g。逐窗取最小后再平均可更紧。原来的有限例与新稿转述的模拟均用于核代数，不预报真实发生率。〔[C01] 21–26，[C02] 67–88，[C07][C14][N02]〕

**比单看 V 更接近论文主句的比较**是保持 g 的动作不变，只改输出规则。原差距减固定编号下的差距恰为 [C04][C07][N02]

$$
\overline{H-G}-\overline{H_Q-M_g}=\bar V-\bar K_g\le U-\bar K_g .
$$

- 若 $U\le\bar K_g$，重新选首选没有扩大事后与这条折外策略的差距，即使事后赢家的切换项很大。这时仅凭汇总就能回答该问题。[C07][N02]
- 若 $\bar K_g<0$，即使 $\bar V$ 接近零，重新选首选也可能因损害实际策略而放大差距。仅凭 L 相对 H 较小，不能判断切换对兑现差距无关紧要。〔[C07] 146–148，[C65][N02]〕
- 这条比较固定原来选的动作。若要改训选择器、重新调门或让它为原编号另选动作，就改变了所问问题。条件成立与否都先按点值读，不能把各个边际区间拼成联合结论。[C07][N01]

## 四　历史折外策略提供的独立对照

CL247 的 S-PI-med 和 S-PI-mean 在开发集用分层中位数或均值先验选替换，收益相对原生 S0，未施加主表的校准平移。CL891 把每个已选动作按两个指示分成四格。A 表示编辑后的首选轨迹更接近另一条原生轨迹（并列按小编号），B 表示最高概率编号改变。台账（一）279038 的旧说法应连 604811 的更正一起读。〔[C32] 5–12、19–25，[C30] 8–12、42–49，[C33] 26–35，[C51] 2–6〕

**不依赖新打分的实际对照。** 固定旧选择，若 B 为真便放弃这次替换，退回原生预测。未替换的窗改善仍为零。记原改善为 G，换编号动作的全体净贡献 $b=U_{11}+U_{01}$，则新规则的改善 $G_{\rm 留}=G-b$。只需模型输出就能执行这条回退，识别 B 仍需要编辑后预测。既没有重新挑动作，也没有在切换动作上改报原编号，故 b 与 $K_g$ 不同。〔[C27] 163–179，[C28][C29][C30][C31] 8、32–33，[N02]〕

| 历史策略 | 原改善 G | 换编号动作 b | 改为弃权后 | 原差距 H−G | 删动作后差距 $H_s-G_{\rm 留}$ | 原差距保留 |
|---|---:|---:|---:|---:|---:|---:|
| 中位数先验 | 8.899 | −0.087 | 8.986 | 55.000 | 44.472 | 80.86% |
| 均值先验 | 9.750 | +0.371 | 9.379 | 54.149 | 44.079 | 81.40% |

据原始四格总额复算，三颗等权，mm。逐颗同向保留约八成，详见 [C50] 109–125。恒等式 $\bar H-\bar G=(L-b)+(\bar H_s-\bar G_{\rm 留})$。删动作后事后方能另选替代，实际方按给定规则退回，比较不对称。**这两条具体策略在受限菜单里仍与事后最优相距约 44 mm**。这笔差距既不能全算成可学习的机会，也不代表最佳可部署策略的差距。〔[C04] 274，[C29][C30][C31][C50][N01]〕

**两个易混的实测。** 中位数先验的 11 格占净收益 −1.26%，连同 01 格才是按编号变化的 −0.98%。均值先验合计 +3.81%。另有 46.93% 和 54.39% 的净收益落在 10 格，即编号没变、几何最近的原生轨迹却变了。故旧台账的“近一半”不能用作概率编号切换的贡献，更不能直接指认驾驶意图变了。〔[C30] 42–49，[C31] 46–57，[C33][C50] 117、125，[C51]〕

只重排原生六条的 R-native 又是第三种对照。在可替换窗出手、全窗零扩展，R-native 减对应 S-PI 的三颗平均为中位数版 −4.715 [−10.057, 0.627]、均值版 −6.061 [−9.975, −2.146] mm，照原表显示的名义 98.75% 日级配对带。前者跨零。不能概括成原生重排在两条先验上都被可靠击败。〔[C31] 8、12、19、21，[C32] 26〕

## 五　五模型八格的证据范围

下表 H 为原生 Top-1 全窗事后单换上界，单位 mm。nuPlan 分开标开发和留出，WOMD 引总表全窗列。空白均指本次获准来源未给出可配对实测值，不填零。**没有证明其他地方不存在该量。**〔[C03] 52–70、243–251，[C50] 126–140，[N01]〕

| 模型与数据 | 可核 H | 同口径 $H_s$ | 对本问题的用途 |
|---|---|---|---|
| AutoBot · nuPlan | 开发 63.899，留出约 64.377 | 开发 53.458，留出未核到 | 仅开发集有本次配对。留出 H 逐颗反算，不能借用开发保留率。[C15][C18][C21][C34][C35][C36] |
| Wayformer · nuPlan | 开发 53.754，留出此处无配套读数 | 计划 B4 有定义，已核汇总未给这列 | 最值得比较的第二架构。供体比和 D2-B 的四个量都不能代填。[C05][C37][C38][C39][C40][C41] |
| MTR · nuPlan | 未据正式交付赋值 | 计划保留 | 原始查询按 NMS 前 64 路。先用已有两张表与 B4 核上界。[C07][C08][C53] |
| AutoBot · WOMD | 75.106 | 未核到 | 不能从 nuPlan 跨数据集填入。[C03][C42] |
| Wayformer · WOMD | 44.172 | 未核到 | 另一颗的事后赢家照搬率未固定原首选。[C03][C43] |
| NDPNet · WOMD | 36.440 | 未核到 | 可做下节低速比较，不能用来验证切换。[C03][C09][C44] |
| DenseTNT · WOMD | 内部总表第 247 行 | 本轮无同口径配对 | 保留正控例外及内部访问范围，不重列受限数。[C03] |
| MTR · WOMD | 总表第 249 行待收 | 无本次可用配对 | 低速次要分析与 nuPlan 查询分解分开。[C03][C10][C12] |

留出反算用同一颗 $H=(H-H')/(1-H'/H)$，三颗约 60.327、63.723、69.081。供体空池及该速度排除均为零。以逐颗值平均，未用三颗比值平均倒推，未采用旧件中不可用的平均端点。Wayformer 开发来自日等权 56.652、46.442、58.167，原计划第 45、55 行列有同编号指标。〔[C34][C35] 39–45，[C36] 62–63，[C37] 46–56，[C38][C39][C40] 35，[C05][C50] 126–137〕

WOMD 合同第 80 行把跨动作六条轨迹的对应另列为诊断。先核输出编号是否跨动作可追踪，排序后第一槽不能自动当作固定查询。MTR nuPlan 要区分两次写回间的差和正式写回内原生到编辑的差。上轮 07 计时样本的 0.04184 只约束两边头两名概率差的和，既不指认相对近平手，也不解释本次开发集差额。〔[C06][C07][C01] 15–17，[C02] 51–65，[C13][C51]〕

## 六　低速复算与独立判读

科研（11）乙部是按窗等权、每窗三颗平均的事后描述。按外折 P10 最低三层与其余七层合并。全体分母 5,858 窗，差为 S 减 CG，正号表示 S 改善更多。不可替换窗两臂都回到校准，所以组均值 $D_g=\rho_g d_g$，其中 $\rho_g$ 为可替换比例，$d_g$ 为每个可替换窗的差。用层内已显示的**配对差一列**乘窗数，先求和再分别除以组窗数、组内可换窗数。〔[C09] 67–75、103–104、119–149，[C52] 343，[C50] 141–152〕

| 格 | 低层与余组可换窗 | $D_0,D_1$ | $d_0,d_1$ | $D_0-D_1$ | $d_0-d_1$ |
|---|---|---|---|---:|---:|
| AutoBot | 1,496/1,626，3,476/4,232 | 8.293，0.010 | 9.014，0.012 | 8.283 | 9.002 |
| NDPNet | 975/1,492，2,272/4,366 | 1.102，0.013 | 1.687，0.026 | 1.089 | 1.661 |

**原稿的 NDPNet 末位不完全复现，判断不变。** 按上述列得到 1.687053 与 0.025625。用各臂显示值再相减得 1.686521 与 0.026261。将两条计算路径在每层允许的舍入范围先求交集，再求加权和，外包分别为 [1.68628, 1.68756] 和 [0.02510, 0.02646]。原文 1.686、0.025 若也经过三位小数舍入，仍有交集，不能据此认定计算错误。该范围只处理显示精度，不反映抽样误差。两格都不能只用低层可换窗更多来解释点差。〔[C01] 39，[C50] 144–152，[C55] 39–65，[N02]〕

| 格 | 低层 S 对校准 | 低层 CG 对校准 | 全窗 S−CG | 低层 CG 退回校准后全窗差 |
|---|---:|---:|---:|---:|
| AutoBot | −1.113 | −9.407 | +2.309 | **−0.302** |
| NDPNet | +1.112 | +0.010 | +0.291 | **+0.293** |

设低层全窗占比为 $\pi$，低层两臂均值为 $s_0,g_0$，回退差 $R_{\rm CG}=\pi s_0+(1-\pi)D_1=D+\pi g_0$。表取前式。AutoBot 的差转负，低层优势体现两臂都受损时 S 少亏。NDPNet 的差仍正，低层 S 相对校准有正改善。靠同一条回退规则就能让两格的点值解释分开。两式是同一笔账，现有分层带不能拼成 R 的配对带。〔[C09][C10] 16–21，[C50] 144–152，[N02]〕

**对 MTR WOMD 的读法。** 先看 $D_0$、配对的 $I_s=D_0-D_1$，再看 $s_0,g_0,R_{\rm CG}$。若 $I_s$ 带全正而 $D_0$ 含零，只说低层相对更强。若两带全正而 R 带全负，低层胜原 CG 与全窗输给回退 CG 可同时成立。R 带跨零则全窗未分清。固定速度严格小于 0.05 m/s 单列，若与最低三层结论不同便明说依赖分组。两套都保留，不能选有利者。已读两格仍待同口径配对带，同一批场景换预测器也不能当成新场景复现。〔[C01] 39–42，[C10] 16–39，[C11][C12] 9–17，[N01]〕

核心规则在统筹 15:09 记录中已有，彼时未下 06 开读令。对 16:44 补页与 17:29 判断件全文，本稿没有查到能确定其与首次实际访问先后的新行政时刻。不能把早先快照延长使用。Wayformer 的速度条件四仍按乙部第 97 行列缺，未借代理分层。〔[C02] 94，[C12] 5、9–17，[C10][C01][C09]〕

## 七　什么会改变建议

- **一格已经足以改写的句子。** 在受审的 AutoBot 开发集三颗拟合中，即使剔除所有换编号动作，单换仍保留约八成事后空间。保留同编号允许大幅轨迹变化。不能推广成多数模型靠连续响应、切换无用或剩余差距均可学。[C04][C30][C50][N01]
- **跨架构最有价值的观测。** 先看第二架构同口径的 H、同编号上界、切换赢家所在窗的收益份额。若保留率明显降低，撤回跨架构一致的说法，保留第一格的限定。即便两格保留率都高，也要用实际策略表讨论兑现。[C05][C07][N01]
- **MTR 的最低需求。** 按原计划先锁原生参照，分别看事后和折外动作。若汇总上限已经能排除拟写的主张，就不为本问题新开读取。若仍要写“重新选首选增加了多少”，最小缺口是第 3.1 节 $E[(Q_B-H_s)_+]$ 或等价的同权 $E[H_Q]$。候选代码在切换的合法替换上写原编号 ADE。需实收齐全、动作键与装批相符且使用另获准，才可由已评分标量归约，可能免再次接触标签。标量本身依赖真实未来。此项为新派生问题，无新增授权，正式与证书两套锚点不能混用。〔[C07] 150–159、167–179，[C08] 20–29，[C53] 52–60，[N01]〕

## 八　前提、原始输出和边界

- 第 0 步。[收件核对](records/inputs_read.txt)中指定判断件与前稿摘要、相邻回执和末行均核符。第 32 行提议本身合理，上一稿实际措辞和已交结果的区别已在第一、五节处理。没有使用未公开的模拟输出证明实测结论。〔[C01][C02][C56][C57]〕
- 前提。[两本台账定位](records/ledger.txt)与总表用于意见变更和五模范围。原口径 [C04]–[C08]、[C52][C53]，低速 [C09]–[C12]，原分析和手例 [C13][C14]。开发集表和生产逻辑 [C15]–[C33]，配套汇总 [C34]–[C44]。来源背景 [C45] 95–97、[C46] 196–200、[C47] 257–259、[C48] 8–9。阅读相关行，未把全文摘要核验写作全文逐行复核。[C03][C50][C51][N01]
- 工具。research-core、research-analysis 版本见 [C57] 17–18。Google Docs 只读。Python 3.9.13 标准库，确定性计算，没有新重抽。见[主脚本](audit.py)、[主输出](records/audit.txt)、[附加界与舍入](envelope_checked.py)、[附加输出](records/envelope_checked.txt)。主脚本 43 件有事先摘要，另 5 件记录观察摘要。各自命令、运行前后摘要与退出码在原输出。无执行端新增验收项。〔[C49][C50][C54][C55][C57]〕
- **本方解析更正。** [辅助初版输出](records/bounds.txt)把 T4 第 21 行负收益窗数当成第 20 行 minADE@6 日均值。初版虽正常退出，其 min6 和据此产生的界作废。[诊断](records/column_print.txt)与[逐行差异](records/repair.diff)均保留。新版按指标与统计量选唯一行，沿用全部文件、检查和预期重算一次。第 3.1 节只用更正版。主复算两套赢家行另核为日等权均值。〔[C58][C59][C60][C61][C62][C54][C55][C17][C20][C23]〕
- 破坏性命令扫描。[本轮原样扫描](records/scope.txt)记录本线程 6951–7485 行、76 个调用，未发现模式命中。手工补列嵌套工具与截点后的引文定位、本文新建和本机 v6 核验。未接站、未打开真值、逐窗件、私表或封存判断，未代批或发送，未变更实验或台账。〔[C63][C64][N01]〕

- **文稿校正。** 本件 r2 取代初稿。首次文稿检查在第 88 行要求条件推论附原文依据。补入 MTR 计划第 146 行关于分项有符号的规定。判断、数值、程序与判据不变。保留[首次记录](records/gate_delivery.txt)、[原文定位](records/editorial_print.txt)和[修改说明](records/editorial.diff)。〔[C65][C66][C67][C68][C69]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_HQ_BOUND_AND_LOWSPEED_20261226.md | e43fa40481e89e5298ed1e93558ce5333bb497cdad9b2420053e57539dd0fe1a
C02 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\MTR_ORDER_STATIONARY_REVIEW_20261226.md | 346df6cf301c7296eb7a8542c5d7b98c4db3dff5bf1a1afcdcb318ed7d539fd1
C03 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C04 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C05 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C07 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C08 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C09 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C10 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C11 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 756a2cafd6838b2f634359d4970af5347655dea19d76663b6939d19170942420
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_COORD_STATIONARY_BEFORE_06_20261226.md | efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402
C13 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\records\calc.txt | 2c9fb7c218d9dc0b6f4110d23d24529fa2d534f6dad809eb6b7e41e98ecd50a5
C14 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\records\witness.txt | c0230fc0d9dc730398d81a81d27802e8bf408f44d3a4c3594cc7303f98188b8c
C15 | sha | T5\cl182_seed1_scoring_store_b6\results\desc_fetch\desc\out\T1_B1.csv | 943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49
C16 | sha | T5\cl182_seed1_scoring_store_b6\results\desc_fetch\desc\out\T3_B4.csv | 3281604f5025d7f3c378324590df27f78e0b93957c66dc36a5d50d53321a4f6e
C17 | sha | T5\cl182_seed1_scoring_store_b6\results\r241\posthoc\s1\cl155_A\out\T4_A4_cross_metric.csv | db19b21e9ee4531ad2dd256d1b0dbe4cbd382596cd53de093a6abadfe883eebf
C18 | sha | T5\cl152_seed2_oracle_descriptives\results\out\T1_B1.csv | f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67
C19 | sha | T5\cl152_seed2_oracle_descriptives\results\out\T3_B4.csv | 5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649
C20 | sha | T5\cl155_seed2_posthoc_analyses\results\out\T4_A4_cross_metric.csv | 10089f6cf4ebacc63cf8d97d193aba32c01df1a2c17afffc89c33d1aee04df7f
C21 | sha | T5\cl167_seed3_scoring_and_descriptives\results\out\T1_B1.csv | 630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e
C22 | sha | T5\cl167_seed3_scoring_and_descriptives\results\out\T3_B4.csv | 4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615
C23 | sha | T5\cl169_seed3_posthoc_replication\results\s3\cl155_A\out\T4_A4_cross_metric.csv | ff4c456098add719669b145af23ced6758c644738ddea0db972c4faa4493dd45
C24 | sha | T5\cl152_seed2_oracle_descriptives\cl152_desc.py | 072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59
C25 | sha | T5\cl155_seed2_posthoc_analyses\cl155_posthoc.py | 4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640
C26 | sha | T5\cl887_flip_definition_overlap_count\exec\RESULTS_CL887.json | 7a401191eda5417f59a59c6d480bece55e73bd08a382fceaafb546a0742be210
C27 | sha | T5\cl891_gain_by_flip_cell\exec\count_overlap_r2.py | 4174ed2ef40abea80bb04ebd6af9ec14a08c0e52aadf38ee1b5fc9b1b46588c7
C28 | sha | T5\cl891_gain_by_flip_cell\exec\gain_by_flip_cell.py | a564ac9a08e919c1f59e1c801f24df50d7534496f7f6166afbfa43e0b35c7200
C29 | sha | T5\cl891_gain_by_flip_cell\exec\RESULTS_CL891.json | 5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a
C30 | sha | T5\cl891_gain_by_flip_cell\exec\REPORT_CL891.md | 3be557a05f1127c151876696b9e1e661cfc6fdf0fe6b01ac094795cbd8fe2d63
C31 | sha | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4
C32 | sha | T5\cl247_bias_audit_native_rerank\SPEC_CL247_v1_0.md | 310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f
C33 | sha | T5\cl892_gate_cl891_delivery\GATE_CL892_CL891_DELIVERY.md | 5d48546d2568e50028be0872e4400ee6fe264074d41dcaaf51a6b385a1c22992
C34 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\a.json | 6e254bba1038fe102a0dced7413b5201bba6494e4835784433d96240ebb1df24
C35 | sha | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 02e6fcfd8e03dd8ecbe0285b2148709e692a2650806547966150adf0db39886d
C36 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C37 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_SUPP02_FDE_r2.md | fe82a27c10e96d7ad8557035188b50ed551514e48a93cb3023ae37d02e069735
C38 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\dev_reads_01\real\summaries\placebo_s06_SUMMARY.json | e4dd9f390f506beb5961f0c2589f67156f2c0cae9db99e2119f7b01e706c7af1
C39 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\dev_reads_01\real\summaries\placebo_s07_SUMMARY.json | cd81f723dc82b737ddd232acedb29285ccb6c0db49022b7d1d0e0c4df3a859d6
C40 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\dev_reads_01\real\summaries\placebo_s08_SUMMARY.json | e4b9696f13810d8b64b1e9b01efb982eb1d83e3ebea39e9ceebc89dcce3935f4
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\REPORT_CL1085_WF_D2B_FORMAL_r3.md | 2d4ef88c947f023fca916c325db787dd02fb173eece44be0a16a6eb59a76ab9a
C42 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C43 | sha | T5\cl_mainline_meeting_20261223\SUPPLEMENT.txt | 78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc
C44 | sha | T5\cl1329_keyan11\prow_1225\MAINLINE_NDP_T1_PRIMARY_ROWS_20261225_SUPP01.md | e38a2d17656e3c64802bf4b1da6d1e968056ba0979e670ef3898d445ed7906d5
C45 | sha | T5\cl182_seed1_scoring_store_b6\REPORT_CL182.md | 9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79
C46 | sha | T5\cl152_seed2_oracle_descriptives\REPORT_CL152.md | dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd
C47 | sha | T5\cl167_seed3_scoring_and_descriptives\REPORT_CL167.md | 206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35
C48 | sha | T5\cl169_seed3_posthoc_replication\REPORT_CL169.md | 6237b372d9bb1bb8b53d2c2cd3eb5179470082d918208ed40437fa72515556b8
C49 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\audit.py | dec0b0f2d265ff65bdaff036afb3ee3fdc37d3a10bb0bf3a80c3dfec5ad30843
C50 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\audit.txt | 8ca1960ae90bd09006fe54e1abee7eedfe8b0dc5eeb8e29142e3d300622c74e6
C51 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\ledger.txt | 05ea6f19bd759f44dfc50f86248b16edb23388680670e237cd0312ed0a7e3a2d
C52 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C53 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C54 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\envelope_checked.py | d79197a400956531d642d64f0e4f7fee9a8ac988dd6a566084fe318703225e44
C55 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\envelope_checked.txt | 9489c98f798a48e9774459bb016df43262340921f2e14ec6472ad2e218e92577
C56 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\read_inputs.py | a1d14d711f90cb01b28e1c790d754016a55f8b08b3b2868a624882d7e9263813
C57 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\inputs_read.txt | 1d8736cd845d71dee9c0a8ba343daf8ffdfabccaa1ba0a40187e13a29ea33e74
C58 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\bounds.py | e5b080f533ba174d0316f484092653f4887827dac25cec8d0f197d4709df7954
C59 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\bounds.txt | 6af7fc7d0821a834e17f4f8b8d45cf21058105a1a25ec21c61911b7f4cb2701d
C60 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\column_print.py | 55e94f81b70bca647af4e0fd9ec13b95c6cdd217527ee7927bf9f77bc6fadd37
C61 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\column_print.txt | 1f9980897e58b82eb7b043c82fdb919cdd43131cb25ba0e58e5e6fb946d2d159
C62 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\repair.diff | d9ad6f296cd2d5ab049a1ec3fb75be4761f379378cefa794de821c6a1f4baaf4
C63 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\scope.py | 9b1a66f18e9b98011cde7c8b9a2bac3bffd24c330df74ee66df8f2221a7c3097
C64 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\scope.txt | 8ea26e8a15b5548dffe95e132f14624717fca632c571e6b55203fce04a2878a7
C65 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 146 | contains "Both terms are signed."
C66 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\editorial_print.txt | d00eef9f795d57ea82c807df8f83e939e477af266e7ecb51593d42a05aa447ee
C67 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\editorial.diff | 1b2fe7772e8bad3869d498ca0e8bd867af3686abb2e9f5e8e874a55fb2679c57
C68 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\editorial_print.py | cb5751419741c5ce29229a34568c87c1ce931edb68af6c21fb3147ae8076a1ae
C69 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\gate_delivery.txt | 0b6ae759097c7b06a9a723b945198ce7924e85b9ae35227ced199511f8e217f5
N01 | nocode | 本轮直接工作记录、科学判断、讨论建议和权限边界，无执行效力。
N02 | nocode | 代数推论、适用条件、范围与限制，不作为登记终点。
```
