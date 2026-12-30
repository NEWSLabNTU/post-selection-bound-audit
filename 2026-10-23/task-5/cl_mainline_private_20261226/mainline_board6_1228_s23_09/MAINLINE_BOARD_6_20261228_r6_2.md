# 论文主线总表（六）第六版

Tier 1 - 若混用上界保留率与原生误差占比，会误读固定搜索次数的结果。可由既有汇总和抽样定义复核。〔[C50][C54][C56][C59][N10]〕
Action: none

> **内部版，限负责人与主线总表（二）。** 本版仅在第 2.3 节加入三模型共同可替换窗的英文段落、五行图和图注。其余正文保留第五版 12 月 26 日的记录，包括当时的进度、待办和设计版本。请勿据此判断当前执行状态。〔[C50][C51][C52][C81][N10]〕

**第五版原编者说明**〔[C50]〕

第五版署名与写作时刻见原件第 5 行 [C84]。本件含 DenseTNT 的内部读数，不外传 [N01]。它接替总表（六）第四版（与第五版原件同目录 `MAINLINE_BOARD_6_20261226_r4.md`）[C41]。规矩：论文要用的实验结果都进本表，按逻辑整合，不按时间堆 [C07]；后面的方向和路线也记在本表，见第 9 节 [C13]。

与第四版的差别 [N01]：
- 做强第二批第二份交付的数进表：S 减主对照的配对带、按内折效用选出的直接修正、AutoBot 的选参表、回退组合、菜单大小三分、随机取几个替换、进出分解、换模态的占比（第 2.3、3.2、3.4、4 节）。 [N01]
- 读法收紧一处：S 减主对照的点值三格为正，带在零以上的只有 Wayformer 一格（第 3.2 节）。 [N01]
- 机制读取设计页出到第四版：对照不再用 S 的尺度（第 9.3 节）。 [N01]
- 115 窗的原因查到一半；三格的内折效用首读没有存（第 6、9.6 节）。 [N01]

## 0　课题、三项审计和三层量

课题原话：在固定输入对象预算下，轨迹预测的事后最优对象选择上界，在多大程度上反映了决策时真正可以利用的选择机会 [C06]。三项审计 [C06]：事后收益由什么构成（第 2 节）；同等信息条件下的输出修正拿到多少（第 3 节）；真的换对象比输出修正多拿多少（第 4 节）[N03]。

论文里要分开的三层量 [N03]：**被测策略实际拿到的 ≤ 决策时信息下最好能拿到的 ≤ 看过未来才拿到的**。第一个差是策略不够好，第二个差是未来不可知。现有实验量了两头。中间那一层没有可参照的强弱标准，不靠做强选择器去逼近 [C16]；改用三样不靠选择器的量来夹：同一先验设计下不换对象的修正一族（第 3 节）、选择器要到多准才不亏的门槛（第 2 节）、校准菜单上的事后上界（第 9 节）[N03]。

一句话的现状：事后单换上界每可替换窗 66 到 90 毫米。它的三分之二来自逐窗知道该不该走位移最大的那一步，而这一步不看答案照走是亏的；换一份别的场景的误差重选，还能复现 73% 到 79% [N03]。决策时的策略相对校准拿到 1 到 20 毫米；同等信息的输出修正拿到的与之相当，在 DenseTNT 上一条线性修正相对原生的增益超过整个事后上界 [N03]。

第三版补一句：对着主对照，换对象每可替换窗多 0.5 到 2.7 毫米（NDPNet、Wayformer、AutoBot），在 DenseTNT 上少 80 毫米；事后赢家换一个架构就不一样（第 2、3 节）[N03][N04]。

## 1　主表（WOMD，可替换窗，三颗平均，毫米）

各臂与事后上界在不可替换窗上相对校准的增量全为零，所以取可替换窗不丢信息 [C03][C04]。

| 量 | NDPNet | Wayformer | AutoBot | DenseTNT | MTR | 出处 |
|---|---:|---:|---:|---:|---|---|
| 可替换窗 / 全部窗 | 3,247 / 5,858 | 3,247 / 5,858 | 4,972 / 5,858 | 3,247 / 5,858 | 待首读 | [C04] |
| 事后单换上界 H（原生菜单）| 65.743 | 79.693 | 88.489 | 66.140 | 待首读 | [C02][C08][N04] |
| 同上，四模型共同的 3,247 窗 | 65.743 [62.662, 68.924] | 79.693 [75.799, 83.695] | 90.482 [86.018, 95.163] | 66.140，带未出 | 待首读 | [C02][N04] |
| 校准增益 B（校准比原生）| 0.22 [−0.08, 0.52] | 2.55 [1.59, 3.51] | 5.80 [4.43, 7.19]；共同窗 5.32 | 2.55 [1.63, 3.44] | 待首读 | [C17][N04][N07] |
| W4，N6 比校准 | 0.169 [−0.330, 0.657] | 1.060 [0.368, 1.740] | 18.151；共同窗 18.321 [15.029, 21.591] | 21.83，带未出 | 待首读 | [C02][N02][N04] |
| W2，S 比 N6 | 0.908 [0.166, 1.638] | 2.607 [1.496, 3.757] | 1.424；共同窗 2.324 [−0.119, 4.816] | −6.75，带未出 | 待首读 | [C02][N02][N04] |
| W1，S 比校准 | 1.076 [0.306, 1.852] | 3.667 [2.245, 5.105] | 19.575；共同窗 20.645 [17.421, 23.885] | 15.08，带未出 | 待首读 | [C02][N02][N04] |
| **实现比例一**：S 选中动作的原始菜单增益 ÷ H | 0.017 [0.005, 0.029] | 算不了，没有存选中的编号 | 0.246 [0.219, 0.273]；共同窗 0.244 [0.211, 0.275] | 0.221 [0.188, 0.254] | 首读后可算 | [C17][N04][N07] |
| **实现比例二**：W1 ÷ 校准菜单上界 | 无区间 | 0.75% 至 28.62% | 4.46% 至 47.48% | 无区间 | 首读后精确可算 | [C10][N05] |
| 规模对照：S 相对原生的总增益 ÷ H | 2.0% | 7.8% | 28.7% | 26.7% | 待首读 | [C17][N04] |
| 规模对照：N6 相对原生的总增益 ÷ H | 0.6% | 4.5% | 27.1% | 36.9% | 待首读 | [C17][N04] |
| 规模对照：CG(F0) 相对原生的总增益 ÷ H | 1.2% | 5.6% | 25.6% | 147.7% | 待首读 | [C17][N04] |
| S 出手占可替换窗 | 0.436 | 不低于 0.352 | 0.769 | 0.952 | 待首读 | [C03][N04] |
| N6 出手占可替换窗 | 0.171 | 不低于 0.467 | 0.388 | 不低于 0.154 | 待首读 | [C03][N04] |

- 带是共同支持上的场景配对 95% 带；NDPNet 与 Wayformer 的可替换窗就是共同支持 [C02]。DenseTNT 的 W4、W2、W1 是全部窗均值除以可替换窗占比得到的点值，全部窗的带在第 5 节 [N02][N04]。
- **规模对照不是实现比例。** S 的输出是校准加位移，不在原生菜单里；直接修正更不在。这三行比的是两类干预的大小，留着，因为“一条线性修正超过整个事后上界”本身是结果 [C09][N03]。
- 实现比例一：S 选中的那个替换，放回原生菜单上只拿到上界的 1.7%（NDPNet）和 24.6%（AutoBot）[C17]。S 相对原生的总增益里，其余来自校准和位移加在校准输出上 [N03]。
- 实现比例二在已读四格上的精确值要第二次用真值；现有区间来自校准菜单稿 [C10]。第二次用真值已定要做，精确值由机制读取给出（第 9 节）[C15][C23]。MTR 首读留了全部替换的校准起点增益，读完就能精确算，并能分成“没出手、全有害、排错”三部分 [C11][N05]。

## 2　审计一：事后上界由什么构成

代表动作各行是在含删除的菜单上算的，只含替换的版本在补 [C02][N05]。

| 量 | NDPNet | Wayformer | AutoBot | DenseTNT | 出处 |
|---|---:|---:|---:|---:|---|
| 8 个代表动作拿到全菜单上界的 | 0.988 | 0.982 | 0.988 | 0.994 | [C02][C08][N04] |
| 4 个代表 | 0.935 | 0.931 | 0.941 | 0.964 | [C02][C08][N04] |
| “不动”加位移最大的一步，逐窗知道该不该走 | 0.663 | 0.675 | 0.703 | 0.743 | [C02][C08][N04] |
| 不看答案照走这一步，每可替换窗均值 | −70.65 | −48.97 | −29.70 | −45.95 | [C08][N04] |
| 这一步有利的占比 | 35.6% | 40.2% | 44.9% | 42.9% | [C08][N04] |
| 这一步，选择器要到多准才不亏（按同类窗的平均收益算）| 59.2% | 56.2% | 54.6% | 59.2% | [N02][N04] |
| 准确率 80%、召回 50% 时拿到上界的 | 21.1% | 22.9% | 24.6% | 23.7% | [N02][N04] |
| 上界里再往下搜才拿到的 | 33.7% | 32.5% | 29.7% | 25.7% | [N02][N04] |
| 最大输出位移均值，全部窗 | 202.2 | 203.3 | 203.4 | 190.3 | [C02][C08][N04] |
| 换成别的场景的误差后重选，留下 | 未出 | .732 | .791 | .788 | [C01] |
| 赢家照搬到另一颗，留下 | .175 | .108 | .414 | .167 | [C01][C02][N04] |
| 按输出位移搬到另一颗，留下 | .386 | .307 | .462 | .309 | [C02][C08][N04] |
| 按最终轨迹搬到另一颗，留下 | .598 | .632 | .618 | .516 | [C02][C08][N04] |
| 三颗共用一个动作 ÷ 各自最优 | .772 | .733 | .821 | .784 | [C02][C08][N04] |
| 含删除动作时，不可替换窗上的上界 | 66 | 69 | 80 | 57 | [N02][N04] |

读法 [N03]：

- **上界是一个大而两头都有的响应里，事后只留下有利那一半。** 位移最大的那一步，有利时均值约 +115 到 +139，有害时约 −167 到 −177；照走是亏的，逐窗知道该不该走，就拿到上界的 66% 到 74% [C08][N02]。第一版叫它“方向位”不准：是取舍，不是方向 [C09]。
- **起作用的响应很少，四个模型几乎一样**：8 个代表拿到 98% 以上 [C02][C08]。
- **上界的大小大半能用别的场景的误差复现**：73% 到 79% [C01]。这句只说重选能复现多少，不等于“这部分拿不到”[C09]。
- **赢家是谁不稳，机会本身三颗共有**：照搬留下 11% 到 41%，三颗共用一个动作拿到各自最优的 73% 到 82% [C01][C02]。三颗对的是同一个未来，所以这说的是事后 [N03]。
- **DenseTNT 记录与流对不上，原因已查明**：上一批读的是另一份账本，不是评分绑定的那一份；在绑定的账本上性质成立，上表的 DenseTNT 各格是重跑后的数 [C08]。两份账本的来历：先读的那一份是 12 月 14 日从 133 导出、传到 241 的；评分绑定的统一 B 由负责人批准切换，12 月 18 日启用，原账保留 [C29]。为什么要统一，原话未查到；我的推断是两台机器的前向有差 [N03]。

跨架构，共同 3,247 窗，同一份未来；键是换出对象与换入对象 [C17]：

| 一对 | 键对上的比例 | 事后赢家相同的窗 | 赢家照搬后留下（两个方向）| 出处 |
|---|---|---|---|---|
| NDPNet 与 Wayformer | 99.0% | 2.5%（81 / 3,246）| 8.7%，3.3% | [C17][N07] |
| NDPNet 与 DenseTNT | 键完全相同 | 3.0% | 4.9%，−7.3% | [N04] |
| DenseTNT 与 Wayformer | 99.0% | 2.6% | 5.1%，5.7% | [N04][N07] |
| 含 AutoBot 的各对，和多模型的共同比 | 45.2% 与 52.1%（共同键占各自菜单）| 见下面共同键上重算 | 见下面 | [C30] |

- **事后赢家不随架构走。** 同一批窗、同一份未来，两个架构事后赢家相同的窗不到 3%；把一方的赢家照搬给另一方，留下不到一成，有一个方向为负 [C17][N04]。三颗之间照搬留下 11% 到 41%（上表）[C01][C02]。事后赢家不像是场景的属性 [N03]。
- **键的结构查清了。** 名册位数：NDPNet、Wayformer、DenseTNT 是 31，AutoBot 是 14 [C30][N08]。NDPNet 与 AutoBot 对不上的键全是名册之差和候选之差 [C30]。NDPNet 与 Wayformer 有 115 窗一个共同键也没有，原因未查，统筹已准只读对象编号去查 [C30][N05]。
- **限到共同键上重算，结论不变，还更稳**（两边的最优都限在共同键里取；括号里是全菜单的值）[C30]：

| 甲 → 乙 | 事后赢家相同的窗 | 赢家照搬后留下 | 出处 |
|---|---|---|---|
| NDPNet → AutoBot | 3.2%（1.2%）| 9.5%（8.5%）| [C30] |
| AutoBot → NDPNet | 3.2%（1.2%）| −14.4%（−2.1%）| [C30] |
| NDPNet → Wayformer | 3.5%（2.5%）| 9.7%（8.7%）| [C30] |
| Wayformer → NDPNet | 3.5%（2.5%）| 3.9%（3.3%）| [C30] |
| AutoBot → Wayformer | 4.4%（1.1%）| −1.6%（−0.9%）| [C30] |
| Wayformer → AutoBot | 4.4%（1.1%）| 11.0%（8.4%）| [C30] |
| DenseTNT → AutoBot | 4.7%（1.4%）| 18.9%（14.5%）| [N08] |
| AutoBot → DenseTNT | 4.7%（1.4%）| 14.6%（4.3%）| [N08] |
| DenseTNT → Wayformer | 3.4%（2.6%）| 5.6%（5.1%）| [N08] |
| Wayformer → DenseTNT | 3.4%（2.6%）| 5.4%（5.7%）| [N08] |

- 三模型共用一个动作 ÷ 各自最优（NDPNet、AutoBot、Wayformer）：共同键上 0.704，全菜单 0.582 [C30]。加上 DenseTNT 的四模型一行：共同键上 0.664，全菜单 0.551 [N08]。
- 读法：键对不上不是“赢家不随架构走”的原因。限到共同键以后，事后赢家相同的窗仍不到 5%，照搬留下 −14% 到 19%；而多个模型共用一个动作能拿到各自最优的六成半到七成 [C30][N08][N03]。机会多个架构共有，赢家是谁各不相同 [N03]。
- **响应的大小。** DenseTNT 的替换位移中位数三颗是 0.75、1.19、1.21 毫米，95% 分位 70.8 到 73.3 毫米；大多数替换几乎不动输出，上界靠的是尾部（后半句是推断）[N04][N03]。
- **选择器的门槛。** 位移最大的那一步，要认对五成五到六成才不亏；认对八成、召回一半，拿到上界的两成出头 [N02]。这是不靠任何选择器的一把尺 [N03]。

### 2.1　几何零模型：不看误差方向，上界有多大

做法：每个可替换窗，误差的幅度取已存的原生误差，各替换的位移取自账本，误差方向在平面上均匀取 72 个角；逐帧幅度的形状取线性、常数、平方三种 [C30]。程序先定稿并记下摘要，再跑 [C30]。

| 零模型均值 ÷ 实际上界均值 | NDPNet | Wayformer | AutoBot | DenseTNT | 出处 |
|---|---:|---:|---:|---:|---|
| 全部菜单，线性 | 0.480 | 0.478 | 0.480 | 0.525 | [C30][N08] |
| 全部菜单，常数 | 0.361 | 0.369 | 0.376 | 0.413 | [C30][N08] |
| 全部菜单，平方 | 0.526 | 0.503 | 0.510 | 0.550 | [C30][N08] |
| 位移最大的一步，线性 | 0.353 | 0.336 | 0.365 | 0.447 | [C30][N08] |
| 8 个代表，线性 | 0.471 | 0.464 | 0.471 | 0.521 | [C30][N08] |
| 逐窗秩相关（全部菜单，线性；三颗）| 0.856、0.872、0.854 | 0.867、0.867、0.862 | 0.915、0.902、0.921 | 0.703、0.724、0.748 | [C30][N08] |

- **上界的一半左右，只靠误差有多大、替换能把输出挪多远就有了，与误差朝哪边无关。** 四个模型的比都在 0.36 到 0.55 之间，看形状 [C30][N08]。逐窗的秩相关 0.70 到 0.92：哪些窗上界大，大半也由这两样定 [C30][N08]。
- **一级一级往上的三个数** [N03]：方向随机 48% 到 53%（线性形状）；换成别的场景的真实误差重选 73% 到 79%；本窗自己的误差 100%。中间那一段我的解释是真实误差的方向不是均匀的，与替换位移有共同的结构；这是推断，没有检验 [N03]。
- 这一节不用任何未读的标签；DenseTNT 走评分绑定的账本 [C30]。程序可以原样用到没读标签的格上 [N05]。

### 2.2　MTR 的输出随周围对象的存放次序而变（nuPlan，07 一颗，登记的 100 窗）

| 量 | 值 | 出处 |
|---|---|---|
| 替换动作数 | 143,158 | [C31] |
| 两种写回下首选换成另一条候选的动作 | 22 个，0.015%，落在 8 个窗里 | [C31] |
| 首选没换时，首选的三十帧平均位移 | 中位 0.0002 毫米，第 99 百分位 0.3，最大 4.6 | [C31] |
| 首选换了时，新旧首选的位移 | 中位 174 毫米，最大 394 | [C31] |
| 每窗最大位移，去掉换了首选的动作 | 中位 0.016 毫米，最大 4.6 | [C31] |

- 读法：次序带来的底噪几乎全在那 22 个换了首选的动作上；去掉它们，每窗事后上界因次序而变的量不超过 4.7 毫米 [C31]。这是 07 一颗、登记的 100 窗，不外推到另两颗 [C31]。
- 我在更正件里推断“每窗约有一个动作因次序换首选”，高了；实测是每窗 0.22 个 [C31][N02]。
- 论文要在事后上界旁报这一项的量级；这是负责人签的句一里的话 [C34][C35]。

### 2.3　上界是很多个有正有负的响应里取出的最大值（NDPNet、AutoBot、Wayformer）

事后描述，不是登记结果；每可替换窗，95% 配对带 [C42]。

| 量 | NDPNet | AutoBot | Wayformer | 出处 |
|---|---:|---:|---:|---|
| 随机取一个替换，增益均值 | −1.955 [−2.371, −1.540] | −1.560 [−2.079, −1.053] | −1.357 [−2.002, −0.712] | [C42] |
| 随机取一个替换，为正的比例 | 0.496 | 0.505 | 0.500 | [C42] |
| 随机取 1 个，事后留好的，占上界 | 0.085 | 0.107 | 0.095 | [C42] |
| 随机取 3 个 | 0.204 | 0.254 | 0.209 | [C42] |
| 随机取 7 个 | 0.355 | 0.436 | 0.350 | [C42] |
| 随机取 15 个 | 0.530 | 0.630 | 0.520 | [C42] |
| 事后最优的那一对换了最高分模态，占窗（三颗）| 0.316、0.283、0.320 | 0.058、0.065、0.073 | 记录里没有 | [C42][N09] |
| 上界里来自换了模态的那部分 | 0.574 | 0.254 | 记录里没有 | [C42][N09] |
| S 选中的那一对放回原生菜单，占上界 | 0.017 | 0.246 | 记录里没有 S 选中的动作 | [C42] |
| 同一个换出对象、换入对象取平均，占上界 | −0.0005 | 0.144 | 同上 | [C42] |

- **一个替换是赚是亏，各占一半，均值略亏。** 上界靠的是在几百个这样的响应里事后取最好的一个；随机取 15 个就拿到上界的五成到六成 [C42]。这与几何零模型（第 2.1 节）说的是同一件事的两面 [N03]。
- **NDPNet 的上界有一多半来自换了最高分模态的窗**（0.574），AutoBot 是四分之一 [C42][N09]。模态一换，输出跳一大步；这部分上界最不像“认出了更该看的对象” [N03]。它与投影—符号一线里“换模态时符号读数低”对得上，后半句是我的联想，没有核 [N03]。
- **AutoBot 上 S 的原始增益，约六成靠“换出哪一个”就有**（同一换出对象、换入取平均，是 S 那一对的 0.583）；NDPNet 上换出对象单独不带来增益，全靠一对 [C42][N09]。

#### 同一批 WOMD 场景下，固定搜索次数后还能获得多少事后收益？

上表的保留率以各模型的完整菜单上界为分母。下图限定三模型共同可换的 3,247 窗，比较其中对象数最低和最高的两档，分母改用各模型在该档的平均原生误差。每个预算都允许事后不换，因此抽一条得到的是正收益部分的均值。〔[C50][C54][C70][C71][C72][C75][N10]〕

Among WOMD windows where all three predictors allowed a swap, we compared windows with 32–44 and at least 65 surrounding agents. With exhaustive search, hindsight gains as a share of mean native error were higher in the latter group by 5.85 percentage points for NDPNet and 6.28 for Wayformer. When we sampled 15 swaps uniformly without replacement and retained the best option in hindsight, including no change, the corresponding differences were −0.22 and +0.23 points. For AutoBot, the fixed-budget share fell by 2.78 points. These contrasts are descriptive and leave open how the distribution of candidate gains changes with scene composition. 〔[C59][C74][C76][C77][C78][C79][C80]〕

![三模型在两档周边对象数下的事后收益占比，分别考察 1、3、7、15 条及完整菜单](WOMD_budget_by_group.png) 〔[C60][C61][C81]〕

*With more than one draw, distinct swaps can share an incoming or outgoing agent, so the same search budget can cover different numbers of agents across scenes.* 〔[C57][C65][C66][C69][C70][N10]〕

[矢量图 PDF](WOMD_budget_by_group.pdf) · 横线为各档各自的名义 95% 区间。图中未画两档之差的配对区间。〔[C62][C73][C75][N10]〕

## 3　审计二：同等信息条件下的输出修正

### 3.1　标准与主对照（12 月 26 日定）

- 标准是**同一先验设计下不换对象的修正一族**；主对照是其中带门的整段修正 CG(F0)。负责人已同意 [C14]。
- 各臂共用同一组特征、同一批岭回归、同一折分；每条臂各选自己的岭强度、尺度和门 [C18]。S 另外多用了每个候选替换的一次前向 [C04]。
- 更正：第二版这里写“CG(F0) 与 S 用同一份预测残差、一起选参”，是错的，我读错了函数名。准确的说法是同一先验设计的不同用法 [C18][N03]。
- 主对照的推导分四步 [N03]：
  1. 审计一说，换一个对象对输出的作用是一个位移，赚不赚看它在误差方向上的投影 [N03]。
  2. S 的做法是在本窗的真实位移里，挑按预测残差算最赚的那一个，过了门才出手 [C18]。
  3. 去掉“只能挑真实位移”这一条，同一个打分的最优解是把预测残差整段加上去 [C21]。
  4. 所以带门的整段修正是 S 的直接对应物，两者相差的是“位移限制在真实替换上”这一处 [N03]。
- 基线要能由机制审计推出来；事先登记不是必要条件，也不能使一条基线成立 [C20]。
- N6 的登记读数照报。它回答的是“沿主轴走一位方向够不够” [N03]。它的主轴取的是残差能量最大的方向，不是可预测部分最大的方向 [C21]。
- N6 在十条直接修正里按点值的名次：Wayformer 第 9，AutoBot 第 2，DenseTNT 第 4；NDPNet 在列出的九条里最末 [N02][N04]。它当初定为主终点，依据是 AutoBot nuPlan 开发集上的一轮结果 [N06]。

### 3.2　每可替换窗，相对原生（做强第二批）

三颗合并，95% 配对带 [C17]。差值两行是表中两位小数的点值相减 [N07]。DenseTNT 一列的带向外取整 [N07]。

| 臂 | NDPNet | Wayformer | AutoBot 各自 4,972 窗 | AutoBot 共同 3,247 窗 | DenseTNT | 出处 |
|---|---:|---:|---:|---:|---:|---|
| 校准 B | 0.22 [−0.08, 0.52] | 2.55 [1.59, 3.51] | 5.80 [4.43, 7.19] | 5.32 | 2.55 [1.63, 3.44] | [C17][N04] |
| **S** | 1.30 [0.47, 2.13] | 6.21 | 25.38 | 25.96 | 17.63 [14.81, 20.52] | [C17][N04] |
| **CG(F0)，主对照** | 0.77 [0.21, 1.33] | 4.44 | 22.65 | 25.12 | 97.72 [81.54, 115.34] | [C17][N04] |
| C(F0) | 0.73 [0.30, 1.15] | 4.20 | 16.22 | 16.57 | 90.85 [74.32, 108.62] | [C17][N04] |
| M1 | 0.44 [−0.14, 1.00] | 3.96 | 24.56 | 24.27 | 25.89 [22.49, 29.29] | [C17][N04] |
| N6 | 0.39 [−0.19, 0.96] | 3.61 | 23.95 | 23.64 | 24.38 [21.01, 27.73] | [C17][N04] |
| N1 至 N5 的范围 | 0.42 至 0.63 | 4.13 至 4.16 | 16.9 至 17.2 | 未列 | 20.24 至 22.45 | [C17][N04] |
| **S 减 CG(F0)** | 0.525 [−0.117, 1.165] | 1.773 [0.707, 2.841] | 2.721 [−0.375, 6.147] | +0.84 | −80.09 | [C42][N07][N04] |
| S 减 N6（即 W2）| 0.908 [0.166, 1.638] | 2.607 [1.496, 3.757] | 1.424 [−0.680, 3.614] | 2.324 [−0.119, 4.816] | −6.75 [−9.35, −4.14] | [C42][N08] |
| S 减按内折效用选出的直接修正 | 没存 | 没存 | 0.757 [−1.423, 3.069] | 未出 | 没存 | [C42] |
| **S 减折外选出的直接修正** | 0.71 [0.06, 1.36] | 1.77 [0.70, 2.85] | 0.81 [−1.27, 3.00] | 2.41 [−0.48, 5.38] | −80.09 [−96.32, −65.31] | [C17][N04] |
| 五个外折各自选中的臂 | C、C、C、CG、CG | 都是 CG | 都是 M1 | CG、M1、CG、CG、CG | 都是 CG | [C17][N04] |

读法 [N03]：

- **对着主对照，换对象在三个模型上每可替换窗的点值多 0.5 到 2.7 毫米，在第四个上少 80 毫米** [N07][N04]。带在零以上的是 Wayformer 一格；NDPNet 与 AutoBot 的带含零，DenseTNT 的带在零以下 [C42][N04]。所以能写的是“三正一负的点值，其中一正一负分得清”，不能写“三个模型上都多” [N03]。
- 对着 N6，NDPNet 与 Wayformer 的带在零以上，AutoBot 的含零 [C42]。
- **先在折外选一条直接修正再比**：NDPNet 与 Wayformer 的带在零以上，AutoBot 两种窗的带都含零，DenseTNT 的带在零以下 [C17][N04]。这里的折外选臂用的是另外四个外折，不是内折效用；内折效用的版本排在第三批 [C22]。
- **DenseTNT 上，带门的整段修正相对原生的增益是事后上界的 1.477 倍 [1.241, 1.736]**；不带门的是 1.374 倍 [1.135, 1.634] [N04][N07]。这句话不靠任何选择器：在原生菜单里怎么挑，都不如直接修正 [C21][N03]。
- N1 与 N2 的均值到双精度末位相同，多个模型都如此，不是 DenseTNT 的特征 [C03][N02]。

### 3.3　全部窗，相对校准（登记的口径，留档）


下表相对校准，全部窗均值（登记的口径），三颗合并 [C01][C05]。NDPNet 一列没有带的四格，是用 S 的点值减去差值表里“S 减该臂”得到的 [C02][N02]。

| 臂 | NDPNet | Wayformer | AutoBot | DenseTNT | 出处 |
|---|---:|---:|---:|---:|---|
| **S** | 0.597 [0.169, 1.026] | 2.033 [1.245, 2.831] | 16.615 [14.385, 18.889] | 8.361 [6.966, 9.794] | [C01][C05] |
| CG(F0) | 0.31 | 1.050 [0.575, 1.519] | 14.305 [11.119, 17.249] | 52.753 [43.805, 62.428] | [C01][C02][N02] |
| C(F0) | 0.28 | 0.916 [0.612, 1.219] | 8.846 [6.924, 10.760] | 48.944 [39.881, 58.703] | [C01][C02][N02] |
| M1 | 0.12 | 0.786 [0.416, 1.149] | 15.926 [13.540, 18.282] | 12.936 [11.261, 14.631] | [C01][C02][N02] |
| N6 | 0.094 [−0.183, 0.365] | 0.588 [0.203, 0.962] | 15.406 [13.006, 17.788] | 12.100 [10.467, 13.758] | [C01][C05] |
| N1 至 N5 的范围 | 0.11 至 0.23 | 0.875 至 0.893 | 9.437 至 9.690 | 9.806 至 11.030 | [C01][C02][N02] |
| S 减 CG(F0)（同时带）| 0.291 [−0.132, 0.714] | 0.983 [0.299, 1.666] | 2.309 [−1.144, 5.763] | −44.392，没有配对带 | [C01][C02] |
| S 减点值最高的直接修正（同时带）| 同上一行 | 同上一行 | 0.689 [−1.566, 2.943]（M1）| 同上一行 | [C02] |

- DenseTNT：线性修正相对原生的增益，换到可替换窗，三颗是 128.0、78.0、87.1，对事后上界 64.8、62.7、70.9 [N02][N04]。

### 3.4　AutoBot 的选参、按内折效用选臂、回退组合

事后描述，不是登记结果 [C42]。

- **各臂选中的尺度不同。** 十五个（颗，外折）里：S 选 1.0 到 2.0；不带门的整段修正选 0.5（一处 0.7）；带门的选 0.7 到 1.0，阈值在 97 到 220 毫米；S 的阈值十五折里十二折不到 1 毫米，两折不设门，一折是 29.3 毫米。岭强度十五对都相同。S 与带门整段修正没有一对选了同一个尺度 [C42]。
- **这改了机制读取的设计。** S 的尺度只管挑哪一个替换；拿它当修正的尺度，是一条没有人调过的修正。设计页第四版的对照改用带门整段修正自己的参数（第 9.3 节）[C43][N03]。
- **按内折效用选臂**（候选是不带门、带门的整段修正和 N1 到 N6）：20261006 五折都选带门整段修正，另两颗十折都选 N6；领先第二名不到 1 毫米的有五折 [C42][N09]。S 减它是 0.757 [−1.423, 3.069]，带含零 [C42]。
- NDPNet、DenseTNT、Wayformer 三格首读没有存各臂的内折效用，这一行现在出不了；设计页第四版提出在机制读取时存下，待负责人一句话 [C42][C43]。
- **回退组合**（修正出手的窗用修正，其余窗用 S；相对校准，每可替换窗）[C42]：

| 格 | 组合 | S 单独 | 修正单独 | 出处 |
|---|---|---|---|---|
| NDPNet（N6）| 0.898 [0.150, 1.633] | 1.076 [0.306, 1.852] | 0.169 [−0.330, 0.657] | [C42] |
| Wayformer（N6）| 1.357 [0.563, 2.138] | 3.667 [2.245, 5.105] | 1.060 [0.368, 1.740] | [C42] |
| AutoBot（N6）| 21.237 [18.203, 24.229] | 19.575 [16.968, 22.271] | 18.151 [15.327, 20.950] | [C42] |
| AutoBot（按内折效用选出的）| 22.188 [19.029, 25.307] | 19.575 [16.968, 22.271] | 18.818 [15.885, 21.722] | [C42] |

- AutoBot 上组合的点值高于两者；NDPNet 与 Wayformer 上组合低于 S 单独。组合减 S 的配对带还没有，已请补；有带之前不读 [C44][N05]。

## 4　审计三：换对象比输出修正多拿多少

| 量 | NDPNet | Wayformer | AutoBot | DenseTNT | 出处 |
|---|---:|---:|---:|---:|---|
| W2 每可替换窗，逐颗 | +0.53 / +1.31 / +0.88 | +1.48 / +2.12 / +4.21 | +2.32 / −0.08 / +2.03 | −6.58 / −7.95 / −5.71 | [C03][N04] |
| 登记判级（全部窗）| 丙 | 见总表（五）| 见总表（五）| 丁 | [C01][C05] |
| 原生误差（参照 Δ 的一百倍）| 246.5 | 270.2 | 378.9 | 502.8 | [C01][C05] |

- **撤回“W2 的方差 93% 在模型之间”。** 那个数靠 DenseTNT 一个模型：去掉它，组间占比 36.7%，组内相关 0.198 [C09][N02]。站得住的是：DenseTNT 三颗同号为负；另外三个模型九颗里八颗为正，这三个之间分不开模型差与种子差 [N02]。
- **同一个模型里，W2 随场景变。** AutoBot 的共同 3,247 窗上界 90.5、W2 +2.32；另外 1,725 窗上界 84.7、W2 −0.27。上界相近，换对象的增量一正一零 [C09][N02]。按替换数三分的表到了，见下 [C42]。
- **W2 随菜单大小走。** 每格把可替换窗按替换数三分，W2 每可替换窗 [C42]：

| 格 | 第 1 层（菜单最小）| 第 2 层 | 第 3 层（菜单最大）| 出处 |
|---|---|---|---|---|
| NDPNet | 0.831 [−0.297, 1.941] | 0.255 [−0.988, 1.511] | 1.661 [0.175, 3.097] | [C42] |
| AutoBot | −0.271 [−4.360, 3.850] | 0.966 [−2.497, 4.506] | 3.644 [0.215, 7.201] | [C42] |
| Wayformer | 1.414 [−0.260, 3.211] | 2.926 [0.980, 4.982] | 3.576 [1.433, 5.716] | [C42] |

- 上界三层依次：NDPNet 54.8、66.2、77.2；AutoBot 84.7、83.8、97.0；Wayformer 66.4、80.4、93.4 [C42]。
- 三格里菜单最大的一层 W2 的带都在零以上；最小的一层都含零 [C42]。AutoBot“另外 1,725 窗”与它菜单最小的一层各列的数相同，执行方推断是同一批窗，逐窗核对在做 [C42]。所以上一条“随场景变”，更准的说法是随菜单大小变 [N03]。
- 假说，待机制读取检验：菜单越大，离预测修正近的真实位移越容易找到，换对象相对修正的劣势越小 [N03]。
- **12 月 22 日写下的规则，NDPNet 读完后结算：命中。** 规则是：不带门的整段修正 C(F0) 的增益占原生误差不到 4.8% 时 W2 为正，超过为负 [C01]。NDPNet 是 0.11%，登记的 W2 是 0.503 [0.092, 0.909] [C05][N02]。四个点里三个是先看了结果才有的，所以它目前算一次事前命中；MTR 是下一个点 [N03]。
- **比这条规则更细的是一条逐窗的界**：真实位移相对整段修正的优势 δ 满足 −q ≤ δ ≤ min(q, 2e − q)；e 是预测修正自己的误差，q 是它到所选真实位移的距离 [C21]。我在四十万个随机窗上复算，没有越界 [N02]。它能在一个模型内检验，排在机制读取里（第 9 节）[C23]。
- **D_A 与 O**：D_A 是 S 出手的窗上 S 比 N6 多拿的；O 是 S 不出手的窗上 N6 拿到的取负；W2 = D_A + O [C30]。每可替换窗，95% 配对带 [C30][N04]：

| 格 | D_A | O | W2 | D_A 占 W2 | 出处 |
|---|---|---|---|---:|---|
| NDPNet | 0.721 [0.029, 1.402] | 0.187 [−0.049, 0.433] | 0.908 [0.166, 1.638] | 0.79 | [C30][N02] |
| Wayformer（增量非零当出手）| 2.151 [1.054, 3.267] | 0.457 [0.130, 0.792] | 2.607 [1.496, 3.757] | 0.83 | [C30][N02] |
| AutoBot | 1.344 [−0.717, 3.481] | 0.080 [−0.204, 0.367] | 1.424 [−0.680, 3.614] | 0.94 | [C30][N02] |
| DenseTNT | −6.30 [−8.88, −3.72] | −0.44 [−0.76, −0.15] | −6.75 [−9.35, −4.14] | 0.93 | [N08][N02] |

- 四格里 W2 的八成到九成多出在 S 出手的窗上；O 一项小，NDPNet 与 AutoBot 的带含零 [C30][N08]。全部窗口径的 D_A：NDPNet 0.399 [0.016, 0.777]，Wayformer 1.192 [0.585, 1.811]，AutoBot 1.141 [−0.608, 2.953]，DenseTNT −3.492 [−4.922, −2.062]；AutoBot nuPlan 留出 3.465 [C30][C01][N08]。
- W2 是两种做法谁好，不是“修正之后再换还能多拿多少”。后者排在机制读取里（第 9 节）[C09][N03]。

## 5　登记口径的主表（全部窗均值，留档）

| 比较 | NDPNet | Wayformer | AutoBot | DenseTNT | AutoBot nuPlan 留出 | 出处 |
|---|---:|---:|---:|---:|---:|---|
| 参照 Δ | 2.465 | 2.702 | 3.789 | 5.028 | 3.185 | [C01][C05] |
| B，校准比原生 | −0.065 [−0.299, 0.169] | 2.088 | 6.536 | 3.391 [2.706, 4.089] | 14.264 | [C01][C05] |
| W4 | 0.094 [−0.183, 0.365] | 0.588 [0.203, 0.962] | 15.406 [13.006, 17.788] | 12.100 [10.467, 13.758] | 2.530 [0.396, 4.664] / [0.738, 4.322] | [C01][C05] |
| W2 | 0.503 [0.092, 0.909] | 1.445 [0.828, 2.086] | 1.209 [−0.574, 3.071] | −3.739 [−5.182, −2.301] | 3.794 [1.981, 5.608] / [1.755, 5.834] | [C01][C05] |
| W1 | 0.597 [0.169, 1.026] | 2.033 [1.245, 2.831] | 16.615 [14.385, 18.889] | 8.361 [6.966, 9.794] | 6.324 [3.972, 8.676] / [3.286, 9.361] | [C01][C05] |
| 事后上界 | 36.440 | 44.172 | 75.106 | 36.660 | 64.377 | [C01][C02] |

- WOMD 是 95% 配对带；nuPlan 留出是名义 98.75% 的日带 / 聚类带，权重是三级日等权，与 WOMD 分开读 [C01][C04]。
- nuPlan 的 W2 点值高于它的参照 3.185，两条带都含参照：WOMD 上“增量低于参照”的样子不能照搬到 nuPlan [C01][C09]。
- nuPlan 一格“上界占原生误差”的百分比暂不入表；D_A 的定义已对上，值见第 4 节 [C04][C26]。

## 6　各件的状态

| 项 | 状态 | 出处 |
|---|---|---|
| MTR WOMD 首读 | 更正件已签；首读批示未下；起 06 之前那一趟未交付，交付后我判，再请批示 | [C36][C37][C25] |
| MTR nuPlan 开发集评分与留出 | 06、07 的两句已签，签字记录已出；四次读取未批，我还欠精读更正后的走查与证据清单；08 在生产 | [C34][C35][C31] |
| Wayformer nuPlan 留出 | 未读；评分程序还没有人写，先问「留出线7b」会话有没有稿 | [C39][N05] |
| 做强第二批第四节（科研（11））| 已交付，已进本表 | [C17] |
| 做强第二批的补充七项与第二份便条八项 | 第一、二份交付已到并进本表；乙部（速度层、菜单动作数、代表曲线）在做 | [C30][C42][N05] |
| 做强第三批（不读标签）| 便条已写，待转 | [C22][N05] |
| 含 AutoBot 的跨架构各行与多模型共同比 | 已在共同键上重算，进了第 2 节 | [C30] |
| 模型响应表 DenseTNT 格 | 已在评分绑定的账本上重做，受限 | [C17][N04] |
| 读过另一份 DenseTNT 账本的程序 | 按本表的行追，等统筹报每一行的流身份 | [C22] |
| 已读四格的机制读取 | 负责人已同意；设计页第四版；跨家族复核已回并逐条判过；排在 MTR 首读之后；放行另批 | [C15][C43][C33] |
| 按内折效用选出的直接修正这条对照 | AutoBot 已出；另三格首读没有存内折效用，拟在机制读取时存下，待负责人一句话 | [C38][C42][C43] |
| 基线角色咨询 | 答复已回，逐条判断见判断件 | [C21][C22] |
| NDPNet 609 个非有限阈值的计数 | 已排 | [N05] |

## 7　论文现在能写的话（草稿，数随第 6 节更新）

- Hindsight single-swap headroom is large (66–90 mm per replaceable window), yet 73–79% of it is reproduced when the menu is re-optimised against another scene's error [N03].
- Two thirds of it is the value of knowing, window by window, whether to take the single largest move; taken blindly, that move loses 30–71 mm on average [N03].
- A decision-time swap policy gains 1–20 mm over calibration; a same-information output correction that changes no input gains a comparable amount, and for one predictor a plain linear correction exceeds the entire raw headroom [N03].
- The increment of swapping over correction is positive in eight of nine seeds for three predictors and negative in all three seeds of the fourth; within one predictor it differs between window populations with similar headroom [N03].
- Against the gated full correction, swapping changes the gain by +0.5 to +2.7 mm per replaceable window for three predictors (the interval excludes zero for one of them) and loses 80 mm for the fourth [N03].
- For that fourth predictor a linear output correction recovers 1.48 times the raw hindsight headroom, so no selector restricted to the raw menu can match it [N03].
- Hindsight winners do not carry over between architectures: on the same windows and futures, and with both optima restricted to the keys two predictors share, they pick the same swap in under 5% of windows [N03].
- About half of the headroom is reproduced by a null model given just the size of the error and the displacements the menu can produce, with the error direction drawn at random [N03].

## 8　已定的事（12 月 25 日夜至 26 日凌晨）

- **撤下“更强的选择器”。** 负责人的理由：选择器的强弱没有可参照的标准 [C16]。替它的是三样不靠选择器的量（第 0 节）[N03]。
- **两个没读的 nuPlan 格多留一个起点。** 负责人的话是“留” [C16]。Wayformer 一格我先前拿收口条款去挡，这是死板，已改 [C20][N03]。
- **主对照换成带门的整段修正** [C14]。
- **已读四格第二次用真值，做。** 条件是流程干净、不添加额外的科学问题 [C15]。
- **什么时候要事先定** [C20][N03]：
  - 要守的三种：没读过的标签第一次读；已登记的终点按登记的定义原样报；看了结果才能挑的东西（臂、阈值、窗）要用折外或另一格去验 [N03]。
  - 不必守的：机制分析、加对照、按设计逻辑换主对照、对已读数据再分析、重开我们自己写的收口条款、论文写不写执行细节 [N03]。
- **12 月 26 日又定的** [N05]：MTR WOMD 更正件，负责人签了 [C37]；MTR nuPlan 06、07 的两句，负责人签了 [C34]；首读封存记录里的选参一栏，同意开 [C38]；Wayformer nuPlan 留出的评分程序，先问「留出线7b」会话有没有稿 [C39]。
- 折内选臂的规则：候选是不带门的整段修正、带门的整段修正和 N1 到 N6；每颗每个外折取内折效用最高的一条，并列按这个次序；M1 与 N6-1se 没有自己的内折效用，另报 [C40]。
- 几何零模型仍是机制上最可能出突破的一项：靠响应几何和误差幅度、误差方向随机，上界有多大；程序定稿先记摘要，再原样用到没读标签的格上 [C09][C11]。

## 9　方向与路线（每轮更新）

负责人要求把后面的方向和路线记在本表 [C13]。

### 9.1　论文的骨架

- 命题不变，见第 0 节 [C06]。
- 审计一要立的话：事后上界大，但它大半是“逐窗知道该不该走大步”的价值；赢家不随种子走，也不随架构走（第 2 节）[N03]。
- 审计二要立的话：同一先验设计下不换对象的修正，拿到的与换对象的策略同量级；主对照由 S 自己的打分推出（第 3 节）[N03]。
- 审计三要立的话：换对象相对主对照的增量小，有正有负；何时为正，由预测修正有多准、离真实位移有多远来定。后半句等机制读取检验（第 4 节）[N03]。
- 贡献的写法：一是审计框架和三层量；二是把同先验的修正一族立为选择方法的对照，N6 是其中登记过的一条 [N03]。
- 执行细节不进正文；公开仓库就是披露 [N06]。

### 9.2　次序

1. MTR WOMD 首读：更正件已签；起 06 之前那一趟交付，我判；首读批示；06 单独起；06 的可用性检查和验收都过了再起 07、08 [C24][C36][N05]。
2. 首读之后做机制读取：已读的四格，同一版程序，先在造的真值上跑通；四格请负责人一并批。MTR 首读验收以后要不要用同一版跑第五格，另批 [C32]。
3. 并行、不读标签：第三批；第二批补充七项；含 AutoBot 的跨架构各行在共同键上重算；DenseTNT 各行的流身份 [C22][N05]。
4. nuPlan：MTR nuPlan 两句已签；我精读更正后的走查与证据清单，再请负责人批四次读取；留出范围页定稿，再读留出；Wayformer nuPlan 留出先落实评分程序 [C35][N05]。
5. 写作：摘要 1 月 14 日截止，全文 1 月 22 日截止；负责人 12 月 29 日离开台北 [N06]。

### 9.3　机制读取（照设计页第四版）

要量的仍是四项 [C43]：
- **S 与带门整段修正之差，按窗群记账。** 可替换窗按两条策略实际出没出手分四群。差 = 都出手的窗上（真实位移 − 整段修正）+ 只有 S 出手的窗上 S 的增益 − 只有整段修正出手的窗上它的增益。三段都是实际执行的量，不设假想的臂 [C43]。另报两格假想量：各自不出手的窗上，对方的做法会拿到多少 [C43]。
- 整段修正用它自己选的岭强度与尺度。第三版用的是 S 的尺度，改掉了，原因见第 3.4 节 [C43]。
- **修正之后再换。** 进表的是起点确实出手、S 也出手的窗上那部分 [C43]。
- **校准菜单上的事后上界。** 直接修正高于它的格，能写“限定在这份菜单里挑的策略，连事后最好的也赶不上直接修正的均值”。S 减 CG(F0) 为正的三格里这一行的点值已定为负；悬着的是 DenseTNT 一格 [C43][N04]。
- **两条策略都出手的窗上按 q 与 e 的分档**，e 与 q 用整段修正自己的场；各档贡献加起来等于第一段 [C43]。
- 进机制表的五行固定，不论正负：第 1 项的三段；带门整段修正起点上的叠加部分；直接修正减校准菜单上界 [C43]。
- 规矩不变：读取在登记写的读取次数之外，放行那句话要点名；四格同一版；登记终点的表不重出；重算与首读对不上就停 [C43]。
- 加的一项留存（各臂每颗每外折选中的参数与内折效用）待负责人一句话 [C43]。

### 9.4　已封存、还没结算的判断

| 件 | 管什么 | 状态 | 出处 |
|---|---|---|---|
| `SJ_STRENGTHEN_BATCH2_AND_MTR_20261225.md` | 做强第二批与 MTR | 结了一部分：折外选臂三条里两条发生，NDPNet 一条没有发生 | [N05] |
| `SJ_BATCH3_FAMILY_AND_SPEED_LAYER_20261226.md` | 第三批与速度层 | 未结 | [N05] |
| `SJ_SECOND_USE_MECHANISM_PASS_20261226.md` 与补充 01、02 | 机制读取 | 未结 | [N05] |
| `SJ_CONSULT_SECOND_USE_DESIGN_20261226.md` | 设计页的跨家族复核 | 已结：十一条里六条发生，两条发生一半（理由与我想的不同），三条未发生；对照表在判断件 | [C33] |
| `SJ_INNER_SELECTED_AND_MTR_NULL_20261226.md` | 折内选臂、MTR 的零模型、115 窗 | 结了三条：AutoBot 多数选带门整段修正，没有发生（十五折里五折）；AutoBot 的带含零，发生；115 窗是编号写法不同，没有发生（是名册与窗外的划分不同）。另三格的各条因首读没存而未结 | [C42][N05] |

### 9.5　容易忘的细节

- 各臂共用先验设计、各自选参；不要再写“同一份预测残差” [C18]。
- 第二批的折外选臂用的是另外四个外折，不是内折效用 [C22]。
- 动作键：NDPNet 与 DenseTNT 完全相同，Wayformer 对上 99.0%，AutoBot 对上 NDPNet 键的 45.2%、自己键的 63.7% [C17][N07]。原因已核：名册 14 位对 31 位，加候选之差 [C30]。
- Wayformer 没有存 S 选中的编号：实现比例一算不了，出手率只有下界 [C17]。
- NDPNet 的 W4 带含零；研究逻辑一页里“四格下端都高于零”要改 [C05][N05]。
- DenseTNT 的数只在本表和受限文件夹；由它推出的那个阈值不外传 [N04]。
- 首读程序在 S 没出手的窗上把选择序号记成 −1；拿它直接索引会取到最后一个替换。要门前的赢家，从打分阶段取 [C33]。
- 程序里存的残差是输出减真值；加到校准输出上的整段修正要取负。程序里叫 C 的臂是不带门的整段修正，不是校准基线 [C33]。
- “修正之后重新挑不会出手”这句话我写错过两次（没写条件；阈值为负时不成立）。不再用它当理由 [C33]。
- NDPNet、DenseTNT 的合同写每颗至多三次读取，Wayformer、AutoBot 所依的补充登记写每颗读一次；机制读取是另加的一次 [C33]。
- Wayformer nuPlan 的补充计划第 2 组已经留了每个合法替换在校准后的误差，含 S 不出手的窗 [N06]。

### 9.6　没有查到或没有核的

- B 账本的来历已查到（第 2 节）；为什么要统一，原话未查到 [C29]。
- NDPNet 与 Wayformer 那 115 窗：两格的对象是同一批，名册与窗外候选的划分不同；两个读取程序为什么排得不同，没查清，已请读那两段代码 [C42][C44]。
- AutoBot 的效用代码，执行方对的是本机副本，没有核它与 241 上部署的是否同字节 [C42]。
- NDPNet 与 Wayformer 拟合用的速度取自哪个文件 [C42]。
- nuPlan 留出的原生误差总均值：点名的两份文件里合不出来 [C30]。
- AutoBot 的键为什么对不上：已查清，是名册 14 位对 31 位，加候选之差 [C30]。
- S-donor 的供体配对函数没有读；其余三格的 K6 结果没有读 [N05]。
- NDPNet 与 DenseTNT 的主分析用的是 29 列还是 36 列特征，要对 [C21][N05]。
- MTR nuPlan 那两个 1,157 与 630 毫米的量属于哪一类；开发集评分的走查和证据清单还没精读 [N05]。

### 9.7　待转的件

| 给谁 | 件 | 状态 | 出处 |
|---|---|---|---|
| 统筹，转 MTR nuPlan 会话 | `SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md` | 已交负责人；转没转到我不知道 | [C35] |
| 统筹，转科研（11）| `NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md` | 待转 | [C44] |
| 统筹，转科研（11）| `DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r4.md` | 待转；接替第三版 | [C43] |
| MTR WOMD（241）| `SUPP01_PRE06_DESIGN_20261225.md` | 未发；那一趟已在跑，到交付时看还要不要发 | [N05] |
- 此前各份便条统筹都已收下 [N05]。

<details>
<summary>本版依据与核对范围</summary>

原稿的引文编号逐项对应第五版已核符的文证行。原始出处保存在该版。本次只复核新增部分，未重开旧引文指向的研究材料。接件时核对了第五版、英文稿及本次复盘与各自回执。沿用已核算的三模型共同窗结果和原图。台账与日志只用上次摘录定位。〔[C50][C51][C52][C53][C54][C55][C58][C59][C60][C61][C62][C63][C64][C82][C83][N10]〕

图注依据配对构造和均匀无放回抽样。用精确组合数和逐次计数两法核对换入、换出对象的覆盖，仅检验抽样含义。未复跑复盘中的模拟，未接站或打开逐窗数据与标签。原图的两个版本均按原字节放在本版同目录。〔[C52][C56][C57][C61][C62][C65][C66][C69][C70][C71][N10]〕

研究技能第 07 版。使用本机 Python 标准库，在任务目录以 python -B -u 调用核对、组合计数与本会话扫描脚本。扫描覆盖本会话第 32039 至 32157 行的 17 次工具输入，原始输出见扫描件。截点后只做已列文本核阅、编排、回读与本机文证检查。〔[C63][C64][C65][C66][C67][C68][N10]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r5.md 第五版原文，沿用未变的段落与出处。〔[C50]〕

SUPERSEDED-OK CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt 第五版原文证，原编号按对应核符行承接。〔[C51]〕

SUPERSEDED-OK JUDGEMENT_CODEX_FIXED_BUDGET_READING_20261228.md 本次复盘，核阅对固定次数的限制。〔[C52]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_CODEX_FIXED_BUDGET_READING_20261228.txt 复盘的原文证。〔[C53]〕

SUPERSEDED-OK WOMD_FIXED_BUDGET_READING_20261228.md 英文稿及共同窗定义。〔[C54]〕

SUPERSEDED-OK CLAIMS_WOMD_FIXED_BUDGET_READING_20261228.txt 英文稿原文证。〔[C55]〕

SUPERSEDED-OK table2.py 前提，随机择优、逐窗等量和区间。〔[C56]〕

SUPERSEDED-OK cells_g.py 前提，三格取数和旧口径核对。〔[C57]〕

SUPERSEDED-OK prior_excerpt.txt 前提，台账两册与日志，限定相关段落。〔[C58]〕

SUPERSEDED-OK audit.txt 前提，独立算术与方差近似结果。〔[C59]〕

SUPERSEDED-OK figure.py 工具，固定预算与完整菜单插图。〔[C60]〕

SUPERSEDED-OK WOMD_budget_by_group.png 插图，内部审阅。〔[C61]〕

SUPERSEDED-OK WOMD_budget_by_group.pdf 插图，同图矢量版。〔[C62]〕

SUPERSEDED-OK basis.py 工具，接件及前提核对。〔[C63]〕

SUPERSEDED-OK basis.txt 前提，文本和原图核对结果。〔[C64]〕

SUPERSEDED-OK overlap.py 工具，固定候选配对下的组合计数及递推。〔[C65]〕

SUPERSEDED-OK overlap.txt 前提，示例中的覆盖数与重复概率。〔[C66]〕

SUPERSEDED-OK trace.py 工具，本会话命令扫描。〔[C67]〕

SUPERSEDED-OK trace.txt 工具记录，扫描范围及技能摘要。〔[C68]〕

</details>

```claims
C01 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 4 | contains "7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09"
C02 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 5 | contains "8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"
C03 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 6 | contains "d8581f8840d13476d31ba04f124446fec10df0a765ec5565b957d3804febb7e3"
C04 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 7 | contains "a494ab8112ef2bd7df71f3528368a0cc2938c568940d30f136936e9ed0256b1c"
C05 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 8 | contains "7f2a4848d2bffa696e91ba43167468a1192e5affff22258a1a8731a0e4991e42"
C06 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 9 | contains "在固定输入对象预算下"
C07 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 10 | contains "而是要整合，而且要附和全线逻辑"
C08 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 11 | contains "dbbda8c3c09e893df87e8dc09094276114deec11e959d175269df1c93f84d03d"
C09 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 12 | contains "2c6b653ebb0b2ef56c814a2cfb4e13d64968358491aa386a7f031d01ebfe80e8"
C10 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 13 | contains "47fb4a845e13d45e5fa06316a1d3e8b8e5c2aa9f170a00866e83f534ff9d562b"
C11 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 14 | contains "bdc3a4a9e75bbb4e9a5b9fb0ce5418354e7572a429e69f427801e8672fbf0f9c"
C12 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 15 | contains "8ec2c9c39402e90334ae2792e50fd11d5df0966a4b961f99c4c4e1cef3276c7e"
C13 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 16 | contains "后面的方向和路线等都计入主线总表里面"
C14 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 17 | contains "：同意"
C15 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 18 | contains "不要添加额外的科学问题"
C16 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 19 | contains "f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa"
C17 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 20 | contains "d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013"
C18 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 21 | contains "select_joint3(cG, tol)"
C20 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 22 | contains "ae24e373c56c581f24a3ef5bad72498254888ee668062eee16fc158d3c83666e"
C21 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 23 | contains "df9520bad1de7ac4af9c059e66952fe91c590a703808b44e075af2f06cd537bf"
C22 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 24 | contains "edf19ffca359d47942dd5e7c1c9751ab51a85a59a0fbe83d2d35c2e7f2c971bc"
C23 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 25 | contains "7d8f538e4e9757c04c2e8befe95aeb464784a329af02ffe6a127fe880ddbf403"
C24 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 26 | contains "b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0"
C25 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 27 | contains "73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9"
C26 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 28 | contains "ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4"
C27 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 29 | contains "f94924ad6a72414ba4e8d6bd11c78bd1abcaec98a141e153133ad16826f87624"
C28 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 30 | contains "c9f0eee47e8bf690ffdd18d9925ff48e02e47cc2dd2ea9594be39d3cf59fffed"
C29 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 31 | contains "批准切换至统一 B"
C30 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 32 | contains "b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1"
C31 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 33 | contains "29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3"
C32 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 34 | contains "8098b9f028321beeadecdf650022fbcf0756dcdf589ec76d333c2cc15ef796b9"
C33 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 35 | contains "bca3d61e84c68ba45f2798e1a255c79229267dbc9b67f4751d8beb98aa637e52"
C34 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 36 | contains "句一，句二我签。"
C35 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 37 | contains "3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775"
C36 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 38 | contains "ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd"
C37 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 39 | contains "我签 MTR WOMD 更正件"
C38 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 40 | contains "F_statistics：我同意开。"
C39 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 41 | contains "先去问问留出线7b会话有没有稿子"
C40 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 42 | contains "cd49a8281bf7b541ceb857cf6d168c7ba3ebc8dcd538c66f84eace9d0cd51b4e"
C41 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 43 | contains "aba525b823a198f76aeed1281fca0999aced2391e4876d4eddf3d9f5d3907a16"
C42 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 44 | contains "c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
C43 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 45 | contains "4024e2025d690f20cc18be036ceccb7a4154bfef855905760e6b832c534c1bed"
C44 | line | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | 46 | contains "c3340fe4bf25f79d2b14db608d09002985baaedb3818c63515e77eea04877295"
N01 | nocode | 本件的定级、范围、保护级别、编排规矩、与第四版的差别
N02 | nocode | 主线总表（二）用 Claude Science 单元做的换算与复算（run_8kp8ak52vt2j03f8jzrdha70fb、run_087fk6jv5rnen073grfx3gqaa7、run_s0wc5zks1xkrp274r1pkn92h4n、run_mmrbr2ws942gq13jkrgzq36j5t、run_dvp3g87bhkvwjxk6vmyds8hhnd、run_9mg3f8265svdsa5napsb27sqj3、run_a00xkrx12ck15de4kcx60yfgcz）
N03 | nocode | 主线总表（二）的读法、推断、假说与论文草句
N04 | nocode | DenseTNT 的数取自受限保管文件，只在本表和负责人处
N05 | nocode | 待出、已安排与待定各项的状态
N06 | nocode | 台账、日志与记忆件所记的旧事和日期，本轮没有重开原文
N07 | nocode | 第三版做的换算：两位小数点值相减、受限格的带向外取整、键的占比（run_cfyq7ahe1352111gcf2scqvvas）
N09 | nocode | 第五版做的换算与复算：交付各表的比值、加权与选臂（run_fdsmy5xtsxpy3nyegcfkm78z66）
N08 | nocode | DenseTNT 的零模型、D_A 与共同键各数，由我从受限文件夹的两份件读出并取整（摘要 261b182b 与 e2c0418d 开头的两份）；带向外取整；换算见 run_a00xkrx12ck15de4kcx60yfgcz
C50 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506
C51 | sha | T5\cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt | db0cccd0590e66322388e46a727a3e03ad709f4c05c3ba8aab7a60f0dac5cfc4
C52 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_FIXED_BUDGET_READING_20261228.md | c754b4978a3106cc6e0471551abd2fdde5c8c866705339c5924d1d75fef6c813
C53 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_CODEX_FIXED_BUDGET_READING_20261228.txt | 34cc28e4c98e72f7fdc8fa4c036a94b4aef965cbbc1aeb186d01d5c9c104cf3c
C54 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\WOMD_FIXED_BUDGET_READING_20261228.md | 40dda5bb1b02544f54ed1f4b9bec16b9836156dac6cd0e370bbc2bb965452b90
C55 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\CLAIMS_WOMD_FIXED_BUDGET_READING_20261228.txt | b8a9c4956f977cebafa3b1c010bcfbdea090791603ab14267a33d47d92f927e0
C56 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C57 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C58 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\prior_excerpt.txt | e13bb743c96dbfb141970fef62204b89a7350744076ba900a62604b9e3779b8b
C59 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | bfba8de2c4f3f9c8c175fd267333ed61d247bcc6708c2322c1384a63165d68b0
C60 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\figure.py | 8043f9785c74b6a5dfea41bffa67c208c66a3ddbe617cfc992bff835cb22d2fb
C61 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\WOMD_budget_by_group.png | 8d3749cfbf353420eb7bab39a06a3248a3bcfd4dbafc97abdd19258d6decc56e
C62 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\WOMD_budget_by_group.pdf | 159501dff8f028db681cd50bbc6acd2b388756ebcde1715a902adaa57a4b66de
C63 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_s23_09\basis.py | 88dee31dfbf50fc6b8e44a4ffcb3564666ba4d298b46039202d7fc95829eed4a
C64 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_s23_09\records\basis.txt | 40b5095da78ed091d474f772ef78ab654f1f5af8f4c8f1fd67976a15db2d9e4b
C65 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_s23_09\overlap.py | 4d0c85bcf6cbd58a292600941451e3f022bea7ba51867a415379c2dc00a7d2e9
C66 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_s23_09\records\overlap.txt | 45822ee111d76ef874b3db81d8b36fcce21493654e047df7e4253c3ba03db3ee
C67 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_s23_09\trace.py | 45f7d54ec7f83d5b7f8459631d11ac1688774fc1c048ce6b380b3a9e9af37e3c
C68 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_s23_09\records\trace.txt | 63449bd6fd4dee2567103282df7e01ac9389bb892ee8a5646e81bc87f03b685a
C69 | line | T5\cl1329_keyan11\four_tables_28g\cells_g.py | 92 | contains "for i in ids[1:] for j in other"
C70 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 99 | contains "over a uniformly random m-subset"
C71 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 119 | contains "np.maximum(0.,g).mean()"
C72 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 163 | contains "np.divide(v,v[:,0:1]"
C73 | line | T5\cl1329_keyan11\four_tables_28f\table2.py | 158 | contains "np.quantile(x[1:]"
C74 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\WOMD_FIXED_BUDGET_READING_20261228.md | 10 | contains "Among WOMD windows"
C75 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\WOMD_FIXED_BUDGET_READING_20261228.md | 14 | contains "低档 1,133 窗"
C76 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 32 | contains "SINGLE AutoBot rm15"
C77 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 39 | contains "SINGLE NDPNet rm15"
C78 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 40 | contains "SINGLE NDPNet H"
C79 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 46 | contains "SINGLE Wayformer rm15"
C80 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\audit.txt | 47 | contains "SINGLE Wayformer H"
C81 | line | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_FIXED_BUDGET_READING_20261228.md | 34 | contains "完整五行"
C82 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\prior_excerpt.txt | 7 | contains "等共同窗的数"
C83 | line | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\records\prior_excerpt.txt | 18 | contains "不再加表"
N10 | nocode | 第六版的编辑范围、图注措辞、比较解释及本机工具使用说明。
C84 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 5 | contains "主线总表（二）（Claude 对话）"
```
