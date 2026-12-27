# 设计页第五版补充 03 第八版：先扣对手的欠账，剩下的才算换对象的；拆半撤掉

Tier 3 - 随第二次读真值一起量，读完不能再加项；恢复途径：放行之前都能改，本件不批读取 [N01]。
Action: none
写于 2026-12-27 18:13，主线总表（二）（Claude 对话）。收件：Codex 主线总表核第三、四节；负责人点头后生效 [N01]。**接替补充 03 第七版，前七版都作废** [C01][N01]。不含 DenseTNT 与 MTR 的数 [N01]。补充 02 第九版已签，一字不动 [C02][N01]。

## 一　回答三个问题

1. “底加本窗”比“底”好的那几毫米，有多少只是底没调到最好？剩下的，直接修正看着答案重调也追不回吗？（记账表） [N02]
2. 菜单压到七个代表，事后上界保得住，S 的收益保不保得住？（表二，不变） [N02]
3. 各条策略的好处，来自瞄得准，还是走得省？（表一，去掉斜率） [N02]

“底”是补充 02 配好的三路直接修正，“底加本窗”再加进 S [C03][N02]。“必须是本窗的菜单吗”由补充 02 的己行回答 [C04][N02]。

## 二　比第七版改了什么

1. **拆半撤掉，所有斜率一起撤掉。** 第七版写明了什么情况才再改 [C05]，Codex 造出来了：四个模型版本逐行相同、新方向为零，拆半规则 300 批全判正 [C06]。我另走一条路重算，数相同 [C07]；换我自己的程序和抽号，80 批也全判正 [N03]。他的第二个例子里版本不同，训练窗再多，偏差也不消失 [C08][C09]。
   **病根是拿斜率当好处。** 谷底很平时，两类训练窗从 650 对 650 变成 651 对 649，权重就从 0 跑到 2.99，斜率从 0 变成 0.885；可这个对手离最好只差 0.028 毫米，整份加上去反而亏 0.084 毫米 [C10]。换一种算法去估斜率，还会有下一个例子 [N02]。
2. **改成记账，只看整份的好处：甲 = 最多可追回 + 追不回** [N02]。第四版就有这三个数 [C11]，Codex 两次建议保留 [C12][C13]；第六版删掉 [C14]，是我删错了 [N02]。这次补两处：
   - 对手多拿一列：“底加本窗”自己的直接修正那一截。少了它，S 一点不动也会有“追不回”（手例 +0.414） [C15]。Codex 指出过，那时没法把剩下的全归给 S [C16]；补上这一列就可以 [N02]。
   - 三路直接修正，权重正负都行。对手不会因为权重不许为负而吃亏 [N02]。
3. **追不回的下端换了算法：逐套赢过。** 理由在第四节 [N02]。
4. **按折对照留下，只报点值** [N02]。
5. 量变少：不用三折模型给打分窗补算位移；每抽从七套配权与让位，变成一套重调 [N02]。

第七版说过以后只改错。这次动了量，是因为它自己写明的反例出现了；换上的三个数是第四版就有的 [N02]。

## 三　量什么

范围、平均与配对带照第五版设计：四个已读的 WOMD 格，可替换窗，三颗在场景内平均，场景配对重抽 2,000 次 [N02]。

**记账表** [N02]
- B、V：补充 02 里“底”与“底加本窗”的误差，原样取用。甲 = B − V，点值与带照已签的做法 [C17][N02]。
- **重调的对手。** 每颗、每个速度组，在可替换窗上看着答案配一套权重，五折共用。手里五列，都是部署时执行的位移：三路直接修正（CG 两轴、N6），正负都行；底；“底加本窗”里直接修正那一截。后两列的权重不小于零 [N02]。它的误差记 B₁；底或那一截单用更准时，取更准的 [N02]。
- **最多可追回 = B − B₁。追不回 = B₁ − V。** 两项相加就是甲 [N02]。
- **追不回的下端。** 列一份对手名单：上面那一套；每次重抽，在抽到的窗上重调出来的一套（三颗、两个速度组合成一套），共 2,000 套；底；“底加本窗”里直接修正那一截。每一套都固定住，回到原来的窗上单独与 V 比，照甲的做法、同一批抽号出带 [N02]。取这些带里最低的下端，上端不报 [N02]。这些对手彼此相近，不当成独立的 [N02]。
- **按折再记一遍。** 三路直接修正按颗、按折、按速度组各配一套，正负都行，误差记 B₅。只报 B₅ − V 的点值 [N02]。
- 求解与报数用同一套平均 [N02]。

**表一　瞄准与代价** [N02]
- S、CG(F0)、C(F0)、N6、S_donor：瞄准量、代价、净收益、平均位移；S 减 CG 拆成瞄准量之差与代价之差 [N02]。
- 加一行：“底加本窗”里 S 那一截，对着重调的对手。瞄准量换成对手剩下的误差方向（性质 24 的可行方向），净收益就是追不回，代价是两者之差 [N02]。作描述 [N02]。

**表二　七个代表够不够** [N02]
- 全菜单 A 与“不动加七个代表” R 各报：校准菜单的事后上界 H、S 的收益；S 的先验、步长、门槛不动，在 R 里重选、重新过门 [N02]。
- 主读：L_S = S 少赚的毫米；Q = (H_R ÷ H_A) × S_A − S_R [N02]。比值在每次重抽里一起算；H_A 为零的抽次记“无定义”并报次数 [N02]。
- L_S 拆成两截：把原选择换成最近代表的收益变化，加上从最近代表到实际重选的变化 [N02]。
- 描述：选中的动作在代表里的比例、到最近代表的距离、关门的窗数 [N02]。

## 四　为什么站得住

**一，一条不等式：好处 ≤ 对手的欠账 + 换对象的瞄准量** [N02]。

u 是目标减原输出。K 是对手手里那几列能配出的全部位移，凸集。x* 是其中误差最小的一个，误差 B₁，每帧误差的单位方向 ẑ（误差为零的帧，取性质 24 的可行方向）。底在 K 里。V 的位移写成 x_V + d：x_V 是直接修正那一截，也在 K 里；d 是换对象那一截 [N02]。

B − V ≤ (B − B₁) + E⟨ẑ, d⟩ [N02]

- **证明两步。** 每帧长度不小于它在 ẑ 上的投影，所以 V ≥ E⟨ẑ, u − x_V − d⟩。x* 已经最好，往 K 里哪个位移挪都不赚，所以 E⟨ẑ, x_V − x*⟩ ≤ 0；而 E⟨ẑ, u − x*⟩ = B₁。合起来，V ≥ B₁ − E⟨ẑ, d⟩ [N02]。随机造 10,000 组，越界 0 组 [C18]。
- **K 里只有“不动”时欠账为零，就是冻结的 D ≤ g** [C19][N02]。原来管一次替换对“不动”，现在管任何一套加了替换的方案，对任何一族调过的直接修正 [N02]。
- **追不回大于零，瞄准量必大于零**：换对象的位移，指着最好的直接修正还剩下的那截误差 [N02]。好处没超过欠账时，什么都说明不了 [N02]。
- 对这批窗，它是算术，不是估计。谷底平不平、训练窗多不多、模型有几个版本，都不影响 [N02]。
- 两头都往小里说：对手看过答案；V 自己没调好的部分，也从 V 的账上扣 [N02]。
- **出处。** Codex 审第三版时已写出 E⟨z, v⟩ ≥ L − V [C20]，这一轮又写出按折的一串不等式 [C21]。我加的是把 v 拆成 x_V 与 d，欠账单列一项 [N02]。数学是凸优化的常规结果，不说新；这种用法算不算首次，写论文前先查新 [N02]。
- 论文可用的一句：On the same windows, what a swap adds to an output correction is at most the correction's own shortfall from its best re-tuning plus the projection of the swap displacement onto the residual that this re-tuning leaves; with no correction at all this is D ≤ g [N02].

**二，下端为什么要逐套赢过。** 要写“没有哪一套权重追得上”，就得对每一套都单独赢，统计里叫交并检验 [N02]。
- 只跟最好的那一套比不行：谷底很平时，它可能碰巧挨着 V，带就太窄。没有新方向的平谷底，300 批误判 18 批，名义 7.5 批；逐套赢过是 8 批 [N03]。
- 每抽重调以后把差直接取分位，也不出错，但对手看答案的便宜算了两遍。真好处 1.2 毫米的仿真格，200 批它只分出 24 批，逐套赢过分出 50 批 [N03]。

**三，为什么主读共用一套，不用按折各一套。** 部署到新窗上的规则，每颗每速度组只有一套权重；五折是为了打分干净 [N02]。按折各配一套，把看答案的自由度放大五倍。仿真格里对手真正的欠账是 0.20 毫米：共用一套追回 0.48，按折各一套追回 1.55，后者八成七是贴答案贴出来的 [N03]。

## 五　造数里的成绩 [N03]

| 世界 | 批数 | 甲过 | 其中追不回点值为正 | 其中按折点值为正 | 追不回下端大于零 |
|---|---|---|---|---|---|
| **没有新方向：** Codex 的平谷底 | 100 | 96 | 3 | 0 | 0 |
| 另一种平谷底 | 300 | 31 | 30 | 18 | 8 |
| S 是两路直接修正拼起来的 | 200 | 7 | 0 | 0 | 0 |
| S 是一路直接修正反号（底的权重不许为负，够不着） | 200 | 26 | 0 | 0 | 0 |
| 仿真格，S 没有本窗信息 | 200 | 2 | 0 | 0 | 0 |
| 照真实嵌套程序造的格，同上 | 100 | 2 | 0 | 0 | 0 |
| **有新方向：** 仿真格，好处平均 0.58 毫米 | 200 | 50 | 50 | 17 | 10 |
| 仿真格，1.18 毫米 | 200 | 135 | 134 | 61 | 50 |
| 仿真格，2.70 毫米 | 200 | 198 | 198 | 182 | 185 |
| 嵌套程序，1.02 毫米 | 100 | 71 | 68 | 51 | 32 |
| 嵌套程序，1.79 毫米 | 100 | 98 | 98 | 88 | 72 |
| 平谷底，1.43 毫米 | 100 | 100 | 99 | 69 | 87 |

- **第一行就是它的用处。** Codex 的世界里，甲过了 96 批，可没有什么是换对象换来的；记账表把它认了出来 [N03]。
- **点值只管这批窗。** 另一种平谷底里，甲过的 31 批，追不回的点值有 30 批为正，下端大于零的一共 8 批，名义 7.5 批 [N03]。所以推到新场景，一定要看下端 [N02]。
- **共用一套的老毛病试过了。** 直接修正与 S 的倍率逐折乱跳、S 没有本窗信息，400 批里甲一批没过，追不回点值为正的 1 批 [N03]。
- 欠账大致随误差同比例走，可以换算到真实格。仿真格误差 168 毫米：真正的欠账是误差的 0.12%，共用一套追回 0.28%，按折各一套追回 0.91% [N03]。
- 造数里每批的对手名单是 300 套（Codex 的平谷底 120 套），正式用 2,000 套，只会更严 [N03]。带把上游模型当成固定的，不含它们重训的起伏，与补充 02 相同 [N02]。

## 六　怎么读（写在结果之前，逐格读）

“甲过”指补充 02 甲行的带在零以上 [N02]。

| 看哪里 | 结果 | 论文能写 [N02] |
|---|---|---|
| 甲过，追不回的下端大于零 | — | 加入本窗替换再降 x 毫米。对手看着答案重调、五折共用一套权重，至多追回 y 毫米；剩下 z 毫米追不回。换到新场景，名单上的每一套仍然输。（再多给训练窗，对手也只是走到名单中间，推断同样追不上；这一句进讨论，不进结论） |
| 甲过，追不回的点值大于零，下端不大于零 | — | 同样的毫米数，限“在这批窗上”，并写出下端。**不写**新场景 |
| 甲过，追不回不大于零 | — | 照写甲。旁边写明：没有超出对手自己的欠账，分不开是换对象的功劳，还是对手没调好。**不写**“本窗没用” |
| 甲含零 | — | 三个数照报，不读 |
| 按折那一档 | 点值大于零 | 加一句：按颗、按折、按速度组各调一套，也追不上。限这批窗 |
| 按折那一档 | 其余 | 照报。共用那一档为正而它不为正时，句子里必须带“五折共用一套权重”：S 可能只是某一路直接修正换了折间的尺度（Codex 的五折例：+0.0545 对 −0.0014） [C22] |
| 最多可追回 | 任何值 | 照报，写明含看答案的便宜。**不写**“对手没配好 y 毫米” |
| 追不回为正 | — | **不写**“候选带来了先验之外的信息”：S 的位移也用了先验 |
| Q | 下端大于零，且 S_A 的带在零以上 | 压到七个代表，S 保住的份额低于事后上界；事后上界不能单独用来判菜单够不够 |
| Q | 含零 | 没有分出；手例进附录 |
| Q 为正 | — | **不写**“挑得更差”或“删掉了最有信息的对象” |
| L_S 接近零 | — | 照报数与带，**不写**“几乎不变” |

点值判正一律用可行下界（性质 24） [N02]。几格成立写几格，四格之外不外推；MTR 是否加入另定 [N01]。

## 七　性质

每条的合格例与该拒例都已跑过 [N03]。25 到 28 的手例、第四节的不等式和几格小规模的造数，随件的核算程序从头重出，纯 numpy [C29][N03]。

| # | 性质 | 护的是什么 | 该失败的例子 |
|---|---|---|---|
| 21 | 逐窗逐颗：H_A ≥ S 的收益，H_A ≥ H_R，H_A ≥ 0。两份菜单的上界都独立穷举，不看 S 开没开门 [N04] | 菜单完整，含不动 | 漏掉不动；先对三颗平均再取最大；关门的窗把 H_R 记零，Q 从 +7/80 变成 −1/16 [N03][N04] |
| 22 | 代表的编号与零模型程序相同；选中的动作在代表里时，重选后决策不变 [N04] | 代表、分数、门槛没有换 | 从位移最小的起选；在代表上重调门槛 [N03][N04] |
| 23 | 最近代表另写一段独立穷举，核编号与距离：三十帧平均距离，含不动，编号小的优先；两截各自核金额，总和作第二道 [N04] | 最近代表没有取错 | 漏掉“不动”：两截从 1、0 变成 −3、4 [N03][N04] |
| 24 | B₁ 与 B₅ 的上下界相差不超过 0.001 毫米，**下界要真的可行**：逐帧方向长度不超过一，与正负都行的列内积为零，与权重不小于零的列内积不大于零。做不到就记“数值没分清” [N04] | 真的解到最优 | 次优解；Codex 的两列近平行例，照旧核法差距是 4e-9，下界其实虚高 13.588 毫米 [C23]，照本条差距是 39.5，拒得掉 [N03][N04] |
| 25 | 记账手例。两折各一窗，目标 (2, 1)、(0, 1)，直接修正 (1, 0)；底的位移 (0, 0)、(2, 0)；底加本窗的直接修正都是 (1, 0)，S 那一截都是 (0, 0.5)。得甲 1.11803 = 0.82185 + 0.29618，瞄准量 0.35355 [C24][N04] | 三个数、正负与名单没有写反 | 底那一列也许为负：追不回变成 −0.11803，等于按折各配一套，答案从折间漏进来 [C25][N04] |
| 26 | 把 S 那一截设为零，追不回不大于零。手例：直接修正那一截 (2, 0)、(0, 0)，得 0 [C15][N04] | 剩下的只归换对象 | 对手少拿那一列，得 +0.41421 [C15][N04] |
| 27 | 重抽里重调出来的对手，固定住，回到原来的窗上比；名单上每一套都比，取最低的下端。手例抽到第一窗两次，回到两窗上差 0.50000 [C26][N04] | 便宜只算一遍；谷底很平时不会只挑挨着 V 的一套 | 留在抽到的窗上比，得 −0.11803；没有重调，得 0.29618 [C26][N04] |
| 28 | 逐块 B₁ 不大于 B，B₅ 不大于 B₁，容差 0.001 毫米 [N04] | 求解与报数同一个目标、同一套平均 | 三个窗误差 0、0、3，底不动得 1：按平方误差求解得 1.33333；第三窗算成三倍重得 1.99970 [C27][N04] |

长度平滑（ε = 0.001 毫米）只用在求解里，报数用原误差 [N02]。

## 八　它值不值

- **作用：** 审稿人一定会问：换对象的好处，是不是因为直接修正没调好？记账表用毫米数回答 [N02]。
- **会改什么：** 第三项审计能不能写“就算对手看着答案重调，也追不回”。D ≤ g 从管一次替换，做深到管一整族调过的对手，机制审计多一条能用的结论 [N02]。
- **花费：** 不多读真值，不训练，不占卡；不比补充 02 多要任何列，那几列存档里在不在，请执行方登记时第一步核 [N02]。每抽的重调按全尺寸造数量过，纯 numpy、一个核，约 16 分钟一格 [N03]；第七版估两到四小时 [N05]。
- **不做会丢什么：** 只留按折那一档，甲过的仿真格里它只答得出三分之一到九成 [N03]。读完就关，再补要第三次用真值 [N02]。
- **丢掉的：** 甲含零的格，本版答不出“方向在不在”。第七版想答，但答法站不住 [N02]。
- **若要砍：** 砍表二 [N02]。
- **什么情况才再改：** 有人在同一批窗上算出越过第四节那条不等式的例子，或程序写错。别的意见只改措辞 [N01]。

《D 与 g 做深》的六条改正照第一版第五节，仍有效 [C28][N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍是现行版 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md 早已作废，只作出处 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r4_THREE_TABLES.md 早已作废，只作出处 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md 早已作废，只作出处 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md 由本件接替 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 已签，现行版 [N01]
SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 冻结件，文件名保留候选字样 [N01]

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md | 97e2e39c26b6b80ad715c6141da6d88428b7831f2b3c529a5eb7096270a7cc16
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C03 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 41 | contains "带门整段修正（纵、横两轴）、N6"
C04 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 74 | contains "必须是本窗的菜单吗"
C05 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md | 142 | contains "新方向为零、而误判明显高于名义值"
C06 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\plateau.txt | 15 | contains "A 0.8799124 0.7049075 0.9791971 300 0"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 3 | contains "halving rule 0.877007, truth 0"
C08 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 84 | contains "即使每折数据无限"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 5 | contains "halving rule 0.907977 with endless windows, truth 0"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 4 | contains "weight 2.98655, slope 0.88521, that opponent is 0.02817 mm from the best; gain along the path 0.02112 at a tenth of the swap, -0.08359 at the whole swap"
C11 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r4_THREE_TABLES.md | 39 | contains "可挽回量 = B − R0⁺；强对照 = R0⁺ − V"
C12 | line | T5\cl_mainline_private_20261226\dg_r3_review_1227_01\STRONG_COMPARATOR_REVIEW_20261227.md | 26 | contains "建议同排甲、可挽回量、强对照"
C13 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 107 | contains "建议保留强对照的三数"
C14 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md | 20 | contains "跨折共用的“强对照”和“可挽回量”删去"
C15 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 12 | contains "left over 0.00000; must fail, that part not given to the opponent: 0.41421"
C16 | line | T5\cl_mainline_private_20261226\dg_r3_review_1227_01\STRONG_COMPARATOR_REVIEW_20261227.md | 104 | contains "无法把全部余量归给 S 那一列"
C17 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 52 | contains "带：权重固定"
C18 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 7 | contains "10000 combinations, broken 0 times"
C19 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 27 | contains "Identity and bound."
C20 | line | T5\cl_mainline_private_20261226\dg_r3_review_1227_01\STRONG_COMPARATOR_REVIEW_20261227.md | 100 | contains "E\langle z,v\rangle\ \ge\ L-V"
C21 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 95 | contains "R_F^L-V"
C22 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 15 | contains "left over against one common set 0.05445, against one set per fold -0.00137"
C23 | line | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\SIGNED_BANDS_REVIEW_20261227.md | 107 | contains "13.588 mm"
C24 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 10 | contains "gain 1.11803 = won back 0.82185 + left over 0.29618; aim of the swap at the best opponent 0.35355"
C25 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 11 | contains "left over -0.11803, the same as one weight per fold -0.11803"
C26 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 13 | contains "brought back to both windows: 0.50000; must fail, scored on the draw -0.11803, not re-tuned 0.29618"
C27 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 14 | contains "squared error 1.33333, third window counted three times 1.99970"
C28 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md | 66 | contains "做深》那一件的改正"
C29 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.py | 79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f
N01 | nocode | 本件的定级、收件、范围与接替关系
N02 | nocode | 要量的项、读法、推导与我的科学判断
N03 | nocode | Claude Science 运行，都是造数或手例，不是实测：run_ts9j6xjf8h28r05p0pvz5r0p6m（Codex 的两个例子，换路重算）、run_w5rfhy2f0ghsmt3hygjfnfcs0r（第五节的表）、run_f6fmq2ptbjhft610v76vjcpa9d（真正的欠账，1,200 份）、run_d44y49zabyb13sra4k792naa5q（占误差的比例，400 份）、run_dykj5vz97tme1a5qntt1bwmwph 与 run_n4yadddcer68azjx3481g1pa5p（三种下端的比较）、run_z0ggsjmjwrtqj2vhjh5b614t5k（倍率逐折乱跳）、run_5z7dmac2fg0wknd9rdyr49tvar（用时）、run_494kzsy8js4m95fx002sstrxz1（随件核算程序的全程，约五分钟）；21 到 24 的例子沿第五到第七版
N04 | nocode | 交给执行方的性质
N05 | nocode | 没有核到的事
```
