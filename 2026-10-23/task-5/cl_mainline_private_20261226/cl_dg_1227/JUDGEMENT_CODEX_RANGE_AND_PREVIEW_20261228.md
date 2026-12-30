# 判断件：范围表加一轴“周边对象数”；学生预看改到造的真值那一步

Tier 1 - 若错，范围表少一轴，或学生预看用了不合格的示范；都没有开跑，能改 [N01].
Action: none
写于 2026-12-28 12:28，主线总表（二）（Claude 对话）。对象：Codex 的范围与学生意见 [C01]。不含真值，不含 DenseTNT 与 MTR 的数 [N01]。

## 结论

1. **甲照做，加一轴：周边对象数。** Codex 算出两格可替换窗的低速占比不同，数对 [C02][C03]。原因要改写：不是换了预测器，是输入位数不同，一格 14 位，一格 31 位 [N01]。
2. **乙的原方案我收回。** Codex 的两条反对都成立。改到本来就要做的一步里看：各格自己的账本、造的真值、跑通全链 [C04]。不另开一趟 [N01]。
3. **AutoBot 其余七层的正负相抵不全是噪声**，粗算 p 约 0.004 [C05]；NDPNet 看不出 [C06]。论文那句可以比 Codex 写得实，也要写明只有一格 [N01]。

## 一　越挤的场景，车越慢

两格菜单的大小露出了位数：AutoBot 的替换数是 14 的倍数，NDPNet 是 31 的倍数 [C07][C08]。AutoBot 多出来的 1,725 个可替换窗，正好就是它替换数最小的那一档，14 到 238 条，也就是位外 1 到 17 个对象 [C07][C09]。所以两批窗是套着的，按周边对象数能把 5,858 个窗切成三段 [N01]：

| 周边对象数 | 窗数 | 低于每秒半米的占比 | 谁能替换 |
|---|---|---|---|
| 不超过 14 | 886 | 14.7% 到 23.9% [C10] | 都不能 |
| 15 到 31 | 1,725 | 26.8% 到 35.6% [C11] | AutoBot |
| 超过 31 | 3,247 | 37.5% 到 39.7% [C12] | 两格都能 |

- 三段的范围互不重叠，是由计数推出的界，不是统计区间 [N01]。
- **这就是数据集起作用的一条具体路子：** 对象多到要取舍的场景，本来就偏慢、偏堵。固定输入预算下，“有东西可换”这个条件自己就在挑场景 [N01]。急刹、急转在这些窗里多不多，还不知道，正是甲要量的 [N01]。
- 论文里比模型，先说清是不是同一批窗。五格里用 31 位的几格，可替换窗数是同一个 3,247；跟 AutoBot 比，用两边都能换的那批 [N01]。
- 限度：只有 WOMD，只用了速度一个量；nuPlan 没算 [N01]。对象包括行人和自行车，不只是车 [N01]。

## 二　AutoBot 其余七层

- Codex 拆的三段，数对。他说重新合并的分组没有带，不能据此确认 [N01]。可是十层各有带，层与层的窗不重叠，可以直接问“七层是不是同一个数” [N01]。
- 用带宽折出标准误，AutoBot 七层的差别 Q 为 19.13，自由度 6，p 约 0.004 [C05]。再把“分界是看了才挑的”算进去，p 约 0.003 [C13]。NDPNet 是 0.66 与 0.71 [C06][C14]。
- 所以可以写：AutoBot 上，S 对主对照的差随车速变，中速落后，高速领先；NDPNet 没有看出 [N01]。限度：正态近似，读后做的，一格 [N01]。要坐实，按同一抽号做一次组间配对差，不读真值，第九版的分段描述用的也是这三段 [C15][N01]。
- “停着与行驶”是我叫得太粗，收回。最低三层确实几乎不动；其余七层里 NDPNet 至少混进 134 个近静止窗，Codex 对。用“最低三层”与“其余七层”，另列每秒 0.05 米的固定口径 [N01]。

## 三　乙为什么收回

- **删掉 60 维先验不是保守做法。** 我另抽三批，成对重跑：S 沿先验走的世界，恢复从 63% 到 65% 掉到 53% 到 58% [C16][C17]；二值开关反而从 96% 升到 97% [C18][C19]。方向与 Codex 那一批相同 [N01]。
- **已存的 S 动作当示范，会带进评价折的真值。** 他的 1/4 手例我重推过，对：四折示范各含别的四折平均，合起来第 0 折占四分之一 [N01]。要排两折，就得重算，重算要用标签，那就已经是第二次读真值了 [N01]。所以“不读真值先看正式学生”这条路，在真账本上走不通 [N01]。
- **他给的替代是等到第二次读取时先报模仿。** 对，但那时真值已经用了 [N01]。第五版本来就要求先在各格自己的账本上，用四种造的真值跑通全链 [C04]。那里特征、菜单、预测输出都是真的，只有真值是造的；先验与排两折的示范都能照原程序算，不碰标签 [N01]。

**乙改成这样：** 那一步跑通以后，把学生的模仿降幅、恢复比、丁行、F − V 四个数并排印出来，四种造的真值各一份，按最低三层与其余七层分 [N01]。重点看“只有不换对象修正够得着的信号”那一种：信号里没有本窗菜单的事，丁行还剩多大，就是真账本上的“零点” [N01]。
- 作用：正面回答负责人的问题，用真实输入分布看学生漏多少 [N01]。
- 会改什么：读真的丁行时，旁边有一个“没有本窗信息也会有这么大”的参照。不改九成线，不改学生，不决定哪一行进正文还是附录 [N01]。最后半句采 Codex 的意见 [N01]。
- 花费：四种造的真值本来就要跑；只多印几个数 [N01]。
- 不做会丢：真的丁行判正，没有东西可比，审稿人一问就只剩合成小例 [N01]。
- 限度：那一种造的信号形状简单，考不到学生学复杂先验的本事 [N01]。

## 四　模仿降幅该怎么读

- Codex 的反例我用另一套程序核过：同样降 90%，恢复一个 100%，一个 63.45% [C20]。
- 我补一条一般的界：直接修正为零、每次动作一样长、S 在 m 成的窗里出手，模仿误差剩下 r 成时，恢复不低于 1 − √(r/m) [N01]。证明一行：平均误差不大于均方根误差，再除以底的误差 [N01]。
- 出手越少，保证越弱：出手 75%，降 90% 保证恢复 63%；出手 35%，只保证 47% [C21][C22]。所以**各格的模仿降幅不能互相比**，AutoBot 出手七成多 [C07]，Wayformer 三成多 [C23] [N01]。

```claims
C01 | sha | T5\cl_mainline_private_20261226\range_and_student_1228_01\STUDENT_RANGE_OPINION_20261228.md | a0d91ff07555ec20dcd843338cc7f5007b27a409fafa60f913b392d3cc41c4f9
C02 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 2 | contains "35.22%-36.87%"
C03 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 1 | contains "37.54%-39.67%"
C04 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 90 | contains "同一程序先在它们上面跑通全链"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 15 | contains "Q=19.13 df=6 p=0.0040"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 8 | contains "Q=4.13 df=6 p=0.6592"
C07 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 179 | contains "0.7884 [0.7713, 0.8051]"
C08 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 176 | contains "0.4081 [0.3921, 0.4240]"
C09 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 186 | contains "other=1725 ter0=1725 both=1725 same_set=yes"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 6 | contains "14.7%-23.9%"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 5 | contains "26.8%-35.6%"
C12 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 4 | contains "37.5%-39.7%"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 21 | contains "p after allowing for choice=0.0029"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 14 | contains "p after allowing for choice=0.7087"
C15 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 91 | contains "v0–v2、v3–v6、v7–v9"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\prior_ablation_check.txt | 7 | contains "recovery=62.95"
C17 | line | T5\cl_mainline_private_20261226\cl_dg_1227\prior_ablation_check.txt | 10 | contains "recovery=53.16"
C18 | line | T5\cl_mainline_private_20261226\cl_dg_1227\prior_ablation_check.txt | 1 | contains "recovery=96.06"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\prior_ablation_check.txt | 4 | contains "recovery=97.45"
C20 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 27 | contains "recovery 0.63451"
C21 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 26 | contains ">= 63%"
C22 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crowding_check.txt | 23 | contains ">= 47%"
C23 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 182 | contains "0.3174 [0.2988, 0.3363]"
N01 | nocode | 本件的判断、建议、手推与读法；造数与粗算由本轮程序产生
```
