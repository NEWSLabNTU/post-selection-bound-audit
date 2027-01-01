# Wayformer nuPlan 留出｜三成预测、同起点上界与论文主张

Tier 3 - 混用原生与校准菜单、把读前预测当作主终点，都会改变留出结论。仅从已封存的误差标量与现有汇总复核。[C09][C31][N01]
Action: none

**限负责人和主线总表（二）。** 台北时间 2027-01-01 11:50。这是第七版总表的私有读数附页，更新[上份交接报告](HANDOVER_20270101_PRIVATE.md)中“三成预测待判”一项。登记、原评分和主终点未改。程序、演练与标签的边界按 12 月 31 日负责人原批，复核沿用核对纪律 v4 与文证 v6。[C07][C09][C31][C36][N01]

## 结论

**Wayformer 触发三成预测，点值方向符合。** 在本批留出录制上，S 能从同一批出手窗中挑出优于均匀抽取的动作。相对 N6 的两条描述带都在零以上。相对独立选参的 CG(F0)，两条描述带均含零。相对同参的 CG_S，两带均在零上。按签定读法，论文仍不能说 Wayformer 在 nuPlan 上胜过主对照。[C08][C09][C14][C23][C30][C33]

**最值得进正文的是同起点的比较。** S 从校准输出出发，平均得到校准菜单事后机会的 **2.03%**。换成另一车日的误差方向、保持本窗校准误差的尺度、重新看答案择优，仍得到原事后机会的 **71.91%**。前者是实际策略，后者仍能预知伪目标，二者不可相减来估计信息价值。供体结果为既有补充分析。[C01][C04][C15][C17][C24][C25][N02]

![同起点的事后机会与各对照的配对点差](WF_CG30_0101.png)

[矢量图](WF_CG30_0101.pdf) · [制图文件](plot_WF_0101.py)。图 a 都用全体合格窗和 C-med 起点。图 b 的两带均为名义 98.75% 描述带，点为同一估计，纵向错开仅为看清两带。图与数据同级保护。[C01][C08][C14][C23][C24][C25][C37][C38][C39]

## 1　为什么现在可以判

上次取回的四个比较只来自主结果的分带表，缺了可替换窗的原生损失、原生菜单最小损失及车日分组。上次没有沿着写入程序追到另存的误差表。现在已在 241 私域核回两个二进制文件的表头、整件摘要、三颗顺序、原封包和主结果摘要。两件各 14,451 条记录。全部 4,817 窗、三颗、三秒首选 ADE 都有有效值。计算原生机会时，动作编号从 0 开始。每窗仅使用第 0 行和第 32 行起的合法单换，排除删除行。八臂表按原顺序读第 7 臂 CG(F0) 和第 4 臂 S 的首选 ADE，臂序数从 1 开始。[C40][C41][C10][C11][C12][C13][C18][C19][C20][C23][C26][C30][C36]

用封存分组中的合法候选数 L>0 判可换，核原生菜单恰有 31L 个单换。S 关门的可换窗仍计入。先逐窗计算，再在每个支持内按录制内窗、车日内录制、车日、三颗系统逐层等权。对两批窗另用展开的等价权重核算。三颗系统在相同录制上，不能按三批独立样本处理。[C09][C13][C14][C16][C20][C23][C32]

| 已登记的量 | 支持 | 06 | 07 | 08 | 三颗等权 |
|---|---|---:|---:|---:|---:|
| G，原生误差减 CG(F0) 误差 | 可换 | +1.70789 | −0.53408 | +0.01474 | **+0.39618** [C23] |
| H，允许不换的原生事后最佳改善 | 可换 | 80.40805 | 67.87270 | 78.01100 | **75.43058** [C23] |
| D，CG(F0) 误差减 S 误差 | 全窗 | +0.60114 | −0.09646 | +0.56518 | **+0.35662** [C23] |

单位为毫米。全窗 4,817 窗、243 段录制、243 个车日。可换 3,292 窗、236 段录制、236 个车日。全精度先汇总再相除，**G/H = 0.52523% < 30%**，H 为正，D 严格为正，故本格符合。触发只判一次，三颗分列不投票。G、H 和比值只作点值。MTR 若触发而 D 不为正，按登记写该规律不成立。未触发不能作反向预测。[C09][C20][C23][N02]

**两个容易判反的地方。** 全窗 G 为 −0.13114 mm，可换窗 G 为 +0.39618 mm。不可换时 S、N6 和两条 CG 回到 C-med，校准本身仍可改变原生误差。另一个区别在 07，虽然不可换窗 D 都为零，限可换窗的 D 为 +0.13449 mm，全窗却为 −0.09646 mm。每段录制按可换窗重算均值与沿用全窗权重再补零不同。不能用窗数乘除替代分组。[C11][C16][C20][C23]

**如何理解命中。** 在同一支持上，S 相对原生的改善减 G 就是 S 对 CG 的差。CG 同时进入前提和结论，CG 表现越弱越容易让二者同时成立。本次支持还不同，不能直接套同一批窗的减法。此点远离 30% 边界，很多更低的门槛也会触发。预测符合不验证阈值、因果机制或总体优势。不能据此回调门槛。[C09][C23][N02]

## 2　强对照如何改变读法

全体合格窗，正值表示前者误差更低。两栏依次是按城市分层的车日重抽和按车辆标识与日期的双向聚类，均为原评分给出的名义 98.75% 描述带，不是同时区间。Δ_WF 约 2.488 mm，仅在原计划指定行作对照。没有重抽或重拟合。[C08][C14][C23][C30][C32][C33][C36]

| 比较 | 点值 mm | 车日带 | 双向聚类带 | 读法 |
|---|---:|---:|---:|---|
| N6 − C-med | +0.453 | [−0.300, 1.206] | [−0.179, 1.085] | 原主终点，未分出 [C23] |
| S − N6 | +0.644 | [0.106, 1.182] | [0.061, 1.227] | 关键次要，两带高于零 [C23] |
| S − C-med | +1.097 | [0.325, 1.869] | [0.054, 2.140] | 描述，两带高于零 [C23] |
| S − A-S | +1.070 | [0.230, 1.910] | [0.268, 1.873] | 固定 S 的门，对均匀动作有增益 [C23] |
| S − W-S，系统内同名额 | +0.434 | [−0.058, 0.926] | [−0.112, 0.980] | 未分出 [C23] |
| S − W-S，录制内同名额 | +0.375 | [−0.084, 0.834] | [−0.274, 1.024] | 未分出 [C23] |
| S − CG(F0) | +0.357 | [−0.176, 0.889] | [−0.324, 1.038] | 论文主对照，未分出 [C23] |
| S − CG_S | +3.259 | [2.427, 4.091] | [1.985, 4.532] | 同参诊断，两带高于零 [C23] |

原主终点、关键次要与 S − C-med 两带上端均低于 Δ_WF。两条 CG 比较是在该格构建开始后、评分之前补定的描述项。A-S 在 S 出手时对全部合法单换的损失求算术平均，其余窗回到 C-med。W-S 保持出手名额，按预测难度另选窗。它们都不同于借用供窗菜单。[C08][C14][C15][C23][C33][C36]

- **哪一步有证据。** A-S 相对 C-med 仅 +0.026 mm，这是两行点差相减。固定门后，S 比 A-S 多得 +1.070 mm。收益不能完全归给挑中了出手窗。两种 W-S 都未分出，不能倒过来说出手时机无用。挑得优于均匀也不证明菜单含有先验之外的新信息。[C08][C14][C23][C25][N02]
- **为什么主对照要独立选参。** 同一批窗，CG(F0) 相对 C-med 为 +0.740 mm，CG_S 为 −2.162 mm。前者比后者高 +2.902 mm，恰好等于两行 S 点差的差。S 的设定照搬给修正臂，会放大本批点值中的领先幅度。这里只比较点值，没有给两个对照之间另算区间。两种选择规则连同门和步长一起变化，不能只归因于其中一项。[C23][C33][N02]
- **回到原生预测。** 全窗 C-med 相对原生为 −0.871 mm，S 相对 C-med 为 +1.097 mm，两项合计 S 相对原生仅 +0.225 mm。N6 相对原生为 −0.419 mm。等式按未舍入数核。仅用相对校准的数会高估相对原生的实际改善。这些总收益只有点值，不能据此判定总体方向。[C08][C23][N02]

## 3　离事后最优还差什么

**审计一需把两种上界分开。** 三成预测用可换窗的原生 H。以下用全体合格窗、校准起点 C 及每个原生替换位移叠加到 C 上的菜单，允许不动。设 A 为 S 真实出手，M 为开门后必须替换时事后最好的改善，允许为负。W1 为 S 相对 C 的实际改善。下表三项差额均对全窗计权，组外为零。[C01][C04][C11][C15][C24][C25]

| 量 | mm 或占比 | 车日带 | 双向聚类带 |
|---|---:|---:|---:|
| 校准菜单事后改善 E[H_C] | 54.138 | [49.919, 58.356] | [36.144, 72.131] [C24][C25] |
| S 相对 C 的实际改善 W1 | 1.097 | [0.325, 1.869] | [0.054, 2.140] [C23][C24][C25] |
| W1 / E[H_C] | **2.03%** | [0.61%, 3.45%] | [0.14%, 3.92%] [C24][C25] |
| S 没出手的窗贡献的机会 | 24.100 | [22.100, 26.099] | [15.999, 32.200] [C24][C25] |
| S 出手的窗贡献的机会 | 30.038 | [27.023, 33.052] | [20.040, 40.035] [C24][C25] |

事后差额 **53.040750 mm** 可精确记成以下三项，分项列点值。它们是 12 月 22 日指定的补充分析，分解本身没有新提统计检验。[C01][C04][C15][C24][C25]

| 哪一部分 | 计算 | mm | 能解释到哪一步 |
|---|---|---:|---|
| 关门窗 | E[(1−A)H_C] | 24.099817 | 这些窗知道答案后有空间，开门是否有用未知 [C24][C25] |
| 开门后不得不换的代价 | E[AH_C] − E[AM] | 0.000227 | 即便每次都选到最佳替换，仅因不能放弃所损失的均值很小。不能据此断言选中的动作很少有害 [C24][C25] |
| 同窗实际选择落后事后最佳替换 | E[AM] − W1 | 28.940706 | 含预知未来的优势。不能把这笔金额当作训练可以追回的收益 [C24][C25] |

**为什么不能把最后一项都归于选择器太弱。** 保留每窗校准误差尺度与菜单，沿用原来每窗 20 个异车日供体的原生误差方向，重新对伪目标择优。两侧均覆盖 4,817 窗、243 个车日。伪目标事后改善为 38.930 mm，相对真实机会为 71.91%，车日带 [69.84%, 73.98%]，双向聚类带 [69.03%, 74.79%]。真实减供体为 15.207 mm，两带分别 [13.249, 17.165] 与 [10.008, 20.406] mm。匹配方向仍可能保留结构，不能说有这么大比例是纯随机造成的。[C01][C04][C17][C25][N02]

更贴近同窗选择的核对是固定 S 的原门，强制择优的 E[AM] 由 30.037 mm 变为 E[AM′] 的 21.412 mm，保留 71.28%，只列点值。即使换走真实方向，事后赢家仍可大幅获益。没有在这组伪目标上算 S 实选动作的收益，不能据此给 28.941 mm 拆出哪部分一定不可学。[C03][C06][C17][C24][C25]

**对 §4.5 的作用。** 对距离误差，给定可用信息后，一步改善受动作在条件平均误差方向上的投影限制。每个未来各挑最优与只凭决策信息选一个动作是两个问题。这里量到前者、两个实际策略及供体重选的结果，没有量到条件最优策略值。三成命中和 2.03% 均不能推出“误差方向不可预测”。整族直接修正的最优值、可模仿性和瞄准界仍要靠已签机制读取。[C07][C09][C15][C23][C25][N02]

## 4　怎么改论文

**主线应保留三项审计。** 审计一对齐输出起点，检验事后择优对匹配供体的敏感性。审计二比较同一残差先验下的不同用法，让直接修正能自行选参。审计三分别问“有没有挑对动作”和“相对强对照还剩多少”。在这个留出格上，前一个问题已有正向证据，后一个仍未分出。把它们混成“对象选择有效”会把参照和结论一起写丢。[C07][C08][C23][C24][C25][C33][N03]

**同窗再核。** S 对 N6 在共同出手窗的全窗贡献 D_I 为 +0.356530 mm，车日带 [0.0132, 0.6999]，双向聚类带 [−0.0027, 0.7158]。后一条含零，按原共同出手规则不作方向判断。它数值上很接近全窗 S 对 CG(F0) 的 +0.356624 mm，对手与支持都不同。这一行不回答共同出手时 S 是否胜过 CG。[C02][C05][C23][C24][C30]

**五模型与两个数据集。** WOMD 上，Wayformer 全窗 S − CG(F0) 为 +0.983 [0.391, 1.577] mm，S − N6 为 +1.445 [0.828, 2.086] mm。nuPlan 留出两行仍为正点值，只有 N6 对比两带都在零以上。跨域重复的是对 N6 的方向证据。没有检验两个数据集的差值之差，不能写成优势显著衰减。NDPNet 和 MTR 的 WOMD 也出现了 N6 与 CG 结论不同的情形。AutoBot 的 WOMD 两行未分出，nuPlan 留出缺 CG。DenseTNT 保留其 K6 例外，不据此凑跨域重复。相同录制上的多模型也不能增加独立样本数。[C07][C23][C32][C33][N03]

### 拟入论文的英文段落

> On the held-out nuPlan recordings, the Wayformer selector realized 2.03% of the hindsight gain available from the same calibrated starting point. Reselecting swaps in hindsight after substituting matched error directions from other vehicle-days preserved 71.91% of that opportunity. With the selector’s intervention windows held fixed, its choices improved on uniform sampling by 1.070 mm. Its advantage over an independently tuned direct correction was 0.357 mm, with both descriptive intervals spanning zero. These comparisons distinguish the ability to rank swaps from the incremental value of changing the input set. [C01][C08][C23][C24][C25]

以上供正文讨论。正文主表保留原主终点及关键次要终点，两条带并列。三成预测逐格进探索性附录，共同出手与同参对照附后。不能以校准菜单或三成预测代替主比较。[C01][C07][C08][C09][C23][C24][C25][C32][C33][N03]

### 下一步优先级

1. **Wayformer 到此可以收口。** 无需再读留出真值。真正缺的是另一模型的检验和同信息对照，不是本格的 G 或 H。重复读同一份标签也不能提高本批结果的独立性。[C09][C20][C23][C31][N03]
2. **MTR 原样检验。** 用正式账原生首选误差、全部合法替换行、CG(F0) 与 S 的误差及录制和车日分组。r2 已设计保存对应列，须与正式账动作序配合。S 关闭时 s_menu 可以为空，不能用它筛选可替换窗。证书账只查实现敏感性。第五节两条多未来臂依原签页办理，准备不及须记未做，不能替代 CG 或拖延主线。[C09][C33][C34][C35][C42]
3. **机制读取按已签设计。** 先看廉价修正与重新组合能否重现 S 的行为，再看同规则换菜单和学生替换。若某格 S 比均匀好却未超过强直接修正，就把这两件事实并列。如果重调后的直接修正仍追不上，再报告其范围、下界和读数。学生替代有损失仍不直接证明先验之外的信息。无需为这格新开实验。[C07][C23][C33][N03]

## 复算记录

- 文件限本机原账户。原程序与读前预测分别见[正式启动器](../../cl1331_wf_nuplan_142/primary_29a/score_31h/release_31h/launch241.py)和[登记第 18 至 23 行](../../cl1331_wf_nuplan_142/primary_29a/score_31h/release_31h/REGISTRATION_NUPLAN_CG30_20261231.md)。本件只保留原评分汇总及聚合复算，结果不进入普通日志、仓库或其他会话。[C09][C12][C18][C26][C31][N01]
- [原生菜单与主对手复算](wf_cg30_aggregate_0101.req)读取两组误差、既有主表、留存回执及封存分组。既有四项的三颗及合并点逐一核对。与上次表另核 16 个点及合并带 16 个端点，最大偏差低于 10⁻⁹ mm。已存结果见[第 16 次私域回读](ssh_log/0016_10.4.42.241/stdout.txt)。[C10][C11][C13][C14][C16][C19][C20][C23][C27][C30][N02]
- [校准与共同出手汇总](ssh_log/0018_10.4.42.241/stdout.txt)及[独立核算](ssh_log/0019_10.4.42.241/stdout.txt)仅用既有评分与封存分组。重算 H_C、W1、三个分项与 S 对 A-S 的三颗及合并值，加总及比例共核 32 项。点值最大残差小于 10⁻⁹。供体、共同出手与区间沿用原输出，不重抽，不生成新的伪目标。原始标签、封存标签副本、预测和训练材料未打开。[C01][C02][C03][C15][C17][C21][C22][C24][C25][C28][C29]
- 计算使用原私域 Python 3.10.22、NumPy 2.2.6。三份只读计算由同目录 SSH 包装器按附件原样交入。制图使用本机 Python 3.9.13、Matplotlib 3.9.4、NumPy 2.0.2。图表舍入不参与判定。查询初次未展开远端文件名，逐件列明后核实，未重开评分。[C20][C21][C22][C23][C26][C27][C28][C29][C37][N01]

```claims
C01 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C02 | sha | T5\cl_mainline_operations_20261222\WF7B_JOINT_SCOPE_20261222_r3.md | cad1b8dc8b11f4f572ae22c510b63c23d4ced43f4f868c371a479abe51513464
C03 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 873548c3064853986f7ad090ef6ecaa755053e2717e31693e1f36aff376e002a
C04 | sha | T5\cl_mainline_operations_20261222\WF7B_CAL_RECEIPT_20261222_r2.md | ca86e351191a5934f1811636e92c48adc4ac1971f33158dfc5388265873d441b
C05 | sha | T5\cl_mainline_operations_20261222\WF7B_PREINPUT_RECEIPT_20261222_r2.md | 692c186c9da78cc1e76e255ae3673f9ba2d349c50f29770ba6e3024e22d93a48
C06 | sha | T5\cl_mainline_operations_20261222\WF7B_FINAL_RECEIPT_20261222.md | a958b0ad6c97a85c18504ca528068c3ded1fa877a2ffe7ed9d61a9231df8df33
C07 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C09 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\REGISTRATION_NUPLAN_CG30_20261231.md | a7730a1d830e91bdcb62ddfeea3a757148ee47251c1ead6299c09cf03acad8de
C10 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\retain_r2.py | e8a5d8579900649a059c847a32b35d6cb93682d0ed9b454dcedc249ff0046d50
C11 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\six_r2.py | 55c90a77fc40c3920b670b7c9a49da847bd6126cd75862193c4e50bad3695eb2
C12 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\launch241.py | e1c9d72c471c150ea7c45b812e65be5b56511f6b79b9355a7963d6731f827c64
C13 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\fullpass.py | 51b5e438be088d9c66462910bc5e67668baab7df618beb529370eceb96524930
C14 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\postlabel_analysis.py | 4a79d9cb9ebe474508bd9b13113bbf4d137db841f17c59b6f6395e1cce6309c2
C15 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\cal2.py | 256f509c1967742ffed7526c421146b25d7321b9e65ade997c888b3e839749c1
C16 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\strata.py | dc4f2a5856365b10cac0a0cced846f6d879905c2d81b8dfbc36edbb3bf9035a2
C17 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\wire.py | 506d88a672db71d191d48c0d3597c4294b7064b4fee85eb958f0fe3ad272a22c
C18 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\WAYFORMER_NUPLAN_STAGED_20261231.sha256 | d8e35adc0c911fca4eae0aa1f27df48061de8457536338a1a02cd467b590d5bf
C19 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\inpass.py | de4ac471220c13b910f17b1290ea96c2709f9be1188131a184289676a16fd5ae
C20 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\wf_cg30_aggregate_0101.req | 4034b038da6a9661aa33618555a751c12df2f2aa8132b018d865e511da2e2d76
C21 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\wf_registered_mechanism_0101.req | 8e8e0f1e55f56a656faecb9bbc1a0e877373e2ce1d1ac1cae6d06ccb20d40062
C22 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\wf_calibration_check_0101.req | ef34abe167c1b50c193ea0643b6216eb87ad70853f9d5d559286d262ff347108
C23 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0016_10.4.42.241\stdout.txt | 16b2f00eb7d6065d5336187bb9d13becf9c6e7689a380175a9fd1fa46a74265c
C24 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0018_10.4.42.241\stdout.txt | 89f19aeb94a3680c6c97c13d9f060a9f0adea0fd8ff11fde8c4214eacf3411e2
C25 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0019_10.4.42.241\stdout.txt | 764c8bc3b692c71fc9a70216c031b28ea2ddced5751075ace144c318f125b134
C26 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0015_10.4.42.241\stdout.txt | adb330e851a0851add5b9351cf07aca914e3ec9834be2493cc6a12b1dbfb1052
C27 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0016_10.4.42.241\meta.json | c16a006329a57544b63b45a26e9292511245cb6ef9a432e14fbc238e734a3834
C28 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0018_10.4.42.241\meta.json | 7c320754b14cfb2e68d9c7b6b8e2479b5e23af114262dcc05dfad2d3c2077488
C29 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0019_10.4.42.241\meta.json | 457b9f0c023f4517153eb1d065694b8dce9f829863f950591229f183fd08b25b
C30 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\coordinator_takeover\ssh_log\0003_10.4.42.241\stdout.txt | 51cdf4d3f0aafeed2c6c875b7ed9b3e9fa7cc3ab4183c7a4c6afe3200531ea4c
C31 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\APPROVAL_WF_NUPLAN_HELDOUT_JOIN_20261231.md | 427192c995656a1638d75d737c36f3dc9a80c205e25669c3da4258e1a7b721f8
C32 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C33 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_mtr.py | a25d0f06ce256ef23069ec752168ee5f766b553e2796f1e9e554522fe799750f
C35 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C36 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\HANDOVER_20270101_PRIVATE.md | cb4dc0f9c14f4316434cede0c0acbed68ed6371e780ac74ef57f5d0aa9f2fe75
C37 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\plot_WF_0101.py | 97b4c7320f56cb2f3a940ac5b865f5f8ea0eb521d512a6a04a9c25c68fd6f277
C38 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\WF_CG30_0101.pdf | b4a82f456c5fcdb732e60e934330f13fffaec3cfd175a5cfd67a28c2f6ae54ff
C39 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\WF_CG30_0101.png | aa2f5b54763b2c78a201457481a32e5518be16277071eb11a4b0323f9e9c50b7
C40 | line | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\launch241.py | 458 | contains "prior.pickle"
C41 | line | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\retain_r2.py | 14 | contains "action_ade_mm"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_mtr.py | 573 | contains "scalars=scalars"
N01 | nocode | 私有分析和交付边界沿用本人当轮请求。使用 research-core 和 research-analysis，版本与交接报告一致。第 13 笔查询的文件名未展开，第 14 笔已逐一确认，无真值访问。
N02 | nocode | 本轮独立重算及对照。原 4 项三颗和合并点、合并的两种带各 2 个端点对照首份取表。展示位数不决定方向。台账 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU 的 1523154 段区分原生菜单与校准机会。
N03 | nocode | 主线总表（二）的论文讨论稿。建议没有修改原计划，跨数据集没有做差中差检验，不将异日替换方向下的事后比例当作实际选中动作的收益。
```
