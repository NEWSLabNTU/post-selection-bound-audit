# 设计页：NDPNet 与 DenseTNT 的 WOMD 分析合同 r3（冻结前）

Tier 1 - 判错的代价：冻结一份合同，其中两种结果落到同一句论文句、或某个通过条件挡不住管线接错；恢复途径：本页只是文字，冻结之前可以改 [N01]。
Action: none

写于 2026-12-12 23:04，会话「科研（8）」（统筹）。负责人要求先补这一页，再送跨族终审 [C01]。本页说的是合同新稿与 R1 规格新稿 [C02][C03]。本页不批准冻结、读取或任何运行 [N01]。

## 1 它支撑哪句论文句

对两个新架构（NDPNet、DenseTNT），在 WOMD 评估集上重做同一组读数：主终点 W4（N6 减 C-eval），关键次要终点 W2（S 减 N6）[C04][C05][C06][C07]。论文想写的是：前面模型上看到的“残差方向修正有没有超过校准的实际收益、真实菜单的选择比解析修正多不多”，换了架构是否还是同样的读法 [N01]。合同自己规定，句子必须写明模型、通过的种子数、总体、菜单、分数视图、决策时信息与前向成本、分辨率 [C08]。

## 2 这个设计分得开和分不开的解释

| 解释 | 分得开吗 | 靠什么 |
|---|---|---|
| W4 为正只是校准带来的 | 分得开 | W4 的对照就是 C-eval，两臂同一校准、同一支撑 [C04] |
| W4 为正来自在评估集上调参 | 分得开 | 嵌套折：外折和内折都排除在标准化、残差和岭回归之外 [C09] |
| W2 的差来自“菜单执行”还是“先验、步长、门不同” | 分不开 | 合同写明 W2 的符号不能单独归因于执行方式 [C05]；要分开得做后续的 Next-B [N01] |
| 结果是这几颗检查点特有的，重新训练会变 | 分不开 | 带只含场景抽样误差，不含重新训练的差异 [C10][C11] |
| 两个模型结果不一致是架构原因还是训练总体不同 | 分不开 | 合同只允许写“跨模型的说法受限” [C12] |
| 噪声对照里的大收益只是试的次数多 | 部分分得开 | 候选数对齐版与 U32 并列；仅 N1b 达标时登记句自带限定 [C13] |

## 3 正对照与负对照

- **负对照（有）：** 真值残差安慰剂（第 12a 项）、次序对照、CV 基线，以及噪声路径上零幅度的两道闸 [C14][C15]。
- **正对照（没有实测的）：** 合同写明，植入信号的现有程序不能为这两个新模型的 N6 和 S 读取器作证，交回时记为缺 [C16]。这是本设计最弱的一处 [N01]。

## 4 每个通过条件：哪些管线接错也能让它“通过”，谁来挡

| 通过条件 | 接错了也会通过的情形 | 挡它的检查 | 状态 |
|---|---|---|---|
| 可用性门：模型比 CV 好 | CV 算错算差了 | CV 只用允许的历史，在共同最终支撑上配对 [C17] | 靠读取器实现；我没有逐行核 [N01] |
| W4 带下端大于零 | 两臂接反；收益的符号反了；校准用了评估折 | 合同的反例表列了“用评估折校准”和“把弃权的总收益记零” [C18]；臂接反和符号反没有实测的植入信号来挡 [C16] | **缺口** [N01] |
| W2 的状态 | S 在“原输入加替换”上取最大；用 SQLite 的字典序挑第一名 | 合同明文禁止这两种 [C19] | 靠读取器验收 [N01] |
| 第 9 项高支（带下端大于一半） | K14 的常数留在代码里：前缀取少了、角数不对，改变匹配总体 | 新稿 R1-1 要求全程 K31、逐抽核角数、检查与打分用同一批抽次 [C20] | 文字已有；读取器还没改，属下一段 [N01] |
| 第 10 项第 3、4 支 | 赢家键错绑后仍算出比值 | 第 1a 步的完整性停止：任一幅度停止后第 10 项一句不出 [C21] | 文字已有 [N01] |
| 主读数先出 | 主联合暗中依赖噪声产物 | 新稿 T1 与 R1-5 [C22][C23]；读取器候选的联合只开主目录的文件 [C24] | 有验收证据 [N01] |

## 5 分辨率

- 判状态的尺子是 Δ_W：通过种子的 Top-1 ADE 均值的百分之一，固定不随重抽变 [C25]。
- W 的带是边际 95%，不是联合带 [C10]。第 9、10 项用登记的 98.75% [C10]。
- 总体是 5,858 个窗口，再过最终的有效帧过滤；过滤后的数现在不知道 [C26][N01]。

## 6 每个结果区间：论文能写什么，下一步是什么

**可用性门（每个模型分别判）**

| 结果 | 论文能写 | 下一步 |
|---|---|---|
| 三颗都过 | 三颗的合并读数与状态 | 照常进噪声与曲线读取 [N01] |
| 恰好两颗过 | 用这两颗，并在每处写“三颗登记种子中两颗通过” [C27] | 第 9、10 项的读法不适用，只报通过者的数值 [C28] |
| 只有一颗过 | 只报这一颗的数值，W 不判状态 [C29] | 不出合并读数 [N01] |
| 一颗都不过 | 只报门的结果 [C30] | 该模型在 WOMD 上没有读数；后两次读取不做 [N01] |

**W4（主终点）与 W2（关键次要），按甲到戊取第一个满足的状态 [C31]**

| 状态 | W4 能写 | W2 能写 | 下一步 |
|---|---|---|---|
| 甲 | 修正超过校准，且点值达到 Δ_W | S 比 N6 多，达到 Δ_W | 值得做 Next-A、Next-B [N01] |
| 乙 | 有正的收益，但点值没到 Δ_W，带上端不排除达到 | 同左 | 同上，句子写明量级未定 [N01] |
| 丙 | 有正的收益，但带上端也低于 Δ_W：小于实质量级 | 同左 | 记为“有但小” [N01] |
| 丁 | 没有分辨出收益，且上端低于 Δ_W：把好处限在 Δ_W 以下 | 同左；带整个为负时偏向 N6 [C32] | 写成上界，不写“没有信息” [C12] |
| 戊 | 未定，不是等价 [C32] | 同左 | 不下结论；看分辨率是否够 [N01] |

这五个状态对应五句不同的话；甲不等于“下端达到 Δ_W” [C32]。

**第 9 项（搜索，只用 0.1 m，要三颗都过门且六条带齐）**

| 结果 | 论文能写 | 下一步 |
|---|---|---|
| 高支 | 登记的高支句，槽位数换成 K31 的；仅 N1b 达标时带限定句 [C13][C33] | 无 [N01] |
| 低支 | 登记的低支句 [C34] | 无 [N01] |
| 其余，或带不齐 | 只报两种方法的数值 [C35] | 无 [N01] |

**第 10 项（重测）**：第 1 步不过就停下查原因；第 2 支有负上端见证就只出诊断句；第 3、4 支各有一句登记句；完整性停止后一句不出 [C36][C37][C21]。第 5 支及之后我这一轮没有重读 [N01]。

**投影符号（站点 S5、S6）**：按登记的三档写句子，句式已在合同里给出 [C38]。

**两个模型不一致时**：只能写跨模型的说法受限 [C12]。

有没有两种结果落到同一句：我没有找到。乙与丙的句子不同，丁与戊的句子不同 [N01]。

## 7 我事先的估计

依据很弱：我手上没有这两个模型在 WOMD 上任何带标签的数，只有前面模型在 nuPlan 开发集上 W4、W2 为正的登记记录 [C39][C40]。以下每个模型分别适用 [N01]。

| 事件 | 概率 |
|---|---|
| 三颗都过可用性门 | 0.8 [N01] |
| W4 的带下端大于零（甲、乙、丙之一） | 0.5 [N01] |
| W2 的带下端大于零 | 0.3 [N01] |
| 第 9 项落到高支 | 0.05 [N01] |
| 第 9 项落到低支 | 0.5 [N01] |
| 两个模型的 W4 状态相同 | 0.4 [N01] |

结果出来后在 CALIBRATION 里记一行 [N01]。

## 8 成本

每颗、每个模型的前向次数：噪声读法子集与曲线的次数见合同 T2 [C41]。卡时本页不重估 [N01]。真值读取每颗至多三次 [C42]。

## 9 这一页自己的缺口

- 没有实测的正对照（第 3、4 节）。合同把它留作“交回时记为缺、之后按负责人要求补强” [C16]。我的看法：这不挡合同冻结，但要挡在第一次主读取的放行之前，至少让读取器的信号试验覆盖臂接反与符号接反两种 [N01]。这一条请终审评 [N01]。
- 第 10 项第 5 支及之后的读法、投影符号的降档与抑制规则，我这一轮没有重读原文 [N01]。

```claims
C01 | ruling | T5\cl1051_design_contract_r3_and_second_review\USER_INSTRUCTION_20261212_2300_DESIGN_THEN_SECOND_REVIEW.md | 5 | contains "先补设计页，然后再送刚才那个codex会话做一次跨族终审"
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | eb730d048235a8d70b94fcb489f6691a3f8c5e9da47fbd409a3f0c9a4a0ec837
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 88f15a9f42c6806e818d5a8ff77bf346cc3b6f7d6ee65c03bb410089ba161b42
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 56 | contains "Tests realized residual-direction correction beyond calibration"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 57 | contains "Its sign cannot isolate a pure executor effect"
C06 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 429 | contains "主正面终点"
C07 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 430 | contains "关键次要终点"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 125 | contains "decision-time information and forward cost, and endpoint resolution"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 44 | contains "exclude both from standardization, calibration residual construction and ridge fitting"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 60 | contains "not retraining-variance intervals"
C11 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 411 | contains "不含重新训练的差异"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 125 | contains "neither establishes that useful neighbor information cannot exist"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 86 | contains "prevents attributing the contrast to direction count"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 63 | contains "Truth-residual placebo"
C15 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 76 | contains "Existing template cannot certify these new-model N6/S readers"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 59 | contains "CV uses permitted history"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 123 | contains "setting abstention total gain to zero (D10 fails)"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 46 | contains "Never add S0 to the maximization or depend on SQLite lexical collation"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 9 | contains "不能沿用旧常数或只改 reshape"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 73 | contains "An integrity stop at either amplitude suppresses every item 10 sentence"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 101 | contains "it has no noise-product prerequisite, including for the main joint analysis"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 13 | contains "不依赖噪声"
C24 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 111 | contains "R8 joint input paths observed ['NDPNet/main/20261006.access'"
C25 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | contains "按固定参照使用，带不含它的抽样误差"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 25 | contains "Retain 5,858 IDs"
C27 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 390 | contains "只有两颗通过：用这两颗"
C28 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "只报通过的种子的数值"
C29 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 391 | contains "只报这一颗的数值"
C30 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 392 | contains "报三颗的可用性门结果"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 61 | contains "take the first matching state in A–E order"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 61 | contains "E is inconclusive, not equivalence"
C33 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 242 | contains "任一方法三颗种子的带下端均 l > 0.50 即成立"
C34 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 250 | contains "两个方法各自三颗种子的带上端均 u ≤ 0.20"
C35 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 254 | contains "其余只报两种方法的数值"
C36 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 282 | contains "任一颗种子的 S 或 S′ 有定义的上端 u < 0"
C37 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 288 | contains "六条带均 l ≥ 0.80"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 91 | contains "the NDPNet architecture gave mean loss-side sign agreement"
C39 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 429 | contains "N6 是六个一次前向对照里事后最好的一个"
C40 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 430 | contains "乙（CL259）"
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 102 | contains "12,294,492 forwards"
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 104 | contains "At most three reads per seed"
N01 | nocode | 统筹的设计判断、估计、范围与阅读说明
```
