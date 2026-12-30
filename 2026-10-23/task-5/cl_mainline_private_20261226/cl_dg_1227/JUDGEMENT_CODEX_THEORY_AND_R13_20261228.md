# 判断件：两个问题，与 Codex 两份审阅稿、Fable 5.2 的答复

Tier 1 - 判错会把权重或规则学歪的差，或者只是会挑窗的差，写成“本窗候选更朝着未来”；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-28 00:23，主线总表（二）（Claude 对话）。对象：Codex 对第十三版的审阅 [C01]，与他零点以后的一份 [C02]；Fable 5.2 的答复 [C03]。不含 DenseTNT 与 MTR 首读的数 [N01]。

## 结论

第十三版不签，改成第十四版 [C04]。**三方在大方向上一致；每一家都有一处我改了主意，也各有一处我不同意** [N01]。

| 事 | 收谁的 | 我不同意的 |
|---|---|---|
| 借来的菜单怎么比 | 负责人的“原样给”；Codex 的“反过来也换一次” [C05] | Codex 说换现成的那一列位移就够 [C06]。不够，规则那一层照样漏 [N01] |
| 朝向怎么比 | Codex 的 A₀：不设门，对着同一份 p_G 各挑最近的一条 [C07]。比我原来的办法好 [N01] | 他说要另为供窗找赢家 [C08]。不用，换下标就有 [N01] |
| 翻面对照 | Codex 的恒等式，对 [C09] | 单把 S 翻面不能单独读，会误报 [N01] |
| 把 p_S 给对手 | Codex 说不作前提 [C10]，同意 [N01] | Fable 说“不可少” [C11] |

## 问题一：为什么不把本窗的权重原样给借来的菜单

**该给，连规则一起给，再反过来换一次；混着用够不够，看剩下** [N01]。

1. **权重底下还有一层规则。** S_donor 的尺度与门槛是自己重挑的。AutoBot 的 15 个（颗，外折）里，与 S 挑中同一套尺度加门槛的 0 对，尺度相同的 3 对，借来的更小的 12 对 [C12][N03]。
2. **手例，照真的挑选规则跑。** 没出手的窗上两份菜单逐窗相同，借来的臂却一次也不出手 [C13]。剩下：只给一种用法 +0.0923；扣 Codex 的缩放量，+0.0923；给了本窗的权重，还是 +0.0923；规则和权重都给，0 [C14]。
3. **造数，菜单在没出手的窗上完全相同。** 这一截不该算给菜单 [N02]：

| 做法 | 信息 0.2，100 批误报 | 信息 0.3，100 批误报 |
|---|---|---|
| Codex：换现成的位移列，两套权重来回都为正 [N02] | 15 | 55 |
| 第三步只给一种用法 [N02] | 3 | 18 |
| 同上，扣缩放量 [N02] | 0 | 2 |
| 换菜单，规则和权重一起，两套配方都为正 [N02] | 0 | 0 |
| 第三步三种用法都给 [N02] | 0 | 0 |

4. **不用多花钱。** 首读程序用同一叠先验给两份菜单都打了分，每一格的赢家都在，换下标就取到 [C15]。
5. **为什么两套配方都要报。** 本窗挪 1，借来的挪 2，目标 1：硬给借来的权重 1，差 1 毫米，全冤枉它 [C16]。照借来的配方再换一次，偏的是另一头 [N01]。

## 问题二：方向预测怎样排除只是出手窗不同

**不设门，直接比两张菜单** [N01]。Codex 原来的比值两头都会错，他自己的新稿也这样说 [C17]。

| 造的世界，100 批 | 原来的比值判正 | A₀ 判正 |
|---|---|---|
| 菜单只露出哪些窗该动，不露出往哪边动 | 100 [C18] | 2 [C19] |
| 菜单真的露出往哪边动，信息 0.3 | 5 [C20] | 100 [C21] |
| 菜单什么也没露出 | 0 [C22] | 3 [C23] |

- **我原来的办法**（两边路程不变，方向对调，对两个对手都要过）误报也低，信息 0.2 时判正 60 批，A₀ 是 95 批 [N02]。Codex 的四窗例还让它对着 S_donor 那一笔差 +0.15，撤掉门是 0 [C24]。所以降为记账 [N01]。
- **单把 S 翻面：** 菜单什么也没露出，100 批误报 15 批 [C23]。原因是候选平滑、先验逐帧带噪声；整条轨迹共用一个轴，40 批只剩 2 批 [N02]。所以要拿借来的一起翻 [N01]。
- **A₀ 不用重新打分：** 带门整段修正与 S 用同一张岭强度、尺度的网格 [C25]，p_G 那一格的赢家就是离它最近的候选 [N01]。
- **A₀ 的轴外那一半，接上“剩下”。** Codex 说他两个世界三条原臂的误差、投影、路程全同，剩下却一个 0.6、一个 0 [C26]。轴外那一半分得清：+0.19 [C27] 对 −0.15 [C28]。

## Fable 5.2 的几条

- **“必须把 p_S 给对手”：不加。** p_S 与 p_G 是同一个场，差岭强度与尺度。AutoBot 五条臂 15 对的岭强度全是 0.1，两份场同轴 [C29]。第五版已另报：S 出手的窗上直接走整段 p_S 会怎样 [C30]。两列近乎平行，一起放进去，下界多半证不出来 [N01]。
- **“A、Z 两截各要独立系数”：对，第十四版已写明** [C31][N01]。
- **“同速度、同门、同先验距离以后，S 减 T 应不大于零”“净收益约为瞄准的一半”：不成立。** Codex 的两个反例我各手算了一遍，都对：0.298 与 0.222，和 0.0099 [C32][C33][N01]。

## 第一份审阅，逐条

| 他说的 | 核对 | 怎么办 |
|---|---|---|
| 取小没过，也可能是借来的反过来赢了 [C34] | 对。我第十三版写“从此成立”，错 [C35] | 照他的改，分三种写 [N01] |
| 两笔同时为正的抽次是 96.95%，不能写成 97.5% [C36] | 对 [N01] | 另数同抽同时为正 [N01] |
| 第三步的下界可以给第二步用 [C37] | 对 [N01] | 照收 [N01] |
| 缩放量的不等式 [C38] | 我重推过，对 [N01] | 不用它扣，它按最坏的情形算，信息 0.2 时一批也过不了 [N02] |
| 叠加收益的量，第五版第 52 行已有，符号相反 [C39] | 对 [C40]；上下界随机核过，不越界 [C41] | 不加行 [N01] |
| MTR 值得作第五格 [C42] | 同意 [N01] | 请负责人定；单独放行，不拖四格 [N01] |

另一处措辞：对手手里“底加本窗的直接部分”，权重是跟着 S 一起学的，所以只能说“评价时不查本窗候选” [C43][N01]。

## 没有核到的

- 四格真实的 A₀、T° 与 S_donor 差多少；NDPNet、Wayformer 两格的岭强度是不是也都相同 [N04]。
- 两份菜单的候选数在各格差多少；本窗的候选若系统地更多，A₀ 会占便宜，第十四版要求一并报出 [N04]。
- Codex 与 Fable 的随机验算，我另写了核对，没有重跑他们的程序 [N04]。

封存判断补一份，摘要前缀 1e561649201e，路径不外传 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md 作出处用 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍是现行版 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 66ebc970e239b714882df910381ea64b14ab2f5e8e7d71a2541dd38269bf8ac1
C02 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | d6aa7bf7e4828a3a537aa754f6d1cd8e54e7d5dd6189c0f745c29525bce324a3
C03 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\CLAUDE_ANSWER.md | 508eec3c146b80e021122916aece8e025477a6c7b154e1543c6571f0e0df3703
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md | cd2d3c04c8f7997c6a75c987c56f45bbe5f7e233abe789ccfb7900744907e3e1
C05 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | 23 | contains "若能多算两个数，反向再算 L_TS"
C06 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | 25 | contains "只交换原执行列就能解开本轮提到的外层配重问题"
C07 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | 86 | contains "分别取第一条使 L(p_G−d) 最小的合法单换"
C08 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | 113 | contains "还要为供窗按同一 p_G 找赢家"
C09 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | 97 | contains "镜像不会改变任一候选的分数、排序、首个最大值或门槛决定"
C10 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | 121 | contains "故不将新列设为当前工作的前提"
C11 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\CLAUDE_ANSWER.md | 7 | contains "唯一不可少的增补"
C12 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 202 | contains "Sdonor：lam，门"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_change_check.txt | 3 | contains "the own menu is used in 5 of 5, the borrowed one in 0 of 5; by the own rule in 5 of 5"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_change_check.txt | 5 | contains "own weight given as well +0.0923, own rule and weight given as well +0.0000"
C15 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 129 | contains "sD, jD = score_menu(Yd, s0d, swd, pri, ch)"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_change_check.txt | 7 | contains "at its own weight 0.0, at the own weight 1.0"
C17 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | 6 | contains "即使五格全过，也不能单独支持"
C18 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds_direction.txt | 20 | contains "shows where, not which way; against the borrowed menu, rule picked again: advantage +0.112 100/0"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds_direction.txt | 22 | contains "shared prior, no gate -0.005 2/4"
C20 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds_direction.txt | 14 | contains "own .3; against the borrowed menu, rule picked again: advantage +0.014 5/0"
C21 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds_direction.txt | 16 | contains "shared prior, no gate +0.173 100/0"
C22 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds_direction.txt | 2 | contains "nothing of its own; against the borrowed menu, rule picked again: advantage +0.001 0/1"
C23 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds_direction.txt | 4 | contains "mirror own +0.127 15/0, mirror own over borrowed -0.014 3/2, mirror own over borrowed, own rule -0.014 2/4, shared prior, no gate +0.000 3/4"
C24 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_change_check.txt | 18 | contains "gate on the own cosine at own .5, borrowed .1: direction both ways +0.150; no gate +0.000"
C25 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 219 | contains "for lam in K5.LAM_GATED_B"
C26 | line | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 138 | contains "两例原臂逐窗误差、投影、移动量全部相同"
C27 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_change_check.txt | 16 | contains "world one (what no opponent wins back: 0.6)"
C28 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_change_check.txt | 17 | contains "world two (what no opponent wins back: 0.0)"
C29 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 200 | contains "岭强度 alpha 五条臂 15 对全是 0.1"
C30 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 45 | contains "就是 S 的打分自己的无限制最优当修正用会怎样"
C31 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\CLAUDE_ANSWER.md | 51 | contains "w 在 A、Z 各用一个非负系数"
C32 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | 125 | contains "S 仍胜 T 约 0.2981、胜 CG 约 0.2216"
C33 | line | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | 126 | contains "E D/E g 约 0.00990"
C34 | line | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 22 | contains "取小没过，两项却都分出了胜负"
C35 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md | 21 | contains "那句话就成立了"
C36 | line | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 20 | contains "1,939/2,000"
C37 | line | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 34 | contains "第二步可继承两者较大者"
C38 | line | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 58 | contains "R_{3,Z}-H_{"
C39 | line | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 160 | contains "第五版第 52 行存的是 −I"
C40 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 52 | contains "g(x_o + d*) − g(x_o) − g(d*)"
C41 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_change_check.txt | 22 | contains "what a swap loses once a correction is in place"
C42 | line | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 138 | contains "值得将 MTR 纳入同一套机制审计"
C43 | line | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 30 | contains "不查当前测试窗的候选，不等于训练也没有用过候选"
N01 | nocode | 本件的定级、收件与我的科学判断、推导
N02 | nocode | 造数出自 Claude Science：run_5s1n2v4q5grfmhnfm3ky9d5mea（三种用法，每个世界 100 批）、run_yptv7b501htdn1krm2jp7tq849（两套配方来回换列、换菜单）、run_97n872eg9dsa9rnv4cv2srjj4x（朝向）、run_k81s192r60y101k42ftvn6cg2f（单把 S 翻面为什么误报）
N03 | nocode | 数自表 I 第 204 到 218 行，脚本数
N04 | nocode | 没有核到的事
```
