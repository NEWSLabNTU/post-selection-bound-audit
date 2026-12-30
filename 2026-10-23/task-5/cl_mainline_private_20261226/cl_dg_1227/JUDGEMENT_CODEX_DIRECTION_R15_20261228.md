# 判断件：近邻能不能救，与 Codex 对第十五版的审阅

Tier 1 - 判错会让对手少拿一根轴，把我们自己的漏给写成“本窗的替换还多降”；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-28 02:00，主线总表（二）（Claude 对话）。对象：Codex 对第十五版的审阅 [C01]。不含 DenseTNT 与 MTR 首读的数 [N01]。

## 结论

1. **第十五版不签，他说得对。** p_S 的删列规则会让对手少拿东西，是我写错 [N01]。
2. 改成第十六版：改他指出的三处、两处措辞，加我自己查出的一处、一条证明上的备用路，**以后不再加项** [C02][N01]。
3. 近邻不加，我同意，而且理由可以更硬：**就算每个窗都有 1,024 个先验一模一样的窗，也分不开** [N01]。

## 那个反例：对手少拿了一根轴

- **我错在哪：** 第十五版写的是：验算过不了，“那一块就不另加” [C03]，理由是五折倍率全同时 p_S 处处是 CG 的同一个倍数。CG 没出手、N6 出了手的窗上，CG 那两列是零，这句不成立 [N01]。同一件的下文里我自己就写了这处空，两句没有对上 [N01]。
- **他的三行例，重算一致：** 两轴一起删，对手的误差平白多 0.08333 毫米 [C04][C05]。
- **他的改法收下：** 对手始终定义成整族；逐列证得出“删不删都一样”才删；证不出就按 0 记，不拿删过的顶替 [C07]。
- **我补一条：凭参数判，不凭存下来的数判。** 他说按实际送入的列逐列证。可是同一份先验乘 1.5 与乘 0.7，存的时候各舍一次尾，末位对不上，严格相等几乎证不成 [N01]。而那几位尾数会被当成一列新动作：1,500 帧的造数里，最好是 111.27 毫米，照存下来的数只证到 53.02 [C23]。所以改成看岭强度、五折倍率、出手标记，成立时 p_S 就按那一列乘倍率算，证到 111.27 [C24][N01]。
- 用在他的例子上：横向那一轴处处是 CG 的一半，删；纵向不是，留；列不再相关，误差 0 [C06]。
- **这个例子有多要紧：** 它要两行的横向先验一丝不差是零，真实输出里多半碰不到 [N01]。规则还是得改，不能靠碰不到 [N01]。
- **我的造数原来测不到它：** N6 与 CG 用的是同一个门，没有“CG 关、N6 开”的窗 [N01]。这一版给 N6 自己的门，约两成的窗是这样，重跑，每个世界 60 批：照 AutoBot 08 的倍率，信息 0.2，没出手那一截判正 11 批变 9 批，全部窗 4 批变 3 批；信息 0.3，38 批与 44 批不变；没有信息的世界 0 批，没有误报 [N04]。

## 顺带查出我自己的一处漏：没解到底的抽次

- 性质 24 早写了“缺口超过 0.001 毫米就换起点重解”，我自己的造数程序却没做 [N01]。
- 补上以后，出过手的那一块有千分之四的抽次原来没解到底；点值看不出来，左端却最多低了 8.4 毫米，信息 0.3 的世界判正从 40 批变 44 批 [N04]。
- 左端就是主读。执行方若漏了这一步，会把本来站得住的结果读成“数值没分清” [N01]。第十六版在性质 24 加重写明；补充 02 的训练拟合一并核缺口，我抽查 180 道，没有一道超过 [N04]。

## 他后来又交的一份：奇异矩阵也能证下界

- 上面几节的判断写定以后，我才打开他 01:50 交的那份 [C25]；111.27 与 53.02 那组数，是看过以后补算的 [N01]。它要解决的正是“两轴都放，矩阵奇异怎么办” [N01]。
- **方法对，收作备用的路。** 我重推了一遍，另写一份只用分数的核算：300 道题，100 道的列线性相关，没有一次越界，最多低 1.4e-4 毫米 [C26]。
- **值得备着：** 某一列若只靠三个场景才与别的列分得开，2,000 抽里约有 99 抽一个也没抽到 [C27]；原来那条路在这些抽次按 0 记，左端就垮了 [N01]。
- **它管不了的一处：** 上面那种“同一份场乘两个倍数、各舍一次尾”。他的试跑里倍数取的是 0.5，存下来正好分毫不差，所以没碰到 [C28][N01]。两条要一起用 [N01]。
- 他也独自查到“少数抽次没解到底，会拖低左端” [C29]，和我查到的是同一件事 [N01]。

## 近邻：同意不加，理由更硬

- 他的三个反例我逐个手算，都对：先验只差一丝，方向可以全反；条件均值预测得分毫不差，方向仍差 1.6 [C10]；拿近邻当重样，会判反 [C11]。他也不建议加 [C12]。
- **一句话的证明：** 几个残差先平均再取长度，平均下来不会短过它们共同的条件平均 [N01]。所以任何凑对、分组、近邻的界，都不低于“知道条件平均”那条界；而那条界已经比好处大 [N01]。
- **数：** 照真规则造的世界，信息 0.3，4 批，F − V 3.06 毫米。每个窗配上先验一模一样的窗，2 个一组，界 21.18；1,024 个一组，还有 5.81 [C08]。他拿真近邻配，20 批 0 批分得开 [C09]，早就注定 [N01]。
- **卡住的是学生，不是窗与窗不够像** [N01]。学生若学得更准，那条界才会降；可学生已随补充 02 签定，不为这一问改 [N01]。
- 他的成对界还能收紧一点：共同的方向和变化的方向共用同一个长度，不能两头都拿满；随机算平均从 5.275 降到 4.552 [C21]。结论不变，不写进设计 [N01]。

## 其余各条

| 他说的 | 核对 | 怎么办 |
|---|---|---|
| ρ 每一边只保证不低于 ρ²；先验处处一样也能有 0.2 [C13] | 对，重算一致 [C14] | 写进读法 [N01] |
| 扣掉固定偏向的门槛，不加 [N01] | 式子重推过，对 [N01] | 同意不加 [N01] |
| 我的上端不是普遍有效的 97.5% 上界，两万批有 22% 盖不住 [C15] | 对，重算也是 22.0% [C16] | 写明是近似，只作说明，不拿去读真实数据 [N01] |
| “任何数据都定不了”过头 [C17] | 对 [N01] | 改成“不额外限制先验与未来的关系时” [N01] |
| 最贴近的文献是 Kim 等定理一 | 对：它不要求连续，只看条件变量重样的机会 [N03] | 加进来，排第一 [N01] |
| 拆账两边的窗不一致 [C18] | 对，两窗例一边是 0，一边是 0.5 [C19] | 三笔都只算有供窗的窗 [N01] |
| ρ 的平均次序、分母为零 [C20] | 对 [N01] | 照写；有一抽无定义就只报点值 [N01] |
| MTR 另行登记作第五格 [C22] | 同意 [N01] | 登记页另写 [N01] |

## 两处要留心的话

- **“本窗优于借来的”，不等于“本窗的匹配有价值”。** 供窗只按速度配，借来的菜单也可能是本来就不合身。他的审阅稿写的是“优于这份借法”，这个分寸对；转述时别放大 [N01]。
- **“几个模型答案不同”要直接比。** 一格的带过零、另一格不过，不等于两格真的不同，何况各格的窗不一样 [N01]。论文要写“模型之间分化”，得在共同的窗上、用同一批抽号，直接出两格之差的带 [N01]。
  - 作用：把“分化”从看着像变成算得出。会改什么：能不能写“模型之间不同”。花费：用已读的逐窗误差，不读新真值，半天以内是我的估计。不做会丢：审稿人一句“显著与不显著的差，本身未必显著”就能驳回 [N01]。

## 没有核到的

- 真实格里有没有“CG 关、N6 开”的窗、有多少，没有数过；Wayformer、NDPNet 逐折倍率是不是全同，也没有核到 [N02]。
- 他用 20 批造数算的近邻占比，我读了程序和逐批输出，没有重跑 [N02]。
- Kim 等定理一读到的是网页工具转述，证明没有逐条读 [N02]。

封存判断不变；其中“有一块没加 p_S”那一条，改读成“有一块少放了一轴，或按 0 记” [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md 作出处用 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | c4e58e731c311355de94380dedf2e1b73acedabbab75e2e88b121335d7c52853
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C03 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md | 54 | contains "那一块就不另加"
C04 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 90 | contains "两行误差和至少 0.25，三行均值至少 1/12 毫米"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\last_edition_check.txt | 2 | contains "both axes left out: least error 0.08333"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\last_edition_check.txt | 3 | contains "along left out, across kept: rank 4 of 4 columns, error 0.00000"
C07 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 94 | contains "按实际送入的列逐列证明删前删后"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\last_edition_check.txt | 5 | contains "average of 1, 2, 4, 8, 32, 128, 1024 twins: 28.78, 21.18, 15.66, 11.74, 7.79, 6.37, 5.81"
C09 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 59 | contains "上述 20 批没有一批改善大于 C"
C10 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 28 | contains "b 仍相差 1.6"
C11 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 56 | contains "真实方向变化却为 2"
C12 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 6 | contains "近邻不进本次读数"
C13 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 71 | contains "每边只能推出不低于"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\last_edition_check.txt | 10 | contains "needed share 0.20; share of the moves it explains 0.04"
C15 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 57 | contains "两万批有 4,399 批上端小于 0.02"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\last_edition_check.txt | 9 | contains "upper end below the true miss in 22.0%"
C17 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 98 | contains "改为“现有汇总与这些结构不保证严格区分"
C18 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 96 | contains "第二处是供窗掩码"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\last_edition_check.txt | 11 | contains "student split over all windows 0.50"
C20 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 98 | contains "不把三颗位移先平均"
C21 | line | T5\cl_mainline_private_20261226\cl_dg_1227\last_edition_check.txt | 7 | contains "mean of the two bounds 5.275, 4.552"
C22 | line | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | 112 | contains "建议 MTR 第五格按相同定义另行登记"
C23 | line | T5\cl_mainline_private_20261226\cl_dg_1227\feasible_direction_check.txt | 3 | contains "best error 111.2744 mm; bound with the second pair as stored 53.0194 mm"
C24 | line | T5\cl_mainline_private_20261226\cl_dg_1227\feasible_direction_check.txt | 3 | contains "1500 frames"
C25 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\FULL_PRIOR_CERTIFICATE_20261228_r2.md | 41b512404b5c916d588848012c07428cf7a1594804716f0447bd95a0767e3d5d
C26 | line | T5\cl_mainline_private_20261226\cl_dg_1227\feasible_direction_check.txt | 4 | contains "more than .001 mm between fit and bound after one start 0"
C27 | line | T5\cl_mainline_private_20261226\cl_dg_1227\feasible_direction_check.txt | 5 | contains "m=3: 99"
C28 | line | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\bench_fix.py | 30 | contains "ps=p*(.5 if regime==0"
C29 | line | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\FULL_PRIOR_CERTIFICATE_20261228_r2.md | 81 | contains "首轮合计 15 抽超出阈值"
N01 | nocode | 我的科学判断、推导与处置建议
N04 | nocode | Claude Science 运行，造数：run_tjcj8kxp56201ggayf506424rn、run_1817jy09m7zjj19fzhb3m9knd2、run_awb2vr5yhj1bh50e8x6yyqk9h4、run_100wpvbn8k87djakjdh73ba9c6、run_ak5nbkqwp19m3gp6g6ck964efc
N02 | nocode | 没有核到的事
N03 | nocode | 10.1214/22-AOS2233，arXiv 2112.11666，定理一；读到的是网页工具转述
```
