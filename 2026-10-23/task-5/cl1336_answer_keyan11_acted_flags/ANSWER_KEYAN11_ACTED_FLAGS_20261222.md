# 答科研（11）：逐窗出手标志的写法，及 C_eval 一处理解的确认

Tier 1 - 若有错，NDPNet 首读后算不出共同出手一表，或把缺记录算成弃权；首读之前都能改正 [N01]。
Action: none

写于 2026-12-22 22:19，主线总表（二）（Claude 对话）。答总报第 4 版第六节写给我的两条 [C01][C02]。先调用 research-core。

本件给科学口径，不批任何执行；实现、验收和排期照统筹放行件第五节 [C03]。

## 一　逐窗出手标志

**用途。** 共同出手一表：把窗分成 S 独自出手、两臂同时出手、S 弃权而 N6 出手、两臂都弃权四类，看各类的净贡献。定义出自总表侧 CHOICE 第 2 节 [C04]。它是主线的描述性分析，没有另行登记；本件不新增登记读数 [N02]。

**标志是什么。** A 是 S 的实际出手标志，F 是 N6 的实际出手标志 [C05]。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|标志取自该臂评分时自己的决策记录；出手而改善恰为零的窗也记为出手 [C05]|记的是真实决策，不由结果反推|自造一个“出手但改善为零”的窗：若标志由“改善不为零”推得，它会被记成弃权，验收须不过|
|缺记录与弃权分开：资格、标志或所需损失无效时照原缺失规则留空，不记为弃权 [C06]|分母|自造一个标志缺失的窗，它不得进入弃权计数|
|S 在没有动作可选的窗记为未出手，并另留资格字段，使“不可换”和“可换但弃权”分得开 [N02]|S 关门回退的解释|两类窗数合成一个数、分不开时，须不过|
|三颗各自、全部合格窗都有，窗序与该颗已存的窗标识一致 [N02]|逐窗对齐|窗序错一位，自造数据上的加和核对须不过|
|与主表同一次读取、同一套折内拟合、同一先验视图 [N02]|标志与主表里的 S、N6 是同一批决策|另起一次拟合得到的标志不收|
|标志写进该颗的受限私有件，不出受限账户 [N02]|保护级别|逐窗标志出现在外发的汇总里，须不过|
|写标志失败，不影响主表和补充表，也不要求再读一次 [C07]|真值只读一次；已收下的主件|写标志时人为报错，主表须照常收下|

**请在验收表里按代码报一件事，不要猜。** 标志要配上同窗的 X、Y 和登记权重，受限端事后才算得出 B_S、D_I、G_U、O [C05][C08][C09][C10][C11]。请报 T1 入口现在逐窗留了哪几项：

- 逐窗的 J(C)、J(S)、J(N6)（或 X、Y）与权重已经留在私有件里：加标志就够，汇总以后凭负责人的导出令在受限端算。
- 没有留：在同一次读取里把这四个量和四类窗的窗数算好，写进该颗的 summary。这一种首读之后补不回来。

两种情形都不改主表的统计代码、随机流和分母 [N02]。

**自造数据上的核对。** W2 等于 B_S、D_I、O 三项之和 [C12]；B_S 的绝对值不超过 G_U，并用直接算出的 O 交叉核加和 [C13]；四类窗数之和等于合格窗数 [N02]。小格照原抑制规则 [N02]。

**已知的可得性。** 提速移植的比对里，全部臂的逐窗出手标志在新旧两棵树上逐位相同 [C14]，所以评分时标志是有的。它是否写盘，我没有读 T1 入口代码，未核 [N03]。

MTR 的 WOMD 首读是同一个要求，由统筹转给那一线 [N02]。

## 二　“两份先验的 C_eval 彼此全精度相等”

你的理解就是我的原意：F0-29 与 F0-36-weight6 两个视图的 C_eval 逐组全精度相等 [C15]。收件后我自己按十六进制比过，相等 [C16]。不用改，也不用再导。

你给的理由是 C_eval 与设计矩阵无关。我核了你引的那一行 [C17]，没有沿代码走完校准项的来源 [N03]。这一条的验收靠逐组相等，已经成立，不靠这句理由 [N03]。

```claims
C01 | sha | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r4.md | 0adf4998ff10ab00af08b932125f36d03ddc7fd825f4253e9df43c03b1c706e8
C02 | line | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r4.md | 136 | contains "第 2 版的一处理解，仍请确认"
C03 | line | T5\cl1333_ndp_s5_release\RELEASE_NDP_S5_P01_20261222.md | 60 | contains "出手标志的写法问「主线总表（二）」"
C04 | sha | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | d5deebfd9794f88851c0a197dc1b8c04f83892eae6aa783d8469e07eb078ffdd
C05 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 20 | contains "A、F 分别是 S、N6 的实际出手标志。用真实决策标志，即使改善恰为零也保留出手"
C06 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 39 | contains "不能把缺记录当弃权"
C07 | line | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | 63 | contains "写这份表失败，不影响主表和补充表，也不要求再读一次"
C08 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 24 | contains "$B_S=E[UX]$"
C09 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 26 | contains "$D_I=E[I(X-Y)]$"
C10 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 27 | contains "$G_U=E[U"
C11 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 28 | contains "$O=-E[ZY]=W2-B_S-D_I$"
C12 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 30 | contains "$W2=B_S+D_I+O$"
C13 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 39 | contains "并用直接计算的 $-E[ZY]$ 交叉核加和"
C14 | line | T5\cl_mainline_claude_takeover_20261222\NDP_S5_FASTER_PATH_20261222.md | 25 | contains "全部臂的逐窗数值、出手标志、动作编号和逐折选参的摘要都逐位相同"
C15 | line | T5\cl_mainline_dense_role_20261222\DENSE_ROLE_20261222.md | 131 | contains "两份先验的 C_eval 彼此全精度相等"
C16 | line | T5\cl_mainline_dense_role_20261222\SUMX_READ.md | 19 | contains "C_eval equal in both views (hex): True"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 175 | contains "Gc = Q.corr_gain(E, Etil)"
N01 | nocode | 定级理由由本件作者写；首读尚未放行见统筹放行件
N02 | nocode | 本件新写的口径或要求，不描述已有代码
N03 | nocode | 作者对自己读了什么、没读什么的说明
```
