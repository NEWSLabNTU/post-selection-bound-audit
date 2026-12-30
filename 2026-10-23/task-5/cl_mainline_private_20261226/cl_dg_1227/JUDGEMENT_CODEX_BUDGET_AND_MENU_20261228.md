# 判断件：菜单大小解释不了模型之间的上界；预算、场景与搜索次数怎么写进论文

Tier 1 - 把菜单条数当成上界不同的原因，论文会写反；还没有写进稿子，能改 [N01].
Action: none
写于 2026-12-28 12:50，主线总表（二）（Claude 对话）。对象：Codex 的预算与模拟学生意见 [C01]。不碰标签，不含 DenseTNT 与 MTR 的实测数 [N01]。

## 结论

1. **Codex 的算术与两个反例都对；他指出的我的两处错也对。** 见第三节 [N01]。
2. **但“菜单更大，所以上界更高”这条路，现成的数不支持它解释模型之间的差别。** 同一批 3,247 个窗，AutoBot 的菜单小 29%，上界却高 38% [C02]。
3. 这个方向仍值得要，换个问法：预算决定哪些场景进得来；菜单条数在同一个模型里影响有限；挤的场景里 S 对 N6 的领先是不是更大，才是下一问 [N01]。
4. 乙有一处可以在开跑前免费改好：造信号时用各格自己的主视图特征 [N01]。

## 一　拿现成的表验一遍

**对象池可以先信一半。** 两格菜单的最大值 7,409 与 3,584 都还原成 270 个对象，共同窗里最小的 31 与 252 都还原成 32 个 [C03]。两头都对上，与“同一个对象池”相容，不等于逐窗已核 [N01]。照同池折算，共同窗平均 60.8 个对象，31 位菜单平均 923 条，14 位平均 655 条 [C04]。

**跨模型。** 3,247 个共同窗上的事后上界 [C02]：

| 模型 | 平均菜单 | 上界，毫米 |
|---|---|---|
| NDPNet | 923 | 65.7 |
| Wayformer | 923 | 79.7 |
| AutoBot | 655，折算 | 90.5 |

- NDPNet 与 Wayformer 条数一样，上界差 21% [C02]。AutoBot 条数最少，上界最高。所以条数既不够，方向也反 [N01]。
- 更像原因的是模型自己：误差有多大，换一个对象能把输出挪多远。总表已有“只靠这两样就能拿到上界一半左右”的结果 [N01]。

**同一个模型里。** 随机抽 15 条替换已经拿到上界的 53%、63%、52% [C05][C06][C07]。照这条曲线外推，菜单翻一倍，上界大约只高一成 [C05][C06][C07]。45 个对象处两份菜单反转，算术是对的，一般式是 N 等于两个位数之和；可是它对上界的影响是几个百分点 [N01]。

**为什么条数会夸大。** 早先 AutoBot 开发集上的记录说，一次替换的收益近似等于拿掉的收益加上放进的收益（本轮没有重开原件） [N01]。若成立，要挑的是“拿掉谁”与“放进谁”两张单子，长度之和是 K 加 N 减 K，等于 N，与 K 无关。条数是乘出来的，真正的自由度没有差那么多 [N01]。这是假设，用来解释上面的数，没有在 WOMD 上验过 [N01]。

## 二　更值得要的一问：越挤，查候选越有用吗

表 H 已有三个模型按菜单分的三档，S 减 N6，毫米 [N01]：

| 模型 | 菜单最小档 | 中间档 | 菜单最大档 | 大减小，粗算带 |
|---|---|---|---|---|
| NDPNet | 0.83 | 0.26 | 1.66 [C08] | 0.83 [−1.01, 2.67] [C08] |
| AutoBot | −0.27 | 0.97 | 3.64 [C09] | 3.92 [−1.48, 9.31] [C09] |
| Wayformer | 1.41 | 2.93 | 3.58 [C10] | 2.16 [−0.60, 4.92] [C10] |

- 三格的最大档，带都在零以上；三格大减小都是正的，但每一条带都含零 [C08][C09][C10]。**只能写“方向一致，没有分出”。** 三格用同一批场景，不能当三份独立证据合起来 [N01]。
- 它接得上审计三：实际改输入对象的额外价值，可能集中在对象多到装不下的场景 [N01]。
- 挤与慢连在一起，要分开看。所以请范围表多印一张二维计数：周边对象数三档乘速度三档，全部窗与可替换窗各一张 [N01]。
  - 作用：知道“挤而不慢”的窗够不够多 [N01]。
  - 会改什么：够多，才值得把对象数与车速分开比 S 与 N6；不够，就写明分不开 [N01]。
  - 花费：同一张表多一次计数，不读真值 [N01]。
  - 不做会丢：上面三行无论怎样都说不清是挤还是慢 [N01]。

## 三　我改正的

- **恢复的下界漏了条件。** 1 − √(r/m) 要求权重不变，或在同一批窗上重取最优。别的折学来的权重不保证。他的五折例我另写一遍，权重 1.4625 与 0.7597，恢复 34.17%，相同 [C11]。补救：每折用自己的权重 w、r、m 算，恢复不低于 1 − 各折（|w|·√(r/m) + |1 − w|）按出手窗数的平均；这个例子里它正好取到 34.17% [C11][N01]。权重本来就要存，算它不加拟合 [N01]。
- **出手率引错了行。** 上一份写的 0.7884 与 0.3174 只是最小菜单那一档；全部可替换窗是 AutoBot 0.7694 [C12]、Wayformer 0.3517 [C13]、NDPNet 0.4362 [C14]。结论不变 [N01]。
- **AutoBot 速度反转，我上一份说得偏实。** 标准误放大 1.25 倍，p 从 0.004 变 0.057 [C15]。Codex 说这个倍数只是举例；其实我们自己量过，造数里交叉拟合让散布是带内标准误的 1.1 到 1.6 倍 [C16]。1.1 倍时 p 是 0.015，1.6 倍时 0.28 [C17][C18]。所以只当探索性发现写 [N01]。
- **“造的信号太简单”说错了。** 造的漂移大小与形状固定，可是往哪一侧由 36 个特征的随机加权和决定，过中位数才翻 [N01]。这正是一个连续开关，考得到学生 [N01]。

## 四　乙：开跑前改一个入参

- Codex 的提醒成立：信号的方向由 36 列造，NDPNet 与 DenseTNT 的主视图却是 29 列。少看 7 列，若各列互不相干，约 14% 的窗会看错侧 [C19]。那是造法带来的漏，不是学生的漏 [N01]。
- 改法很便宜：造信号的程序本来就把特征矩阵当入参传进去 [C20]。各格传自己的主视图，这一项漏就没有了 [N01]。
- 模拟目标以 06 的原生预测为锚。07 与 08 的残差里多出两颗预测之差，不全由特征决定。所以逐颗印，06 那一行最干净 [N01]。
- 改好之后，它仍是参照，不是扣除额。这一点同意 Codex [N01]。
  - 作用：让“没有本窗信息”那个世界名副其实 [N01]。
  - 会改什么：参照值少混一项造法的漏 [N01]。
  - 花费：换一个入参，不加跑 [N01]。
  - 不做会丢：29 列两格的参照偏大，读真的丁行时会把它看轻 [N01]。

## 五　论文可以怎么写

> 固定输入预算先挑场景：对象不超过位数的窗没有替换可言；装不下的窗更拥挤、更慢。在同一批窗上，菜单条数不能解释模型之间事后上界的高低。 [N01]

第一句 WOMD 两格有计数支持，速度一个量；第二句是三格点值与各自的带。都是读后描述，nuPlan 等范围表 [N01]。

SUPERSEDED-OK B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md 现行交付 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\range_and_preview_1228_02\CAPACITY_AND_SIMULATED_STUDENT_20261228.md | dbbb9bffd95a5451b641cc3f6081d0e5670233dcbb4e047736037756e52d5b5b
C02 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 2 | contains "AutoBot menu is 29% smaller, H is 38% higher; Wayformer same count as NDPNet, H 21% higher"
C03 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 3 | contains "270.0 270.0 32.0 32.0"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 1 | contains "mean objects 60.77; mean menu 31 slots 922.8, 14 slots 654.7"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 4 | contains "doubling the menu lifts H about 11%"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 5 | contains "doubling the menu lifts H about 10%"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 6 | contains "doubling the menu lifts H about 12%"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 7 | contains "0.830 approx95 [-1.010, 2.670]"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 8 | contains "3.915 approx95 [-1.475, 9.305]"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 9 | contains "2.162 approx95 [-0.594, 4.918]"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 14 | contains "recovery 34.17% ; floor using each fold weight 34.17%"
C12 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 116 | contains "0.7694 [0.7590, 0.7797]"
C13 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 118 | contains "0.3517 [0.3401, 0.3633]"
C14 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 114 | contains "0.4362 [0.4265, 0.4459]"
C15 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 12 | contains "p=0.0568"
C16 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 198 | contains "1.1 到 1.6 倍"
C17 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 11 | contains "p=0.0149"
C18 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 13 | contains "p=0.2793"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_bound_check.txt | 15 | contains "wrong side in 14.3%"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\try53.py | 37 | contains "push_b, D.X, D.v, D.S0, D.menus"
N01 | nocode | 本件的判断、建议、手推与读法；粗算由本轮程序产生
```
