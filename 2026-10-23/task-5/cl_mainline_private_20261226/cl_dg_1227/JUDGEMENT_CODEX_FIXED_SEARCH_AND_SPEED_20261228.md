# 判 Codex 的固定搜索次数与对象数车速意见

Tier 1 - 若错，会把误差尺度的差别写成模型的可选空间，或把拥挤与车速混写；都可用已存汇总重算 [N01]。
Action: none

写于 2026-12-28 13:29，主线总表（二）（Claude 对话）。对象：Codex 的审阅稿 [C01]。不碰标签，不含 DenseTNT 与 MTR 的数 [N01]。

## 一　算术都对，结论要多除一步

- 下界 40.31、各速度档的计数范围、14.54%，我另写程序重算，都相同 [C20][C19][C09]。
- **少的一步是误差尺度。** 毫米数跟着原生误差走。三个模型在各自可替换窗上的原生误差是 229.2、362.7、251.9 [C03][C04][C05]。抽 15 条择优是 34.8、55.7、41.4 [C06][C07][C08]。两者相除，是 15.2%、15.4%、16.5%（次序 NDPNet、AutoBot、Wayformer）。毫米数最大最小相差 1.60 倍，除过之后相差 1.08 倍 [C10]。
- 限制：AutoBot 的分母与分子是它自己的 4,972 窗，另两格是 3,247 窗；比值是均值之比，没有带 [N02]。
- 整份菜单时，AutoBot 的占比 24.4% 反而最低。它在共同窗上的原生误差没有印过；要高过 NDPNet 的占比，共同窗上的误差须低于 315.5 毫米 [C11]。
- 所以“固定搜索次数后，模型之间仍有相当大的差异”只对毫米成立。论文若写这一句，须同时给占原生误差的比例。更像的读法是：在相同搜索次数下，三个模型的事后空间占各自误差的份额接近。这是假说，等共同窗的数 [N02]。

## 二　菜单翻倍

- 他的反例成立，我撤回“约高一成”。按他的单一菜单长度 930 与抽样上界增幅随条数递减的性质，五个均值能定的是：由一半到整份，至多多 31.4%，也可以不增 [C12]。
- 仍可说的是平均：NDPNet 从 15 条到平均菜单，每翻一倍平均多 5.20 毫米 [C13]。它不等于最后一倍的增量。

## 三　拥挤与车速

- 他的反例在数学上成立。但反例里中速档的 S 减 N6 设成 −4.88 [C23][C22]，已交分层表里 NDPNet 的 v3 到 v5 合起来是 +1.12 [C14]。它说明边际定不了答案，不说明真实数据里会这样。
- 对 N6，两个模型的低速效应方向相反：AutoBot 最低三层是 −1.13，其余七层合起来是 +2.52 [C15]；NDPNet 最低三层更高 [C14]。单靠“拥挤的场景慢车多”，解释不了两格都是大档高。中速与高速怎样分布还不知道，所以不能排除车速 [C16]。
- 对主对照 CG(F0) 则相反：AutoBot 的 S 减 CG(F0) 几乎全在最低三层。慢车每多十个百分点，均值约多 0.9 毫米 [C21]。所以主对照这一行必须控制车速，两个对照都要报 [N02]。
- 三格合成一个数比逐格读更有希望。等权平均是 2.30 毫米；若三格误差互不相关，带是 [0.19, 4.41] [C17]；相关 0.6 时是 [−0.60, 5.21] [C18]。真实相关要用同一张重抽表算。我们量过交叉拟合的带偏窄 1.1 到 1.6 倍 [C34]，所以多半仍分不开 [N02]。

## 四　真实计数还没有，有一条短路

- 28D 与 28E 交的都是造数验收。28D 写明真实范围表仍缺签收与历史入口 [C24]；28E 写明是本机合成验收，没有打开实物 [C25][C26]。
- WOMD 这几张表不必等新接口。12-26 已跑过的 b2_item4b_01.py 逐窗读名册与窗外对象的个数 [C27]，也读五千八百五十八窗的车速 [C28][C33]，全程 80.5 秒 [C30]，守卫不开真值与标签 [C29][C31]。
- 车速是窗的属性：NDPNet 与 AutoBot 两处来源逐窗相同 [C32]。拿它给 Wayformer 的窗分档作描述，不需要 Wayformer 自己的速度入口。它不能证明 Wayformer 拟合时的分层，那一条停点照旧 [N02]。
- 28D 的距离、急刹、急转等动态量不在这条短路里，照原单 [N02]。

## 五　建议：一次小程序，四张表

- **作用**：回答施教授问的场景复杂度，并定下第一节那句话怎么写 [N02]。
- **做什么**：在原程序上加汇总，旧行照旧重现。表一，对象数档乘车速三档的窗数，超过 31 的再拆三段。表二，共同窗与各对象数档的 E、H、抽 1、3、7、15 条，以及它们占 E 的比例和配对带。表三，同一车速档内 S 减 CG(F0)、S 减 N6，大档减小档，再按共同的车速分布合并。表四，三格等权平均，用同一张重抽表。DenseTNT 的数留在受限文件 [N02]。
- **会改什么**：表四在控制车速后带在零以上，论文写拥挤场景里查候选多得益；带跨零，写同向、没有分出；反号，撤掉这一句。表二决定跨模型那句用毫米还是用比例 [N02]。
- **花费**：改一个程序，处理器上几分钟，不占卡，不开标签 [N02]。
- **不做会丢**：场景复杂度只剩计数，没有收益；跨模型上界会被问是不是误差大造成的 [N02]。
- 都标事后描述，不改登记的主读 [N02]。

## 六　没核到的

- 三格误差的真实相关、AutoBot 共同窗的原生误差、超过 31 个对象以内各段的车速构成：现有汇总里没有 [N02]。
- nuPlan 开发集能否照同样做法换一批场景再看：没查存了哪些逐窗量 [N02]。

SUPERSEDED-OK MENU_BUDGET_AND_SPEED_20261228.md 本件所判
SUPERSEDED-OK JUDGEMENT_CODEX_BUDGET_AND_MENU_20261228.md 上一份，本件更正其菜单翻倍一句 [C02]

```claims
C01 | sha | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\MENU_BUDGET_AND_SPEED_20261228.md | 7986049ba56735014d7dfe11e3ed62daf642929347426ea40ae452b21cb2fb3d
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_BUDGET_AND_MENU_20261228.md | 2822bf949c9e496cb870167cf4a82edad764e49b39e52936fb2a22ead8d3b985
C03 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 114 | contains "229.239 [219.727, 239.033]"
C04 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 116 | contains "362.704 [350.322, 375.317]"
C05 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 118 | contains "251.879 [241.710, 262.147]"
C06 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 144 | contains "34.832 [33.180, 36.551]"
C07 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 146 | contains "55.728 [53.373, 58.109]"
C08 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 148 | contains "41.428 [39.335, 43.609]"
C09 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.py | f01b4c28565b15df273758ecc754c8d96123d81069d2262148912bb3b01443b2
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 11 | contains "m=15   max/min in mm 1.600   max/min as share 1.082"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 15 | contains "needs E_common < 315.5"
C12 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 24 | contains "largest last-doubling gain % 31.4"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 25 | contains "NDPNet: mean gain per doubling between 15 and the mean menu 5.20 mm"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 31 | contains "v3-v5 1.117"
C15 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 33 | contains "lowest three -1.128"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 36 | contains "speed mix alone could reach 2.02"
C17 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 48 | contains "equal weights  corr 0: 2.30 [0.19, 4.41]"
C18 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 50 | contains "equal weights  corr 0.6: 2.30 [-0.60, 5.21]"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 59 | contains "fast (1041, 1305) slow (1219, 1288)"
C20 | line | T5\cl_mainline_private_20261226\cl_dg_1227\scale_and_mix_check.txt | 61 | contains "AutoBot lower bound at 15 draws 40.3145"
C21 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\main_comparator_mix.txt | 7eb9f552d23f1ff8038d355177dfd11f386b0c9f6c609ac8609b7bc1fb15827c
C22 | line | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\examples.txt | 13 | contains "standardized high-low 0.14118408556283746"
C23 | line | T5\cl_mainline_private_20261226\budget_and_menu_1228_03\records\examples.txt | 12 | contains "[ 1.39512579 -4.88071937  4.29652962]"
C24 | line | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 8 | contains "真实范围表仍缺逐格签收和可用的历史入口"
C25 | line | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 21 | contains "以下均是本机合成验收"
C26 | line | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 17 | contains "没有为此打开实物"
C27 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 280 | contains "l, n = len(d['outside']), len(d['slots']) - 1"
C28 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 1052 | contains "k31 = read_k31(K31, K31_SHA)"
C29 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 50 | contains "ledger file is opened (audit hook)"
C30 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 198 | contains "DONE seconds 80.5"
C31 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 199 | contains "truth_word_paths=0 journal_paths=0 stream_paths=0"
C32 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 86 | contains "windows=5858 equal=5858 max_abs_diff=0.0"
C33 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 1057 | contains "print('I4B_K31 windows="
C34 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 198 | contains "点值的散布是带内标准误的 1.1 到 1.6 倍"
N01 | nocode | 本件的性质与范围声明
N02 | nocode | 本件的判断、推断、限制与建议
```
