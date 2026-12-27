# 设计页 r2：NDPNet 与 DenseTNT 的 WOMD 分析合同 r3（请负责人批字节之前）

Tier 1 - 判错的代价：冻结一份合同，其中某个通过条件挡不住管线接错，或某个结果区间对应的论文句写错；恢复途径：本页只是文字，冻结之前可以改 [N01]。
Action: none

写于 2026-12-13 00:05，会话「科研（8）」（统筹）。本页替代 2026-12-12 的设计页 [C01]，那一页的字节不动 [N01]。本页说的是合同最终候选与 R1 规格最终候选 [C02][C03]。本页不批准冻结、读取或任何运行 [N01]。

相对上一页改了什么 [N01]：
- 绑定的文件换成最终候选 [C02][C03]。
- 第 3、4、9 节关于正对照的话照补充 01 更正 [C04]，并写入负责人 12-12 23:29 的话 [C05] 和合同 K6 的新句 [C06]。
- 第 2、4、6 节照终审意见 B 改 [C07]。我把 B 里引到登记原文的各句对着登记补充说明 04 核过，下面各行带出处；没核的写在第 9 节 [N01]。
- 第 7 节的概率不改。两次之间没有任何带标签的结果出来 [N01]。

## 1 它支撑哪句论文句

对两个新架构（NDPNet、DenseTNT），在 WOMD 评估集上重做同一组读数：主终点 W4（N6 减 C-eval），关键次要终点 W2（S 减 N6）[C08][C09][C10][C11]。论文想写的是：前面模型上的读法，换了架构是否还是同样的读法 [N01]。合同规定句子必须写明模型、通过的种子数、总体、菜单、分数视图、决策时信息与前向成本、分辨率 [C12]。

## 2 这个设计分得开和分不开的解释

| 解释 | 分得开吗 | 靠什么 |
|---|---|---|
| W4 为正只是校准带来的 | 分得开 | 两臂同一校准、同一支撑 [C08] |
| W4 为正来自目标外折泄漏 | 分得开 | 外折和内折都排除在标准化、残差和岭回归之外 [C13] |
| W4 为正来自在评估集内部调参 | 只部分 | 嵌套折防的是目标外折泄漏；调参仍在评估集内部做。这是登记的做法，句子里要写“决策时信息” [C13][C12] |
| W2 的差来自“菜单执行”还是“先验、步长、门不同” | 分不开 | 合同写明 W2 的符号不能单独归因于执行方式 [C09] |
| 结果是这几颗检查点特有的 | 分不开 | 带只含场景抽样误差 [C14][C15] |
| 两个模型不一致是架构原因还是训练总体不同 | 分不开 | 只允许写“跨模型的说法受限” [C16]；档位不同也不说明模型间差异显著 [N01] |
| 噪声对照里的大收益只是试的次数多 | 部分分得开 | 候选数对齐版与 U32 并列；仅 N1b 达标时登记句自带限定 [C17] |

## 3 正对照与负对照

- **负对照（有）：** 真值残差安慰剂、次序对照、CV 基线，噪声路径上零幅度的两道闸 [C18][C19]。
- **正对照：现在是访问条件，不是冻结条件。**
  - 负责人 12-12 23:29：同意挡在主读取前 [C05]。
  - 合同 K6 新句：每个模型第一次主读取放行之前，须有针对该访问阶段批准的正对照；把最终读取器、适配器和配置绑定到逐种故障证据和一次正式规模的替身干跑 [C06]。同一行写明这是访问条件，不是冻结这份文字的条件 [C20]。
  - 已有的：PC 上的合成检查，覆盖对比算式的符号、单窗收益反号、两个视图矩阵互换 [C21][C22][C23]。它们不证明调用端没有传错臂，也不证明主视图能检出正信号 [N01]。
  - 进行中：读取器线的 PC 阶段第一轮停在高幅一例，我已发补充件要求先诊断再换构造 [C24]。服务器上的一遍还没有派 [N01]。
  - 所以：这一页最弱的一处没有消失，只是有了一道挡它的门 [N01]。

## 4 每个通过条件：哪些管线接错也能让它“通过”，谁来挡

| 通过条件 | 接错了也会通过的情形 | 挡它的检查 | 状态 |
|---|---|---|---|
| 可用性门：模型比 CV 好 | 历史合法但时间步、掩码或单位错，把 CV 算差 | 合同只写了 CV 用允许的历史、在共同最终结果上配对 [C25]；要核同一历史和评估掩码生成的参照轨迹与逐窗配对差 [N01] | 靠读取器验收；我没有逐行核 [N01] |
| W4 带下端大于零 | 两臂整体互换；三项收益全反号；某臂错移一行、混用种子或各自独立重抽 | 反例表列了“用评估折校准”“把弃权的总收益记零” [C26]；合同要求各臂共用重抽行、先按场景对种子取均值 [C14]；整臂互换与全反号仍满足 W1 等于 W4 加 W2，只有正对照的故障表能挡 [C06] | **靠第 3 节那道门** [N01] |
| W2 的状态 | S 在“原输入加替换”上取最大；按字典序挑第一名；S 关闭时没有保留 C-eval 的总收益 | 合同明文禁止前两种，并写明弃权返回 C-eval、增量为零 [C27] | 靠读取器验收 [N01] |
| 第 9 项高支 | 把候选数对齐版送进主搜索；删去零贡献窗；前缀取少而漏掉唯一最大值 | R1 要求全程 K31、不沿用旧常数 [C28]；合同写明对齐版只取最终评分窗、主搜索不变 [C29] | 文字已有；读取器属下一段 [N01] |
| 第 10 项第 3、4 支 | 赢家键全对，但错用原 S0 或原 H̄ 算扰动迁移，或两个幅度对调 | 第 1a 步的完整性停止 [C30]；T_B 是两条入向迁移比的算术平均，缺一条记 NA [C31]；逐幅核对属读取器验收 [N01] | 文字已有 [N01] |
| 主读数先出 | 主联合暗中依赖噪声产物 | 合同 T1 [C32]；R1 [C33]；已有的证据只是 NDPNet 合成例的联合只开主产物 [C34]，不证明 DenseTNT 或最终适配器 [N01] | 证据范围有限 [N01] |
| 投影符号档位 | 动作合池与种子等权会落到不同档 | 合同给出的句式按种子平均 [C35]；按颗精确分数判档属读取器验收 [N01] | 文字已有 [N01] |

## 5 分辨率

- 判状态的尺子是 Δ_W：通过种子的 Top-1 ADE 均值的百分之一，固定不随重抽变 [C36][C37]。
- W 的带是边际 95%，不是联合带，不含重新训练的差异 [C14]。第 9、10 项用登记的 98.75% [C14]。
- 总体是 5,858 个窗口，再过最终的有效帧过滤；过滤后的数现在不知道 [C38][N01]。

## 6 每个结果区间：论文能写什么，下一步是什么

**可用性门（每个模型分别判；三颗正常读完之后按通过数）**

| 通过数 | 论文能写 | 后续 |
|---|---|---|
| 3 | 合并读数与状态；第 9、10 项各自判读 [C39] | 另行满足噪声读取与曲线读取的闸才继续 [C40] |
| 2 | 用这两颗，每处写“三颗登记种子中两颗通过” [C39] | 第 9、10 项不适用，只报通过者的数值 [C41] |
| 1 | 只报这一颗的数值；Δ_W 与合并量记 NA，W 不判状态，描述读法也不套用 [C42] | 不出合并读数 [N01] |
| 0 | 报三颗的门结果；第 9、10 项不适用，其余读法 NA [C43] | 该模型没有后两次读取 [C40] |

三颗中两颗过门，与事前的两颗后备是两回事；合同把后备单列 [C40]。

**W4 与 W2：点或带缺失、非有限，先记 NA；否则按甲到戊取第一个满足的 [C36]**

| 状态 | 条件 | W4 能写 | W2 能写 |
|---|---|---|---|
| 甲 | 下端大于零，点值达到 Δ_W | 修正超过校准，点值达到 Δ_W | S 超过 N6，点值达到 Δ_W |
| 乙 | 下端大于零，点值不到，上端达到 | 有正的收益，量级未定 | 同左 |
| 丙 | 下端大于零，上端不到 | 有但小于实质量级 | 同左 |
| 丁 | 下端不大于零，上端不到 | 把好处限在 Δ_W 以下；带整个为负时另写 N6 不如 C-eval | 同左；带整个为负时偏向 N6 [C44] |
| 戊 | 下端不大于零，上端达到 | 未定，不是等价 [C44] | 同左 |

甲不等于“下端达到 Δ_W” [C44]。W2 独立报告，不由 W4 代判 [C09]。

**第 9 项（搜索，只用 0.1 m；三颗都过门且六条带齐全有限才判）[C45]**

| 结果 | 论文能写 |
|---|---|
| 任一方法三颗下端都大于 0.50 | 登记的高支句，槽位数换成 K31 的；仅 N1b 达标时附限定句 [C46][C17] |
| 不是高支，且两方法三颗上端都不超过 0.20 | 登记的低支句 [C47] |
| 其余，或带不齐 | 只报两种方法的数值 [C48] |

**第 10 项（重测；三颗都过门才判；完整性停止后一句不出 [C30][C49]）**

1. 零幅闸成立且三颗各有 R(0.01) 不小于 R(0.1)；否则停下查原因 [C19]。
2. 0.1 m 上任一颗的 S 或 S′ 有定义的上端小于零：只出对应的诊断句，到此为止 [C50]。
3. 六带齐：下端都不小于 0.80 用第 3 支句；否则都不小于 0.50 用第 4 支句；否则每条都含零且上端不超过 0.20 用第 5 支句；其余只报数值 [C51][C52][C53]。

**投影符号（站点 S5、S6）**：按登记的三档写句子 [C35]。

**两个模型不一致时**：只能写跨模型的说法受限 [C16]。

**有没有两种结果落到同一句：有，都是登记里已有的共用句** [N01]：
- 第 9 项里“带不齐”和“有限的中间结果”都只报数值 [C45][C48]。
- 第 10 项里“缺必需的带”和“第 6 支”都只报数值 [C49][C53]。
- W 的丁同时包含“带含零”与“带整个为负”；后一种另加一句，所以分得开 [C44]。
这几处出自已冻结的登记补充说明 04，不是这份合同新造的。合同没有改它们。报告时按原因分别注明，句子不变 [N01]。

## 7 我事先的估计

依据很弱：我手上没有这两个模型在 WOMD 上任何带标签的数，只有前面模型在 nuPlan 开发集上 W4、W2 为正的登记记录 [C54][C55]。与上一页相同，每个模型分别适用 [C01]。

| 事件 | 概率 |
|---|---|
| 三颗都过可用性门 | 0.8 [N01] |
| W4 的带下端大于零 | 0.5 [N01] |
| W2 的带下端大于零 | 0.3 [N01] |
| 第 9 项落到高支 | 0.05 [N01] |
| 第 9 项落到低支 | 0.5 [N01] |
| 两个模型的 W4 状态相同 | 0.4 [N01] |

结果出来后在 CALIBRATION 里记一行 [N01]。

## 8 成本

每颗、每个模型的前向次数见合同 T2 [C56]。真值读取每颗至多三次 [C57]。卡时本页不重估 [N01]。

## 9 这一页自己的缺口

- 正对照还没有做成；它挡在每个模型第一次主读取放行之前，不挡这份文字冻结 [C05][C20]。
- 终审意见 B 里我没有对着登记原文核的：描述项的旁列带规则、投影符号的抑制与小格子规则、12a 与 12b 的读法。这几项本页没有写进结果表 [N01]。
- 第 4 节“靠读取器验收”的各行，读取器候选还没有按 K31 改完，属下一段 [N01]。

## 10 批字节时请负责人单独看的句子

这几句是这份合同自己定的做法，登记原文里没有，合同写明以负责人批准最终字节为准 [N01]：

1. **每颗至多三次读取，替代登记里“每颗一次读取、闸在读真值之前”的安排**，并要求随读数披露这一偏离 [C58]。依据是负责人 12-11、12-12 的裁定 [C58]。
2. **噪声读取：逐颗跳过未过门的种子；原来模型一级的闸怎样分到各次读取** [C59]。
3. **曲线读取：逐颗把关、模型一级闸的位置、本颗噪声读取省略时的例外** [C60]。例外只在负责人明确另记次序时才用 [C61]。
4. **正对照是首次主读取的访问条件** [C06][C20]。
5. **缺一件产物不免除任何噪声读取或曲线读取的访问条件** [C62]。

```claims
C01 | sha | T5\cl1051_design_contract_r3_and_second_review\DESIGN_NDPNET_DENSETNT_WOMD_R3_20261212.md | e1e68cab5a5a922893ad5f24f17463e1ce700a2a463f7c2d7043e592c7d7550c
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C04 | sha | T5\cl1051_design_contract_r3_and_second_review\SUPP01_CL1051_DESIGN_PAGE_POSITIVE_CONTROL.md | 85b8f55a3421617fe1482c0efce963f56aa2db1bbe21212f80461331fe1265d2
C05 | ruling | T5\cl1054_dispatch_contract_r3_second_review_edits\USER_INSTRUCTION_20261212_2329_POSITIVE_CONTROL_BEFORE_MAIN_READ.md | 5 | contains "同意挡在主读取前"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 76 | contains "require the positive control approved for that access stage"
C07 | sha | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 272e60ae34a719c46190b81bfcbe9a1382ba7ccef9fecf028c034da479e7d2fa
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 56 | contains "Tests realized residual-direction correction beyond calibration"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 57 | contains "Its sign cannot isolate a pure executor effect"
C10 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 429 | contains "主正面终点"
C11 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 430 | contains "关键次要终点"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 125 | contains "decision-time information and forward cost, and endpoint resolution"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 44 | contains "exclude both from standardization, calibration residual construction and ridge fitting"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 60 | contains "not retraining-variance intervals"
C15 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 411 | contains "不含重新训练的差异"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 125 | contains "discordant models limit a cross-model statement"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 86 | contains "prevents attributing the contrast to direction count"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 63 | contains "Truth-residual placebo"
C19 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 76 | contains "This condition is for access, not for freezing this text"
C21 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 90 | contains "R6 planted contrast sign observed"
C22 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 65 | contains "R6 reversed sign observed AssertionError expected AssertionError"
C23 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 144 | contains "R11 swapped matrices observed AssertionError expected AssertionError"
C24 | sha | T5\cl1056_supp_cl1053_p1_construction\SUPP01_CL1053_P1_CONSTRUCTION.md | b7a0b3a89133136a12af991aee8a379865e805b60e924eaa2e8a97b2aa4af8c3
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 59 | contains "CV uses permitted history"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 123 | contains "setting abstention total gain to zero (D10 fails)"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 46 | contains "abstain/ineligible returns C-eval with increment zero"
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 9 | contains "不能沿用旧常数或只改 reshape"
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 71 | contains "the candidate-matched version uses final scored windows with L_w >= 32"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 73 | contains "An integrity stop at either amplitude suppresses every item 10 sentence"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 73 | contains "T_B is the arithmetic mean of the two directed transfer ratios into seed B"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 101 | contains "it has no noise-product prerequisite, including for the main joint analysis"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 13 | contains "不依赖噪声"
C34 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 111 | contains "R8 joint input paths observed ['NDPNet/main/20261006.access'"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 91 | contains "the NDPNet architecture gave mean loss-side sign agreement"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 61 | contains "take the first matching state in A–E order"
C37 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | contains "按固定参照使用，带不含它的抽样误差"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 25 | contains "Retain 5,858 IDs"
C39 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 390 | contains "只有两颗通过：用这两颗"
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 103 | contains "issue no item 9 or 10 interpretation unless all three pass. The E8 fallback is separate"
C41 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "只报通过的种子的数值"
C42 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 391 | contains "只报这一颗的数值"
C43 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 392 | contains "报三颗的可用性门结果"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 61 | contains "a wholly negative band favors N6; E is inconclusive, not equivalence"
C45 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 240 | contains "任一条缺失、NA 或非有限，只报数值"
C46 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 242 | contains "任一方法三颗种子的带下端均 l > 0.50 即成立"
C47 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 250 | contains "两个方法各自三颗种子的带上端均 u ≤ 0.20"
C48 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 254 | contains "其余只报两种方法的数值"
C49 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 220 | contains "没有见证而缺必需的带，只报数值"
C50 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 282 | contains "任一颗种子的 S 或 S′ 有定义的上端 u < 0"
C51 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 288 | contains "六条带均 l ≥ 0.80"
C52 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 296 | contains "各带均 l ≤ 0 ≤ u ≤ 0.20"
C53 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 300 | contains "其余只报数值"
C54 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 429 | contains "N6 是六个一次前向对照里事后最好的一个"
C55 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 430 | contains "乙（CL259）"
C56 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 102 | contains "12,294,492 forwards"
C57 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 104 | contains "At most three reads per seed"
C58 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 101 | contains "that placement is replaced by the T1–T4 sequence of up to three reads per seed under the owner's rulings of 2026-12-11 and 2026-12-12; disclose the deviation with these readings"
C59 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 103 | contains "The per-seed skip and the allocation of the original model-level gates across the separate reads are adaptations specified by this contract, subject to the owner's approval of its exact final bytes"
C60 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 104 | contains "Per-seed gating, the placement of model-level gates, and the omission exception are adaptations specified by this contract, subject to exact-version approval"
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 104 | contains "unless the owner expressly records a different sequence for that omission"
C62 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 119 | contains "A missing product never waives a T3 or T4 access requirement"
N01 | nocode | 统筹的设计判断、估计、范围与阅读说明
```
