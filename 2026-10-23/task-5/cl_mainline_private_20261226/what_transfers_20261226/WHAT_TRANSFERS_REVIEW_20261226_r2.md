# 论文主线总表（六）补记　照搬同一次替换，究竟损失在哪里？

Tier 1 - 科学判断与英文改稿。错把事后可找回的差额当成部署收益，会夸大输入选择的价值。用原始汇总、事先规则与下列反例复核，保留不同判读。〔[N01]〕
Action: none

2026 年 12 月 26 日，主线总表（二），仅供负责人原账户内部使用。接[总表第六版](../../cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md)和[上轮增补第二版](../transfer_review_20261226/BOARD_TRANSFER_AND_MENU_20261226_r2.md)。本页修订上轮的科学侧重点和文稿，不改变登记、实验及取数权限。〔[C01] 7–15，[C03] 7–13、70–101，[C05] 20–39〕

## 一　我会怎样改论文

**第一项审计。** 正文报跨训练实例照搬同一次换出、换入的保留率，并说明来源赢家看过真实未来。三格“轨迹匹配约六成”放附录。直接抄轨迹的恒等式给了一个参照，但没有解释六成。可以留下更强的一句：即使来源决定哪些窗出手，目标实例上选哪次替换仍关系很大。具体界和局限见第二节。〔[C01] 17–36，[C09] 122–149，[C26] 40–86，[C40] 7–22〕

**第三项审计。** 借菜单的问题确实提得早。我收紧上一稿的“读后”说法。CL259 在该轮开发计算前把差值写成终点，WOMD 事先列了必报描述臂。后来才决定把这条对照提到主文。原规则对“是否需要本窗换对象前向”仍判未定。本文另分开回答“本窗菜单能否胜过这一种借法”和“同一组事前特征若直接用于输出修正会怎样”。〔[C03] 92–100，[C14] 3–9、77、100–105，[C17] 11–35，[C18] 368〕

**跨模型主张。** 仍先交代相对校准的直接修正 W4、两条策略差 W2、相对校准的选择 W1。按本轮引用的总表，四个已收 WOMD 格的 W2 原带上端均低于各自参照，方向有反转，DenseTNT 保留 K6 正控例外。AutoBot 的 nuPlan 留出两条 W2 带均高于零且包含本格参照。不能用三格借菜单差覆盖这组反例，也不能将开发结果并入留出。〔[C05] 23–39、108–120，[C03] 84–94〕

## 二　固定来源的出手决定，能从现成表里分出什么

### 2.1　先问谁决定出手，再问出手后选什么

每一窗、每个有序来源 i 和目标 j，在同一模型三个训练实例共有的合法单换键上比较。来源的最好单换严格优于原生才出手，记为 $b_i=1$。不出手时三法都保留目标的原生预测。出手时 F 用同一对物理对象，D 重新找最像来源位移的替换，P 重新找最像来源赢家轨迹的替换。D 和 P 的搜索里不含“不动”。一切改善均按三秒首选轨迹 ADE 的下降计，单位 mm。〔[C10] 569–598、775–786、857–866，[C43]–[C47]〕

记目标替换 a 的改善为 $X_j(a)$，$m_j=\max_{a\in R}X_j(a)$ 允许为负，$h_j=(m_j)_+$。空菜单时两边都不动，各项记零。取用同一来源门的任一种方法 k，出手时选 $a_k$，$G_k=E[b_i X_j(a_k)]$，$H=E h_j$。这里 E 在共同有效窗和六方向上等权，先平均金额。逐项加减 $b_i m_j$ 就可分成三项〔[C10] 576–598，[N02]〕

$$
H-G_k=\underbrace{E[(1-b_i)h_j]}_{\text{来源未动，目标有正收益}}
+\underbrace{E[b_i(-m_j)_+]}_{\text{来源动，目标的最佳替换仍亏}}
+\underbrace{E[b_i(m_j-X_j(a_k))]}_{\text{已经出手，和目标最佳单换的差额}}.
$$

上式逐窗验证见 [C39][C40] 7。三项非负。前两项之和等于来源与目标对“是否值得换”意见相反时的 $|m_j|$ 加权额，三种搬法完全相同。第三项记为 $L_k$。因此 $L_F-L_P=P-F$，从而 $L_F\ge P-F$。这里没有假设每窗 P 优于 F，也不需要轨迹距离等于损失差。〔[N02]，[C39][C40] 7〕

|WOMD|H|F|D|P|已出手后 F 的差额下界，占 H−F 至少|两项出手分歧之和至多|
|---|---:|---:|---:|---:|---:|---:|
|AutoBot|75.106|31.241|34.660|46.827|15.586 mm，35.53%|28.279 mm 〔[C06] 82–86，[C40] 8–12〕|
|Wayformer|44.172|4.794|13.542|27.937|23.142 mm，58.77%|16.236 mm 〔[C06] 149–153，[C40] 13–17〕|
|NDPNet|36.440|6.392|14.057|21.797|15.405 mm，51.26%|14.644 mm 〔[C06] 214–218，[C40] 18–22〕|

界由未舍入金额计算，下界截低，上界取高。后两格，即使把 P 剩下的全部损失都归给“哪些窗出手”，也不够解释 F 损失的一半。AutoBot 只能保证约三分之一。这一项也包括目标所有替换都亏、换另一个仅能少亏的窗。不能把这项限定在双方都能赚的窗，不能称“挑对象的因果份额”。限已评数据，未估计总体下界或相邻差的配对带。〔[C26] 40–60，[C40] 7–22，[N02]〕

**随机参照怎样放。** 三格全可换窗均匀单抽、空菜单记零，平均改善依次为 −1.324、−0.752、−1.084。它没有沿用来源的门。即使给单抽一次看答案后撤销的权利，其期望也只有 8.015、4.182、3.085，仍低于三格 F 的点值。逐窗均匀抽取收益的正部上界也覆盖“仅来源出手才均匀抽”。这是比简单负均值更严的参照，但没有给相应差一条新的配对带。〔[C06] 89–92、156、221，[C11] 145–160，[C12] 145–160，[C24]〕

**不写“超过一半收益不共享”。** 同一赢家的可移植性、三颗一起看未来选一键的上界、决策时能取到的收益，是三个量。三颗共用一键的事后上界为 61.681、32.372、28.121，均超过各自 H 的七成。它自身也可能由事后搜索产生，不能反过来证明共享机制。最简反例是在一维中原生预测 0、同一菜单给出 ±1、未来等概率 ±1，按绝对误差评估。各颗知道未来后都能满分照搬。若事前信号准确给出符号，决策时平均改善 1，若独立则最佳平均改善 0。两种世界的事后表完全相同。〔[C03] 70–78，[C26] 36–39，[N02]〕

### 2.2　直接抄轨迹何时恰好是满分 〔[C26] 61–74〕

令 $e_i$ 为来源原生误差，$w_i$ 为来源事后赢家轨迹，未换时为原生。其误差 $q_i=e_i-h_i$。假想连未换窗也直接把 $w_i$ 输出到目标侧，改善 $c_{ij}=e_j-e_i+h_i$。同窗、同权、成对反向都在时，$E c_{ij}=H$。这是**平均金额之比**等于 100%。论文表 T 则把各方向的平均改善除以各自目标平均上界后再平均。〔[C08] 1917–1925，[C10] 857–866，[C26] 61–72，[N02]〕

|WOMD|P 平均金额 / H|P 逐方向比值的均值|P 六方向范围|
|---|---:|---:|---:|
|AutoBot|62.35%|61.83%|56.01% 至 72.26% 〔[C26] 42–45〕|
|Wayformer|63.25%|63.24%|60.67% 至 64.68% 〔[C26] 49–52〕|
|NDPNet|59.82%|59.78%|56.50% 至 62.35% 〔[C26] 56–59〕|

仅 AutoBot 已能复核这个区别。假想直接抄的六方向比值从 85.43% 到 113.57%，其平均是 99.696%。超过满分也不矛盾，直接抄来的预测可以在目标可达菜单之外。按原程序保留来源弃权动作后，假想直接抄的平均改善变为 $H+c$，其中 $c=E[b_i(e_j-e_i)]$。弃权比例小本身不能给出 c 的毫米上界。〔[C26] 61–74，[C10] 588–591，[N02]〕

**距离下界要说清分母。** 令 z 为 P 实际输出，d 为两轨迹间的 ADE，$\ell$ 为对已实现未来的 ADE。成对平均下 $H-P=E[\ell(z)-q_i]\le E d(z,w_i)$，右边包括来源弃权时两条原生预测的距离。若只计出手窗但还用全体分母，则 $E[b_i d(z,w_i)]\ge\max(0,H-P+c)$。这里最近距离只在真实替换中求最小。两颗的（原生，唯一替换）为 (2,1)、(1,1)，未来为 0，来源平手就不动。唯一出手方向精确匹配，出手距离为 0，双向 H−P 却是 0.5。不能直接照原稿第 26 行标成出手时到最近替换的距离。〔[C01] 17–27，[C10] 582–597，[C26] 73–74，[N02]〕

### 2.3　为什么恰好六成仍然未知 〔[C25][C26] 75–86〕

**定向反例。** 我固定每格三个目标上界、六向 F 与 D、三颗共同最优金额、均匀抽取和均匀抽取可撤销的合并金额，另造三个实例共享的 140 个键。未来取原点，每颗取夹角 120° 的单位方向，原生半径为 $120+H_j$，自身赢家半径为 120。给每个来源设置按同键、位移近邻、轨迹近邻搜索会选到的键。改变最后一类的半径，让该方向的目标改善为 $D_{ij}+t(H_j-D_{ij})$，其余填充键补平随机量。程序按轨迹重新找赢家和两个最近键，没有把预定键直接当结果。〔[C25] 84–138，[C26] 75–83〕

|六方向比值均值|构造 t 为 0.1|已交汇总|构造 t 为 0.9|
|---|---:|---:|---:|
|AutoBot|51.59%|61.83%|94.62% 〔[C26] 75–77〕|
|Wayformer|37.63%|63.24%|93.07% 〔[C26] 78–80〕|
|NDPNet|44.74%|59.78%|93.86% 〔[C26] 81–83〕|

九套构造的定向选键均相符，上述固定量的最大绝对误差小于 $5\times10^{-14}$ mm。另有平均最近距离同为 0.4、H 同为 1 而 P 为 1 或 0.6 的例子。距离只给损失差设限，朝哪个方向偏离也重要。构造没有匹配各颗原生误差、真实场景分布、菜单大小、弃权次数及训练生成过程，不能当作全约束可行区间。它足以排除“抄轨迹满分加上所列金额就推出六成”。三组拟合共用场景，18 个定向点值全为 F < D < P 仍值得留作诊断，不据此开启新的实验。〔[C25] 84–146，[C26] 75–86，[C03] 33–35，[C07]，[N02]〕

## 三　借菜单到底验证了哪件事

### 3.1　问题提得早，原来的判读也要一起继承

1. **AutoBot nuPlan 开发。** 11 月 18 日 CL259 是已有 CL253 后追加的开发研究。该轮派发前修订中增列借菜单，七个指定终点包括 E7。原程序对三个训练实例取逐日平均，同一配对报告器处理 E7。2,915 窗、日等权，E7 为 +3.239 [0.856, 5.622] mm，名义 98.75% 带。点值仅约高出参照 0.054 mm。甲级的规则是点值达到参照、带下端高于零。不要写成下端已过参照。〔[C14] 3–9、19、77、92–105，[C16] 543、569–570，[C17] 11–35，[C26] 31–35〕
2. **原七终点问题。** K1–K5 与 E7 为甲，K6 对 N6 为 +2.501 [0.630, 4.373]，是乙。七项未全为甲，也无任一上端低于参照。原报告按 §6.2 第四种情形判未定。E7 支持相对指定借法有改善，“必须做本窗替换前向”仍没有通过原判据。〔[C14] 100–105，[C17] 22–35，[C26] 32–35〕
3. **WOMD。** 11 月 20 日的补充说明 04 已明列分别调参、必须报告的描述臂。12 月 6 日文件证明当日已有开读安排。不能单凭派发时间确定实际首次打开时刻。12 月 26 日配对分析按三颗逐窗平均、5,858 场景等权、同一 20,000 行重抽表取 2.5% 与 97.5% 分位。可以称为事先列明的对照在三个已核格中方向再现。选这三格作主文证据和作跨架构概括都在读后。这里没有预设的三架构联合确证，也不用 W2 的 Δ 给借菜单评级。〔[C18] 3、352、368，[C19] 46–48、63，[C35] 5，[C11] 46–109，[C12] 748–765、819–832，[C03] 96–100〕

### 3.2　一个会改变主句的比较

S 用本场景可替换对象产生的候选轨迹位移。B 表示借菜单臂，按同一速度层、另一场景、速度名次最近的既定规则取整套位移，受体侧打分和兑现，无供体按原规则弃权。两臂沿用同族输入特征与评分规则，各自调参，不能声称固定了每窗预测修正、尺度和门。AutoBot 15 个外折中，仅 3 个显示尺度相同，显示门槛没有相同项。另一个常用的供体比保留自己的菜单，换一个误差目标后重新事后择优，二者回答不同问题。〔[C15] 194–206、243–249，[C18] 368，[C19] 48，[C21] 34–38〕

以相对同一校准的改善为正，恒有 $S-B=(S-N6)+(N6-B)$。借菜单较弱时，本窗菜单领先它很多，可能仍和直接修正很接近。下表全部窗，mm，方括号为各差的原配对名义 95% 带，端点向外取。〔[C03] 81–94，[C11] 46–109，[C40] 8–22〕

|WOMD|本窗减借菜单 S−B|直接修正减借菜单 N6−B，点值|S−N6 即 W2|S−带门修正 CG|
|---|---:|---:|---:|---:|
|AutoBot|6.672 [4.918, 8.500]|+5.464|1.209 [−0.574, 3.071]|2.309 [−0.318, 5.211] 〔[C06] 100–107〕|
|Wayformer|1.499 [0.856, 2.147]|+0.054|1.445 [0.828, 2.086]|0.983 [0.391, 1.577] 〔[C06] 165–172〕|
|NDPNet|0.393 [0.027, 0.761]|−0.110|0.503 [0.092, 0.909]|0.291 [−0.065, 0.647] 〔[C06] 235–242〕|

- **AutoBot 是反对把借菜单放在唯一主位的最好例子。** N6−B 约占 S−B 的 81.9%。即使只把两条名义带作矩形投影，N6−B 的端点仍为 [1.847, 9.074]。只有在两条各自达到所称覆盖率的前提下，联合覆盖才由并集界保到至少 90%。这并非直接配对区间。占比只是换参照后的金额恒等式。〔[C40] 8–12、23，[N02]〕
- **Wayformer** 点值上 N6 与 B 很接近，同时带投影也支持 S 超过格内所列十个固定直接修正。**NDPNet** 借菜单点值反而超过 N6，S 对 CG 的带跨零。不能写三家都击败充分调好的直接修正，也不把样本中挑出的最佳固定均值与按内折选臂混写。〔[C05] 108–120，[C06] 165–172、235–242，[C40] 13–22〕
- **尺度边界。** 借法改变了可达位移、方向、候选数和动作门。仅凭 S−B，不能区分识别到了重要对象、恰好有更合适的输出位移、或调参改变了触发率。配对对象是预查询所用的信息和建模规则。枚举本窗替换另有前向成本，不能主张信息总量或计算预算完全相同。〔[C03] 92–94，[C18] 368，[C19] 46–48，[N01]〕

### 3.3　五个模型如何收口

- AutoBot、Wayformer、NDPNet 的上述三个配对差按名义边际带呈现，逐一标出训练实例范围。Wayformer 六向原金额 95% 带均在零上，98.75% 带中有一向下端 −0.489。它们不能代替六向平均差、相邻搬法差或跨拟合抽样的不确定性。〔[C13] 31–36，[C03] 99–101〕
- DenseTNT 已有普通照搬的登记行，与这一轮两种几何搬法分列。后两列原交付明确不采用，不能据此删除其已有普通照搬结果。借菜单差仅证实有计算路径，未核到可用实物行。MTR 06 打开前已有文字预测，预测、已开读与合并结果分列。两格的 S−B 均不填零，不猜方向。〔[C05] 243–251，[C09] 204，[C11] 48，[C36] 9，[C37] 22–25，[C01] 43、58–68〕
- 我仍建议若负责人另准，DenseTNT 只取原全窗配对行，MTR 合并后按同口径一行，无论方向均报。任一新格点值反向就撤回“已收格方向一致”的扩展说法，点正带跨零就分开写点值与区间。即使两行都正，也只扩大这套借法的证据。当前不新增取数、不延长照搬诊断线，不把两行缺失当作写论文的前置。〔[C20] 第五节，[C37] 22–25，[N01]〕

## 四　可直接替换的两段英文

下文为三格已有同口径结果的内部讨论文本。定稿配完整表，表内列出 DenseTNT 已有普通照搬与各模型缺项。〔[C01] 46–56，[C05] 243–251，[N03]〕

> **How much hindsight gain transfers with the same swap?** For each ordered pair of training runs of the same architecture, we used the observed future to choose the source run’s best single swap. If no swap reduced 3-s top-ranked ADE, the source kept its original input. The target run then repeated the source’s swap or abstention. On WOMD, the mean of the six ratios of transferred gain to the target run’s own hindsight gain was 41.4% for AutoBot, 10.8% for Wayformer and 17.5% for NDPNet. As a separate reference, choosing a legal swap uniformly whenever one was available increased mean ADE by 1.32, 0.75 and 1.08 mm, respectively. These estimates describe how well a specific hindsight decision travels between fitted models. 〔[C06] 82–89、149–156、214–221，[C10] 576–597，[N03]〕

> **Does it matter where the candidate displacements come from?** We compared two separately tuned selectors that used the same recipient-scene features and scoring rule. One scored displacements produced by swaps in the current scene. The other scored displacements borrowed from a different scene matched on speed. This contrast was specified in advance for a follow-up analysis of the AutoBot nuPlan development set. On WOMD, where the borrowed menu was a prespecified descriptive control, the current scene’s menu reduced mean 3-s top-ranked ADE relative to the borrowed menu by 6.672 mm for AutoBot, 1.499 mm for Wayformer and 0.393 mm for NDPNet. The respective nominal 95% paired scenario bootstrap intervals were [4.918, 8.500], [0.856, 2.147] and [0.027, 0.761] mm. Against a gated output correction using the same input features, only Wayformer’s paired interval lay entirely above zero [C06] (103, 168, 238). 〔[C03] 81–94，[C14] 77，[C17] 12，[C18] 368，[N03]〕

原稿末句“超过一半不共享”换成明确说明被搬运的动作。第二段末句专指 CG，不能挪作 N6 的结论。若篇幅只留一张表，保留第三节同栏比较，三种事后搬法移附录。〔[C01] 50、54，[C05] 23–31，[C06] 235–242，[N03]〕

## 五　补充查新怎样改变贡献句

### 5.1　按能改变哪句话排优先级

工作簿共 143 个不同编号及 DOI。119 条仍待正文，分为 P0 三条、P1 八条、P2 三十四条、P3 七十四条。已核相关章节 15 条，另两条只查版本差异、七条不单取。全表带 P1 标记的其实有 11 条，其中三条已核章，故“优先取前 11 篇”的分母是待取 P0 与 P1 合并。原表只看过摘要的 20 条是另一列历史状态。没有把命中题录、已取章节和完整实验核验混算。〔[C22] 查新清单、判断依据，[C23] 7–26、85–99，[C38] 3–4〕

**裁决问题。** 同一轨迹预测任务中，有没有把同一份事前信号分别用于挑选输入对象、直接修改原输入下的输出，并让两种替代策略在相同评估场景下独立给出误差？先查有没有两条真正可单独运行的臂，再核预测器及其权重是否相同、调参和前向成本如何。不能只搜“同一先验”几个字，也不能用对方没有配对置信带这一点抹掉已经做过的实质比较。〔[C22][C23] 13–23、94–98，[C38]，[N03]〕

|优先处理|已经知道的事|正文中要找的决定性证据|
|---|---|---|
|[IPF-RNet](https://ieeexplore.ieee.org/document/11801745/)，W0648|意图、邻车交互和残差修正同时出现。按清单及日志判断，未核全文。|核单独筛邻车、单独输出修正和两者合用。查意图是否同源、预测器是否固定。若有单臂对比，即便各自重训也要承认已有比较。〔[C23] 13，[C38] 6〕|
|[ARNet](https://www.researchgate.net/publication/388090586_ARNet_Adaptive_Refinement_Network_Using_Context_Filter_for_Motion_Forecasting)，W0552|阶段一预测引导上下文筛选。只掌握摘要线索。|查关掉筛选后，是否仍能用相同的第一阶段信号独立修正原轨迹。只关闭模块比较整网不足以认定。〔[C23] 14，[C38] 6〕|
|[Graph-CFRNet](https://www.researchgate.net/publication/408918076_Graph-CFRNet_contextual_fusion_refinement_for_multi-agent_trajectory_prediction_in_autonomous_driving)，W0664|公开图注列出关联表 3 的四种配置，按模块逐步增加，末步加入细化。|我会排在上述两篇后。核完整消融表及其他实验有没有单独修正臂。只凭图注不能排除。〔[C23] 17，[C38] 8〕|
|[Energy-guided diffusion](https://scixplorer.org/abs/2026SPIE14293E..0OW/abstract)，W0378|公开摘要有采样逐步引导、晚期引导和事后处理的比较。|保留作同一约束作用位置的邻近工作。对当前狭义贡献暂降到 P2，若涉及输入对象选择就恢复优先。〔[C23] 15，[C38] 7〕|
|[Ghoul 学位论文](https://theses.hal.science/tel-05110009v1/file/140980_GHOUL_2025_archivage.pdf)，W0555|据工作簿和日志，表 3.10 比较当前位置、匀速外推、扩大区域三种纳入规则。本轮没有独立打开原页。|用作邻居选择先例。只说已核表未见相应修正对照。〔[C23] 24、96，[C38] 3–4、9〕|

[LGR-Trans](https://www.sciencedirect.com/science/article/abs/pii/S1566253526005166) 的公开摘要体现车道筛选和终点细化，场景中选择何种信息已有邻近先例。[Beyond Accuracy](https://beyond-accuracy.github.io/) 已研究移除对象的敏感性和不同训练实例的变化。删除、排序不稳定、筛选邻居和细化预测本身均不宜写成首创。其余未取条目继续按原清单保留缺口，未重排原文件。〔[C23] 16、18–23，[C38] 5、8，[N03]〕

### 5.2　写作备忘的两句话

**现在可用的版本。** 这两句让读者知道实验究竟比什么，无须等所有正文到手。〔[C18] 368，[C19] 46–48，[C38] 3–5，[N03]〕

> We audit whether selecting which agents to include improves trajectory forecasts beyond what can be achieved by directly correcting the original prediction. With the forecaster frozen, we use the same pre-query features for both strategies and evaluate them on the same scenes. 〔[N03]〕

**若保留查新判断，单独限域。** 建议将“冻结”放入实际作优先权判断的那一句，避免前句有限定、后句扩展到整个领域。只对已经审过的范围负责。〔[C23] 95–98，[C38] 3–9，[N03]〕

> To our knowledge, the agent-selection studies we reviewed in trajectory forecasting have not reported this paired comparison under a common frozen forecaster with matched pre-query information. 〔[N03]〕

**翻案线。** 若既有工作已分别比较筛选和输出修正，但另行重训，正文要承认已有该比较，把增量落到冻结条件下同源信息的价值审计。若两臂共用冻结预测器和同源信号，删去优先权句。论文仍有五模型的检验设计、方向反转、相对直接修正的量级和事后机会与决策收益分离这几项可按实收范围评价的贡献。不能临时增加“对方没有五模型”“没有相同区间”来保住首次。〔[C05] 23–39，[C23] 94–98，[N03]〕

## 六　核对记录与边界

- **第 0 步。** 本机新稿与相邻回执按全文摘要匹配，用后缀 _2 的通过件。前一轮第二版同法核符。未见来稿身份冲突。科学分歧在分母、弃权处理和终点判读。台账（二）20:51、20:55 条及研究日志第 185、186、233 条定位见[阅读记录](records/reading.md)。未修改台账或备忘。本页建议依据记录所引的贡献句，不声称独立核过备忘 8.27 全文。〔[C01]–[C05]，[C27][C28] 5–16，[C38]〕
- **前提。** 第一节用原总表及前稿。第二节用首批第 122–149、204 行、程序和已准汇总的 18 方向结果。第三节追至 CL259 规格、程序、报告和 WOMD 冻结条款及第二批的配对原端点。第五节独读本机两张表的缓存内容和公开资料，未获三篇 P0 全文，未重跑前次专项查新。原始记录无权对外使用。〔[C05]–[C19]，[C22]–[C26]，[C29][C38]〕
- **本轮复算。** 标准库脚本、运行前后摘要与原输出见 [C25]–[C29]、[C39][C40]。三模型九套构造，另穷举两键有符号微例 1,250 次。第一版合成器把位移锚点符号写反，同一目标的两个来源键发生交换，方向平均会掩盖它。保留[首次输出](records/projection.txt)、[逐键诊断](records/trace_vectors.txt)和[原因及单行差异](records/geometry_change.txt)。只改合成锚点，第二版按同一目标及全部方向核实。实测原表与判据未改。〔[C30]–[C34]，[C25][C26] 75–86〕
- **工具与范围。** [C41][C42] 为本轮自身会话记录里从 10575 至 11094 行的调用扫描，73 条，未展开工具内部。后续仅核定位、生成本机稿和运行原 v6 绑定核验。没有接站、开逐窗或未开放材料、重抽、派发、改登记、外发或付费咨询。前轮“读后选择”专指选择写作重点，按本次查到的 E7 原决策树进一步明确。现有数字为内部已交表，未声称已经公开出版。〔[C28] 28–32，[C38][C41][C42]，[N01]〕

SUPERSEDED-OK projection.py 仅保留第一版合成坐标符号错误及诊断，第二版取代其合成结论。〔[C25][C30]–[C34]〕
SUPERSEDED-OK projection.txt 首次输出供复核过程，实际合成结果取第二版。〔[C26][C31]〕

第二版取代本目录第一份工作稿。第一份核验指出两处小标题及一句英文需就地标出处。按逐句规则补上原证据，保留[首次输出](records/review_gate.txt)。数值、判据、实证范围均不变。〔[C60][C06][C25][C26]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_WHAT_TRANSFERS_20261226.md | 14fe109651d7c73fcc6727114ce6a77498c01b37232e4e09a5ed0dfd96bb2013
C02 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_JUDGEMENT_CODEX_WHAT_TRANSFERS_20261226_2.txt | c73ee7d791f460a5ea49bdf47c44ca9f55c6c3c65d83a72c8aea13a06065dfd0
C03 | sha | T5\cl_mainline_private_20261226\transfer_review_20261226\BOARD_TRANSFER_AND_MENU_20261226_r2.md | 181e81f78bf81728d13077d13a2a479a17a955b83070afc00802e05d11a04780
C04 | sha | T5\cl_mainline_private_20261226\transfer_review_20261226\CLAIMS_BOARD_TRANSFER_AND_MENU_20261226_r2.txt | 4f4985ee6ea11cf948b5cd27b6600562b7f4062697a0f6996e7c9a9872458d9a
C05 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C06 | sha | T5\cl_mainline_private_20261226\transfer_review_20261226\records\science.txt | b4ebde821ace15a57c9cb8cffcf21b0b94dbdd623cf2b925a813138bcdf63c46
C07 | sha | T5\cl_mainline_private_20261226\transfer_review_20261226\records\spread.txt | 4ba675e1562d8132c03dce6f1a1036ba8f321aaae69a2af7d4c2e380434dfc6c
C08 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C09 | sha | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463
C10 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C11 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C12 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C13 | sha | T5\cl_mainline_meeting_20261223\SUPPLEMENT.txt | 78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc
C14 | sha | T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md | bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254
C15 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C16 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291
C17 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C18 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C20 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_TRANSFER_SCALES_20261226.md | 1965b59bbbd5c16a27c8a8ee4b96896e3f3786af9b00877c21b9c062884f278f
C21 | sha | T5\cl_mainline_private_20261226\transfer_scale_20261226\TRANSFER_SCALES_20261226_r2.md | 679b391b16fd130e7abc50d8d7c89815bbc94dfb0f67ba6b3de3499be44cc1ae
C22 | sha | T5\outputs\crossref143_20261226\Crossref_143_取文优先清单.xlsx | 87a0b82f87e105b224460a9df34d9c940cea1196c9de0e5cbc6ef0548e62e07c
C23 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\literature.txt | e746e6127ddc133db5f817ef38cbc35667a6f3f9fbcbcee36bbd6ca7d5d0b4b0
C24 | sha | T5\cl_mainline_private_20261226\transfer_review_20261226\same_gate.py | ba87cfd8eaa93e95734357f4a0eb96577468af26184089dd7ed5cbc7a59e0f01
C25 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\projection_r2.py | ebdc8a86467bb8b9f776ddd862ceebca64f71daa639045551f4ae90b4cf952e7
C26 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\projection_r2.txt | cd26b2f6cafda2fb41e1363bf34e86d62127b0ffa047d1c39e2a8fd341fe2477
C27 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\intake.py | 5857e11e34c8c2553098a901775892b23eb857faab7d456760e577f33b1bf077
C28 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\intake.txt | b4cdef873dfad4c6d9764067b8c0f792a02d40bd9454852ff6e6a47b8b8962ad
C29 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\literature.py | afd966425eece187a156de124118fcb60ecced0bd2331cec63e3193193dc84bb
C30 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\projection.py | 1090380ffa97573cec56d5da9d8b16478b77c803a1758703fe6783147b8e5a6a
C31 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\projection.txt | ad1ebac7cbc1c97a7fe3d7c028d90ee3d12db4e483f6cb59412c71ea49792350
C32 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\trace_vectors.py | 0cc9c0310c562be5dddbd0b504ccad0180eecf46bd99e7e99adfe6021b85b3a2
C33 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\trace_vectors.txt | 1d56fc5e199d999ffb3c8e60098e8f8b19385000d72fe4478155e38298e73bc5
C34 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\geometry_change.txt | 7ea2bf0e522b5620a9a62e18970ae49a0c0346dff9ec14daf2f9cfa5bbe8decc
C35 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\DISPATCH_CL989_WOMD_OPEN_READINGS.md | 90c8f309472f0f6b440f580fbfcbb6893ac91e40eefa2192d29be86d42d46399
C36 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_R5_FOUR_AND_WATCH_20261226_r3.md | cb18b3d92f4d7962835ae1e4ccdb5f48a413744d8347739dbac3cff7e0b23d33
C37 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_ROLES_20261226_2030.md | 5b9ba0f91ea9ee891d52cb8e6b730a9d8fbcf0e9332acff142e4dc23bd15ce4b
C38 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\reading.md | 6c0a82a26aeee8018dcf3b5df07ecf240e790f06315048325e71cbe5cfdfcf43
C39 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\gap.py | 4896aa00b0cc12314a778ab828de16a29826f7f2224762787e1e10b37b4c5ff6
C40 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\gap.txt | 6e1e44d99e1a29f1c9fceb4374a3133a8be35a2aeeadd6dad4d9ec78436019d8
C41 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\scopelog.py | 4f0c48bd91d205248f5a385196abc7ee8ad29e97f8bfd3ce7e3e5b4db0471435
C42 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\scopelog.txt | 87212cab3689dd1a1148123349405529468a7689dc332c575e48b00ed7e293a6
C43 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 583 | contains "if g[b] > 0 else None"
C44 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 590 | contains "0.0, 0.0, 0.0"
C45 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 595 | contains "Pt[R] - Ps_[a]"
C46 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 597 | contains "float(gs[t][a])"
C47 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 860 | contains "ratio = g / ht"
C48 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 749 | contains "p['G:' + k]"
C49 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 830 | contains "Sdonor"
C50 | line | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | 543 | contains "pairs['E7: S(F0) - S_donor(F0)']"
C51 | line | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | 570 | contains "R253.endpoint"
C52 | line | T5\cl259_direction_prior_selection_controls\code\cl259_core.py | 205 | contains "pick_dhat(Yd, s0d, swd, pri8)"
C53 | line | T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md | 77 | contains "终点 E7 = S(F0) − S_donor(F0)"
C54 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 27 | contains "+2.501 [+0.630, +4.373]"
C55 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 28 | contains "+3.239 [+0.856, +5.622]"
C56 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 368 | contains "各自调参，只作描述"
C57 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 764 | contains "common_mean=61.68090096252472"
C58 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 958 | contains "common_mean=32.37212593023768"
C59 | line | T5\cl1329_keyan11\deep_1225\l241\deep_read_02_call03.txt | 570 | contains "common_mean=28.120786552470253"
C60 | sha | T5\cl_mainline_private_20261226\what_transfers_20261226\records\review_gate.txt | 3b45765f4895f9c8ccf18b36e4f20966999e726681d4d97479402ce55e4ced7c
N01 | nocode | 本文建议、材料边界与本轮记录，不授予执行许可。
N02 | nocode | 数学推导、固定反例与适用条件。
N03 | nocode | 新拟英文与文献证据分级，非登记终点。
```
