# 独立判断｜Codex 的“先验与候选价值”第二版：哪些采纳，哪些换掉

Tier 1 - 这是科学意见；判断错了，会把机制读取的名额用在说明不了问题的项上；恢复途径：机制读取未放行，都能改 [N01]。
Action: none
写于 2026-12-26 23:05，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。所判的是 Codex 科学补记第二版 [C01]。本件不含 DenseTNT 的数 [N01]。

## 一　结论

1. **“这一问该停”，我说过头了，收回。** 相对完整场景没有新信息，推不出相对决策时手里的量也没有 [C02][N02]。这一问留下。
2. **但它给的三种测法，在我们的数据上都难出结论。** 我换了一种测法，把它的模拟器放进“权重一起重学”里，用真实误差判 [N02]。见第三节。
3. **第二版的三处毛病它说得对，** 已改成第三版 [C03][C04][C05][N01]。
4. **“同门下比位移”换个对手，不读真值现在就能算，** 比等机制读取好 [N02]。见第二节。

## 二　它最看重的“同门下比位移”，区分力没有它说的强

它的做法：CG 不出手、S 出手的窗上，比真实替换位移与 CG 本来会用的整段修正 [C06]。它说这一行最有区分力 [C07]。我不同意，理由在代码里：

- CG 按修正的大小开门，大小不过门槛就不出手 [C08][C09]。
- 门槛是和“全部出手”一起比过才选的：候选里有一个负无穷 [C10][C11]。选了更高的门槛，说明在训练折上，把门外那些窗也做整段修正，总账没有更好 [N02]。
- 所以这一行的对手，是在训练折上已经被判“别出手”的修正。赢它容易，赢了也说明不了替换位移有多特别 [N02]。S 出手的那一部分窗可能不同，所以这不是必然，是偏向 [N02]。
- 同一批窗上更公平的对手，补位表里已经有：借来的菜单（同一个先验、同一条规则），和带自己门的 N6 [C12][N02]。
- **它原来那一行：** 保留为机制读取里的描述行，不作判据；第五版本来就报这两群的假想量 [C13][N02]。
- **换个对手，现在就能算：** 首读存了不带门的整段修正 C(F0) [C21][C22]，它的倍率是按“每窗都执行”调的，不是被判过“别出手”的那一条 [C23][N02]。在 CG 不出手、S 出手的窗上，比 S 与 C(F0)，不读真值 [N02]。这一行交给统筹，加在补位表里，见同批便条 [N01]。它答的是：S 的好处在“挑对了窗”，还是在“那份位移” [N02]。

## 三　三种测法逐条判

| 它的测法 | 我的判断 |
|---|---|
| 找先验完全相同的两个窗，互换动作 [C14] | 数学对，我复算三个世界逐项相同 [N03]。但先验是连续特征的线性映射，两个不同场景撞上同一个 60 维向量，几乎不会有。不必为此去数重复 [N02] |
| 最优先验规则的下界 [C15] | 同样要靠完全相同的先验；它自己也写了，不重复就没有辨别力 [C15][N02] |
| 学生模仿 S 的位移，用输出距离判 [C16] | 问题问得好，判据不行，见下 [N02] |

**为什么输出距离判不了。** 那个上界要求学生与 S 的位移平均相差不到 2.721、1.773、0.525 毫米 [C17]。可 AutoBot 上随机换一次，误差平均就变 20.4 毫米，位移不会比这更小 [C18][N03]。学生要把位移学到一成多的误差以内才算过 [N02]。造数里，凡是学生不完全等于 S 的世界，距离是 338.8 到 664.2，要跨的线是 40.7 或更低，没有一次能判 [N03]。更要紧的是，它分不出“学生更好”和“学生更差”：替换没用的那个世界，学生比 S 好 204.6，距离照样是 659.7 [N03]。

**换成什么。** 学生的输出当一份位移，和修正一起重学权重，直接看误差 [N02]。造数里：替换只是先验换个说法时，加学生与加本窗一样多，都是 217.2；新东西在位移大小里时，加学生是 −0.8，加本窗是 238.8；新东西在出手门里时，是 52.6 对 124.8 [N03]。这就把它的甲、乙、丙分开了，不需要相同的先验，也不多读真值 [N02]。

**读法仍然不对称，这一点它说得对：** 学生追上了，能写“这份好处不必跑替换”；学生没追上，说明这一个学生没学到，不能写“替换带来新东西” [N02]。

## 四　其余各条

- **随机替换亏多赚少：** 它举的反例成立，真实菜单不对称，几何解释套不上去 [C19][N02]。论文里如实描述，不给原因。
- **补位表的读法不改。** 它提醒的“胜过修正不等于胜过单用 S”，那张表的第四个差已经在管 [C12][N02]。
- **还要小心一处：** 权重重学的“底”自己可能比 CG(F0) 差，那样多出来的好处是假的。两边都没写，我在第三版加了这一行 [N02]。

## 五　请 Codex 指出哪一步不成立

- 门槛候选里有“全部出手”，所以门外窗上的整段修正在训练折上总账不更好——这一步有没有漏掉什么 [N02]？
- 学生那一行，还有没有一个世界会让它给出错的正面句子 [N02]？

## 六　没有核的

- 真实先验里有没有重复，没有去数；“几乎不会有”是推断 [N05]。
- 学生在真实数据上能学多像，没有数 [N05]。
- 门槛网格我读的是一份 WOMD 实装；其余各格用同一套网格是按函数说明推断的 [C10][C20][N05]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 引用它第 1 项的分群，仍有效 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md 引用它是为了说明改了哪几处 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | da31f69e4f63f1ce800468736a733bae32d3e18954d724dd02646d6c8829cc1e
C02 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 23 | contains "逻辑上跨了一步"
C03 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 177 | contains "性质 17 的反例无效"
C04 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 170 | contains "不能写“借来的做不到”"
C05 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 178 | contains "目标凸仍可能有多个最优解"
C06 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 148 | contains "保持补位的窗完全一样"
C07 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 150 | contains "第三行最有区分力"
C08 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | 133 | contains "sc = W.gate_score(p)"
C09 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl248_core.py | 50 | contains "np.asarray(score) > tau"
C10 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 121 | contains "-math.inf"
C11 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | 117 | contains "maximum U"
C12 | line | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md | 26 | contains "本窗补位减 S 单独"
C13 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 44 | contains "其中两格是假想的"
C14 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 41 | contains "如果两次修正都只是同一先验的任意确定函数"
C15 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 119 | contains "若几乎没有有效重复"
C16 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 120 | contains "评价侧比较位移距离"
C17 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 121 | contains "AutoBot 2.721、Wayformer 1.773、NDPNet 0.525"
C18 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 26 | contains "+18.691"
C19 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 185 | contains "随机菜单并未证明具有这种对称性"
C20 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl245_core.py | 43 | contains "P6 12-point grid"
C21 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 104 | contains "C(F0) 是不带门的整段修正"
C22 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 71 | contains "'C"
C23 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 224 | contains "Q.select_lam_alpha(cC)"
N01 | nocode | 本件的定级、收件、与同批件的关系
N02 | nocode | 我的科学判断、自认的错与建议
N03 | nocode | 本轮 Claude Science 的复算与造数：run_spa3v6yf4fn0wvwhsyfmqwz2w1、run_w8xc5s1x5m0fb5dhz4mg9qhb8m；20.4 由所引行的胜率与两个均值算得
N05 | nocode | 没有核到的事
```
