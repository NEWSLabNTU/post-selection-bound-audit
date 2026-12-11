# CL113 独立文献补查 — 红旗清单

纳入标准：对任一条 C 达到"高度重叠"及以上，或属于"疑似，未读全文"。另外按"宁可多报"的要求，在第二部分列出三篇"部分重叠"的边界项，它们在某一条 C 上的结构很接近。
引文保留英文原文，每段不超过两句；页码指 PDF 页（arXiv PDF 用 pdftotext 按页核对）。

---

## 第一部分：红旗

### RF-1　Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction
- 链接：https://arxiv.org/abs/2604.03463（v2，2026-10-22）。PDF 首页页眉印有 "2026 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)"，以下照录 PDF 所示，未另行核实出版信息。
- 阅读深度：全文
- 等级：**C1 高度重叠（仅删除侧）**；C4、C5 部分重叠；C2 相邻；C3、C6 无关。

**覆盖了我们的哪一部分**
- C1 的核心结论是"在大规模真实数据和公开架构上，事后改动周边 agent 输入能显著降低误差"。本文在删除这一侧已经量化了这一点：用真值做 Shapley 归因，挑出"Super Agents"，只保留它们（等于删掉其余 agent），5 个公开模型、2 个数据集都比使用全部 agent 好。
- C4 中"删除相对不动作有净收益"的现象本文已报告（Confounding Agents），但本文没有学习删除策略。

**原文证据**
- p.1，摘要："many surrounding agents degrade prediction accuracy rather than improve it."
- p.1，图 1 图注："The Insertion Test reveals a U-shaped curve: using only the most helpful agents yields the best results."
- p.3，§III-C 式 (3)：Super 集合定义为 Shapley 值（相对 NLL）为负的 agent，即 A_Super = {i ∈ A_All | φ_i,NLL < 0}。
- p.6，表 I 及表注：QEANet 在 nuScenes 上 minADE10 从 1.053（全部 agent）降到 0.961（仅 Super Agents）；表注写明 "Super Agent identification is a post-hoc, model-dependent analysis relative to a specific metric (NLL here) and requires ground truth."
- 表 II–IV（p.7）：MTR、EDA（WOMD 20%）和 BeTop（Waymo Interaction）上，"Super Agents" 行也都优于 All 行；表 III 注明为算力起见只用 "scenes with at most 24 agents"。

**与我们设定的具体差别**
1. 动作空间：本文是多 agent 子集选择（保留 Super 集合），我们是每窗口最多一次单动作（删除 D(o) 或替换 R(o,i)），并且穷举全部合法单动作。
2. 本文没有替换/补入：不涉及截断外候选 i，也没有固定 K 的原生距离截断（场景内 agent 全部输入，Shapley 只在 ≤24 个 agent 的场景上算）。因此 C3 不受影响，C1 的替换侧不受影响。
3. 度量：本文 Super 集合按 NLL 定义，报告 minADE10/minADE5/NLL；我们用 ego Top-1 ADE（前 3 秒）。
4. 本文的上限来自近似 Shapley（ApproShapley 采样），不是穷举取 max；也没有"最坏可得损失 L"。
5. 本文没有只用历史信息的可部署选择器去兑现这个上限（CIB 是训练时加到模型里的模块），没有封存确认集，也不处理同车同日相依。
6. 数据为 nuScenes/WOMD，不是 nuPlan；模型是 QEANet/LAformer/MTR/EDA/BeTop，不是 AutoBot/Wayformer。

---

### RF-2　Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting（疑似，未读全文）
- 链接：项目页 https://beyond-accuracy.github.io/ ；代码 https://github.com/beyond-accuracy/beyond-accuracy ；README 所指论文页 https://openreview.net/forum?id=7axaNwvSMD （403 人机验证，未读）。项目页 BibTeX 写的是 NeurIPS 2026 Evaluations and Datasets Track；NeurIPS 海报页（https://neurips.cc/virtual/2026/poster/139732）上的标题是 "Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting"。两者是否为同一篇，只能从作者和内容推断。
- 阅读深度：项目页 + README（**疑似，未读全文**）
- 等级：**C1 疑似高度重叠（删除侧）**；C4 部分重叠；C5 疑似部分重叠；其余相邻或无关。

**覆盖了我们的哪一部分**
- 对每个场景的每个周边 agent 做单个删除（leave-one-out），用记录的未来真值算有符号误差变化。这在定义上就是我们的单次删除收益 D(o) 在全部 agent 上的穷举。模型正是 UniTraj 里的 AutoBot 和 Wayformer（另有 MTR、DeMo、ForecastMAE）。
- 如果正文报告了"最佳单次删除"的收益分布，那就直接覆盖 C1 的删除侧。项目页上没有看到这一项，所以只能判"疑似"。

**原文证据（项目页 / README）**
- 项目页 "LOO Reliance Audit" 节：Δ_i = minADE6(f(S∖{a_i}), y) − minADE6(f(S), y)；"A positive Δi means the forecast got worse without ai and a negative one that it got better."
- README："Five models: AutoBot, Wayformer and MTR (from UniTraj), and DeMo and ForecastMAE (ported into UniTraj)."
- 项目页 "Validated before use"：前 5 个 LOO agent 的删除比随机 5 个、末尾 5 个伤害更大的场景占 67%（AV2）/63%（Waymo）；LOO top-1 与 Monte Carlo Shapley top-1 的一致率约 49%。

**与我们设定的具体差别**
1. 目的不同：本文是可靠性审计（不同模型依赖的 agent 排名是否一致、是否与因果标注和注意力一致），不是"冻结模型在固定 K 下改输入能拿到多少收益"。
2. 只有删除，没有替换/补入（C3 不受影响），也没有固定 K 截断外的候选。
3. 度量是 minADE6/minFDE6/Brier-minFDE6，不是 Top-1 ADE（前 3 秒）；数据为 AV2/WOMD，不是 nuPlan。
4. 没有只用历史信息的选择策略，也没有前瞻评估（C2 不受影响）。
5. 是否报告 max_o D(o)、是否有 L（最坏损失），需要读到正文才能确认。

---

### RF-3　Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation（疑似，未读全文）
- 链接：https://zenodo.org/records/23266553 （DOI 10.5281/zenodo.23266553；Zenodo 资源类型为 software，`access_right=embargoed`，无可下载文件；发布日期 2026-10-09）。预印本，未见正式出版信息。
- 阅读深度：Zenodo 元数据中的摘要（**疑似，未读全文**）
- 等级：**C2 疑似高度重叠**；C1、C3、C6 疑似部分重叠；C4、C5 相邻。

**覆盖了我们的哪一部分**
- 设定与我们的固定 K 几乎相同：预测器冻结，上下文有容量上限，问题是"保留哪 K 个 agent"。用冻结预测器的 LOO 敏感度作教师，蒸馏出一个只依赖决策时信息的打分器，与距离（proximity）和车道规则比较，在验证集上锁定 K，并报告置信区间。这与 C2 的"只用历史信息的学习选择器 vs 启发式，前瞻地评估"在结构上重合。
- 摘要提到在每个种子 946 个场景上做了 "exhaustive subset analysis"，可能与 C1 的事后穷举上限部分重叠。

**原文证据（Zenodo 摘要）**
- "Vehicle motion forecasters use surrounding agents as interaction context, but a bounded context requires choosing which K agents to retain."
- "We define relevance through a frozen forecaster's leave-one-agent-out (LOO) prediction sensitivity: the change in its output when one agent is removed."
- "Relative to initial-frame proximity, the max-pool student gains 1.844 m at validation-locked K = 2 (student-minus-proximity 95% CI [−1.884, −1.803] m)."
- "Exhaustive subset analysis on 946 scenes per seed shows useful selections despite a loose surrogate and tight margins."

**与我们设定的具体差别（仅据摘要）**
1. 选择发生在"candidate encoding 之后、aggregation 之前"，是在冻结模型内部的嵌入层面做选择，不是改原始输入槽位；我们不改模型、只改输入。
2. 数据是 NGSIM US-101、inD、rounD（摘要称在 inD/rounD 上收益可忽略），不是 nuPlan；模型是自建的 max-pool/attention 聚合预测器，不是 AutoBot/Wayformer。
3. 教师信号是输出变化（LOO 敏感度），不是用真值算的误差收益；我们的选择器直接回归收益 D(a)。
4. 动作是选 K 个（子集），不是"每窗口最多一次删除或替换，或弃权"；看不出有替换分解（F、F_excess）或随机替换的精确期望基线。
5. 看不出有封存确认集、日等权或同车同日相依的处理（摘要只提到验证集锁定和录制级划分）。

---

### RF-4　Model-Aware Agent Selection via Counterfactual Sensitivity Distillation for Motion Forecasting（疑似，未读全文；记录已删除）
- 链接：https://zenodo.org/records/23137015 —— 访问时 Zenodo API 返回 **410 GONE**（记录已删除）；OpenAlex 仍收录其 concept DOI 10.5281/zenodo.23137014。
- 阅读深度：只有搜索引擎返回的摘要片段（W5、W13），原页无法访问（**疑似，未读全文，且无法核实**）。
- 等级：**C2 疑似高度重叠**；C3、C6 疑似部分重叠。

**覆盖了我们的哪一部分（据搜索摘要转述）**
- "fixed-capacity K"接口下选哪 K 个候选；以冻结预测器的精确反事实（leave-one-agent-out）敏感度为教师，蒸馏出成对选择器，测试时不需要 LOO；在 NGSIM 录制级划分上、K 由验证集选定的条件下，三个训练种子都胜过 proximity，bootstrap 95% CI 不含 0。

**原文证据**：原页已删除，无法提供节号/页码或原文引文。上述内容来自搜索工具对页面的摘要，未经原页核实。

**与我们设定的具体差别**：与 RF-3 相同（NGSIM、自建模型、敏感度教师而非真值收益、子集选择而非单次删除/替换）。从标题、作者体系和内容看，疑似是 RF-3 的前一版本。

---

## 第二部分：边界项（部分重叠，宁可多报）

### B-1　RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving
- 链接：https://arxiv.org/abs/2509.19789 （PDF 页眉："Preprint. Work submitted to ICLR 2026"，按预印本处理）
- 阅读深度：全文
- 重叠点：**C2、C4 部分重叠**。在一个冻结的预训练驾驶策略之外，学习 per-agent 打分并选 top-k 输入（等价于学习删除哪些 agent），与 closest-k、random-k 和 LOO 归因基线比较。
- 证据：p.3 §3 "The RDAR scoring policy R is trained in closed loop with the (frozen) driving policy D and a driving simulator."；p.7 §5 Baselines 列出 "Closest-k selection" 和 "Random-k selection"。
- 差别：对象是规划器（闭环驾驶指标），不是预测器的 ADE；目标是少看 agent 而性能不降（k≪N），不是在原生输入之上提高性能；没有事后上限，没有替换；数据为专有数据（训练/验证不按地点分开，见 p.6 §5）；用 RL 训练，不是回归收益。

### B-2　CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships
- 链接：https://arxiv.org/abs/2207.03586
- 阅读深度：全文(定向)
- 重叠点：**C1、C4、C5 部分重叠**。成组删除 agent 后相当比例的样本误差下降；有"同数量随机删除"对照；用逐样本绝对变化衡量模型对任意删除的敏感度。
- 证据：p.6 §3.4 "Since we found in our results that the perturbed minADE often improves for a large fraction of the examples, averaging over examples cancels out some of the effects we would like to measure."；p.7 §4.1 "42.7% of examples show an improvement under the RemoveCausal perturbation, 43.0% for RemoveNoncausal, 49.6% for RemoveNoncausalEqual and 51.0% for RemoveStatic."
- 差别：扰动由人工因果标注定义、成组执行，不是对每个可选动作取事后 max；没有替换、没有固定 K 截断；没有可部署选择器；删除用于训练时数据增广，而不是冻结模型上的推理时策略。另外，"删除因果 agent 也常常改善误差"这一点与 C5 想检查的"上限是否只反映模型对任意改动都敏感"直接相关，写作时需要正面回应。

### B-3　Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features
- 链接：https://arxiv.org/abs/2511.00126 （预印本）
- 阅读深度：全文(定向)
- 重叠点：**C2 部分重叠（评估框架）**。在 nuPlan(-mini) 上定义逐样本 oracle 上限，用只依赖决策时信号的门控去兑现，报告"兑现比例"（Oracle Realization Rate, ORR）。
- 证据：p.4 "An 'Oracle' policy can, for every sample S, select the expert fk ∈ F that yields the lowest prediction error relative to the ground truth."；p.4 定义 ORR = (L_Baseline − L_Gate)/(L_Baseline − L_Oracle)；摘要报告 57.8%。
- 差别：动作是在 3 个模型之间选择，不是编辑冻结模型的输入 agent；样本只有 1,287 个，上限与门控都在同一验证集上报告（p.7 表 1，5 次运行的均值和 95% CI），没有封存确认集；度量为 FDE。
