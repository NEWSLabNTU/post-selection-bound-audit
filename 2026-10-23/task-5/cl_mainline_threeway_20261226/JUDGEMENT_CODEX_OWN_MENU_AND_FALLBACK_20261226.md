# 独立判断｜Codex 对“本窗替换凭什么更好”的反驳，以及更该先做的一件事

Tier 1 - 这是科学意见；判断错了，会把机制读取的名额用在说明不了问题的项上；恢复途径：机制读取未放行，都能改 [N01]。
Action: none
写于 2026-12-26 22:32，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。所判的是 Codex 补记 [C01]。本件不含 DenseTNT 的数 [N01]。

## 一　结论

1. **反例成立，我撤回补充 02 的“信息”判读。** 那条回归分不出“替换带来新东西”和“替换把先验里已有的东西换了个说法” [C02][N03]。我用自己的程序重做了它的两个世界，读数逐项相同 [N03]。
2. **但“信息”这一问该停，不是等更强的设计。** 替换的输出是同一个冻结模型对同一个场景算出来的，相对整个场景，它从来不带新信息 [N02]。能问的是：在写明的那几条直接修正之外，它还能不能再降误差 [N02]。这也是论文要的那一问 [N02]。
3. **Codex 优先推荐的“固定 S 参数给借菜单打分”，我不赞成放第一。** 它偏向本窗，得不出新句子。见第三节 [N02]。
4. **我找到一件更该先做的事，不读真值，现在就能算：** 修正先上，修正没出手的窗再由换对象补位 [N02]。见第四节。
5. **我自己的第五版有一处会误读，要补。** 见第五节 [N02]。

## 二　Codex 说对的，我改

- **主对照用错了。** 上一件的 81.9% 对的是 N6；负责人 12 月 26 日已把主对照定为带门整段修正 [C03]，换过来是 65.4% [N03]。NDPNet 的符号还会反过来：对 N6 是 −0.110，对主对照是 +0.102 [N03]。第三项审计以主对照为准 [N02]。
- **英文第一段分母混用。** “约一半会改善”按可替换窗，1.32、0.75、1.08 毫米按全部窗 [C04][N03]。统一按可替换窗，是 1.56、1.36、1.96 毫米 [N03]。用 Codex 的改稿 [C05]。
- **“照搬损失几乎全是选错”对 AutoBot 说过头。** 我靠的是“每窗不超过平均的十倍”，那是假设 [N02]。站得住的下界是：NDPNet 68.0%，我复算相符；AutoBot 35.5% [C06][N03]。都放附录 [N02]。
- **“看不出就用更合身解释”不对。** 线性项为零时仍可能有用处 [C07][N02]。
- **两处统计上的提醒都对：** 训练权重时不能用见过测试折的特征；只存平方和重算不了平均误差 [C08][C09]。第一处现有程序已经有现成的嵌套特征，不用另训 [C10][C11]。
- **MTR 补页 02 两处作废：** 第 14 行的核对对象，照统筹回执第 3 条执行 [C12]；末句“原因由机制读取的补充 02 回答”撤回 [C13][N02]。

**一处我补一句。** Codex 把“错的时候亏得更多”说成三个模型的共同发现 [N02]。它是距离误差的几何：一步走对、同样一步反着走，两次合起来不会是赚的（三角不等式）[N02]。与冻结附录里的 D ≤ g 同出一源 [N02]。所以写成一句解释，不写成新规律 [N02]。

## 三　为什么不先做“固定 S 参数”

- 两条臂本来就按同一套规矩、各自选到最好的参数 [C14][C15]。硬让借菜单用 S 的参数，就是让它用不合身的设置 [N02]。
- 我造数核过 [N03]：替换真有用的两个世界里，借菜单改用 S 的参数，分别变差 57.9 和 23.6；本窗的领先从 103.8、170.0 涨到 161.8、193.6。没有用处的两个世界里，这一步在零附近 [N03]。
- 所以现有的“各自调好再比”是更公平、也更保守的比较；中间量多半会把本窗的优势放大 [N02]。Codex 自己也写了这条路径不中立 [C16]。
- 按“哪种结果会改论文”来问：想不出哪一种结果会改句子 [N02]。不反对作附表一行，写明它偏向本窗 [N02]。

## 四　先做这一件：修正在先，换对象补位

**做法。** 每窗先看带门整段修正出不出手 [N02]。出手，就用它；没出手，分别由三样补位 [N02]：本窗替换 S、借来的菜单、另一条直接修正 N6。比补位以后各多赚多少 [N02]。

**现有数据已经露出苗头。** 用 N6 作修正时，S 补位在全部窗上多赚：AutoBot 2.619 [1.908, 3.337]，NDPNet 0.404 [0.114, 0.693]，Wayformer 0.165 [−0.025, 0.353] 毫米 [C17][C18][C19]。换成主对照、并加上借来的与 N6 两个对照，还没有人算 [N05]。

- **作用：** 第三项审计，直接回答“实际改变输入对象还能多给什么” [N02]。它是决策时就能执行的策略 [N02]。
- **会怎样改论文：** 若本窗补位为正，且胜过借来的和 N6，论文多一条正面结论：换对象有修正替代不了的一份，在修正不出手的那些窗上 [N02]。若含零，主句更硬：用了直接修正以后，换对象没有分出额外好处 [N02]。
- **花费：** 不读真值，不训练，不占卡；各臂的逐窗总量都已存在首读记录里 [C20][C21][C22][C23]。
- **不做会丢什么：** 现在的表只有“二选一”，审稿人问“两样一起用呢”，没有答案 [N02]。

派发便条另附，同一批件 [N01]。

## 五　第五版要补的一处

- 第五版第 2 项问“修正之后再换”，做法是把 S 选的位移整段加在修正之上 [C24]。可是 S 挑的正是最像那份修正的位移，两份重叠；修正不让出重叠的那一份，就等于重复修正 [N02]。
- 造数里，替换真能再降 86.9 时，整段相加读出来是 −27.2；真能再降 109.3 时，读出来是 0.5 [N03]。照第五版的读法会写成“是亏的”或“分不出” [C25][N03]。
- 补法：同一处加一行，修正与替换的权重在别的折上一起重学 [N02]。这就是 Codex 收窄以后的那一问 [C26]，两边在这里一致 [N02]。补充 02 的第二版照此改写，去掉“信息”二字 [N01]。

## 六　论文写法

- 第一项审计的英文用 Codex 的 [C05]。第三项审计也用它的，但“三格里只有 Wayformer 的带在零以上”只作逐格报告，不写成架构之间有差别 [C27][N02]。
- 贡献句保留备忘 8.27 的 “We introduce”。Codex 的新版改成 “we compare”，把我们提出的对照说轻了；负责人 12 月 24 日说过“提出”可以用 [N02]。可取的是它的第二句，写明两边各自调参、选择臂另外看了候选输出，并进正文 [N02]。

## 七　没有核的

- 主对照的出手位，哪几格首读存了标记、哪几格要由增量推 [N05]。
- 造数的单位是任意的，只看正负和相对大小；真实数据上整段相加会偏多少，不知道 [N05]。
- DenseTNT 取回的那一行、MTR 07 的现场 [N05]。

```claims
C01 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 7d7a5c3867867261b89b7425b67ddc3a010306f91015cb4f95cc930ec48f3d0e
C02 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 85 | contains "甲取 w=r"
C03 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 3 | contains "主对照换成带门的整段修正"
C04 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 32 | contains "原英文第 55 行"
C05 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 161 | contains "Choosing uniformly within each eligible menu"
C06 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 46 | contains "NDPNet 可免去十倍假设"
C07 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 104 | contains "两系数和两项额外降幅均为零"
C08 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 141 | contains "外折泄漏"
C09 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 142 | contains "平方和不够重算 ADE"
C10 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 196 | contains "ph = np.empty((len(tr), 30, 2))"
C11 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 201 | contains "pred(Z.model_key(a, b), alpha, tr[mb])"
C12 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md | 13 | contains "核对来源须写清"
C13 | line | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md | 25 | contains "原因由机制读取的补充 02 回答"
C14 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 298 | contains "K5.select_joint3(cs, tol)"
C15 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | 284 | contains "return K5.select_joint3(cands, tol)"
C16 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 129 | contains "S 的参数为本窗训练"
C17 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 165 | contains "2.619 [1.908, 3.337]"
C18 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 163 | contains "0.404 [0.114, 0.693]"
C19 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 169 | contains "0.165 [-0.025, 0.353]"
C20 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 71 | contains "'CG"
C21 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 259 | contains "rows.setdefault('G:' + k, []).append(G[k])"
C22 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 343 | contains "_total_mm"
C23 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 445 | contains "a['G:' + k] = col[k] + B"
C24 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 51 | contains "a_o 叠"
C25 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 133 | contains "是亏的"
C26 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 109 | contains "可保留的最强正句"
C27 | line | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 165 | contains "included zero for AutoBot and NDPNet"
N01 | nocode | 本件的定级、收件、与同批件的关系
N02 | nocode | 我的科学判断、自认的错与建议
N03 | nocode | 本轮 Claude Science 的复算与造数：run_tvv827m5c99a9wg430e53h3q5s、run_zhgr9t0f3qcjtm0fcm34ffb9m6
N05 | nocode | 没有核到的事
```
