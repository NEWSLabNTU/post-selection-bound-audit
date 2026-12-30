# 判断件：给学生的条件平均误差估上界，与 Codex 对第十四版的审阅

Tier 1 - 判错会把学生没学好，写成“本窗的菜单带来了先验之外的东西”；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-28 01:14，主线总表（二）（Claude 对话）。对象：Codex 对第十四版的审阅 [C01]。不含 DenseTNT 与 MTR 首读的数 [N01]。

## 结论

1. **他那两个世界里，上界能估，而且够紧；我们的真实数据里，证明了不能** [N01]。不是没找到办法 [N01]。
2. **就算有人把学生真正的误差告诉我们，那条界也太松** [N01]。
3. **改问一个能答的：先验得多说中多少，才能把这点好处全解释掉** [N01]。只多算一个误差 [N01]。
4. 第十四版不签，改成第十五版 [C02]。Codex 的意见逐条核过，没有要顶回去的；p_S 那一条，我比他走得更远 [N01]。

## 那个问题：不用真值，能不能给学生的条件平均误差一个够紧的上界

起点是他的不等式：菜单若没有先验之外的东西，F − V ≤ E[α·J(m − f)]，m 是 S 在给定先验下的条件平均，f 是学生 [C03]。S 执行的动作与学生的预测都不看答案，所以右边原则上不用真值 [N01]。

**先验有重样的窗：能。** 两个窗先验相同，学生的两个残差相互独立，平均都是 m − f，所以内积的平均就是 |m − f|² [N01]。没有重样的窗，整个残差都算进去，只会偏大 [N01]。每批 3,247 窗：

| 世界 | F − V | 上界的上端 | 该判 | 判错 |
|---|---|---|---|---|
| 他的甲：信息全在两个先验标记的乘积里 | 1.000 | 1.000 [C04] | 不能说 | 400 批 0 批 |
| 他的乙：边另行抽出，与先验无关 | 1.000 | 0.046 [C05] | 有新东西 | 400 批 0 批 |
| 他的 256 种先验，学生的特征学不到 | 0.202 | 0.287 [C06] | 不能说 | 400 批 0 批 |
| 同样的数，另行抽出 | 0.202 | 0.039 [C07] | 有新东西 | 400 批 0 批 |

**先验种数一多，界就松；没有重样，就没了** [N01]。同样的乙世界，窗数不变：4,096 种，上端 0.715 [C08]；65,536 种，0.986 [C09]；一百万种，200 批里还能判出来的只剩两批上下 [C10]；窗窗不同，一批也没有 [C11]。

**连续的先验，证明不能** [N01]：
- 从真实世界抽 K 个窗，当成全部的可能，再从里面有放回地抽我们的 n 个窗。在这个新世界里，先验一旦知道，动作和真值就都定死了：m 就是 S，学生差的就是整个残差 [N01]。
- K 远大于 n² 时，这批窗里没有重样，看上去与真实世界抽的一模一样，分得开的机会不超过 n²/(2K) [N01]。
- 所以，在每个世界都守 97.5% 的上界，在真实世界里也至少 97.5% 的时候不小于整个残差 E[α·J(S − f)] [N01]。而 F − V 靠三角不等式就从不超过它，这条界什么也排除不了 [N01]。
- 同一个造法里，“菜单没有先验之外的信息”总是真的。所以对每个世界都守规矩的检验，推翻不了这句话 [N01]。这是已知的结论：Shah 与 Peters（2020）；种数对窗数平方的分界见 Lee 与 Barber（2021） [N03]。

**拿相近的窗凑对不行，会反着错。** 信息按棋盘格翻，格子一密，凑对算出的平方从该有的 1 掉到 0.005，界变得太小，会放行错的 [C12]。

**知道 m 也不够。** 照真的挑选规则造的世界，信息 0.3，20 批的 F − V 全判正 [C13]。拿其中 4 批，用学生真正的误差去算：F − V 平均 3.06 毫米，上限却有 5.83 毫米 [C28]。学生差几毫米，这条界就放过几毫米 [N01]。

**改看“两边的残差还相不相关”也会错。** 信息全在先验里、学生没学到的世界，20 批误报 11 批 [C29]。

**能答的问法：** 在“菜单没有新东西”的前提下，F − V ≤ √(学生残差里先验说得中的份额 × 误差朝向里先验说得中的份额) × √E[α²|S − f|²] [N01]。两份的几何平均，不会小于 ρ =（F − V）÷ √E[α²|S − f|²] [N01]。他的甲世界 ρ = 1，先验得两样都全说中，那里它确实全说中 [N01]。真规则的世界，信息 0.3，ρ 只有约 6% [C14][N01]。
- **价值：** 审稿人问“是不是先验没用好”，我们答：先验在两边各说中不到 ρ 的份额，就解释不了；并且写明这一问在没有额外假设时谁也定不了 [N01]。
- **代价：** 第二次读真值时多算一个 F，不多跑模型 [N01]。**不做会丢：** F 要用真值，读完就补不了 [N01]。
- **它的短处：** F − V 含零，不等于查询没用。学生给的是平均动作，滤掉了噪声；信息 0.1 的世界里，重抽一份菜单赔 0.47 毫米，F − V 却是负的 [C30]。读法里已写明 [N01]。

## Codex 的审阅，逐条

| 他说的 | 核对 | 怎么办 |
|---|---|---|
| “更常指对”不成立：平均投影 +0.52，指对的窗四成 [C15] | 对，是我写错 [C16] | 改成平均投影 [N01] |
| 剩下不能拿来比 W − W₃ [C17] | 对，我那一行没点名 [N01] | 点名四笔 [N01] |
| p_G 为零、总和为零、没有供窗，要写明 [C18] | 对，我漏了 [N01] | 照写 [N01] |
| 加 F，不另开第六种组合 [C21] | 两条拆账重推过，对 [N01] | 收 [N01] |
| 轴外投影与能量的界 [C22] | 重推过，对 [N01] | 不加行：先验和候选两部分分不开，还是同一个“定不了” [N01] |
| 逐折的倍率有 3、2、4 种；p_S 列作可选 [C19][C20] | 倍率我从原表重算，对 [N01]。我说“下界多半证不出来”，错 [C27] | **比他走得远：给进主对手** [N01] |
| 押二会被长度击败；没有格满足前件要写明 [C23] | 对 [N01] | 照写 [N01] |
| “什么也没露出”的世界，要把 rr 当成已知 [C24] | 对 [N01] | 第十五版第五节写明 [N01] |
| MTR 作第五格；七代表放附录 [C25][C26] | 同意 [N01] | 请负责人定；另行登记，不拖四格 [N01] |

**p_S 为什么给** [N01]。审稿人第一句就会问：S 不过是照 p_S 挑最近的，把 p_S 直接给对手呢？造数里照 AutoBot 08 的倍率，60 批：信息 0.2，没出手那一截判正 14 批变 13 批，全部窗 3 批不变；信息 0.3，53 变 50，42 变 39；没有信息的世界都是 0；没有证不出的抽次 [N02]。五折倍率全同时，它与 p_G 平行，加了等于没加，下界却证不出，14 批掉到 4 批 [N02]。所以写明：验算过不了的那一块不另加 [N01]。

## 我这一轮认的错

- 第十四版表里“更常指对那一侧”，把平均投影说成了次数 [C16][N01]。
- 第十四版说 p_S 加进去“下界多半证不出来”，没有试过就写 [C27][N01]。也漏看了 CG 没出手、N6 出了手的窗：那里对手没有整段先验 [N01]。
- 轴为零、没有供窗这几种情形没写怎么记 [N01]。

## 没有核到的

- 真实格的 F、ρ，学生在真实格上学得多像，都没有量过 [N04]。
- 我们的先验有没有重样的窗，没有数过；特征是连续的数，推断几乎没有 [N04]。
- 两篇文献读到的是摘要与引言片段，定理原文没有逐条读 [N04]。
- Codex 的随机验算，我另写了核对，没有重跑他的程序 [N04]。

封存判断补一份，摘要前缀 82be426c5643，路径不外传 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md 作出处用 [N01]
SUPERSEDED-OK prior_share.txt 另一份 prior_share_exact.txt 是补充，不替代它 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 8c826fd93ad082d75c32e20207a2c8131bc3db6ef9862646b9b1cd8469b6327a
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md | 8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2
C03 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 82 | contains "Γ≤E[a J(m−f)]"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 2 | contains "upper end 1.000"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 3 | contains "upper end 0.046"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 5 | contains "upper end 0.287"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 6 | contains "upper end 0.039"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 9 | contains "upper end 0.715"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 11 | contains "upper end 0.986"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 13 | contains "in   1% of 200 batches"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 15 | contains "in   0% of 200 batches"
C12 | line | T5\cl_mainline_private_20261226\cl_dg_1227\fit_bound.txt | 20 | contains "128 squares a side: true square of the miss 1.000, nearest-neighbour pairing says +0.005"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share.txt | 9 | contains "loss gap 3.63 mm, band above zero 20/20"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share.txt | 10 | contains "enough to account for the gap 0.41%"
C15 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 42 | contains "本窗指对率却只有 40%"
C16 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md | 233 | contains "也更常指对那一侧"
C17 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 90 | contains "反向差是零，B₃−V 仍为 1"
C18 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 92 | contains "建议 p_G 为零的贡献单列"
C19 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 94 | contains "逐颗的尺度比却分别有 3、2、4 种"
C20 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 96 | contains "可选的对照敏感性"
C21 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 64 | contains "用已签学生输出 f 替代 S"
C22 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 60 | contains "右端两项不能用这三张表直接估出来"
C23 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 104 | contains "A₀ 和轴外皆零，最优常量加供窗仍差 1"
C24 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 102 | contains "除非把 rr 视为已知"
C25 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 104 | contains "MTR 值得另行登记为第五格复验"
C26 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 96 | contains "放附录"
C27 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md | 116 | contains "两列近乎平行"
C28 | line | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share_exact.txt | 1 | contains "true miss 5.83 mm"
C29 | line | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share.txt | 4 | contains "above zero in 11, below in 2 of 20"
C30 | line | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share.txt | 5 | contains "redrawing the menu given the prior costs 0.47 mm"
N01 | nocode | 我的科学判断、推导与处置建议
N02 | nocode | Claude Science 运行，造数：run_b4cn4ff2td9phq60gcpscdzygj（照 AutoBot 08 的倍率，60 批）、run_y58ya35rcxw7rjtnd6naw004dv（五折倍率全同，60 批）
N03 | nocode | 10.1214/19-AOS1857；arXiv 2105.14075；读到的是摘要与引言片段
N04 | nocode | 没有核到的事
```
