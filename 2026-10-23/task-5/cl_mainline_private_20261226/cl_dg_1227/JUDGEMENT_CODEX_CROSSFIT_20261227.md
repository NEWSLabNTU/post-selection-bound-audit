# 判断件：Codex 对补充 03 第五版、对交叉拟合的两份审阅

Tier 1 - 判错会把“对手没调好”写成换对象的功劳，或把能证明的功劳丢掉；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 15:21，主线总表（二）（Claude 对话）。对象：两份审阅 [C01][C02]。不含 DenseTNT 与 MTR 的数 [N01]。

## 结论

**他的反例对，第五版的判法作废。他给的替代，我只收一半。** [N01]

- 反例我照他的抽号重算，逐项相同：总体没有方向，300 批里两条带误判 265 与 262 批 [C03][C04][N02]。
- 第一稿建议把斜率降成“本批的稳定性描述” [C05]。没有方向时，这个斜率自己约一半批次为正，写成描述几乎不含信息 [N02]。
- 第二稿建议让按折对照来排除“对手没调好” [C06]。它扣掉的是真正没配好的五倍；造数里 S 真有好处的 900 批，它为正的有 3 批 [N02]。拿它当裁判，几乎等于事先写定“分不出” [N01]。
- **我的换法：让直接修正先学会给 S 让位，再量剩下的方向；另加一行公平的误差对照。** 他的两个反例降到 1 批与 1 批，分辨力与第五版相当 [N02]。补充 03 出第六版 [N01]。

## 他错过的那一步

他说换折以后仍误判 96 与 94 批 [C07]，而且换成无限多新窗，平均仍虚高 1.416 [C08]。都对，我逐项枚举得同一个数 [N02]。原因是两样东西混在一起 [N01]：

- S 里直接修正自己能走的那一截。他扣过，用的是事先写定的系数；训练出来的起点一偏，该扣多少也跟着变，写死的系数跟不上 [C09][N01]。
- 真正属于 S 的那一截 [N01]。

把“该扣多少”也放到训练折上学，等于拿两套都老老实实训练出来的规则相比：一套不加 S，一套加一点点 S 并让直接修正重配 [N01]。两边都付配权的代价，相减抵掉大半；剩下的虚高是“代价随 S 变了多少”，在他的世界里是 0.258，而这个量自己的起伏约 1.8 [N02]。

## 逐条

| Codex 说的 | 核对 | 我的处理 | 否掉的另一种做法 |
|---|---|---|---|
| 两条带在没有方向的世界误判 265 批，斜率为 −0.5 时仍有 196 批 [C03] | 成立，重算相同 [N02] | 第五版的判法作废，换成 Z [N01] | 只给第五版加一道“重抽均值偏离点值”的检查：他的反例拦得下，S 再带 3 毫米自己的噪声，三道一起用仍误判 25 批 [N02] |
| 斜率没有“对手越强结论越硬”的单调性 [C10] | 成立。手例 −0.707 翻成 +1 [N02] | **第五版第 17 行那句话是错的** [C11][N01] | — |
| 列内积小，不能当下界可行的证明 [C12] | 成立。先投影再缩放，他的例子差距从 4e-9 变成 39.5，拒得掉；普通题目最大差距 1.9e-7 毫米 [N02] | 收进性质 24 [N01] | — |
| 有限步按共同倍数报 [C13] | 数学对 [N01] | 不收，连“真能赚多少”一起删：它看着评价窗选步长，毫米数甲行已经有 [N01] | 两行都报：读者要多记一个口径，没有多出证据 [N01] |
| Z ± √(2Mδ) 的界 [C14] | 推导对 [N01] | 不进正文。他自己的例子里扣项约 4.07，比要证的 3.037 还大 [C15] | 拿它判方向：几乎不会过 [N01] |
| 训练行要用嵌套特征，不能拿折外成品凑 [C16] | 对 [N01] | 第六版写明 [N01] | — |
| 按折对照为正时，正向结论保守 [C17] | 对；正因为保守，它几乎不会为正 [N02] | 留作最严的一行，另加公平对照 [N01] | — |

## 公平对照从哪来

五折里，配权用四份窗，评价一份窗。没配好的代价与窗数成反比：训练折配出来的是 q ÷ 4，看着一份窗答案配白捡 q [N01]。所以 B_c − R_F 里真没配好的占五分之一，最好的直接修正估成（4·B_c + R_F）÷ 5 [N01]。造数里真值已知，估值减真值在 −0.005 到 +0.021 毫米之间，误差约 0.02 [N02]。直接修正与“底加本窗”真打平时，300 批为正 7 批，名义 7.5 批 [N02]。

## MTR 那一节

- 汇总给不出 S 减 CG、清点请求对它的回答是写死的：与我 13:54 的便条一致 [C18][C19]。
- 首行程序先算完全部臂才返回 [C20]：属实。余臂若在现场出错或太慢，就把首行单独先算；现在不为它重写 [N01]。
- CG 那一列还要独立核一遍 [C21]：同意，便条第一条补的就是它。现有反例换的是 S 与 N6 [C22]，还缺 C 与 CG 对调的 [N01]。
- 便条第二条，执行岗的合成验收已经覆盖大半：两万次重抽逐次比过，差为零 [C23]。现场比一个数就行 [N01]。
- 速度单仍冻结，统筹写明不重跑 [C24]。便条第五节是请统筹改这个处置，统筹没答复以前不动，也不挡首行 [N01]。
- 普通带为正，不等于同时带为正 [C25]：同意，第二版本来就要求两种都报 [N01]。

## 我的错

1. 第五版写“放开符号，对手只会更强，结论只会更硬” [C11]。对误差成立，对方向不成立 [N01]。
2. 上一轮我说“比误差会遇到这个两难，比方向不会” [C26]。方向照样会：谷底平的时候，配偏的起点会造出方向 [N01]。
3. “重抽均值偏离点值”这个信号，上一轮我见过，嫌要另定一条线没有用 [C27]。他的反例里它会报警：点值平均落在自己重抽的第 9 百分位 [N02]。
4. 我试过的六个世界里，没有“谷底很平”这一类 [N01]。

## 没核的

- 真实模型上这些量都没有数，要等第二次读真值 [N01]。
- 真实四格的谷底有多平，没有量 [N01]。一条间接线索：AutoBot 的 C(F0) 尺度 15 折里有 14 折选同一个 [C28][N01]。
- 方向那一行在 22 个没有方向的造数世界里量过误判，最高的一个是 300 批 12 批（名义 7.5）；这不等于所有世界 [N02]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r5_THREE_TABLES.md 本件判的就是它 [N01]
SUPERSEDED-OK JUDGEMENT_CODEX_ASTAR_20261227.md 上一轮的判断件，引它的错 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\SIGNED_BANDS_REVIEW_20261227.md | 3b1c1acde5922fdf05f18a0a957874ea5942266918c1f38fa16703a32c6d7714
C02 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | e6512f7c3be54e577d07f2d1fe76ea1db4a99492e70cc6a0bc1913b77c230b2b
C03 | line | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\SIGNED_BANDS_REVIEW_20261227.md | 5 | contains "仍有 196 批判正"
C04 | line | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\SIGNED_BANDS_REVIEW_20261227.md | 94 | contains "都给出 262 批"
C05 | line | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\SIGNED_BANDS_REVIEW_20261227.md | 122 | contains "重新配权后斜率的稳定性"
C06 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 118 | contains "按块事后重配仍没有追平"
C07 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 5 | contains "双带判正从 265、262 批降到 96、94 批"
C08 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 61 | contains "+1.416 mm"
C09 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 40 | contains "可复制部分"
C10 | line | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\SIGNED_BANDS_REVIEW_20261227.md | 31 | contains "斜率没有同样的单调性"
C11 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r5_THREE_TABLES.md | 17 | contains "对手只会更强，结论只会更硬"
C12 | line | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\SIGNED_BANDS_REVIEW_20261227.md | 107 | contains "13.588 mm"
C13 | line | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\SIGNED_BANDS_REVIEW_20261227.md | 123 | contains "按所列共同倍数走一步"
C14 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 104 | contains "带权柯西不等式"
C15 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 106 | contains "扣项约 4.07"
C16 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 112 | contains "直接拿普通折外文件"
C17 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 114 | contains "要求比与该固定对手比较更苛刻"
C18 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 127 | contains "写死为未从登记字段识别"
C19 | line | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227.md | 13 | contains "返回值是写死的"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 122 | contains "pair_vectors(rows,M,arms)"
C21 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 131 | contains "即便换错 CG 仍能完全一致"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\check_first27.txt | 30 | contains "column map exchanged"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\FIRST_PAIR_HANDOFF_27.md | 20 | contains "逐次对照两万次配对均值无差"
C24 | line | T5\cl_mainline_coord_resume_20261226\takeover\START_INVENTORY_S_CG_20261227.md | 5 | contains "该单继续冻结"
C25 | line | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\CROSSFIT_AND_COMPARATOR_20261227.md | 137 | contains "还要等实有臂族的同时带"
C26 | line | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_STRONG_COMPARATOR_20261227.md | 25 | contains "比方向不会"
C27 | line | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_ASTAR_20261227.md | 23 | contains "看重抽均值偏离点值多少"
C28 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
N01 | nocode | 我的判断、处理与自认的错
N02 | nocode | Claude Science：run_m2vf9pfb8aqrgnp99pc7xg1yw9（重算他的 265、262、196）、run_a2tsh08rkd2r5rv7yhs87z7fcw（十种谷底形状）、run_6vfap1zq4dg5v6y4cgf4w7890z（S 另带自己的噪声）、run_fn25m86sxehc0v0r83rab8183a（上一轮六个世界）、run_50zbk7ackpdw9gkvzc7zkcsnjr（仿真实格，无方向 300 批、有方向各 100 批）、run_4jyrcm91wt9nj82qq6gf1r981n（训练行特征更粗，跑到一半由我停下，已印出的四段有效）、run_yhamjgaa9r78t7nhy43pkt29jk（训练行特征粗得更多）、run_k9e25h6e02atsnfvba8pxg9j3g（公平对照）、run_sydqk5dev80x5wb0j67mt9ewcd（仿真实格的尺寸）、run_9jy4dex5d7dvebsnv7q7sfg21p（逐项枚举）、run_cdsdb6yp6z5rf5h9tnyzjek50r（手例与夹界 6,000 例）、run_15q95eeq7a51ypreexhc7ns3je 与 run_bcf0x5vqb48ew84hw266yzsxnk（可行下界）、run_q123ptantfj81x77vqtk73xz7m（用时）；都是造数或手例，不是实测
```
