# 判断件：Codex 对补充 03 第七版的审阅

Tier 1 - 判错会留下一条能被造例推翻的判据，或把能答的归因白白删掉；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 18:13，主线总表（二）（Claude 对话）。对象：他的审阅稿 [C01]。不含 DenseTNT 与 MTR 的数 [N01]。

## 结论

**他的两个反例都对。拆半撤掉，斜率一起撤掉。归因不撤，换成记账：先扣对手的欠账，剩下的才算换对象的。** [N01]

- 第一个反例正是我在第七版里写明的改版条件 [C02]。我另走一条路重算，数相同 [C03][C04]；自己的程序也复现 [N02]。
- 他保留的那条上界，我推广成一句对任何方案、任何一族对手都成立的话：好处 ≤ 对手的欠账 + 换对象的瞄准量。D ≤ g 是它的特例 [N01]。
- **与他不同的一处。** 他只留按折对照 [C05]。我加回五折共用一套的那一档，拿它主读 [N01]。这一档他自己两次建议过 [C06][C07]，是我在第六版删掉的 [C08]。
- 他说本轮可以收束 [C09]。同意，第八版就是收束版 [N01]。

## 逐条

| Codex 说的 | 核对 | 我的处理 | 否掉的另一种做法 |
|---|---|---|---|
| 四个版本逐行相同、真实斜率为零，拆半规则 300 批全判正 [C10] | 成立。枚举得 0.877007，与他相同 [C03]；我的程序、我的抽号，80 批全判正 [N02] | 拆半撤掉 [N01] | 换第八种重抽法：毛病在谷底的形状，不在重抽 [N01] |
| 版本不同时，训练窗再多也差 0.907977 [C11] | 成立，手算与程序都相同 [C04]。拆半只取走两个版本的训练行，打分仍用四个版本 [N01] | 记账表只用部署那一档的列，不再有几个版本 [N01] | 照他的办法固定版本份额再减半：修得好这一例，修不好上一例，他也这么说 [C12] |
| 从最好的直接修正出发，上界全程成立 [C13] | 成立 [N01] | 收，并推广到任何方案 [N01] | — |
| 同时受两个量限制的那个式子 [C14] | 成立。后一半就是“欠账 + 瞄准量” [N01] | 收后一半；前一半是斜率，不用 [N01] | 两半都报：斜率 0.885 旁边放着 −0.084，读者会记住前一个 [N01] |
| 部署档上的一串不等式：左端大于零，就证明胜过本批最优重配 [C15] | 成立 [N01] | 收，就是按折那一档，只报点值 [N01] | 只留这一档：甲过的仿真格里，它答得出的只有 50 批里 17 批、135 批里 61 批、198 批里 182 批；共用那一档是 50、134、198 批 [N02] |
| 表一留四折配权的实测斜率，作描述 [C16] | — | 不收，整个删掉 [N01] | 留作描述：要多一整套配权，而它与能赚多少可以差三十倍 [N02]。说不清用处的数，不放进论文 [N01] |
| 三折档的斜率不能解释部署档的甲 [C17] | 成立 [N01] | 收 [N01] | — |
| 两处引用不足以证明存档里已有全部成品列 [C18] | 成立 [N01] | 第八版不再要额外的列，只用补充 02 本来就要的。那几列在不在，请执行方登记时第一步核 [N01] | — |
| 甲过而按折下界未过：分不清是本窗方向、约束放松，还是少付配权代价 [C19] | 按折那一档分不清，共用那一档大半分得清。造数：S 是直接修正反号（约束放松），甲过 26 批，追不回为正 0 批；S 是直接修正的拼凑，甲过 7 批，追不回为正 0 批 [N02] | 写进第八版的读法 [N01] | 照他的写法只说“未能区分”：审稿人最先问的那一句就没有答案 [N01] |

## 两处我自己加的

**一，下端逐套赢过。** 要写“没有哪一套权重追得上”，零假设是“有一套追得上”。对每一套都单独作 95% 配对检验，全过才否掉它，错误率不超过单套的水平；这是交并检验 [N01]。对手名单取每次重抽里重调出来的那些权重：谷底越平，它们散得越开，正好把两头都占到 [N01]。
- 平谷底、没有新方向的世界，300 批，名义 7.5 批：只跟最好的那一套比，误判 18 批；逐套赢过，8 批 [N02]。
- 真好处 1.2 毫米：旧办法（每抽重调后直接取分位）200 批分出 24 批，逐套赢过 50 批 [N02]。旧办法保守，是因为对手看答案的便宜算了两遍 [N01]。

**二，为什么主读共用一套。** 用大样本算出总体最好的权重，对手真正的欠账是 0.20 毫米；共用一套追回 0.48，按折各一套追回 1.55 [N02]。后者八成七是贴答案贴出来的 [N02]。换算成误差的比例，共用一套约 0.28%，按折各一套约 0.91% [N02]。Wayformer 上 S 减 CG 约是原生误差的 0.66% [C23][N01]，正好夹在中间：只留按折那一档，这一格多半答不出（推断） [N01]。

共用那一档有一个已知的漏洞：S 若只是某一路直接修正换了折间的尺度，它也为正（他的五折例，+0.0545 对 −0.0014） [C20]。读法里写明了限定。造数里让直接修正的倍率逐折乱跳，S 只抄先验，300 批里甲过 17 批，追不回为正 0 批；S 的倍率也跟着跳，200 批里追不回为正 0 批 [N02]。折与折之间正负号反过来的世界会漏：300 批里漏 113 批 [N02]。所以按折那一档要留着 [N01]。

## 我的错

1. 拆半只在偏差与训练窗数成反比时成立。条件我写了，却只在光滑的谷底里找反例：1,600 个随机小世界、18 个最坏角落，都是同一类 [C21][N01]。他改从谷底的形状下手，就找到了 [N01]。
2. 第七版说“同一组模型，配权的窗和打分的窗就同分布” [C22]。只对了一半：拆半时取走了两个版本，打分没有 [N01]。
3. 第六版删掉强对照，因为它当检验几乎分不出：第四版的造数里，8 个弱信号世界它分出 0 个 [C24]。是我用错了它：它该拿来记账 [N01]。绕了两版才回来 [N01]。
4. 这一轮的头一稿，让共用的对手把“底”那一列也配成负的，答案就从折间漏进来，误差 165.71，几乎等于按折各配的 165.40；改成不许为负，是 166.90 [N02]。第八版性质 25 专拦这个 [N01]。

## 没核的

- 真实四格一个数都没有，要等第二次读真值 [N01]。
- 约 16 分钟一格是按全尺寸造数量的，不是实测 [N02]。
- 查到两篇出处的条目：Berger 1982（交并检验）、Mak 等 1999（用样本最优估离最优还差多少） [N03]。内容是凭记忆说的，没有读原文；写论文前要读 [N01]。
- 真实四格的谷底有多平，没有量 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md 本件判的就是它 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md 早已作废，只作出处 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r4_THREE_TABLES.md 早已作废，只作出处 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 186871a1953bfa6cbf93fa31b41672bbe3b3d461573837d6d4e45237e8f84094
C02 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md | 142 | contains "新方向为零、而误判明显高于名义值"
C03 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 3 | contains "halving rule 0.877007, truth 0"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 5 | contains "halving rule 0.907977 with endless windows, truth 0"
C05 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 8 | contains "保留补充 02 甲行与第七版按折对照"
C06 | line | T5\cl_mainline_private_20261226\dg_r3_review_1227_01\STRONG_COMPARATOR_REVIEW_20261227.md | 26 | contains "建议同排甲、可挽回量、强对照"
C07 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 107 | contains "建议保留强对照的三数"
C08 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md | 20 | contains "跨折共用的“强对照”和“可挽回量”删去"
C09 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 8 | contains "本轮可以收束"
C10 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 71 | contains "300 批全判正"
C11 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 84 | contains "即使每折数据无限"
C12 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 87 | contains "修不掉第三节的同版本反例"
C13 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 28 | contains "你对最优起点的纠正成立"
C14 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 38 | contains "min"
C15 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 97 | contains "就同时证明这批评价窗上两件事"
C16 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 8 | contains "沿让位路径的实测斜率"
C17 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 106 | contains "为什么不能跨档归因"
C18 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 113 | contains "不足以证明四格现存文件已经保有所有成品列"
C19 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\REVIEW_SPLIT_SLOPE_20261227.md | 103 | contains "未能区分"
C20 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 15 | contains "left over against one common set 0.05445, against one set per fold -0.00137"
C21 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md | 74 | contains "18 个世界"
C22 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md | 65 | contains "来自同一个分布"
C23 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C24 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r4_THREE_TABLES.md | 63 | contains "0 个"
N01 | nocode | 我的判断、推导、处理与定级
N02 | nocode | Claude Science 运行，都是造数，不是实测：run_ts9j6xjf8h28r05p0pvz5r0p6m、run_w5rfhy2f0ghsmt3hygjfnfcs0r、run_f6fmq2ptbjhft610v76vjcpa9d、run_74qz4kj53tmafyafgz4yfmnq54 与 run_z0ggsjmjwrtqj2vhjh5b614t5k（倍率逐折乱跳）、run_ds7nbvemdv0ejfgcfqgm09x3yr（正负号逐折相反）、run_nex42jceywskr64nkz757bprye（答案从折间漏进来）、run_5z7dmac2fg0wknd9rdyr49tvar（用时）、run_d44y49zabyb13sra4k792naa5q（占误差的比例）
N03 | nocode | OpenAlex 查到的条目：10.1080/00401706.1982.10487790、10.1016/s0167-6377(98)00054-6，题名、作者、年份相符
```
