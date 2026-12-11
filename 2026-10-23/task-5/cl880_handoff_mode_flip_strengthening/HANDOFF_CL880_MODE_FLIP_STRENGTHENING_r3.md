# 交接 CL880 r3：新会话「模态翻转做强」

级别 1 - 本件交代一条分析线的范围与起点；判断写错的代价是新会话多读一轮。本件不放行任何运行、真值读取或冻结。
Action: none
写于 2026-12-04 16:13，统筹会话「科研（2）」。负责人 2026-12-04 16:09 同意新开会话并定名「模态翻转做强」。回复负责人用中文；论文与 skill 用英文。[N01]

你的名字是「模态翻转做强」。你是审查与设计会话：不连服务器、不执行、不读真值；执行由负责人另行指派的执行会话做。[N01]

## 0 先做的三件事

1. 调用 skill research-core，再调用 research-gatekeeping-discipline。此后每次负责人写“请调用 research-core”都要实际调用。[N01]
2. 核本件旁边的 CLAIMS 回执末行为 RESULT: PASS、摘要一致。[N01]
3. 读第 2 节的不可打开路径，从第一条命令起遵守；然后按第 4 节的次序读文件。台账是 Google 文档 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU，先读它的假设部分 H3 与 2026-12-04 15:34 起的各条；论文写作备忘是 https://claude.ai/artifact/Af3Saeu6RKAd7zqG6XbQJV 的 8.10 与 8.11 两节。[N01]

## 1 这条线要支撑的论文句子，与已有的数

句子：在固定预算的对象选择里，策略兑现的收益有约一半来自少数使 Top-1 输出跳到另一原生模态的窗口。[N01]

已有读数（探索性，nuPlan 开发集，AutoBot 三次训练，策略 S-PI-med，出手窗口），在 CL247 报告表 A4 [C01]：三系统平均下 12.8% 的出手窗口翻模态，翻模态部分 4.604 mm，带 [2.333, 6.875]，占兑现收益的 0.479 [C02]；逐系统份额 0.639、0.551、0.247，第三个系统翻模态部分的带含 0 [C03]。[N01]

现有的两条限定：探索性；分解是在未修正基线上做的，所以还不能说这部分是修正做不到的。台账 H3 在 11-17 写好了检验，此后没有做。[N01]

负责人的要求（12-04 15:32、16:03）：边界写清之后要想办法做强和验证，不停在承认分量轻；别的工作里相近的结论用来限定我们结论的边界，不用来否定它。[N01]

## 2 不可打开的路径

照统筹交接第 1 节全文执行 [C04]，列目录、检索、读取都算打开。要点：名字含 truth、真值、sealed、封存、DEV_TRUTH、confirmation、judgement 的文件与文件夹不碰；T5 顶层以 _s 结尾或编号后紧跟 s 的文件夹不碰；两个访问日志不开；不在 T5 根或通配范围做递归检索，只在点名的子文件夹里列并加 timeout。把这类路径和别的路径放进同一条命令，整条会被系统拦下。[N01]

与本线直接相关的一处：cl240 开头的那个文件夹名字含 truth，不碰；安慰剂的结果从台账与备忘取。[N01]

## 3 三步的范围（负责人 12-04 16:03 同意）

第 1 步，开发集三颗种子上做 H3 的检验。问题：在修正后基线上，选择超出修正的那部分是否集中在翻模态窗口。你要交的是一页设计页（research-core 第 2 节的模板）：估计量与分母、竞争解释、每个结果区间对应的论文句子与下一步、事先封存的概率。它要读开发集真值，所以设计页之外还要按 pre-launch-gate 交两份启动前文件，负责人批准后才派给执行会话。代码路径尽量沿用 CL245 与 CL247 的 [C05][C06]。[N01]

第 2 步，把同一分解作为事先登记的复现写进两次确认性读数。AutoBot WOMD：审查会话已确认两条臂的逐场景 ADE 总收益与增量留在 241，翻模态分组可由原账本界定 [C07]，所以读取器不用改；你要写的是一份读取前的登记补充文本（分组定义、聚合单位与权重、读法、不写什么），在正式读取前推送留时间戳。nuPlan 留出集：同样的文本并进留出登记，留出登记目前还没有起草人。写之前先读 WOMD 补充说明 04 与读取器规格里 W2、W4 的定义 [C08][C09][C10]，不要把开发集的结构搬到 WOMD 或留出集上。[N01]

第 3 步，读取前的无标签计数。统筹先前说“出手窗口的翻模态比例不需要标签”不准确：策略在哪些窗口出手要到读取时才定。读取前无标签能数的是合法动作里使 Top-1 模态改变的占比。这一步价值最低，排在最后；做之前先说清它会改变哪个决定。[N01]

三步之外的事不做。发现范围要扩时，带着你的决定和理由问负责人。[N01]

## 4 要读的文件（按次序；读完在回复里列出读了什么、没读什么）

1. CL247 的规格与报告 [C06][C01]：收益分解的定义、表 A4、原生重排序对照。
2. CL245 的规格与报告 [C05][C11]：修正后基线上的选择，S-PI-c 等臂的定义。
3. CL248 的报告、它的补充 02 报告与当日裁定 [C12][C16][C13]：H3 检验的读法是在这之后写定的。两份报告都读。[N01]
4. CL259 的报告 [C14]：方向先验选择与对照；N6 与 S(F0) 的定义以你在报告与登记里读到的为准，统筹没有逐条核过它们的出处。[N01]
5. 暴露设计冻结件第 7 节 [C15]：留出集的终点定义。
6. WOMD 补充说明 04 冻结件、读取器规格 v0.3、dev34 的 arms.py [C08][C09][C10]。
7. 审查会话关于写盘边界的核对记录 [C07]。
8. 阶段二登记冻结件 REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md：统筹没有找到它在 T5 里的位置，CL172 报告的出处行引了它的名字与摘要 [C17]；请你自己定位，定位不到就问负责人。[N01]

三颗种子在次要指标下的 H 已有，见备忘 8.11，本线不用重做。[N01]

## 5 流程（负责人 12-04 16:03）

补做的项走快流程：原冻结版本与代码先推到 GitHub 留档，本机直接改，送一轮跨家族审查，没问题就演练和执行。读取前改后的登记文本也要推一次。读真值之前的两份启动前文件照交。工程问题由执行方在科学约束内自行解决，不逐轮送审。[N01]

## 6 统筹今天在这条线上犯过的错，别重复

1. 凭压缩摘要说“近一半在一颗种子上成立”，没有回表 A4；实际是三系统平均。每个数回原件取。[N01]
2. 把审查方的一条推断写成“不能当新发现写”。推断与裁定要分开标。[N01]
3. 说某项“没找到出处”就当成没做；三颗种子的次要指标表其实都在。说“没有”之前写明查了哪里。[N01]

## 7 交付与联络

每份给负责人或别的会话的文件都带 claims 块，过访问块检查、替代检查与提交检查 v5，路径与摘要放在同一个代码块里。每次把关或交付后在台账末尾加一条，时间取自紧邻的读钟。与 AutoBot WOMD 读数有关的事经负责人转给统筹会话「科研（2）」，那条线留在统筹这里。[N01]

SUPERSEDED-OK REPORT_CL248.md 补充 02 报告与主报告并列阅读，两份都在清单里，不是取代关系 [N01]

```access
READ   | pc | T5\cl247_bias_audit_native_rerank
READ   | pc | T5\cl245_selection_after_correction
READ   | pc | T5\cl248_forward_information
READ   | pc | T5\cl259_direction_prior_selection_controls
READ   | pc | T5\cl172_additivity_and_cheap_estimators\REPORT_CL172.md
READ   | pc | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md
READ   | pc | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
READ   | pc | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\womdr\arms.py
READ   | pc | T5\cl871_handoff_autobot_womd_access_review\CL878_ENDPOINT_STORAGE_DISPOSITION.md
READ   | pc | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4
C02 | line | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | 50 | contains "4.604 [2.333, 6.875]"
C03 | line | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | 53 | contains "1.434 [-0.751, 3.619]"
C04 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
C05 | sha | T5\cl245_selection_after_correction\SPEC_CL245_v1_0.md | 097348a29e994a90f1d1739c153f27b9274ec7e0f818d85b4475344e9c933e0e
C06 | sha | T5\cl247_bias_audit_native_rerank\SPEC_CL247_v1_0.md | 310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f
C07 | sha | T5\cl871_handoff_autobot_womd_access_review\CL878_ENDPOINT_STORAGE_DISPOSITION.md | 40e6956966760030e8fa2e67a81bd224e9fc0574f0ce6bd402f53cfbd9d501c1
C08 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C09 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C11 | sha | T5\cl245_selection_after_correction\REPORT_CL245.md | 6d51d5d4cb3ec2529e9e29cda3a70dea1442947b8ee1f785d48c55c19d0398c1
C12 | sha | T5\cl248_forward_information\REPORT_CL248.md | ac4ae0c597b642dfe738f2d33cd96c3e7abc3ed4387b4984ec0303e81b4abaab
C13 | sha | T5\cl248_forward_information\RULINGS_2026-11-17_1704_1736_proposition_and_CL248.md | 2c636b7ecf772c87b3efb1331ea7a04c9d3a6be8a4a6b29529ba367b0a02cdcb
C14 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C15 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C16 | sha | T5\cl248_forward_information\REPORT_CL248_SUPP02.md | 28d657ba7edb5d5dd9ba4af3d0bbf5a004943c21f60bae060c48ac40a07ed7d4
C17 | line | T5\cl172_additivity_and_cheap_estimators\REPORT_CL172.md | 7 | contains "REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md"
N01 | nocode | 统筹会话的交接说明、范围、负责人裁定的转述与阅读清单；不是对未读代码行为的断言
```
