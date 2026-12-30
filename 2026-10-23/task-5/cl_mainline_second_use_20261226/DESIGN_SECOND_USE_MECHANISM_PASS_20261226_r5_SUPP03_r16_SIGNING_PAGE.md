# 补充 03 第十六版签字附页：两处定义，三处说法

Tier 3 - 写不清，读完真值以后会说不清对手到底是谁；恢复途径：放行之前都能改，本件不批读取 [N01].
Action: none
写于 2026-12-28 10:17，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。与第十六版 [C01] 一起签、一起用；两件说法不同的地方，以这一页为准 [N01]。两处定义是 Codex 提的 [C02]；“按十进制算”那一句和两格的核对，是我加的 [N01]。不加要量的东西，不多读真值，不含 DenseTNT 与 MTR 的数 [N01]。

## 一　对手手里 p_S 的两轴

换掉第十六版第三节里“有一种情形可以少放一轴”那一条，管到第四节的“下界凭什么严格”、“第二条路”与性质 24、33 [N02]。

**先把对手定义好，再求解。** 逐颗、逐速度组、逐出手状态分块，逐轴判。下面三条都成立，这一轴就当作对手已有那一列的倍数，不另列 [N02]：

1. 这一块里出现的每一折，S 与 CG 选中的岭强度相同。程序里这时两边乘的是同一份先验场 [C03][C04]。
2. 这几折里，S 的尺度比 CG 的尺度，都是同一个数。**比值按网格写下的十进制数算**（0.1、0.2、0.3、0.5、0.7、1.0、1.5、2.0 [C05]），用整数交叉相乘，不用存成的双精度数 [N02]。
3. 出过手的块另加一条：CG 没出手的窗上，这一轴的先验处处为零，或者这一块没有这样的窗 [N02]。

- 缺一条，就把 S 打分用的那一份原样放进去，不合并 [N02]。
- 求解之前判完定死，记下凭哪几个数判的；不许看求解结果改选 [N02]。
- S 自己的打分、挑选、过门、位移，一位不动 [N02]。
- 第十六版写“送进来的数就当精确的二进制数”，指的是照这一条定义好以后送进来的列。性质 33 的“核它等于 S 打分用的那一份”，对实际放进去的轴要求逐位相同；没有另列的轴，核上面三条 [N02]。

**为什么要写明十进制。** 0.1 比 0.5、0.3 比 1.5，写在纸上都是五分之一，存成双精度数却不相等 [C06]。这时若两列都留，它们差的那点尾数带着折的记号，等于替对手放开了一部分按折配的权重：造数里对手多赚 1.19 毫米，窗加到 3,200 个也不缩小 [C07]。两折的比值在存数里也相等时没有这回事，3,200 个窗里两列都留平均多赚 0.001 毫米 [C08]。

**现在知道的。** AutoBot 三颗，五折的比值各有 3、2、4 种 [C09]，所以两轴都会实际放进去，不合并 [N02]。另外三格没有存选中的参数 [C10]，重算时才知道 [N05]。

## 二　没有供窗的窗

管到第十六版第三节“剩下”、“同菜单则零”、“没有供窗的窗”三条与性质 33、34、35 [N02]。

- **整截的 W₂ − V 与“只换菜单”是两个数。** 拿来卡“剩下”的是整截的：没有供窗的窗上，借来的那一项取零，直接修正那一截照留。W₁ − V 与己行也用整截 [N02]。“只换菜单”只算有供窗的窗，不拿来卡 [N02]。
- **同菜单则零：** 一截窗里每个窗都有供窗时，才要求“剩下”不大于零 [N02]。用例里有缺供窗的窗时：有供窗处核动作逐位相同，没有供窗处核借来的不动，整截只核不高于整截的 W₂ − V [N02]。
- **性质 35：** 己行 = 权重 + 规则 + 只换菜单 + 没有供窗那些窗的一笔；反过来那条路同样加这一笔 [N02]。
- 原样本、每一抽、两截窗，各核一遍 [N02]。
- **读法加一句：** 哪一格真有没有供窗的窗，“剩下”那两行的句子后面接“没有供窗的窗，借来的几样只能不动” [N02]。

**现在知道的。** NDPNet 的可替换窗 3,247 个，全有供窗 [C11]。AutoBot 也全有：供窗那条臂五折训练窗里有分数的，依次是 3,994、3,916、4,015、3,987、3,976 [C12][C13][C14][C15][C16]，加起来是可替换窗 4,972 [C17] 的四倍，一个不缺 [N02]。另外两格没有直接核到；挑供窗只看速度、日序与窗号 [C18]，推断也全有 [N05]。所以这一条多半用不上，写下来是免得核对程序误停 [N02]。

## 三　第十六版里三处说法，不影响怎么算

- 第四节“第二条路”末一条：111.27 毫米是把那两列并成一列以后的最好误差；两列原样都留，最好是 111.21 [C19]。53.02 松得多，几乎都松在证法上，不在定义上 [N02]。
- 第四节三之三，“没有两个窗重样，就证明不能”改成“总体里先验很少重样、又不加限制，守规矩的检验分辨力就有限”。手里这批窗没有重样，推不出总体 [N02]。
- 同节的 5.83 毫米是每窗重抽 800 次算的，偏大一点。换两组独立重抽从两头夹，是 5.65 到 5.76 毫米 [C20]。F − V 是 3.06，结论不变 [N02]。

签了以后，第十六版与这一页都不再加项。程序写错，或有人算出判错的例子，才再动 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 现行版，与本页一起签 [N01]
SUPERSEDED-OK REVIEW_R16_20261228.md 现行件 [N01]

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C02 | sha | T5\cl_mainline_private_20261226\r16_review_1228_01\REVIEW_R16_20261228.md | a75a68edb422ad6e56ca592d7abf08b2792c9420856135949f669a4ef1442a53
C03 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 227 | contains "BASEB[chG['alpha']][a][te], chG['lam']"
C04 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 244 | contains "BASEB[alpha][a][k] for a, alpha in AB"
C05 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | 19 | contains "LAM_GATED_B = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0)"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 1 | contains "8 of them have two ratios as stored doubles, such as 0.1/0.5 and 0.3/1.5"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 11 | contains "3200 windows, 10 sets: keeping both stored columns wins 1.192 mm on average"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 8 | contains "3200 windows, 20 sets: difference 0.0011 mm on average"
C09 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 94 | contains "逐颗的尺度比却分别有 3、2、4 种"
C10 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 44 | contains "其余三格“没存”"
C11 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 252 | contains "I4B_MENU NDPNet replaceable=3247 with_donor=3247 without_donor=0"
C12 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 140 | contains "F0 S_size=3994"
C13 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 145 | contains "F0 S_size=3916"
C14 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 150 | contains "F0 S_size=4015"
C15 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 155 | contains "F0 S_size=3987"
C16 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 160 | contains "F0 S_size=3976"
C17 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 161 | contains "F0=4972 M1=2031"
C18 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | 243 | contains "def first_donor(tier, day, v0, window_ids, repl)"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 3 | contains "both stored columns, between 111.2149 and 111.2149 mm"
C20 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 14 | contains "from 5.653 to 5.759 mm"
N01 | nocode | 本轮负责人来文、Codex 审阅稿与本会话的分工；签字建议，不批读取
N02 | nocode | 本文的定义、推导与读法
N05 | nocode | 没有直接核到、写明是推断的两处
```
