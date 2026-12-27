# 学会给 S 让位后，正斜率说明了什么
Tier 1 - 把减少配权损失误读为突破直接修正的能力，会改写第三项审计。可在补充 03 获批前修正读法。〔[N01]〕
Action: none

**建议保留第六版的让位算法，修改判据后再签。** 独立复现两组原反例各只剩 1/300 批判正。但新构造在训练和评价完全同分布、三列满秩、最优处斜率为零时得到 235/300。原因可以算清。给 S 让位还会降低有限训练样本带来的配权代价。第六版测到了这种好处，却想用同一个数排除它。所有反例均为合成，不能据此断言五个模型有相同偏差。〔[C01] 17–20、97–107，[C32] 5–14，[C36] 3–21，[C38] 6–14，[N02]〕

**MTR 单独处理。** 赞成一趟内分段核收、先交全部窗 S 减 CG。建议只同意便条中的对照表部分，保留前置核身，速度单继续单独处理。没有转发、签字、接站、改实验或开受限记录。〔[C04] 5、16–23、51–53，[C14] 15–26，[C15] 9–13，[C16] 5–9，[N01]〕

## 一　四处改动逐项判断

| 改动 | 判断 | 论文中的位置 |
|---|---|---|
| 在训练折配权并学习让位量，评价折量 Z | 收算法，删第 97 行最后半句。〔[C01]〕Z 是训练出来的联合调整路径在评价窗上的起点斜率。 | 可解释加一小步的效果，不能单独判定有新方向。〔[C01] 28–34、97–102，[N02]〕 |
| 一条配对分位带，每抽重配这两步 | 收重配。原例固定权重有 61/300 批判正，重配只余 1/300。分位带作条件稳定性描述。 | 没有把上游学习全重做，分位带也没有自动校正有限训练样本造成的偏差。恢复反射带也缺一般保证。〔[C01] 18、32，[C07] 47–52，[C30] 2–5，[C32] 5–13，[C36] 15–20〕 |
| 撤去评价端择步长的有限步读数 | 同意。撤去的量和甲回答不同问题。 | 甲报实际训练方案的折外增益。Z 和甲的起点、符号约束、步长都不同，二者不同号也不矛盾。〔[C06] 27–30，[C07] 47–52、69、83–86，[C01] 29、43–45〕 |
| 删除跨折共用权重的对照，加五分之一校正，留按折对照 | 同意删除旧共用对照，保留按折对照。五分之一降为假设下的敏感性。 | 不用加权估值判胜，不把固定权重带解释成每抽重配。〔[C06] 38–40，[C01] 43–45、61、103–107，[C32] 14–21，[C34] 30–44〕 |

复核以第六版总表的三问及历史台账的事后与决策之分为背景。签字只及补充 02 第九版。补充 03 第六版限四格可替换窗，按各颗、各折、各速度组配权，再在场景内对三颗求均值。MTR 是否加入尚未决定。MTR 全窗主对照与这项机制读数分开。〔[C10] 5–12，[C11] 10、14，[C12] 15、371，[C01] 24、113，[C07] 37–52，[C08] 11–25〕

## 二　独立推导与原例复验

设加 t 倍 S 时，在训练样本 T 上重配三列 X，得到 w_T(t)。评价误差记 L，位移相对同一个校准起点，残差为目标减预测。在局部可微且训练曲率可逆处，对训练一阶条件求导，得到 $H_T w'_T(0)+h_T=0$。因而 $\eta=-w'_T(0)=H_T^{-1}h_T$，让位后的速度是 $S-X\eta$。S 不出手时后半项仍可能非零。第六版的符号对，性质 20 的五个数和性质 27 的算术也对。〔[C01] 28–34、49–59、121–130，[C33][C34] 2–10，[N02]〕

令 $B_T(t)=L(w_T(t),t)$，$F(t)=\min_w L(w,t)$，$G_T(t)=B_T(t)-F(t)\geq 0$。评价可以取固定一批窗，也可以取新场景总体，二者要在同一个式子内保持一致。用收益为正的符号，可微时有〔[N02]〕

$$Z_T=-B'_T(0)=\underbrace{-F'(0)}_{\text{修正族最优处的方向}}-\underbrace{G'_T(0)}_{\text{配权损失随 S 的变化}}.$$

训练端的计算抵消了起点误差的一阶影响。具体地，在总体最优权重处，投影分数对权重的导数是 $-h+H\eta$，对让位量的导数是负的权重得分，两者为零。这个局部性质允许二阶偏差。只要配权损失随 t 降得够快，最优处斜率即使为零，Z 仍可为正。判断件第 23 行已指出这项残差，却没有在第六版第 97 行保留其含义。〔[C02] 18–23，[C01] 97，[N02]〕

**D ≤ g 在这里的精确用处。** 固定训练起点与让位向量，评价增益沿直线 $w_T(0)-t\eta$ 是凹函数，因此不超过 $tZ_T$。Z 为正保证这条直线有小正步能降低本批误差。Z 不大于零排除的是这条直线的正步。完全重配的曲线只在起点与它一阶相同，不享有同一条全程切线保证。尤其不能据此推断从最优直接修正出发还能降低多少。〔[C01] 55–59、101，[N02]〕

**按原抽号重算。** 每批 3,250 场景，五折两组，种子 27122755，2,000 次保留场景配对的重抽。第五版和只换折沿双带规则，后两列沿第六版单带。独立算法用两类概率比解训练最优，直接把垂直于残差的分量相乘算曲率，再用扰动后重新求解核方向。〔[C03] 15–43、56–89，[C17] 17–43，[C30][C31][C32] 1–14〕

| 300 批中区间判正 | 第五版 | 只换折 | 学让位并重配 | 学让位但重抽时固定 |
|---|---:|---:|---:|---:|
| 固定 S | 265 | 96 | 1 | 61 |
| 随场景变的 S | 262 | 94 | 1 | 61 |

用户脚本只实现第一行的世界及其常数平移。第一行原脚本和独立算法相同。第二行沿上轮原生成式复算。本轮来信及第六版列出的弱信号 51、49、52，整套 22 个世界和半小时到一小时的耗时在这次交来的复算脚本里没有完整的生成过程，这些沿转述，不作为独立实测。第六版第 85–87 行三组里首组真差为负，若只按这张表统计，两个正差世界合为 3/600，三组全算才是 3/900。不能把三组都叫真有好处。〔[C01] 65–91、136、163–167，[C02] 13、57–61，[C03] 1–89，[C17] 36–43，[C30][C32]〕

## 三　即使训练和评价同分布，Z 也会稳定判正

训练与评价完全同分布。每颗每窗分三段各十帧，各段只开一列，在与该列对齐的局部坐标取 $X=(200,0)$，目标相对起点的位移 $u=(200+100T,100)$，$S=(60T,-60+\tau W)$，单位 mm。T、W 都是预先可见的平衡正负号。每窗用 16 个等概率类型构成九个两两独立的 T 和一个共同的 W，配对重抽始终整窗进行。三段和三颗没有被当成九个独立场景。这里检验统计量的逻辑，并未声称这些列来自真实预测器。〔[C35] 1–31，[C36] 1–14，[N02]〕

每个给定 t，T 的对称性使最优直接权重仍是 1。于是〔[C35][C37][N02]〕

$$F(t)=E_W\sqrt{(100-60t)^2+(100+60t-t\tau W)^2}.$$

它在零点导数为零，所有正步都使最优误差严格上升。没有零残差、秩亏、单侧权重约束或训练到评价的尺度变化。即便取 $\tau=3$，最优处单窗分数仍有标准差 $3/\sqrt 2$。以下是三列满秩、五折两组、每批 3,250 个场景、每批 2,000 抽全重配 w 和 η 的结果。〔[C35][C36] 1–21〕

| 扰动 τ（mm） | 三颗响应不同，Z 下端大于零 | 三颗完全相同 | 三颗不同，若再要求反射带下端为正 |
|---|---:|---:|---:|
| 0 | 262/300 | 91/300 | 0/300 |
| 3 | **235/300** | 77/300 | 2/300 |
| 10 | 95/300 | 50/300 | 8/300 |

![在不同扰动和训练规模下比较训练路径与最优路径](two_slopes.png)

这些次数表示把 Z 误读为最优处有新方向时会发生什么。不能称作检验“训练规则本身的期望斜率为零”时的第一类错误率，因为这里训练规则确实有正斜率。反射带在这组例子中会少判许多次。下一节还有两条带都不足以解决的情形。〔[C36][C38][C41][C42][C43][N02]〕

**用另一条路验证。** 对零扰动，枚举训练块内 T 为正的所有个数。每种分别在 $t=\pm 10^{-4}$ 重配并用整个总体评价。1,300 个训练窗时，重配差分给 +0.126681484，H 公式给 +0.126681483，真正最优处给 0。训练量增到 5,200，前者降到 +0.032385。非零扰动在零点的斜率对 W 线性，给定 T 平均后同样抵消。没有用这一点假设整条有限步曲线也不变。〔[C37][C38] 2–20，[N02]〕

可以把偏差来源直接算出来。令 m、x 为单块训练、评价中 T 的样本均值。记 $d=(200w-200)/100$。零扰动下，训练方程在平衡点给 $d=2m+O(m^3)$，$200\eta=6\cdot60m+O(m^3)$。代回评价得分，二次项为 $(4\cdot60/\sqrt2)(m^2-2mx)$。评价独立时交叉项期望为零，平方项还在。它给 1,300 窗时的近似值 0.13054。重抽围绕已经失衡的训练样本再加一次波动。本例零扰动时点均值 0.1248，重抽均值 0.2446。〔[C35][C36] 15–16，[C38] 6，[N02]〕

**最直观的一步。** 在 $t=0.0025$，训练规则相对自己的起点改善 0.00015664 mm，始终最优的规则反而变差 0.00015910 mm。二者之差恰好是少付的配权损失 0.00031574 mm。这个量很小，例子只用于判断逻辑。〔[C38] 8–14〕

## 四　五分之一何时合理，何时会把胜负判反

设训练块 m 窗、评价块 n 窗，训练与评价面对同一个最优点、局部曲率 H、得分协方差 J。若最优解稳定、可识别，二次展开有效，拟合用的经验得分为零均值、协方差为 J 除以样本量，令 $c=\mathrm{tr}(H^{-1}J)/2$。最优附近权重误差一阶近似为负的逆曲率乘经验得分。代入总体目标，平均超额为 $c/m$。代入同批极小化目标，线性项与二次项相加给平均乐观量 $c/n$。所以占比约 $n/(m+n)$，刚好 m 为 n 的四倍时约为五分之一。这个近似针对期望，不能当成某一批损失的恒等式。〔[C01] 43–45、61，[C02] 37–39，[N02]〕

**原例已经足够核比例。** 300 批原抽号实得 0.12555/1.04918，约 11.97%。再固定训练 1,300、评价 325，逐项枚举二项概率，原例 h=0.1 得 0.12429/(0.12429+0.94774)，约 11.59%。五分之一会扣 0.21441，多扣 0.09012 mm。h=0.4 时占比约 20.00%，符合局部近似。〔[C03] 77–89，[C30] 10–11，[C31][C32] 14–21〕

**更危险的是少扣。** 补充 02 第 50 行正确要求内层训练特征排除两折，外层预测只排除一折。这个要求应保留。它也意味着同一路修正在两种训练量下的表现可能不同。下面用一个有意构造的极端例子检验此时的判读。〔[C07] 47–52，[C33][C34] 11–44，[N02]〕

第一段目标为 $(100+25T,100)$。内层列为 $(100+25U,0)$，外层列为 $(100+25T,0)$，S 为 $(100+25T+2W,0)$，T、U、W 独立平衡。两种修正列的取值分布完全相同。另两段各有独立的一列，其不可去掉的垂直误差同为 100。每个折组八类各 40 窗，三颗配对副本。内层权重约 0.93924，让位量约 0.93692。外层直接权重取 1 已达到误差下限 100。〔[C33][C34] 11–16、30–44〕

| 每窗统计量 | 点值 | 2,000 次配对分位带，向外取整 |
|---|---:|---:|
| Z，每份 S 的 mm | +0.135425 | [0.089600, 0.187108] |
| 甲，mm | +0.058671 | [0.057677, 0.059728] |
| 五分之一校正后减 V，mm | +0.045612 | [0.044817, 0.046458] |
| 按折最优减 V，mm | **−0.006623** | [−0.006628, −0.006618] |

这个例子里，给定 t 的最优评价误差为 $(200+\sqrt{10000+4t^2})/3$。加入 S 只会增加误差。Z 和校正后的对照却都过线，Z 再取反射下端也为正。甲保持正确含义，加入 S 对这套训练程序确有帮助。把内层列换回外层同一生成规则，Z 和两项误差差都回到零。即使把扰动降到 0，使评价端 S 与直接列完全相同，原内层设定仍报正。没有假定现实中的嵌套预测一定发生这种变化。〔[C34] 14–69，[N02]〕

**最小改法。** 同页只留三层陈述。甲衡量实际训练方案。Z 衡量沿训练路径再走一小步的局部效果。按折对照为正并扣清求解误差，才写这批窗上三列按块重新配权也没追上 V。校正值若想保留，只写明五分之一这一假设。也可把它放回同一条直线 $D(\lambda)=B_c-V-\lambda(B_c-R_F)$ 看，只有端点 $\lambda=1$ 仍正才对整个区间稳健。这里 $B_c$ 可正负配权，甲的 B 非负，二者不能偷换。〔[C01] 43–45、103–107，[C07] 48–52、69，[N02]〕

## 五　判据中还需要改动的三句

1. **第 45 行对照带。** 固定权重得到的是已配好规则在不同场景组成下的差。若重抽也允许对手重新最优化，则逐抽最小误差不大于固定权重误差。两窗例中，目标横向为 ±1，垂向残差为 1，对手配共同横移，V 误差固定 1.2。固定原最优权重时每抽差 +0.2142，同一窗重复抽两次而重配后是 −0.2。建议在原样本上用可行下界扣清求解误差判“这一批胜过按折重配”，带按实标作固定权重的描述。如果要说重抽后仍胜过逐抽最优，就要在相应抽次上给出最优值的有效下界。〔[C01] 45、105、125、136，[C06] 39–40，[C39][C40] 2–5〕
2. **第 33、126 行关于退化列。** 若训练列始终为零，评价列非零，伪逆给的让位量是零。即便 S 完全等于该列，评价残差 (4,3)、列 (1,0) 时 Z 仍为 0.8。性质 25 对可识别列成立。更一般地要保证训练列的零空间包含于评价列的零空间。出现无法传递的系数时把该块标为无从判定，别把它当成方向证据。〔[C01] 33、126，[C33][C34] 9，[N02]〕
3. **第 31、127、130 行关于正好命中的帧。** 残差恰为零时单位向量不存在。收益右导数取 $-\|S-X\eta\|$，非零帧才取单位投影。训练用的平滑不替换评价端这个定义。〔[C01] 31、127、130，[C33][C34] 10，[N02]〕

**我建议写进方法节的一句。** 对训练端允许直接修正跟随调整的路径，换对象的局部收益可以来自两个部分，一是最优直接修正之上仍可改善，二是同样多的训练窗下配权误差减少。我们用折外比较衡量二者的合计，并用同一批窗上直接修正能取得的最小误差检验哪部分超出了这三列的重配能力。后一句只在对应对照实际完成且通过求解核对时使用。〔[C01] 43–45、125，[C07] 69、78–86，[N02]〕

## 六　MTR 便条如何取舍

**同意并趟的科学目的，暂不建议把整张便条按原文当批准件转发。** 第 5 行规定负责人转发就算同意，第 53 行还请求解除速度单的停报。原统筹件第 5 行明定该单独立冻结。两件分开，前者不等后者。此处仅答意见，没有向统筹或执行岗转交。〔[C04] 5、53，[C16] 5–9，[N01]〕

- **省掉什么。** 原生统计先制，拟合各臂在后，证书配对限四项。清点第 107 行对 S 减 CG 是固定返回，专为这个字符串单跑一次没有增量。保留身份、末版、门、同序和保留项核验，不把固定返回当成现场发现。原生 H 与校准上界另核单位、支持、空菜单和来源，证据不足就留空。〔[C04] 11–14、41–49，[C05] 125–129，[C19] 87、106–107，[C24] 602，[C25] 62、131、144，[C27] 27、40、83，[C14] 15–26〕
- **怎样合并。** 若负责人另行同意，可让原岗在一次现场时段内保留分步核收，前段只清点核身，后段按获准缺项补算。现有清点请求只返回结构、控制摘要和文件摘要。原批没有把清点、补算合为一个无条件入口。候选先算所有共同臂和两套支持，完整入口等余表返回。要求真正先交首行时应让首行通过即能单独交付，余项失败不吞掉首行。H、借菜单、保留项都不由并趟扩大范围。〔[C08] 15–25，[C09] 14–20，[C14] 15–26，[C15] 7–21，[C20] 99–139，[C26] 161–173〕
- **两项核对。** W2 逐位核账保留。第一项应按原表头独立定位带门 CG，核原岗同一获准缓冲中实际被减的向量。首读只在特定臂的这项计数非零时向保留项追加说明，计数本身不能识别列。合成六窗里把 CG 改成 C，关门相同、出手未变数都为零、W2 也相同，S 减该臂却从 +0.5 翻到 −0.8333。第二项原岗已有 20,000 次合成逐抽独核，可在同一算法路径另对回 W2 的点和两端。〔[C04] 32–39，[C20] 68–111，[C21] 93–105，[C22] 28–32，[C23] 540–546，[C39][C40] 6–8〕
- **论文口径。** 全窗 S 减 CG 普通配对带先给单项答案。与原同族判读并列仍要看相同支持和覆盖范围的同时带。本机后续交接写的是合成验收，没有提供实际 S 减 CG 的数。本轮没有查其他会话的收发历史，不能据此断言从未转出或现场当前进度。〔[C14] 5–7、24、30–33，[C15] 11–19，[C47] 16–34〕

## 七　复算与证据范围

- 第零步。来自 research-core 与 research-analysis 的审阅，按活动规范 v4 记录，文证用 v6。首批 13 件及 8 份相符的文稿回执，续核 5 件及 3 份回执，另核 9 份本机程序与合成记录。来件摘要与文稿回执符合。旧结论用于定位并与当前原文比较，未改补充 02、03、登记或台账。〔[C28][C29][C44][C45][C46][C47]〕
- 前提与背景。C01–04 为本轮三件和便条，C05–10、C13–17 为设计、反例和行政依据。C11–12 只用上述行段作历史背景。C19–27 为 MTR 指定源码及合成输出。C30 为原脚本复跑，C31–40 为五组独立验算和对照，C41–43 为图。脚本从任务工作目录用 Python 的 -B 选项运行，版本与种子见各输出。只使用合成场景，未调用外部咨询。〔[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C30][C31][C33][C35][C37][C39][C41]〕
- 自用工具修订。初稿运行末尾的二项枚举有浮点溢出，虽然进程退出零，该段出现非数，未采用。诊断显示本机扩展浮点最大约为十的 308 次方，中间的二项系数约为十的 390 次方。另存修订版，改为整数系数直接除以整数分母并核概率总和，其余生成、抽号、比较与容差不变。首稿、输出、诊断、原因和差异均保留。〔[C48][C49][C50][C51][C52][C53][C54][C31][C32]〕
- [本线程输入扫描](records/trace.txt)覆盖第 18426–18894 行，63 次工具输入，未见所列破坏性模式。用上一轮本会话扫描代码定位本轮起点，扫描只看工具输入，未展开解释器内部。截点后读回本轮证据、规范和核验工具说明，编写本稿及本机文证核验。无站端命令、真实逐窗值、受限结果、封存判断或标签。〔[C18][C55][C56][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md 负责人指定审阅版本，锁定本轮文本和复算依据。〔[C01]〕
SUPERSEDED-OK JUDGEMENT_CODEX_CROSSFIT_20261227.md 负责人指定审阅版本，锁定本轮文本和复算依据。〔[C02]〕
SUPERSEDED-OK give_way_check.py 负责人指定审阅版本，锁定本轮文本和复算依据。〔[C03]〕
SUPERSEDED-OK NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227.md 负责人指定审阅版本，锁定本轮文本和复算依据。〔[C04]〕
SUPERSEDED-OK CROSSFIT_AND_COMPARATOR_20261227.md 关联前轮分析与复算方法，限对照。〔[C05]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r5_THREE_TABLES.md 已被第六版接替，仅比较旧读法。〔[C06]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 沿用本人已签范围。〔[C07]〕
SUPERSEDED-OK NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md 本机原交接及所指程序证据，限判断合并的范围。〔[C08]〕
SUPERSEDED-OK FIRST_PAIR_HANDOFF_27.md 本机原交接及所指程序证据，限判断合并的范围。〔[C09]〕
SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 沿用本人已签范围。〔[C10]〕
SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 仅据文中所列历史行段判断问题。〔[C11]〕
SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 仅据文中所列历史行段判断问题。〔[C12]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 设计主体背景，补充件另核。〔[C13]〕
SUPERSEDED-OK HANDOFF_SAME_SCOPE_R2_PC_27.md 本机原交接及所指程序证据，限判断合并的范围。〔[C14]〕
SUPERSEDED-OK DISPATCH_MTR_SAME_SCOPE_R2_20261227.md 本机原交接及所指程序证据，限判断合并的范围。〔[C15]〕
SUPERSEDED-OK START_INVENTORY_S_CG_20261227.md 本机原交接及所指程序证据，限判断合并的范围。〔[C16]〕
SUPERSEDED-OK crossfit.py 关联前轮分析与复算方法，限对照。〔[C17]〕
SUPERSEDED-OK trace.py 关联前轮分析与复算方法，限对照。〔[C18]〕
SUPERSEDED-OK inventory27.py 本机原交接及所指程序证据，限判断合并的范围。〔[C19]〕
SUPERSEDED-OK first27.py 本机原交接及所指程序证据，限判断合并的范围。〔[C20]〕
SUPERSEDED-OK check_first27.py 本机原交接及所指程序证据，限判断合并的范围。〔[C21]〕
SUPERSEDED-OK check_first27.txt 本机原交接及所指程序证据，限判断合并的范围。〔[C22]〕
SUPERSEDED-OK check_records42.py 本机原交接及所指程序证据，限判断合并的范围。〔[C23]〕
SUPERSEDED-OK staged_r11.py 本机原交接及所指程序证据，限判断合并的范围。〔[C24]〕
SUPERSEDED-OK native.py 本机原交接及所指程序证据，限判断合并的范围。〔[C25]〕
SUPERSEDED-OK scope27.py 本机原交接及所指程序证据，限判断合并的范围。〔[C26]〕
SUPERSEDED-OK items18_k31.py 本机原交接及所指程序证据，限判断合并的范围。〔[C27]〕
SUPERSEDED-OK verify.py 只作首次数值溢出留证，采用核准计算方法不变的 verify_r2.py 及对应输出。〔[C48]〕
SUPERSEDED-OK verify.txt 只作首次数值溢出留证，采用核准计算方法不变的 verify_r2.py 及对应输出。〔[C49]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md | 3432be24b105a5978a1fee8a650a88ae20d61d1fd2c8fbcb063a882f78af276f
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_CROSSFIT_20261227.md | 91e178ef6399375dfb4194336762b5712f9e2f591080a2c53617cdf7bd595240
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\give_way_check.py | 601df4c87961c4f76adfbc624ccd33e1694716e5d219b4cfccd2c2de17d0f6b1
C04 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227.md | 26e837440a751b85ff98711fb589431451b3923f36dab0d5f4cc4611092b2115
C05 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | e6512f7c3be54e577d07f2d1fe76ea1db4a99492e70cc6a0bc1913b77c230b2b
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r5_THREE_TABLES.md | be7d895417dd7d02b0892786917e2ba3c7a29eea5ee5a6ae685d20c9d193bb58
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C08 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\FIRST_PAIR_HANDOFF_27.md | c23c807576b00887d3a153a5445e0ea2d8952fc633b13050cc4e83f26310335e
C10 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C11 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C12 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C13 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\HANDOFF_SAME_SCOPE_R2_PC_27.md | 34e3c0aeb6d2e068e4bcbf93ca892369494f7d4ef26c77a9e09a43cf1037fe2b
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SAME_SCOPE_R2_20261227.md | cc6ae07b35154a18c275a56a91fa9931796a4736d0fbc0c6e1fa07947f7dc41c
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\START_INVENTORY_S_CG_20261227.md | 966a0dd8a86142ae499977a00f750bc46ffbd931dc789149ebc2f8d36929d5fa
C17 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\crossfit.py | 55209eed83871ef6774375243688c58944826b2ad389d60a1b674c1886ea81e2
C18 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\trace.py | 90f109eac6268c8fb86b2f9cc69b682c00a86c9eb2aa973813384d9e9e0e58c3
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\inventory27.py | eacd605c7e4dfee3805a9ffcc3c2c13bc85957ae3d67c99e901ebad2cbacaaa3
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 120435523ed9eee2d7087b3ffc4fc154968afc3a5e0573e4ad14f164a3ed0996
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\check_first27.py | 435968923cf86643dd67b5c186429e95eba001c7190964cf4445f68a288cc7a4
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\check_first27.txt | e73880a18b8ba046b943b6f22b39b968bfa93e2abb6a60d206e0b40c8c6277b6
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\scope27.py | fd3114f03aa9158fe3db2d1d61f3c2acfc1b18f4bf79b32bc5b2fd216475509c
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\items18_k31.py | 45c0a5914deb4b07ae51ce650e2bfc9fb3de3d5cac198e694effeda62d3fe1e3
C28 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\intake.py | 40c797673a71653607c9911e0ab5242b0290e0d413469cec5d0c775e3e87686a
C29 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\intake.txt | d5e765cb9ca4197d9ce574ed8dfb92965d2817c9bdd1c57892f89a1042fe2745
C30 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\replay.txt | b5b7a22ee11d6fa81736f1cd188effb1fed448997832d7cdab87b63e8b991ae9
C31 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\verify_r2.py | 65d67d277f44bc697112fb34868d4ec887a99f00abbce6ce360d1b70758cb1a0
C32 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\verify_r2.txt | 21e34c06293ab8672a2d7e4356edcfc675563b2886749772cb3b2bdd66782df9
C33 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\nested.py | 5e8729d39683f1b3217299e8327a213f59e6942996967dc74a7ebbe2bf74594d
C34 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\nested.txt | 3c172f58b67c9cafd81a424540c51fe727bbd0d92b3629e23de182456f30eef1
C35 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\stable.py | a49e77ac956a873e5dca91d7e75161051110086a62feeb2b7b49d2c1fb867fe9
C36 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\stable.txt | 5781a7b507282cbee92c94bc82074a0bc251f6a0f6452f3977dcf8190822bbb2
C37 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\profile.py | fd1e7c1fe75388d43f6cfce43271e22acf8bfdb914a4127febb6198e4ea4e851
C38 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\profile.txt | d4ec8136fc0c2abecc656123aa185338931f4fc1173e32d1428c85dfd0cbc3e2
C39 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\controls.py | 4f2f7ca80f206c1462a7506245587bab9daf7faea4b36e19c0ff5760c5440b85
C40 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\controls.txt | 844572de96f5a4344021826fa1344e23a5d4fb2bdd4f3ac34096f64459143449
C41 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\figure.py | 3a7cbeed840f2fa6dd027ecceb3ebd3ac00d550657b21ffd063b6e0f70e7efd1
C42 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\figure.txt | 827a3282ad992d18316133ff1ba8867672e5b2e64269fad961f80beb1f65215f
C43 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\two_slopes.png | 1695df4a6ec3c3ece2e30ecb6ef19d19b7d69b0e4b31e53fa2d671a7340813b8
C44 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\source.py | 99934350b44c58e0b79b186590932d637eeb78acd6f70fbb23c2415bdb57e4ee
C45 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\source.txt | c28e440cf318f0017bd7b0823646fdce007750cf39f53e916a4b56a44838e501
C46 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\mtr_desk.py | 62efed8f8f239c981d9b7defcb9e74bd4cbe237942d045cef92109dd7ae72d7e
C47 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\mtr_desk.txt | 8b43bad795c99a939ea34e14adf18e204a9a185dd76d65345afdc655da9c21bf
C48 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\verify.py | 00ee8ff47beb7f7a3f9ae860439c35df17cd5e6b9030cdce6b4519fdd8e1ca6e
C49 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\verify.txt | 972f8f0aaae4fae6c03d744c92fb979571e2c1264fb6b1d6c74b5a7720e57be5
C50 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\precision.py | 04377cdcfa6f1da348438a5ae1300e46f420eb48b8c2cc09f5fcd451cdc49f44
C51 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\precision.txt | cfb499bda941b13b5c6c4a04d38ab6b751f6d122d271853df9cc20e919825261
C52 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\numerical_note.txt | dfbbb887bcab1e1728ab1307cb96b089256f0a39aa8659b28a793de0a74f5bb2
C53 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\difference.py | 225b2db00cef1f5d0f8c97d435aee2b73d16a9b4ea52343f9988bac9bfdd1e6d
C54 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\difference.txt | c61b29ddf94faf062e9e93ecd1c9408e2f669c90c6563ef774a26093518875a0
C55 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\trace.py | 65c1dd76bc173d955ba6f56e42516448db4732230cd51259eb722e7a09475407
C56 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\trace.txt | 295c1dd628b97d4f6ca383bc17a75083c08eda50c15e8e3e3aaa46dfcfa859b9
N01 | nocode | 本轮对负责人的建议、权限范围、沿用的论文问题与工作界限。
N02 | nocode | 个人数学推导、手例、合成反例的科学含义和写作判断。
```