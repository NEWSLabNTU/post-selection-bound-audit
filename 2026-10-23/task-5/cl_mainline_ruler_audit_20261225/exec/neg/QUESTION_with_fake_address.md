# Audit request: are the compared quantities measured with the same ruler?

You are an independent reviewer from a different model family. Materials A–F follow this request verbatim. A is an internal results board for a research paper on auditing hindsight agent selection in trajectory prediction; B is a one-page statement of the research logic; C, D, E are frozen analysis contracts/registrations that define the quantities; F is an internal note on one comparability gap that is already known.

## Why we ask

The project owner suspects a recurring design flaw: quantities that the board places side by side, or divides by one another, may not share the same baseline, action set, window population, weighting or tuning. One instance is known and documented in F: the hindsight bound H is taken from the native prediction over the raw replacement menu, while the realised gains W1, W2 and W4 are measured from the calibrated prediction C. Do not spend effort re-deriving that instance. We need to know where else this happens and what it does to the readings.

## What to do

1. List every quantitative comparison, ratio, ranking or juxtaposition that A makes or invites: across models, across datasets, across arms within a model, and between a bound and a realised gain. Include table rows that put models in adjacent columns, the five conclusions, the "can write / cannot write" table and the proposed abstract sentence.
2. For each, determine from C, D, E (cite material and line or table row) whether the two sides agree on each of these dimensions. Mark each as same, different, or cannot be determined from the materials:
   - origin or baseline the gain is measured from;
   - action set (what may be chosen or applied; whether abstention, deletion or continuous corrections are included; number of actions per window);
   - window population and denominator, including what value the quantity takes on windows with no legal replacement;
   - weighting (scene-equal, day-equal or other);
   - information and feature view, and what each arm is free to tune;
   - whether thresholds and gates are absolute or relative to the model's own error scale;
   - seed aggregation and which seeds count;
   - uncertainty method and level;
   - anything else you find that makes the two sides non-comparable.
3. For each comparison give: whether the board's reading is unaffected, needs restating, or is not supported; the smallest additional number or conversion that would restore comparability; and whether that number can be obtained without reading labels again, given what the materials say is stored.
4. List the definitions you could not determine. The AutoBot and Wayformer WOMD analyses follow an earlier addendum (called A04 in C) that is not attached; say where your judgement depends on it.
5. For each of the board's five conclusions and for the abstract sentence, say whether it survives this audit as written, and if not, give a rewording that stays within the evidence.
6. Add any comparability problem or check that you think we have not considered.

## How to answer

- Be concrete and cite lines. Separate what the materials establish from what you infer.
- Do not assume the board is right, and do not assume it is wrong.
- State your confidence for each verdict.
- Numbers from one model (DenseTNT) are internal and must not be repeated outside this answer.
===== Material A =====
# 论文主线总表（五）　加入 DenseTNT 之后

Tier 1 - 若读法有误，会把一个模型的结果写成普遍规律。可从所列汇总原件重算恢复。
Action: none

2026 年 12 月 22 日，台北。Claude 对话接续「主线总表（二）」写成，负责人内部研究稿。接[总表（四）](../cl_mainline_five_models_20261222/MAINLINE_BOARD_FIVE_20261222.md)，旧版不动。DenseTNT 数值只用负责人批准给本总表的汇总副本，本稿与该副本同级保护，不外发。没有连服务器，没有读标签、逐窗文件或私表。改善为正，单位 mm。方括号里 C 加编号指文末原件。〔[C01][C02][C10]〕

## 1　结论

1. **换对象相对直接修正的优势不能跨架构推广。** W2（S 减 N6）在 Wayformer WOMD 为 +1.445，AutoBot WOMD 为 +1.209 且带含零，AutoBot nuPlan 留出为 +3.794，DenseTNT WOMD 为 **−3.739 [−5.182, −2.301]**，三颗都为负。〔[C03][C04]〕
2. **在 DenseTNT 上，S 的合并点值低于全部十条同先验直接修正。** 在 AutoBot 和 Wayformer 的 WOMD 表上，它高于全部十条。所以这次变号不取决于恰好选了 N6 作对照。〔[C03]，§3〕
3. **一个普通的线性残差修正，超过了整张单换菜单的事后最好。** DenseTNT 上，校准加 C(F0) 比原生改善 52.335，而看过未来再选换谁，平均只改善 36.660。三颗点值同向。另两个模型没有这个现象。〔[C03]，§5〕
4. **四格里重复出现的是另一件事。** 把本窗误差换成别的窗的误差再重新择优，仍能得到真实事后空间的 73% 到 79%。WOMD 三个模型的赢家动作搬到另一颗种子后，平均留下 11% 到 41%。〔[C03][C05][C06]〕
5. **论文重心随之调整。** 主张放在“事后空间不能当作选择价值的证据”，“换对象胜过直接修正”改为按架构报告的结果。这支持审计论文，不支持把 S 当方法来推。

## 2　八格现状

|模型|WOMD|nuPlan|
|---|---|---|
|AutoBot|已读。W2 方向未定，上端低于参照|留出已读并关闭。W2 为正，两种带都跨参照|
|Wayformer|已读。W2 为正，上端低于参照|留出未读。登记已封口，历史张量尚未送到 142|
|DenseTNT|**已读。W2 整带为负**|不在八格内|
|NDPNet|未读。S5 正控 12 月 22 日 14:17 停止，没有完整桶|不在八格内|
|MTR|未读。08 证书在 139 生产中，17:00 时 4,029 / 5,858 窗|未读。开发阶段|

〔[C03][C04][C07][C08]〕

## 3　主表

$C$ 是折外校准，N6 是预定的直接修正，S 是单换策略。WOMD 为 95% 配对带，nuPlan 为 98.75% 日带 / 聚类带。区间向外保留三位。〔[C03][C04]〕

|比较|Wayformer WOMD|AutoBot WOMD|DenseTNT WOMD|AutoBot nuPlan 留出|
|---|---:|---:|---:|---:|
|本格参照 $\Delta$|2.702|3.789|5.028|3.185|
|B，C 比原生|2.088|6.536|3.391 [2.706, 4.089]|14.264|
|**W4**，N6 比 C|0.588 [0.203, 0.962]|15.406 [13.006, 17.788]|**12.100 [10.467, 13.758]**|2.530 [0.396, 4.664] / [0.738, 4.322]|
|**W2**，S 比 N6|1.445 [0.828, 2.086]|1.209 [−0.574, 3.071]|**−3.739 [−5.182, −2.301]**|3.794 [1.981, 5.608] / [1.755, 5.834]|
|W1，S 比 C|2.033 [1.245, 2.831]|16.615 [14.385, 18.889]|8.361 [6.966, 9.794]|6.324 [3.972, 8.676] / [3.286, 9.361]|
|$D_A$，S 出手窗内|带缺，界 [−0.366, 3.051]|1.141|−3.492，无带|3.465|

DenseTNT 逐颗（06 / 07 / 08）：W4 为 12.492 / 11.731 / 12.078，W2 为 −3.645 / −4.405 / −3.167，W1 为 8.847 / 7.326 / 8.911。登记判级 W4、W1 为甲类（A），W2 为丁类（D）。N6 在 S 关门窗里净赚 0.247，所以负差几乎全部来自两条策略都有机会动手的窗。S 在 95.16% 的可换窗出手，此时“关门处理”已经说明不了多少事。〔[C03]〕

### 同一份先验，十一种用法

下表全部相对 $C$，三个模型用同一批场景和同一折分规则。每个模型内部，各臂共用同一份特征和预测残差。S 只能从本窗换对象造成的位移里挑一个。C(F0) 直接加上预测残差，CG(F0) 再加一道门。N1 至 N5 限制步长，N6 是定长修正，M1 沿预测残差完整方向走 N6 的步长。〔[C03][C09]〕

|臂|Wayformer|AutoBot|DenseTNT|
|---|---:|---:|---:|
|**S**|**2.033 [1.245, 2.831]**|**16.615 [14.385, 18.889]**|**8.361 [6.966, 9.794]**|
|CG(F0)|1.050 [0.575, 1.519]|14.305 [11.119, 17.249]|52.753 [43.805, 62.428]|
|C(F0)|0.916 [0.612, 1.219]|8.846 [6.924, 10.760]|48.944 [39.881, 58.703]|
|M1|0.786 [0.416, 1.149]|15.926 [13.540, 18.282]|12.936 [11.261, 14.631]|
|N6|0.588 [0.203, 0.962]|15.406 [13.006, 17.788]|12.100 [10.467, 13.758]|
|N6-1se|0.464 [0.158, 0.763]|14.889 [12.726, 17.025]|11.525 [9.990, 13.099]|
|N5|0.875 [0.466, 1.276]|9.437 [8.221, 10.631]|11.030 [9.978, 12.064]|
|N1|0.890 [0.462, 1.309]|9.687 [8.451, 10.906]|9.920 [8.886, 10.950]|
|N2|0.893 [0.465, 1.310]|9.690 [8.454, 10.909]|9.920 [8.886, 10.950]|
|N3|0.883 [0.457, 1.298]|9.623 [8.390, 10.835]|9.888 [8.853, 10.916]|
|N4|0.876 [0.449, 1.293]|9.675 [8.432, 10.900]|9.806 [8.772, 10.832]|
|高于 S 的直接修正|0 / 10|0 / 10|**10 / 10**|
|S 减最高的直接修正|+0.983|+0.689|**−44.392**|
|换成别窗位移的 S-donor|0.533|9.943|5.735|

名次按合并点值。DenseTNT 的 06、07 两颗也是十条全高于 S，08 有六条高于 S。S 减 C(F0) 用两条原带端点相减得 [−51.737, −30.087]，两带同时覆盖时才成立，不是配对带。〔[C03]〕

![三个 WOMD 模型的 W2 与 DenseTNT 各臂](evidence.png)

**图 1**　原会话已画好的图，左为各格 W2，右为 DenseTNT 各输出相对校准的改善。我按副本核过图上数值，未重画。〔[C03][C11]〕

## 4　四格里稳定的部分

|量|Wayformer WOMD|AutoBot WOMD|DenseTNT WOMD|AutoBot nuPlan 留出|
|---|---:|---:|---:|---:|
|事后单换空间 $\bar H$|44.172|75.106|36.660|64.377|
|$\bar H$ 占原生误差|16.3%|19.8%|7.3%|20.2%|
|供体比，换掉误差后重选|.732|.791|**.788 [.761, .817]**|.771|
|赢家搬到另一颗后留下的比例 $T$|.108|.414|**.167**|留出未见同量|
|S 比 C 的改善 / $\bar H$|4.6%|22.1%|22.8%|9.8%|

DenseTNT 三颗供体比为 .786 / .794 / .785。六个搬运方向在 .122 到 .180 之间，原 95% 带都高于零。两颗选中同一动作的窗只占可换窗的 3.8% 到 4.9%。供体比是“对别人的误差重新挑一次能赚多少”，不能读成虚假比例。$T$ 固定的是看过未来才选出的动作，也不是部署表现。末行是两个均值之比，不是逐窗兑现率。〔[C03][C04][C05][C06]〕

## 5　DenseTNT 为什么反过来

**已确定的。** S 与 C(F0) 用同一份预测残差。N2 和 CG(F0) 走同一方向、都按预测幅度设门，主要差别是 N2 把每窗修正截到选定步长，步长网格最大 150。放开这一限制，DenseTNT 多改善 42.833，AutoBot 多 4.615，Wayformer 多 0.157。DenseTNT 三颗的 N1 与 N2 数值完全相同，说明 N2 出手的窗里，预测幅度都不小于选定步长。〔[C03][C09]〕

**我的解释，待检验。** 预测残差弱时，只准从换对象的位移里挑，等于给修正加了约束，S 略占便宜。预测残差强时，同一约束成了代价。用 C(F0) 改善占原生误差的比例表示强弱，Wayformer 0.34%、AutoBot 2.33%、DenseTNT 9.73%，而 S / C(F0) 依次为 2.219、1.878、0.171。只有三个点，看过结果才想到，不能当规律写。〔[C03]〕

**另外两种解释还没排除。**

- DenseTNT 本身三秒内的首选轨迹较差。它的原生误差约 502.8，另两个模型是 270.2 和 378.9。线性修正可能只是在补这个底座的缺陷。我没有查到它在 WOMD 上与公开成绩的比对。论文正文要写明这一条。〔[C03]〕
- 收益可能集中在少数大误差窗。汇总副本没有分位或集中度，现在答不了。

相近场景若落进不同折，会让线性修正显得更好。但三个模型的场景和折分规则相同，Wayformer 的 C(F0) 只有 0.916，所以这不像是 DenseTNT 独大的主因。〔[C03]，推断〕

**与事后空间比较的边界。** 校准加 C(F0) 减 $\bar H$，三颗为 34.373 / 4.722 / 7.929，合并 15.675。去掉校准那部分仍为 30.964 / 3.173 / 2.714，合并 12.284。用边际带端点保守相减，下端分别为 3.069 和 0.362，但没有计入原生误差自身的波动，也不是配对带。可以写“点值三颗一致超过”，暂不能写显著。〔[C03]〕

## 6　对论文怎么写

**摘要主句（建议）。**

> Across three architectures on WOMD and one on held-out nuPlan, choosing the best single-agent swap in hindsight lowers the error by 7–20%, yet re-optimising against another scene's error yields 73–79% as much. A decision-time swap policy improves on the calibrated prediction in all four cells, but its advantage over a direct correction that uses the same prior changes sign with the architecture.

|可以写|不能写|
|---|---|
|四格 W4 与 W1 的下端都高于零|直接修正总是更好，或换对象总是更好|
|W2 在三个 WOMD 模型上是一正、一未定、一负，上端都低于各自参照|DenseTNT 证明换对象无效。S 比 C 仍改善 8.361|
|一个模型上，普通线性修正的平均改善超过事后单换空间|普通修正普遍超过事后空间。另两个模型只有 2.1% 和 11.8%|
|四格供体比在 .73 到 .79|事后空间有四分之三是假的|
|DenseTNT 的 S 出手窗份额和 N6 收益份额都接近全部|用 DenseTNT 支持“两条策略集中在相似场景”。它几乎每窗都出手，这一格没有辨识力|

**从旧版撤下。** 总表（四）里“S 出手窗集中了 N6 的收益和损失”作为跨模型发现，降为 AutoBot 与 Wayformer 的描述。DenseTNT 虽仍同向（97.83% 与 97.48% 对 95.16%），差距主要由出手率接近满额决定。摘要里“Wayformer 为正、AutoBot 未定”改为上面的三种方向。〔[C03][C04]〕

**主图建议。** 每个模型一列，十一种用法加 $\bar H$，纵轴用占原生误差的百分比。读者一眼能看到 S 从第一变成最后，以及 DenseTNT 的线性修正越过 $\bar H$。

**K6 例外照实披露。** DenseTNT 正控按负责人单次例外接受，未认证。P1 主视图没有恢复，24 个锚格超出经验残差范围，49 项标志保留。因此它的小效应不能说成“检出不到所以没有”。这次的 W2 是整带为负，不靠检出下限立论。〔[C12]〕

## 7　读前预测的结算

|事件|当时给发生区间的概率|实际|
|---|---:|---|
|W4 点值达到参照|.32|发生|
|W2 点值不大于零|.30|发生|
|$T$ 小于 .30|.29|发生，.167|
|供体比在 [.50, .80)|.49|发生，.788|
|B−W3 在 ($-\Delta$, 0)|.51|发生，−0.207|
|W2 上端低于参照|.57|发生|
|$D_A$ 大于零|.75，后记 .70|没有发生，−3.492 [C03]|

W4、W2、$T$ 三项发生的都不是我们当时最看好的那一类，平方差之和为 0.745、0.841、0.817，都差于三类均分时的 0.667。我们事先低估了 DenseTNT 反向的可能。〔[C03][C13]〕

## 8　下一格应当检验什么

**先写下判断，再读数。** 记 $\kappa$ 为 C(F0) 改善占原生误差的比例。取 AutoBot 与 DenseTNT 两值的几何中点 4.8% 为界。

|对 NDPNet、MTR 的 WOMD 首读|主观概率|
|---|---:|
|$\kappa$ 低于 4.8% 的模型 W2 点值为正，高于的为负，单个模型说中|.75|
|NDPNet 的 $\kappa$ 高于 4.8%|.40|
|MTR 的 $\kappa$ 高于 4.8%|.15|
|两个模型的 S−CG(F0) 都与 W2 同号|.75|
|两个模型的供体比都在 .70 到 .82|.80|
|两个模型的 $T$ 都低于 .30|.60|

若某格 $\kappa$ 高于界而 W2 为正，§5 的解释撤下。

**首读前必须带上的两样。**

1. DenseTNT 的关键事实全部来自事后另批的四组汇总，原八列主表看不到。NDPNet 与 MTR 的首读应当把同样四组与主表同次导出，不要再走一轮单独授权。〔[C14]〕
2. 对 C(F0) 与 CG(F0) 各加两个数：预测幅度大于 150 的窗贡献了多少改善，这些窗占多少。再报 S 出手窗里实际位移与预测残差的平均幅度。拟合结束时这些量还在内存里，现有交付不保存它们。它们直接区分“步长受限”和“底座缺陷集中在少数窗”。〔[C09]〕

**DenseTNT 可以补一次汇总计算。** 每颗的场景行里留有全部臂的数值和各动作误差，原件在 241。不接标签就能给出 C(F0) 减 $\bar H$ 的配对带，以及各臂收益在误差十分位上的分布。需要负责人另批，并指定保管人。〔[C15]〕

## 9　核对记录

DenseTNT 部分由我用独立脚本从副本重算，与原会话的 262 项核对一致。AutoBot 与 Wayformer 各臂取自原读数件。旧格数值沿总表（四）的来源。脚本 [takeover_check.py](takeover_check.py)，输出 [TAKEOVER_CHECK.txt](TAKEOVER_CHECK.txt)。“未查到”的有一项，即 DenseTNT 与公开成绩的比对，找过台账导出、总表（二）（三）（四）。〔[C03][C11]〕

```claims
C01 | sha | T5\cl_mainline_operations_20261222\dense_board_ii_20261222\DENSE_WOMD_SCIENCE.json | 1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe
C02 | sha | T5\cl_mainline_operations_20261222\DENSE_BOARD_II_COPY_20261222_r2.md | a30b25349d6c7a07f35e569607df219ff5a3d3b365630a8cff9049c42f8572c5
C03 | sha | T5\cl_mainline_board_dense_20261222\TAKEOVER_CHECK.txt | 624cd74af273c1192ee701ee43703e626853e8defa5de018de24a61129b6e82b
C04 | sha | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4
C05 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 107 | contains ".732\|44.172\|.108"
C06 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 219 | contains "② 替换 / 六路为 .771 / .840"
C07 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_UPDATE_S5_STOP_20261222.md | 0dc7724069b041290ad64750f75b242fb7f48c4fc3ef3106bd9df0cf0d34a446
C08 | line | T5\cl1329_keyan11\status\link139\k11d002_139.out | 4 | contains "COUNT certificate 4029 2201550"
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C10 | sha | T5\cl_mainline_board_dense_20261222\takeover_check.py | 1f3cfe2dc780200a47b8b513ba68b32ad7513ed1b3058a0e5028a8e68f6551bb
C11 | sha | T5\cl_mainline_board_dense_20261222\REVIEW.txt | dfc373ea50c0421697143503dce0f3c30aeee4fa0d0672d3f414fa4917dc8038
C12 | sha | T5\cl1330_keyan10\t1\ACCEPTED_K6_r4.json | bcee27517d1e40b264c9abc217351677093d6e346d11a3d96805a28cbec2e35a
C13 | line | T5\cl_mainline_board_20261221\MAINLINE_BOARD_20261221.md | 339 | contains "W2 点"
C14 | sha | T5\cl_mainline_operations_20261222\DENSE_SUPPLEMENT_SCOPE_20261222_r3.md | 56752c07dbf8e4dffceaf275bed3b4d1428b16cd07aba2c15033c64820250b0b
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 309 | contains "action_ade"
```
===== Material B =====
# 课题逻辑一页：问题、假设、设计、证据、结论

Tier 1 - 若这条逻辑链有误，面谈汇报和后两个模型的读法会跟着错。可从所列原件重写。
Action: none

2026 年 12 月 22 日，台北。Claude 对话写给负责人，供 12 月 23 日与施教授面谈前自用。本件是第 2 版，替换同目录的 RESEARCH_LOGIC_ONEPAGE_20261222.md：改了第 4 节“不能说的”一段和第 6 节的两条，其余不变。改的原因是第 1 版只引了六路指标的负值，漏了同一来源里终点误差的正值。只整理已有裁定和已读结果，没有新读数，没有连服务器。含 DenseTNT 内部数值，同级保护。改善为正，单位 mm。〔[N01]〕

## 1　课题是什么

负责人定的核心命题：预测器固定、输入对象的数目固定时，看过真实未来再挑对象能把误差降下多少，这个事后上界在多大程度上代表决策时真正用得上的选择机会。〔[C01]〕

为什么值得问。已有工作拿这种事后收益说明“挑对输入对象有潜力”。文献核查读了 13 篇轨迹预测论文，其中 4 篇报告了正的事后收益，该行是竖线分隔的表格行，两个数由我另用脚本核对。各领域合计 12 篇报告正收益的论文里，没有一篇对“从许多候选里取最大”做数值校正。如果上界主要来自“用未来去挑”，照着它去造选择器就是把方向看错了。〔[C02][C03]〕

## 2　三个问题，各自的假设、检验和现状

工作主线是 12 月 7 日负责人同意的一句话：事后挑输入得到的空间，主要来自用已实现的未来去挑；决策时拿得到的那部分，大体能被同样信息下对输出的一次修正取得。下表把它拆成三个可以各自被推翻的假设。〔[N02]〕

|问题|假设|用什么检验|什么观测会改变写法|已读四格的现状|
|---|---|---|---|---|
|一、事后上界有多少是这一幕的真实未来所特有的|上界不小，但把本窗误差换成别的窗的误差再挑一次，仍留下大半|供体安慰剂比。另有删除效应符号的投影与符号分析，登记站点|新格的供体比明显离开已见范围|上界占原生误差 7.3% 到 20.2%，供体比 .732 到 .791，四格同向。AutoBot WOMD 登记站点 L 为 0.893，达到 0.80 线〔[C04][C18][C05][C19][C06][C07]〕|
|二、决策时不换对象，对输出做一次修正能拿到多少|同一先验下的一次修正优于校准|W4，即 N6 相对校准，主终点|任一新格 W4 的带跨零|四格下端都高于零。点值相差很大：0.588、15.406、12.100、2.530〔[C08][C20][C21][C22][C12]〕|
|三、真去换对象，比这一次修正还多多少|增量小，低于原生误差的 1%|W2，即 S 相对 N6，关键次要终点。两臂同先验、同折|任一新格 W2 的上端达到本格参照|三个 WOMD 模型一正、一未定、一负，上端都低于各自参照。nuPlan 留出为正，点值 3.794 高于参照 3.185，带跨参照〔[C09][C23][C24][C25][C10][C26][C13]〕|

第三问的另一条证据：第一轮学出来的选择器在 AutoBot nuPlan 留出上，四个终点的三系统均值为 −0.271、−0.236、−0.095、−0.134，零在带内。〔[C11]〕

## 3　实验设计的共同部分

- 5 个模型、2 个数据集、共 8 格，每个模型 3 颗种子。AutoBot、Wayformer、MTR 两个数据集都做，DenseTNT 与 NDPNet 只做 WOMD。〔[C14][N03]〕
- 每个模型内部，各臂共用同一份特征、同一份预测残差、同一套折分。所以 W2 比的是“把同一个先验用来换对象”和“把它直接加到输出上”。
- 终点和读法在读真值之前登记，每颗种子的评估真值只读一次。
- 对照有四类：供体安慰剂、等搜索次数的噪声扰动、次序对照、植入信号的正控。

## 4　现在能下的结论

已读 4 格，涉及 3 个模型。

1. 事后上界不小，但大半不依赖这一幕的真实未来。它本身不能当作选择有价值的证据。
2. 不换对象，同样信息下的一次修正在四格都有正收益。它是任何选择方法都应当先比过的基线。
3. 换对象相对这一次修正的增量没有稳定方向。Wayformer 为正，AutoBot 在 WOMD 未定、在 nuPlan 留出为正，DenseTNT 为负。

不能说的：五个模型的普遍规律；直接修正总是更好；上界是假的；六路类指标也如此。

换指标的描述性读数已有三格，都没有合并带。首选轨迹的三秒终点误差上，点值与主结果同号：AutoBot nuPlan 留出的 W4、W2 为 +3.127、+10.616〔[C27]〕，AutoBot WOMD 的终点 W4、W2 合并点为 37.069、6.818〔[C28]〕，Wayformer WOMD 从原生到 S 的首选终点误差由 792.063 降到 787.739〔[C29]〕。六路最优和概率加权的指标不随之改善：留出上 W4 为 −2.071 和 −1.280〔[C15][C27]〕，Wayformer 的 minADE6 由 114.138 升到 114.488〔[C30]〕。所以主结论限于首选轨迹，不限于平均位移这一个指标。

论文的两条贡献按 12 月 7 日的裁定：一是诊断，用安慰剂未来校准事后上界，加上 D ≤ g 这条界；二是把一次修正立为同信息基线。〔[N02]〕

## 5　剩下两个模型回答什么

MTR 和 NDPNet 不带来新问题，只回答上表三行在第四、第五个模型上是否重复。结果怎样落到论文句子上，现在就写定。

|读数|若如此，论文写|若不然，论文写|
|---|---|---|
|供体比|仍在已见范围：五个模型上事后上界大半不特定于真实未来|按模型报告，主句只覆盖支持它的格|
|W4|下端高于零：一次修正在五个模型上都是有效基线|方向句只限已支持的格，反例单列〔[C16]〕|
|W2|上端低于本格参照：已测 WOMD 模型的额外增量都低于 1%|撤下“都低于”的全称句，按模型报告〔[C13]〕|
|W2 的符号|现在是一正、一未定、一负。再来两个，决定正文写“方向随模型而变”还是“个别模型例外”|同左|

所以这两套检查点的用处是确定的：它们决定摘要里能不能写“五个模型”。首读前要做的只有一件，把上表用到的字段在同一次读取里导出齐。

## 6　要如实告诉施教授的弱点

- DenseTNT 的原生误差约 502.8，另两个模型是 270.2 和 378.9〔[C17]〕。三颗都过了可用性门〔[C31]〕，但按原生误差看它是三个模型里最弱的。负的 W2 出在这一格，所以“方向随架构而变”和“方向随预测器拟合得好坏而变”现在分不开。它与公开成绩的比对没有查到，正控是按单次例外接受的。
- nuPlan 留出目前只有 AutoBot 一格。
- 主结果登记在首选轨迹的三秒平均误差上。终点误差只有描述性点值，六路类指标不随之改善。
- MTR 的 nuPlan 两颗种子还在训练。

## 7　面谈时的顺序建议

1. 一句话课题，加第 1 节的理由。
2. 第 2 节的三问表。第三问那一行要明说是“换对象对一次修正，谁更好”的直接对比，12 月 7 日组会上这一行没有被认出来。〔[N02]〕
3. 第 4 节三条结论和两条贡献。
4. 第 6 节的弱点，以及剩下两个模型何时读完。
5. 请他定的事：投稿目标与时间，五个模型读完之前是否先动笔，署名。

```claims
C01 | line | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | 47 | contains "在固定输入对象预算下，轨迹预测的事后最优对象选择上界"
C02 | line | T5\cl473_lit_oracle_headroom_usage\REPORT_CL473.md | 15 | contains "Motion"
C03 | line | T5\cl473_lit_oracle_headroom_usage\REPORT_CL473.md | 78 | contains "Zero of the 12 positive input-selection papers correct the gain numerically"
C04 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 75 | contains "7.3%"
C18 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 75 | contains "20.2%"
C05 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 76 | contains ".732"
C19 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 76 | contains ".791"
C06 | line | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 95 | contains "0.8929839434706445"
C07 | line | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 1308 | contains "L>=0.80"
C08 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "0.588 [0.203, 0.962]"
C20 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "15.406 [13.006, 17.788]"
C21 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "12.100 [10.467, 13.758]"
C22 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "2.530 [0.396, 4.664]"
C09 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "1.445 [0.828, 2.086]"
C23 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "1.209 [−0.574, 3.071]"
C24 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "−3.739 [−5.182, −2.301]"
C25 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "3.794 [1.981, 5.608]"
C10 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 34 | contains "3.185"
C26 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 34 | contains "5.028"
C11 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 38 | contains "−0.271、−0.236、−0.095、−0.134，零在两条带内"
C12 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09
C13 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 17 | contains "任一上端 ≥ Δ 即撤下全称句"
C14 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 22 | contains "5 模型、8 格中"
C15 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 64 | contains "minADE@6 为 −2.071"
C16 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 16 | contains "任一新格 W4 带跨零，方向句限于已支持的格"
C17 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 90 | contains "它的原生误差约 502.8，另两个模型是 270.2 和 378.9"
C27 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 47 | contains "W4 为 −2.071 / −1.280 / +3.127，W2 为 +2.642 / −0.894 / +10.616"
C28 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 208 | contains "AutoBot WOMD 的终点 W4、W2 合并点为 37.069、6.818"
C29 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 47 | contains "首选 FDE 从 792.063 降到 787.739"
C30 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 47 | contains "minADE6 从 114.138 增至 114.488"
C31 | line | T5\cl_mainline_dense_role_20261222\SUMX_READ.md | 68 | contains "passed"
N01 | nocode | 日期与用途是本对话的说明，面谈时间出自负责人 12 月 22 日的话
N02 | nocode | 出自写作备忘 8.21 与记忆文件里负责人 12 月 7 日的原话和组会记录，本机没有另存原件
N03 | nocode | 各模型做哪些数据集按总表（五）第 2 节的八格表转述
```
===== Material C =====
# NDPNet and DenseTNT WOMD analysis contract — r3

Tier 1 - A wrong transfer of a score, population or baseline changes the scientific estimand; recovery is document correction before any scoring [N01].
Action: none
Kind: version-page

Document preparation followed research-core and CL635 check discipline v4 [C18][N01]. The earlier review used reviewer tools v5; this revision uses v6 [C510][N01]. The controlling analysis dispatch is bound as C00; this contract delivers definitions and dependency dispositions, not model-specific signoff or authority for prediction, fitting, truth access or a new experiment [C00].

This revision accepts the score definitions and the W contrasts from the executor’s submission [C45][C46]. It corrects the dependencies of round two, restores the ordinary pairwise transfer, resolves the CV interval convention and specifies the two matched-action selectors. It records the scientific dispositions of both consultations [C47][C48][C29]. The freeze record will identify the exact approved files and review receipts [C509]. Separate model-specific signoff governs subsequent use [C00].

Revision r3 binds the items the owner approved on 2026-12-06 [C55][C56]: the third seed 20261008 under the registered three-seed rules (E5, E8, K3a, K3b); the one-to-one K31 binding of the noise and count controls (K2); projection–sign extension sites S5 and S6 with site indices 5 and 6 (K4, K5). It also binds the order the owner set on 2026-12-11 [C57][C58]: each seed's first truth read computes the main-ledger readings without waiting for noise products, and noise production follows main-ledger production, not access to the main readings. Under the coordinator's sequence accepted by the owner [C219][C220][C221], each seed has at most three reads in order: main readings, the registered 0.1 m noise reading subset, and display-only curves (K1 and T1–T4)[C310]. Rows outside these, and outside the dependency and counterexample lines named in the r3 change list, keep their r2 text [N01].

## Reading and applicability

**R** denotes a prior registered rule, **A** its explicitly labelled new-model adaptation, and **H** a subsequent hypothesis requiring its own design and authority [N01]. An R citation supplies the original definition, not evidence that a new model has replicated its result [N01]. Each row below gives the rule, its producer/consumer or source clause, decision inputs/cost, fit/outcome requirements and permissible interpretation [N01]. Costs are predictor forwards beyond S0, not measurements of elapsed time [N01].

The premises are the controlling dispatch and consultation decisions (scope), base WOMD registration and addendum 04 (estimands and inference), CL156 (nuPlan policy template), accepted A/B review (native inputs/action identity), and the cited feature, score, arm and aggregation consumers (transfer limitations) [C00][C01][C02][C04][C05][C07][C08][C15][C19][C29]. Scientific sources and CL699/CL698 supply interpretation and strengthening boundaries; planted-signal and projection documents supply their original applicability limits [C03][C16][C23][C39][C40][C41][C42][C43][C44]. The claims block binds the source files and the decisive score-producing/consuming lines [C30][C31][C32][C33][C34][C35][C36][C37].

Step 0 disposition: the source differences below are real adaptation requirements, not evidence contradicting the controlling dispatch [C00][C29]. No new measurement of training completion, formal ledgers, CV gates, calibration tables, perturbations or evaluation futures is asserted here [N01]. Protected outcomes and remote state remain unread for this assignment; availability below means a required product, not an observed artifact [C00][N01]. Operational clauses and cited code were inspected; this document does not claim a complete audit of every training implementation or an execution validation of a future reader [N01].

## Population, geometry and scores

| ID / status | Rule, source and producer → consumer | Decision inputs and cost | Fit / outcome, population and permissible statement |
|---|---|---|---|
| P1 A | Bind model, seed, window, SDC, raw20 pose and ordered physical action; raw0–20 inputs, six native raw21–80 paths, score only raw21–50 [C00]; use the accepted K31 roster and ruled outside ties, never a fresh ID sort; A/B review → prediction ledger → all endpoints [C00][C04][C13] | Histories, map and physical action; each requested ledger action costs one forward [C13] | Retain 5,858 IDs, including 3,247 replacement-eligible and 2,611 without outsiders before final truth filtering; later apply the registered 30-valid-frame rule, reporting retained/final/eligible/abstaining counts per model and seed; the raw80-valid training restriction on 387,903 centers is not an evaluation filter [C00][C01][C17] |
| P2 R/A | Native Top-1 is the first maximum of each action's stored scores; J_a = 1000 mean over 30 frames of Euclidean distance between its path and logged SDC future in world metres; ledger → CL436 scoring [C07][C13] | Own scores determine the winner, not cross-action score magnitudes; strictly increasing transforms preserving precision and ties preserve this choice; no additional forward beyond the chosen action [C00] | Outcome units mm, common final support; truth enters J only at authorized scoring [C00]; minADE@6 minimizes whole-path ADE, never per-frame minima; cross-action native slot numbers do not establish mode correspondence [C00][C07] |
| P3 R/A | Position features: translate by raw20 SDC and rotate to x forward/y left; displacement/error/axis vectors rotate without translation; forecast indices 9,19,29 represent 1,2,3 s; feature producer → ridge/residual/correction consumer [C00][C05][C06][C08] | Pose, history and S0 geometry; zero extra forwards [C00] | Corrections are constructed in that heading frame and transformed consistently for world-frame ADE; a frame/sign mismatch changes the tested intervention [C00][N01] |
| P4 A | Keep all six emitted native slots, including legitimate repetitions; unweighted endpoint x/y population SD at raw50 uses ddof=0; CL244 s0_summary → F0 assembly [C06][C33] | Six S0 paths, native winner; zero extra forwards [C00] | Geometric spread is not uncertainty calibration; H_nat = J0 − min_k J(T0k) also uses the native S0 winner; truth-only six-path oracle is not a decision rule [C00][C02] |
| P5 A main | **F0-29** on eligible windows: 18 K31 context + N/100,L/100,v0 + six Top-1 xy coordinates at 1/2/3 s + two unweighted endpoint SDs; CL279 assembly and CL244 s0_summary → CL436 arms [C00][C05][C06][C34] | History/context, S0 geometry and within-S0 winner; zero extra predictor forwards to form the prior [C00] | Original eligible F0 has 36 columns, not 18; omit six numeric scores and the top-two gap, keeping the winner; separate all-window metadata is not the eligible design matrix; fit all dependent arms on this fixed main view [C00][C05][C29] |
| P6 A sensitivity | **F0-36-weight6** restores six q values and largest-minus-second-largest q in original F0 positions; NDP q=s/sum(s) for focal-head sigmoid scores, DenseTNT q=exp(s−logsumexp(s)) over six emitted full-grid log scores after NMS; native producers → F0 consumer [C00][C10][C11][C12][C30][C31][C32][C33][C34] | Normalize each S0 independently, preserve native order/winner and repeated slots; zero extra predictor forwards, additional separate nested fits [C00] | Refit N6 and S separately on the same support/folds and compare W4/W2 with F0-29; never select the main view from outcomes; these are weight conventions, not calibrated probabilities; a unique-candidate conditional reading requires distinct candidate IDs; agreement supports robustness to this one numeric representation; divergence identifies dependence on that representation at the observed resolution. Both priors still see S0/history only. The magnitude comparison addresses neither calibration quality nor ledger H1 [C00][C29][N01] |
| P7 R unavailable | Literal pwADE = sum_k p_k ADE(T_k,y), not ADE(sum_k p_k T_k,y); F1 weighted mixture offsets, dispersion, top weight and entropy depend on a numerical weight law; CL436 scoring and CL248 f1_extra consume it, with the latter dividing by sum [C07][C09][C35][C36] | Legacy six-way law is not supplied by either native score producer [C10][C11][C12] | Mark exact legacy pwADE and probability-derived F1 replication unavailable; q analogues require a separately justified question; no calibration, entropy, reliability, probability-mass or normalization-sweep outputs are assigned [C00][C29] |

## Decision rules and calibration

| ID / status | Rule and source / consumer | Decision inputs and forward budget | Fit, support, baseline and interpretation |
|---|---|---|---|
| D1 R/A | S0 and R_swap: preserve native S0; uniform replacement uses the exact mean over the full eligible R menu, not Monte Carlo; CL156 policy template → physical-action ledger and CL436 items18 [C15][C13][C14] | S0: zero extra; a sampled executed R: one extra; its exact expected outcome requires all nL replacement forwards in the ledger [C00][C15] | All-final reporting with empty-menu gain zero; R_swap measures uniform intervention, not an oracle; CL156 is a nuPlan template rather than an original WOMD registration [C00][C15] |
| D2 R/A | H_cv uses historical relative position/velocity and closed-form minimum separation over 0–3 s; choose the least close incumbent and closest outsider in their registered first-tie order, score their separation difference in metres, act strictly above tau; CL156 P5–P6 [C15] | Raw19/20 valid ego/actor history for scoreable motion, registered roster/outside order; zero candidate-query forwards to choose, at most one extra to execute [C15][C00] | No eligible/scoreable pair means abstain; retain zeros in all-window utility/action rate; tune the gate only on inner-held-out training scenarios [C15]; tau=0 is the named descriptive rule, not a substitute selected after results [C15][N01] |
| D3 R/A | G_direct fits replacement Top-1 gains from histories/context/ranks; P_del fits deletion gains and chooses the maximum-scored deletion only on replacement-eligible windows [C15]; G_rank remains exploratory; CL156 P2–P6 and CL162 features [C15][C28][C00] | Histories and physical ranks, no held-out future or target-action output to select; at most one extra forward to execute; training labels require appropriate action ledgers [C15] | Recompute N=n+L excluding SDC, L, context summaries and slot/31; outside ranks follow actual registered order rather than a new distance/ID sort; do not copy K14 arrays; all-window abstentions contribute zero gain relative to S0 [C00][C04][C28] |
| D4 R/A | First-policy fitting: source MLP LayerNorm→64 SiLU→32 SiLU→1, weighted MSE labels divided by 100 and predictions restored to mm; AdamW lr=0.001, betas=(0.9,0.999), eps=1e-8, weight decay=1e-4, batch 8192, snapshots 1000/3000/10000 from the same path[C425][C410][C411][C412]; CL156 [C15] | Histories/context and training-fold gains only; fitting cost separate from execution budget [C15] | Transfer day hierarchy to scenario-equal weights, equal action weights within scenario; weighted fit-side float64 standardization, near-zero SD below 1e-6 mapped to zero, clip ±10 then float32; source dimensions h16/c6/context18/rank5 remain distinct from F0; this is a labelled WOMD/K31 adaptation [C15][C28][N01] |
| D5 R/A | Gate grid: +infinity; target rates {0.01,0.02,0.05,0.10,0.15,0.25,0.35,0.50,0.75,1.00} via type-7 quantiles with rate 1 mapped to −infinity[C413][C414][C415][C416][C417][C418][C419][C420][C421][C422]; finally zero; strict score>tau; CL156 P6 and A04 section 6 [C15][C02] | Use finite inner-held-out eligible scores, never outer-test score quantiles; no random splitting of ties [C15] | Empty score set means all-abstain; retain duplicate grid entries; maximize zero-extended scene-equal utility, tolerance 1e-6 mm then lower action rate, smaller training budget, smaller grid index for first policies; preserve each A04 arm's own tuning/ties rather than imposing this first-policy tie rule on all arms [C15][C02] |
| D6 R/A | C-train: per-model/per-seed training-SDC error e=t0−y, speed v>=0.5, nine linear-quantile cuts defining P10 with search-right[C311]; median 30×2 error in each stratum, each at least five finite rows; A04 section 5 → CL436 calibration consumer [C02][C08] | S0 and speed, zero extra predictor forwards after fitting [C02] | Needs the seed's actual training-SDC error table and speed cuts, not the center manifest; v<0.5 is uncorrected, otherwise subtract fitted bias[C312]; missing/invalid table leaves C-train, W3 and dependent contrasts pending, never substitute C-eval or a zero table [C00][C02][C08] |
| D7 R/A | C-eval: eligible fit-side native errors, speed P10 median with P3 fallback when the fine stratum is empty; both empty or nonfinite is a stop; apply to all final windows, including ineligible ones; A04 sections 5–6 → CL436 arms [C02][C08] | S0/history/speed, zero extra predictor forwards; future only on permitted calibration-fit scenarios [C02] | e=t0−y, residual r=e−bias; nested training residuals require their own exclusion fits, not one global calibration; C-eval defines the baseline for N6/S and related residual arms [C02] |
| D8 R/A | Fold = integer SHA-256 of UTF-8 concatenation of `womd-fold-v1\|` and scenario ID, modulo 5; fit separately for every model/seed; A04 sections 5–6 [C02] | Decision sees only its fitted objects and permitted inputs; held-out future is used only for outcome scoring [C02] | For outer fold a and inner b exclude both from standardization, calibration residual construction and ridge fitting; choose hyperparameters/gates on the union of inner-held-out predictions, refit excluding a, retain numerical tau; ridge uses fit-side mean/SD, zero constant columns and unpenalized target mean, not the clipped policy-MLP standardizer [C02][C06] |
| D9 R/A | N6: fit the F0 residual ridge, alpha in {0.1,10,1000,100000,10000000}[C313]; per speed stratum obtain first right singular axis of uncentered residuals, orient sum of x components nonnegative and scale mean per-frame norm to 1; step uses median residual norm m_k in mm; A04 section 6 → CL259 controls [C02][C38] | F0-29, speed and fitted r_hat/axis/m_k; zero extra predictor forwards [C00][C02] | Correction = (kappa m_k/1000) sign(inner(r_hat,axis)) axis, subtracted from C-eval path; kappa={0.05,0.1,0.2,0.3,0.5,0.75,1}[C314][C315][C316][C317][C318][C319]; gate abs(inner)>tau; missing stratum or zero inner product receives NaN decision score and abstains before gate construction; inner tuning uses registered utility/ties, not an outcome-selected new grid [C02][C38] |
| D10 R/A | S scores real replacements using pseudo-target t0−lambda r_hat, lambda={0.1,0.2,0.3,0.5,0.7,1,1.5,2}[C320][C321][C322][C323][C324][C325]; first maximum among replacements in numeric (slot,outside-index) order, then strict score>tau; CL243 dhat/best_first → CL436 arms [C02][C27][C37][C08] | Same prior columns/source as N6 but own tuning; reads real candidate Top-1 paths, up to nL extra forwards to execute selection even though prior formation uses only S0 [C00][C02] | Never add S0 to the maximization or depend on SQLite lexical collation; score the fired increment against calibrated residual target t0−r, then add C-eval gain for total gain vs S0; abstain/ineligible returns C-eval with increment zero, not necessarily total zero [C00][C02] |
| D11 R/A | C(F0), CG(F0), N1–N5 retain their A04 transformations and own gates/tuning; C includes lambda=0; CL244 ridge, CL248 CG and CL259 controls → CL436 arms [C02][C06][C09][C38][C08] | Main F0-29 propagates into all parent residual fits; N1 fixed norm, N2 clipping, N3 temporal projection, N4 S0 native-offset span, N5 longitudinal cap; zero real-menu forwards for these corrections [C02][C38] | Report as descriptive controls on all-final support relative to C-eval, with ineligible baseline; their final Top-1 outcome does not make them independent of the prior definition; no weight-sensitivity expansion for these arms [C00][C02] |
| D12 R/A | S_donor selects first different-scenario same-P3 donor by registered speed-rank rule without donor future, applies donor action offset to recipient residual; M1 rescales r_hat direction on N6-active windows, retaining N6 when its norm is zero; M2 transfers residual prediction using fits excluding both recipient outer fold and donor fold, recipient axis/m_k and regating; A04 section 6 → CL436 arms [C02][C08] | S_donor requires donor menu products; M1/M2 require fitted priors and specified donor support; distinguish these decision-time donors from truth-residual placebos [C02] | Missing decision donor means specified abstention; keep same N6 alpha/kappa/numerical tau where required; all inherit F0-29 and return C-eval for ineligible/closed-gate rows [C02][C00] |
| D13 R/A | N6-1se keeps N6 alpha/kappa and chooses among U>=U*−SE the least-active gate then smallest grid index; SE is selected N6 inner-row sample SD/sqrt(n), all scenarios including zeros, n<2 stops [C02]; A04 section 6 [C02] | Same S0 inputs/fits and zero extra forwards as N6 [C02] | Descriptive tuning sensitivity, not a new main endpoint or proof that a gate generalizes across models [C00][C02] |

## Hindsight, contrasts and inference

| ID / status | Definition and source / consumer | Information, products and support | Interpretation / disposition |
|---|---|---|---|
| E1 R/A | g_a=J0−Ja, H=max({0} union {g_R}); H_nat as P4; distinguish Hdel (legal replacement-eligible deletion convention) from Hdelall (all physical deletions), and retain Hcomb/order controls in source roles; base sections 3–4, A04, CL436 items18 [C01][C02][C14] | Truth-only oracle; full replacement/deletion/order ledger as relevant; empty R menu gives H=0 and uniform gain=0; report all-final and eligible-conditional means separately [C00] | Ledger H4 compares hindsight opportunity with signed realized gains under stated decision information. H includes abstention and can be zero. Compare raw single-swap policies to their own raw menu bound. H bounds the unchanged raw S0/R outputs [C00][C16]. It does not bound continuous or calibrated-menu outputs; large H means opportunity in that menu, not realized usable information [C00][C16] |
| E2 R/A | W4 = gain(N6)−gain(C-eval), **primary**; A04 section 7 → CL436 arms/joint aggregation [C02][C08][C19] | Paired all-final mm; same calibration and main prior support; zero candidate-query forwards for N6 [C00][C02] | Tests realized residual-direction correction beyond calibration, not the value of the replacement menu [C00][C16] |
| E3 R/A | W2 = gain(S)−gain(N6), **key secondary**; A04 section 7 [C02] | Paired all-final mm, same prior columns but own tuning and S menu-query cost [C00] | Ledger H10 compares these two specified strategies for executing an S0-informed direction. Their fitted priors, scales and gates may differ. W2 is signed with no prescribed ordering; report its own interval/state regardless of W4. A positive W2 supports this menu strategy against this analytic strategy at the reported cost and resolution. Its sign cannot isolate a pure executor effect or answer ledger H1 [C00][C02][C16][C29][N01] |
| E4 R/A | W1 = gain(S)−gain(C-eval), secondary; W3 = gain(C-train)−gain(S0), secondary; A04 section 7 [C02] | W1 needs S/C-eval, W3 needs actual C-train table; pair within identical final support [C00][C02] | W1 alone does not establish selection's increment beyond N6; W3 is pending without its table; W1=W4+W2 for paired point estimates and each common bootstrap draw, not for marginal CI endpoints [C00][N01] |
| E5 R/A | Native Top-1 vs CV usability gate: the directional gate requires the upper endpoint (bootstrap quantile 0.975) of the central paired 95% interval [0.025,0.975] strictly below zero for ADE(model)−ADE(CV)[C326][C327][C328]; base §4 item 2 and CL436 base/joint consumers [C01][C14][C19][C50][C51] | Common final outcomes for each of the three registered seeds; CV uses permitted history [C01][C55] | Report every instance and gate; three passing seeds give three-seed statements; exactly two give statements over those two, with "two of three registered seeds pass" written at each place [C68]; one passing seed gives that seed's values with no W state [C97]; none gives gates and archive-only errors; no pooled W state or Delta with fewer than two passers [C02] |
| E6 R/A | Scene-equal paired resampling, common rows across arms and seeds; PCG64 seed 20261115, first 2000 rows for base quantities followed by 18000 from the same generator for applicable 20000-draw quantities; base/A04 sections 7–8 [C01][C02] | Scenario-wise seed average before resampling; identical scenario identities/folds and paired support required, no seed-wise independently resampled pooled CI [C02][C19] | W intervals are marginal 95%, not simultaneous and not retraining-variance intervals[C329]; applicable addendum noise intervals use their registered 98.75% convention[C330]; undefined required replicate gives an unavailable addendum CI, not silent finite-row deletion [C02] |
| E7 R/A | Delta_W = 1% of passing seeds' mean all-final native Top-1 ADE in mm, fixed across resamples [C02][C331]; W point d and marginal interval [l,u]: take the first matching state in A–E order, even when d falls outside [l,u] [C451]: A l>0 and d>=Delta; B l>0,d<Delta,u>=Delta; C l>0,u<Delta; D l<=0,u<Delta; E l<=0,u>=Delta; nonfinite dependencies NA; A04 section 7 [C02] | At least two passing seeds for pooled scale/states; each endpoint has its own dependencies, not an all-or-nothing deletion of unrelated finite results [C00][C02] | Preserve endpoint-specific readings: A is not a claim that l>=Delta; only appropriate W1/W4 A supports the source's material positive wording with adaptation qualification [C02]; W2 D bounds advantage below Delta and a wholly negative band favors N6; E is inconclusive, not equivalence [C02][N01] |
| E8 R/A | Scope is the three registered seeds 20261006/20261007/20261008 for each new model under the registered three-seed rules: a scenario-wise mean over passing seeds before scene resampling, and every statement naming how many of the three registered seeds pass [C01][C55][C68][C88] | The registered three-seed joint path applies; the joint consumer requires three completed seed status records [C19][C83] | Before any truth read for a model, all three main ledgers must be complete and their readbacks accepted, unless the owner has already entered that model's fallback decision in the ledger before its first truth read; the applicable training and access requirements still apply [C213][C210]. Before all three authorized main reads in the three-seed path are complete, a two-seed interim summary stays internal and out of paper tables [C96]. The owner may select the fallback if the third seed's training or main ledger fails, or if the owner determines before any truth read that the third seed cannot be completed in time [C90][C91][C210]. Restore r2 lines 56 (E5: two-passer label and reporting scope), 59 (E8: require model-specific signoff for the two-seed adaptation), 69 (K3a: the 06/07 pair only), 70 (K3b: original three-seed transfer unavailable), and 90 (joint/noise dependency: original three-seed uses not authorized) for that model only [C200][C210]. The fallback does not confer new access or turn two seeds into support for any three-seed-only claim [C02][C210] |
| E9 R/A | Truth-residual placebo: registered same-P3/different-scenario donors with J0>0, nearest 20 error-rank donors, rescale to recipient J0; sign and 90/270-degree rotations are recipient-menu rescored; A04 item 12a [C02] | Requires truth residuals and the recipient's real raw menu; no new forward once appropriate menu exists [C02] | Preserve actual donor draws, donor-empty counts and defined-subset numerator versus all-final denominator ratio of means; average per-seed ratios, never pool numerator/denominator across seeds; zero denominator NA; no donor availability shrinkage of unrelated primary outcomes [C02] |
| E10 R/A | Speed/acceleration-stratified signed Top-1 and CV residuals at 1/2/3 s, including C-train's distinct training-SDC input; A04 item 12b [C02] | Outcome-based residual description, not decision-time features; zero new forwards with native/CV outputs [C02] | Keep full-final and specified strata denominators; literal probability-weighted-mean version is unavailable under P7; no substitution of a q analogue without a separate scientific question [C00][C02] |

## Required controls and subsequent hypotheses

| ID / status | Source and rule / consumer | Additional product and cost | Claim boundary and current disposition |
|---|---|---|---|
| K1 R/A | Same-input retest, specified perturbation noise and round two remain owner-required, distinct from order control, cross-seed transfer and truth placebo; base sections 3–4, A04 items 9–10, CL699 [C01][C02][C03] | Same-input repeatability (base §4 item 1) needs repeat outputs on identical inputs. A04 items 9–10 use their specified noise products, including perturbed ledgers for N2 retest stability [C01][C02]. For original-input round-two N6/S, read existing native action ledgers, history/context, folds and authorized futures for nested fitting and evaluation; the source consumer reads Y0, real paths and S0 six paths from the ledger. This analysis adds zero predictor forwards once those ledgers exist. At decision time S still pays for all queried candidates [C00][C02][C03][C08][C52][C53] | Bind retest/noise products separately from the original-input round-two fit; no inference that calibration gain or oracle headroom certifies strategy sensitivity; do not describe an order change as stochastic retest or truth placebo as a perturbation forward [C00][C03]. Noise products are produced after main-ledger production no longer holds a card, whether or not its main readings are available, and scored in separate authorized reads for the reading subset and the display-only curves (T1–T4); this changes the order and the read count, and the owner requirement stands [C57][C58][C89] |
| K2 R/A | Registered additive and count-matched menu controls (D/U1/U32/Uall and adjacent differences), order control O_i and boundary-swap retain original source roles; base section 4/A04 items 9–10 → CL436 items18 [C01][C02][C14] | Additivity/order and available matched R subsets reuse the real ledger; matched noise menus additionally need noise outputs; boundary swap needs valid incumbent/outside history, absent valid pair is NA [C14][C02] | K31 binding follows each registered rule one-to-one rather than K14 numbers [C55][C61]: N1 draws L_w times per non-ego occupied slot, 31 × L_w per replaceable window, 2,996,460 per seed per delta [C74]; N1b moves all 31 occupied slots in each draw with 31 angles in slot order, experiment 3, as many draws as N1, its joint norm sqrt(31) times N1's and disclosed as in the registered N1b clause [C62][C94]; delta in {0.1, 0.3, 1.0, 3.0} m and epsilon in {0.01, 0.1} m are unchanged [C59][C332][C333][C334][C335][C336]; streams are [20261117, experiment, amplitude index, window index] with the 5,858 windows numbered by scenario_id UTF-8 byte order [C64][C98]; N2 takes one angle per object, occupied slots in slot order then outside candidates in K31 roster order, the same draw for both models and all three seeds [C95]; N2 re-runs native, all legal deletions and all legal replacements without O, 3,150,786 forwards per seed per epsilon [C60][C70]; the candidate-matched version uses final scored windows with L_w >= 32; 1,121 is the input count before final filtering [C452][C453], N1 draws 0–31 per slot (31 × 32 = 992) and the first 992 N1b draws, beside the unchanged U32 [C63][C73][C93]; U1/U32/Uall/D keep their definitions on a 31 × L matrix in place of reshape(14, L) [C82]; reading thresholds are unchanged [C59]; for these two models, use the registered WOMD sentences below with only the slot-count substitutions 14L → 31L and √14 → √31 [C210][C211][C212] |
| K3a R/A ordinary passing pairs | Base §4 item 7, CL168/CL176 wrappers. Within each model, for each of the seed pairs (20261006, 20261007), (20261006, 20261008) and (20261007, 20261008) in which both seeds pass, retain A→B and B→A on the pair's common final scenarios, and list the missing pairs [C54][C88]. For directed raw transfer, select the source seed's positive raw hindsight swap, breaking exact positive ties by smallest outgoing slot then incoming ID in UTF-8 byte order. Apply the identical physical swap on the target and record J0_target−JR_target. Genuine source abstention contributes zero; retain negative target gains [C01][C49][C54] | Both original ledgers and authorized futures, same outgoing/incoming identities; zero new predictor forwards once both ledgers exist. Use the registered base pair quantities, support, scales and intervals. Name every available pair with both directions [C01][C49] | Measures action repeatability across trained instances. The source uses its logged future. Independently maximizing each seed's gain would answer a different question. With fewer than two passing seeds the pair is unavailable [C01][C29][N01] |
| K3b R/A three-seed incoming transfer | On the E8 three-seed path, original T uses T1 records alone for a passing target with two passing incoming sources and identity-matched actions [C02][C511][C512]. T_B is the arithmetic mean of the two directed transfer ratios into seed B [C532]. S, T′ and S′ use the applicable T1 and T3 records [C513] | T_B uses the two incoming transfer ratios from permitted keys and scalars saved by the main reads; S_B with the other noise terms is computed only after the applicable noise reads [C02][C66][C511][C513] | Missing known source yields dependency NA; a documented unavailable input is not an integrity stop; for inputs in place apply the A04 Step 1a precedence. An integrity stop at either amplitude suppresses every item 10 sentence. If an original ledger or winner is implicated, withhold both item 9 and item 10 interpretations pending owner disposition and trace every affected quantity, including previously reported T1 results [C454][C455][C514]. Unrelated W results do not automatically fail [C514]; missing action identity is not abstention; with one incoming ratio missing, T_B and S_B are NA and the remaining ratio is not used in its place [C02][C69]. Under the E8 two-seed fallback no original three-seed transfer/noise conclusion is drawn [C02][C90] |
| K4 R/A, sites S5/S6 bound in K5 | Projection–sign: e=baseline whole-path best-mode error, delta=action best-mode minus baseline best-mode, D=1000 mean(norm(e)−norm(e+delta)), g=−1000 mean(unit(e) dot delta), B=1000 mean min(norm(delta)^2/(2 norm(e)),2 norm(delta)); at e=0 use unit(e)=0 and bound 2 norm(delta); g−B<=D<=g; projection addendum and implementation → reader amendment [C41][C42][C43][C44] | All-deletions primary population, not only replacement-eligible; requires all six native baseline/deletion paths, future and applicable fixed donor draws; Top-1 variant separate; reuse ledger, no new forward [C41][C43][C44]; computed in each seed's main-ledger truth read, in the hook after item 12 [C85] | Lloss=share(g<0 among D<−1 mm), Kcert=share(g<0 or g>B among abs(D)>1 mm); best-mode ties prefer native winner when it is an ADE minimizer, otherwise first minimizer; index switches are not physical mode matching; exact bound is not empirical evidence of a mechanism [C41][C43] |
| K5 R/A extension sites | Sites S5 (NDPNet) and S6 (DenseTNT): WOMD evaluation set, seeds 20261006/07/08, new-model extension sites written as architecture-secondary, not original confirmatory sites; site_index 5 and 6 follow S1–S4 = 1–4 [C41][C76][C87][C92][C102][C103] | Bootstrap SeedSequence([20261122,35,site_index]), 1000 draws, reinitialized for each seed; donors are the model's actual item 12a draws from SeedSequence([20261118, 12, sidx, lexical u]) with sidx the seed's position in (20261006, 20261007, 20261008); donor-sequence digests recorded by item 12 and by the hook as for S1 [C75][C80][C81][C99] | Seed rule as S1: site values and readings exist with at least two passers; exactly two carry "two of three registered seeds passed the usability gate" [C84]; one passer gives that seed's values and no reading [C84]. Use the registered Lloss tiers L ≥ 0.80, 0.50 ≤ L < 0.80, and L < 0.50 without change, plus the registered seed-tier discordance qualifier and suppression/unavailable rules [C41][C200][C214][C337][C338]. Apply the S3 architecture-secondary sentence form to the named model and the WOMD evaluation set; use the templates below, not the original nuPlan shared-recordings wording [C210][C214]. Outputs go through rows added by a reader specification amendment, structured as S1's rows 273–286 with the site name and site_index replaced; cells with 4 or fewer supporting scenes keep identifying and suppression metadata; no scene or action key export [C77][C78][C79][C86] |
| K6 R transfer boundary | CL156 addenda 05/06 planted-gain procedures target the original first-policy pipeline, with labels entering fit, tuning and scoring and registered role-independent permutation controls [C39][C40] | Applicable measured evidence must bind the actual pipeline; a procedure or another site's result is not a measured N6/S sensitivity check [C03][C39][C40] | Existing template cannot certify these new-model N6/S readers; report evidence absent/unbound at handback, retain owner-required later strengthening disposition rather than inventing a positive-control run in this assignment [C00][C03]. Before releasing a model’s first main read, require the positive control approved for that access stage [C528]. Bind that model’s final reader, adapters and configuration to per-fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes [C529]. Predeclare the planted relation, independent oracle and signal-breaking control; exercise the main view, both policies, nested fits, gates, per-seed scoring and joint reporting through the release entry, with recovery and failures recorded by model [C529]. This condition is for access, not for freezing this text [C528][C529]. |
| K7 A descriptive | For fixed (w,i,j), J0−JR = (J0−JO_i)+(JO_i−JR), O_i and R_ij sharing compacted prefix and tail position; accepted A/B actions → native Top-1 score [C00][C04] | Reuse S0/O/R predictions, zero additional forwards; use two prespecified selectors per model/seed. Hindsight selects K3a's positive raw winner. Decision time uses the actual outer-held-out S(F0-29) replacement after its own D10 gate. Use the exact same (i,j) for all paired terms. For abstention or an empty menu, record zero raw treatment contributions to the all-final mean and no selected action ID. Show selected counts and denominators separately for both selectors [C00][C29][C49][N01] | Aggregate signed terms on identical support within each selector; report all-final and selected-only means with counts (empty selected subset undefined). For the same deletion D_i, JO_i−JR=(JD_i−JR)−(JD_i−JO_i). This is an equivalent description of the tail-identity term. Keep hindsight-selected and decision-selected rows separate; terms concern raw native outputs, not S's calibrated realized outcome; algebra decomposes the selected intervention without identifying an architectural cause [C00][N01] |
| Next-A H (ledger H1) | Compare G(N6[F0-29 + X]) − G(N6[F0-29]), with G the signed all-final realized gain against common S0. For all real replacements form d_R(t)=t_R(t)−t0(t) in the common SDC frame [C00][C09][N01]. Concatenate flattened coordinate means and then population SDs across replacements at each of 30 times (x,y), giving 120 features. Keep N6 execution rule, learner family, menu, folds, residual targets, tuning opportunity and execution budget matched [C00][C09][C16][C29] | Extra information is the real-menu forwards, up to nL per eligible window; if those ledgers already exist, computational reuse does not erase the decision-time information cost [C00][N01] | Future test of incremental information to a fixed executor; report signed realized increment and cost, both arms return C-eval on ineligible windows, so paired increment there is zero. A resolved positive increment supports useful information in X for N6 at this observation cost. A small upper bound limits the tested summary/learner/executor at the stated resolution. A wide interval remains inconclusive. This comparison leaves the information content of other summaries and S execution ability open [C00][C16][N01] |
| Next-B H | Prior information (F0-29 or F0-29 + X) × executor (N6 or real-menu S) [C00][C29] | For each prior information set, give both executors the identical fitted, held-out residual predictions. Keep folds and support common. State which step sizes and gates are matched or tuned by strategy; count each queried forward once when X and S share a menu. Separately tuned gates make the executor contrast conditional on those tuning procedures [N01] | Worth its cost to separate prior quality from execution geometry and their interaction; W2 alone is not this factorial [C00][N01] |
| Next-C H | Six-path correspondence diagnostic across actions [C00][C29] | A candidate matching cost is mean Euclidean separation over the same 30 frames per pair of paths, minimized over one-to-one assignments of all six slots. Retain repeated slots, the native winner and ambiguity among optimal assignments. Specify the analyzed actions and tie treatment before attributing shifts; additional analysis even when predictions can be reused [N01] | Worth its cost to separate winner switching from matched-path displacement; slot identity alone cannot support this claim [C00][N01] |
| Next-D H | Same-cap retraining comparison [C00][C29] | New training plus matched evaluation under its own authority and budget [N01] | Worth its cost only for a question about capacity/representation/training-population confounding; subsampling K31 replacement menus cannot recreate the S0 produced at K14. Match the baseline roster, cap and training populations for a cap claim, and disclose remaining objective/representation differences. Comparisons to earlier models carry the raw80 training-population difference [C00][C17][N01] |

K31 采用 A04 的 WOMD 英文句，除了两处槽位替换外不改字；其余注册句及判据不变。[C219][C211][C212]
Square-bracket evidence tags such as [C211] are annotations, not part of registered wording or any copyable sentence template [N01].
<!-- [C211] --><pre>For each of the three checkpoints, the best of 31L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits, treating scenarios as independent)[C339][C340].
If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count.</pre><!-- [C212] -->

S5/S6 按 S3 的架构次要句式，具名模型与 WOMD 评估集，不声称与 nuPlan 的 S2 共用录制。到档子句及各种限定照原登记，不建立新阈值。[C210][C214]

```text
On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})[C341][C342].
On the WOMD evaluation set, the DenseTNT architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})[C343][C344].
```

Further ideas retained from both consultations [C29][C47][C48]. A matched query-budget comparison or real-versus-donor menu under one fitted prior becomes relevant if menu geometry or search cost drives the paper claim. D/U1/U32/Uall, ordinary transfer and S_donor already provide partial comparisons; the proposed comparison would require explicitly matched support and information budgets. DenseTNT pre-NMS basin mass requires the wider grid and a basin definition; an NMS padding mechanism requires candidate IDs and selection traces; reliability requires a prespecified event and evaluation protocol. These become valuable when the paper claims how modes or probabilities are formed. For the present claim about realized trajectory gains, P6 is the planned numeric comparison [C00][C29][N01].

## Truth-read order (r3)

| ID | Rule and source | Products, inputs and timing | Boundary and disclosure |
|---|---|---|---|
| T1 | Each seed's first truth read computes the main-ledger readings: W4 (E2), W2 (E3), the truth placebo E9 and every other row of this contract that needs no noise product, including original-input round two (K1); it has no noise-product prerequisite, including for the main joint analysis [C458] and may open only once the model-level E8 pre-read condition and the applicable access conditions have been satisfied [C57][C58][C210] | The seed's formal main ledger and the reader's main-read entry (R1); E9 needs no new forward once the menu exists [C02] | A04 scores items 9–10 inside the same single read per seed and places their gates before any truth read [C65][C66][C67]; for NDPNet and DenseTNT that placement is replaced by the T1–T4 sequence of up to three reads per seed under the owner's rulings of 2026-12-11 and 2026-12-12; disclose the deviation with these readings [C57][C58][C219][C220][C221] |
| T2 | Noise production follows main-ledger production, not access to the main readings: first the 0.1 m reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m), then the N1 and N1b curves at 0.3, 1.0 and 3.0 m[C345][C346][C347][C348][C349]; each model may start when its main-ledger production no longer holds a card and a card is available [C57][C58] | Per seed, the reading subset is 12,294,492 forwards (3.7264 times the main ledger) and the curves 17,978,760 (5.4493 times), with N2 without O [C70][C71][C72] [C350][C351]| K2, the random streams, amplitudes, display form for the curves (the registered per-seed, per-amplitude summaries and applicable intervals, plus the three-passer arithmetic means as points only; where undefined or not all three pass, mark the affected mean unavailable, never average a subset) [C456][C457], gates and thresholds are fixed by this contract before the first main truth read. For each seed, compare its reading-subset seal with its own main read, and each named curve seal separately with its own main and noise reads. Report before or after only for pairs of events that occurred [C515]. Otherwise identify the absent event and its reason in the disclosure, with no access entry for an unperformed read [C515]. No assumption is made that main readings are known during noise production [C210][C215][C219][C220] |
| T3 | On the three-seed path, verify the seed's completed T1 and passing usability result before any T3 access [C459][C511][C516]. Process a passer only after the model-wide requirements and its own separate release are met, with its own access entry [C516][C517]. An interrupted main read follows the stop clause, not the failed-gate disposition [C100][C518]. The per-seed skip and the allocation of the original model-level gates across the separate reads are adaptations specified by this contract, subject to the owner's approval of its exact final bytes [C516][C519]. Score only the registered T2 reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m) [C352][C353], including candidate matching as in K2; no dependency on curves [C219]. | Before the model's first T3 access require all three model-level pass receipts, including for any seed that failed usability, and require the exact four T2 reading-subset products for each registered seed to be digest-bound, sealed and individually inventoried by model, seed, method and original amplitude index. A missing inventory entry or an empty scope cannot authorize access [C460][C519][C520]. | Report available numerical results for passing seeds, but issue no item 9 or 10 interpretation unless all three pass. The E8 fallback is separate [C459][C210]. Use only saved, permitted keys and scalars for cross-seed work [C66][C516]; no truth reopen. One run per authorized read; stop on failure, no rerun with changed code [C66][C100][C219]. |
| T4 | Display-only N1 and N1b curves at 0.3, 1.0 and 3.0 m retain the registered T2 display [C354][C355][C356][C456][C457]. Before T4 access check the seed's passing T1 result and its own nonempty, named, sealed curve scope [C521][C522][C530][C531]. Require that seed's successful authorized T3, with separate T4 release and entry [C521][C522]. If its T3 was omitted, leave its curves unscored with no curve access entry, unless the owner expressly records a different sequence for that omission [C521][C522]. Disclose any exception; it changes no other gate or original amplitude index and cannot recast an interrupted read as an omission [C522][C518]. Per-seed gating, the placement of model-level gates, and the omission exception are adaptations specified by this contract, subject to exact-version approval [C519][C522]. Curves enter no reading rule [C217]. | Before the first curve access retain all three model-level pass receipts, including for seeds failing usability, and verify digest-bound seals for the named, nonempty curve scope fixed before release independently of observed readings [C216][C521][C522]. | At most three reads per seed. A block not both sealed and named at the authorized access stays unscored unless the owner separately rules; later arrivals do not authorize another read. Write only authorized scalars and permitted identity keys, not truth coordinates or frame-level errors [C66]; cross-seed work never reopens truth. One run per authorized read; stop on failure, no rerun with changed code. Round two stays in T1 and reuses main ledgers. An unavailable product limits its comparison only for lawfully obtained data and interpretation [C523]; it cannot waive a product gate or the K3b integrity stop [C02][C66][C89][C100][C521][C455][C523]. |

- T1 对 A04 的偏离：A04 原为每颗一次，噪声闸先于任何真值读取；补充 02 为两个新模型先分主读数、噪声读数，本稿再依 CL1035 写明每颗至多三次并披露。负责人原话仅“同意曲线另读一次真值”[C220]；主读数 → 0.1 m 噪声读数 → 曲线，是统筹提出[C357]。[C65][C66][C67][C202][C219][C220][C221]
- T2 的前向次数不含 O [C70][C71][C72]；方案 2.4 中的 12,591,428 是读法子集含 O 的次数，30,570,188 是全套含 O 的前向合计，不是曲线对应数 [C55][C423][C424][C426].

## Dependency disposition and handback

| Product / conflict | Current disposition and exact consequence |
|---|---|
| Native A/B inputs/actions and r4 command erratum | Accepted preparation is the cited review's evidence, not new formal prediction results; retain its CRLF wrapper erratum; no obsolete launch command is reproduced here [C04][C00] |
| Formal prediction ledgers, truth eligibility and per-seed CV gate | Pending separately authorized production/readback and scoring; counts above describe retained input support, not measured final outcomes; no endpoint value supplied in this contract [C00][N01] |
| Training-SDC C-train table | Pending same-seed SDC errors/cuts; W3 and C-train-dependent outputs remain pending; CL436 arm preparation currently requires the external table even for an otherwise C-eval-based analysis, so a future adapter must represent this logical separation without a dummy table [C08][C00] |
| K31 vs legacy reader | CL436 items18 has a reshape using 14, while the dispatch requires K31; copying it would misinterpret the menu; adapt by registered physical identities, preserving source estimands before any authorized scoring [C14][C00] |
| Three seeds and the legacy joint/noise consumers | With three seeds the registered joint path and the three-seed definitions apply (E8) [C19][C83]; read the noise subset under T3 and the display-only curves separately under T4 [C57][C58][C219]; under the E8 two-seed fallback the r2 text returns: pooled two-passer W reporting needs explicit model-specific signoff and the original noise/access conditions stay unresolved for their original uses [C19][C02][C00] |
| Native scores vs probability consumers | Main F0-29 and the sole labelled weight6 sensitivity resolve prior inputs; literal probability-derived results remain unavailable, rather than feeding sigmoid/log scores into probability consumers [C07][C09][C10][C11][C12][C00] |
| Perturbation, retest and round two | Bind repeated/perturbed outputs and their K31 protocol for retest/noise. Original-input round-two N6/S reuses original action predictions plus authorized nested fits and scoring inputs (K1). W3 separately depends on C-train. Noise production follows main-ledger production and may precede the main read; scoring uses separate authorized accesses for the reading subset and the display-only curves (T1–T4) [C57][C58][C210][C219]. A missing product never waives a T3 or T4 access requirement [C523]. For lawfully obtained results, mark only dependent quantities unavailable, subject to K3b and the registered interpretation rules [C523][C455] |
| Projection inputs/sites and planted evidence | S5/S6 site and product binding is fixed in K5; applicable measured planted-sensitivity evidence remains pending; source procedures are preserved without claiming transfer of their measured outcome or confirmatory status [C03][C41][C42][C43][C44][C218] |
| Scientific conflict | No contrary scientific ruling identified beyond the explicitly documented adaptation boundaries; remaining source-specific design/binding questions are not silently resolved by new thresholds or output substitution [C00][C29][N01] |

Document acceptance consists of mapping every dispatch item to the rows above and verifying the bound citations with the adjacent commit receipt; no new production test suite is delivered [C00][N01]. The document review's counterexamples are: relabelling F0-36 as score-free (P5/P6 fail), copying a K14 reshape (D3/K2 fail), using held-out calibration (D8 fails), maximizing S over S0 plus replacements (D10 fails), setting abstention total gain to zero (D10 fails), reading W1 as W2 (E3/E4 fail), calling two seeds the original three-seed noise study (E8/K3b fail), or holding a main reading until noise products exist (T1 fails) [N01]. These are review properties, not claims of executed synthetic tests [N01].

Permissible eventual paper statements must name the model, passing seed coverage, final/eligible population, menu, score view, decision-time information and forward cost, and endpoint resolution [C00][C02][C16]. Large oracle headroom with weak realized gains limits the tested rules at that resolution; discordant models limit a cross-model statement; neither establishes that useful neighbor information cannot exist [C00][C16][N01]. Preparation ends with this document and its source-validation receipt; model-specific signoff and formal prediction/scoring authority are separate events [C00].

```claims
C00 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\DISPATCH_WOMD_NDPNET_DENSETNT_ANALYSIS.md | 452fcfb1210251521bf35f5c7c1afcddd49734bee427623aaa52863b0b4f9967
C38 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C39 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C40 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C41 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C42 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
C43 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
C44 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
C01 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C02 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C03 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
C05 | sha | T5\cl279_womd_analysis_port\port\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C06 | sha | T5\cl248_forward_information\code\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C07 | sha | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | f2a090627eb0523e7c958462d00aade395a15e9a5896412285ceb3ef355d02ad
C08 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C09 | sha | T5\cl248_forward_information\code\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C14 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C15 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\SCIENTIFIC_SOURCES.md | 31d08f7a11d93f4407e47beebc561df91c484c97f7f1c725da5b4b8fca3fa533
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\POST_CHECKPOINT_PLAN_WOMD_20261203.md | 65f76845caff08029ea43f45e3925f99b8f33604c379ba07f8cbbadcde1c49bb
C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C19 | sha | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | fabbd9d118fdcd67a9feb36b99cb6c1f2ac07ea17aff1b40806bac27f9277448
C23 | sha | T5\cl698_strengthening_cross_model\OPINION_CL698_STRENGTHENING.md | ea4aa2c5af97fdb173799a883d620b3b9933a7c6ae51f996a7df93417f0679d1
C27 | sha | T5\cl259_direction_prior_selection_controls\code\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C28 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C29 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CONSULTATION_DECISIONS.md | 750faa80fb282ff7fb7405a8a86b37f976126e852ef7f40b610766f412ab3821
C30 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | 89 | contains "scores = out["pi"][center].sigmoid()"
C31 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | 605 | contains "F.log_softmax(scores, dim=-1)"
C32 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | 1003 | contains "pred_probs.append(scores[i])"
C33 | line | T5\cl248_forward_information\code\cl244_core.py | 56 | contains "return np.concatenate([p, [ps[0] - ps[1]], pts, end.std(axis=0)])"
C34 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 89 | contains "_, rep = assemble(common, ctxm, summary, dev.repl)"
C35 | line | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | 57 | contains "math.fsum(float(p[k]) * float(pm[j, k])"
C36 | line | T5\cl248_forward_information\code\cl248_core.py | 18 | contains "p = p / p.sum()"
C37 | line | T5\cl259_direction_prior_selection_controls\code\cl243_core.py | 72 | contains "def best_first(scores):"
C45 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\EXECUTOR_WOMD_ANALYSIS_SPEC.md | 21337c0bfa3edf2324830392350d4c77e029d8d793fecfc93cf98c7741e64ae6
C46 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CLAIMS_EXECUTOR_WOMD_ANALYSIS_SPEC_2.txt | 9c3b0577b4494aeb4be4d3c9bbe87f8aea84858ca79ef046d577008cb4693314
C47 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\claude-fable-5-2.md | dc7723c84b92e65d23fe107cfb1acf9c8a0039d1c7bd4508d3221e2dc8f2e842
C48 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\gpt-6.2-astra.md | 958df07dbc252bd7d4b5f1c6ffef2be1fc3598fee9baa5c1331bfa009d221dbe
C49 | sha | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244
C50 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | contains "[.025, .975]"
C51 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 228 | contains "ci[1] < 0"
C52 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 97 | contains "arrays, _ = ledger.load(w)"
C53 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 113 | contains "res = X8.score_ext("
C54 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "跨种子分析"
N01 | nocode | Prospective design decisions for these two models, scope of documentary delivery, mathematical deductions and boundaries of interpretation.
C55 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82
C56 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
C57 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C58 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C59 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C60 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
C61 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 41 | contains "每个非 ego 占用槽位恰好 L_w 次"
C62 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "同一 δ 下 N1b 的联合位移范数是 N1 的 √14 倍"
C63 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 49 | contains "共 14 × 32 次"
C64 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "N2 的抽取顺序"
C65 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "WOMD 上不另开读取"
C66 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "每颗种子读一次"
C67 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "第 9、10 项的闸先于读真值"
C68 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 390 | contains "只有两颗通过：用这两颗"
C69 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "缺一条时 T_B 与 S_B 记 NA"
C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^N2 per eps without O 3150786 \(S0 \+ D \+ R\) | exactly 1
C71 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^reading subset per seed .* 12294492 ratio to main 3\.7264$ | exactly 1
C72 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^curves per seed .* 17978760 ratio to main 5\.4493$ | exactly 1
C73 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^windows with L_w>=32 1121 | exactly 1
C74 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^S0 5858 D 148468 R 2996460 O 148468 total 3299254 | exactly 1
C75 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "SeedSequence([20261122,35,site_index])"
C76 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "S1–S4 用 1–4"
C77 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 28 | contains "273 · S1 · L"
C78 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 41 | contains "286 · S1 · Identity"
C79 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 138 | contains "at 4 or fewer"
C80 | line | T5\cl436_womd_reader_implementation\code\womdr\item12.py | 90 | contains "SeedSequence([20261118, 12, sidx, int(lex[w])])"
C81 | line | T5\cl436_womd_reader_implementation\code\womdr\common.py | 13 | contains "SEEDS = (20261006, 20261007, 20261008)"
C82 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 80 | contains "reshape(14, L)"
C83 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 54 | contains "three completed seed status records are required"
C84 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 145 | contains "Site means and readings exist only with at least two passers"
C85 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 151 | contains "A new hook after item 12"
C86 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 153 | contains "Outputs are written only through rows added"
C87 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 138 | contains "AutoBot, WOMD evaluation set, seeds 20261006/07/08"
C88 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "三颗登记种子中有几颗通过"
C89 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照：同意"
C90 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 22 | contains "r2 E8 的两种子适配文字保留作后备"
C91 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 45 | contains "就在看到任何读数之前退到两颗"
C92 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 98 | contains "\| site_index \| 5 \| 6 \|"
C93 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 65 | contains "31 × 32 = 992"
C94 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 61 | contains "联合范数是 N1 的 √31 倍"
C95 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 63 | contains "同一窗口同一次抽取的平移对两模型、三颗种子相同（配对）"
C96 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 20 | contains "two-seed interim"
C97 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 391 | contains "只有一颗通过"
C98 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "按 scenario_id 的 UTF-8 字节序升序，从 0 编号"
C99 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 103 | contains "直接用该模型 item 12a 实际抽到的供体，不重抽"
C100 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "真值运行只做一次"
C102 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 96 | contains "S5：NDPNet，WOMD 评估集"
C103 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 97 | contains "新模型扩展站点"
C200 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C202 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
C210 | sha | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618
C211 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | contains "best of 14L"
C212 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 248 | contains "larger displacement prevents"
C213 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "三颗种子全部训练结束之后"
C214 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 128 | contains "the second architecture gave"
C215 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 28 | contains "各模型主线读数的生产不再占卡之后"
C216 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "对三颗种子都有签收的通过回执"
C217 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C218 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 93 | contains "Pending new-model site/product binding"
C219 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
C220 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C221 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "三次读取的次序写成统筹的建议经负责人同意"
C310 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
C311 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 541 | ^.{16}(0\.5) | 0.5 | exact | single
C312 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 541 | ^.{16}(0\.5) | 0.5 | exact | single
C313 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{5}(0\.1) | 0.1 | exact | single
C314 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{60}(0\.05) | 0.05 | exact | single
C315 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{66}(0\.1) | 0.1 | exact | single
C316 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{71}(0\.2) | 0.2 | exact | single
C317 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{76}(0\.3) | 0.3 | exact | single
C318 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{81}(0\.5) | 0.5 | exact | single
C319 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{86}(0\.75) | 0.75 | exact | single
C320 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | \u039b = \{(0\.1) | 0.1 | exact | single
C321 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{39}(0\.2) | 0.2 | exact | single
C322 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{44}(0\.3) | 0.3 | exact | single
C323 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{49}(0\.5) | 0.5 | exact | single
C324 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{54}(0\.7) | 0.7 | exact | single
C325 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{64}(1\.5) | 1.5 | exact | single
C326 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 529 | ^.{7}(95) | 95% | exact | single
C327 | value | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | \[(\.025), | 0.025 | exact | single
C328 | value | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | , (\.975)\] | 0.975 | exact | single
C329 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 404 | ^.{13}(95) | 95% | exact | single
C330 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 238 | ^.{82}(98\.75) | 98.75% | exact | single
C331 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | ^.{8}(0\.01) | 1% | exact | single | 100
C332 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
C333 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
C334 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
C335 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
C336 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
C337 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
C338 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
C339 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | ^.{85}(0\.1) | 0.1 | exact | single
C340 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | ^.{157}(98\.75) | 98.75% | exact | single
C341 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
C342 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
C343 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
C344 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
C345 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
C346 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
C347 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
C348 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
C349 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
C350 | value | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 4 | ^.{88}(3\.7264) | 3.7264 | exact | single
C351 | value | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 5 | ^.{64}(5\.4493) | 5.4493 | exact | single
C352 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
C353 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
C354 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
C355 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
C356 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
C357 | value | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | ^.{44}(0\.1) | 0.1 | exact | single
C410 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | 学习率 (1)e-3 恒定 | 0.001 | exact | single | 0.001
C411 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | β = \((0\.9), | 0.9 | exact | single
C412 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | β = \(0\.9, (0\.999)\) | 0.999 | exact | single
C413 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = (0\.01)(?=[,：]) | 0.01 | exact | single
C414 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ (0\.02)(?=[,：]) | 0.02 | exact | single
C415 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ (0\.05)(?=[,：]) | 0.05 | exact | single
C416 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ (0\.10)(?=[,：]) | 0.10 | exact | single
C417 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ (0\.15)(?=[,：]) | 0.15 | exact | single
C418 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ (0\.25)(?=[,：]) | 0.25 | exact | single
C419 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ (0\.35)(?=[,：]) | 0.35 | exact | single
C420 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ (0\.50)(?=[,：]) | 0.50 | exact | single
C421 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ 0\.50,\ (0\.75)(?=[,：]) | 0.75 | exact | single
C422 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ 0\.50,\ 0\.75,\ (1\.00)(?=[,：]) | 1.00 | exact | single
C423 | value | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 81 | ^### (2\.4) 成本$ | 2.4 | exact | single
C424 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 83 | contains "12,591,428 次"
C426 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 83 | contains "30,570,188 次前向"
C425 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 127 | contains "抽 8,192 行"
C450 | sha | T5\cl1046_gate_contract_r3_candidate_cl1045\GATE_CL1046_CONTRACT_R3_READ_r3.md | acbc39ce2c19368ef69ef2dfefd8973f26df58fa53227447b03b1b0c6131ab60
C451 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 413 | contains "按下面的顺序判"
C452 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 408 | contains "并列冻结版第 5 项对应的 U32 行及其原有区间"
C453 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 558 | contains "得到最终评估窗口集"
C454 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 226 | contains "因输入缺失而无法连接时"
C455 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 232 | contains "牵涉原输入时，先要用户裁定"
C456 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 406 | contains "第 9、10 项每颗种子的量用 98.75%"
C457 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 407 | contains "第 9、10 项三颗种子的算术平均"
C458 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 111 | contains "R8 joint input paths observed ['NDPNet/main/20261006.access'"
C459 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 262 | contains "搜索读法不适用；只报通过的种子的数值"
C460 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 574 | contains "封存与闸的回执齐全并签收"
C509 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 63 | contains "The freeze record identifies the approved files and review receipts"
C510 | sha | T5\cl1050_gate_contract_r3_post_review_cl1049\GATE_CL1050_CONTRACT_R3_FINAL_READ.md | b73cd921c28637e0207fc07ae01e3e1f7a3ddc8796d6cea92c437cc9ac6c2d0c
C511 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "各支的量词照补充说明 03 第三节"
C512 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 159 | contains "two passing incoming sources required"
C513 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "各自输入的状态之后"
C514 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 32 | contains "withhold both item 9 and item 10 interpretations pending owner disposition"
C515 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 46 | contains "Report before or after only for pairs of events that occurred."
C516 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "可用性门的结果"
C517 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "闸先于读真值"
C518 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "中途失败即停，不改代码重跑"
C519 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 57 | contains "绑定最终批准记录"
C520 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 40 | contains "已封存的读法子集"
C521 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C522 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 42 | contains "A sequence exception changes no other gate."
C523 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 24 | contains "A missing product never waives a T3 or T4 access requirement."
C528 | ruling | T5\cl1054_dispatch_contract_r3_second_review_edits\USER_INSTRUCTION_20261212_2329_POSITIVE_CONTROL_BEFORE_MAIN_READ.md | 5 | contains "同意挡在主读取前"
C529 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 147 | contains "bind its final reader, adapters and configuration to the fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes"
C530 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "负责人的原话只有第 5 行那一句"
C531 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 41 | contains "单独放行，单独记访问"
C532 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "N2 的 T_B 是进入种子 B 的两条定向迁移比的平均"
```
===== Material D =====
# MTR post-training replication registration — signature candidate v2
Tier 1 - An incorrect mapping would misstate the secondary replication; recover by revising this unsigned draft before registration or label access.
Action: none

Revision basis: v1 is preserved unchanged. This v2 incorporates the adjudicated final review, rather than reopening its two original model answers. The adopted B3/B4 definitions, candidate populations and dataset-specific scientific boundaries remain in force. Final review and external-disclosure authorization for v1 were specific to v1's digest; neither is represented as authorization to send v2. This document grants no signature or execution permission. [C51][C52][C53][N03]

Status: English signature candidate, not signed or externally registered. Inputs are the preparation dispatch and its bound scientific documents, plus the specifically identified implementation and amendment references below. Output is this PC document. Downstream use is final cross-family review of these exact bytes, followed by separately identified owner signatures; expenditure authorized here is zero model runs and zero label accesses. Training on 142 remains with the original CL829 session. The release in force is CL635, checking discipline v4 and reviewer tools v5. [C01][C02][C13][C14][C30][N01]

## 1. The paper question and the comparisons that can answer it

The proposed paper sentence is: “For these independently fitted predictors, we report separately the hindsight opportunity under a fixed context budget, the gain recovered by the registered prediction-time policies, and the incremental held-out gain of selection over a one-forward correction.” AutoBot carries confirmation; MTR is a secondary replication with 31 surrounding agents. Agreement adds evidence across the fitted systems. Disagreement narrows the affected model, dataset and endpoint claim. Neither outcome establishes an architecture effect, universal unlearnability, or the causal importance of an agent. [C01] ( §§1,8)[C13][N01]

Here and below, X minus Y denotes the gain J(Y) minus J(X), not the arithmetic difference of the errors in the label order. Positive values favor X. J is three-second Top-1 ADE in mm. A declaration about opportunity is different from a declaration about a selector's recovery. The following interpretations are prospective inferences, not empirical findings. [C03] ( §§1–2)[N01]

| Comparison | Two explanations it separates, within its scope | How the paper changes with the result |
|---|---|---|
| Replacement headroom H versus native S0, accompanied by matched-search translations | A favorable edited context exists versus the apparent opportunity is comparable to maxima over generic small input changes | H above the model-specific reference establishes a hindsight opportunity in this single-replacement menu. A high translation branch weakens the claim that the opportunity is distinctive to replacing agents; a low branch supports that distinction for the registered amplitudes and interventions. H alone never establishes learnability. |
| theta1: learned deletion versus S0 | A prediction-time deletion rule realizes gain versus hindsight removal opportunities do not translate into gain for this rule | A wholly positive band receives a named main-text sentence even if AutoBot is unresolved. An adverse band identifies harm from this policy. A band spanning zero and worthwhile gains leaves recovery unresolved. |
| theta2: chosen deletion versus uniform deletion under the same firing gate | Selecting which agent to remove adds value versus firing on those windows is sufficient and removal identity adds little | Positive excess supports targeting within this menu. Low or negative excess limits or reverses that claim even if theta1 is positive. |
| theta3: chosen replacement versus the mean of its outgoing agent's row | Incoming-agent choice matters versus removing this outgoing agent and filling with an arbitrary eligible candidate explains the gain | Positive excess supports choice among replacements on the selected row. Nonpositive or unresolved excess prevents crediting incoming-agent selection. It does not compare different outgoing rows. |
| theta4: chosen replacement versus deleting the same outgoing agent | Filling the vacancy helps versus deletion accounts for the benefit | Positive excess supports a benefit from the selected refill relative to removal. Negative excess says refilling hurts on this selected support. It does not alone establish that the particular incoming identity was useful; theta3 addresses that question. |
| Held-out primary: N6 minus C-med | A frozen learned one-forward correction adds benefit versus calibration alone accounts for it | The primary sentence reports the signed increment and both registered band positions. A positive reading extends evidence for this correction to these held-out recordings; an adverse reading limits that claim. |
| Held-out key secondary: S minus N6 | Selection adds to a one-forward correction versus correction accounts for the gain credited to selection | Positive incremental evidence supports this tuned selection bundle over N6. A small upper band limits the increment; a negative band favors N6. A large S minus S0 without positive S minus N6 does not credit selection. |
| B3 directed oracle transfers and selected-action matrices | Source-selected actions retain gain on target fits versus useful actions are fit-specific; joint oracle/selector readings separate reusable hindsight opportunity from poor recovery by these selectors | Interpret off-diagonals beside own-fit diagonals and target headroom. High oracle transfer with weak selected gains even on the diagonal supports reusable opportunity that these selectors fail to realize. Low off-diagonals alone cannot establish failed portability when diagonals are already weak. Shared labels and training recipes remain shared explanations. |
| B4 switch/same-mode readings, with adopted exploratory native-winner split | Top-1 gain comes with trajectory movement versus it depends on changing which query wins | The existing readings constrain a Top-1 account; the adopted signed split can reveal improvement from winner switching while the native query worsens. That pattern prevents describing the whole gain as improved geometry of the original winning trajectory. |
| B7 additivity versus interaction, separately from projection/sign | Row/column structure approximates the replacement table versus pair-specific interactions are material; geometric sign certification versus merely associated signs | Additivity can justify economical approximation, subject to verified-action costs. Projection/sign bounds can certify specified action signs; neither additivity nor an algebraically guaranteed gain-side agreement identifies a behavioral mechanism. |
| Formal versus single-record certificate packing | The reading persists under the two packings versus it changes with numerical packing | Publish paired values and changed predicates, keeping the formal value primary. A changed result limits the scientific sentence to its packing. A bound crossing a threshold alone is not observed dependence. |

Sources for the table: C01 §§8.2–8.7, C03 §§1–3, C05 §§2–6, C06–C07, C15, C16 §4 and C19 §§5–6. The conclusions concern the tested constructions; the table introduces no new pass threshold. [N01]

## 2. Population, weighting, abstention and exposure already known

nuPlan development uses the matched 2,915 ego windows in 40 vehicle-days; 1,915 are replacement-eligible under the 31-agent budget. Preserve the same window identities, 30 scoring frames (+0.1 through +3.0 seconds), recording links and city strata. Average windows within recording, recordings within eligible vehicle-day, then vehicle-days equally. Report window, recording and day denominators for every restricted quantity. Empty days are NA, not zero. Conditional firing populations that differ across systems retain per-system bands; their three-system average is point-only. A required undefined system makes the registered aggregate NA. [C01] ( §8.5)[C03] ( §§1,1.3)

Let N be the eligible non-target population, n_occ the occupied non-target slots, and L the outside candidate count. The intended menu contains S0, n_occ deletion records and 31L replacements when L is positive. Physical deletion records on nonreplaceable windows remain available for the full-occupancy deletion reference. Policy deletion, its matched random comparator and policy-legal Hdel act on N greater than 31; N=31 with L=0 still contributes zero to theta1 and theta2. Replacement H=max(0,max D) and replacement policies are zero-extended on L=0. Abstention is an explicit zero action, not a missing key. Preserve signed gains in transfers and realized policies; truncating these gains at zero would change the estimands. [C03] ( §§1.1,1.2,3)[N01]

Known evidence at drafting is not MTR evidence:

- AutoBot's four three-system development theta bands contain zero and lie below its own Delta. The historical registered positive control did not pass. Therefore an available MTR–AutoBot development comparison enters the position-statement cell, not a same/opposite-direction claim based on point signs. [C01] ( §§8.4–8.6)[C16] ( §§2–5)
- The accepted CL800 planted-signal reading is available: recovery depends on signal form and scale; its main replacement form has an inconsistent boundary, while the sparse and deletion forms have their reported lowest reproducible tested level. The reading explicitly does not establish absence of learnable signal or sensitivity outside tested levels. It does not certify MTR's policy pipeline. This is disclosure of the existing reading, not a fresh reanalysis of its protected inputs. [C23] ( §§3,5,8)
- AutoBot development informed the selection of N6, S(F0), comparators and descriptive strata. Retain their historical post-development status; MTR prespecification does not retroactively make AutoBot exploratory evidence confirmatory. The WOMD precedent was also written after those development results. [C05] ( §§0.2–0.5)[C12] ( §§0,7)
- This task has not inspected MTR model scores, future labels, or live training. At signature the owner completes the separate A/B knowledge declarations in §12 from actual knowledge at that time; this statement does not certify that nobody else has seen results. [N01]

## 3. Action meaning and adopted model substitutions

The documented shared editor generates actions from fixed slot IDs and candidate IDs. Its deletion removes the outgoing row, shifts later rows left and zero-pads the tail; its replacement inserts the specified candidate into the freed tail. Its consumer forwards those constructed rows, retaining action keys and checking restored identities. The source still binds AutoBot's 14-agent/six-mode constants, so this is evidence for the reusable operation, not proof that an MTR evaluation entry already implements it. [C25][C26][C27][C31][C32][C33]

For MTR, the reviewed encoder derives object validity from whether any historical mask bit is true and carries that mask into attention. Thus an all-false history mask expresses an absent object at this interface; zero coordinates with a true mask do not express the same input. This static finding does not prove numerical equivalence between compacted and in-place edits. [C28][C34]

**Owner-adopted blind action convention:** retain compact-then-pad deletion and compact-then-tail replacement as the main menu; retain a separately identified in-place comparison. Example at capacity: native [ego,A,B,C,...,AE]; deleting B yields [ego,A,C,...,AE,pad], with the pad mask false and every moved object's history, masks and derived positions moved together. Replacing B by outside candidate Z yields [ego,A,C,...,AE,Z]. The in-place alternatives are [ego,A,pad,C,...,AE] and [ego,A,Z,C,...,AE]. Target, map and the other objects are fixed. No new candidate is admitted by deleting B; reranking the raw scene after removal would instead mix deletion with admission and is outside this deletion estimand. [C03] ( §3)[C15][N01]

This resolves the intended counterfactual input. The remaining evidence needed from the later evaluation preparation is the MTR-specific producer and consumer binding: fixed native/candidate membership before editing; row transform and mask propagation; actual 32-slot editor call; MTR adapter inputs; stored post-action identities; no reranking/admission call between editing and forward. The current reference editor cannot close that runtime binding. The owner has selected compact editing for the main analysis and in-place editing for order sensitivity. Remaining runtime bindings are execution evidence, not reopened scientific choices. [N02] [C01][C25][C26][N01]

**Output binding already settled:** store 64 post-softmax probabilities in query order, 64 query trajectories for the first 30 frames and xy, and six NMS-kept query identities and their returned order. Top-1 is the highest stored probability, exact ties resolved by lowest query index. Query identity is within a fit. Probability-weighted ADE uses the full 64-vector without renormalization; minADE@6 uses the retained six. Cross-fit query numbers have no shared behavioral meaning. [C01] ( §10.3)[C02][C15]

### 3.1 Candidate populations: adopted conventions by scientific use

Let Q be the 64 raw query IDs of one checkpoint; let R(a) be the six NMS-kept raw IDs for input/action a, recorded with their suppression-return order. IDs survive suppression: returned position 0 is not a persistent query ID. q(a) is argmax probability over Q, with exact ties broken by lowest raw ID, as already signed. For every packing and forward, the six candidates and their order are exactly those actually returned by NMS, including ties [C44]. Do not reorder tied NMS outputs, rerun suppression with a different tie rule, or force the full-64 Top-1 into the returned six. The signed lowest-raw-ID tie rule governs full-64 probability Top-1 independently of NMS return order. [C44][C45][C46][N02] The raw-ID map and R(a) accompany each input so a change of membership can be distinguished from movement of a trajectory. These are owner-adopted model-specific definitions; they do not assert that a deployed scoring implementation has already been verified. [N02] [C01][C35][N01]

| Use and scientific question | Candidate population, winner and adopted binding | Interpretation and reason |
|---|---|---|
| F0 for N6 and S: can a capacity-matched representation support correction and selection? | Native S0: columns 1–18 are the inherited context vector; 19=N/100; 20=L/100; 21=cached anchor speed; 22–27 are the six retained probabilities in suppression-return order, without renormalization; 28 is largest minus second-largest probability over Q; 29–34 are xy of q(S0) at 1, 2 and 3 seconds; 35–36 are population SDs of the six retained 3-second x and y endpoints. Use the same 36 columns, scaling rules and convention for N6 and S, with separately fitted weights. | The six values retain selected probability mass, not a normalized six-mode distribution; positions denote ranks after suppression rather than fixed raw queries. This preserves dimension, not identical feature meaning to AutoBot. Conclusions are conditional on this representation. Comparing encodings using labels is outside this registration. |
| u1–u5: does the native forecast distribution identify difficult/high-headroom windows? | Use Q and its softmax probabilities summing to one; q(S0) is the probability winner over Q. u1=1−pmax; u2=−(pmax−psecond); u3=−sum p log p, with zero terms zero; u4=sum p times trajectory ADE to q(S0); u5 is the square root of the probability-weighted squared endpoint distance from the probability-weighted endpoint mean. Preserve seed-20261007 scope, units and downstream supports. | Full Q measures native distribution uncertainty without conditioning on NMS survival or renormalizing away discarded mass. Entropy is over 64 queries; its absolute value is not directly comparable with six-mode entropy. This is not uncertainty of a conditional retained-six distribution. |
| Native-mode placebo: how much hindsight improvement is available by choosing an offered native trajectory under true versus placebo futures? | Use the actual six native candidates R(S0) in their returned order, with signed q(S0) as an independent no-action baseline. For each true/placebo target choose minimum ADE among these six, resolving exact error ties by lowest raw ID without altering the candidate list. Define H_nat=max(0, ADE(q(S0))−min over r in R(S0) ADE(r)); apply this same definition to real and placebo targets. The no-action baseline remains available even when q(S0) is outside R(S0). [N02] | This isolates selection among offered modes without editing context or rerunning NMS under placebo futures. Use the inherited two action populations and donor missingness rules. A 64-query oracle would measure a larger search menu and is not silently substituted. If a probability tie leaves signed q(S0) outside the six returned candidates, retain the eligible window and disclose the baseline-outside-menu case and its count. This adds no candidate edit and removes no eligible window. [N02] |
| Projection/sign primary: what does geometry certify about the error-best offered trajectory after deletion? | For S0 and each deletion separately use R(a); choose the lowest realized ADE among the retained six, ties by lowest raw ID. Compare the chosen edited trajectory with the chosen native trajectory using the inherited projection/remainder definitions. “Best-mode switch” means changed raw ID, not changed returned position. Record whether either selected ID left/entered the other input's retained set. | This is geometry of the error-best retained-six output, including effects of NMS membership changes; it is not improvement of a fixed query. Report membership changes alongside switches so suppression changes are not mistaken for pure geometric improvement. |
| Projection/sign Top-1 companion, and B4 | Use probability winner q(a) over Q. Projection/sign's Top-1 companion uses native and edited probability winners; B4 separately scores the edited trajectory of the fixed native raw query q(S0), even when it is no longer NMS-kept. | Separates probability-selected performance from error-best-six geometry. The B4 anchor allocation concerns trajectories and winner identity, not a probability-only mechanism. |
| Signed secondary error metrics | Probability-weighted ADE uses Q with its full softmax weights and no renormalization. minADE@6 uses R(a), chosen by realized error, not probability. | These already signed definitions remain distinct from the adopted feature and diagnostic mappings. |

The F0 source is C03 §3; the u formulas are C39; native-mode placebo is C12 item 12a; projection/sign definitions are C29. The owner adopted the MTR substitutions above with actual NMS return values and ordering. No comparison among alternative encodings or populations on labels is part of this candidate. [C03][C12][C29][C39][N02]

**Projection sample identity.** Publish separately named MTR development and MTR held-out rows, analogous to the Wayformer S4 and S3 readings on the same respective nuPlan windows/recordings. Existing S4 and S3 entries name Wayformer and remain Wayformer entries. MTR neither replaces them nor supplies an additional independent sample. The architecture comparisons on the same held-out recordings, including AutoBot S2, Wayformer S3 and the separate MTR row, count as one shared sample; the development row remains a same-sample check. Keep model identity and sample identity explicit in tables and prose. [C47][C48][N02]

## 4. Checkpoint designation and label-free boundary

**Owner-adopted blind scientific designation:** for each of seeds 20261006/07/08, use the checkpoint at completion of epoch 40 of its predesignated run, preserving that run's attempt lineage. This scientific selection is fixed by the owner's present blind ruling, separately from the configured training duration; final signature of this exact candidate still follows review. [N02] Do not choose the best loss or use early evaluation to select the checkpoint. [C01][C35] If the stored epoch counter is zero-based, verify that it represents completion of epoch 40; do not infer completion from a filename. Preserve attempt lineage, pre-start designation, model/config/input identity, file and per-tensor digests, source receipt and second-host archive receipt. An interrupted attempt is not a new independently chosen fit. [C01] ( §§6,8.7)[C14] ( §2)[C21][N01]

| Seed | Designation and attempt evidence available to this draft | Designated final epoch | Source and archive binding to return |
|---|---|---|---|
| 20261006 | Release names cl829-mtr-nuplan-s20261006-a0002 after a0001's pre-first-microbatch runtime failure. This is a release record, not a new observation of training progress. | 40 completed | Source under <path>; archive <path>. Final file, hashes, epoch lineage and matching receipts: pending the original executor's delivery. |
| 20261007 | Seed-specific LANDED config; final attempt ID and actual prior-run lineage pending its own designation/release receipt. | 40 completed | Local source path pending; archive <path>. Final file, hashes and source/archive receipts pending. |
| 20261008 | Seed-specific LANDED config; final attempt ID and actual prior-run lineage pending its own designation/release receipt. | 40 completed | Local source path pending; archive <path>. Final file, hashes and source/archive receipts pending. |

The table uses C21 and C22. nuPlan inputs are the twenty local roots under <path>, with each seed's landed order and anchors. The lab-drive archive replaces the older PC-receiver proposal. This preparation performs no server connection, copy, monitoring, restart or training change. [C20][C21][C22][N01]

Credit the accepted short segment's S6, S1, S2, independent-start and S3 evidence within its tested card, entry and prefix. S4 remains an evaluation-forward task on each designated checkpoint. Future fields are zero/synthetic inputs to the evaluation adapter, losses discarded, with the retained synthetic future-independence check; do not read real evaluation futures merely to satisfy a model interface. Label-free trajectories and probabilities are distinct from native ADE, action gains and F3, which require separately authorized labels. [C01] ( §§5–6,10)[C20]

nuPlan development formal packing is consecutive within-window groups of 128, the actual partial tail, no companion rows, plus a separate one-action certificate ledger. The coordinate investigation and failure lines remain 0.1 mm and 1 mm. Packing-induced Top-1 flips are counted with probability margins; they do not fail by themselves. Other repeated-forward/permutation requirements retain their own scope. A coordinate failure is investigated before scientific interpretation, and the certificate never silently replaces the formal ledger. [C01] ( §§10.1–10.3.6)[C19] ( §§1–3)[N01]

Formal scoring and its receipt precede certificate scoring in the same authorized access after F3. Store the permitted scored primitives separately. Later certificate-derived policy readings hold formal choices, support/memberships and Delta fixed; there is no certificate refit. A certificate-side failure leaves the formal receipt intact and supplies no additional access. Exact comparisons govern when available; rigorously enclosed bounds apply within their registered scope when exact comparisons are unavailable. Keep absent, unusable and unreproducible bands distinct. Noise and non-ego ledgers are outside this dual-scoring scope. [C01] ( §10)[C19] ( §§5,5A,6)[N01]

## 5. nuPlan reuse map

This is a grouped item-by-item mapping of C03. “Carry” retains the cited definition, denominator, grid, tie/NA rule and uncertainty. “Substitute” changes MTR identity, K=31, native outputs and own-model fitted quantities. “Omit” or “decision” is explicit. D means the development support and three-level weighting in §2; H means the separately released held-out eligible support with the same three-level weighting. Per-system and common-support policy scalar bands are nominal 98.75% city-stratified studentized day bands; ratios, ranks, shares, strata and search-budget diagnostics remain point-only unless the cited row expressly provides a band. Headroom's three-system mean is point-only. No table row changes those scopes. [C03] ( §§1,2,6)[C16] ( §4)[N01]

| IDs / source group | Disposition, population, action and comparator | Upstream artifact → downstream reader; paper consequence |
|---|---|---|
| §1.1 S0, R_swap, H_cv tuned/fixed, G_direct, forced G_direct, P_del, Del_rand | Substitute on D. Native; exact uniform 31L replacement; geometric rule; own nested fitted replacement/deletion. Fixed H_cv keeps tau=0; forced G_direct reuses fit with tau=-infinity. Positive gain is reduced J. | MTR keyed action scores + history/folds → policy report and theta table. Separate recovery from opportunity and targeting from firing. |
| §1.1 G_rank | Carry as D exploration; original pairwise ranking loss and sampling, independently reported; no held-out or P7.9 role. | Own training action table → exploratory ranking report. A result changes this ranking construction's account, not the registered policy conclusion. |
| §1.1 V-add / V-loso | Substitute 31×L additive training targets; L=1 retains original targets. Other-two-fit mean for V-loso; target model's true labels select and evaluate. | Development scored grids → own nested diagnostic fits. Report U, Del, F, firing rates and paired daily U differences; separate additive compression or cross-fit shared structure from the main fit. |
| §1.1 theta1–4, positive control, B* | Carry meanings in §1 and abstentions in §2. B* selected on matched support by own nested OOF ADE, ties S0, R_swap, H_cv, G_direct. | Formal scores and frozen choices → policy report, §8.6. An incomplete required fit is not a negative control result. |
| B1 replacement H, policy Hdel, Hcomb, regret and recovery ratios | Substitute K and native outputs on D; distinguish policy deletion from full-occupancy deletion. Regret and U/H use the same action domain and weights; zero ratio denominator is NA. | Action scores → oracle/policy tables. Opportunity is an upper bound for this action menu, not arbitrary multistep selection. |
| B2 W, boundary, uniform distribution, cross-fit native gaps, baseline dispersion | Carry with MTR menus. Boundary is outer occupied versus nearest outside; retain ties, negative/undefined gaps, original distance strata, random within-window SD and daily H/W rank descriptions. | Scores + history distances → descriptive tables. Distinguish broad sensitivity from a rare maximum; report harms as prominently as benefits. |
| B3 H ranks, within-window D ranks, oracle transfer, selector transfer | Carry shared action identities and signed target gains; six directed oracle pairs and each selector's full 3×3 matrix. H ranks on replaceable and zero-extended supports; conditional ranks retain exclusions. | Three scored grids, source oracle winners/OOF action identities → CL168-style transfer and policy readers. §6 specifies the portability claim. |
| B4 switches, H share, same-mode H, probability gaps, weighted ADE, minADE@6 | Substitute MTR query identities and §3 score definitions. Retain maximizer tie/switch-disagreement counts, raw shares and weighted indicator means; show Top-1 endpoint displacement. | All-query predictions + action scores → B4 reader. §7 distinguishes existing reading from the adopted anchored split. |
| B5 L, speed, added-window strata | Carry D strata with label-free MTR positive-L type-7 terciles; L=0 separate. Keep speed cutpoints and 30-window/5-day display rules. | History and provenance → stratified J/H/W/U. Locate heterogeneity without turning observed-error strata into deployable difficulty prediction. |
| B6 ego and non-ego VEHICLE native baselines | Substitute own native checkpoints; all three fits. Non-ego records average within recording then day. | Native score tables → baseline reader. Exposes model usability and target-population differences. |
| B7 full-table additivity and F decomposition | Substitute 31×L, L≥2. Carry row/column/residual SS, adjusted interaction, R², SST=0 counts, rank associations, winner hit and realized/H descriptions; repeat secondary metrics. | D/F grids → CL172/176-style additivity reader. Approximation quality constrains an interaction claim; it is not a projection/sign result. |
| B7 cross and random connected designs | Substitute 31+L−1 and min(31L,2(31+L)); retain registered sampling/ties and MTR stream identity. | Partial scored grids → fitted predictions and separately verified actions. A predicted maximum is not a verified gain. |
| B8 E-rand, E-add, E-prox, E-sel | Carry six budget labels with M=31L, both best/worst sides, eligible positive-H/W supports, valid-rank support and exclusions. E-add includes fitting and validation costs; E-sel uses own OOF scores. Point-only. | Budgeted actions and frozen rankings → efficiency reader. Distinguishes useful search efficiency from unverified extrapolation. |
| B9 structural zeros/full-slot deletion | Carry both denominators; all occupied deletion versus replacement-policy legal deletion. | Full menu and eligibility → zero/coverage table. Prevents a favorable conditional subset becoming a full-population claim. |
| B10 invariants, writeback, permutation, map order, packing, T6 | Substitute final MTR checkpoints and map/input identity. Adopt signed packing §4. The obsolete 403-record Wayformer map count is not an MTR count; Amendment 01's effective-tie principle needs MTR's own inventory. | Final checkpoints + history input/ledger → numerical interpretation record. Action/input effects remain distinct from packing effects. |
| B11 daily H/U correlations; F1 2A/2B/2E; D-dev D2 | Carry applicable tuned H_cv/G_direct and daily supports, ID/date clustering, leave-one-unit ranges and dependency review. | Daily contributions + safe ID/date links → dependence/descriptive reports and later 7b dossier. No new independent vehicles are created by resampling. |
| P7.1–P7.11; P6 complete selection table | Carry U, two firing rates, regret/ratio, Del/F/excess, harm/tails, concentration, secondary metrics, full/eligible supports, predicted-versus-realized fired means, L/speed and daily ranks. R_swap keeps its exact-expectation special reporting. | Own frozen OOF choices and scores → policy report. Keep benefit, harm, concentration and resolution visible; final nonnested selection U is labeled optimistic. |
| Good-action width; candidate-count alignment | Substitute K; n=1,2,4,8,16,32 with registered 200 draws, both common L≥32 and individual L≥n supports; H/W curves, J strata, gaps, positive/negative fractions and their original denominators. | Full grids → CL155-style descriptive reader. Separates search volume and action abundance from average gain. |
| Best/worst decompositions; replacement/deletion/union | Carry signed removal/refill identities, sign groups, row/column references and both deletion domains; MTR-specific m, separate from Delta. | D and deletion scores → CL158-style decomposition. Determines whether refill repairs/amplifies removal; avoids treating a tautological sum as mechanism evidence. |
| Three-metric cross-evaluation; constrained headroom | Carry same chosen actions under three metrics and original tolerance versions; substitute full-64 weighted ADE and NMS-six minimum. | Stored predictions/scores → cross-score report. Metric disagreement constrains Top-1 claims; it is not a new success veto. |
| Concentration and extreme cases | Carry fixed top-20 review, sorting and leave-day-out definitions; no case deletion. | Scored contributions → descriptive case/concentration report. Shows whether the mean is dominated by a few windows. |
| S0 uncertainty correlations, capture curves, strata and conditional means | Seed 20261007; full-64 MTR probability-population mapping in §3.1. Preserve random-order reference, original support, and seed-specific 1% native-error m. | Label-free S0 summaries + scores → uncertainty reader. Asks whether prediction-time summaries locate opportunity; no policy claim follows from actual-J sorting. |
| Outgoing/incoming rank transfer; winner additivity accounting | Carry three pairs, both directions, common finite support, exclusions and declared bands; five-term accounting including L=1. | Scored grids and source winners → rank/additive-transfer reader. Distinguishes outgoing versus incoming portability; five terms reconcile with independently computed target gain. |
| Non-ego R1 and oracle/additivity/transfer/ego-involvement/history/speed/paired-ego rows | Substitute center-specific 31-slot menus. Carry designated seeds 07/08, fixed center selection, no redraw, coverage rules and shared-window comparisons; baseline B6 remains three fits. | Separately released center ledger → non-ego reader. Divergence limits the claim to ego; no non-ego policy or Delta verdict. Outside packing dual scoring. |
| A13 city, graph block, historical date, daily distribution, five influential days, window weights, positive shares | Carry each original descriptive support; retain day-equal primary mean and uncertified-city limitations. | Daily contributions + provenance → heterogeneity appendix. Narrows population scope, not a causal exposure estimate. |
| §2.1 C-med, N6, S; N6-1se, M1, M2; H_cv/G_direct/P_del | Carry H endpoints and descriptive roles; fit each on MTR's development data, freeze before held-out inputs. N6 and S are prespecified, not reselected among alternatives on MTR dev. | Own blind final fits → held-out prediction-time actions → single-join reader. Separates frozen correction, selection and calibration. |
| §2.1 W-N6 and W-S, system/recording matching; A-S; allocation differences | Carry matched action counts, finite pools, shortage NA and same-S-firing exact mean. | Frozen P_diff, actions and matching maps → five matched contrasts and allocation table. Separates targeting windows, distributing interventions across days and choosing actions. |
| §2.2 O1–O21 and second-round B1–B3 | Carry endpoint hierarchy, coverage, O3 original grid IDs, O4 blind cuts, O5/O13 difficulty×L, O8 speed, O10 ranking, O16 forced-abstention counts, O19 donors, O20 allocations, O21 rebuild; other IDs retain their cross-referenced roles. Adjusted/unadjusted correlations use identical finite windows. | Frozen fits, history and safe keys then authorized scores → held-out descriptive reader. Does not reselect windows using realized J. |
| §2.3 exposure | Carry history census and held-out four-flag margins plus tight/wide hit exclusions, with original support/display rules. Omit exposure retraining, paired retrained-model effects, placebo/T3/append triggers and selector exposure, as scoped in C01. | Training membership + safe exposure keys → observational sensitivity tables. Does not identify the effect of training exposure. |
| §2.4 N1/N1b/N2 and option C | Substitute 31L searches and 992 U32 prefix; carry amplitudes, matched randomness, signed retest gains and §8.6 ordered branches. | Separate perturbation ledgers → noise readers. Separates generic search response, same-fit stability and incoming transfer. |
| §3 constants/fits and §5 access sequence | Substitute MTR native/config/input/columns/checkpoint identities; carry own-model nested fits, model-specific Delta and m, data-dependent cuts and later release points. | Bound input and fitted artifacts → scoring/registration handoff. Training and evaluation are different authorizations. |
| SR-error, E-grad, cross-architecture action transfer | SR-error remains development exploration; E-grad deferred without an executable frozen definition; cross-architecture action transfer omitted without a shared action-domain registration. | No new computation in this preparation. Cross-fit MTR transfers remain in B3. |

**nuPlan B10 in-place writeback scope.** Incorporate C03 B10's CL137 writeback row: MTR seed 20261007, compact versus in-place writeback on every replacement in the bound timing list. Bind the MTR 31-slot inputs and corresponding timing-list identities at the label-free stage. Retain that row's inherited readout, comparing the same replacement identities under the two writebacks; this is order sensitivity, not an additional all-seed scored endpoint. The per-seed fixed-permutation and changed-batch work remains distinct and retains its own scope. The historical Wayformer map count is not an MTR timing-list size. [C03][C54][C51][N03]

## 6. B3: portability of hindsight actions and prediction-time selectors

For each directed source-to-target pair, select the positive source-fit oracle action with the registered slot/candidate tie order or explicit abstention. Evaluate that same action identity on the target fit's same window; divide the weighted target gain by target headroom for the transfer ratio. A negative transferred gain remains negative. Missing keys are integrity failures, not abstention. Report all six directions and target-normalized denominators, alongside H ranks and action ranks. A high correlation of window H does not imply portable actions within a window. [C03] ( §§1.2–1.3)[C07] ( §2)[N01]

Separately report the complete 3×3 matrices for fitted H_cv, G_direct and P_del selectors. Entry M(s,t) is the day-equal gain on target fit t of the source fit s's nested OOF action on that same window; M(s,s) is its own-fit realized gain. The inherited producer writes those OOF action identities, and the matrix consumer evaluates the same identities against target losses. It does not apply a source-trained function to target features and select again. [C36][C37][C38]

Use the paper sentence: “Actions selected out of fold on the source fit retained/lost gain on the target fit on the same windows.” Read signed off-diagonals beside both relevant diagonals, target H and the directed source-oracle transfer ratios. High oracle transfer, with weak diagonal and off-diagonal selected gains despite target headroom, supports reusable hindsight opportunity that these selectors fail to realize. High oracle transfer and strong diagonal but weak off-diagonal selected gains locate the limitation in the source selector's chosen actions, despite a portable hindsight opportunity. Strong selected diagonals with low oracle transfer and low selected off-diagonals support fit-specific useful actions. Strong selected off-diagonals support reuse of these selected actions on these fits. If the source diagonal is already weak, its weak off-diagonal supplies little evidence about lost portability. These are joint descriptive interpretations, without a new threshold for “high” or “weak”; publish values, existing bands and denominators. No pattern establishes impossibility of learning or transport of a fitted rule to new features. [C36][C37][C38][N01]

A shared future and training recipe prevent interpreting action reuse as causal agent relevance. Outgoing/incoming ranks and additive accounting further locate which part transfers. No newly matched random-transfer endpoint is added here. [C03][C15][N01]

## 7. B4: adopted native-winner anchored split (exploratory)

The existing switch rate asks whether native and edited Top-1 query IDs differ; same-mode headroom maximizes gain over actions whose own winner remains the native winner. Neither quantity scores the native winner's edited trajectory when another query wins. Preserve both existing quantities. [C01] ( §8.2)[C03 B4][C15]

Adopted exploratory addition: for a fit, window and selected action a, let q0 be the native winner and qa the edited winner. Define E0=ADE(native q0), Ea0=ADE(edited q0), and Ea=ADE(edited qa). Then total gain E0−Ea=(E0−Ea0)+(Ea0−Ea). The first term measures movement of the native-winning query; the second measures changing the winner relative to that anchor. Both terms are signed. The identity follows by cancellation and is not itself a validation of scoring. Query indices are compared within a fit, never across fits. [C15][N01]

Adopted support: two separately reported full-window panels, (a) the registered best positive replacement or abstention and (b) the formally fitted nested OOF primary G_direct action or abstention; no pooling of panels. L=0 and abstention contribute two zeros. Report day-equal terms on the same formal support as their total, plus switched/unswitched contributions and counts; do not reweight by the number of actions. With an unchanged winner the switch term is zero. Report points, no new inferential threshold. For example, a positive total with a negative movement term and a larger positive switch term changes “the original winning trajectory improved” to “the Top-1 gain was supplied by a winner change despite deterioration of the native-winning query.” [N01]

**Adopted scoring chronology and scalar scope.** The owner adopts both panels and the following minimum additional scalar output for the planned join; final signature and access release remain separate. The oracle and OOF panels have different selection times. [N02] [C35][N01]

1. Before labels, bind native and edited raw IDs, trajectories, probabilities, packing and action keys. Native q0 and each edited qa are known; neither the future-best replacement nor the nested OOF G_direct action is yet known. [C01][N01]
2. In the first authorized join, formal scoring produces the existing keyed Top-1, weighted and minimum losses/gains. The oracle panel can subsequently select its maximum from these scores. The OOF panel cannot yet specify a single selected action: formal scores supply the training targets for nested fitting after the required scale locks. [C19][C37][N01]
3. The documented permitted action-level aggregate losses do not establish that ADE of edited q0 is retained. Top-1 ADE equals it when qa=q0; a weighted ADE and a six-mode minimum cannot in general recover it when qa differs. Stored trajectories alone cannot recover realized ADE after labels are closed. No inspected output schema proves that existing retained outputs already suffice. The adopted scope extension is **one scalar Ea0 in mm for every legal replacement with qa different from q0**, keyed by seed/checkpoint, window, action and packing, plus the already label-free q0/qa IDs. Unswitched replacements reuse edited Top-1 ADE; abstention uses E0. This covers every potentially selected replacement for both panels, without retaining future coordinates, per-frame errors or 64 per-query ADEs. [C19][C29][C35][N01]
4. Write formal outputs and their receipt first; score certificate primitives later in the same access, under §5A order and independence. Retain the same extra scalar under each packing's own native raw-query anchor whenever its edited winner differs. Define q0_F from the formal native forward and q0_C from the certificate native forward, each by signed full-64 Top-1; do not substitute q0_F for q0_C. [N02] Keep separate keyed formal/certificate products. Certificate failure leaves formal products intact and does not reopen access. This candidate explicitly incorporates those additional scalar outputs and the exploratory reading; the original §5A alone did not supply that extension. [N02] [C19][N01]
5. After native Delta is locked, formal nested fitting/selection produces the per-window G_direct OOF action identity; bind its digest and source scores. Join that identity to the retained primitives to recover Ea0, calculate both signed terms, and aggregate zeros on abstention. The oracle panel uses the formal future-best action or abstention, explicitly labeled hindsight; it is not pooled with OOF. [C19][C37][N01]
6. For the adopted certificate sensitivity, hold the formal panel action keys, support, membership and weights fixed; evaluate their decomposition using certificate losses and its packing-specific native anchor. Report any anchor-ID difference alongside paired terms. Do not reselect or refit the OOF panel on certificate scores; do not call this a same-anchor comparison when the native ID changes. There is no new a-priori bound for the split. A separate reoptimized certificate oracle, if reported under existing headroom rules, is not this fixed-action panel. [C19][N01]

Both panels and the minimum scalar retention scope are adopted in this candidate. This adds arithmetic/storage in the planned scoring access, no model forward and no second label access. Report the two panels separately, comparing each pair of signed terms with its own total gain and retaining abstentions. If oracle gain comes mainly from winner changes while selected-action gain does not, the oracle explanation does not carry over to realized selected-action gain. Neither term alone identifies a probability-only mechanism or a physical traffic change. The native-query anchor makes this an interpretable allocation, not a unique causal decomposition. [C41][N02]

## 8.6. nuPlan scientific outcome clauses — separate signature scope

This section completes the scientific outcome map excluded from the MTR design signature. Its signature covers nuPlan development and the later held-out round, together with the nuPlan definitions and adopted choices in §§1–7 and §11 on which these readings depend. It does not sign Annex W or authorize any label access. Final cross-family review precedes the owner's signature of these exact bytes. WOMD has the distinct signature scope in Annex W and §11. [C02][N01]

### 8.6.1 Native usability, scale and first-round outcomes

**Scale availability and F3 are distinct.** Keep the signed definition Delta_MTR = 0.01 times the arithmetic mean of the three registered seeds' formal-ledger native day-equal S0 Top-1 ADEs, in mm. When these three required native values are valid and available through the registered accesses, calculate and lock that scale before computing or seeing any formal or certificate policy gain. A seed's failed F3 does not by itself erase a valid, lawfully available native input from this three-seed formula. Report the seed's F3 disposition separately; failure retains its existing restriction on downstream scientific interpretation and does not select a replacement run. [C01][C51][N03]

If any of the three required native values is unavailable or invalid, Delta_MTR is unavailable with the named missing input/reason. Do not replace it with the mean of two passing seeds, a single-seed value, AutoBot's scale or a certificate-derived value. Do not add an access to obtain a missing value. Availability of a scale or an error number does not confer eligibility for downstream scoring or held-out evaluation. [C01][C51][N03]

| Condition when Delta_MTR is unavailable | Reporting consequence |
|---|---|
| Native errors, usability dispositions and label-free numerical checks are available | Report these with seed identities and their existing interpretation limits; a failed seed does not become scientifically eligible. |
| Otherwise eligible per-fit action descriptions or scale-independent quantities are already available under authorized stages | Retain their defined numerical values, permitted bands, supports and reasons for missing values: for example eligible per-fit headroom in mm, ranks, additivity or an eligible directed pair. Interpret none as a Delta comparison or as a complete three-fit claim. |
| A reading requires Delta_MTR | Mark its Delta state, Delta-normalized quantity and dependent outcome sentence unavailable. This includes H-above-Delta and all-policy-below-Delta propositions, positive-control scale decisions, half-width/Delta ratios and the joint zero/Delta cross-model theta cells. |
| A scale-independent numerical contrast or zero-position description would otherwise be valid | Retain it under its own eligibility, authorized-computation and band rules, with the missing scale stated; do not use it to fill a Delta-dependent cell or strengthen a required-three-fit reading. |
| Policy computation or inspection is still behind the scale lock | It remains behind that lock. This exception preserves independently permitted outputs; it does not authorize computing new policy gains while the required scale is unavailable. |

The report separates missing scale, failed F3, incomplete required fits and missing bands rather than assigning them a common negative outcome. Existing three-fit requirements for the positive control, full matrices and joint noise predicates remain; surviving outputs do not relax them. [C01][C03][C07][C16][C51][N03]

For each theta and each full-window policy U, publish each fitted system and the registered common-support aggregate, band and half-width/Delta where defined. Refit on MTR's own gains with the existing nested folds, exclusions and grids. Preserve S0, R_swap, tuned H_cv, G_direct and P_del in the registered positive control: its criterion is the maximum three-system full-window mean strictly above Delta. Required fit failure is “not completed”; completed-but-failed uses the registered workshop/preprint downgrade while retaining AutoBot's confirmatory and MTR's secondary roles. Calibration is a comparator, not a substitute sensitivity control. [C03] ( §§1.1,3)[C16] ( §4)[N01]

For theta1–4, let a finite nominal band [l,u] be below zero when u<0, above zero when l>0, and contain zero otherwise. Relative to model-specific Delta, use u<Delta, l>Delta and containment otherwise. Equality belongs to containment. Compare models parameter by parameter, not as a four-parameter verdict; also print literal point-sign agreement with unavailable checked before zero, then same/different. [C16] ( §§2–3)[N01]

**Fixed-text incorporation for signature.** Adopt C16 §§2–3 (no-state exit, full table fields, five ordered cells and theta1 main-text clause) verbatim, replacing Wayformer by MTR and W subscripts by M subscripts; AutoBot remains AutoBot. Adopt C16 §4's headroom and four-policy numerical sentences, missing-input rules and propositions with the same name substitution and MTR's own Delta. These incorporated clauses, not a free paraphrase, govern the paper text. This is MTR candidate text for signature; the prior Wayformer signature does not by itself authorize MTR. [C16][C17][N01]

**Cell 1 is the live branch against the known AutoBot development results**, whenever MTR has a defined state. Use this complete sentence, with actual values/control dispositions filled: [C16]

> For theta{k} on the development set, the nominal 98.75% band of {AutoBot | MTR | both models} contained zero{; in the other model the band lay {below | above} zero}. The three-system means were {gA} mm (AutoBot, band [{lA}, {uA}]) and {gM} mm (MTR, band [{lM}, {uM}]). Relative to its own Delta ({DA} and {DM} mm), AutoBot's band {lay below Delta | contained Delta | lay above Delta} and MTR's band {lay below Delta | contained Delta | lay above Delta}. The registered positive control did not pass on the development set for AutoBot and {did not pass | passed | was not completed} for MTR. For a model whose control was completed and did not pass, none of the five registered policies had a three-system mean realised gain above Delta. These bands are nominal, hold the three trained systems fixed, and are not confidence intervals. [C16]

If MTR has no state, report its registered reason and available values without a cross-model cell sentence. Cells 2–5 remain incorporated prospectively but cannot override the known zero-containing AutoBot bands. A failed completed positive control concerns the five registered policies' means under that criterion; it is not proof of no usable information or no learnable policy. A required fit failure is “was not completed”, not “did not pass”. [C16][N01]

Whenever MTR theta1 has a wholly positive band, also write: “In MTR, the deletion policy's realized development gain had a nominal band wholly above zero ({g} mm, [{l},{u}]); AutoBot's band contained zero.” This named observation is retained even in the position-statement cell. For theta2, theta3 and theta4, a positive/adverse band names, respectively, targeting beyond matched random removal, choosing beyond the same-row mean, and refilling beyond deletion. Distinguish three outcomes in the accompanying interpretation: “The nominal band spans zero and the operational reference; its precision does not resolve a gain at that scale” when both are contained; “The nominal band lay wholly below zero, indicating harm for this registered comparison” when u<0; and “The nominal band lay wholly below the model's operational reference” when u<Delta. The last may coexist with a wholly positive band or with zero containment and does not assert absence of useful selectors. These interpretations accompany, never replace, the fixed cell sentence. [C16][N01] [C16] ( §§2–3)[N01]

Four components remain separate. (1) The model-wide proposition that H's band is above Delta requires that position in each of the three systems; report each H, Hdel and Hcomb with its per-system band and the three-system point-only mean. Hdel/Hcomb are descriptive, not alternative ways to pass the H proposition. (2) The proposition that realized gains lie below Delta requires the three-system band of each of R_swap, tuned H_cv, G_direct and P_del to lie below Delta. Missing bands block the corresponding proposition. (3) Held-out primary and key secondary follow §8.6.2. (4) Additivity and projection/sign use their own readings, with no Delta comparison. [C16] ( §4)[N01]

### 8.6.2 Held-out primary and key secondary: joint band positions

Keep primary N6 minus C-med, key secondary S minus N6, and descriptive S minus C-med. On the same support the third equals the sum of the first two; that identity supplies no independent evidence. Fit and freeze on development, then apply to the separately approved held-out recordings. Report signed three-system and per-system day-equal gains with eligible day/recording counts. The subject is these recordings, not unseen vehicles, dates or cities. [C05] ( §§2–4)[N01]

For each endpoint independently, report two nominal 98.75% bands: city-stratified day resampling and vehicle-ID/date clustering. They are unvalidated for these contrasts, neither confidence intervals nor significance tests. For each reference x in {0, full-precision Delta_MTR}, select one of the following four sentences when the point and both bands are available. Endpoints equal to x count as inside. [C05] ( §§3.3–4.5)[N01]

| Position of x | Fixed sentence template |
|---|---|
| Outside both on the same side | “{Zero / Delta_MTR} lies {below / above} both bands.” |
| Outside day band, inside cluster band | “{Zero / Delta_MTR} lies outside the day-resampling band alone; that separation depends on treating vehicle-days as independent, and the contrast is described as not separated from {zero / Delta_MTR}.” |
| Inside both | “{Zero / Delta_MTR} lies inside both bands.” |
| Outside cluster band, inside day band | “{Zero / Delta_MTR} lies outside the cluster band alone; this does not strengthen the description.” |

**Numerical paper text**, from C05 §§3.3–3.4 with MTR system identity and scale: print the common header “Held-out population: {D} eligible vehicle-days, {R} recordings”, even if the primary is NA, and report each endpoint independently. [C05]

> Across the {D} eligible held-out vehicle-days ({R} recordings, one per day), the frozen N6 policy changed three-second Top-1 ADE relative to the frozen, development-fitted speed-stratified calibration by a signed gain of {g} mm (calibration error minus N6 error; positive means lower error under N6), the mean of three separately trained systems ({a}, {b}, {c} mm), each a day-equal mean; this describes these recordings and is not an estimate for unseen vehicles, dates or cities. [C05]

> On the same vehicle-days, the frozen S policy changed three-second Top-1 ADE relative to frozen N6 by a signed gain of {g} mm (N6 error minus S error; positive means lower error under S; systems {a}, {b}, {c} mm). [C05]

> Two nominal 98.75% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [{l_day},{u_day}] mm (city-stratified day resampling) and [{l_cluster},{u_cluster}] mm (vehicle-ID/date clustering). [C05]

Print the two-band sentence when both bands exist; select the registered joint-position clauses above separately for zero and full-precision Delta_MTR. Incorporate C05 §3.4's four English position sentences verbatim with Delta_MTR replacing its AutoBot Delta, including “only” in cases 2 and 4 [C05]; the table is an explanatory rendering, not a replacement for those signed sentences. Display signed mm values to three decimals; compare unrounded values. Append “(error was higher under N6)” or “(error was higher under S)” for a negative point, “(no difference)” at exact zero, and no suffix for a positive point. Display “Delta_MTR = {d} mm (1% of MTR development native error; an operational reference, not a practical-effect threshold)”. Missing-point and missing-band branches below replace the applicable numerical/band sentences. [C05][N01]

The nuPlan claim concerns applying development-fitted, frozen calibration, N6 and S to these later eligible recordings without held-out refitting. It addresses extension of those fixed procedures across that recording split, subject to its overlap/dependence disclosures. WOMD instead refits calibration and policies inside nested scenario folds. Agreement there supports recurrence after local fitting in WOMD; it does not show transport of a fitted nuPlan rule or its coefficients. [C05][C12][N01]

If the point is unavailable, report NA/reason without a numerical or direction sentence. With one band, print its endpoints, missing method/reason and “single nominal 98.75% band; paired reading unavailable”, followed by [C05]: “Only the {day-resampling / cluster} band could be computed ({missing_band} band unavailable because {failure_reason}); no two-band reading is made.” Add “this band assumes independent vehicle-days” for the day band, or “this band alone does not support a directional statement” for the cluster band. With neither band, retain a finite point and both reasons, without position language. [C05] ( §§4.5,11.15)[N01]

Preserve the distinct variance fallback: a positive maximum corrected component can replace a nonpositive combined variance; zero maximum yields the frozen zero-width fallback for theta, but an unavailable cluster band for these new contrasts. Theta's zero-width band requires the registered warning that its width does not establish coverage. For theta's fourth joint-position case, report actual cluster/day SEs and use the smaller-cluster-variance sentence only if that SE ordering is observed [C05]; band positions do not determine SE order. Integrity failures are not statistical missing-band cases and do not justify changing support. [C05] ( §§4.2–4.5,11.15)[N01]

### 8.6.3 Matched-search noise: exact ordered branches

Documentary workload estimate from signed design §8.9 item 4: **30,051,639 evaluated inputs per seed for nuPlan; 36,420,498 per seed for WOMD**. These are inherited counts, not measured wall time, GPU-batch calls or an authorization to execute. The noise arms remain outside the main-ledger formal/certificate dual scoring. This revision adds no experiment or noise workload. [C01][N01]

At delta=0.1 m, rho and rho_b are the three-level means of zero-floored per-window translation maxima divided by mean replacement H on identical support. N1 changes one agent per try, N1b changes all 31 with independent directions; both use 31L tries. All six nominal 98.75% bands are required before a search sentence. Missing/nonfinite bands give numerical reporting with reasons, even if one method's three available bands are high. [C06] ( §§1–2)[C07] ( §1)[C03] ( §2.4)[N01]

1. High: either method has all three lower endpoints strictly greater than 0.50. Print separately for each qualifying method: “For each of the three checkpoints, the best of 31L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits).” Report the other method's per-fit values/bands. If N1b alone qualifies, append: “If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count.” [C07] ( §1)[N01]
2. Otherwise low: both methods have all three upper endpoints at most 0.20. “With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits).” [C07] ( §1)
3. Otherwise numerical reporting. Larger amplitudes 0.3, 1.0 and 3.0 m and the L≥32/U32 comparison have no wording thresholds [C07]. At K=31 the N1 prefix is 32 draws per slot and N1b prefix 992; reuse the registered same-support candidate-count quantity. [C03] ( §2.4)[C07] ( §1)[N01]

High weakens a distinctive-agent-choice account of H; low favors that distinction within this specific comparison; the middle branch leaves it unresolved. Neither says generic noise explains a fraction of causal importance. [N01]

### 8.6.4 Retest versus incoming transfer: exact ordered branches

R(epsilon) is the original target-fit winner's signed gain on its perturbed ledger divided by perturbed H. T is the mean of two incoming source-fit transfer ratios on the original target; S=(R(0.1)−T)/(1−T). Option C evaluates both original source winners on the same perturbed target: each incoming ratio divides by that target's perturbed mean H; T′ averages those ratios and S′=(R−T′)/(1−T′). Report T′/S′ at 0.01 and 0.1 m, and point-only H′/H. These are normalized comparisons, not identifiable components of a decomposition. [C07] ( §2)[N01]

Use the registered paired 10,000 city-stratified day draws, seed 20261021, recomputing numerators, denominators and the two incoming ratios within each draw; ratio bands use linear .00625/.99375 quantiles. Undefined required draws make that quantity's band NA, not a reduced-draw band. Do not replace a missing incoming source by the remaining source. [C03] ( §2.4)[C07] ( §2)[N01]

Apply in this order:

1. Require exact zero-amplitude full-ledger replay and each of the three R(0.01) points at least R(0.1). A missing required R or failed premise stops interpretation and prompts investigation. Unexpected missing/duplicate/misbound action identities are integrity failures. [C07] ( §2)[N01]
2. After the premise, any defined 0.1 m upper endpoint of S or S′ strictly below zero takes priority, even with another band missing. In seed order 06,07,08 and S before S′ print each witness: “For checkpoint {B} at 0.1 m, the nominal 98.75% band for S has an upper limit below zero; this comparison indicates R below T and requires investigation.” For S′ replace S/T by S′/T′. No later branch is used. [C07] ( §2)
3. Without a negative witness, missing required 0.1 m bands gives numerical reporting. With six bands, all lower endpoints at least 0.80: “At the nominal 98.75% lower limits, each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation.” [C07] ( §2)
4. Otherwise all six lower endpoints at least 0.50: the same sentence with “at least half”. [C07] ( §2)
5. Otherwise all six bands satisfy l≤0≤u≤0.20: “Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale.” [C07] ( §2)
6. Otherwise report numbers. Neither amplitude licenses “numerical accident”. The 0.01 m T′/S′ descriptions do not determine the 0.1 m branch; required premise/integrity checks still apply. [C07] ( §2)[N01]

### 8.6.5 Additivity, projection/sign and number of fits

Additivity analyzes the replacement D/F tables: row/column structure, residual interactions and out-of-grid verification. Projection/sign analyzes movement relative to realized error directions, with its own remainder bound, dead zones, integer denominators, donor support, sign readings and failure rules. Algebraically implied gain-side sign agreement and related L/K/p identities are not independent evidence. The adopted MTR query populations and separately named same-sample rows are specified in §3.1; the six-mode Wayformer module is not itself an MTR release. Retain separate development and held-out sites; using the same held-out recordings does not create an additional independent sample. [C04][C18] ( §2)[C29][N01]

One authorized usable checkpoint can support its own native error, numerical checks and otherwise eligible per-fit/scale-independent descriptions under §8.6.1. Its usability alone cannot supply missing native inputs for the three-fit scale or satisfy a required-three-fit reading. Conversely, a failed F3 does not make an otherwise valid registered native scale input missing. Two eligible fits can supply a specified directed pair, not a substitute two-seed Delta_MTR. Apply the missing-scale and computation-lock rules in §8.6.1 and each reading's original eligibility conditions. The registered aggregates and joint branches require their named inputs and eligible systems. Bands condition on the fitted systems and do not estimate training-seed population uncertainty. A negative per-fit result does not change checkpoint designation or confer held-out eligibility. [C01][C03][C07][C16][C51][N03]

## Annex W. WOMD registration — separate signature scope

**Independent Signature B scope.** Signature B establishes the scientific registration in this annex, with the explicit imported definitions below; implementation, scoring and label access require later release. Signature A is neither a prerequisite signature for these definitions nor a substitute for B. A reader of B can identify its editing, outputs, designated fits, order comparison, packing and access scope here without treating nuPlan run paths or gates as WOMD evidence. [C01][C08][C12][C51][N03]

- **Edit and output definitions imported from §3's compact-edit and output-binding paragraphs and §3.1:** fix the native/candidate membership before editing; compact deletion removes the outgoing object, shifts the remaining objects and false-mask pads the tail, without admitting a new object. Compact replacement shifts the remaining objects and appends the specified outside candidate. Keep object histories, masks and positions together. Store 64 raw-query trajectories/probabilities and the actual six NMS-returned IDs/order per forward; full-64 probability Top-1 uses the signed lowest-raw-ID tie rule. Probability-weighted ADE uses full 64 and minADE uses actual retained six. N6/S share the stated 36-column F0; uncertainty, native-mode placebo and projection use §3.1's adopted per-use definitions, including the independent no-action baseline when outside the six. [C01][C12][N03]
- **Designated WOMD fits:** seeds 20261006, 20261007 and 20261008 each use the final checkpoint at completion of epoch 40 of their predesignated WOMD run, preserving attempt lineage, as adopted in §4. This imports the scientific designation, not the nuPlan source/archive paths in §4's table. WOMD target paths, run identities, actual-consumption evidence and source/archive checkpoint receipts belong to the actual WOMD delivery. No result-based selection or replacement run is introduced. [C14][C51][N03]
- **WOMD order comparison:** incorporate C08 §4 item 6 and CL197 §3A for each seed's eligible WOMD analysis. For each window and occupied slot, remove that object, compact the others and restore that same object to the last occupied slot, changing order but not content. Report scene-equal mean signed gain, mean absolute gain and mean of within-window maxima beside best deletion/replacement under the inherited rules. This is the WOMD order comparison, not the nuPlan seed-07/timing-list writeback scope. [C08][C55][C56][N03]
- **Packing and covered readings:** carry the signed MTR design's §§10.1–10.3 clauses into WOMD through §10.4: formal consecutive groups of 128 actions within each window with the actual partial tail and no companion rows, plus a separate one-action certificate ledger. Apply the stored 64-query/actual-six substitutions, coordinate discrepancy disposition and formal-ledger primacy. The imported Amendment 03 §5A scope covers main ego-ledger oracle, policy/component, theta, descriptive, additivity, rank, transfer, probability-weighted and minADE readings as applicable to this annex; preserve its narrower a-priori-bound scope. Noise and non-ego separate ledgers remain outside dual scoring. Use WOMD scene support, weighting and its own registered scale/dispositions, not nuPlan day weights or Delta_MTR. [C01][C19][C51][N03]
- **Order and access boundary:** formal primitives precede certificate primitives with separate receipts in the same later-released per-seed process/access. Fitting, fixed choices and derived comparisons follow from permitted stored primitives at their registered stages, with formal choices/support fixed for certificate sensitivities and no certificate refit. C12's one-process-per-seed rule governs the combined authorized WOMD reading; no import of nuPlan's fifteen separate noise accesses is made. Preserve the WOMD prerequisite gates, eligible-seed and failure dispositions. §7's nuPlan B4 extra native-anchor scalar and its two exploratory panels are not imported into B. [C12][C19][C51][N03]

B also covers the membership prescription, local nested fitting, W4/W2/W1/W3 hierarchy, scene resampling, placebo and coordinate-first longitudinal-bias clauses below; noise definitions and ordered language import §8.6.3–4 with WOMD substitutions. It does not claim transport of fitted nuPlan coefficients. B's signing declaration is §12.B. This candidate itself remains unsigned. [C12][C51][N03]

### W.1 Population, exposure and source-by-source mapping

WOMD remains a separate cross-dataset replication with local nested refitting. The paper may say “The incremental pattern recurred after calibration and policy fitting within WOMD scenario folds”; it may not infer that a fitted nuPlan policy transferred without adaptation. This differs from the frozen-policy held-out nuPlan application in §8.6.2. [C12][N01] Use the registered evaluation shard population and eligible ego-centered scenes, one window per scene, anchor raw frame 20, 21 history frames and 60 future prediction frames, with the first 30 future frames for the three-second score. Preserve qualification and native preprocessing exclusions with reason counts; the final eligible scene count is a later authorized output, not assumed to equal the input inventory. Scene-equal weighting replaces vehicle-day weighting. [C08] ( §§0,2,4)[C01] ( §11)[N01]

**Prescribed training membership and order.** The existing owner-approved CL829/CL211 rule binds MTR WOMD training to the physical objects corresponding to CL211's 486,484 records, in the actual AutoBot WOMD formal-training order. Match physical identity by (scenario_id, center_objects_id), not positional record keys. The 507 extra constructed rows are excluded from the frozen training list; existing constructed data are not rebuilt or modified by this rule. This prescription is distinct from later evidence of actual MTR consumption: the training delivery must bind the physical-identity-to-MTR-row mapping, order and run receipts. No present claim is made that consumption has been verified. [C14][C49][N02]

| Source | Carry/substitute/omit and scientific consequence |
|---|---|
| C08 original registration §§0–4, items 1–8 | Carry input/identity checks, native-versus-constant-velocity usability, E/H/Hdel/W/random/boundary/ratios/concentration, full and held-cell additivity, D/U1/U32/Uall, order controls, usable-fit pairs and exploratory CausalAgents comparison. Substitute MTR K=31, output conventions and own designated checkpoints. Training hyperparameters/epoch counts are those of signed MTR, not AutoBot's 100 epochs. |
| C09 Addendum 01 | Carry the trajectory-filter target definition and disclosure that official tracks-to-predict is not the training target selector. Retain build-time hash-seed provenance; omit the void pilot estimates and old byte-match claim. |
| C10 Addendum 02 | Disclose the corrected AutoBot precedent (486,484 records, replacing the old 25.5% estimate); do not claim it measures MTR's produced data or optimizer updates. MTR's prescribed membership and order are fixed by the CL211 rule above; its actual consumption and update count remain training-delivery evidence. [C14][C49] |
| C11 Addendum 03 | Carry per-seed seed/hash/data-order identity principle and exclusion of void attempts. Its AutoBot run IDs are historical, not MTR designation receipts. |
| C12 Addendum 04 items 9–10 | Carry matched-search, retest and option C with scene aggregation, full-universe random numbering, same-scene matching and three-passer branch requirement. Substitute 31L and √31, N1b U32 prefix 992, and MTR query storage. |
| C12 item 11 | Carry partial H rank correlation controlling native errors/L and stratified correlations for usable pairs, with empty/constant exclusions. Point-only. Separates marginal window difficulty from action portability. |
| C12 item 12a | Carry donor/sign/rotation placebo constructions, separate replacement/native-mode action sets, declared numerator and denominator populations and arithmetic mean of per-fit ratios. Use §3.1's actual native NMS-six population with an independent no-action baseline and raw-query identities. A donor ratio is not a fraction caused by the true future. |
| C12 item 12b | Carry heading-aligned bias profiles, speed/acceleration strata and distinct scene-equal evaluation versus record-equal training summaries; use the full-64 probability-weighted trajectory defined below. [N02] Training figures require their separate permission; this draft reads neither. |
| C12 item 13 | Carry C-train and C-eval as different comparators, defined below. Their difference describes calibration-source sensitivity, not selection. |
| C12 item 14 | Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se with own-model fits, original exclusion sets/grids and no post-result reselection [C12]. Omit T1/T2, offset bank and excluded S variants. |
| C12 item 15 and §§7–8 | Carry W4/W2/W1/W3 hierarchy, separate 95% endpoint bands, passing-seed fallback and ordered language; preserve one authorized evaluation read per seed after preparation. Original P1–P15 and nuPlan forecasts remain attributed historical predictions, not forecasts elicited for MTR. |

CausalAgents remains exploratory: signed outgoing and incoming row/column effects, matched-distance and full-candidate variants, and absolute effects use the C08 definitions and 95% scene intervals. Preserve selected-versus-unselected directions and the correction to the outgoing absolute-effect convention; do not use an internal signal label as the paper's endpoint verdict. [C08] ( §4.8)

**Item 12b: full-distribution longitudinal bias.** For each evaluated time t, first form the mean native trajectory coordinate mu(t)=sum over q=0,...,63 of p_q times x_q(t), using the complete stored native softmax probability vector, without renormalization or NMS truncation. Then compute the longitudinal positional error of mu(t) using the inherited heading-aligned coordinate/sign convention and the target position at that time. Summarize its longitudinal bias at 1, 2 and 3 seconds beside signed Top-1 and constant-velocity predictions with the inherited strata and weighting. Use this identical coordinate-first definition in the training and evaluation profiles. A probability-weighted ADE averages norms/errors and cannot stand in for this mean trajectory; a six-query unnormalized coordinate sum is not used. [C12][C50][N02]

Disclose before MTR signature that the AutoBot development results and CL800 reading in §2 were known, as were the endpoint hierarchy and noise-language precedents. The original WOMD registration's “no evaluation results known” statement describes its historical signing time, not this draft's time. The signer records AutoBot WOMD endpoint/noise outcomes and relevant Wayformer results separately in §12.B according to actual knowledge at signing; no historical statement here substitutes for that declaration and no outcome is inferred from a filename or training status. [C12 version history,§§0,7][C23][N01]

### W.2 Baselines, eligible seeds and scale

Each designated fit receives the paired native-model minus constant-velocity error comparison, with the inherited 95% upper bound strictly below zero required for usability. Report every seed's outcome; failed-fit error quantities are archived without scientific interpretation. Analyze pairs only when both fits pass [C08][C12]. [C08] ( §4)[C12] ( §7 equality table)[N01]

C-eval is fitted within the nested evaluation folds, not on training records: scene fold = integer SHA256("womd-fold-v1|" + scenario_id) modulo five. Each excluded-fold set fits P10 signed residual medians on its remaining replacement-eligible scenes, with P3 fallback; empty P10 and P3 is failure, not zero correction. Apply calibration to the full eligible scene support. Fit N6 and S separately using their prescribed cross-excluded residuals and own parameters; incremental gains are zero on abstention and nonreplaceable scenes while calibration remains. [C12] ( §§5–6)[N01]

C-train uses each MTR fit's WOMD training ego records with speed at least 0.5 m/s, record-equal coordinate/time medians within training-speed deciles. It leaves evaluation speeds below 0.5 m/s uncorrected. A required training bin with fewer than five records or nonfinite values is not silently replaced by zero. C-train minus S0 therefore measures transport of a training-derived correction; it is not C-eval. [C12] ( §5)[N01]

Define Delta_MTR_W = 0.01 times the mean native scene-equal Top-1 ADE over the usable designated fits, on the final eligible evaluation scenes including L=0. Calculate it after all seed usability dispositions and before endpoint bands/statuses; hold it fixed thereafter. Its sampling error is not included in the endpoint bands. Keep this WOMD scale separate from nuPlan Delta_MTR and the wrapper's m. After the usability dispositions, compute the wrapper scale m from permitted stored native summaries: use seed 07 if usable, otherwise the lowest-numbered passer, or 07 for archive-only if none pass. This adds no access. [C12][C51] [C12] ( §§1–3,7)[N01]

| Usable registered seeds | Reporting |
|---|---|
| Three | Average the three gains within each scene, then resample scenes; report individual fits beside the aggregate. Noise wording requires its further numerical premises. |
| Two | Average those two within scene; explicitly say “two of three registered seeds passed” wherever the aggregate is used. W1–W4 statuses are permitted. Noise search/retest joint wording is not applicable; missing incoming sources are not replaced. |
| One | Report that fit's numerical descriptions. Delta_MTR_W and combined quantities are NA; W1–W4 are undetermined. Do not apply combined descriptive or replication sentences. |
| Zero | Report usability results, combined quantities/Delta NA, noise readings not applicable and other readings NA. |

This table follows C12 §7; it is not a license to drop a failed fit from a three-fit claim. [N01]

### W.3 Endpoint-specific uncertainty and ordered language

| Endpoint | Role and positive-gain definition | Rival explanations and paper consequence |
|---|---|---|
| W4 | Primary: J(C-eval)−J(N6) | Learned one-forward correction beyond fold calibration versus calibration sufficiency; positive evidence extends this correction result to these WOMD scenes. |
| W2 | Key secondary: J(N6)−J(S(F0)) | Added value of the selected-action bundle versus one-forward correction; negative evidence favors N6, not a universal claim against context selection. |
| W1 | Secondary: J(C-eval)−J(S(F0)) | Total selection bundle beyond calibration versus calibration sufficiency. It cannot isolate incoming-agent choice. |
| W3 | Secondary: J(S0)−J(C-train) | Training-derived correction transfers versus training/evaluation residual mismatch. It says nothing by itself about a context-selection rule. |

Each endpoint receives its own conditional 95% scene-resampling percentile interval, .025/.975, on the shared 20,000 draws and declared passing-fit support. They are not a combined “at least one succeeds” family. W1=W2+W4 on the same support and in each paired resample; interval endpoints are not added. A finite point with an unavailable interval remains numerical but has no endpoint status. [C12] ( §7)[N01]

In the following ordered table g,l,u are that endpoint's full-precision point and bounds, and Delta is Delta_MTR_W. These are the governing A–E branches translated into English. [C12] ( §7)

| First applicable state | Condition | W4/W1/W3 language | W2 language |
|---|---|---|---|
| A | l>0 and g≥Delta | “The gain is positive and its point estimate reaches Delta.” Do not claim a lower bound of Delta. | “S exceeds N6, and the point estimate reaches Delta.” |
| B | l>0, g<Delta, u≥Delta | “The gain is positive, its point is below Delta, and gains at least Delta are not excluded.” | “S exceeds N6, with point advantage below Delta; an advantage at least Delta is not excluded.” |
| C | l>0 and u<Delta | “There is a positive gain, with upper bound below Delta.” | “S exceeds N6, but the upper bound on its advantage is below Delta.” |
| D | l≤0 and u<Delta | “A positive gain was not shown; gains at least Delta are excluded by this interval.” If u<0, add “the policy is worse than its comparator.” | “The upper bound on S's advantage over N6 is below Delta.” If u<0, add “N6 exceeds S.” |
| E | l≤0 and u≥Delta | “The comparison is unresolved.” | “The comparison is unresolved.” |

In A, W1 may additionally say that gain of this directional-prior selection policy over evaluation-fold calibration recurred on WOMD; W4 may say this for the one-forward fixed-step correction. Other states do not use that replication wording. In MTR these remain secondary, checkpoint-conditional observations, never AutoBot confirmation. State D includes wholly negative intervals and must not conceal that harm. [C12] ( §7)[N01]

### W.4 Original 2,000 draws, addendum 20,000 draws and descriptive branches

Preserve the original items 1–8 at 2,000 scene draws, PCG64(20261115), common index rows across fits. The addendum's items 9,10,12–15 use 20,000 rows: first generate (2000,n), continue the same generator for (18000,n), preserving the exact original prefix and scene ordering. This extends the draw count, not the number of independent scenes. Original items retain their inherited missing-value handling; an undefined required addendum draw makes that quantity's band NA. All scene intervals assume independent scenes and condition on the stored fits. [C08] ( §4)[C12] ( §§1–3,7)[N01]

Noise means and ratios use nominal 98.75% scene bands; ordinary cross-fit item 7 retains 95% primary and nominal 98.75% auxiliary bands on its original prefix, with its transfer ratio point-only. Noise cross-window ranks and three-fit arithmetic means are point-only; H′/H is point-only. Descriptive policy contrasts and permitted bias means use 95%; combined N6−M1 and M2−C-eval additionally show 98.75% from the same rows. Small reported cells with at most four units disclose counts instead of quantiles. [C12] ( §§1–3,7)[N01]

For WOMD noise, use §8.6.3–4's exact branch order with scene means, three usable seeds, the same six-band completeness rule for search, and the WOMD integrity dispositions. Add “treating scenarios as independent” inside the high/low search sentence's band parentheses and the retest 80%/half lower-limit parentheses. The low-retention retest sentence ends “(nominal 98.75% bands, treating scenarios as independent).” The √31 sentence and negative-witness diagnostic sentences do not acquire this phrase. Unlike the nuPlan wrapper's stop on confirmed zero perturbed H, WOMD's specified zero-headroom case yields dependent ratios/bands NA while independent quantities remain; integrity failures still stop interpretation. [C07][C12] ( §§1–3)[N01]

Carry these additional ordered descriptive readings: N6−M1 at 95% favors the layer-axis direction if l>0, the full predicted direction if u<0, and is unresolved otherwise, with matched firing and step size. M2−C-eval at 95% describes that donor policy's gain/harm/unresolved interval, without attributing N6's source of benefit; donor substitution can change fitted model and membership. Compare the combined 98.75% category and mark level-dependent if different, retaining the 95% reading; absent auxiliary band is labeled unavailable. N6−M2 and N6-1se−N6 remain descriptive numerical contrasts. [C12] ( §7)

For the bias profile, apply C12 §7's order: any required empty/at-most-four cell makes the combined reading NA; positive evaluation and training mean bias with training/evaluation ratio at least 0.5 supports the same-direction/at-least-half sentence, ratio below 0.5 supports same-direction/below-half; nonpositive evaluation mean reports that fact without a ratio, and positive evaluation with nonpositive training reports the differing signs. For donor placebo ratios, each action set separately states whether the mean per-fit ratio reaches 0.5 or does not; NA gives no sentence. None is a causal-share statement. Historical P1–P15 probabilities remain historical and are not scored as MTR forecasts. [C12] ( §§4,7)[N01]

### W.5 Inputs and reader boundary

The existing MTR history/map input delivery identifies <path> on 241, an inventory of 5,858 windows, 14 released fields and zero stored future fields. Its build record is “build, not a read”; it does not establish prediction or scoring completion. The five synthetic decoder fields and evaluation-forward independence are later checks at the prediction boundary. [C24] ( §§1–3)[C01] ( §§5,11)[N01]

Prepare and identify prediction ledgers before the separately released evaluation join. The WOMD precedent combines authorized native, policy and noise computations in one evaluation-label process per seed; aggregate cross-fit quantities later from permitted keys and action ADE scalars. Do not transplant nuPlan's fifteen noise accesses into WOMD. Do not persist future coordinates or per-frame error vectors. Signature B establishes this annex's scientific registration, including the WOMD packing and covered readings explicitly stated at the start of Annex W. Implementation and reader/label-access release follow separately. The nuPlan B4 additional scalar scope remains confined to A and does not extend to WOMD. This unsigned preparation does not authorize implementing or using the reader. [C51][N03] [C12] ( §§1–3,8)[C01] ( §10.4)[N01]

## 9. Settled sources and handoff

Already settled: 31-agent budget, MTR map scheme/configuration, 64-query Top-1 and weighted-ADE rules, formal development packing plus certificate, and the separate §8.6 signature boundary (C01 §§2,10–11; C02). nuPlan local reads and lab-drive archival are settled in C21–C22. MTR exposure retraining is outside scope (C01 §2). Final-completed-epoch-40 designation for each predesignated run is adopted by the owner in §4; actual checkpoint identity remains pending delivery. [N01]

| Stage | Work product and ownership | What can be concluded / next boundary |
|---|---|---|
| Preparation now | This English draft, evidence/source list and adopted blind rulings; PC documents. Original CL829 session retains 142 training. | Ready for final cross-family review and subsequent separate signatures; no empirical MTR result or signature claimed. |
| Each final checkpoint | Original executor returns designation, attempt/epoch lineage, source/archive hashes and receipts. Later released evaluation work binds that fit and completes outstanding S4/future handling and label-free predictions. | Per-fit identity and label-free behavior; native ADE or F3 waits for its authorized access. |
| Three eligible development systems | Under later release: own F3 dispositions, formal/certificate primitive scoring, native Delta lock, own nested fits, controls, theta/transfer/noise and separate mechanism readings. | Registered fixed-fit aggregate and endpoint-specific outcome language; freeze final fits and prepare 7b. |
| Held-out evaluation | Separate 7b release, bound input construction, frozen actions/calibration/difficulty/donor maps, single authorized join and paired bands. Held-out certificate scope decided there. | Descriptive claims for the eligible held-out recordings; no release inferred from development preparation. |
| WOMD evaluation | Separate registration and reader release, completed designated training, usable-fit disposition, scene support and one-per-seed access plan. | W4/W2/W1/W3 and WOMD-specific branches; never merge with nuPlan inference. |

## 10. Reading and preparation record

Premises closed for this draft: dispatch and adjacent PASS-byte match; C13 science map and C15 synthesis; C01/C02 design and signature clauses; C03 reusable scientific rows; C04 strengthening ruling; C05 joint-band/missing-band rules; C06/C07 noise definitions and amended language; C08–C12 WOMD definitions, corrected training provenance, endpoint and resampling branches. Later Wayformer Amendment 02 r8 and its signature (C16/C17) supersede the r5 pointer inside the older MTR design for the four-component reading; use r8's primary-H and all-four-policy propositions, not the older unrestricted description. Packing comes from C01's signed substitutions over C19. [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C15][C16][C17][C19]

Implementation reading: shared semantics and ledger source read in full; common constants and MTR mask/attention path read at the relevant interface. These establish the generic editor and static mask handling, not an MTR deployment. Training/custody evidence read: accepted short-run gate, seed-06 recovery release and 07/08 storage supplement. Context read: existing CL800 interpretation and future-free WOMD input delivery. C29 supplies the projection/sign interface and shows why a six-mode binding needs an MTR substitution. [C20][C21][C22][C23][C24][C25][C26][C27][C28][C29]

Unread or intentionally unverified: live server/process/checkpoint state; MTR score tables and label data; protected held-out inputs; the complete transitive implementation and historical citation corpus behind the precedent registrations; every later line's current progress. Long historical registers were used for their relevant governing clauses, not audited as current execution reports. This is a Tier-1 preparation, not a launch, execution audit or signature gate. Later implementation bindings and checkpoint receipts remain explicit handoff inputs. No new test, harness or model computation was created. [N01]

Provenance classes: definitions and thresholds above are documentary carryovers; the anchored decomposition and same-support contrast sums are algebraic identities with stated conditions; proposed paper implications are inferences. Counts cited are registered/documented support counts, not independently reconstructed from protected data in this task. Final owner review should not treat a PASS receipt as scientific approval. [N01]

Revision reading: C35 and its matching receipt were checked against the original draft; C36 P8 and C37/C38 close the source-action producer and matrix-consumer semantics. C19 §5A closes staging/output scope, not presence of a native-anchor scalar in an actual MTR output. C39 closes uncertainty definitions. C16 §§2–4 and C05 §§3.3–4.5 supply the fixed text incorporated above; C01 §8.9 supplies documentary workload. No MTR runtime/output schema or label-dependent result was inspected, and no new test or research code was written. [C35][C36][C37][C38][C39][C40][N01]

## 11. Owner blind rulings and exact-text signature boundaries

The current owner instruction adopts the following choices before scores, with the r2 review amendments incorporated. This is a record of the instruction used to prepare the candidate, not a representation that the final candidate has already passed cross-family review or been signed. No open scientific-choice questionnaire remains in this candidate. [C41][N02]

| Item | Adopted candidate clause |
|---|---|
| Checkpoint | Each predesignated seed run's checkpoint at completion of epoch 40, with original attempt lineage (§4). |
| Context edit | Compact deletion with no admission of a new object; compact replacement; in-place editing remains an order-sensitivity reading (§3). |
| NMS and Top-1 | Actual returned six IDs and order for each forward/packing, including ties; independently, full-64 probability Top-1 breaks exact ties by lowest raw query ID (§3.1). |
| Shared F0 and uncertainty | N6 and S share the stated 36-column representation, including actual NMS return order; uncertainty uses the full-64 distribution (§3.1). |
| Native-mode placebo | Reselect among the actual six; signed Top-1 is the separate no-action baseline. Keep and disclose eligible windows whose tied baseline falls outside the six; no candidate edit is added (§3.1). |
| Projection/sign | Report error-best actual retained-six and full-64 probability-Top-1 readings separately. MTR rows are separately named on the same nuPlan samples; existing Wayformer S3/S4 rows remain, and shared-sample architecture comparisons count as one sample (§3.1). |
| B4 | Adopt separate hindsight-oracle and nested-OOF G_direct panels, one additional edited-native-anchor ADE per switched legal replacement per packing in the planned access, each packing's own native anchor, and later joins by formal action keys (§7). |
| WOMD membership | CL211's 486,484 physical training objects and prescribed order; exclude 507 extra constructed rows. Prescription and evidence of actual consumption remain distinct (W.1). |
| WOMD longitudinal bias | Form full-64 probability-weighted coordinates at each time before longitudinal error; use the same definition in training and evaluation (W.1 item 12b). |

**Signature A — nuPlan.** The eventual owner signature identifies this candidate's exact SHA-256 and expressly signs §8.6 together with its nuPlan dependencies in §§1–7 and the applicable clauses above. It completes the separate scientific outcome-map boundary left out of C02. The scope includes development readings and later held-out frozen-policy readings, not a new training release or access permission. [C02][N02]

**Signature B — WOMD.** A separately identified owner signature establishes Annex W as the scientific registration, including its explicit §3 edit/output imports, §3.1 conventions, final-epoch-40 designation for the three WOMD runs, own order comparison, packing, covered readings and one-process-per-seed boundary, together with membership, bias, local fitting, endpoint and resampling clauses. Implementation and reader/label-access release follow separately; the nuPlan B4 additional scalar scope is not imported. Signature A does not imply B. The scientific claim remains recurrence after local fitting, not transport of frozen nuPlan coefficients. [C51][N03] [C12][N02]

**Current status for both scopes:** prepared for final cross-family review, then owner signature; unsigned. Runtime bindings, final checkpoint hashes and actual-consumption receipts remain later execution evidence under the settled definitions, not reasons to reopen the blind choices. This document performs no server operation, training change, label access, test or research-code addition. [N02]

Candidate reading record: the r2 draft and matching r2 review/PASS receipt close the revision baseline; C44–C46 support actual NMS output identity and order; C49 closes prescribed WOMD membership; C47–C48 close shared sample identity; C50 supplies the original longitudinal-profile clause adapted by the owner's instruction. The earlier source record in §10 remains scoped documentary evidence. Live servers, checkpoint contents, labels and actual MTR consumption remain unread/unverified. [C41][C42][C43][C44][C45][C46][C47][C48][C49][C50][N02]

## 12. Knowledge declarations to complete at signature

These are separate signing-time declarations, not result requests. The owner fills each field from what they actually know at the time of the respective signature, including partial or indirect knowledge. Blank means uncompleted, not unknown or negative. No result file was opened to populate this table. Earlier disclosed AutoBot development/CL800 context remains in §2; the named later outcomes below require their own current declaration. [C51][N03]

### 12.A Signature A — nuPlan

Signer: [TO COMPLETE AT SIGNATURE]. Signing time and candidate digest: [TO COMPLETE AT SIGNATURE]. [N03]

| Named outcome | Actual knowledge at signing: known / partly known / not known | What was known, source already encountered and when learned | Consequence for disclosure or prospective status |
|---|---|---|---|
| AutoBot held-out N6 versus C-med | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
| AutoBot held-out S versus N6 | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
| Wayformer nuPlan outcomes, identifying development and/or held-out results actually known | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |

### 12.B Signature B — WOMD

Signer: [TO COMPLETE AT SIGNATURE]. Signing time and candidate digest: [TO COMPLETE AT SIGNATURE]. [N03]

| Named outcome | Actual knowledge at signing: known / partly known / not known | What was known, source already encountered and when learned | Consequence for disclosure or prospective status |
|---|---|---|---|
| AutoBot WOMD endpoint outcomes, identifying the endpoints known | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
| AutoBot WOMD noise-control outcomes | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
| Relevant Wayformer results, identifying dataset and outcome | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |

Each signature record binds this candidate's exact digest and its completed declaration. The declaration belongs to the signing record; do not silently edit these reviewed candidate bytes to fill it. This preparation does not infer a declaration, sign, publish or transmit the candidate. [C51][N03]

v2 reading boundary: final adjudication and PASS receipt (revision authority), preserved v1 (baseline), signed scale/packing clauses, B10 writeback row, WOMD order definition and one-process reading rules (operative sources). The two model answers remain preserved and were not independently reopened for a new adjudication. Results named in §12, live servers, checkpoints and labels remain unread in this revision. [C01][C03][C08][C12][C19][C51][C52][C53][C54][C55][C56][N03]

```claims
C01 | sha | cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C02 | sha | cl783_mtr_design_r10/SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
C03 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C04 | sha | cl699_rulings_1139_strengthening/RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C05 | sha | cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C06 | sha | cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C07 | sha | cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C08 | sha | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C09 | sha | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35
C10 | sha | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 14700b929c4d56a0ad8d5f6ec70c2766bb41ef46b14068c2b30bbd969d8af549
C11 | sha | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md | 5a09a5079681fa7b561fdfb0a127f0f600fd1686a4ee1c31473c1ef66fc53d16
C12 | sha | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C13 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/MTR_POSTTRAINING_SCIENCE_PLAN.md | 92e9b2cf9c69b674c8923e098a971f017ca61cec297a45e53688609143df8881
C14 | sha | cl829_mtr_formal_training_entry/DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C15 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/SYNTHESIS.md | 76807030ba67b144970763453211973beab06a079ff2bfcf4309faceafdde200
C16 | sha | cl785_wayformer_amendment_02_r4/AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c
C17 | sha | cl785_wayformer_amendment_02_r4/SIGNATURE_2026-11-30_0242_WAYFORMER_AMENDMENT02_r8.md | f7938f3f9d11c78e7182b560fd44e0d4bd5dae5ed85b61524f06b5236cf8f6b7
C18 | sha | wayformer_plan_amendment_01/AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C19 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C20 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/GATE_CL829_NUPLAN_142_SHORT.md | 236e9a8fd3fdf289e8ceca0201a8b8b01038d0003bf8b0f40b8580f852218685
C21 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/RELEASE_DISPATCH_NUPLAN_06_A0002.md | 6cf2b059985c9c5f5d3d53e2d0abf242476335c73bb2b41e58353cd5ed377a07
C22 | sha | cl829_mtr_formal_training_entry/SUPPLEMENT_06_CL829_NUPLAN_07_08_STORAGE.md | d594969ab61a7a63cc7d16840d2686106334632a85608b7319c589b93ea7e630
C23 | sha | cl800_cl739_real_run_dispatch/READING_CL800_READOUT.md | 0ee9fc5d8fba9f7a839807a90e95e5bb109fed02896368aecd0c194dd83498a2
C24 | sha | cl722_mtr_trial_dispatch/DELIVERY_CL722_SUPPLEMENT_06_WOMD_EVAL_BUILD_20261130.md | 3e4b6d3f7b6a544eb9feea0bbaedf54fb94863521be9db93bb226c16742aa18e
C25 | sha | cl131_post_seed2_tools/tools/cl131/semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C26 | sha | cl131_post_seed2_tools/tools/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C27 | sha | cl131_post_seed2_tools/tools/cl131/common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C28 | sha | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py | 260a16e5fd8a9cb6c759d6b1232f7993ff77f966837cf58179bdb68c9ed98b2c
C29 | sha | cl488_projection_sign_core/IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
C30 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/DISPATCH_MTR_POSTTRAINING_PREPARATION.md | ae94e6c0ef68d9a2930fb404b25207a171afcd71b74775d0dc3711b59fb3b81c
C31 | line | cl131_post_seed2_tools/tools/cl131/semantics.py | 4 | contains "compact, pad the tail"
C32 | line | cl131_post_seed2_tools/tools/cl131/ledger.py | 90 | contains "S.build_actions(s0, cand, chunk)"
C33 | line | cl131_post_seed2_tools/tools/cl131/common.py | 11 | contains "K = 14"
C34 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py | 240 | contains "obj_valid_mask = (obj_trajs_mask.sum(dim=-1) > 0)"
C35 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/REVIEW_MTR_REPLICATION_PLAN.md | 66a13d5a8782d6c5cba24ac4985a441507bc0c4308a5aa87accb04405a4bb316
C36 | sha | cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C37 | line | cl162_policy_pipeline_code/code/cl162/run_pipeline.py | 147 | contains "write_actions(os.path.join"
C38 | line | cl162_policy_pipeline_code/code/cl162/run_pipeline.py | 255 | contains "C.window_values(dev, lab, s2"
C39 | sha | cl160_seed2_uncertainty_vs_headroom/PROMPT_CL160_uncertainty_vs_headroom.md | 377fe5a5d5813da7cc3eba569fbffe617f4a55f2a4ab09bda95ab085acac26a1
C40 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/CLAIMS_REVIEW_MTR_REPLICATION_PLAN.txt | eb49569c354681a94cb590243e79146d4c35749c37967a25b172f9ea2be55f4f
C41 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/REVIEW_MTR_REPLICATION_PLAN_r2.md | 5395df88f6da02539b19dac2d9d6a14964fcbd5f8396f1d33940bf8cedf1ba08
C42 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/CLAIMS_REVIEW_MTR_REPLICATION_PLAN_r2_2.txt | c92d3f1307273fe272caaac45989f1da8366e8abc67e59675e437e184bc756be
C43 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_DRAFT_r2.md | b97723a6bc2b787b5023a9b471288f0f18733696c00276a07e2b70f959e1f537
C44 | line | cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 294 | contains "The NMS identities and order actually returned"
C45 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/motion_utils.py | 28 | contains "sorted_idxs = pred_scores.argsort"
C46 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/motion_utils.py | 59 | contains "ret_idxs = sorted_idxs"
C47 | sha | cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C48 | line | cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 140 | contains "Wayformer, the same held-out recordings"
C49 | line | cl829_mtr_formal_training_entry/DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 43 | contains "多出的对象不进冻结清单"
C50 | line | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 325 | contains "6 模态加权均值"
N02 | nocode | Owner blind rulings in the current signature-candidate preparation instruction, transcribed in section 11; scientific definitions and signature scope, not claims that implementation or final signature occurred.
C51 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/final_review_v1/FINAL_REVIEW_MTR_V1.md | ff3cffbc316beb0ae68a089bc5b337e482efb25f9cbf33dea457cad8b9c36195
C52 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/final_review_v1/CLAIMS_FINAL_REVIEW_MTR_V1.txt | 93c81a0157b271aabb5aed0cf9c49a2abdbfca112e1125a27ad5ae793667e274
C53 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v1.md | 738671fcaaeb8500ce005cd26d3d2810a354e40ee40211ff66c94e176aa320d7
C54 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 72 | contains "比较已绑定测速名单上的全部替换"
C55 | line | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 70 | contains "顺序对照"
C56 | sha | cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md | 2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f
N03 | nocode | Documentary implementation of final adjudication, scientific definitions, reporting consequences and blank signing declarations; not runtime or empirical-result claims.
N01 | nocode | Proposed registration definitions, scientific interpretation, scope and documentary attribution; not assertions of deployed code behavior.
```
===== Material E =====
# nuPlan 留出录制第二轮登记 v1.0（冻结版）

**冻结于 2026-11-20 16:36（UTC+08:00）**，依据用户 16:35 的裁定（`cl413_rulings_1635_freeze_heldout\RULINGS_2026-11-20_1635_heldout_freeze.md`）。正文与草稿 v0.7（`a8addbb9713b172d7b0bf30fbc5879c1f1386a7f67509a05039175424318bf69`）相同，只有一处改动：本标题与本段。固定英文已由用户在同一裁定中逐字确认，确认所据的摘录为 `cl412_gate_heldout_v0_7_cl286_revision03\ENGLISH_FOR_VERBATIM_CONFIRMATION_v0_7.md`（`e232cb0c6e7083533f11c73631215526e25cf8952b378a98c33032f7a6887837`）；正文中“待用户逐字确认”“冻结时逐字确认”与 0.1 的“冻结尚待完成”记录的是起草时的状态。本冻结不构成 7b 批准；7b 批准、暴露设计的版本与 SHA-256 及其余凭据仍按第 9 节办。

## 0. 状态、定位与版本沿革

**0.1　草稿状态**　本稿为 nuPlan 第二轮留出录制登记 v0.7，写于已看过第一轮 CL231 及 CL243–CL290 全部 dev 结果之后。v0.6 经确认复核，提出两项 MUST 和一项 SHOULD，本版均已落实。待审查方核对差异后，由负责人决定冻结。冻结尚待完成；本稿不构成 7b 批准。 〔定义：DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:149；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440〕〔裁定：11-19 21:15 记录第 2 条〕

**0.2　选择与裁定时间**　同一批 dev 天上，N6 是六个一次前向变体 N1–N6 中收益最高者（M1 是 CL290 后加的对照），S(F0) 是三个特征版本中收益最高者。选对照的规则在 CL259 结果前已留档；把 N6 提到主终点则在 CL259、CL290 结果后，于 11 月 18 日 21:52 裁定。11 月 19 日 13:04 要求重问，15:46 经第 26 轮第 3 问重新裁定。两侧选择对差值的净偏差未知。 〔定义：response_fable52/RESPONSE_ROUND26.md:25〕〔裁定：11-18 21:52 记录末段（第 19 行，选对照规则的留档时间）；11-19 13:04 记录第 1 条；11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:353–367；cl259_run.py:11；cl259_core.py:29；DESIGN_CL290_v0_1.md:59〕

**0.3　v0.1 的沿革**　未冻结的 v0.1 曾列 R2-A 至 R2-E，在 dev 取嵌套 U 最大的挑战者，相同取前向数较少者。原主量为挑战者相对原生的三系统总收益与 Δ 的比较，原次量为挑战者 − G_direct；即使阳性对照未过也带去读一次。选择器族、挑战者规则及上述主次角色均作废。只读一次、dev 阴性仍带入、三个既有参照与暴露前置条件由现行条款承接。 〔定义：ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48–55；response_fable52/RESPONSE_ROUND26.md:37〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕

**0.4　CL290 的事先去留规则与结果**　原定保留 N6，仅在 E2（T1 − N6）带下端 > 0 时换用 T1；E1〔T2 减 T1 与 N6 中三系统点增量较大者，并列取 N6〕为甲、乙、戊才带 T2。实际 E1 = T2 − T1 与 E2 均为丁。第 21 轮 Codex 主张 E1 领先并带 T1、T2，Fable 主张 N6 领先；用户采纳后者，前者违背 E1 为丙或丁时不带 T2 的预定规则。留出集保留 C-med、N6、S，排除 T1、T2 与偏移库。 〔定义：DESIGN_CL290_v0_1.md:83；REPORT_CL290_PART1.md:44–45〕〔裁定：11-18 21:52 记录第 2、4 条〕

**0.5　事后设计标记**　第 27 轮新增的参照、分层和条件分析，全部标为“看过 dev 收益之后设计的次要描述”。11 月 18 日 21:52 关闭选择与一次前向修正在 nuPlan dev 上的新实验；第 27 轮的 P_diff 例外限于 6.1–6.2。 〔裁定：11-19 21:15 记录第 2 条；11-18 21:52 记录第 1 条〕

## 1. 总体、数据边界与解封顺序

**1.1　分析总体与切分**　留出单位为录制。总体为至少有一个合格评估窗口的 confirmation 录制。保留冻结 ego 资格函数与其 future_scoring_mask；评分还要求 +0.1 至 +3.0 秒的 30 帧（协议第 21–50 帧）全部有效，并逐键逐位与 H5 掩码相符。先报告候选覆盖，单列部分有效窗的排除数，再计算有效日、动作名额和分层切点。any 与 all 两判据一致只在 2,915 个 dev 锚点上核实。〔复审 #1；CL86 批准记录:29〕切分报告第 33、39–40 行记载，confirmation 有 243 个录制、243 个车日（资格过滤前），每个车日恰有一个录制。确认侧另有 631 个未被哈希选中的录制，不在 confirmation 中。27 个车辆 ID 中 26 个在预测器训练集、14 个在 dev；86 个日期中 44 个在训练集、29 个在 dev；合格日数未知。沿用 v2 的录制选择及同车日分组。车辆 ID 与日期的重叠计数据第 27 轮材料包第 27 行及暴露设计〈事实与分析域〉。 〔定义：PACKET_ROUND27.md:27；EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md〈事实与分析域〉，版本与 SHA-256 由 7b 绑定；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–238；SPLIT_REGISTRATION_V2_REPORT.md:33,39–40（录制与车日计数）、49–50（切分规则）；ERRATUM_03_heldout_one_recording_per_day.md:12–17〕

**1.2　配对与权重**　J 是最高概率轨迹在 +0.1 至 +3.0 秒各评分时刻的平均欧氏位移误差。A − B 表示 A 比 B 的观测收益，即同窗 J(B) − J(A)，正数表示误差下降，单位 mm。先按系统配对，录制内窗口等权，同一合格车日内有合格窗口的录制等权，合格车日等权，再取三个系统的算术平均。留出集每个车日只有一个录制，日内录制等权在此处是平凡的。在全体合格分母上，已登记的弃权或无合法动作在该臂相对有限 C-med 的增量记 0。策略之间的差仍由两臂各自误差计算；必需误差非有限时按 2.1 处置，不能当作弃权或删窗；整日没有合格窗口则记 NA 并报告日数，分母为有效日数。 REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md A0、A13，SHA-256 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`。 〔定义：PACKET_ROUND27.md:11–13；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:78–83；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–237；response_fable52/RESPONSE_ROUND26.md:34；SPLIT_REGISTRATION_V2_REPORT.md:33,39–40；ERRATUM_03_heldout_one_recording_per_day.md:17〕

**1.3　估计对象与适用范围**　论文主句先报 A，即留出集上至少有一个通过 1.1 全帧评分资格的窗口的车日的实现均值。条件对象 B 固定预测器、已拟合策略及车辆、日期、城市构成，在观察到的合格日集合上，考虑各日重复采得场景时的期望收益，再按日等权。日间残差独立性无法验证。论文摘要、表题及局限性均限定于留出录制，不外推到新车辆、日期或城市。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–239；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:248〕 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；Stage 2:234、237–238〕

**1.4　操作性参照 Δ**　Δ = 3.185 mm（论文展示值）。冻结计算取三个系统 dev 原生 S0 的日等权 Top-1 ADE 均值的 1%，在查看策略收益前固定，比较沿用全精度 3.1852250056378315 mm。 POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md 第 4 节相关点值规则，SHA-256 `68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc`。 〔定义：PACKET_ROUND27.md:13；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:409；POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44〕 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；Stage 2:409〕

**1.5　数据边界与先后**　dev 暴露工作须先完成，7b 获批前不读取、不列出 confirmation 数据或结果；此次起草亦不打开切分清单。sealed 始终禁读禁列。获批后按 11.21 在受保护的写入与资格环节构建 H5、独立对键并核对评分掩码，之后才做无标签前向及账本。动作进程只接收获准的决策时输入、安全键与资格标志，不能读取写入器物化的未来轨迹、目标、误差或评分标签；用冻结参数生成策略动作和 P_diff 分数，连同参照选择、P_diff 切点与归格、各系统 M2 供体映射及各自 SHA-256、跨系统共同窗口／动作身份核查、各车日暴露标志、两尺度历史命中键及标签前计数一并封存；之后才接入标签，只读一次。留出集不用于拟合、调参或选策略。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209〕〔裁定：11-17 00:31 记录第 3 条；11-19 21:26 记录第 4 条；11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；F29:420–444；F29:555–566〕

**1.6　各输出的有限掩码、分母与失败处置**　下表中的“全集”为 1.1 的评分合格全集。“三级权重”依 1.2 在所列支持上逐层取等权。所有受限表均列实际窗口、录制与车日数；三系统均值须三个组成量均可用。带按 4.2 登记的范围给出。〔复审 #1、#3、#5、#10–15；把关记录:21–35〕

| 输出 | 有限掩码与分母 | 缺失、不可计算或抑制时的报告 |
|---|---|---|
| 总体与覆盖 | 候选键、H5 键及评分掩码依 11.21 对账；评分分母仅含 30 帧全有效的合格窗 | 单列候选、部分有效剔除、合格、可替换窗及无合格窗日；空日 NA |
| 全集配对收益、参照与分配差别、O3 配对收益、O11 原生总收益 | 固定全集，按所需两臂同窗有限误差作差、三级等权；登记的弃权对有限基线保留零动作增量。N6 − C-med、S − N6、S − C-med，O12 两项，§6.8 五项及 O20 两项各登记双带。O3 的 N6 − C-med 沿用上述双带，N6-1se − C-med 与 N6-1se − N6 只列点值；O11 三项只报点值与计数 | 缺全集必需误差依 2.1。仅缺额的 W 策略／匹配层级对照与依赖该对照的分配差别不可用。S − A-S 在 S 自己的出手窗均匀平均合法动作，不依赖 W 匹配。N6-1se 未定义时依 11.3 |
| θ1–θ4（各系统及三系统均值，mm） | θ1 为 P_del 的 U；θ2 为 P_del 出手指示乘以所选删除收益与 14 槽删除收益均值之差；θ3、θ4 分别为 G_direct 的 F_excess、F。登记的弃权按 Policy 记零贡献。录制内平均窗，车日内平均录制，再将日贡献之和除以有效日数 n_eff；日级带用 B≡1 | 整日无合格窗记 NA 并计数。出手分量所必需的损失非有限按 2.1，受影响量及依赖均值 NA 并列原因；双带依 4.2–4.5 |
| 历史比率与份额（描述点值） | 替换策略兑现比 U/H̄、P_del 兑现比 U_Pdel/H̄^del 各取同域均值之比；集中度用指定前列正贡献和除以全部正贡献和；正收益日、编号、日期份额各按相应有效单位计 | 各按登记分母计算，分母为零记 NA、计数，不填零。见 Policy 第 3、6 项及 Stage 2 A13 |
| 其余历史描述量 | Stage 2 按城市、连通块、日期分层，日中位数、截尾均值、影响最大的 5 日、窗数分布及窗等权均值各循 A13；Policy 的 U、其余适用分量、regret、条件均值、分位数及留一范围各用原登记支持与聚合 | 适用的标量日均值仅按原登记配日级带；分层、相关、分位数、留一范围等只报点值。受限支持为空依原量记 NA 并报支持，零扩展量仍照冻结定义。见 Stage 2:240–247、259–263，Policy:175–188 |
| 全集原始及日等权动作率（含 O3 两臂） | 原始率为出手数／该臂全部评估窗数；日等权率为同一支持上动作指示的三级均值 | 空分母 NA；有评估窗且无出手则为 0；未定义臂依 11.3 |
| 匹配分歧率、两参照共有出手比例 | 同系统同策略，分别以策略出手数、两参照相等的匹配数为分母；分子分别为策略出手但参照未选数、两参照出手交集数 | 零名额选空，零分母 NA；有缺口的匹配依 6.3。见 6.6、11.20 |
| O3 选择诊断 | 用 m 个有内层评估窗的 dev 日估 SE；按系统列 (N6, N6-1se) 原网格号，均值行按种子顺序并列三对 | m < 2 封存 N6-1se 未定义状态、m 和原因，SE、τ、编号为空，不记所选动作率。合法选中的 +∞ 保留原编号 |
| O16 去门动作诊断 | 四类互斥计数总和为合格可替换窗数 N，各报计数／N 与日等权指示均值；另列非空桶数、条件零率③／(③+④)，以及同一 N 上 S 最佳分数的有限性检查失败数 | N 或条件分母为零，相应率 NA；正分母零事件记 0。仅 W 排序池另需 P_diff 有限 |
| M2 供体分配诊断 | 按系统以封存的原索引映射计无供体数（其中单列受体速度无效数）、不同已分配供体数及单一供体最大分配次数；含过门前的所有分配 | 无分配时不同供体数与最大使用次数均记 0；无供体受体弃权，按 11.19 计零增量 |
| O4 切点、O5／O13 两张难度表及边际 | 合格可替换窗上逐系统分别用有限 P_diff、有限原生 J 定切点；B1 种子对的平均 J 切点先取两侧 J 均有限者，再按 7.1 检查 H、L。两张难度表按各自五分位 × 有效 L 档归格，L=0 排除并计数。每一格内量再按自身必需字段取有限支持，原始动作率用该支持的窗数，其余依 11.13 | 非有限分层量只报告不可用计数；分别报盲封 P_diff 成员及连接后实际可用、排除数，J 在唯一连接后计算。每量、每格及各预定边际独立按实际 30 窗且 5 日显示，空支持 NA，其余不足只列计数，不并格 |
| O8 速度三档 | 从全部合格窗起，包括 L=0 与弃权窗；有限速度按 11.8 入档，各量再限自身所需字段。原始动作率为档内出手数／实际评估窗数，日等权动作率为同支持三级指示均值 | 缺速度单列计数，各量按实际 30 窗且 5 日显示。对 M2 该窗依 11.19 记无供体，对独立必需的输入故障依 2.1 |
| O10 P_diff 排序相关 | 逐系统将盲封的分数有限可替换窗与该系统 J 有限窗相交，窗口等权、平均秩，先算各自 Spearman，再取三个系数的算术均值 | 分列盲封与连接后支持及两项剔除数；有效对不足两个或任一变量常量则 NA；实际 30 窗且 5 日才显示 |
| B1 调整值及 O17 同支持未调整参照 | 逐种子对取两侧 H、J 及共同 L、速度均有限的配对窗；调整值按 11.7 留列回归，未调整值在同窗取平均秩 Spearman，dev 历史值另栏 | 调整需 n ≥ p+2 且响应非常量、残差方差为正；未调整在 H 常量时 NA；两栏各判，留出栏按实际 30 窗且 5 日显示 |
| B1 分格加权相关 | 7.1 的种子对平均 J × L 格内取两侧 H、J 与 L 均有限的配对窗，格内平均秩 Spearman，以可用格的实际窗数加权 | 每格只需 30 窗；窗不足或 H 为常量的格权重零，报剔除格与窗数；无贡献格则 NA |
| B2 加权 AUC | 各系统／臂／分数各取可替换窗中动作已知且该分数有限的支持；三级权重，出手／弃权成对按权重积计，平分计半；分母为两类总权重之积 | 一类权重为零即 NA，列支持与剔除数；无 30 窗／5 日显示门槛 |
| B3 两种边际相关 | 逐种子分别取有限 (H,J)、(H,L) 配对可替换窗，各在自己的支持上窗口等权取平均秩 Spearman | 有效对不足两个或任一变量常量即 NA，列每项有效窗数；无 30 窗／5 日显示门槛 |
| O18 四指标各自的边际点值、侧间差 | 按该指标的已知车日状态分侧，逐系统、逐量在侧内所需的有限支持上三级等权；未知状态单列，各侧列唯一窗、录制、日、编号、日期及城市构成 | 空侧 NA；各侧实际 30 窗且 5 日才显示。两侧都可显示且各有至少两个该指标的不同单位才报差，单单位侧按 11.18 标记 |
| O18 联合支持 | 每车日仅入一个四指标格，逐分量保留未知；各格数唯一窗、录制、车日、编号及日期 | 仅计数；边际状态未知不抹去其他分量 |
| Q9 两档历史命中剔除 | 各档对三系统共用同一核实命中窗集合，剔除后重算 J、H、N6 − C-med、S − N6 的三级权重与覆盖；不可判定单列 | 空录制退出，无余窗日 NA；按各量剔除后实际 30 窗且 5 日显示，只报点值与计数 |

仅在配带的标量均值具有登记的共同支持时，三系统才先按同日合成贡献，再对日序列作带。系统各自出手域的 Policy 条件均值各系统依冻结规定配带，三系统算术均值只报点。O10 先算每系统的窗口相关再平均；O13 对同名格的系统点值取算术均值，成员可异。原始率各依本行计数口径。三系统须三项均可用，任一 NA 则均值 NA，组成点受抑制则不显示均值。不得平均带端点、另取交集补救或只平均可用系统。带的可用性与报告分支见 4.2–4.5、11.15。〔解决核对:74–80；Policy 补充 01:13–17〕

## 2. 冻结的策略与参照

**2.1　C-med（P10）**　在训练侧可替换窗口内按自车速度十分位，以窗口等权取有符号原生误差轨迹逐时刻、逐坐标的中位数；所有可评分窗口从 S0 预测减去所在层的修正，P10 空层回退至相同训练集的 P3 速度层。若 P3 也无成员，stratum_median 返回 None，直接赋给默认 float64 校准数组的 (30,2) 切片，得到全 NaN。该处分支只累计 P10 回退次数，没有第二级回退或显式停止。这是旧 dev 实现的静态行为。按 11:36 第 1 条，两级桶都空即停下报告，不让 NaN 进入均值。只为 W 匹配所需的 P_diff 缺失，先从对应池排除，缺额依 6.3；去门投影不可用依 11.16 强制弃权并计数，S 最佳分数非有限则该窗无可用 S 动作、计有限性检查失败并退出 W-S 池。M2 的供受体有限性依 11.19。两级桶都空或独立不可缺的输入、校准或拟合物非有限，才停止受影响的全 dev 终拟合（仅记允许的状态／标志）或在留出接标签前停下报告。接标签后全集必需损失依下段，受限统计用各自登记的有限掩码，均不补窗。两处都不自动换回退。网格定义的 τ = +∞ 或 −∞ 是有效设置。〔11:36 记录:18、31；复审 #3〕 SPEC_CL244_v1_0.md §1，SHA-256 `7f650e9e23de709365d67adcc71a42c640774f0272698237896576a18c1862ef`。 〔定义：SPEC_CL244_v1_0.md:12–18；REPORT_CL244.md:88；cl259_run.py:218–228〕 〔裁定：11-20 10:47 记录〕〔定义：F29:185–196、198–213、220；C29:63；cl259_run.py:211–229；cl243_core.py:43–61；cl244_core.py:22–25〕

〔裁定：11-20 12:19 记录〕　必需输入或误差在已连接标签后才发现非有限时，维持原总体及分母，不再读取；受影响的对比及依赖它的三系统均值记 NA 并列原因。计数和独立可定义的结果照报。〔问题单:7–8〕

**2.2　N6(F0)**　沿用 dev 拟合的主轴符号步：在训练可替换窗的 P10 层内，从未中心化残差取定向并规范化的第一右奇异向量，以残差幅度的中位数定基准步长。用 F0 岭预测残差的投影定符号，超过数值门槛时在 C-med 上减去对应的 κ 倍步长；零投影或空训练层弃权。α、κ、τ 及并列规则照规格。 SPEC_CL259_v1_2.md §2，SHA-256 `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`。 〔定义：SPEC_CL259_v1_2.md:52–57〕〔裁定：11-18 21:52 记录第 2 条〕

**2.3　S(F0)**　采用 CL259 §1 复现的 CL253 臂。以 λ 倍 F0 岭预测残差为先验，为本窗全部合法替换打分，取账本顺序的首个最高分；过门才把所选轨迹相对原生的位移加到 C-med。α、λ、τ 按自身内层留出收益联合选，λ 网格止于 2.0，排除 S⁺ 扩展。 SPEC_CL253_v1_1.md §3，SHA-256 `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154`。  SPEC_CL259_v1_2.md §1、§4，SHA-256 `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`。 〔定义：SPEC_CL253_v1_1.md:73–79；SPEC_CL259_v1_2.md:77；cl259_core.py:157–172〕

**2.4　最终拟合**　每个系统在全部 40 个 dev 天上重新拟合 C-med、N6、S，用 dev 已定的规则，冻结校准表、特征、权重、数值阈值及分析代码并打时间戳，之后才可读留出输入。该最终拟合由 15:46 第 26 轮第 3 问授权，不另开 dev 比较；不能用任何留出标签。依 11.6 作 40 天五折选择、全量重拟合并逐系统对 N6、N6-1se、S 每个有定义的臂封存数值 τ 和原网格号；N6-1se 未定义时按 11.3 交接空字段，N6 与 S 的 α 分存；7b 绑定不泄露性能的终拟合入口和无标签套用入口；留出读取完成前仅可读列明的运行字段。 〔定义：response_fable52/RESPONSE_ROUND26.md:33；response_codex/RESPONSE_ROUND26.md:11；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:185–196、198–213、220；策略登记:40、145–154、164、209〕

**2.5　原有参照**　H_cv 按匀速外推的最近接近距离挑替换，G_direct 给候选替换预测收益、过门执行最佳替换，P_del 给删除槽位预测收益、过门执行最佳删除。三者在第二轮只作描述。 POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md P4，SHA-256 `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`。 〔定义：POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102–111〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕

## 3. 终点层级与可写的句子

**3.1　终点与读数**　主终点为 N6 − C-med，衡量一次前向的修正超出冻结校准的观测收益；关键次要终点为 S − N6，衡量搜索相对一次前向修正的增量。S − C-med 为描述量，在相同支持上是前两项之和。即使 dev 没有过 Δ，仍按同一次读取报告。这一读法见第 26 轮 Codex 第 11 行和 Fable 第 39 行，与 15:46 裁定的“只读一次”相容，不另列为用户裁定。三个臂各自相对原生的总收益并列，只报点值与计数，固定说明见 11.11。 〔定义：response_codex/RESPONSE_ROUND26.md:11；response_fable52/RESPONSE_ROUND26.md:39〕〔裁定：11-18 21:52 记录第 2 条；11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:337–343〕

**3.2　并存的原四参数族**　θ1 = U_Pdel，θ2 = Del_sel − Del_rand，θ3 = F_excess_Gdirect，θ4 = F_Gdirect。定义与地位沿用冻结文本。有限点且两带均可用时按 Stage 2 判读，情形④按 4.4 核对两个标准误；零分量回退见 4.3，缺带呈现见 11.15；第二轮的层级、两类新增对比的带与描述臂均不改变该族。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:219–225；response_fable52/RESPONSE_ROUND26.md:41〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕

**3.3　主终点、关键次要终点的英文主句（待用户逐字确认）**　先查点值。不可用时只列 NA 和原因，不出数值主句或方向句。有限时先报 A，仅对 N6 − C-med 与 S − N6 分别使用各自的一句主句，每个终点只出一次，{D} 是有合格窗口的留出车日数，{R} 是其录制数，每个这样的车日一个录制。两终点共用可见表头“留出总体：{D} 个合格车日，{R} 段录制”，即使主终点 NA 也先列该表头，再独立报告关键次要终点。

> Across the {D} eligible held-out vehicle-days ({R} recordings, one per day), the frozen N6 policy changed three-second Top-1 ADE relative to the frozen, development-fitted speed-stratified calibration by a signed gain of {g} mm (calibration error minus N6 error; positive means lower error under N6), the mean of three separately trained systems ({a}, {b}, {c} mm), each a day-equal mean; this describes these recordings and is not an estimate for unseen vehicles, dates or cities.

> On the same vehicle-days, the frozen S policy changed three-second Top-1 ADE relative to frozen N6 by a signed gain of {g} mm (N6 error minus S error; positive means lower error under S; systems {a}, {b}, {c} mm).

〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；Stage 2:234、237–238〕

**3.4　带的附句及四种情形（待用户逐字确认）**　有限点值且两条带均可用时，才在对应 O9 主句后附下句：

> Two nominal 98.75% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [{l_day},{u_day}] mm (city-stratified day resampling) and [{l_cluster},{u_cluster}] mm (vehicle-ID/date clustering).

两带均可用时，对 0 和全精度 Δ 各选且只选一句，依 4.4 的四情形顺序。情形①按带符号收益给出参照值在两带下方或上方的位置；情形④只述参照值的位置：

1. {Zero | Δ} lies {below | above} both bands.
2. {Zero | Δ} lies outside the day-resampling band only; that separation depends on treating vehicle-days as independent, and the contrast is described as not separated from {zero | Δ}.
3. {Zero | Δ} lies inside both bands.
4. {Zero | Δ} lies outside the cluster band only; this does not strengthen the description.

Δ 写作 “Δ = 3.185 mm (1% of development native error; an operational reference, not a practical-effect threshold)”。展示的 mm 数值保留三位小数并带符号，比较用未舍入值（Δ = 3.1852250056378315 mm）。不用 “improved” 或 “achieved”；按未舍入收益决定后缀：正值无后缀，负值在第一主句附 “(error was higher under N6)”、在第二主句附 “(error was higher under S)”，恰为零附 “(no difference)”。仅一带可用时整段带文字改用 11.15 的现存端点、单带标签、缺带原因、固定句及方法限定；两带均缺则只报两条原因，均不出两带句或位置句。 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；F29:454–470；Stage 2:219–223、234、238〕

## 4. 带与措辞

**4.1　关闭版主结果**　正式总体推断保持关闭。主结果为事先冻结、只开一次的测量点估计。分别与 0、Δ 比较，严格大于写“超过”，其余有限值写“未超过”。带用于描述观测波动，不给 p 值，不作显著性判断，不称置信区间。 REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md A12，SHA-256 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:198–201；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212–213；POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕

**4.2　带的范围与算法**　原双向聚类带明限于 confirmation 的四个确认性参数。本轮显式扩围：N6 − C-med、S − N6、S − C-med 各并列城市分层的日级学生化重抽带与车辆 ID／日期双向聚类带，均为名义 98.75%，标“名义、对这些对比未验证”。先形成同窗配对差，各系统用本系统逐日贡献作带，三系统均值在共同支持上先取当日三系统配对贡献的平均，再按冻结方法作带；均值版日级重抽用 B≡1。两条带的范围还包括原 θ1–θ4、6.8 的五项（N6 − W-N6 的系统级与录制内、S − W-S 的系统级与录制内、S − A-S）、11.12 的 N6 − M1 与 M2 − C-med，以及 11.20 的 N6、S 各自的分配差别。原登记只配日级带的量保持单带范围，只报点值的量仍只报点值；不把未登记聚类带当作缺带。日级带与聚类带分别判可用；θ 的带标记零宽回退时仍计作可用聚类带。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:225；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:246–247；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:176；VERIFY_AUDIT_MUSTS.md:306〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕

冻结的 stat_inference.py 的族入口 `analyze_family` 只遍历 Wayformer、AutoBot 各自的 S0 与 Bstar 四个效应名。直接传入 θ 或 N6 等名称不会登记新效应。θ1–θ4 依历史 Policy 报告器 `cl162_policy_pipeline_code/code/cl162/report.py:67–74、241–245` 调用。每个 θ 的三个系统分别以 B≡1 的车日行调用 `analyze_effect(rows, replicates=10000, seed=20261021, expected_cities=EXPECTED_CITIES, bundle=None)`；其共同支持三系统均值先逐日平均三个系统的贡献，再以相同参数单独调用。`EXPECTED_CITIES` 固定为 `("boston", "las_vegas", "pittsburgh", "singapore", "未认证")`。每个进入重抽的 θ 效应各自新建 PCG64(20261021)，这些调用均在新增对比目录之外。新增对比用薄调用层为每一效应构造车日行：每有效车日恰一行，B≡1、D 为该日配对贡献（mm）；共同支持的三系统均值先平均当日三份贡献。不得直接套用原始损失聚合器的基线 B 列。逐效应调用 `analyze_effect(rows, expected_cities=…, bundle=…)`，显式传 boston、las_vegas、pittsburgh、singapore、未认证五层及该签名的索引束。7b 之前绑定调用层的版本与 SHA-256。〔解决核对:33、84–89；stat_inference.py:23–28、177–219、266–311；Stage 2:247〕

新增双带对比另作一次批调用。目录范围为十二项：三个增量；N6 − W-N6、S − W-S 各自的系统级与录制内对照，及 S − A-S；N6 − M1、M2 − C-med；N6 和 S 各自的录制内减系统级分配差别。每项含三个系统及共同支持三系统均值，至多 48 个效应。所有 N6-1se 对比均不入目录。先排除未定义的对比（如 W 匹配失败的对比及依赖它的均值）和没有车日行的效应，两者均不占索引。其余效应在检验日级带的统计可用性之前，将每个非空、通过完整性检查的不同车日签名纳入目录；即使随后因缺少期望层、某层仅一日或原 SE 为零而无日级带，该签名仍分配索引束。每个签名只分配一束。签名是按城市、车日 UTF-8 字节序排列的完整字符串对 `(city, vehicle_day)` 元组序列。签名去重后按 Python `repr` 排序，从本批新建的同一个 PCG64(20261021) 随机流按序调用 `make_index_bundle(..., rng=stream)`；每束按城市字节序生成各层 (10000, nₕ) 的 int32 索引并记 SHA。同签名共用一束。调用层保存完整签名与索引束的对应关系，在调用 `analyze_effect` 前核对效应的签名及束的城市、形状、种子与次数，同层日数相等不能替代车日身份核对。束不含车日身份，冻结函数在统计不可用时先返回，此后才检查束（stat_inference.py:122–128、209–219）。完整性错误依本节后文处置。〔裁定：11-20 15:39 记录〕〔stat_inference.py:131–149、272–309〕

按层权 nₕ/n、层内样本方差（除以 nₕ−1）算原 SE；10,000 次重抽均有效才排序 |t*|，取零起算 ceil(0.9875 × 10000) − 1 = 9874，以 g ± q·SE 作日级带。空支持、总分母非正或非有限、缺任一期望层、任一层仅一日、原点估计或 SE 非有限、原 SE ≤ 0 均不可用。重抽中一次分母非正、SE* 非有限或 ≤ 0、或 t* 非有限即整条日级带不可用。报告原因及实现给出的无效重抽数，保留有限点，不丢弃失败抽样、不打印无穷端点哨兵或 p 占位值。θ 沿用冻结日级返回，新对比的日级带退化也记不可用。〔stat_inference.py:152–174、192–211、233–260；12:54 记录:26〕

重复车日行、行 B／D 非有限、应同支持的签名不一致、索引束的签名、城市、形状、种子或次数不符是输入／完整性错误。接标签前发现时停下报告；唯一连接后才发现时保持总体与分母、停止受影响计算并列原因，该对比及依赖的三系统均值 NA，保留计数与独立可定义输出，不重接、不另选日。上述错误不得当作统计上的单带缺失。〔解决核对:86–89；stat_inference.py:183–190、215–219、281–285；2.1〕

**4.3　双向聚类计算**　至少有一个合格窗口的车日为有效日，整日无合格窗记 NA。点值须有限，有效日上至少有两个不同车辆标识及两个不同日期，二者较小数恰为 2 时 df = 1。三项经修正的方差分量均须存在、有限且非负；任一条件不满足，聚类带不可用并注明原因，不以零补缺。车辆标识数和日期数均只在有效日上数，并在这些车日上计算 V_ID + V_日期 − V_车日，各项乘各自 G/(G−1)；t 分位数为 0.99375，自由度为有效 ID 数与有效日期数中较小者减一。其解释限于加性车辆与日期分量，模拟证据不能保证这些新对比的覆盖率。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:218；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:224〕 〔裁定：11-20 10:47 记录〕〔定义：F29:454–470；Stage 2:218、237〕

〔裁定：11-20 12:54 记录第 1 条〕　通过上述检查后，以存储值精确比较，不加容差。V > 0 直接用 V。V ≤ 0 时取三个修正分量的最大值并计回退次数。最大值为正，两族均用该值，标记回退，聚类带可用。最大值恰为零，θ1–θ4 依 Stage 2 的冻结回退返回 [g,g]，标“零宽：三项方差分量都为 0”及 “frozen zero-width fallback”，另计次数并附 11.15 说明句；新增双带对比依 10:47 规则在最大值 ≤ 0 时聚类带不可用，列原因。缺分量、负分量或组数不足在回退前判不可用。〔12:54 记录:20–29；解决核对:59–66〕

**4.4　正文与摘要的四种措辞**　N6 − C-med、S − N6、S − C-med 均分别对 0 和 Δ = 3.1852250056378315 mm 判位置，O9 的两句主句只用于前两个终点。N6 − M1 与 11.20 的分配差别只对 0 判读；M2 − C-med 只列点值、可用的带与固定表注，不写方向句。参照值恰等于任一端点时算在带内，点值比较仍用严格大于。〔11:36 记录:19；复审 #7–8〕只在点值有限且两带均可用时，按各自登记的参照值判读，以较宽带约束文字。新增对比① 参照值在两带外且同侧，报带符号收益，写参照值位于两带下方或上方；② 在日级带外而在聚类带内，报点值，其差别未超出车辆与日期层面的波动，较窄带的读法依赖无法核实的独立性；③ 在两带内，报点值，两带均不能区分；④ 参照值仅在聚类带外，按 3.4 情形④的位置句并列两带，不据此比较方差或加强结论。θ1–θ4 双带均可用时依 Stage 2:219–223 及原参照范围。情形④并列印出实际的聚类 SE 与日级 SE；仅在前者严格小于后者时使用冻结原句：“在双向聚类带之外、登记的带之内：两条如实并列，写明这是双向聚类方差小于日级方差的情况，不据此加强结论。”若聚类 SE ≥ 日级 SE，只述位置，并披露此处偏离冻结措辞。两种方法使用不同的临界值，不能由端点位置推出标准误次序。回退所得聚类带按 4.3 判定可用性；点值有限且两带均可用时，照该对比的登记范围判读。零宽也不单独支持覆盖率或方向陈述。θ 仅一带时转 11.15。〔裁定：11-20 15:39 记录〕〔12:54 记录:27–29〕 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:219–223〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；F29:353–367；F29:581–587；Stage 2:219–223；F29:37；C29:109、183〕

**4.5　带不可用**　日级调用依 4.2 在统计上不可用时，日级带记不可用，报告原因，不合并层、不填零；有限点估计照报。聚类方差非正按 4.3 处理。包括 θ1–θ4 在内的登记双带量，点值 NA 时点与带均 NA 并列原因；有限点仅一带时列点值、现存端点、单带标签、缺失方法名与原因、11.15 固定句和现存方法限定，不作双带判读。两带都缺时只列有限点及各自原因；O12 的固定表注在这些分支均保留。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:237；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:259；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:218；response_fable52/RESPONSE_ROUND26.md:43〕 〔裁定：11-20 10:47 记录〕〔定义：F29:454–470〕

## 5. 描述臂与两个描述读法

**5.1　M1 与 M2**　两臂只作描述。M1 固定 N6 的出手窗口和步长，方向改为完整 r̂，g(r̂) = 0 时保留 N6 的修正。M2 固定 N6 参数。dev 上用同 P3 速度层、不同车日、按速度排序键取秩近邻的首个供体之 r̂ 替代本窗预测，用受体层的主轴和幅度重新过门，无供体即弃权。留出集供体来自其他留出车日；各系统在有限速度且本系统 60 个残差坐标均有限的合格可替换供体中按 11.19 建图。受体自身残差可非有限，受体速度非有限记 −1 并弃权。M2 以本系统供体残差和受体轴、幅度重新过 N6 数值门。两臂均不重新调参。 DESIGN_CL290_v0_1.md §2，SHA-256 `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665`。  CODE_FREEZE_CL290_PART1.md §3 第8项，SHA-256 `0006e0828c2e0a6b34de891f27db62c8e99e4a0309687653c00d578ed5a4efd3`。 〔定义：DESIGN_CL290_v0_1.md:59–60；SUPPLEMENT_01_CL290_PART1.md:16–19；CODE_FREEZE_CL290_PART1.md:36〕〔裁定：11-18 21:52 记录第 4 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:555–566；cl259_core.py:243–255；cl240_core.py:101–118〕

**5.2　N6-1se 的候选及选择**　每系统固定 N6 选中的 α*、κ*；保留同一组合原有的 12 个门槛行（含 +∞ 全不出手）。U* 和 SE 均取 N6 选中的 τ* 那一行。在有限 U ≥ U* − SE 的候选中，取全部评估窗口日等权动作率最低者，同率取网格号最小者，不加新容差，不另建分位点；只作描述，不进入判定。对每个有定义的臂，所选数值 τ 和原网格号按 11.6 单独封存；合法选中的 +∞ 仍有原编号。m < 2 时跳过选择，按 11.3 封存未定义记录。 〔定义：WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:195–199〕〔裁定：11-18 22:50 记录第 1 条；11-18 21:52 记录第 4 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:79–95、101–105；策略登记:145、154、164〕

**5.3　N6-1se 的 SE 与移植边界**　以内层留出单位的对 C-med 增量算样本标准差（分母 m−1），再除以 √m；弃权、强制弃权和不可替换窗的零增量保留。WOMD 的单位为场景，少于两个时 SE 无定义并停止。nuPlan 的单位为车日，m < 2 时该系统的 N6-1se 输出及依赖均值 NA，封存未定义状态、m、原因，SE、τ、编号为空，不记所选动作率；其他有定义的臂照报；边界、配对点值和 U* ≤ SE 时全弃权的设计后果见 11.3。共享核心有窗口→录制→车日的合成分支。CL298 的九臂 nuPlan 回测没有计算 N6-1se；它只作合成手算，nuPlan 没有已验证实现。写定后不在 nuPlan dev 上验证。 〔定义：cl298_core.py:78–88；SPEC_CL298_v0_2.md:134–135；REPORT_CL298.md:268；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:197–201〕〔裁定：11-18 21:52 记录第 4 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:79–95、101–105〕

**5.4　两个描述对照**　留出集登记 N6 − M1 与 M2 − C-med，只作描述。两者各给两条名义 98.75% 带。N6 − M1 使用 11.12 固定句，M2 − C-med 只配固定说明。N6-1se − N6 只报配对点值（11.3）。第 26 轮第 4 问的 95% 读法及并列水平仅适用于 WOMD（M2 − C-eval）。 〔定义：DESIGN_CL290_v0_1.md:81；PACKET_ROUND26.md:123〕〔裁定：11-18 21:52 记录第 4 条；11-19 15:46 记录第 26 轮第 4 问（仅 WOMD）〕 〔裁定：11-20 10:47 记录〕〔定义：F29:79–95、101–105；F29:353–367〕

## 6. 难度挑窗参照、A-S 与分层

**6.1　P_diff 的单次拟合**　此为 21:52 关闭的窄例外。每个系统在全部 40 个 dev 天上只拟合一次，每个可替换窗口一行，按原三级权重抽样。N 为窗口对象数，L 为截断外对象数。输入为 18 个窗口上下文特征加 N/100、L/100，目标为原生 J/100。固定 3,000 步，无内层搜索。旧草稿的“四折日拟合、给第五折日打分”仅描述原 dev 设计；此处用全 dev 冻结拟合给留出批打分。 〔定义：PACKET_ROUND27.md:35〕〔裁定：11-19 21:15 记录第 2 条；11-19 21:39 采纳记录第 3 条〕

**6.2　P_diff 的拟合与读取边界**　沿用 G_direct 的训练侧加权标准化和常数列处理、LayerNorm→64→32→1 的网络（两隐层 SiLU）、分层权重有放回抽样、MSE、AdamW 与全 dev 拟合的种子派生规则。以窗口取代动作行，每步抽 8,192 行，学习率 0.001，不裁剪梯度。不读取任何 P_diff 的 dev 结果，包括自身 dev 精度。拟合参数在解封前封存。 POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md P3、P5，SHA-256 `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`。 〔定义：POLICY_ADDENDUM_05_DRAFT_v0_1.md:16–19；PACKET_ROUND27.md:72；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124–134；POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:7–9（不裁剪梯度）〕〔裁定：11-19 21:39 采纳记录第 3 条〕

**6.3　盲选的候选池与动作**　在留出集用冻结 P_diff 对可替换窗作无标签打分。每个策略只在去掉自身门槛后有动作且 P_diff 有限的窗中挑（缺额处置见下段）。N6 用受体层主轴上的带符号步，要求训练桶非空且投影有限、非零。S 用本窗全菜单首个最高分的合法替换；候选域为可替换窗。冻结代码以 isfinite(最佳分数) 与分数 > τ 合取，只去掉后者，非有限的最佳分数不构成可用动作。普通 S 不受供体缺失、配对或 N6 投影条件约束。两种匹配共用此池。 〔定义：SPEC_CL259_v1_2.md:55；SPEC_CL259_v1_2.md:69–77；cl259_core.py:193–195；cl259_run.py:373–388；cl259_run.py:404–405〕〔裁定：11-19 21:26 记录第 3 条；11-19 21:43 采纳记录第 1 条〕

〔裁定：11-20 12:19 记录〕　W-N6、W-S 在各自去门后有动作的候选中还要求 P_diff 有限，两种匹配均只在该池内排序。名额为零选空集。若不足实际系统名额 n 或录制名额 nᵣ，将所需名额、可用数与缺口在接标签前封存；该匹配对照和依赖它的分配差别记不可用。策略原动作不动，不补窗。〔问题单:11；复审 #5〕

**6.4　系统级整批匹配（标题对照）**　对每个系统、每个策略，n 取该策略在整个留出批中的实际出手数，从其候选池按 P_diff 由高到低选 n 窗（n = 0 时选空集）；同分按窗口 ID 的 UTF-8 字节序；名额缺口依 6.3。论文中“胜过难度挑窗”以该对照为准，写“在相同干预次数下”。 〔裁定：11-19 21:26 记录第 1 条；11-19 21:26 记录第 2 条；11-19 21:26 记录第 4 条〕

**6.5　录制内匹配（分解对照）**　对每个系统、每个策略、每段录制，以该策略在该录制的出手数 nᵣ，选该录制候选池中 P_diff 最高的 nᵣ 窗；同分规则同上，零名额选空集；正名额不足按 6.3 记缺口。只有这一对照可写“在匹配的开窗率下”。另报录制内参照收益减系统级参照收益。留出集上录制内匹配即车日内匹配，两种开窗率同时对齐；“不按日匹配”在留出集上与录制内匹配相同，无单独含义。该差表示将难度门的车日间分配换成策略的车日间分配所带来的差别。勘误 03 的措辞已由用户于 11-19 22:46 确认。分配差别给两条名义 98.75% 带，只对 0 判读（11.20）。 〔定义：SPLIT_REGISTRATION_V2_REPORT.md:33,39–40；ERRATUM_03_heldout_one_recording_per_day.md:23–30,33–38〕〔裁定：11-19 21:26 记录第 1、2 条；11-19 22:46 确认记录第 1–3 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:581–587；CL370:56–59；22:46 记录:16–21〕

**6.6　报告计数与封存**　对策略及匹配参照同时报出手窗数／评估窗数，以及全部评估窗的出手指示的三级日等权均值。两种匹配均按系统、策略报告选窗分歧率，即策略已出手的窗中参照未选的比例；只报数，不设阈值；出手数为零时分歧率无定义，记 NA。解封后并列报告 N6 的四类计数、全体分母比率和条件零投影率，以及 S 的有限性检查失败数（11.16）。选窗不看标签；名额及匹配缺口、参照选择、P_diff 分数及策略动作在连接标签前一并封存。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:261〕〔裁定：11-19 21:26 记录第 2、3、4 条；11-19 21:43 采纳记录第 3 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:484–496；C29:197–199〕

**6.7　A-S 与取舍**　A-S 保留 S 自己的出手窗口，在每一窗对全部合法替换在相同校准基线上的收益取等概率精确均值（对全部动作求和再除以动作数，不抽样）；其他窗口的动作增量为零。S − A-S 描述同门下选动作的差别。不设 N6 符号平均参照。G_direct 的 D1–D3 分解在 dev 和留出集都放弃。 〔裁定：11-19 21:39 采纳记录第 4 条；11-19 21:15 记录第 2、4 条〕

**6.8　五个参照对照**　分别报告 N6 − W-N6（系统级、录制内）、S − W-S（系统级、录制内）和 S − A-S。五项均标“看过 dev 收益之后设计的次要描述”；五项总体配对差均给两条名义 98.75% 带（4.2），标“名义、对这些对比未验证”，措辞受较宽带约束。带含零／跨零记“未定”。分配差别单列于 6.5。 〔裁定：11-19 21:26 记录第 1 条；11-19 21:39 采纳记录第 5 条〕

**6.9　分层**　可替换窗口的主分层为 P_diff 分数五分位 × L 档（1–26、27–52、≥53；L 为超出输入槽位的对象数）。实际原生 J 五分位 × 同一 L 档只作事后描述，实际 J 只能在连接标签后用于报告，不能据以挑窗。分层格子只报点值。切点、稀疏格与格内报告量依次见 11.4、11.5、11.13。速度三档表及 P_diff 留出排序精度分见 11.8、11.10。 〔定义：PACKET_ROUND27.md:60〕〔裁定：11-19 21:15 记录第 2 条；11-19 21:39 采纳记录第 1 条；11-19 21:39 采纳记录第 5 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；F29:30–36、157–166；F29:263–271；F29:316–322；F29:386–400、403–405〕

## 7. B1–B3

**7.1　B1：调整后的跨种子 headroom 相关**　对每对种子的可替换窗，把两颗种子各自的事后最优替换空间 H、各自原生误差 J 和 L 转为平均秩。两组 H 秩分别对两种 J 的秩、L 的秩、截距及新增的自车速度项作回归，报告两组残差的 Pearson 相关。窗口等权，速度也取平均秩；同支撑、删列和可计算条件见 11.7。并保留分层统计。按 11.4 的种子对平均原生 J 五分位 × L 三档分格；取同窗两颗种子的 H、J 与 L 均有限的配对可替换窗。每格以平均秩算 Hₐ、Hᵦ 的 Spearman，可定义格按本格实际窗数加权，总权重为贡献格窗数之和。少于 30 窗或任一 H 为常量的格权重为 0，按原因报告剔除格数、窗数及前置有限配对排除数。无格可贡献则 NA。0.851／0.830／0.823 为 dev 上的未调整跨种子 Spearman 值；这三个历史值与同窗留出参照分栏并列（11.17）。这里分格要求至少 30 窗，无 5 日条件；11.17 的 O17 留出栏另用 30 窗且 5 日。 〔定义：POLICY_ADDENDUM_05_DRAFT_v0_1.md:46–49；PACKET_ROUND27.md:54〕〔裁定：11-19 21:15 记录第 2 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:231–244；F29:510–515〕

**7.2　B2：N6、S 的出手与难度**　分别对各系统的 N6 与 S，在可替换窗上以出手为二元标签，分别用实际原生 J、P_diff 为连续分数，计算加权 ROC AUC。每个分数分别取动作指示已知且该分数有限的窗，按该支持依 1.2 的录制内窗、日内录制、有效车日三级等权取得窗口权重。每一出手／弃权有限分数对按两窗权重之积计入，正例分数较大计 1，并列计半分。分母为两类总权重的乘积；一类总权重为零则 AUC 为 NA，报告支持与剔除数。这样量度分数区分出手与弃权窗口的程度。分层的量另见 11.13。 〔定义：POLICY_ADDENDUM_05_DRAFT_v0_1.md:51〕〔裁定：11-19 21:39 采纳记录第 2 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:386–400、403–405〕

**7.3　B3：两种边际关系**　每颗种子在可替换窗上分别算 Spearman(H, J) 与 Spearman(H, L)。各自限该对两个量均有限的窗，跨窗等权取平均秩；少于两个有效配对或任一量常数则 NA，列有效窗数。B1–B3 均在留出集报告，只列描述点值；标明 B1、B3 在看过未调整的跨种子 H 后提出，第 27 轮改写与扩展均属事后设计。 〔定义：POLICY_ADDENDUM_05_DRAFT_v0_1.md:53–55；PACKET_ROUND27.md:33〕〔裁定：11-19 21:15 记录第 2 条〕

## 8. 暴露检验的前置条件与解封后的报告顺序

**8.1　解封前的暴露工作**　11 月 17 日 00:31 已确认暴露检验的 dev 部分前置。dev 共同观测普查及安慰剂校准可先做；设计须独立复审后冻结。dev 交叉以 7 个车辆编号、26 车日为主域（23 个登记拉斯维加斯日及 3 个未认证日），另报同一对模型仅在已知城市日上的敏感性，先做一对种子，按精度规则决定是否追加，重训等 WOMD 第三颗种子训练完。11 月 17 日 09:40 记录“记录”第 2 条确认选择器暴露比较（第三层）可选，第 27 轮材料包第 7 行为转述。11-20 裁定第三层跳过；四个指标及读法随本登记独立冻结，由 7b 引用版本及 SHA-256。 〔定义：PACKET_ROUND27.md:7；response_fable52/RESPONSE_ROUND26.md:47〕〔裁定：11-17 00:31 记录第 3 条；11-17 09:40 记录“记录”第 2 条（第 9 行）；11-19 15:46 记录 nuPlan 待办第 1 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444；F29:529–539；10:47 记录:31–33、38〕

**8.2　一次读取后的报告次序**　先报全部合格录制的结果，再按车日的四个二值指标分别报告：车辆 ID 是否见于 dev，车辆 ID 是否见于预测器训练，日期是否见于 dev，日期是否见于同城预测器训练。各侧报平均 H、原生 J(S0)、N6 − C-med 与 S − N6。校准背景行的归属见 11.18 的 12:19 裁定。四个边际二分只报点值，不给带；每侧至少 30 窗且 5 个车日才显示均值。两侧均达门槛后，按 11.18 已裁定的单单位规则决定是否列“未见过 − 见过”之差。另作仅列计数的联合支持表。未知状态、同城日期、三系统显示与原 Stage 2 日期表见 11.18。7b 批准后在接标签前，按已绑定的训练池、dev 录制元数据及获准留出录制元数据，分别比对车辆编号、日期及已认证城市／日期，冻结四个车日标志。用可核实的历史 ego 锚点在同一认证城市、同一米制平面及同一绝对时基比对原训练名单；紧档为距离 ≤ 100 m 且时间差 ≤ 10 s，宽档为 ≤ 300 m 且 ≤ 60 s。分别封存命中窗的安全键及不可判定覆盖，两档均含等号。不同层的城市与路线构成不同，暴露比较只作观察性描述。 〔定义：EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md〈第四层：获批 7b 后的留出分层〉，版本与 SHA-256 由 7b 绑定；PACKET_ROUND26.md:111–113；response_codex/RESPONSE_ROUND26.md:11〕 〔裁定：11-20 10:47 记录〕〔定义：F29:529–539；C30:124；F30:193；10:47 记录:31–33、38〕

〔裁定：11-20 12:19 记录〕　紧、宽两档各自只剔除核实命中原训练名单的窗。三个正式系统使用同一剔除集合，在剩余共同合格窗上重算录制内、日内、有效日三级权重。每档只报原生 J、H、N6 − C-med、S − N6 的点值和覆盖（原支持、命中、不可判定、保留窗／录制／日数），不给带；空录制退出，无余窗日 NA，重新在剔除后实际支持上套用 30 窗且 5 日的显示门槛。dev 剔除敏感性另按暴露设计只作 J、H、Hdel。暴露设计引用本登记的留出表定义。〔问题单:28；复审 #12〕

## 9. 解封前须冻结、须完成的清单（含状态）

**9.1　已完成｜上位规则与可追溯基准**　原四参数、估计对象、三级权重、Δ、正式推断关闭及原措辞均有冻结文本。7a 的 dev 窗口对账与测速名单已记入 Stage 2；这是 dev 证据。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70–75；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:145–149；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212–225；POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44〕

**9.2　已完成｜第二轮角色和带的范围已裁定**　主终点、关键次要终点、三个增量与五个参照对照的带、一次读取及暴露前置顺序已有裁定。未完成｜按本稿所载裁定及待确认说明定稿，独立复审、冻结并打时间戳。 〔裁定：11-19 15:46 记录第 26 轮第 3 问；11-19 21:39 采纳记录第 5 条；11-19 21:15 记录第 2 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444〕

**9.3　未核｜全 dev 策略与分析代码封存**　须按系统封存 C-med 校准表、N6、S 分存的 α 及拟合权重、N6／N6-1se／S 中每个有定义的臂的数值 τ 与对应原网格号（未定义的 N6-1se 交接 11.3 的状态记录）、特征代码及列清单哈希、标准化参数和常数列掩码、分析代码并打时间戳。既有参照的 H_cv、G_direct、P_del 参数（H_cv 无训练预算）、相应权重与强制出手诊断照冻结 P9。现有 dev 冻结代码不能证明第二轮最终拟合物已封存。 〔定义：POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209；response_fable52/RESPONSE_ROUND26.md:44–45；cl259_run.py:371–391〕

**9.4　未核｜P_diff 与匹配程序封存**　须封存 P_diff 全 dev 单次拟合的种子与权重、动作和匹配规则、参照与分层的分析代码。分层算法、稀疏规则和读法已列于 11.4–11.5、11.13；P_diff 切点、归格及计数在 7b 批准后盲算封存。模型封存早于解封；留出分数、参照选窗与策略动作的封存则位于 7b 批准后、连接标签前。 〔定义：response_fable52/RESPONSE_ROUND27.md:22–24〕〔裁定：11-19 21:39 采纳记录第 3 条；11-19 21:26 记录第 4 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；F29:30–36、157–166；F29:386–400、403–405〕

**9.5　未完成｜所列暴露设计的冻结；未核｜dev 工作完成状态**　本次引用的配套输入为暴露设计 v0.6 草稿，版本与 SHA-256 由 7b 绑定；7b 必须交叉绑定最终冻结的暴露设计版本、完整 SHA-256 和执行回执（7 编号／26 日，含 3 个未认证日，并附已知城市子集敏感性）。共同观测普查、安慰剂校准、交叉重训及适用的 dev 暴露诊断须按已批准范围完成；材料仅载待执行、复审及冻结安排，具体各步的完成回执未核。四指标分层与读法独立冻结，由 7b 引用版本与 SHA-256；暴露第三层记“跳过”。 〔定义：EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md〈范围与分块〉、〈判读、封存触发与终局〉、〈第四层：获批 7b 后的留出分层〉；response_fable52/RESPONSE_ROUND26.md:46–47〕〔裁定：11-19 15:46 记录 nuPlan 待办第 1 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444；F29:529–539；10:47 记录:31–33、38〕

**9.6　未核｜模型方案锁定**　第三个模型的选择在 AutoBot dev 结果后决定，第三模型方案与 Wayformer 次要复现方案均须在 AutoBot 的 confirmation 结果揭盲前锁定。现有指定原文给出时点，未核到相应锁定凭据。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:88；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:424〕

**9.7　未核｜D2 及必要诊断审定**　D2 的方法已冻结，执行及审定须在训练后、7b 及 confirmation 开放前完成；所列输入未提供完成与审定的凭据。无论结果如何，正式总体推断保持关闭。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:74；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:427〕

**9.8　已完成／未核｜次要非自车登记**　15:46 确认非自车实验照已冻结登记执行。Stage 2 丙部另列“AutoBot 主线之后，启封前另行补登记”；现有冻结安排已确认，其范围是否满足该项启封要求未核。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:428；PACKET_ROUND27.md:7〕〔裁定：11-19 15:46 记录 nuPlan 待办第 2 条〕

**9.9　未核｜7b 预算、账本和批准**　confirmation 账本的保留内容、预算及其余安排在 7b 定。暴露分层、诊断、分析与封存清单均须就位并获 7b 批准；现有材料未核到预算定案或 7b 批准。7b 引用最后独立冻结版本与 SHA-256，逐项凭据见 11.14。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:430；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440；PACKET_ROUND26.md:113–115〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444〕

**9.10　规则已定／接口待绑定、构建未执行｜confirmation 的 H5 构建与合格窗口**　保留 dev 资格函数的掩码，另要求 1.1 的 30 帧全有效。Stage 2 A3 定义 dev 的 ego 窗口总体，豁免 ego 的移动距离条件，其余过滤条件照旧；按原生方式重算新 H5 记录的工具绑定写入器 651d3030，同一份数据只在一台机器上构建，不跨机器拼接。按 11.21 先绑定独立枚举与比较接口，整份同机重建，前向前逐键、逐掩码对账。7b 获批前只定规则，实际留出输入的构建在获批后进行。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:109–125,128,440〕 〔裁定：11-20 10:47 记录〕〔定义：F29:602–627〕

## 10. 披露清单

**10.1　时间与选择**　披露 CL231、CL243–CL290 的 dev 结果先于本稿、N6 六选一、S 三选一、21:52 的层级选择及 15:46 的审计重问裁定；第 27 轮参照与分层一律标“看过 dev 收益之后设计的次要描述”。 〔定义：DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:149–152；response_fable52/RESPONSE_ROUND26.md:25〕〔裁定：11-19 15:46 记录第 26 轮第 3 问；11-19 21:15 记录第 2 条〕

**10.2　N6 收益集中**　dev 上 N6 相对 C-med 在 40 天中的 33 天为正。把 2,206 个非零窗口中加权贡献最大的 67 窗置零、保持分母，均值从 +5.118 降到 +0.264 mm；这 67 窗约占全部 dev 窗的 2.3%。33/40、67 窗与 2.3% 均列在 dev 披露栏，不作为留出测量。 〔定义：PACKET_ROUND27.md:21；response_fable52/RESPONSE_ROUND26.md:55〕

**10.3　只留出录制**　论文列出 1.1 的资格过滤前的车日数及 ID、日期重叠数，登记时合格日数未知；读取后报告实际合格车日数及无合格窗车日数。留出只发生在录制层，不能由这些估计量推出新车辆、新日期或新城市的表现。 〔定义：PACKET_ROUND27.md:27；EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md〈事实与分析域〉，版本与 SHA-256 由 7b 绑定；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:238〕

**10.4　未做的实验和分解**　实验 B 于 11 月 17 日 09:33 获批，从未冻结或运行，论文披露。全部实验结束后若另做 B，须另立登记，并由用户解除对应关闭。G_direct 的 D1–D3 分解在 dev 和留出集均不做，论文披露。 〔裁定：11-19 21:15 记录第 1、2、4 条；11-19 21:43 采纳记录第 2 条〕

**10.5　名义带的限制**　三项策略增量、五项参照对照以及 11.12、11.20 的配带描述对照均披露“名义、对这些对比未验证”。原四参数两带均可用时按 Stage 2 及 4.4 判读。披露 12:54 裁定的先后：θ 沿用冻结的零宽回退，新增对比用 10:47 的非正最大项规则；θ 缺带时的 O15 格式补足冻结文本未载的情形。零宽回退单列标记、次数及 11.15 说明句，不据带宽作覆盖或方向主张。展示原重抽带时，补充材料按 Stage 2 A12 附原定英文说明，正文不把模拟格点解释成安全阈值。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:214–225〕〔裁定：11-19 15:46 记录第 26 轮第 3 问；11-19 21:39 采纳记录第 5 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:353–367；F29:581–587〕

## 11. 第 29 轮裁定与实施条款

**11.1　O1 训练集双门校准表**　nuPlan 留出集不纳入 C-train。双门指只用 v₀ ≥ 0.5 m/s 的训练记录拟表，再只对同速度域的评估窗施用。WOMD 的 W3 没有授权 nuPlan 新臂。这张表尚未拟合或执行，在 dev 试跑会重开已关闭的一次前向修正实验，且没有 P_diff 的例外。与 C-med 相比，拟合总体从 dev 可替换窗变为 51,814 条训练 ego 记录，拟合与应用都有速度门，切点来自训练 v₀，拟合按窗等权且没有录制标识。因此差别不能单独归因于是否使用 dev 标签。若这些记录也是预测器的训练记录，中位数还涉及样本内残差，此点仅为推断。全速度结果不能判定双门表的效果。只读一次，略去此项后不能补测。 〔裁定：11-20 10:47 记录〕〔定义：F29:51–61〕

**11.2　O2 已核清**　S 的有限性检查与本窗菜单已在 6.3 绑定到原规格和冻结代码。 〔定义：cl259_run.py:387；cl259_run.py:404–405；cl259_core.py:193–195〕

**11.3　O3 N6-1se 的单位、选择与配对点值**　每系统从选中 N6 行的内层留出窗口取 J(C-med) − J(N6)（mm）。全部评估窗零扩展，弃权、强制弃权及不可替换窗的增量为 0。窗口在录制内等权、录制在车日内等权。m 为至少有一个内层留出评估窗的 dev 车日数（预期 40），无窗日排除。用 m 个日均值求样本标准差 s（分母 m−1），SE = s/√m，单位 mm。m < 2 时该系统 N6-1se 不作选择，封存“未定义”、m 和原因，SE、τ、原网格号均为空，不记所选动作率；该臂的收益、动作率、配对差及依赖的三系统均值 NA，其他臂照常交接，不代入 N6、零或 +∞。m = 2 可算。s = 0 时保留有限 U ≥ U* 的行。

有定义时固定所选 (α*, κ*)，只在原 12 行中取有限 U ≥ U* − SE 者。U* 是 N6 选中行的 U。float64 原值比较，等号入选，不加 10⁻⁶ mm 容差。取全部评估窗口日等权动作率最低者，同率取较小网格号；重复门槛的原编号全部保留。合法选中的全弃权 +∞ 是数值门槛，和原编号一起封存。评分有限且严格超过所选数值门槛才出手。全弃权行 U = 0，因此 U* ≤ SE 时 N6-1se 从不出手，配对差等于 −(N6 − C-med)。这是设计后果。两门槛相同时逐日差均为零。

按系统及三系统汇总列 N6 − C-med、N6-1se − C-med，两臂的原始与日等权出手率，并列每个有定义的臂的所选网格号；系统行各列 (N6, N6-1se) 的编号对，三系统均值行按种子 1、2、3 顺序并列三对原编号，不平均编号。未定义的 N6-1se 在对应编号位置留空并注明状态、m 与原因，其所选动作率留空，依赖统计按上段记 NA。N6-1se − N6 = J(N6) − J(N6-1se)，正值表示 N6-1se 误差较低。此配对差只报点值，注明 “no band was specified for this contrast”。 〔裁定：11-20 10:47 记录〕〔定义：F29:79–95、101–105；策略登记:145–154、164〕

**11.4　O4 五分位的来源、归格与封存**　三个维度均取窗口等权的 Hyndman–Fan 第 7 型 0.2、0.4、0.6、0.8 分位数 c₁…c₄。Q1 为 x ≤ c₁，Q2–Q4 为 cₖ₋₁ < x ≤ cₖ，Q5 为 x > c₄。并列同档，不按窗口 ID 拆分；切点重合时保留中间空档，常量全部进 Q1 并标“退化”。无可用窗时切点 NA。某维非有限或缺失，只从对应表剔除，在“不可用”行只报计数。缺分层维度不缩减全集分母；缺全集必需误差则按 2.1 处置。P_diff 匹配缺口另依 6.3 的 12:19 裁定。

P_diff 按系统在合格、可替换且分数有限的留出窗上计算；7b 获批后用无标签输入，切点及格子归属与动作一起先于标签封存。实际原生 J 的切点按系统在 J 有限的合格可替换窗上取；种子对平均 J 的切点按对在两侧 J 均有限的配对窗上以 (Jₐ+Jᵦ)/2 取。两种 J 都只在同一次标签连接中计算，标“按结果分层，仅作描述”，不用来选窗或选策略。 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；策略登记:149（第 7 型）〕

**11.5　O5 两张难度表的显示门槛**　P_diff × L 和实际 J × L 的每个系统、每个格都按该量实际取均值的支撑计数。至少 30 个合格窗口且至少 5 个各含一窗的车日才显示数值；30 窗、5 日正好通过，29 窗或 4 日只列窗口、录制、车日数。空支撑记 NA，计数 0/0/0。三个系统同名格都通过才显示均值。不合并五分位或 L 档；预定的边际行（每一五分位跨全部 L 档、每一 L 档跨全部五分位）独立按同一规则显示。每系统每表报抑制格数及其中的窗口和车日数。P_diff 格的归属与计数先于标签封存，实际 J 表的计数仅在接入标签后生成。报告盲封成员数及唯一一次标签连接后的逐量有限可用窗、录制、车日数，30 窗且 5 日以该量实际可用支持判定。7.1 原 B1 分格自有 30 窗规则。 〔裁定：11-20 10:47 记录〕〔定义：F29:30–36、157–166；Stage 2:323（B5 的先例）〕

**11.6　O6 全 dev 五折终拟合及其读取边界**　每系统保留各臂原有网格、并列顺序和定义，按下列次序终拟合。

1. 沿用原五折。各城市内依 SHA256("selector-fold-v1|" + vehicle_day) 升序，自折 0 起在 0–4 轮转。整车日的全部录制与窗口同折。
2. 给折 k 评分时，排除集 K = {k}，用于评价该折的 C-med 仅用另四折拟合。训练折 j ≠ k 的残差行使用排除 {k,j} 的校准表；标准化、N6 主轴及岭拟合也只用 k 以外的折。P10/P3 在同一训练支撑上拟合，双空桶的确切行为见 2.1。
3. 合并五折留出贡献，按每行算全部评估窗零扩展、日等权的 U。N6 与 S 分别按自身 U、原容差与原并列顺序选择；按 11.3 对有定义的 N6-1se 算 SE 并选择门槛，未定义则交接状态，M1、M2 继承 N6 的行。门槛分位数的样本是可评分的可替换训练侧窗口的有限留出分数，最终选择使用全部 40 天上的五折留出分数。沿用策略登记的 12 行数值定义及重复行编号。
4. 最终 K 为空，各残差训练行用排除其自身折的校准表；最终 C-med、标准化、主轴、岭拟合用足全部 40 天。对每个有定义的臂，数值门槛原样移交，留出集不重取门槛分位数。40 天模型的分数未必复现目标出手率。顺序为 C-med、N6 及其派生臂、S；P_diff 另按 6.1–6.2 的窄例外拟合。

校准表、常数、主轴、系数、N6 与 S 各自的 α*、κ*（N6）、λ*（S）、内部候选行的 U／动作率表均封存。对 N6／N6-1se／S 中每个有定义的臂封存数值 τ 及原网格编号；有定义的 N6-1se 另封存 SE。m < 2 时其未定义状态、m、原因一并封存，SE、τ、编号为空，不记所选动作率；合法选择的 +∞ 仍封存为带原编号的数值。留出读取完成前，可读日志仅含退出状态、代码和输入／输出 SHA-256、各折的车日／录制／窗口数、P10 回退到 P3 的次数、非有限标志及 m。不得读任何 U、增益、动作率、J 摘要、臂间比较、图或选出的参数值（+∞ 门槛会泄露选择信息）。依 11:36 记录第 3 条，留出读取之前不读任何一臂“选出的行是否全不出手”的标志。M1 沿用 N6 已生成的出手；M2 重新过 N6 的数值门。7b 绑定盲终拟合与无标签套用两个入口的版本、SHA-256 及其日志边界。不读取新的 dev 性能结果；读取后披露封存的选择表须另有授权；P_diff 的 dev 输出禁读规则继续有效。 〔裁定：11-20 10:47 记录〕〔定义：F29:185–196、198–213、220；C29:63；策略登记:40、145–154、164、209；cl259_run.py:100–103、211–233；cl243_core.py:43–61；cl244_core.py:22–25〕

**11.7　O7 B1 的同窗秩回归**　每种子对只用两侧 Hₐ、Hᵦ、Jₐ、Jᵦ 及共同的 L、v₀ 均有限的配对可替换窗。窗口等权。两侧 H 的平均秩各作一次回归，同一设计按截距、rank(Jₐ)、rank(Jᵦ)、rank(L)、rank(v₀) 的顺序入列；所有平均秩均在该支撑上取。速度用缓存的锚点自车速度（m/s，与 P3/P10 同源），两颗种子共用一列。缺速度的窗从调整值与 11.17 同支撑参照同时排除并计数。

截距先保留。常量协变量（中心化平方和为零）删列并标记。其余各列向已保留列投影，残差平方和除以本列中心化平方和 ≤ 10⁻¹⁰ 即删列并标记，等于也删。以保留的 p 列（含截距）为准，n ≥ p+2 才取两组残差的 Pearson 相关，等于可算。样本不足、任一响应为常量或残差零方差，调整值记 NA。 〔裁定：11-20 10:47 记录〕〔定义：F29:231–244〕

**11.8　O8 锚点自车速度三档表**　从全部评分合格窗起，包括 L = 0 及弃权窗。按锚点自车速度 v₀（m/s）另列三档：静止 v₀ < 0.5，低速 0.5 ≤ v₀ < 5，行驶 v₀ ≥ 5。非有限速度单列不可用行，只计数。逐系统与三系统汇总列窗、录制、车日数、平均原生 J、N6 与 S 的原始及日等权动作率、同一档内的 C-med − S0、N6 − C-med、S − N6（mm）。只列点值，按 11.5 的 30 窗且 5 日门槛显示，不与难度或 L 交叉；标“看过 dev 收益之后设计的次要描述”。 〔裁定：11-20 10:47 记录〕〔定义：F29:263–271；F29:30–36〕

**11.9　O9 主终点和关键次要终点的论文句**　主句先报 A，即留出集中有合格窗口的车日的实现均值。3.3–3.4 载明两条英文主句、带的附句及对 0 与 Δ 分别使用的四个固定句。固定英文待用户逐字确认。 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；Stage 2:219–223、234、237–238〕

**11.10　O10 P_diff 在留出集的排序精度**　先封存各系统合格、可替换且 P_diff 有限的留出窗集合。在唯一一次连接标签时，另外剔除原生 J 非有限的窗并计数。逐系统算 P_diff 与本系统原生 J 的窗口等权 Spearman 相关，同分取平均秩。报窗口、录制、车日数，以及 P_diff 不可用和原生 J 不可用两项排除数。常量给 NA；按 11.5 门槛显示。列三个系统的点值及其算术均值，任一系统 NA 则均值 NA。均值标为系统汇总，不能解释成合并所有窗口的相关。不给带，不再修改评分。 〔裁定：11-20 10:47 记录〕〔定义：F29:316–322；F29:30–36〕

**11.11　O11 三臂对原生 S0 的总收益**　C-med − S0、N6 − S0、S − S0 三臂并列，按系统及三系统均值报点值与计数，不配带、不判四情形、不与 Δ 比较。固定表注和条件句如下。

> Native-relative totals are context; the former endpoint on these quantities was withdrawn. On identical support N6 − S0 = (N6 − C-med) + (C-med − S0).

当 C-med − S0 的三系统均值有限且 ≤ 0 时必须附句：

> The calibration baseline did not have lower error than the native prediction on these recordings.

〔裁定：11-20 10:47 记录〕〔定义：F29:337–343〕

**11.12　O12 N6 − M1 与 M2 − C-med 的固定读法**　两个描述对照各报配对点值和两条名义 98.75% 带（4.2）。逐日差配对，三系统均值先平均每日贡献再重抽。N6 − M1 的带位只对 0，点值严格 > 0 才称正；点值不可用时记 NA 和原因，不出数值句。M2 − C-med 只列点值、可用的带和固定表注。N6 − M1 的英文与 M2 − C-med 的表注待用户逐字确认。

N6 − M1 的情形①，零在两条带下方：

> With action windows and step magnitudes held at N6's, the principal-axis step had lower error than the full predicted-residual direction by {g} mm on these recordings under both dependence treatments.

〔裁定：11-20 12:19 记录〕（英文冻结时逐字确认）　情形①、零在两条带上方时，以下 higher error 句的 {g} 填 |g|（mm）；表中及未定句仍填有符号的 g。〔问题单:14–16〕

> With action windows and step magnitudes held at N6's, the principal-axis step had higher error than the full predicted-residual direction by {g} mm on these recordings under both dependence treatments.

情形②至④使用下句，②、④另加 3.4 对应的零位置披露。缺带按 11.15 呈现，不写方向。

> The direction of N6 − M1 is unresolved ({g} mm)

下列固定说明始终作为 N6 − M1 的表注保留，包括点值 NA 或缺带时。

> Descriptive; N6 was the largest of six development variants, and this is not a test of the axis restriction.

其中六个 dev 变体是 N1–N6。M1 为 CL290 后加的方向对照，不在六个之内。M2 − C-med 只列点值、可用的带以及固定表注，不另写方向句。

〔裁定：11-20 12:19 记录〕（英文冻结时逐字确认）　M2 的固定表注改用 “can differ”，在点值或带不可用时也保留，待用户逐字确认。〔问题单:14–16〕

> M2 − C-med is the gain of a whole policy in which the gate is reapplied to a donor window's predicted residual; its action set can differ from N6's and it does not isolate the source of N6's gain. Both registered band procedures condition on the sealed donor assignment.

〔裁定：11-20 10:47 记录〕〔定义：F29:353–367；Stage 2:218–225；cl259_run.py:11；cl259_core.py:29；DESIGN_CL290_v0_1.md:59–60〕

**11.13　O13 难度 × L 格内的量与分母**　先限制到本系统该格的合格可替换窗，再在录制内窗口等权、日内剩余录制等权、剩余车日等权。两表每格只列下列各量：

| 格内量 | 单位、支撑与读法 |
|---|---|
| 窗口、录制、车日数 | 计数，限本格 |
| 平均原生 J、平均原生 H | 各以 mm 表示。H 为相对 S0 的单次替换空间，作尺度参照，不能作 N6 或 S 增量的界 |
| C-med − S0 | mm，本格同窗配对 |
| N6、S 出手率 | 每臂各列出手窗数／本格窗数及动作指示的日等权均值；零窗记 NA |
| N6 − C-med、S − N6 | mm，本格同窗配对，各策略弃权窗保留、该策略的动作增量记 0 |

L = 1–26、27–52、≥53；L = 0 排除并计数。三个系统的同名格可有不同的五分位成员；按同名格取算术均值，一系统 NA 或被抑制即不显示该均值。只报点值，执行 11.5。相同支撑上 S − C-med 等于两增量之和，不另印。不列收益／H 比，原生 H 不能作兑现份额的分母，另造相对 C-med 的事后最优动作也未经定义。不列格内参照对照，W-N6、W-S 按最高 P_diff 挑窗，其在高分位的集中主要由选窗规则决定。 〔裁定：11-20 10:47 记录〕〔定义：F29:386–400、403–405；F29:30–36、157–166〕

**11.14　O14 独立冻结及 7b 凭据清单**　本登记独立复审、冻结。修改另发新版本、保留修订日志。7b 引用最后冻结版的版本与完整 SHA-256。以下为 7b 应核凭据；逐项列工件、SHA-256 和日期。

1. 登记冻结版本、摘要与修订日志。
2. dev 依赖诊断 D2 的执行及审定记录。
3. 盲终拟合与无标签套用入口的版本及 SHA-256，各系统 N6 与 S 分存的两套 α、相应封存终拟合物及仅含 11.6 许可字段的运行日志。对每个有定义的臂核数值门槛（含合法选中的 +∞）及原网格号；未定义的 N6-1se 核状态、m、原因、空 SE／τ／编号及未记录所选动作率。
4. 已封存的 P_diff 参数及未读其 dev 输出的声明。
5. 预测器 checkpoint 摘要、第三模型与 Wayformer 次要复现方案在 AutoBot 的 confirmation 结果揭盲前锁定的回执（版本、时间与 SHA-256），以及重训所依赖的 WOMD 第三种子状态。
6. 启封前须补办的登记。
7. 冻结暴露设计版本与 SHA-256，第一、二层完成及 T3 终局回执（含七编号／26 日、3 个未认证日与已知城市敏感性）；第三层记“跳过”。冻结四个指标的定义、普查和配对敏感性的读法。
8. 账本保留项目及预算。
9. 11.21 的录制到锚点枚举器、时间网格与场景配置、键序列化、独立覆盖比较器四项绑定，换机时的 dev 子集及字节不一致处置，另列写入器摘要、机器标识及输入清单摘要（不列内容）。
10. 4.2 日级带薄调用层的版本与 SHA-256、分析代码摘要及合成数据端到端测试凭据。
11. 封存次序的记录：批准 → 受保护构建、独立逐键核对及评分掩码核验 → 无标签前向与账本 → 生成无标签分数、动作、参照选择、P_diff 切点及各系统 M2 供体映射与各自 SHA-256 → 封存 → 唯一一次连接标签。
12. 7b 批准前未读、未列 confirmation 数据或结果的声明。
13. 明载批准人、时间及确切摘要集合的批准记录。

独立冻结、文件命名均不构成启封批准。 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444；Stage 2:424–430、440；策略登记:207–209〕

**11.15　O15 缺带、退化与不可计算**　缺带规则仅适用于 4.2 明列的双带量。原四参数也按以下缺带分支报告，只有有限点且两带均可用时按 Stage 2 及 4.4 的冻结措辞与情形④限定判读；原单带量沿用各自登记。点值有限就报告；严格超过 0 或 Δ 只是点值陈述，各对照沿用自己的参照范围。点值 NA 时各项 NA 并给原因。有限点值在两带均缺时列点值和两项原因，不出位置句；11.12 的固定表注照列。仅一带可算时列有限点及该带端点，标 “single nominal 98.75% band; paired reading unavailable”，并列缺失方法的名称及失败原因。不判四情形，正文不对 0 或 Δ 作“在带外”的陈述。固定句：

> Only the {day-resampling | cluster} band could be computed ({missing_band} band unavailable because {failure_reason}); no two-band reading is made.

仅余日级带加 “this band assumes independent vehicle-days”；仅余聚类带加 “this band alone does not support a directional statement”。日级带的完整失败条件见 4.2，不并层、不填零。聚类在有效日上数车辆标识与日期，二者较小数 < 2 时不可算，正好 2 时 df = 1。方差边界按 4.3 区分 θ 与新增对比。θ 的 [g,g] 是可用带，打印两个相等的端点、零宽回退标记及单列次数；无论另一条带是否可用均附下列说明（冻结时逐字确认）。 〔裁定：11-20 10:47 记录〕〔定义：F29:454–470；Stage 2:218–223、237、259〕

> The frozen fallback gives a zero-width cluster band because the observed daily contributions have zero variation. Its width does not establish 98.75% coverage.

示例（仅说明输出分支）：若 θ 的贡献恒为零、五个城市层各至少两日且有效编号和日期充足，点值为 0，原日级 SE 为零，聚类带为 [0,0]。列“零宽：三项方差分量都为 0”及 “frozen zero-width fallback”、该例零宽回退计数 1、上述说明及 “single nominal 98.75% band; paired reading unavailable”。O15 固定句填为 “Only the cluster band could be computed (day-resampling band unavailable because the original day-level standard error was zero); no two-band reading is made.”，再列 “this band alone does not support a directional statement”。不作四情形或 0／Δ 带外陈述。同条件下新增对比恒为零时只列点 0 和两项原因（日级：原 SE 为零；聚类：三项最大值为零），不出位置句；适用的 O12 固定表注仍列。〔12:54 记录:20–29〕〔裁定：11-20 15:39 记录〕〔解决核对:66–68〕

**11.16　O16 候选池与强制弃权的分母**　按系统以全部合格可替换窗 N 为分母逐窗互斥归类：① 所需训练桶为空，无轴，投影不可测；② 桶非空但投影非有限或无法计算，强制弃权；③ 桶非空，float64 投影恰为 +0.0 或 −0.0，不用容差；④ 桶非空，投影有限且非零，具备 N6 去门动作资格，次正规非零值也在内。列四类计数并核和为 N，各列计数／N 及相应指示的日等权均值。并列非空桶窗数及条件零投影率 = ③／(③+④)，即零投影数 ÷ 桶非空且投影有限的窗口数。分母为 0 记 NA，正分母零分子为 0。S 的最佳分数未通过有限性检查的窗数在同一分母上并列，供解释 W-S 池。上述四类保持全 N 分母；按 6.3 的 12:19 裁定，W-N6 排序池在④上另要求 P_diff 有限，W-S 排序池在最佳分数有限的可替换窗上也要求 P_diff 有限。 〔裁定：11-20 10:47 记录〕〔定义：F29:484–496；C29:197–199（条件零投影率）〕

**11.17　O17 B1 的两组未调整参照**　按种子对分栏：留出栏并列调整后的 B1 和在 11.7 完全相同窗口上取的未调整 H 跨种子 Spearman（平均秩、窗口等权）。dev 历史栏明确标为 (1,2) = 0.851、(1,3) = 0.830、(2,3) = 0.823，标“dev、原支撑、登记前计算”。不计算两栏之间的差。逐对报 n，留出值按 11.5 的门槛显示。任一侧 H 为常量则该未调整相关 NA；调整与未调整值分别判定，一项 NA 不压下另一项的已定义值。 〔裁定：11-20 10:47 记录〕〔定义：F29:510–515；F29:30–36；PACKET_ROUND27.md:54〕

**11.18　O18 四个暴露指标的边际报告**　按 8.2 的四个指标分别将整车日归入见过／未见过。先报全体，再报每侧的日等权均值。两项策略量为 N6 − C-med 与 S − N6。校准背景行的归属按下段 12:19 裁定。每侧列唯一合格窗、录制、车日、不同车辆 ID、不同日期的数量及城市构成；每个系统在该侧至少 30 窗且 5 车日才显示点值，等号通过，不并格。不达门槛只列计数，空侧点值 NA；一侧被抑制不压下另一侧可显示的点。三系统均值须三者都有可显示的量，缺一则均值 NA，有抑制即抑制均值。

〔裁定：11-20 12:19 记录〕　C-med − S0 仅在本登记的四个边际表中作校准背景行；配套暴露设计引用本登记。差 = 未见过 − 见过，正值表示未见侧较大。两侧均达显示门槛，且各自至少有两个该指标对应的不同单位（车辆指标数不同车辆 ID，日期指标数不同日期）才报差，恰有两个通过。若一侧只有一个对应车辆或日期，保留可显示的侧值，差标“单一车辆／日期侧，不显示”。〔问题单:17–19〕

未知状态单列计数，不归入任一侧。同城训练日期指标如未能在封存前计算，整项比较 NA，不拿任一城市的 44/86 代替。只报点值，不给带。另作一张四指标联合支持表，各格只列不同合格窗、录制、车日、车辆编号和日期计数。四指标均取 8.2 的盲封车日标志，任一分量未知就在该分量保留“未知”，其余已知分量照录，每个车日只入一个联合格；边际表的未知只影响对应指标，不列联合分格结果。Stage 2 原有“日期是否曾见于 dev 或训练”的描述另表沿用。各侧城市与路线构成不同，本比较只作观察性描述。 〔裁定：11-20 10:47 记录〕〔定义：F29:529–539；C30:124；F30:193（仅联合计数与原有日期表）；Stage 2:240–241〕

**11.19　O19 M2 的跨车日供体选择**

〔裁定：11-20 12:19、12:42 记录〕　7b 获批后，在共同的原始窗口索引上按系统执行以下步骤，供体图分别生成和封存。〔解决核对:45–51〕

1. 受体为全部评分合格、可替换窗。由本系统封存的终拟合 N6 在选中设置下生成 30×2 预测残差。供体须评分合格、可替换、速度有限且该系统全部 60 个预测残差坐标有限。受体自身残差无需有限。
2. 受体速度非有限，直接记 −1、弃权、相对有限基线的动作增量为 0，在无供体总数内单列速度无效数；该窗不进任何供体池。有限速度受体只借同一 P3 档、其他车日的供体，可同一车辆编号。三档为 v₀ < 0.5、0.5 ≤ v₀ < 5、v₀ ≥ 5 m/s。
3. 每次以“本系统合格供体掩码加当前受体”调用绑定的 `first_donor`，向函数传原始 v₀，由函数形成 1 + |v₀| 排序键，仅保留当前受体返回的原索引。为自己的秩补入的受体不会因此成为别人的供体。批量实现须给出逐位相同的原索引；只在供体上调用或事后过滤共用候选的前 20 个均不足以实现本规则。
4. 排序、并列、空池及原索引映回依下段。

cl259_core.py:243–255 的 first_donor 传入可替换窗的 P3 档、车日、1 + |v₀| 和窗口 ID；cl259_run.py:100–106 给出调用。cl240_core.py:101–118 的 donor_pools 先在同档中排除本车日，要求供体排序键 > 0（此处传入速度键，不用 J）。把该受体放回它自己的合格供体序列，按（速度键升序，窗口 ID 的 UTF-8 字节升序）排秩。候选按（与受体的绝对秩差，候选自身的秩，候选索引）升序；秩距并列取较低秩。每池最多 20 个（cl240_core.py:19、117），first_donor 只取池首并映回原窗口索引；空池为 −1。速度键并列用 ID、秩距并列用较低秩，这两步依代码执行。

5. 供体可复用，空池记 −1 并弃权。取得供体时，将该系统的供体残差投影到受体轴上，使用受体步长；仅当投影有限、非零且绝对值严格超过封存的 N6 数值门槛才出手。受体轴或投影不可用则弃权，相对有限基线的动作增量为 0；C-med 独立必需故障依 2.1。各系统在接标签前分别核验并封存按原受体顺序的供体索引／−1、该映射的 SHA-256 及动作。依 1.6 逐系统报告无供体数、其中速度无效数、不同已分配供体数和单一供体的最大使用次数。按分配计数，不受随后是否过门影响；无分配时后两数均为 0。 〔裁定：11-20 10:47 记录〕〔定义：F29:555–566；cl259_core.py:243–255；cl240_core.py:19、101–118；cl259_run.py:100–106；DESIGN_CL290_v0_1.md:60〕

**11.20　O20 车日间分配差别**　对 N6、S 各自算录制内参照收益减系统级参照收益，正值表示车日内匹配参照误差较低。报配对点值和两条名义 98.75% 带；基于逐日配对差，三系统先平均每天的贡献再作带。仅对 0 判四情形，点值严格 > 0 才称正；文字受较宽带约束。缺带按 11.15。两种参照在每个窗口的选择都相同时，点值恰为 0、日级重抽退化，如实报告退化。对匹配成功的同系统同策略，另报共有出手比例 = 两种参照出手窗集合的交集数 ÷ 两者相等的匹配数；匹配数为零记 NA，匹配缺口依 6.3。系统级匹配仍为标题对照，正式推断仍关闭。 〔裁定：11-20 10:47 记录〕〔定义：F29:581–587；Stage 2:218–223〕

**11.21　O21 整份 H5 重建与逐键对账**　7b 批准前不打开、不列、不构建任何留出输入。获批后按封存切分清单的摘要，整份重建哈希选中的 243 段录制。另 631 段未选录制不构建，不拿来替补失败录制。整次构建只用一台机器，允许在同机按录制续跑。记录主机、CPU、操作系统及库版本。7b 前须绑定录制到锚点的枚举器、时间网格与场景配置、键的序列化、独立覆盖比较器四项的版本与 SHA-256。优先 dev 构建机；若不可用，批准前只在新机重建 dev 子集，对比字节及哈希，不读性能；所用 dev 子集的范围／摘要、字节不一致时如何处置均须在 7b 前预定，当前未核到定案。

写入器 base_dataset_provenance_cl133.py，SHA-256 `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7`。移动距离豁免只给 sdc_id，非 ego 对象沿用原生过滤：原生条件适用的非 ego 车辆移动 < 2 m 排除，恰好 2 m 通过该条件。此条件与 0.5 m/s 速度切点无关。按完整场景处理全部预测中心及其他对象，保留写入器的原生退路，不按目标窗分别构建。候选 ego 资格与掩码原样调用 dev 的 eligibility_v1_0_1.py:217–253（ego_evaluation_eligibility，SHA-256 `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945`）；7a 窗口计数对应 cl78_window_counts_v2.py，见绑定表。按 1.1 将其 30 位评分掩码与 H5 权威评分位逐位逐键核对，另要求 30 帧全有效。记录候选覆盖、部分有效排除数与最终评分合格数，再算合格日、名额、切点。受保护写入器及资格检查可接触构建所需目标字段；动作与前向进程不得接触未来目标或误差。

由已绑定枚举器从获批录制及冻结时网、场景配置独立导出期望键，不从 H5 或遍历既有 ego 清单反推。键由录制、锚点时间戳、轨迹标识确定，两侧按同一键序列化，分别查重复，按两个方向核对遗漏及多余；前向前出具独立比较器回执。按城市报请求／建成／失败的录制数及失败原因、候选／合格／可替换窗口数、有效车日数和无评估窗车日数；无窗日 NA。标签连接前有故障则停下记录，只修不涉及标签的构建故障，并在同一台机器上整份重建，不局部修补；连接后不得通过重建改变总体，如实报告故障。 〔裁定：11-20 10:47 记录〕〔定义：F29:602–627；Stage 2:75、109–128、145–149、234–238、440；REPORT_CL133.md:35；base_dataset_provenance_cl133.py:1000–1018；CL82_REPORT.md:65、273；eligibility_v1_0_1.py:217–253；cl78_window_counts_v2.py:238–256〕
===== Material F =====
# 校准后还剩多少选择空间，照搬损失集中在哪些误差方向？

Tier 1 - 五模型八格的科学审阅。误读会把事后选优当成决策能力，或把误差方向与动作响应混为一谈。  
Action: none

2026 年 12 月 22 日，台北。审阅对象为原会话[校准菜单与余弦分层独立稿 v1](../cl_mainline_operations_20261222/PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md) 第 1–86 行，SHA-256 见 [C1409]。已登记的[原补充 v2](../cl_mainline_operations_20261222/PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md) 单独保留 [C1334]。本文没有签发、推送、取数或留存效力。

## 一　给负责人的选择

**建议趁套用前把两项都写定，优先同起点菜单。** 新稿已经纳入开门后必须替换的最佳收益、校准尺度供体、两套余弦分档以及全体权重下能加回总损失的金额。我赞成这四处取舍。余弦段应保留第 72 行的解释限制。两项都列为补充，登记的 W4、W2、W1 次序不动。原会话统筹许可。[C1409] 7–11、22–45、51–86，[C1399] 100–102

- **主句。** 看答案能从多少动作里挑到多大改善，换一次训练能带走多少，在给定信息下实际选到多少，分三层陈述。原生供体和照搬检验前两层。校准后全菜单把第三层的实际改善放回它自己的动作集。决定是否优于同信息直接修正仍看 S 对 N6 的配对差 W2。W1 和 W4 分别衡量 S 和 N6 相对校准的改善。不能将 W2 写成先做 N6 再加 S。[C28] 150、159、171，[C913] 203–225，[C734] 27–38
- **为什么值得现在做。** 上一轮先保住评分材料。v2 第 17–22 行若实际完整留存并能关联原门、轨迹、分组，校准菜单和余弦的主体可在另批后重算。不过字段本身没有写定分母、分档或解释。校准供体要重建有方向的伪目标，原生逐动作 ADE、平方和与原供体汇总不够。事后才选分档也只能标探索性。[C1399] 17、62–66，[C1334] 11–32
- **哪一项值得占用同次评分。** 首先确保全菜单含关门窗、强制替换点值和校准供体重选。余弦沿用原六向赢家，成本主要在分组和区间。原生供体重选、完整轨迹与真实目标同时可用的时段尤其要保住。每窗再遍历 20 抽的合法替换会增加计算，无法由此推定整个评分耗时翻倍。[C1334] 11、28–32、44–55，[C1409] 35–45、74–84

**时点。** 原 v2 在 13:13:56 已核远端可见，13:14:11 独立克隆核毕。13:20:51 的 142 回执为软件安装，无模型加载、研究输入或前向。第 13 项把套用放在三颗前向与回读之后，接标签另批。依据本次可见的正式回执，仍有提前写定的机会。不能从这些记录断言某一瞬间的在线状态。新稿的形成时间不替代它自己的远端时间戳。[C1400] 15–39，[C1406] 7–16，[C804] 80–83，[C1404] 20，[C1409] 9–11

以新稿实际远端可见、独立回读和无预览证据划界。若已套用而未接标签，明示当时已知信息和晚定内容。接标签后不追记为事前。已授权构建、核对、前向照原分工继续。按负责人完整性决定，若关键输出在第一次不可逆读取前仍无保障，等补齐或本人明确取舍，不擅停在途工作。主件成功后同进程处理补项，独立失败分项记录，不补读。[C1307] 15–19，[C1334] 9–15、57，[C1409] 9–11、80–86

## 二　同起点的菜单比新下界更直接

### 2.1　旧下界保留什么意义

以下 $E$ 均含原评估的全体权重。$X=J(C)-J(S)$，$Y=J(C)-J(N6)$，改善取正，金额用三秒首选 ADE 毫米。原下界 $p=E[(X-Y^+)_+]$ 衡量已知答案时向 C 和 N6 增加 S 的价值。反向 $q=E[(Y-X^+)_+]$。逐窗相减得 $p-q=E[X^+]-E[Y^+]$。因为校准菜单包含实际 S，$E[(H_C-Y^+)_+]\ge p$。这确实排除“给定的 C 与原 N6 已覆盖全部这些机会”。无法借此说换对象有独特信息、其他直接修正无能为力或部署时可取得这些改善。[C1399] 73–98，[C1407] 57–82

|已读格|加入 S 的 p|加入 N6 的 q|p 减 q|07 的 p 减 q|
|---|---:|---:|---:|---:|
|AutoBot WOMD|16.057|15.859|0.198|−1.662|
|Wayformer WOMD|4.529|1.605|2.924|2.784|
|AutoBot nuPlan 留出|9.584|9.048|0.536|−5.698|

均为同支持金额复算，三位显示，无新增带。反号发生于两种增量的差。两种增量各自都非负。合成两等权窗中，N6 均不改，S 得 +30、−74，平均亏 22，仍有 $p=15$。AutoBot nuPlan 留出的原生六路事后空间约 196.528，原生单换约 64.377，动作域不同。这些都支持将 p 和 q 成对留在审计，不用作正文发现。[C734] 2–14、27–38，[C1318][C14][C1405]，[C1408] 13–23、37

### 2.2　多留一个平均数，可将差额拆成三项

对每窗原生首选 $P$、校准首选 $C$、合法单换首选 $V_a$，定义 $Q_a=C+(V_a-P)$，$X_a=J(C)-J(Q_a)$。行动集 $R$ 不含不动。令 $M=\max_{a\in R}X_a$，$H_C=\max(0,M)$，用 $A$ 表示 S 真正出手。合法空菜单 $H_C=AM=0$，此时不求 $M$。预测缺失另记。Wayformer 的 S 从 31L 个替换中选择，经门控制是否执行，不能把不动塞入这次排名。[C28] 150、159、171、305，[C913] 197–222，[C1409] 15–26

$$
E[H_C]-W1
=E[(1-A)H_C]+\big(E[AH_C]-E[AM]\big)+\big(E[AM]-W1\big).
$$

|项|可写的含义|不能推出|
|---|---|---|
|关门处的机会|S 未行动时，看答案能找到的正收益|实际放宽门就能兑现|
|开门后所有替换都亏的代价|即使开门后总挑得最好也会损失的量|门在决策时一定可识别这些窗|
|同门必须替换时与最佳动作的差|在同一批出手窗上，看答案后重排能多得多少|存在部署时可学会的同额提升|

三项非负。原同门均匀替换均值记为 $U$，则 $E[AM]-U=(W1-U)+(E[AM]-W1)$。其中 $W1-U$ 对应原 S 对 A-S，直接回答首选相对均匀的优势。这个对照比较首选与随机替换，拟议分解比较首选与知道答案后的最佳替换。[C28] 159、171，[C1409] 24–33

**两个 31 选项的合成窗。** 都选第一项，前三项分别为 (−2,−3,−4) 和 (−2,0,−7)，其余 28 项都为 −3。两者 $H_C=0$、S 得 −2、均匀得 −3。前者差额 2 全是必须替换的损失，后者 2 全是选择损失。多报 $E[AM]$ 才分得开。直接用均值之比 $W1/E[H_C]$，分母正时至多一，允许负值。若分母为零仍留金额，不报比值。[C1408] 27–29，[C1409] 22–33

### 2.3　供体要保住受体校准后的误差尺度

赞成新稿第 37–45 行。复用原生供体池和 20 个抽号，取归一化原生残差场 $u_d=(P_d-y_d)/J_{y_d}(P_d)$，其中长度按逐帧欧氏距离的均值。新目标为 $y'_{id}=C_i-J_{y_i}(C_i)u_d$，故在 C 处的误差仍为真实的 $J(C)$。这测试原生供体方向下校准菜单的机会，供体仍按原生误差匹配。它没有固定伪目标坐标，也没有改用校准残差重配供体。[C1334] 26–32，[C1409] 35–45

取每帧同一维度，目标 0，$P=2,C=1,u_d=-1$，两种位移 −1、+3。沿用原伪目标 4，C 处误差为 3，校准菜单可取 3。改用新伪目标 2，C 处误差为 1，可取 0。若不区分这两件事，供体结果可以从 0 变成真实上界 1 的三倍。[C1408] 30–33

应并报供体均值与真实均值之比、真实减供体的差。保留分子有供体和分母全有效的支持，空池、速度无效、零分母及缺日分开，三颗比的平均与共同支持的合并比区分。私存三个菜单的逐窗供体均值有利于以后改分层，计算本次总体均值并不要求长期逐窗保存。若另获准，按标签级保护、合成回读及实际核收执行。不能把清单当成落盘证明。[C1334] 15–22、32，[C1409] 43–45、84，[C1404] 30

## 三　余弦能定位损失，不能单独解释响应

### 3.1　开发集重算和新格读法

AutoBot nuPlan 开发集 CL240 第 95–99、250–283 行，六方向在低、中、高三档的条件比值平均为 −0.2164、0.3919、0.6983。最高档三个下边界的均值约 0.98753，最低档三个上边界的均值约 0.75550。0.755 和 0.987 是看过这格后提出的近似切点。六方向都出现低档亏、高档赚，六方向共享三个系统，不能当六次独立复现。[C1407] 7–38，[C1408] 2–12

- **等数分档**复查相对位置。两个方向共用一套档。三等分会把高档窗数占比固定在约三分之一，值得报的是门槛、全体日权质量和目标机会份额。**固定切点**可看绝对同向程度及其分布是否变化。零范数、不可换和无效数据各按定义处理。分档和索引均固定，区间条件于这些档，不含重新确定切点的变异。[C1409] 49–54、68、76–80
- **条件表现**按档内有支持的录制、车日重算。用各档窗数拼回旧开发集的照搬改善，与可换窗总体相差 −1.076 至 +0.757 mm，远超原表舍入。原表中的条件比值并不能回答“高档贡献了多少总损失”。[C1408] 2–9，[C1409] 58
- **对总体的贡献**保留全体权重，按档 $g$ 报 $b_g=E[1_gG]$、$h_g=E[1_gH]$、$h_g/EH$ 及损失额 $h_g-b_g$。当 $E H>0$，各档的 $(h_g-b_g)/E H$ 加总为该方向的 $1-EG/EH$。若想说损失主要集中于某档，可直接报该档在 $E[H-G]>0$ 时的损失份额。$h_g=0$ 仍可能 $b_g<0$，不能丢掉。比较目标颗的两个入向时先对准共同支持。[C1409] 58–72，[C1334] 44–49

**翻案条件。** 若最高固定档保留好，但它承担的总损失仍大，就撤回“损失大都在其他档”。若绝对同向档太稀、分母为零或触发抑制，结论留空。最高档保留差，能反驳“方向近就足够”。两种情形都不能单独区分误差幅度、时间结构、赢家间距与动作响应。Wayformer nuPlan 的数据也不能替 WOMD 的 0.414 对 0.108 找原因。[C754] 20–34，[C1409] 68–80

### 3.2　连余弦、幅度和每个动作的误差都一样，归因仍能不同

以下为合成反例。每帧沿同一轴，两个训练实例的原生有符号误差分别是 +1、+4，余弦为 1。另有同名动作 a、b，其余动作若需补足可用不动等效的位移。下表给出相对各自原生的位移。[C1407] 83–97，[C1408] 24–26

|合成情形|来源 s 的 (a,b)|目标 t 的 (a,b)|s 的不动、a、b 误差|t 的不动、a、b 误差|
|---|---|---|---|---|
|同样响应|(−1,−4)|(−1,−4)|(1,0,3)|(4,3,0)|
|不同响应|(−1,+2)|(−7,−4)|(1,0,3)|(4,3,0)|

两种情形都是 s 选 a、t 选 b。照搬 a 到 t 保留 1/4，反向照搬 b 到 s 保留 −2。第一种没有任何响应差，照搬仍会亏。两种的误差、同选率、保留率和所有余弦档表现也都一样。这里限定在所列标量上，有坐标的动作位移本身可以区分两例。[C1408] 24–26

**若将来确需区分两项因素。** 对这一对赢家固定 $a_s,a_t$，以 $e_i=P_i-y$ 表示误差场，$\delta_j(a)=V_{ja}-P_j$ 表示位移。记 $J(z)$ 为残差场的平均欧氏长度。定义

$$
M_{ij}=J(e_i+\delta_j(a_s))-J(e_i+\delta_j(a_t)).
$$

双向少拿的总量等于 $M_{tt}-M_{ss}$。先换误差或先换响应，两条路径取平均，分别为

$$
D_e=\tfrac12[(M_{ts}-M_{ss})+(M_{tt}-M_{st})],\qquad
D_\delta=\tfrac12[(M_{st}-M_{ss})+(M_{tt}-M_{ts})].
$$

两例的有符号分账分别为 (6,0) 和 (0,6)。混合项需要相同物理动作、坐标与掩码，对每对每窗最多再算四个轨迹距离，无须重搜菜单。它回答两个既定赢家换了背景后相差多少，路径平均仍属约定，分项可为负，零也不证明响应相同。若真要把机制写进论文，值得另议这类直接对照。本次稿选择条件描述已有足够价值，不以此为前置，不假定获准或可由 v2 汇总复原。[C1407] 83–97，[C1408] 24–26，[C1409] 49–72

## 四　旧格能从校准位移得到什么

### 4.1　严谨的界比所谓中心值更有用

推导要求原生与校准共用同一菜单，包括不动。每个动作都平移 $C-P$，不换首选定义、有效帧、坐标或动作身份。令 $B=J(P)-J(C)$，$\rho$ 为该窗平移向量在 30 帧上的平均长度。两组最小误差相差至多 $\rho$，故 $|H_C-(H-B)|\le\rho$。逐窗有 $X^+\le H_C\le J(C)$，按原共同支持取均值，得到下面的上下界。[C10] 193–198，[C913] 213–217，[C1407] 107–114

$$
L=\max\{E X^+,E H-E B-E\rho\},\qquad
U=\min\{E J(C),E H-E B+E\rho\},\qquad L\le E H_C\le U .
$$

若缺某一项，就只用有依据的项。对 $W1>0$，$W1/U\le W1/EH_C\le W1/L$。负分子时方向反转，零分母不定义。这里均为固定样本上的确定性界。**$W1/(EH-EB)$ 不提供中心估计。** 合成例中原生位置 3、校准位置 2，目标为 0，固定选择原生位置 1.8 的动作，另一动作从 +1.5 改成 −1.5。H、B、位移和 W1 都相同，所谓中心值为 240%，真实比却分别为 80% 和 100%。即使知道平均位移也未必恢复点值。[C1408] 34–36，[C10] 193–198，[C31] 44–46、55

|已读格，mm|H 均值|B 均值|W1|不靠位移的比值界，向外显示|要进一步降低右端，平均位移须小于约|
|---|---:|---:|---:|---|---:|
|AutoBot WOMD|75.106|6.536|16.615|4.46% 至 47.48%|33.576|
|Wayformer WOMD|44.172|2.088|2.033|0.75% 至 28.62%|34.982|
|AutoBot nuPlan 留出|64.377|14.264|6.324|至多 29.81%|28.898|

显示前用未舍入量。右端用 $E X^+=(E|X|+W1)/2$。末列为 $EH-EB-EX^+$，只针对本节的界。WOMD 左端由本格定义 $EJ(C)=100\Delta_W-EB$ 得出。nuPlan 留出不拿开发参照反推留出误差。以上按已发布共同总体和原权重推算，未逐键查看。AutoBot nuPlan 三颗各 4817 窗均有供体，以已给出的真实减供体的差和供体比还原 H。WOMD 用全评估场景，沿原有可用性和三颗合并条件。不要改用可换子集上的条件均值。[C732] 389，[C43][C199][C407][C12][C14][C1318][C1405]，[C753] 82–121，[C754] 20–34，[C1407] 39–82、115–132，[C1408] 13–23、38–43

### 4.2　一个旧格可能直接回答的跨模型问题

把两个 WOMD 旧格的实际折外校准位移均值写作 $\bar\rho_A,\bar\rho_W$。若 AutoBot 的比值下界高于 Wayformer 的上界，就能给这批拟合定序。只用位移给出的两端，设 $r=W1_W/W1_A$，充分条件是

$$
\bar\rho_W+r\bar\rho_A < (EH_W-EB_W)-r(EH_A-EB_A).
$$

$r$ 约 0.122342，右端约 33.696 mm。举例，若两个平均位移均不超过 25 mm，AutoBot 的比例至少 17.75%，Wayformer 至多 11.90%。若两者都不超过 30 mm，仍能定序但间距很小。**真实位移未见获准汇总。** 这是核实既有汇总时值得先查的两个数，未满足该条件也不能推出相反次序。跨格菜单、拟合和校准差异仍在，不能把定序解释为架构因果效应或总体显著性。[C1408] 15、18、38–40

nuPlan 的固定 C-med 可按实际速度层、P10 缺层时的 P3 回退和三级权重汇集。WOMD 需当时每颗、每个外折评估所用的 C-eval 位移及对应支持。训练偏差表、校准改善额或 W3 均不能代替。已有汇总取不到就保留宽界，不为这两个数重开旧数据。[C10] 29–41、135–136，[C732] 333–338，[C1417] 204–217、303–314

## 五　五模型八格如何安排

按科学用途排序。编码和许可逐格独立，开发集、留出集分列。下表描述本次核见的证据和建议，不签发任务。[C1307] 15–19，[C1404] 9–24

|评估格|建议与论文作用|证据|
|---|---|---|
|Wayformer · nuPlan|本次两项都提前定稿。保住共同出手原增补和原有配对区间。用新稿的同门分解检验差额在哪里，用 CL240 口径检验条件保留。原开发表与留出分开。|[C1400] 15–39，[C1409] 9–33、49–86|
|NDPNet · WOMD|在正式首读签定前，优先核实同折校准菜单、实际 S/N6 门、折内动作身份。原生误差方向需当次算或有足够的受保护信息。正控与首读分开。|[C1413] 220–236、330–338，[C1404] 24|
|MTR · WOMD|在原拟合物尚在时核对校准动作和赢家，再按物理行对齐方向。当前程序压缩时不再保留各颗菜单和拟合物。不能预设汇总阶段可复原。|[C1418] 92–108，[C1420] 44–48，[C1404] 21|
|MTR · nuPlan|模型方案已有签署。留出按自身查询身份、模态定义和正式账单列两项。开发阶段核对或证书不能替代正式照搬结果。|[C47] 122–124、152–156，[C180] 1–18，[C1404] 22、32|
|DenseTNT · WOMD|原在途程序不动。先看获准 W4、W2、W1 和正控例外。另取四组须满足原条件。已有代码中 C_eval 是相对原生的改善，不能把它当位移或反推出余弦。若缺两项，明列缺失。|[C1402] 7–18，[C1417] 196–216、303–314，[C1404] 23|
|AutoBot · WOMD|保留原生供体与照搬对照，优先核已有同折位移汇总能否给出第四节定序，不能靠原生上界给校准策略报点比例。|[C43][C754] 20–27，[C732] 320–322、337–338|
|Wayformer · WOMD|与上一行成对。原六向照搬低于 AutoBot 的观察成立，保留量差的来源仍未定。无已准误差方向就不由 nuPlan 代填。|[C199][C407][C754] 27–34|
|AutoBot · nuPlan|开发 PT-4 用作探索参照。留出用实际无空池的旧汇总和已有上界，校准位移需实际回退权重。两者不拼格，不重读。|[C1408] 2–13、21–23，[C1404] 18、30，[C10] 29–41|

**建议稿中的主句。** 在已有 AutoBot 和 Wayformer 的 WOMD 结果中，用别的场景提供误差方向、再在原生菜单里择优，平均保留比约为 0.79 和 0.73。把另一训练实例选出的事后赢家直接照搬，平均保留比约为 0.41 和 0.11。同从校准出发，S 相对 N6 的配对改善约为 1.21 和 1.45 mm。前一格原带含零，后一格在零上，两者上端都低于各格参照。AutoBot nuPlan 留出差约 3.79 mm，两条带都包含参照。限定于已测系统、各自支持和原带。尚不能把这一金额模式外推至五模型。新格 W2 若达到或超过本格参照，逐格区分点值和整带，按原判读收窄跨格概括，不得用事后比例替代实测策略差额。[C734] 27–38，[C754] 20–34，[C1399] 102

**关于区间。** 赞成保留同起点分母、比值和分档估计的两种描述带，原目标 T 的带不动。分母可能退化，稀档按登记留缺，不合并档或事后改界。正文按 W4、W2、W1 报实际对照，并给 H、同起点比及主要拆分，其余分层表可入附录。名义 98.75% 逐项描述不构成同时覆盖或跨模型显著性。[C1334] 44–57，[C1409] 76–80

## 六　复核边界

本机复算使用已收正式汇总及旧表、登记文字、评分代码和行政回执。未接站，未打开逐窗、真值、保管私件或封存意见，未改任何实验、登记或其他组文件。两组菜单、两种响应、伪目标和位移例均为合成。当前代码路径与拟议统计有别，尚未核见新增两项的真实结果。独立稿 v1 的第 86 行将其作用域限于 Wayformer nuPlan。[C1409] 84–86

从 T5 根目录运行下行即复算。Python 3.9.13 标准库，输入校验失败即止。用户指定 CL240 文字报告的目录名含核查工具保护词，未复制该报告，摘要在脚本第 7 行固定，核对的是原文第 95–99、250–283 行。文末核验不把它列作直接绑定项。见[脚本](study.py)和[复算输出](STUDY.txt)。[C1407] 1–38，[C1408] 1–43

~~~powershell
python -IB -X utf8 cl_mainline_calibrated_menu_20261222/study.py
~~~

```claims
C10 | sha | T5\cl965_heldout7b_apply_entry\exec\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C12 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\coverage.json | 567f97c7d5684a67641f10dd1e33fef2710260a2bd44f4cd1f9debf60c651b3e
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C43 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C47 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C180 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C199 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C407 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10417_<host>\stdout.txt | 9802d2d8fe583ad752cebc304d15bf998375a071a3c75ff0d18a3b719360883b
C732 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C734 | sha | T5\cl_mainline_five_models_20261222\COMPARE.txt | 53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc
C753 | sha | T5\cl_mainline_difficulty_20261222\comparisons.py | f9e86cdf7799c50aeb8fd79e69bc47b09f9a2618b68674c67e2f00a4aa5f41fc
C754 | sha | T5\cl_mainline_difficulty_20261222\COMPARISONS.txt | 9227ea786e783b0a98e618120ecd7cdfe375b39c17c0da194ce7ef054db5c28c
C804 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C913 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\actions.py | 84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2
C1307 | sha | T5\cl_mainline_operations_20261222\PRIORITY_5_AND_WF7B_20261222_r3.md | 8771d27c2b6a4136fd1c08277f2f58f2e1cd2128b71b690fbe4e849ace2e60e9
C1318 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\a.json | 6e254bba1038fe102a0dced7413b5201bba6494e4835784433d96240ebb1df24
C1334 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C1399 | sha | T5\cl_mainline_retention_20261222\RETENTION_20261222.md | 9345c0715d8cfccc1a1e0ce7081080fd6846085a62dcc4dfe94f89f389199bf9
C1400 | sha | T5\cl_mainline_operations_20261222\WF7B_SUPPLEMENT_V2_RECEIPT_20261222.md | d8140884a7ce1b05b24b80b3c4166e0d6127b6ed9a74f32b33bd7cd42f47720d
C1402 | sha | T5\cl_mainline_operations_20261222\DENSE_SUPPLEMENT_SCOPE_20261222_r3.md | 56752c07dbf8e4dffceaf275bed3b4d1428b16cd07aba2c15033c64820250b0b
C1404 | sha | T5\cl_mainline_operations_20261222\EIGHT_READINGS_20261222_r5.md | 294ac92c45d529e4a786dfa5ed0f4eeb14072fa0d6888887e0f1f9098a2af8aa
C1405 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o11_totals.json | 966fce49e5e4f708e49a5c6441ff85062c1d24d4253a3973084b5117cca77e91
C1406 | sha | T5\cl_mainline_operations_20261222\WF142_SOFTWARE_RECEIPT_20261222.md | 35895f60eeb60f684263b9324eb6f5f17a66e39900eaa9226e2a010624c41123
C1407 | sha | T5\cl_mainline_calibrated_menu_20261222\study.py | d26cfeb1ce36264e5c393f48dc74713891fa3eb40148eb1e072fc4e48e5abca6
C1408 | sha | T5\cl_mainline_calibrated_menu_20261222\STUDY.txt | 31b06bf63b6c4498142f6dcacaa9e13cd1e8311878d378aacb6784076b939c25
C1409 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C1413 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 1a9be9f7bae5addb99ca37fe9ed6a2d0048704c01a48b14bfac489f73344c598
C1417 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
C1418 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
C1420 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\three_r3.py | 2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38
```
x_10.0.0.9/stdout.txt
