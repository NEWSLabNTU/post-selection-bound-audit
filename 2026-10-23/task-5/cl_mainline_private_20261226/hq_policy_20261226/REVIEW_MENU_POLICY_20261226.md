# 换首选编号能解释多少差距？从两条已选策略到完全正确的回退
Tier 1 - 若把菜单变化、开关门和输出编号混为一谈，会把一个开发集的描述写成普遍机制。可由绑定的原汇总及复算纠正。〔[C01][C02][C03][N01]〕
Action: none

主线总表（二） · 2026-12-26 · 供负责人内部讨论。回应 18:04 独立判断第 30–57 行。接续总表（六）r6 与首选编号审阅 r2。本件补充科学判断，不改原表、登记或台账。〔[C01][C02][C03][C50][N01]〕

## 一　我的判读与建议正文

**支持把实际获得比例放在金额旁。即使给旧策略事后撤销权，它们仍漏掉大量无需换首选编号的改善。** 这比报一个“四分之一”的比例更直接地检验“只要把门开对就够了”。我会删掉“差距不是首选跳变造成的”这一概括。删动作允许事后方另选，策略方只能退回，且编号不变也可能有很大的轨迹移动。〔[C01] 30–47，[C02] 91–106，[C04] 269–274、309–316，[C49] 24–44，[N01]〕

> 在 AutoBot 的 nuPlan 开发集，排除改变最高概率候选编号的单换后，三次拟合分别保留 85.71%、85.30%、80.49% 的事后最佳改善。将两条历史折外策略的换号动作改为不动，它们在剩余菜单上分别取得 17.02% 和 17.79% 的事后改善，仍相距 44.47 和 44.08 mm。即使逐窗事后决定是否执行原来提出的替换，现有提案仍不足以接近这一菜单上界。〔[C47] 21–26、33–48，[C49] 24–44〕

正文按拟合先算比值再平均，金额按三颗等权。最后一句的定量依据见第三节。**范围限该开发集、同一批案例、两条给定的历史策略**。没有估计只用当时信息能实现的最优收益，也没有证明余量可学。正文若篇幅紧，首先保留逐颗上界与实际金额，回退证明放附录。〔[C04] 256–274，[C03] 8–16，[C50] 3–6、12–15，[N01]〕

## 二　比例变好时，收益可以变坏

**原口径。** 每窗收益是原生 Top-1 的 3 秒 ADE 减编辑后 Top-1 的 ADE，正为改善。无动作记零。2,915 窗、40 车日，录制内平均、车日内录制等权、车日等权。以下每笔金额均为全体分母的 mm。历史策略是 CL247 的 S-PI-med、S-PI-mean，各用训练折的分层先验，尚未加主表 S 的校准平移。〔[C04] 71、257–263，[C08] 8、28–33、65，[C09] 5–12，[C10] 8–12，[C19][C20][C21] 第 2 行〕

对每颗拟合，$H$ 为含不动的最佳单换改善均值，$H_s$ 为删去换号动作后的同类量，$L=H-H_s$。令 $X$ 为逐窗实际改善，$G=E[X]$，$B$ 为该策略所选动作的最高概率编号改变，$b=E[BX]$。CL891 的后一个指示位才是 B，所以取 11 和 01 两格的**贡献之和**。策略改为遇 B 弃权后的收益是 $G_s=G-b$。几何最近原生轨迹改变是另一件事。〔[C10] 8–12、42–49，[C11][C12] 105–138，[C62][C50] 3、7，[N02]〕

| 历史策略 | G → G_s，mm | G/H → G_s/H_s，逐颗算比 | 先平均金额再相除 | 原差距保留，逐颗算比 |
|---|---:|---:|---:|---:|
| 中位数先验 | 8.899 → 8.986 | 14.23% → 17.02% | 13.93% → 16.81% | 81.04% |
| 均值先验 | 9.750 → 9.379 | 15.65% → 17.79% | 15.26% → 17.54% | 81.66% |

复算见 [C45] 98–115、145–162 和 [C47] 33–48。上轮及来稿的 83.66%、补回 28.49%、原差距保留 80.86% 与 81.40%，按先平均金额再相除均可复现。CL891 第 12 行就采用了这种比例。用于本轮比较时，我把它列为另一口径。B 部通则第 259、263 行要求逐颗列报和算术平均，对应保留 **83.84%**、补回 **28.07%**。补回的分母为原事后赢家换号各窗的改善贡献。新派生量沿用该约定，证据等级仍为事后描述。〔[C01] 16–35，[C02] 17–30、97–102，[C04][C10][C47] 21–26，[C65][C66]〕

| 先验与拟合 | 原获得比例 | 删换号且遇换号退回 | 改退回造成的实际收益变化，mm | 原差距保留 |
|---|---:|---:|---:|---:|
| 中位数 06 | 17.23% | 20.66% | +0.274 | 82.16% |
| 中位数 07 | 17.21% | 20.40% | +0.122 | 82.02% |
| 中位数 08 | 8.25% | 10.01% | −0.134 | 78.95% |
| 均值 06 | 19.03% | 21.82% | −0.188 | 82.76% |
| 均值 07 | 20.45% | 22.46% | −0.827 | 83.15% |
| 均值 08 | 7.46% | 9.09% | −0.098 | 79.07% |

六组实际比例都提高，四组实际收益却下降。按先换分母再换分子来记账，有 $G_s/H_s-G/H=(G/H)L/H_s-b/H_s$。中位数版的平均变化为 **+2.61、+0.18 个百分点**，均值版为 **+2.83、−0.69 个百分点**。均值版三颗都丢了实际收益，分母缩得更多。这个分解依赖记账次序，收益降而比例升的事实不依赖。〔[C45] 98、103、108、145、150、155，[C46][C47] 33–48，[N02]〕

## 三　把“只是开关门没做好”变成可以反驳的说法

### 3.1　给策略看过答案再撤销的权利

对已提出的动作，允许逐窗选择执行或退回原生，甚至允许执行会换号的提案。不能另挑动作。令 $d$ 为原生与所选 Top-1 轨迹之间的 ADE，未出手时为零，$D=E[d]$。三角不等式给出 $|X|\le d$。CL900 在六组出手窗均未查到超过 $d+10^{-6}$ mm 的例子。为兼容原计算精度，以下上界保留该容差。〔[C10] 8–12，[C15] 50–61，[C16][C17] 145–163，[C60][N02]〕

$$
G_{\mathrm{veto}}=E[\max(X,0)]=\frac{E|X|+G}{2}\le \frac{D+G+10^{-6}}{2}=:P.
$$

**最有辨别力的两组**是中位数 07 与均值 06。两组原来都在 2,455 个可替换窗全数出手。给每个提案完美的去留判断后，收益至多 24.831、30.055 mm，仍比保号菜单上界至少少 **29.75、19.10 mm**。这两组不涉及漏开的可替换窗。保持所提动作不变的任何门都越不过这个界。其他四组只对已经提出的动作成立。〔[C12] 105–125，[C15] 54–61，[C25] 60，[C26] 138，[C27] 75，[C48][C49] 17–44，[N02]〕

### 3.2　进一步只看事后赢家本身没换号的窗

令 $h$ 为全菜单事后赢家，$B_h$ 为它是否换号，$H_w$ 为该窗的最大改善。$W_B=E[B_h H_w]$。原代码变量 **Hs** 存的是换号赢家贡献的逐窗乘积。**H_same** 才是删掉换号动作再择优。三颗的 $W_B$ 平均是 14.601，删动作损失为 10.441，两者之差 4.160 是可由其他动作补回的金额。〔[C04] 309–314，[C18] 258–261、417–421、478–481，[C22][C23][C24] 第 7–8 行，[C47] 21–26，[C53][C54][C55][C64]〕

即使把全体提案所有正收益都记给赢家没换号的窗，仍有下界。这个不等式允许两方选中不同动作，也不要求策略在这些窗上自己保号。〔[C04][C49][N02]〕

$$
 E[(1-B_h)(H_w-X_+)]\ \ge\ H-W_B-P.
$$

| 先验与拟合 | 未出手的可替换窗数 | 完美撤销收益上界 P | 保号上界减 P，下界 | 原事后赢家未换号窗的差额下界 |
|---|---:|---:|---:|---:|
| 中位数 06 | 1 | 25.370 | 23.79 | 20.76 |
| 中位数 07 | 0 | 24.831 | 29.75 | 26.32 |
| 中位数 08 | 1 | 20.742 | 35.88 | 29.85 |
| 均值 06 | 0 | 30.055 | 19.10 | 16.08 |
| 均值 07 | 1 | 29.811 | 24.77 | 21.34 |
| 均值 08 | 706 | 26.794 | 29.83 | 23.80 |

表中上界向上、下界向下舍入。最后一列仍除以全体权重，未按子组归一化。两条策略三颗平均的下界分别为 **25.65 和 20.41 mm**。即便把所有原事后赢家换号的窗交给事后最优，其他窗只在原提案与不动间事后择优，仍留下这部分差。它定位了缺口发生在哪类窗，不能说明原策略在这些窗上改报原编号后会怎样。差额可来自另一个动作更好、个别窗没有提案等。〔[C48][C49] 24–44，[N02]〕

### 3.3　另外两个较窄的反事实

- **保号提案可随时撤销。** 令 $D_{11}$ 为两指示均变化的全体位移贡献。保号提案位移至多 $D-D_{11}$，其中还放宽留下 01 格。最高收益至多 $(D-D_{11}+G_s+10^{-6})/2$。六组相对删动作后的差额 $H_s-G_s$，至少还剩 **62.81%、69.60%、73.12% 和 55.91%、64.28%、65.74%**。三颗平均的剩余金额至少 30.66、27.51 mm。分母若改回原始差额，均值 06 的下界只有 46.28% 左右，不能跨口径说六组都过半。〔[C15][C16][C17][C45] 99–114、146–161，[C47] 34–48，[N02]〕
- **只准补救策略换号时的亏损。** 保号动作照原样，换号动作事后挑执行或不动。01 格位移总额至多该格全体权重乘以组内最大 $d_0$，记为 $D_{01}^{上}$。于是收益至多 $G_s+(D_{11}+D_{01}^{上}+b+10^{-6})/2$。六组中最大上界也低于原菜单 H 的 **23.09%**，最多能补的原差距份额逐组都小于 **6.63%**。换号动作上改报另一条轨迹不在这个对手内。〔[C11][C13][C14] 51–54、207–209，[C44][C45] 100–115、147–162，[C47] 34–48，[C61][C62][N02]〕

这几种反事实有重叠，不能把结果相加。它们全是已实现样本上的确定性界。没有新评分，没有把事后开关当成可部署策略。〔[C44][C46][C48][N01]〕

## 四　MTR 的两张表先读什么

**我不同意把恒等式本身列作到表便能算出的值。** MTR nuPlan 的锚是每颗模型自己的原始首选查询，按 NMS 前的 64 路保留身份。$M_a$ 是对动作 a 仍报原查询的改善，$K_a$ 是改报新赢家带来的有符号差。$H_Q$ 允许所有动作、均强制报原查询再择优。它包含 $H_s$ 能选的全部动作。报告的两张表分别固定事后赢家 h 和嵌套折外 G_direct 动作 g，均含弃权。〔[C01] 49–52，[C02] 50–60、77–89，[C06] 101–104、144–157，[C50] 8、13，[C58][C63]〕

1. **直接可读的删动作比较。** 有 B4 的 $H_s$ 及策略表里换号窗的总收益贡献 $b_g$ 时，差距缩小量为 $L-b_g$。取该组总收益，不能只取 $K_g$。这个比较可与本轮 AutoBot 的删动作练习并列。两条策略的身份仍不同。〔[C04][C06][C63][N02]〕
2. **固定原查询的比较。** 下式各项均取同权均值，$G=M_g+K_g$，分子不换策略动作。因逐窗可选 h、g、保号赢家或不动，有 [C02][C06][C58][N02]

$$
(H-G)-(H_Q-M_g)=H-H_Q-K_g\le\min(K_h, H-H_s,H-M_g)-K_g .
$$

若右端不大于零，改报编辑后的最高概率查询没有扩大这条策略相对事后最优的差距。右端为正时，单凭这个上界无法判断方向。删动作的差距缩小量减去固定原查询的差距缩小量为 $(H_Q-H_s)-E[B_g M_{g,w}]$，含两张表未覆盖的重新择优余量。〔[C06] 144–154，[C58][C63][N02]〕

**一个反例。** 原生误差 10。保号最优误差 5。h 换号，实际误差 3，强制原编号为 6。g 换号，实际误差 4，强制原编号为 5。另有一个落选的换号动作，实际误差都为 9，只将它的原编号误差从 7 改成 2。两表照旧是 $(H,M_h,K_h)=(7,4,3)$、$(G,M_g,K_g)=(6,5,1)$，$H_s=5$。但 $H_Q$ 从 5 到 8，目标差从 **+1 变为 −2**。这是构造的误差表，不是 MTR 观测。〔[C48][C49] 46–56，[C58][N02]〕

**最小的信息需求。** 方案第 154 行和候选代码第 28–29 行给换号动作另存编辑后的原查询 ADE。若正式链路确实按此保全，未换号动作沿用已报 ADE，正式动作域内按窗取最小误差、含不动，再按原权重只归约出逐颗 $H_Q$ 即可给出净差。先用上述界。若不足以判断且确需精确数，再由统筹核留存和授权。无需为这个均值设计新前向。代码不证明实物齐全，不把证书装批和正式装批的锚交叉使用。〔[C06] 152–157，[C07] 11–31，[C59][N01]〕

## 五　什么最值得补

**第一顺位是同口径的第二个架构。** Wayformer nuPlan 开发集已有日等权 H 为 56.652、46.442、58.167。方案列出 B4，已核 CL1001 供体表和 CL1085 的原终点不能给出 $H_s$。最小请求是由有权保管方先核有无现成 B4 第 3 项、同一分母的 B1 与首选编号定义，再取逐颗点值及支持。若没有表，须同时有原生与动作最高概率编号、相应 ADE、合法动作域和权重才谈重算。这个结果能复核菜单层。要复核策略层还要有同起点、可定位的折外动作。开发与留出分别处理。〔[C05] 43–56，[C33] 46–58，[C34] 16–42，[C35][C36] 15–24，[C37][C02] 112–125，[N01]〕

**第二顺位是给命题配对。** 损失 L 的带回答“删掉这些动作少了多少 mm”。若关注保留八成，单有 L 的带仍不够。对先平均金额再相除，可直接检验同权的 $H_s-0.8H$。逐颗比例平均是另一目标，需要每次共同重抽后逐颗求比再平均。八成是看数后描述，不能用作原通过线。更贴近审计一的量是两种受限菜单与给定策略的剩余差额。〔[C04] 256–274，[C01] 39–41，[C65][C66][N01]〕

- 原规比值、份额报点值。若另获准做探索性配对分析，先用同窗差，按原录制和车日权重形成每日序列，三颗使用同一组城市分层日抽次，按原退化条件处理。对 H 与同编号 H 的差，按车日配对的汇总及城市层已足够。历史程序列出这些字段和窗口标量，不能由它断言今天仍可访问。原配对之外的新比值带也须单列来源。〔[C04] 257–263，[C08] 8，[C18] 478–481，[C25] 91–102，[C26] 198–205，[C27] 257–264，[C55][C65]〕
- 用现有三颗同编号 H 的边际带和 CL247 合并 H 的显示端点，仅在它们同时覆盖的条件下做外包，合并金额之比约落在 **63.55% 至 100%**，上述配对线性量的外包约为 **−11.91 至 +16.59 mm**。外包没有利用配对协方差，现有点值不足以保证总体保留八成。〔[C08] 65，[C22][C23][C24] 第 8 行，[C45] 54–70，[N02]〕

**主表 S 另核。** 台账（一）594567 与 CL259 对得上。主臂的 jS 在计算时产生，已核的导出逻辑写各臂总收益、出手等，S+cheap 的范围指示不能定位 S(F0) 的动作。仅凭所核出口无法重算主表 S 的 b。不能排除后来有独立保全。本轮不申请为此重做选择。即便取得 B，要谈 S 兑现比例还需要以校准为起点的全菜单及其保号版。〔[C28] 345–360、405–452、528–536、641–656，[C29][C31][C50] 4–6，[C56][C57][C36]〕

已收结果足以说明弱策略不能替代主表证据。AutoBot nuPlan 开发集 S 对 C-med 为 +7.620，对 N6 为 +2.501，对供体先验选臂为 +3.239 mm。留出上 S 比同窗同校准菜单等概率替换多 7.076 mm。它们支持分别讨论实际选择与修正基准，均不能按是否换号归因。〔[C30] 27–28、43、91，[C03] 327–328，[C50] 4–6，[N01]〕

## 六　回到五模型八格

| 模型 | 本轮对论文的影响 |
|---|---|
| AutoBot | nuPlan 开发集增加第一项审计的限定结果。留出未核到同表，WOMD 不借该比例。WOMD 对照随样本范围变化。〔[C02] 112–125，[C03] 10–16〕 |
| Wayformer | nuPlan 开发集优先复查 B4。留出按已定校准菜单处理。WOMD 对固定修正族的比较单独成立，不能替代编号证据。〔[C03] 12、330–331，[C05][C33][C36]〕 |
| MTR | nuPlan 先读删动作差距和有符号上界。WOMD 的低速预先分析另列。本文未据运行进度填任何结果。〔[C06][C38][C39][N01]〕 |
| NDPNet | WOMD 对 N6 与对 CG 的判断不同。低速组有正改善的点值，不能用来解释 AutoBot 的换号。〔[C03] 12，[C41] 147–152〕 |
| DenseTNT | WOMD 是对统一增益主张的反例，沿用正控例外与内部限制，不重列数值。〔[C03] 12、247，[C02] 120〕 |

**保留审计主线。** 第一项问事后空间如何构成，第二项问直接修正能取得多少，第三项比较实际替换与同先验修正。保留 W4、W2 与本格参照、W1、S 对 CG。修正族是比较对象。首选编号审计不能代替这些对照。〔[C03] 8–16、24、70，[C04][C50][N01]〕

**低速复核没有翻案。** AutoBot 和 NDPNet 的 WOMD 最低三层，S 相对校准分别约 −1.113、+1.112，CG 约 −9.407、+0.010 mm。让低层 CG 退回校准后的全窗差分别约 −0.302、+0.293。前者表现为少亏，后者为正改善。1.686 与 1.687 仍可由显示精度相容。MTR 看原分组的配对组间差、两臂对校准及回退对照，另报固定速度小于 0.05 m/s 的近静止组。〔[C02] 127–147，[C38] 16–21，[C39] 9–15，[C40] 57–65，[C41] 144–152〕

## 七　复核前提与范围

- 第零步。[两份原件及旁证](records/receipts.txt)核对摘要、记录摘要、末行及技能版本。未发现与收件身份矛盾的观察。分歧在推论强度与聚合定义。〔[C01][C02][C42][C43][N01]〕
- 前提。本文各行引文对应下列原件。开发集用 [C04][C08] 至 [C27] 与原复核凭据 [C32]。主臂、后续架构与跨格范围用 [C03][C05][C06][C07] 及 [C28] 至 [C41]。两份来往稿和[台账索引](records/ledger.txt)为讨论背景，台账不替代数值原件。低速部分复用先前对原表的复算及舍入检验。〔[C01][C02][C50][N01]〕
- 工具及原始输出。Python 3.9.13 标准库。[策略与位移](records/gate_value.txt)记录 40 份预置摘要和 3 份观察摘要，核四格加和、位移、分组权重、三颗与合并锚。[逐颗再平均](records/seed_average.txt)复核比例。[覆盖量及反例](records/available_actions.txt)复核六组计数并构造两种方向。脚本摘要、退出码及运行前后值见各输出。正文上界下界按保守方向列示，普通点值按显示精度舍入。〔[C44][C45][C46][C47][C48][C49]〕
- [本轮命令扫描原件](records/scope.txt)覆盖本会话记录 7591–7920 行的 46 个调用，无模式命中。补记嵌套工具及截点后工作为定位本地明文、生成本件、核摘要及本机 v6 核验。未开真值、逐窗、私表或封存判断，未接站、联系其他会话、外发、改登记或实验。未调用付费咨询，无新增执行验收项。〔[C51][C52][N01]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_HQ_EVIDENCE_R2_20261226.md | 8906ea903a626debc289cd80dc3d9025830d007de9005e695d2d6bdfa37d3247
C02 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\HQ_EVIDENCE_20261226_r2.md | 2babf6ed9d9bc124bc7a29e61c0330caebb998c9ae810c714adb12579036f754
C03 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C04 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C05 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C06 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C07 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C08 | sha | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4
C09 | sha | T5\cl247_bias_audit_native_rerank\SPEC_CL247_v1_0.md | 310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f
C10 | sha | T5\cl891_gain_by_flip_cell\exec\REPORT_CL891.md | 3be557a05f1127c151876696b9e1e661cfc6fdf0fe6b01ac094795cbd8fe2d63
C11 | sha | T5\cl891_gain_by_flip_cell\exec\RESULTS_CL891.json | 5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a
C12 | sha | T5\cl891_gain_by_flip_cell\exec\gain_by_flip_cell.py | a564ac9a08e919c1f59e1c801f24df50d7534496f7f6166afbfa43e0b35c7200
C13 | sha | T5\cl887_flip_definition_overlap_count\exec\RESULTS_CL887.json | 7a401191eda5417f59a59c6d480bece55e73bd08a382fceaafb546a0742be210
C14 | sha | T5\cl891_gain_by_flip_cell\exec\count_overlap_r2.py | 4174ed2ef40abea80bb04ebd6af9ec14a08c0e52aadf38ee1b5fc9b1b46588c7
C15 | sha | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f
C16 | sha | T5\cl900_excess_over_displacement_bands\exec\RESULTS_CL900.json | 964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8
C17 | sha | T5\cl900_excess_over_displacement_bands\exec\excess_displacement.py | aa927fb18827f8171be10287d8483adbb57a75df514bb148523c57f039ba3384
C18 | sha | T5\cl152_seed2_oracle_descriptives\cl152_desc.py | 072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59
C19 | sha | T5\cl182_seed1_scoring_store_b6\results\desc_fetch\desc\out\T1_B1.csv | 943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49
C20 | sha | T5\cl152_seed2_oracle_descriptives\results\out\T1_B1.csv | f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67
C21 | sha | T5\cl167_seed3_scoring_and_descriptives\results\out\T1_B1.csv | 630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e
C22 | sha | T5\cl182_seed1_scoring_store_b6\results\desc_fetch\desc\out\T3_B4.csv | 3281604f5025d7f3c378324590df27f78e0b93957c66dc36a5d50d53321a4f6e
C23 | sha | T5\cl152_seed2_oracle_descriptives\results\out\T3_B4.csv | 5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649
C24 | sha | T5\cl167_seed3_scoring_and_descriptives\results\out\T3_B4.csv | 4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615
C25 | sha | T5\cl182_seed1_scoring_store_b6\REPORT_CL182.md | 9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79
C26 | sha | T5\cl152_seed2_oracle_descriptives\REPORT_CL152.md | dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd
C27 | sha | T5\cl167_seed3_scoring_and_descriptives\REPORT_CL167.md | 206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35
C28 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291
C29 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C30 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C31 | sha | T5\cl259_direction_prior_selection_controls\CODE_FREEZE_CL259.md | e6cfbd9bad1329f9ea07665b65f5ec4f3986f9256f7b0d081638ad36ef6129a2
C32 | sha | T5\cl903_gate_cl900_delivery\GATE_CL903_CL900_DELIVERY.md | eda455c2262f3cf04fdacba5b9ee89f3e8ee7f21f8bbe25a286fa61c54807635
C33 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_SUPP02_FDE_r2.md | fe82a27c10e96d7ad8557035188b50ed551514e48a93cb3023ae37d02e069735
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\REPORT_CL1085_WF_D2B_FORMAL_r3.md | 2d4ef88c947f023fca916c325db787dd02fb173eece44be0a16a6eb59a76ab9a
C35 | sha | T5\cl1088_gate_cl1085_wf_d2b_formal_return\GATE_CL1088_CL1085_WF_D2B_FORMAL_RETURN_r2.md | 861b091d9b14bee443084f8e6086897b6270ad7cb9daa9716c13caf6a5fc5847
C36 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C37 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C38 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C39 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_COORD_STATIONARY_BEFORE_06_20261226.md | efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402
C40 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\envelope_checked.txt | 9489c98f798a48e9774459bb016df43262340921f2e14ec6472ad2e218e92577
C41 | sha | T5\cl_mainline_private_20261226\hq_low_20261226\records\audit.txt | 8ca1960ae90bd09006fe54e1abee7eedfe8b0dc5eeb8e29142e3d300622c74e6
C42 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\receipts.py | 40468111afcf869b3bdea2b8c71691ead8d96f15fba6627f3ac02c08e3453ba7
C43 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\records\receipts.txt | 8a9987d8044b2af014f320298c4d534f6c4fea64eba6418ef3b38cf4c3afde68
C44 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\gate_value.py | fe0fb1129b7ab422ff5ec3e4d5520b13c3aa9ab21f079376e967443e31657929
C45 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\records\gate_value.txt | d364f54f3a7fae97fb1254732ad675c1604ba94208c7856049b419c87698ee12
C46 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\seed_average.py | e6d47b2d6f3cbaed7a424028f731cfb930d72f00f57ce680cb56e81f833a83d7
C47 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\records\seed_average.txt | d410c5868598ffe5e1bcb0bc8aa85b50aa2713960c26b3f864dbd855cadfd8d6
C48 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\available_actions.py | 563023dee28499bfa2c18ca7382ea51b4c3ae9dab62b8db4b15b9b73060929b0
C49 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\records\available_actions.txt | 1081f48a90dd95b20411a1ed2f17c15aeaecdd2f71b899e58f9d523f2d9a3415
C50 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\records\ledger.txt | c1ea1d2853e08ad24f23eb92958b6c4a835ae8a1870eab38709acabb8204373c
C51 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\scope.py | 8946692534f55176bcd86ab26c36e44bda41f4b38235da82901b872318adcbb4
C52 | sha | T5\cl_mainline_private_20261226\hq_policy_20261226\records\scope.txt | 12060a58f032e5ef75de8d4ed605689553402e3c720017c648e9ae0278ba4727
C53 | line | T5\cl152_seed2_oracle_descriptives\cl152_desc.py | 260 | contains "row['Hs'] = row['H_top1'] * row['s_star']"
C54 | line | T5\cl152_seed2_oracle_descriptives\cl152_desc.py | 261 | contains "row['H_same'] = _pos_max(D[swap & (top1 == m0)])"
C55 | line | T5\cl152_seed2_oracle_descriptives\cl152_desc.py | 480 | contains "'Hs', 'H_same'"
C56 | line | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | 405 | contains "actS, incS, prdS, jS, selsS = s_arm"
C57 | line | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | 647 | contains "cols = list(PW)"
C58 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 146 | contains "Both terms are signed."
C59 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 29 | contains "loss['native_winner_ade_mm'] = query[base_mode]"
C60 | line | T5\cl900_excess_over_displacement_bands\exec\excess_displacement.py | 146 | contains "mass = alpha * d"
C61 | line | T5\cl891_gain_by_flip_cell\exec\count_overlap_r2.py | 208 | contains "[0, .25, .5, .75, 1]"
C62 | line | T5\cl891_gain_by_flip_cell\exec\gain_by_flip_cell.py | 134 | contains "int(kb[0] != k0)"
C63 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 148 | contains "switched/unswitched contributions and counts"
C64 | line | T5\cl152_seed2_oracle_descriptives\cl152_desc.py | 421 | contains "'H_same'"
C65 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 259 | contains "只报点值"
C66 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 272 | contains "U_p / H̄"
N01 | nocode | 作者对文稿、证据范围与研究优先级的判断及本次工作记录，无执行授权。
N02 | nocode | 定义、代数、条件推论与合成例的解释，非新增终点。
```
