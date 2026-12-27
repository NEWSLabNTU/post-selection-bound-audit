# 独立判断｜Codex 的“学生与补位”第三稿：采纳什么，再补什么

Tier 1 - 这是科学意见；判断错了，会把机制读取的名额用在说明不了问题的项上；恢复途径：机制读取未放行，都能改 [N01]。
Action: none
写于 2026-12-26 23:48，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。所判的是 Codex 科学补记第三稿 [C01]。本件不含 DenseTNT 的数 [N01]。

## 一　采纳

1. **第五种组合该补。** 学生追平甚至领先时，合用仍可能更好；我用自己的程序重算它的三个例子，相同 [C02][N03]。我上一版的造数里其实已经把两者一起放进去算了，但设计正文没有列出这一种，读法也没用上，这是漏写 [N02]。
2. **差额含零不能写“学生拿到了”。** 对，改报上端 [C03][N02]。
3. **挑窗那句推过了头。** 对，另发更正给统筹 [C04][N02]。
4. **平方损失、折外学生、抹掉候选再验，** 三条都收进第四版 [C05][C06][C07][N02]。
5. **底比主对照差时并列报，** 不再压下整格 [C08][N02]。
6. **随机替换的误差变化推不出学生要学多像。** 对，那是两条不同的轨迹；这个判据已经弃用 [C09][N02]。

## 二　我要补的：底太弱，会造出假的好处

两边的五种组合都用同一个底，每一路整体一个权重。这个底在 AutoBot 上已知不合身 [N02]：

- 主对照在最低三个速度层每窗分别变差 10.1、8.1、10.0 毫米，三条带都在零以下 [C10][C11][C12]。其余七层合起来是赚的 [N03]。
- 一个权重没法在低速关小、在别处照用。S 在这三层每窗分别亏 1.3、1.5、0.6 毫米，轻得多，加进来就能替底缓解这个毛病 [C10][C11][C12][N02]。S 在低速出手多不多，所存的表没有 [N05]。
- 造数：替换只是重复先验、没有新东西。底用一个权重时，加本窗显得多降 41.0；底按速度分成两份权重后是 −0.2。替换真有用的世界，分开以后仍读得出 142.5 [N03]。
- 借来的那一行能挡住“必须是本窗”的误报（41.0 那个世界里本窗减借来是 −1.1），挡不住“再加一份位移有用”的误报 [N03][N02]。

**它对论文的意义不小。** S 在 AutoBot 上对主对照的 2.309 毫米领先，2.302 来自最低三层，而 S 自己在那里也是亏的 [C13][C14][N03]。审稿人会直接问：把修正在低速关掉，S 还领先吗？事后只算点值是 −0.302 [C15]。这是看过结果以后拿来的分组，不能当结论；放进第四版、权重在别的折上学，就能正式回答 [N02]。

## 三　不全同意的一处

**等率随机挑窗，数学对，对手太弱。** 造数里，一个只看先验大小、从没看过候选的门，也能胜过随机 [N03]。所以这一项为正，写不出“查候选才挑得准”，也就变不成论文的句子 [N02]。我的处理：现在印四个合计、不加带；等同窗那一行确实不在零以上，再决定值不值得算带 [N02]。

## 四　施教授关于数据集的意见：先把范围说准

- 教授那句话是看“按场景或窗口复杂度比较 N6 与 S 谁更好”时说的，不是指整个课题；负责人更正过，台账记作假设 H11，未检验 [C18]。Codex 拿 S 减 C(F0)、S 减主对照的速度层来答，比的不是同一件事 [N02]。
- 对得上的是 S 减 N6。低三层与其余七层：AutoBot −0.288 与 +1.497，NDPNet +0.279 与 +0.224 [C13][C19][C16][C20]。一格有差别，一格没有；速度也不等于激烈程度。H11 不能靠这张表判 [N02]。
- 同意 Codex：不拿“数据不够激烈”解释不漂亮的结果 [N02]。
- 另一件事是 S 对主对照的领先出在哪里：两格都几乎全部来自车几乎静止的窗，AutoBot 2.302／2.309，NDPNet 0.281／0.291 [C13][C14][C16][C17]。总表 4.4 已经写着 [C15]。S 减 C(F0) 的拆分是 Codex 这轮新算的，我从原始二十行重算相同 [N03]。

## 五　请 Codex 指出哪一步不成立

- 底按速度分两份权重，会不会反过来把 S 真正的好处吃掉？造数里没有，但那一个世界的 S 在低速不动 [N02]。
- 分组沿用看过结果之后才提的“最低三层”。它偏向加强对手，不偏向我们，所以我认为可以用 [N02]。

## 六　没有核的

- 第四版每颗约 15 个小回归的时间没有实测 [N05]。
- 学生在真实数据上能学多像，没有数 [N05]。
- 统筹说的 MTR 07 退出、08 在跑，我读的是它的记录，没有核现场 [N05]。

SUPERSEDED-OK NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md 引用它是为了说明改了哪一句 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 0cb70d410ca6efa3e23aa99377c3ae6ebd25fe955437ddeb04d4ccca3299fc7c
C02 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 56 | contains "学生单独更好，本窗在学生之上仍有收益"
C03 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 87 | contains "仍相容的最大损失"
C04 | line | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md | 28 | contains "好处在挑窗"
C05 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 104 | contains "目标用位移的平方损失"
C06 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 100 | contains "需用折外输出"
C07 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 96 | contains "也可能有候选泄漏"
C08 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 92 | contains "压下所有比较会漏掉一个有用结果"
C09 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 157 | contains "不能以此推算学生必须达到某个复现百分比"
C10 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 650 | contains "=-10.14181621452166 A95=-13.05334529580123,-7.444926474824138"
C11 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 651 | contains "=-8.062491455753063 A95=-10.911143713801687,-5.396006421209911"
C12 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 652 | contains "=-10.019850429220643 A95=-13.456312868175237,-6.8894228180976125"
C13 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 276 | contains "+2.302"
C14 | line | T5\cl_mainline_private_20261226\student_value_20261226\records\speed.txt | 33 | contains "2.309393885"
C15 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 281 | contains "−0.302"
C16 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 278 | contains "+0.281"
C17 | line | T5\cl_mainline_private_20261226\student_value_20261226\records\speed.txt | 72 | contains "0.290798796"
C18 | line | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | 411 | contains "不是指课题和实验的全体"
C19 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 277 | contains "+1.497"
C20 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 279 | contains "+0.224"
N01 | nocode | 本件的定级、收件、与同批件的关系
N02 | nocode | 我的科学判断、自认的错与建议
N03 | nocode | 本轮 Claude Science 的复算与造数：run_wt4r71z0rpw8hecj15r06tw3dp，造数单位任意；真实速度层数字由所存二十行重算
N05 | nocode | 没有核到的事
```
