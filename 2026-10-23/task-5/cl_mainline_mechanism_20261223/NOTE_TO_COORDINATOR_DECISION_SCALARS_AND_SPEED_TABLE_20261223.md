# 给统筹：MTR、NDPNet 的 WOMD 首读多留三个逐窗决策量，读后加一张按速度分档的表

Tier 1 - 若有错，读后按预测残差强弱分组的表做不出来，补它可能要再接一次标签；首读之前都能改正 [N01]。
Action: none

写于 2026-12-23 18:47，主线总表（二）（Claude 对话）。收件：统筹。第二、三节都是我的补充建议，负责人确认后才转给执行方；主机、路径、账户照现有保管安排由您写，我只写科学内容 [N02]。

## 一　来由

- 12 月 23 日面谈后，负责人转述施教授的意见：几个模型上的结果参差不齐，原因可能在数据集，现有开源数据里激烈的场景不多。原话在 [C01]。
- 负责人同时说，本课题继续做，要深挖，特别是机制的分析和概括。原话在 [C02]。
- 要回答这两条，读后需要两种分组：按场景动态分，按预测残差强弱分。前一种的分组变量是无标签输入，随时能算；后一种的分组变量现在不落盘，见第二节 [N02]。

## 二　首读时多留三个逐窗的决策量

**现状。** MTR 首读程序每颗的统计记录存逐窗各臂的总收益和 S 的选择 [C03][C04]，补充件六之后另存各臂的出手标志 [C05]。这两份记录里没有预测残差的大小，也没有 N6 的决策分数；投影、剖面、终点误差几份记录我没有逐个读，以执行方的对照表为准 [N03]。总表（五）第 8 节当时已写明，这类量拟合结束时只在内存里 [C06]。NDPNet 一侧的首读程序我没有读，现在存没存，请科研（11）在步骤 1 报 [N03]。

**要留的。** 每颗、每个最终窗，写进该颗的私有记录 [N02]：

1. N6 评分时用的决策分数，即预测残差在所在速度层主轴上的带符号投影，取过门槛之前的值；合同对它的定义在 [C07]。
2. 预测残差的逐帧平均范数，单位 mm [N02]。
3. S 所选替换相对原生输出的位移的逐帧平均范数，单位 mm；弃权或不可换的窗记缺。S 的选法在 [C08]。

**要成立的。**

|要成立的|护住什么|该拒的例子|
|---|---|---|
|三个量取自评分时的决策记录，不由收益反推 [N02]|记的是真实决策|自造数据里把分数换成由收益算出的值，验收不过|
|写这三列失败，不影响主件和其他补充件，也不要求再读一次 [N02]|真值只读一次|写入时人为报错，主表照常收下|
|三列只进每颗的私有记录，不进合并件，不导出 [N02]|现有保管边界|合并件里出现这三列，验收不过|
|登记读数、分母、随机流、重抽样都不变 [N02]|已签的两份登记页|加列前后主表任一数不同，验收不过|

**为什么现在提。** 这三个量由折内拟合产生。读后能否不接标签重建，取决于各折的岭回归系数和 F0 特征有没有存，我没有查；没存就得再接一次标签 [N03]。两份首读若在补上之前就具备条件，等不等由负责人定 [N02]。

## 三　读后加一张按速度分档的表

- 五个 WOMD 格各一张：按锚点自车速度分三档，报 W4、W2 的点值、窗数和出手率，三颗分开 [N02]。档界沿用 nuPlan 留出登记的三档 [C09]，不调 [N02]。
- MTR、NDPNet 另按第二节决策分数的绝对值分三档，报同样的量；切点取每颗在 N6 可出手窗上的三分位，在看任何分档数值之前定 [N02]。
- 只用已存的逐窗收益和无标签输入，不接标签，不前向；小格抑制照各格现有规则 [N02]。
- 属描述，不改登记读法 [N02]。DenseTNT 的照原受限账户保管，数值只交主线总表 [N02]。
- 不急，排在两份首读和 S6 整行摘录之后 [N02]。

## 四　我没有核的

- NDPNet 首读程序现在逐窗存什么 [N03]。
- WOMD 各模型的记录里锚点速度是否已存；没存就从输入重算，属执行方步骤 1 [N03]。
- AutoBot、Wayformer、DenseTNT 三格的决策分数读后能否补，我没有查；这三格先只做第三节第一条 [N03]。

```claims
C01 | line | T5\cl_mainline_mechanism_20261223\OWNER_PROF_MEETING_20261223.txt | 4 | contains "也有可能是数据集本身造成的"
C02 | line | T5\cl_mainline_mechanism_20261223\OWNER_PROF_MEETING_20261223.txt | 6 | contains "特别是在机制的分析和概括上面"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r10.py | 189 | contains "t=z.fit.totals"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r10.py | 192 | contains "S_choice=z.fit.s_choice"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r10.py | 200 | contains "acted=z.fit.acted"
C06 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 149 | contains "拟合结束时这些量还在内存里，现有交付不保存它们"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 45 | contains "gate abs(inner)>tau"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 46 | contains "S scores real replacements using pseudo-target"
C09 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 232 | contains "静止 v₀ < 0.5，低速 0.5 ≤ v₀ < 5"
N01 | nocode | 分级说明
N02 | nocode | 主线总表对要留的量、约束和次序的说明
N03 | nocode | 未核或推断，原因写在句内
```
