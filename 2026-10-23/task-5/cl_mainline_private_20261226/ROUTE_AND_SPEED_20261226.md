# 总表（六）第六版补页 · 主对照、低速分层与后续路线

Tier 1 - 若把分层点差写成机制或把待办写成已获准，论文含义会变。以原结果、设计定稿及当次批示核回。〔[C01][C03][C04][C09]〕
Action: none

仅限本机原账户。与[总表第六版](../cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md)合读。第六版表内读数、原登记终点及对应回执保留。下文第一节应与主表的 S−CG 同页阅读。〔[C01] 8–18、72–124、270–282，[C03] 50–56〕

## 一　同样是低速层贡献了正差，两格的实际收益不同

**AutoBot 中，S 相对 CG 少亏。NDPNet 中，S 相对校准有正改善。** 两者在最低三个历史速度层中，S−CG 的三个原逐层区间都高于零。但 AutoBot 在最低层连 S 相对校准的原区间也低于零。比较对象若只列 CG，就容易把少亏读成换人获得了净改善。NDPNet 的三个低速层中，S 相对校准的原区间均高于零。分层是读后核对，原区间逐层给出，不保证六层同时覆盖。〔[C13] 119–149，[C14] 16–24、36–44〕

以下各项为对全部 5,858 窗均值的贡献，单位 mm。依据原表层内已显示均值乘该层窗数，再除以全部窗数并求和。余七层另拆两段，目的是核清正负抵消，分界选在看到各层符号之后。〔[C13] 99–149，[C14][C15]〕

|系统|速度层|窗数|CG 对校准|S 对校准|S−CG|S−N6|
|---|---|---:|---:|---:|---:|---:|
|AutoBot|v0–v2|1,626|−2.611|−0.309|+2.302|−0.288|
|AutoBot|v3–v6|2,319|+8.341|+5.913|−2.428|+0.369|
|AutoBot|v7–v9|1,913|+8.575|+11.011|+2.435|+1.127|
|NDPNet|v0–v2|1,492|+0.002|+0.283|+0.281|+0.279|
|NDPNet|v3–v6|2,260|+0.170|+0.185|+0.015|+0.125|
|NDPNet|v7–v9|2,106|+0.134|+0.129|−0.005|+0.099|

**最容易写错的是“优势只在低速”。** AutoBot 余七层的总点差约为 +0.007 mm，原因是中间四层与最高三层各约 2.43 mm、符号相反。原 v6 的 S−CG 带全负，v8 的带全正。NDPNet 的余七层则每层原带都跨零。两格没有相同的绝对速度切点。现有证据既不能推出低速时 CG 过冲，也不能推出其他速度没有策略差异。〔[C13] 99–149，[C14] 16–24、36–44〕

**对论文真正有用的比较。** 若问低三层内的平均差是否大于其余七层，要用各组自己的分母。按原表舍入数算，这个组间点差在 AutoBot 约为 +8.283 mm，在 NDPNet 约为 +1.089 mm。两项都没有直接的配对带。若以后按已批准范围取得同抽号的两组结果，可逐抽计算组间差。此前不写成已证实的速度交互，不用两个边际带拼区间，也不把事后分组变成新终点。该比较没有追加到任何读取。〔[C13] 103–149，[C14] 16–21、36–41，[C03] 52–56〕

**正文建议。** On WOMD, the lowest three speed strata accounted for most of the net difference between replacement and gated direct correction in AutoBot and NDPNet. In these strata, AutoBot lost less under replacement than under direct correction, whereas NDPNet improved over calibration. In AutoBot, differences of opposite signs largely cancelled across the remaining strata. The grouping was exploratory. 〔[C13][C14]〕

## 二　既定方向与路线如何承接

[第五版](../cl_mainline_board6_20261225/MAINLINE_BOARD_6_20261226_r5.md)第 8、9 节继续作为已定事项、写作安排、待核问题及历史判断的索引。以下列明后续改变的部分。旧时点的进度、权限、假设和转交状态各按其原日期理解。第 9.4 节保留原索引，未读取封存预测、未将旧预测重写或重新计分。〔[C02] 321–365、377–405，[C03] 50–53，[C01] 335–387〕

|问题|现在沿用的判断或发生的变化|下一项能改变论文表述的证据|
|---|---|---|
|审计一，事后空间|保留几何零模型、供体和跨颗照搬。先知赢家与决策时能执行的收益分列。不能由保留率低直接断言谁的对象贡献更不稳定。|固定最大位移首步，再比较剩下六席的贪心分散与随机期望。配对差可检验分散是否有额外价值。〔[C01] 185–269，[C12] 35–39〕|
|审计二，直接修正|固定先验设计去掉菜单约束给出整段修正，CG 保留理论主位。各臂自行选参，候选查询开销分列。撤下没有参照标准的“更强选择器”。|同时带回答固定族的最好者。按训练侧内折效用选臂单列，既有其他外折选臂不与它合并。〔[C02] 321–332，[C01] 72–132，[C04] 70–75〕|
|审计三，实际增量|保留登记 W2 对 N6。S−CG 按实际出手分三段，和修正后再叠加原选分开。N6 起点是连续修正，没有替换序号。|看同窗净差、补位贡献、CG 起点原选叠加、CG 与校准菜单上界的配对带。低速处需同看校准。〔[C04] 40–64、118–141，[C12] 41–69〕|
|MTR WOMD|本次首读批示及配套十三句见[记录](../cl_mainline_owner_mtr_womd_20261226/OWNER_RULING_MTR_WOMD_20261226_1421.md)。行政复核记于 14:29，证明接办及字节相符，不能当启动、验收或模型结果。|06 单独先起，后两颗依原可用性与验收条件。判断正控时保留同账本预看限制。首读后若作第五格另定，不能称独立场景样本。〔[C08][C09][C18][C03] 17–34，[C04] 146–158〕|
|另外四个 WOMD 格|AutoBot、Wayformer、NDPNet、DenseTNT 的机制读取排在 MTR 首读后。四格同版，已定科学范围，未由本次批示批准重读。DenseTNT 的比较须保留正控例外和权限边界。|先核各格实际输入、逐颗读取用途和首读保留字段。当前第一步材料还不能证明所有拟合矩阵的真实列数。〔[C04] 144–169，[C11] 24–85，[C01] 354–375〕|
|nuPlan 三格|AutoBot 留出按已交原件。Wayformer 与 MTR 的评分准备分别按本格签过的原件，新增起点照实际连续修正理解。MTR WOMD 的授权不能跨用。|Wayformer 的评分实装和 MTR nuPlan 各次权限分别核。共同窗、分母、供体及次要结果都区分已设计、已保存和已交付。〔[C01] 325–334、354–375，[C10] 9–13、29，[C12] 65–69〕|

**其他待核项。** AutoBot 的程序身份已有单件勘正，不扩为全树一致。Wayformer 的 19、21 是历史有效帧数，不能据此确认速度十层。115 窗的对象集合与名册划分需要分开理解，现未因这个问题重开身份清单。其余尚未解决的原件索引沿用第五版第 9.6 节。〔[C02] 391–401，[C13] 221–225，[C10] 15–21，[C11] 62–85〕

## 三　科学设计第五版及两张不同的补页

1. **[设计补充 01](../cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md)** 现与第五版合读，更新总表第六版中“没有请求增加分档”的时点说明。核同一份门位下的全窗增量，分数等于门时关闭，负无穷门允许有限分数，非有限分数不通过。闭合无法反推增益恰为零的出手位，缺原位时继续披露。〔[C04][C05] 7–24，[C06] 7、12，[C16]〕
2. **保留最短距离描述。** 双开和可替换总体各报第 10、25、50、75、90 百分位。条件一是 q_min 大于 2e，条件二是 q 减 q_min 大于 2e，另报两者同时成立。三行重叠，不能相加。第一条管所有合法替换，若连不动一起比较，尚须整段修正优于不动。第二条只保证有比当前赢家更好的替换。两条都看过真实误差，不能用作在线决策。〔[C01] 291–324，[C05] 26–37〕
3. **[验收计划补页 01](../cl1329_keyan11/b2_1226/pc_handover_1226_01/ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.md)** 处理原选叠加跨过目标、重抽可换分母改变、落盘前独立确定选臂参照。它与科学设计补充的用途不同。四项问题和五行机制表未改。手例不能当作真实程序验收。〔[C07] 6–45，[C05] 39–41，[C04] 118–123〕

### 复算与范围

[复算代码](speed_groups_20261226.py)按乙部已交的层均值、各层窗数计算，[原始输出](records/SPEED_GROUPS_20261226.txt)保留三位显示值带来的舍入误差。使用原表的 S−CG 差列，故与两栏各自舍入后再相减可能略有出入。本页没有读取逐窗件、保护原件、真值或封存预测，没有给任何格新增分析权限。〔[C13][C14][C15][C16][C17]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 设计补充 01 与本版合读，不替换第五版。[C04][C05]

```claims
C01 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C02 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506
C03 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_MTR_PRE06_AND_CODEX_R6_20261226.md | c2549bd22a469633a375f16593da4d5b3e997b8a8452605b495f39d940351832
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C06 | sha | T5\cl_mainline_owner_20261226\OWNER_MTR_FIRST_READ_ACL_SUPP01_1409_20261226.txt | b9e036f68490847dccb944703c778384d41c73cb99bc9e17554967692f66984f
C07 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.md | 1beedaa50bf252fb867d9684e05f31dcbfd88ff22e025abfc08b31c6ba28fad1
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_1421_01.txt | 7d30d7fc0f01456a64457a4e79512c487c0cb519875dfaa5be6f59acbf60dc5f
C09 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\COORDINATOR_UPDATE_20261226_r3.md | 56164e499ec9390d85a9f1df90bef5f8181fd9b03bab355f40ca04bc9f8e9a27
C11 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C12 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\B3_CROSSWALK_20261226.md | e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0
C13 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C14 | sha | T5\cl_mainline_private_20261226\records\SPEED_GROUPS_20261226.txt | dd9c2164c48cc68f37354d309540d0de1e7d56602b435669e5cb2b168559346f
C15 | sha | T5\cl_mainline_private_20261226\speed_groups_20261226.py | f3558aa168d737c631fa37094756523df985ca6f3207360906d5b0da291b3fc3
C16 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN_2.txt | d04330adc90bca880e7f54945aaa8142c96f31fb3eb85e2264aced729531291b
C17 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_JUDGEMENT_MTR_PRE06_AND_CODEX_R6_20261226_2.txt | 5f25adbd42b41e54977a76307cdfdd86ee6496abbdc245229a33e198d213f1c0
C18 | sha | T5\cl_mainline_owner_mtr_womd_20261226\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt | c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a
```
