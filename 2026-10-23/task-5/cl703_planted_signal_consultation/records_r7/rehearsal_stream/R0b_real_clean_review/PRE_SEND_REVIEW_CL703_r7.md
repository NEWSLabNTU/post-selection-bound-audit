# CL703 r7 发送前审查：`PACKET_PLANTED_SIGNAL_r7.md`

- **对象：** `PACKET_PLANTED_SIGNAL_r7.md`，SHA-256 `370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329`。按派发当作一份新包通读。r3–r6 没有打开。
- **派发：** `DISPATCH_CL703_R7_PRESEND_REVIEW_AND_FABLE_CALL.md`（`b8496fb5…54b0`）。
- **审查者：** Claude Code。完成时间见报告。
- **范围：** 只查倾向或引导，以及对七个问题而言缺的、本可以从第 8 节十三个来源读到的事实。另按派发专门看了第 3.2、5、6 节与问题 6 的两支，并逐条写明上一份审查（`PRE_SEND_REVIEW_CL703_r3.md`，`d91cfe50…5e53`）各条的处理。不谈该用什么档位、信号形式、标签或判据。
- **判定尺度：** 只有会改变回答者作答的倾向或缺漏才决定结论；其余列为可改或可补。
- **编号：** 本文的 C 编号一律按 r7。C126 为第二阶段修订稿，C129 为补充说明 04，C130 为策略阶段登记，C133 为首轮报告 REPORT_CL231，C134 为 11 月 17 日裁定记录，C135 为 REPORT_CL244，C136 为 REPORT_CL259，C137 为第二轮留出登记，C138 为 v0.70 协议草案。
- **子代理：** 没有用，也没有尝试。上一轮的调用被权限检查拒绝，派发要求被拦下时不重试。
- **机械核对（`records_r7\`）：**
  - 第 9 节 115 条摘录都与所引的源文件整行逐字相同；十五个摘要都相符（`compare_excerpts_r7_run1.txt`）。
  - 第 4 节表格 16 行与"3 of 12""0 of 4"、Δ 3.185 与 C133 的全精度值一致（`check_table_r7_run1.txt`）。
  - 本文所引行号全部由 `records_r7\cite_lines_r7.py` 读出（`cite_lines_r7_run1.txt`），引文由 `records_r7\check_review_quotes_r7.py` 核对。

**各来源读了哪些部分（"事实有没有缺"的结论只对这些范围下）：**

| 来源 | 读过的范围 |
|---|---|
| C126 第二阶段修订稿 | 第 60–100 行（A0 表与 A1 开头）、第 185–300 行（A10–A13、B1、B2、B3 开头）与全文标题；其余没有读 |
| C127 REPORT_CL152 | 第 1–86 行（对账、表 1、表 2）；其余没有读 |
| C128 补充说明 03 | 全文 |
| C129 补充说明 04 | 全文 |
| C130 策略阶段登记 | 全文（上一轮读过，摘要未变） |
| C131 流程代码派发 | 全文（同上） |
| C132 REPORT_CL162 | 全文（同上） |
| C133 REPORT_CL231 | 第 0–6 节全文；A.2 中 G_direct 表全部、H_cv／P_del／R_swap 表中有关各行、R_swap 表全部；A.3–A.5；E_sel 表中的秩相关各行；B 节两个诊断的开头；其余没有读 |
| C134 11 月 17 日裁定记录 | 全文 |
| C135 REPORT_CL244 | 第 1–70 行（说明与摘要表）与全文标题；其余没有读 |
| C136 REPORT_CL259 | 第 1–80 行（说明与第 1 节摘要表）与按名检索到的若干行；其余没有读 |
| C137 第二轮留出登记 | 第 1–100 行（第 0–3 节与 4.1）、第 189–200 行（第 10 节）与按名检索到的若干行；其余没有读 |
| C138 v0.70 协议草案 | 全文 |
| C139、C140 | 只核了摘要，没有打开内容 |

VERDICT: CLEAN

**结论的依据：**

- 我没有找到会改变回答者作答的倾向或缺漏。
- 上一份审查决定结论的一条在 r7 中已处理，其余四条也已处理，见第 1 节。
- 第 2–4 节各条都是可改或可补，可以在发送后的下一轮问询中处理，也可以不处理。

## 1. 上一份审查各条在 r7 中的处理

- **2.1 标签来源的预设：** 已处理。
  - 约束里不再写标签来源，问询包第 113 行：`The label source of the control, the definition of signal size, the levels, the signal forms, the policies it is run on, and what is read from it are all open`。
  - 后两个预测器一条改为不预设，问询包第 107 行：`For them the plan is to specify the control before their development-set policy results exist`。
  - 问题 6 分两支问，问询包第 122 行：`Does the design you recommend use the stored real development gains of the first predictor in any way?`；另一支同一行：`If it does not: what does the control then leave open about the real-label result?`。
  - 问题 1 的选项不变（仍含 "or something else"），问询包第 117 行：`fully synthetic noise as in section 3.1, the real gains with the signal added`，与约束一节不再冲突。
- **3.1 登记的"不主张"与呈现规则：** 已处理。问询包第 91 行：`Non-claims of the policy-stage registration: [C094][C095][C096][C097][C098][C099]`；另有 C100、C102–C105。
- **3.2 保守因子 c：** 已处理。问询包第 13 行：`the conservative factor mentioned in that line was later ruled not applicable [C008]`。
- **3.3 参照尺度与删除侧 headroom：** 已处理。
  - 问询包第 75 行：`Reference scales of the oracle layer, system 2`。
  - 删除侧见问询包第 70 行：`best deletion [C063]`。
- **3.4 P_del 的预测对实现：** 已处理。问询包第 73 行：`P_del: windows acted on [C077]; mean predicted score [C078] against mean realised gain [C079]`。
- **第 4 节的 C43 标签：** 已改。问询包第 173 行：`Pipeline-code report (synthetic labels), feature-table list`。

## 2. 派发点名要专门看的几处

### 2.1 第 3.2 节（真实标签上的两个标签变体诊断）

- 写法与来源一致。
  - 问询包第 41 行：`Two diagnostics of G_direct were registered before the real-label run and were run with it [C051]`。
  - 补充说明 04 冻结时写明须早于解锁，C129 第 3 行：`外部时间戳须早于真实标签表解锁`。
- 结果与登记的两条读法边界（C059、C060）都列出了，正差与未见改善两种情形的限制都在。
- 没有发现倾向。

### 2.2 第 5 节（第二轮结果与机制发现）

**第二轮结果：**

- 取的三个臂正是留出登记保留的三个，C137 第 9 行：`同一批 dev 天上，N6 是六个一次前向变体 N1–N6 中收益最高者`（同一行还写明 S 是三个特征版本中最高者）。
- 选择已经披露，问询包第 83 行：`These arms were selected among variants on the same development days`。C-med 也是在多个修正中取最大者，C135 第 23 行：`C-best = C-med|P10（三系统平均嵌套 U 最大）`。这一点包里经 C088 原文给出。
- 定义与来源一致：
  - 问询包第 82 行：`the native prediction is shifted by the median signed error of the window's ego-speed decile`，对应 C137 第 58 行：`在训练侧可替换窗口内按自车速度十分位，以窗口等权取有符号原生误差轨迹逐时刻、逐坐标的中位数`。
  - 问询包第 83 行：`it needs one forward per legal swap`，对应 C137 第 64 行：`以 λ 倍 F0 岭预测残差为先验，为本窗全部合法替换打分`。
  - 问询包第 80 行：`None of them uses the first-round pipeline`，与 C137 第 2 节的定义相符。
  - "只读一次"见 C137 第 27 行：`之后才接入标签，只读一次`。
- 关闭新实验一条也给出了，问询包第 84 行：`New development-set experiments on the selection-versus-one-forward-correction line were closed by the owner [C093]`。这与问题 6 的"新的开发实验"直接相关，包里两面都有。
- 没有发现会改变作答的倾向。可补的一条见 3.3。

**机制发现：**

- 包里如实说明了它没有摘录，问询包第 85 行：`the path of that file is refused by our claims checker, so it is not excerpted`。
- 我在读过的范围内没有找到它的出处，三句话都无从核对：
  - 问询包第 85 行：`with another day's error of the same speed stratum substituted for the window's own, 78% of the hindsight headroom is still extracted`。
  - 问询包第 85 行：`G_direct's scores have within-window rank correlation near zero with the absolute size of the gains as well`。C076 只给了与带符号收益的秩相关，与收益幅度的那一句无从核对。
- **写法上有一处不清（可改）：** 第二句没有说"another day's error"是那一天的实现误差还是预测残差，也没有说"extracted"按什么算：是用替换后的方向排序、取第一名的实现收益与 H̄ 之比，还是别的。
  - 读者可能据此估计"在决策时可得的信息能拿到多少 headroom"。这一估计关系到问题 2 的参照量与问题 5 的写法。
  - 来源中有决策时可得的近似对照，列出可以帮读者校准，见 3.1。
- 这一条单独不决定结论：它本身标明了来源状态；补上对照后，回答者对标签、大小、档位与形式的建议不大会改变。

### 2.3 第 6.2 节三条

- **第一条**与 C106 原文一致，问询包第 98 行：`the first-round result is reported as registered, and policies are not retried on the development set in order to pass [C106]`。同一份记录里还有一条没有引，见 3.2。
- **第二、三条**写明是"our description"，我无从核对：
  - 问询包第 99 行：`the correction reference C-med is not used as the sensitivity control`。
  - 问询包第 100 行：`the sensitivity statement has to rest on more than the headroom and the band half-widths`。
- 三条的措辞都只排除某种做法，不指定该用哪种标签、大小或形式；第 6.4 节另写明其余都未定。没有发现倾向。

### 2.4 问题 6 的两支

- 两支各有代价：用到真实收益的一支要面对第 6.3 节的登记事实，没用到的一支要说明留下了什么。
- 第 6.3 节既列了不利于重跑的事实，问询包第 104 行：`The policy stage was registered to run once on the real labels, and a rerun must be recorded with its reason`；也列了"开发集本来就是开发数据"（C110）。
- 没有发现把回答推向某一支的写法。

## 3. 可补的事实（都不决定结论）

### 3.1 机制发现的决策时对照（问题 2、4、5）

- C136 中用其他窗口或同层供体的预测残差替换本窗的做法，结果有：
  - C136 第 53 行：`| S_donor(F0) | +4.381 [+1.814, +6.949]`（相对 C-med 的增量）。
  - C136 第 54 行：`| S_perm(F0) | -0.445 [-1.214, +0.324]`。
  - C136 第 28 行：`| E7 | S(F0) − S_donor(F0) | +3.239 [+0.856, +5.622]`。
- 留出登记里对应的描述臂 M2，C137 第 121 行：`用同 P3 速度层、不同车日、按速度排序键取秩近邻的首个供体之 r̂ 替代本窗预测`。
- 这些都是相对 C-med 的增量，与"占 S0 的 headroom 的 78%"不是同一尺度。若补，宜同时写明两者的口径。

### 3.2 同一份裁定记录中的偏离一条（问题 5、6）

- 第 6.2 节第一条引了 C134 记录的第 2 条，C134 第 16 行：`偏离的范围只限于**投稿目标**`（该条开头）。同一记录的第 1 条没有引，C134 第 15 行：`这是对已登记规则的偏离，发生在看到策略阶段结果之后`。
- 被偏离的是 v0.70 的降级规则，C138 第 98 行：`dev 阶段若无策略过阳性对照、或确认族中没有 θ 达到精度，论文目标降为 workshop/preprint，改口径不救`。
- 问题 6 问"what has to be disclosed"，问题 5 问论文可写什么。知道已有一次看到结果后的登记偏离，可能会让回答者在披露一项里提到它。
- 它的范围只限于投稿目标，不涉及分析本身，所以列为可补。

### 3.3 第二轮 N6 收益的集中（问题 2、5）

- 留出登记的披露清单记了 N6 的集中，C137 第 193 行：`把 2,206 个非零窗口中加权贡献最大的 67 窗置零、保持分母，均值从 +5.118 降到 +0.264 mm`。
- 包里给了 G_direct 的集中度（C072），N6 的没有给。若回答者以第二轮的增量作参照尺度，这一条与之相关。

## 4. 无标签句子的核对

**核到的：**

- 问询包第 22 行：`G_rank is an exploratory pairwise-ranking variant of G_direct`。见 C130 第 136 行：`**探索项：成对排序损失 G_rank**`。
- 问询包第 76 行：`took 8 h 43 min on a shared server`。C133 第 61 行：`**同卡（GPU1）进程**` 之下列了同卡的其他作业。
- 问询包第 106 行：`No held-out data may be read by this control.`。与原派发的约束一致。
- 问询包第 93 行：`Reading table of the stage-2 protocol of record (a draft that the frozen registrations cite)`。C138 文首写明它是草案；冻结的策略登记在"阳性对照"一条中引用了 v0.70。
- 第 5 节对 C-med、N6、S 的描述，以及"只读一次""在同一批开发天上选出"：见 2.2。

**核不到的（不因此判 REVISE）：**

- 第 5 节机制发现的三句，见 2.2。
- 第 6.2 节第二、三条（11 月 28 日的裁定，问询方自述），见 2.3。
- 问询包第 107 行：`the first-round policies are registered for the second and planned for the third`。读过的范围里没有后两个预测器的登记。
- 问询包第 15 行：`The paper will report what the registered selection policies realised against the hindsight headroom`。这是问询方对用途的描述。
