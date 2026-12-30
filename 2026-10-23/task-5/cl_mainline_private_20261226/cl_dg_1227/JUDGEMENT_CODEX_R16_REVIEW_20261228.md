# 判断件：Codex 对第十六版的审阅

Tier 1 - 判错会让对手的定义留两种读法，执行方各写各的；恢复途径：补充 03 放行前都能改 [N01].
Action: none
写于 2026-12-28 10:19，主线总表（二）（Claude 对话）。对象：Codex 对第十六版的审阅 [C01]。不含 DenseTNT 与 MTR 首读的数 [N01]。

## 结论

1. **两处定义他都说对，收。** 写成一页附页，与第十六版一起签 [C02]，不再出第十七版 [N01]。
2. **他的第一处还差半句，我补上：** 尺度比要按写下的十进制数算。不写明，两个人照着写，结果能差一毫米多 [C03][N01]。
3. **他的第二处，已核到的两格里碰不到：** NDPNet 与 AutoBot 的可替换窗全有供窗 [C04][N02]。照写，免得核对程序误停 [N01]。
4. 设计到此为止。**接下来卡的不是设计，是还没有人写程序** [N01]。

## 第一处：对手到底是哪一族

- **他说得对。** 我第十六版写“最好是 111.27，照存下来的数只证到 53.02”，两个数说的不是同一个对手。我另写程序、换了基重解：并成一列，最好 111.2744；两列原样都留，最好 111.2149 [C05]。他的区间与我的一致 [C06]。
- **可是分量要看清：** 58 毫米的缺口里，定义只占 0.06，其余全是证法太松 [N02]。窗一多，定义那一份就更小：200 个窗平均 0.015 毫米，3,200 个窗 0.001 [C07][C08]。
- **真正会改胜负的是另一种情形，他没有写到。** 他说“用尺度网格的精确比交叉相乘来判”，没有说是纸上的数还是存下来的数。0.1 比 0.5、0.3 比 1.5，纸上相等，存成双精度数不相等；八乘八的网格里这样的配对有 8 组 [C09]。照存数判，两列都留，它们差的那点尾数随折变号，等于替对手放开一部分按折配的权重，多赚 1.19 毫米，3,200 个窗也不缩小 [C03]。所以附页写明按十进制算 [N01]。
- AutoBot 三颗的比值各有 3、2、4 种 [C10]，用不上合并；另外三格没有存选中的参数 [C11]，重算才知道 [N02]。

## 第二处：没有供窗的窗

- 他的两窗例，手算与枚举都是 0.5 毫米 [C12]。随机造 400 截窗，三成没有供窗：拿整截的 W₂ − V 去卡，一次也没越过；拿“只换菜单”去卡，392 次越过 [C13]。所以性质 33、34、35 写含糊了，正确的程序也会被叫停 [N02]。
- 真实格里：NDPNet 3,247 个窗全有供窗 [C04]；AutoBot 五折训练窗里有供窗分数的加起来是 19,888，等于 4,972 的四倍 [C14][C15][C16][C17][C18][C19][N02]。另外两格是推断，没有直接核到 [N03]。

## 近邻与条件平均

- 他用两组独立重抽从两头夹，这个办法比我的好：我那个 5.83 是单边的，偏大。方差界、Cantelli 那一步我重推过，对 [N02]。
- 他的区间是 4.64 到 6.51 [C20]。我把重抽加到 3,000 与 12,000 次，另用一套随机数，得 5.65 到 5.76；这里的方差是用重抽估的 [C21]。F − V 3.06，差得远，不加近邻，这件事了结 [N02]。

## 其余各条

| 他说的 | 核对 | 怎么办 |
|---|---|---|
| 训练拟合别套用去重规则 | 对，手算 0.5 与 1 [N02] | 第十六版本来就写“只核，不改它的定义”，不用动 [N01] |
| 样本里没有重样，不等于总体很少重样 | 对 [N02] | 小标题照改，在附页 [N01] |
| “新动作、瞄准、净收益”三数分四种读法 | 与第十六版第四节四一致 [N02] | 收。末一种别写“决策价值”，写“替换有直接修正给不出的那部分好处”：看着答案调的是对手，不是替换 [N01] |
| 模型之间要直接比 | 同意 [N01] | 另立，不挡签字 [N01] |

## 往下走：一条建议

**签完就让执行方写程序、在造的真值上把全链跑通，不等四格的站上补证** [N01]。

- **现在的样子：** 统筹 12 月 27 日的核收写，四格五臂都缺“整列位移已存或能确定恢复”的证据，组合与几张表都没有排进计算 [C22]。
- **可是设计不靠存下的位移。** 第五版写了：重算旧臂时会再算出来，存下即可，不多读真值 [C23]；认身份，靠重算的逐窗增量与首读私表逐窗相等 [C24]。所以补证与写程序没有先后之分 [N02]。
- 作用：机制这部分从设计变成能跑的程序。会改什么：站上一通，就能走放行。花费：一个执行会话，不占卡、不读真值，天数我估不准 [N02]。不做会丢：补证拖几天，机制表就晚几天，而论文截止是死的 [N02]。
- 要先读的门：学生过不过造数世界，补充 02 早就写了，过不了，学生那几行都不读 [N02]。这一项现在就能试 [N01]。

## 没有核到的

- 另外三格选中的参数；另外两格有没有缺供窗的窗 [N03]。
- 他用 128 与 256 次重抽的那份程序，我读了，没有重跑 [N03]。

封存判断不变 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 现行版 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍是现行版 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\r16_review_1228_01\REVIEW_R16_20261228.md | a75a68edb422ad6e56ca592d7abf08b2792c9420856135949f669a4ef1442a53
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C03 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 11 | contains "3200 windows, 10 sets: keeping both stored columns wins 1.192 mm on average"
C04 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 252 | contains "I4B_MENU NDPNet replaceable=3247 with_donor=3247 without_donor=0"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 3 | contains "one column for the pair, best error between 111.2744 and 111.2744 mm; both stored columns, between 111.2149 and 111.2149 mm"
C06 | line | T5\cl_mainline_private_20261226\r16_review_1228_01\records\review_axis_r2.txt | 17 | contains "verified [lower, upper] 111.21494610518496 111.21494637977484"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 6 | contains "200 windows, 20 sets: difference 0.0151 mm on average"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 8 | contains "3200 windows, 20 sets: difference 0.0011 mm on average"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 1 | contains "8 of them have two ratios as stored doubles, such as 0.1/0.5 and 0.3/1.5"
C10 | line | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 94 | contains "逐颗的尺度比却分别有 3、2、4 种"
C11 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 44 | contains "其余三格“没存”"
C12 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 12 | contains "what is left 0.50; donors in both: 0.00"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 13 | contains "over the whole slice 0 times; above the change counted where there is a donor 392 times"
C14 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 140 | contains "F0 S_size=3994"
C15 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 145 | contains "F0 S_size=3916"
C16 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 150 | contains "F0 S_size=4015"
C17 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 155 | contains "F0 S_size=3987"
C18 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 160 | contains "F0 S_size=3976"
C19 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 161 | contains "F0=4972 M1=2031"
C20 | line | T5\cl_mainline_private_20261226\r16_review_1228_01\records\mc_direction.txt | 11 | contains "MC only joint nominal .975 interval 4.6407373717104 6.506193393824548"
C21 | line | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 14 | contains "from 5.653 to 5.759 mm"
C22 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md | 5 | contains "四格五臂均缺证明整列位移已存或可以从已核输入确定恢复的证据。组合、七代表和实际量表均未排入计算"
C23 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 72 | contains "重算旧臂时会再算出来，存下即可，不多读真值"
C24 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 88 | contains "与首读私表逐窗相等，容差沿首读登记的"
N01 | nocode | 本件的判断、分工与建议，等负责人定
N02 | nocode | 本文的手算、推导与读法
N03 | nocode | 没有核到的，照实列
```
