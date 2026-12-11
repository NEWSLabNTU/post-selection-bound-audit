# CL703 r3 发送前审查：`PACKET_PLANTED_SIGNAL_r3.md`

- **对象：** `PACKET_PLANTED_SIGNAL_r3.md`，SHA-256 `a5a18805504597570071f5503aa6c38bd03908ee5f45bdb1373ad05f2e726736`。按派发把它当作一份新包通读。
- **派发：** `DISPATCH_CL703_R3_PRESEND_REVIEW_AND_FABLE_CALL.md`（`9e9ffa25…7a7e`）。
- **审查者：** Claude Code。完成时间见报告。
- **范围：** 只查倾向或引导，以及对七个问题而言缺的、本可以从第 7 节文件读到的事实。另外逐条写明上一份审查（`PRE_SEND_REVIEW_CL703.md`，`9ab4ec24…aaa`）各条在 r3 中是否已处理。不谈该用什么档位、信号形式、标签或判据。
- **判定尺度（派发第 3 节）：** 只有会改变回答者作答的倾向或缺漏才决定结论；其余列为可改或可补。
- **编号：** 本文的 C 编号一律按 r3：C61 为第二阶段修订稿，C62 为策略阶段登记，C63 为流程代码派发，C64 为 REPORT_CL162，C65 为 REPORT_CL231。上一份审查用的是 r2 的编号，两者不同。
- **我读了什么：**
  - 问询包 r3 全文。
  - C61：第 60–100 行（A0 表）、第 185–300 行（A10–A13、B1–B3 前段），以及全文标题；其余部分没有读。
  - C62–C65：上一轮已读，摘要未变（C62 全文、C63 全文、C64 全文、C65 第 0–6 节与相关各表）。本轮另按需查看了 C65 中 P_del 表的几行。
- **子代理：** 本轮没有尝试。上一轮的调用已被权限检查拒绝，派发要求被拦下时不重试。
- **机械核对（`records_r3\`）：**
  - 第 8 节 43 条摘录都与所引的源文件整行逐字相同；第 7 节五个摘要都相符（`compare_excerpts_r3_run1.txt`）。
  - 第 4 节表格 16 行，逐项等于 C65 中各策略 `1_U` 行与 `1_U 带` 行四舍五入到三位的值；"upper end at or above Delta"一列按报告里的 Δ 重算一致；"3 of 12""0 of 4"与 Δ 3.185 一致（`check_table_r3_run1.txt`）。
  - 本文所引行号全部由 `records_r3\cite_lines_r3.py` 读出（`cite_lines_r3_run1.txt`），引文由 `records_r3\check_review_quotes_r3.py` 核对。

VERDICT: REVISE

**结论的依据：**

- **决定结论的只有一条：** 2.1，第 5 节的约束与问题 6 预设了标签来源，影响问题 1。
- **上一份审查的各条：** r3 都已处理，见第 1 节。
- **第 3、4 节各条：** 都不决定结论。

## 1 上一份审查各条在 r3 中的处理

上一份审查有 16 个编号，其中 1.2 与 2.1 是同一处。

- **1.1 标题：** 已处理。
  - 问询包第 1 行：`a planted-signal sensitivity control for a selection-policy pipeline`。
  - 用途段，问询包第 15 行：`The paper will report what the registered selection policies realised against the hindsight headroom`。
- **1.2 与 2.1 逐系统结果：** 已处理。
  - 问询包第 38 行：`Realised gain U per system and as the three-system mean`。
  - 问询包第 59 行：`Per-system bands with upper end at or above Delta: 3 of 12`。
- **1.3 问题 2 的参照：** 已处理。问询包第 78 行：`Say which reference quantity or quantities you would use and why`。
- **1.4 问题 4 的问法：** 已处理。问询包第 80 行：`is a negative form (one the pipeline must not recover) needed, and if so which`。
- **2.2 真实运行耗时：** 已处理。
  - 问询包第 66 行：`took 8 h 43 min on a shared server`。
  - 问询包第 32 行：`The same report estimated 3 to 3.5 h for the real-label run`。
- **2.3 单个动作收益相对 Δ：** 已处理。
  - 问询包第 64 行：`Shares of legal swaps with D above Delta, below minus Delta and below 0`。
  - 问询包第 65 行：`G_direct on the windows where it acted`。
- **2.4 可替换窗口与零扩展：** 已处理。问询包第 13 行：`2,455 of them have a legal swap, and the others count as gain 0 for every policy`。
- **2.5 登记的报告量：** 部分处理。
  - 问询包第 24 行：`Quantities registered for every run include`。
  - 只列了第 9 项与 R_swap 的占比。原条为"可补"，现在的写法已足够作答。
- **2.6 植入测试中其余策略：** 已处理。问询包第 31 行：`the tuned H_cv abstained everywhere and the random swap read minus 20.34 mm`。
- **3.1 信号形式的描述：** 已处理。问询包第 34 行：`a function of four feature columns that includes one thresholded interaction term`。
- **3.2 噪声的描述：** 已处理。问询包第 34 行：`(30 mm for the deletion label, which uses two columns)`。
- **3.3 Δ 说法的出处：** 已处理。
  - 问询包第 13 行：`Delta is 1% of the predictor's native error on the development set, 3.185 mm [C28]`。
  - C28 原文含"暂定的操作性参考"。
- **3.4 中位数一句：** 已处理。原句已删去；问询包第 28 行：`which has 1,647,996 (in-context agent, candidate) rows`。
- **3.5 后两个预测器：** 已处理。
  - 问询包第 71 行：`Two further predictors with a larger context (31 agent slots instead of 14)`。
  - 第 0 节说明无标签的句子是问询方自己的描述，问询包第 9 行：`Sentences without a tag are our own description of the project and its plans`。
- **3.6 headroom 的系统：** 已处理。问询包第 63 行：`Mean hindsight headroom of the best swap per window`，引 C36 整行。

## 2 倾向

### 2.1 第 5 节的约束与问题 6 预设了在真实收益上做对照（需改；问题 1，也关系到问题 6）

- 第 5 节把标签来源写成了既定条件：
  - 问询包第 70 行：`The planted control would run on stored development labels that the policy stage has already used`。
  - 问询包第 71 行：`For them the control would be specified before their development labels exist and run on their own gains`。
- 问题 6 同样以此为前提：
  - 问询包第 82 行：`Does running it on the already-used development labels count as a new development experiment`。
- 而问题 1 要回答者在几类标签中选，第一类就是不用已存真实标签的做法：
  - 问询包第 77 行：`fully synthetic noise as in section 3, the real gains with the signal added`。
  - 第 3 节所说的那种标签，问询包第 28 行：`tested on synthetic labels generated from the real feature table`。
- **为什么算倾向、为什么会改变作答：**
  - 问题 1 问的正是标签来源，这是对照设计里的头一个选择。
  - 约束一节把"在已存的开发标签上运行""在各预测器自己的收益上运行"当作条件写出，与问题 1 的第一个选项不相容。
  - 回答者读到这里，会把在真实收益上植入当作既定方向：要么据此把回答推向那一侧，要么为了不与约束冲突而不推荐第一个选项。
  - 两位回答者若都给出同一方向，问询方分不清那是各自的判断，还是约束措辞的作用。
- **这一处 r2 已有：** r2 第 5 节有同样的两句，问题 6 也一样。我上一份审查没有提出，是我的遗漏。
- **改法（不涉及该选哪一种）：**
  - 若第 5 节这两句是负责人已定的条件，就让问题 1 的选项与之一致，并说明这是已定的条件。
  - 若不是，就改成不预设标签来源的写法。例如第一条只说对照只用开发集、不读留出数据；第二条只说对后两个预测器须在其开发标签产生之前写定。问题 6 相应改为不预设标签来源。

### 2.2 新加的内容没有带进新的倾向

- 第 4 节同时列出逐系统与三系统平均，计数同时给出"3 of 12"与"0 of 4"。
- 耗时同时给出事前估计、合成运行与真实运行。
- 新加的出手窗口读数只取了 G_direct（问询包第 65 行），P_del 的同类读数没有列，见 3.4。两者方向相同，不构成倾向。

## 3 缺的事实（都不决定结论，可补）

### 3.1 登记中已有的"不主张"与呈现规则（问题 5）

- 登记已写明策略拿不到收益时不能说什么：
  - C62 第 216 行：`策略拿不到收益，只说明这个策略族、这组特征（无地图、单次前向）在这个设定下拿不到，不说明 headroom 原则上不可学`。
  - C62 第 214 行：`固定 OOF 表上的重抽带不含重新拟合的不确定性，也不处理车辆与日期的依赖`。
  - C61 第 274 行：`不能说：这个差距全部是"可学而未学到"的`。
- 关于与 0、Δ 的比较，C61 第 200 行：`与 0、Δ 的比较写成"超过／未超过"，不写"显著"，不叫置信区间，不给 p 值`。这条写的是 confirmation 的呈现。
- 问题 5 问论文可以写什么、不可以写什么，问询包第 81 行：`what may the paper write about the real-label result in section 4, and what may it not write`。包里只有"nominal, not confidence intervals"。
- 不知道这些写法，回答者仍能作答，所以不决定结论。是否引入由问询方决定，引入也可能让回答向登记靠拢。
- 这些内容 r2 已在第 7 节文件中，我上一份审查没有提出。

### 3.2 C28 中的保守因子 c 没有交代结果（问题 2、7）

- 问询包第 122 行（C28 摘录）：`保守因子 c 及其规则在策略结果解盲前确定`。
- 后来的裁定见同一文件：
  - C61 第 193 行：`c 只出现在 v0.70 §8 的"精度驱动筛选"里`。
  - C61 第 194 行：`精度筛选不启用（A0），c 没有用处`。
- 不交代的话，回答者可能以为与 Δ 的比较还要乘一个保守因子，或在问题 7 里问它。

### 3.3 登记的 headroom 参照尺度与删除侧的 headroom（问题 2）

- 登记为 headroom 规定了与 H̄ 并列报告的参照尺度，C61 第 278 行：`下面四个量与 H̄ 并列报告`。即 B2 的最坏损失、边界替换、随机替换的窗内标准差、跨种子差异，另有 S0 损失的离散度。
- 第 7 节文件里没有这些量的数值，所以只能补"登记规定了这些参照"这一事实。
- 删除侧的 headroom，C65 第 699 行：`| 3_oracle_mean | 27.708335410948035`（P_del 表；三系统平均在同一行）。包里只给替换侧（问询包第 63 行）。
- 问题 2 问用哪些参照量；不补也能作答。

### 3.4 P_del 在出手窗口上的预测与实现（问题 5）

- C65 第 762 行：`| 9_pred_mean_acted | 413.7596436908994`。
- C65 第 768 行：`| 9_real_mean_acted | -94.69183776462629`。
- 第一个系统；三系统平均在同一行。包里只给了 G_direct 的同类读数。

## 4 看过、不算问题的

- **C43 的标签：** 写作 "synthetic-input table"，所引的是真实特征表，C64 第 30 行：`` **全量表**（241 `policy_pipeline_v1_0/features/` ``。第 3 节同一处写的是 "real feature table"（问询包第 28 行），不致误读。
- **第 1 节第二段：** "from which size on it is recovered" 是负责人要的读法，与派发第 0 节一致。
- **问题：** 问题 1 的选项列举（含 "or something else"）、问题 3、问题 5、问题 7 的问法中性。问题 6 的前提见 2.1。
- **第 5 节第 3、4 条：** 是披露与要求，措辞中性。
- **新加的摘录：** C22–C43 的标签与所引行的位置一致：运行表、R_swap 表、G_direct 表、植入测试表，C36 是各策略表中逐字重复的一行。
