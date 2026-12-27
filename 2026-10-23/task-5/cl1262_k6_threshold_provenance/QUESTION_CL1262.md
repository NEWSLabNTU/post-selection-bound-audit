# DenseTNT 和 NDPNet 首次主分析前的正对照设计

请独立审查以下方法。只使用题面，中文回答，尽量限 1600 字。不给实现代码，不推断实际效果，不引用外部资料。文中所有数值是合同常数、设计参数或前例的预定方法。

## 合同原文节选和已定事项

cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md
- 第 56 行「W4 = gain(N6)−gain(C-eval), **primary**」
- 第 57 行「W2 = gain(S)−gain(N6), **key secondary**」和「W2 is signed with no prescribed ordering; report its own interval/state regardless of W4.」
- 第 76 行 K6「Before releasing a model’s first main read, require the positive control approved for that access stage」及「Predeclare the planted relation, independent oracle and signal-breaking control; exercise the main view, both policies, nested fits, gates, per-seed scoring and joint reporting through the release entry, with recovery and failures recorded by model [C529]. This condition is for access, not for freezing this text [C528]」

cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md 是读前设计，未改登记。第 2 行「每模型单独批准参数和判据」。
- 第 10 行「独立实现由键重算坐标、每折 P10/P3 校正、内外折拟合与阈值、逐候选第一最大值和门后收益。S 对校正残差兑现，再加回校正臂，不能用原生菜单收益作上限。独立核每窗、每颗 W4、W2、CV 门、E9 两侧支持和联合带。事前锁定判定容差、可辨别最小增益、P0 空效应范围及恢复分母。P1 看 W4 恢复和幅度次序，P2 看 W2 恢复，逐模型列失败与恢复率，分母无分辨力则不宣称通过。」
- 第 11 行「在预定速度层与折内按独立固定排列打断 z 与植入残差的对应，保持 S0、菜单、名单和幅度边际。所有拟合、调参、评分角色共用同一被置换的场景结果，重新跑全链。若打断后仍满足原恢复判据，先查泄漏或构造混杂。另用合成 CV 正反例核过门和未过门时的联合分支。」

每模型三颗种子，在已有全量 K31 候选上，用人工构造的未来检验最终程序，保留原登记的估计量、折、门、分母和主次关系。收益为原生 S0 减方法的前 30 帧平均欧氏误差，按全体最终场景配对，单位毫米。每个动作取六路原生分数的首个最大值。主视图 F0-29，敏感性 F0-36 在 S0 内增加六权重和前两名差，DenseTNT 使用原生对数分数的稳定 softmax，NDPNet 使用 sigmoid 分数除以六项和。

合同第 43–46 行规定按速度中位数校正 C-eval（P10 层为空时回退 P3）。残差为原生误差减校正量，嵌套五折，拟合、标准化和超参选择隔离外折。N6 以残差岭预测在层内第一奇异轴的方向、层内残差模长中位数和调参系数作一次解析修正。S 用相同信息但独立调参，由残差预测构造目标来选实际替换。两策略有各自的严格门，未出手回到 C-eval，S 对校正残差兑现。联合时按原相对恒速预测的可用性门保留合格种子，先按场景平均，再按场景共用重抽。故障证据须逐模型绑定。这里的 E-9 指读前合成诊断，合同中另有 E9 安慰剂条目。

## 待定规则

cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md 和同目录 DECISION_NDPNet.md 第 7–17 行。以下按 DenseTNT 的设计参数列出，NDPNet 将两处随机流常数 125706 换作 125705。各自独立决定。未运行这套全规模诊断。

 在自车系令 u 为帧号除以 30，帧号从 1 至 30。z 取原生 S0 胜者末帧横向坐标 y 的符号，零取正。由 PCG64 的 SeedSequence 使用 [125706, 种子序号, 未过滤 UTF-8 字典序号]（两序号均从零起），每帧每轴独立等概率正负 5 mm，各臂共用。P0 在 S0 上加按登记 P3 速度层依次为负 20、0、正 20 mm 的纵向偏移乘 u，再加微扰。P1a、P1b 在 P0 上另加 z 乘 100、300 mm 乘 u 的横向偏移。小幅和大幅用于区分符号错误与幅度不响应，均不作论文门槛。
P2 以 S0 加 z 乘 300 mm 乘 u 的纵向偏移为目标，在原生首最大替换轨迹中按三十帧平均欧氏距离选最近者，同距取物理首项。以所选轨迹加 P0 的层偏移和微扰构造未来。空菜单用 P0。每颗只替换未来来源。BREAK 在同折、同 P3 和同资格组内，按字典序排列，用独立种子 [125706, 99, 种子序号, 折, 层, 资格位]（层从零起） 做随机非零循环位移，置换相对 P0 的植入向量，单例不动并报数。所有拟合、调参与评分共用该映射。
候选通过条件为 独立实现按键重算 P10/P3、嵌套拟合、严格门、校正后残差兑现、两视图和共用重抽。CV 门、赢家、弃权、支持数与独立结果完全相同，连续量逐窗及汇总差不超过百万分之一 mm。分别核逐颗 W4、W2 和合并区间，安慰剂保留两侧支持并先算各颗比值。合并只用过门种子，少于两颗不认证联合。另保留 CV 正反分支，不能为造过门样本改真门。


## 本次审查的数值设计

两模型彼此独立。cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_DenseTNT_PROPOSAL.md、K6_NDPNet_PROPOSAL.md 第 9–21 行是更新提案。原有独立比对保留，取消恢复比率要求。指标按全部最终场景等权。P0 要求 |W4| 和 |W2| 都不超过 B。a、b 为 P1a、P1b 各自的 W4 减 P0 的 W4，c 为 P2 的 W2 减 P0 的 W2。要求 a、c 至少 M，b 严格大于 a，P2 实际走过 S 选择分支。BREAK 后相对原 P0 重算 a、b、c，三者的绝对值均不得超过 R。有一项在 R 与 M 之间也不认证。按种子、视图分列，联合时要求有至少两颗且两侧支持一致。cl1261_womd_e9_scientific_review\SIGN_CL1261_K6_METHODS_SEPARATE.md 第 21–25 行候选 B=5、M=10、R=5 mm，参照单轴扰动、两倍幅度和最低目标的一半，尚未签、未在两模型上校准。合同第 61 行「Delta_W = 1% of passing seeds' mean all-final native Top-1 ADE in mm, fixed across resamples」用于论文区间的分档。

## AutoBot 前例的预定方法

cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md 第 21、27–33、50、60–62 行。nuPlan 开发集首轮 G_direct 和 P_del 置换窗口内动作收益背景，加入中心化可学习函数，以全窗含空窗的最大正植入量按原权重聚合为 kΔ。Δ=3.1852250056378315 mm，k 为 0、2、4、8，G_direct 另有 16。U 为三系统平均总兑现，V 为实际选择的植入部分，V_ref 为零档拟合出的选择在同一植入面上的值，记零档 U 最大值为 M旧。原句第 61 行「三系统平均 U 严格大于 max(Δ, M)，且三系统平均 V 严格大于 max(0, V_ref)」。边界档及下一低档在三个抽次核复现，另有翻转负对照。补充 06 第 19、32–39 行修订第二族置换和可行性，原恢复规则保留。该前例与本次平台、策略、聚合不同。

## 问题与可选代价

A 按预定工程灵敏度目标两模型共用固定数值，节省准备时间，可能出现管线正确却不足以认证。B 共用判断结构，按每模型的独立依据事先定数，建立依据有时间成本。C 用前例的零档和捕获对照思路，需澄清增量与原合同兼容性和额外计算。可以给出另外一项更合适的做法。

请判断每个数的可推导性与适用对象，哪些条件方可共用，有无必要区分 W4 和 W2。区分程序正确、合成信号可恢复、真实论文结论。能否仅用已有设计或既有回执提出最小事前方案，不窥看新结果定线，不新增实际评估访问？请指出哪项必须留待决策、哪项可立刻推进。
