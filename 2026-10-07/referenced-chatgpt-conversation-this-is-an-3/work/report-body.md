# Agent relevance、交互预测与协同驾驶：文献判断与课题选择

检索截至 **2026-10-07**。本报告定向筛选 32 项与当前课题相关的工作，以 2022–2026 年为主，补充 2019–2021 年直接先例。优先依据正式会议论文、出版社、作者论文及官方项目；预印本和 workshop 明确标记。它不是穷尽式系统综述，尤其不能用“这次没找到”证明全球不存在某方法。

**最值得优先验证的问题：固定容量的 agent 输入选择中，独立排序在哪些情况下失效，学习当前集合条件下的替换收益能否降低下游损失，并在至少两个独立模型上成立？**

**目前的路线不能仅凭 BCE2RankNet + fixed-budget + SkillFormer 上涨分构成有说服力的新颖性。** 固定预算的重要性排序、冻结驾驶模型前的 learned masking、top-K 交互收集都有直接先例。集合条件边际贡献也已有 Shapley 基础。可研究的是更窄的、可检验的任务及证据，而不是重新给已有机制命名。

当前对话没有提供 SkillFormer 的论文、代码、gain 定义或实验结果。本报告把它视作用户已有的下游模型 f₁，不把网上同名的技能评估模型当作驾驶基座。BCE2RankNet 按“有益性分类 + pairwise ranking 的现有训练路线”理解；如果实际定义不同，需要相应调整训练建议。以下未运行任何用户实验，也未确认现有结果的统计显著性。

## 1. 首先分清研究对象

| 概念 | 要回答的问题 | 可以测什么 | 不自动意味着什么 |
|---|---|---|---|
| Behavioral / physical interaction | 谁改变了谁的驾驶行为？ | 人工标签、模拟干预、响应关系、轨迹拓扑 | 不保证特定模型能利用这条信息 |
| Model-conditioned input utility | 哪些输入对某个冻结模型和指标有帮助？ | 相同场景下不同 mask 的损失/闭环收益 | 不等于真实因果重要性；换模型或指标可换排序 |
| Set-conditioned utility | 给定已保留集合，另一个输入还增加什么？ | 增量、冗余、互补、替换收益 | 不等于 Shapley 平均贡献，也不等于模式条件 attention |
| Communication value | 已有车端观测后，再收到一条消息有多大价值？ | 同一接收者的信息增量、字节、延迟、任务收益 | 消息来源设备不是被预测的物理 traffic agent |
| Joint cooperation | 双方实际改变动作，怎样共同受益？ | 双车回报、碰撞、延误、公平、Pareto 改善 | 共享感知、联合预测或 ego 更保守并不足以证明它 |

三类文献有重叠。表内分类按主要作用分组，不把 prediction/planning、信息合作、非合作博弈、联合控制合并成一个标签。

## 2. 三条线如何改变当前研究定位

**第一条线：从“agent 重要性”转向明确效用。** Refaat 等已用规划器监督学习排序；Tolstaya 等已用条件预测的信息量做预算优先处理。更直接的是 RDAR：在冻结驾驶策略前选 k 个 agent，以闭环 reward 训练选择器，训练还随机化 k。它的方法可以是你的对照，不能把这一任务作为首次提出。[Agent Prioritization](https://arxiv.org/abs/1909.08792)、[Conditional Behavior Prediction](https://arxiv.org/abs/2104.09959)、[RDAR](https://arxiv.org/abs/2509.19789)。

归因也不能当因果真值。You Mostly Walk Alone 已用 coalition-dependent Shapley 诊断模型使用哪些信息；2026 的 Super Agents and Confounders 又研究正负贡献、插入曲线和种子不稳定性。因此，“有些邻居降低表现”和“重要性依赖模型”本身也不足以成为新贡献。后者是预印本，但对研究定位的约束仍然存在。[You Mostly Walk Alone](https://arxiv.org/abs/2110.05304)、[Super Agents and Confounders](https://arxiv.org/abs/2604.03463)。

**第二条线：交互关系已经被显式建模，研究对象应从 attention 改成可比较的选择决策。** M2I/FJMP 用 influencer–reactor 关系分解未来；GameFormer 逐层预测他车响应。BeTop 明确使用拓扑分数 top-K agent local attention，IMPACT 明确按模式取 top-m agent、top-n map。不要把“加入 interaction feature”“按意图选车”“做 top-k”作为主要贡献。[M2I](https://arxiv.org/abs/2202.11884)、[FJMP](https://arxiv.org/abs/2211.16197)、[GameFormer](https://arxiv.org/abs/2303.05760)、[BeTop](https://arxiv.org/abs/2409.18031)、[IMPACT](https://arxiv.org/abs/2504.09103)。

CausalAgents、CaDeT、CRiTIC 与 Sim-to-Real Causal Transfer 则提醒你：模型所依赖的输入可能包含伪相关，间接作用也可能被简单删除测试漏掉。它们支持鲁棒性检验，不支持把 mask gain 直接命名为“真实因果 relevance”。[CausalAgents](https://waymo.com/research/causalagents-a-robustness-benchmark-for-motion-forecasting-using-causal/)、[CaDeT](https://openaccess.thecvf.com/content/CVPR2024/html/Pourkeshavarz_CaDeT_a_Causal_Disentanglement_Approach_for_Robust_Trajectory_Prediction_in_CVPR_2024_paper.html)、[CRiTIC](https://arxiv.org/abs/2410.07191)、[Sim-to-Real Causal Transfer](https://arxiv.org/abs/2312.04540)。

**第三条线：V2X 能自然接到 selector，但常见接法已经拥挤。** Where2comm 已做请求条件的稀疏通信，CoDriving 已按规划生成 request map，Select2Drive 已同时考虑规划需求与时延。2026 的 WhisperNet 还做接收者侧跨 agent/features 的预算协调。因此“planning-aware / receiver-aware V2X selection”不是足够窄的新问题。[Where2comm](https://arxiv.org/abs/2209.12836)、[CoDriving](https://arxiv.org/abs/2404.09496)、[Select2Drive](https://arxiv.org/abs/2501.12040)、[WhisperNet](https://arxiv.org/abs/2603.01708)。

真正的联合决策需要另一个任务：选择合作伙伴，并控制至少两车、定义双方效用和协调成本。ALGAMES 研究个体目标下的动态博弈；联合 constrained optimal control 与 coalitional lane-changing 则研究共同规划或收益分配。Nash 均衡不必对双方都比原策略更好，level-k 预测也不代表形成合作协议。[ALGAMES](https://arxiv.org/abs/1910.09713)、[Cooperative Planning](https://arxiv.org/abs/2303.03090)、[Coalitional Lane Changing](https://doi.org/10.1016/j.trc.2024.104789)。

## 3. A–D 的直接判断

| 判断 | 结论 | 证据及剩余问题 |
|---|---|---|
| A. fixed-budget model-conditioned relevance selection 是否已有充分先例？ | **是，作为任务家族已有充分直接先例。** | RDAR 最直接；Refaat、Tolstaya、BeTop、IMPACT 补充不同 relevance 定义。并不说明每个架构或监督形式相同，但只换 BCE/RankNet 不足以避开这些先例。 |
| B. set-/swap-conditional marginal relevance 是否有文献空缺？ | **集合条件贡献概念没有空白；窄化的部署任务有待验证。** | Shapley 已平均集合边际贡献；已有上下文/模式/拓扑条件选择。此次未找到与“冻结驾驶模型、严格 k、显式当前 S 与被换出 j、廉价预测 swap utility、跨模型预算评价”完全等同的直接论文。不能由此宣称首次。 |
| C. cooperative/game-theoretic 能否自然结合 selector/V2X？ | **能，但应先选择信息合作还是联合控制。** | 信息路径：当前观测条件下的消息增量。联合控制路径：伙伴加入后双方策略/收益改变。两者的监督、预算和评价完全不同；都已有相关先例。 |
| D. 一个本科交换学期最适合什么？ | **首选预算集合替换；跨模型检验作为必要组成。** | 能最大程度复用现有基座、特征、mask 与评估。V2X 条件消息价值可作有平台前提的备选。从零搭建双车协商、博弈求解或 MARL 自博弈，不宜成为当前学期主线。 |

RankNet 是经典 pairwise learning-to-rank 方法。把回归 gain 改成分类/排序，可以改善优化和标签尺度问题，但属于训练设计；除非它解决了一个已量化、现有方法无法处理的问题，否则不应包装成主要 novelty。[RankNet 原始论文](https://www.microsoft.com/en-us/research/wp-content/uploads/2005/08/icml_ranking.pdf)。

## 4. 把选择任务写成可以证伪的定义

令 x 包含历史、地图、ego 状态与当前可用观测，A 是候选 traffic agents；ego 与必须保留的非-agent 输入始终存在。冻结模型为 f_m。S 只控制模型收到哪些上下文信息，**不会使物理 agent 从世界或碰撞评价中消失**。

对预测任务，可取 U_m(S;x,y) = −L(f_m(x,S),y)。对规划任务，更重要的是相同初始场景下的闭环 reward 或分项驾驶指标。真值 y 可用于离线监督和 oracle，部署时不可用。用于定义的 U 不必与网络的输入相同。

- 预算目标：S* = argmax U_m(S)，约束 |S| ≤ K；若当前系统必须恰好 K 个有效 agent，则明确写 |S| = K。padding 不算有效 agent。候选不足 K 时不得伪造输入。两种目标在负贡献存在时不等价。
- 加入收益：Δ⁺(i | S,m) = U_m(S ∪ {i}) − U_m(S)。
- 删除收益：Δ⁻(j | S,m) = U_m(S) − U_m(S \ {j})。
- 替换收益：Δswap(i←j | S,m) = U_m((S \ {j}) ∪ {i}) − U_m(S)，其中 j ∈ S，i ∉ S。

这是不同监督对象。单独加入、从全集 leave-one-out、Shapley 平均贡献和当前 k 集合中的 swap，不能直接互换。**现有 gain 标签究竟对应哪一个，必须先审计。**

Shapley 平均多个集合、多个大小的贡献；固定 K 优化关心实际将访问的 K 集合。学习当前集合条件的收益可以是区别，但“它是条件贡献”没有理论新颖性。场景条件 f(x,i)、模式条件 f(x,i,z) 也不同于显式集合条件 f(x,i,S)。候选的未选身份、被换出者身份及模型信息是否输入，都要在方法定义里说明。

直观例子：两个行人都足以触发停车，从全集各删一个可能都不改变计划，LOO 便低估二者；但集合只保留其中一个后，第二个通常冗余。反过来，两条信息可能互补，只看 singleton 会低估组合。实际 mask 效用还可能非单调，因此不要未经证明就使用 submodular greedy 的近似保证。一阶 swap 也可能困在需要两次替换才能改进的局部最优。

## 5. 候选研究问题

### RQ1（主线）：严格预算下，显式集合条件替换是否优于独立 agent 排序？

**问题定义。** 对冻结的 f_m 和预算 K，从当前 S 中换出 j、换入 i。学习部署可用的 q(x,S,i,j,m,K) 估计替换收益或正收益概率，以很少的额外选择计算获得更高的 U。分别报告输入容量与端到端实际时间；容量约束不自动是省 FLOPs 的证明。

**Novelty 来源。** 不是 swap/local search、Shapley 或 RankNet 本身，而是：在驾驶输入选择中量化独立排名失败的条件；将监督和真实固定容量决策对齐；展示在多个架构与预算上的收益、失败范围和成本。对 RDAR 的具体区别是显式当前集合的替换决策与离线效用监督；对 BeTop/IMPACT 的区别是 utility 标签，而非拓扑/意图 proxy；对 Shapley 工作的区别是部署可用的轻量选择器。这个组合目前是待验证贡献假设。

**最小可行实验。**

1. 先取约 100 个按日志分开的诊断场景，选 N=12 候选；K=2、4。至少覆盖跟车、合流、无保护转向、交叉口和干扰车多的情形。场景数量是起步建议，不是显著性保证。
2. 在小候选池内做穷举 oracle：C(12,2)=66、C(12,4)=495 个集合/场景。它只用于离线诊断，不是部署方法。另做一阶 swap oracle：K(N−K) 个候选替换，比较 oracle 容量上限、局部替换上限、当前独立排序。该 oracle 只对这 12 个候选有效，不是全场景全局最优；候选池漏掉的关键 agent 需要单独检查，之后扩大 N。
3. 若 oracle 有可复现的额外收益，再训练 permutation-invariant 的集合条件 scorer。可沿用 BCE 有益性与 pairwise RankNet，但 pair 需共享同一 x、m、S、K；优先比较同一个被换出 j 的候选。带不同 S 的标签不能随便跨集合排序。对噪声很小的收益用验证集确定容差，而非未来测试集调阈值。
4. 比较 full input、random、nearest、TTC/路径冲突、现有 BCE2RankNet、LOO、近似 Shapley、冗余惩罚/MMR、集合条件 sequential greedy，以及 utility oracle。能够复现时加入 RDAR 风格闭环 mask-policy；复现不了要标明，不把弱化重实现当原作者结果。
5. 扩大到独立留出测试，并在第二个相同任务基座上验证。规划可考虑现有 f₁ + GameFormer 或 Diffusion Planner；预测可考虑现有 f₁ + QCNet/MTR。须选相同输入与评价任务可兼容的组合，不能把某 predictor 的 ADE 与 planner 的驾驶分数拼成“跨模型泛化”。

**风险。** oracle gap 很小；gain 主要来自 masking OOD；学习 scorer 不如简单 pairwise 冗余惩罚；推理开销吃掉省时；局部 swap 漏掉高阶互补；开环排名与闭环安全不一致。

**SkillFormer 复用。** 复用冻结 checkpoint、特征抽取、候选池、mask 接口、场景缓存与现有排序作为 baseline。旧 singleton/全集 LOO 标签不能自动转成 swap 标签，需要按 S 重新生成；已有同集合 swap 缓存可以直接复核后用。不要继续加新 feature 来替代 oracle 诊断。

**继续条件。** 小池 oracle 与一阶 swap 的额外收益跨场景、种子存在；学习器捕获可观比例，且计入自身开销后仍有优势。**停止条件。** oracle 几乎无空间，或只有一个 checkpoint 的伪相关收益，或简单启发式达到同样效果。此时应放弃把条件选择当主贡献。

### RQ2（备选或 RQ1 的证据部分）：预算下的有效集合能否跨模型、checkpoint 和场景迁移？

**问题定义。** 在模型 f₁ 上产生 relevance/selection 监督，比较同一选择规则在 f₂ 上的后果；区分“相同算法对每个模型重训”“少量校准迁移”和“真正零样本 selector 迁移”。优化的是各模型的预算 utility/regret，而不只看排序相关系数。

**Novelty 来源。** Super Agents and Confounders 已经研究贡献不稳定，因此泛泛的 model-dependence 分析不够新。潜在区别是固定预算的集合可替代性、按预算的 transfer regret、不同任务指标间的冲突，以及少量新模型 oracle 查询能否可靠校准部署 selector。没有方法或足够普遍的系统结论时，这更适合作 RQ1 一节，而非单独主会论文。

**最小可行实验。** 同一数据与任务上两个不同架构，每类至少多个可用 checkpoint/种子；做 source→target 零样本、target 重训与少量校准三组。报告 K=2/4/8/16 的 utility、碰撞/失败、尾部退化、bootstrap 区间及选择集合重叠。用 source 的物理特征 selector 与中间 embedding selector 分开，避免把 embedding 维度不兼容误当“任务不泛化”。近最优集合可能不唯一，低重叠不自动表示迁移失败。

**风险。** 已有 2026 归因工作高度重叠；训练新基座太贵；模型之间尺度不同；少量正结果很容易过度宣传泛化。

**SkillFormer 复用。** 现有模型、标签和 selector 作为 source；保留当前场景，在 target 重新计算 utility。标签的指标单位不直接跨模型回归。推荐先做适配性测试，再决定是否需要多模型训练。

**继续条件。** 发现可解释、稳定、影响预算决策的迁移失败，而且小规模校准显著缓解；否则作为 RQ1 的必要泛化检验即可。

### RQ3（有现成 V2X 平台才考虑）：已知本车信息后，如何选择真正新增决策价值的协同消息？

**问题定义。** 给定本车观测 O_ego、已融合消息集合 M 和下游 f_m，在字节预算 B 下选择消息 e；估计 Δcomm(e|O_ego,M)=U(O_ego,M∪{e})−U(O_ego,M)，计入消息时延、关联误差与已覆盖信息。选择单位是 object track / history / feature message，而不是模糊的“agent”。

**Novelty 来源。** Where2comm、CoDriving、Select2Drive、WhisperNet 已覆盖需求条件与规划相关通信；V2X-Graph/V2X-RECT 已覆盖多视角运动信息和冗余。可能的窄区别是按**已接收内容**监督真实下游 marginal utility，并在相同带宽和测量时延下验证冗余/互补效应。仅拼入 V2X flag、TTC 或 AoI feature 不足。

**最小可行实验。** 先在 V2X-Seq/V2X-Traj 的真实多视角轨迹上做 forecasting utility 与带宽曲线，基线包含 confidence、distance、AoI、request-map、独立 learned gain、去重/coverage、集合条件增量。若做 planning claim，则进一步在已有 V2Xverse 或其他可控平台做闭环；至少控制消息丢包/延迟，并按协议实际字节统计含 metadata 的成本。nuPlan 人工遮挡和重复消息只能做预实验，不能当真实 V2X 主证据。

**风险。** 多视角 ID association、地图/坐标与数据格式耗时；融合网络重新训练；计算预算和带宽双约束使归因复杂；平台复现成本明显高于 RQ1。

**SkillFormer 复用。** 可复用 ego utility evaluator、候选物理对象特征和排序训练代码；新增消息、融合与通信统计接口。旧“选哪辆车”的标签不等于“买哪条额外消息”的标签。

**继续条件。** 在学期早期已能运行真实多视角 baseline，且 duplicate-aware 简单方法之外仍有 oracle gap。若两周内仍未跑通该平台，应收缩到 RQ1。

## 6. 为什么暂不推荐把真正合作博弈作为主线

有价值的课题可以是：“在通信/求解预算限制下，ego 应选择谁联合协商，才能在碰撞约束下改善双方行驶代价？”但它要求反应式其他车辆、可执行动作/承诺、伙伴选择成本、对方不合作时的 fallback、双方收益，以及对 full coordination、nearest partner、conflict partner、无通信的对照。

普通 nuPlan logged replay 中其他车的未来不因 ego 协商而改变；即使使用 reactive baseline，也不能因此声称存在协议合作。要么采用有双方控制的轻量两车 simulator，要么接入现成联合规划系统。现有单车输入 selector 可作计算入口，但大部分监督与评价要重建。对于一个交换学期，这是另开课题，而不是当前路线的小扩展。

如果 Jerry 希望保留合作启发，可将其写作后续问题，不要让当前论文同时承担 selector、V2X 融合、博弈求解和多车协商四项开发。

## 7. 最低可信实验协议

- **划分先于标签。** 按 log/时间/场景来源划分 train/val/test，避免同一驾驶片段的相邻窗口分到两侧；在 test 上生成 oracle 只为评估，不能调 selector。
- **固定世界、只删信息。** 被屏蔽的车仍参与碰撞与闭环动力学。明确选取发生在编码前还是后；从包含所有 agent 的交互 embedding 再做 mask，可能泄露已丢弃信息并掩盖实际成本。
- **控制遮挡和 OOD。** 保持正确 padding/valid mask；报告基座是否在训练时见过稀疏上下文；将“mask-adapted base”与原 frozen base 分开，不把基座重新训练收益算作 selector 收益。
- **控制噪声。** 对随机 diffusion/闭环 rollout 用共同随机数比较两集合；重复评估，记录收益容差。不能仅靠标签正负来声称真实改进。
- **独立评估预算和选择开销。** 报告有效 agent 数、selector 时间、编码/解码时间、总 wall-clock、p50/p95、内存。零 mask 但保持 dense tensor 通常不自动加速；高成本全场景 selector 可能抵消 pruning。
- **效用指标与安全分开。** 预测用 NLL/校准、minADE/minFDE、MR 和交互子集；规划用碰撞、进度、舒适、规则与官方闭环指标。不能以输出变化大小或 imitation L2 自动替代安全/效用。
- **报告尾部和场景差异。** 总体均值、交互场景分组、最坏分位数、失败案例一起报告。接近零碰撞时扩大样本；100 场景不能支持“安全不下降”的普遍结论。
- **基线要同成本。** 距离、路径/TTC、独立排序、LOO/Shapley、去冗余、sequential selection、swap local search、oracle 分开列；oracle 调用预算与部署预算不同，不能把真值 oracle 的成绩称为可部署收益。

## 8. 一个学期的执行顺序（以 14 周为假设）

| 时间 | 交付 | 决策 |
|---|---|---|
| 第 1–2 周 | gain/mask 审计；100 场景小池集合与 swap oracle；复核 RDAR/BeTop/IMPACT/Super Agents | 若没有实际集合决策缺口，停止扩展 selector；与导师重新定题 |
| 第 3–4 周 | 第二个同任务冻结基座运行；统一预算、指标与日志划分 | 若只能在单一基座成立，收缩 claims；不得称架构通用 |
| 第 5–7 周 | 集合条件 scorer、独立/去冗余/顺序基线；计入完整成本 | 若学习器未超过强简单基线，不继续堆 feature |
| 第 8–10 周 | 扩大独立测试；必要闭环；噪声/OOD/交互类型分析 | 确定方法贡献还是诊断/benchmark 贡献 |
| 第 11–12 周 | 种子、置信区间、失败边界、复现材料 | 先保证证据，再选择投稿层级 |
| 第 13–14 周 | 完成初稿与导师评阅 | 明确目标 venue 后重新核查征稿与截止时间 |

这里的可行性是工作量判断，不是录用预测。若只有单模型开环增益，更适合较小范围的实验报告或 workshop；若有明确任务、强基线、跨架构、实际效率及闭环证据，才有更有力的机器人/自动驾驶会议或期刊投稿基础。nuPlan mini 可做机制诊断，但其子集规模和交互分布不足以独自支撑泛化结论。

建议与 Jerry 讨论时采用这一问题表述：**“我们不把某个 agent 的重要性当成静态属性，而研究冻结下游模型在固定输入容量下，当前集合中信息的替代与互补，检验独立排名的失效范围，并尝试用廉价条件收益估计弥补它。”** 如果前两周的 oracle 实验不支持这句话，就应改题。

## 9. 核心文献对比表

下面的局限/缺口与‘和当前路线关系’均为本报告的研究判断，不表示作者自述。是否 model-specific 描述评价范围与集成方式，不是简单的是/否：效用可以依赖模型，而方法设计仍可跨架构复用。**“跨模型可复用方法”与“同一个训练好的 selector 零样本迁移”是两项不同 claims。**

发表元数据的关键修正：CausalAgents 正式 venue 是 ICRA 2024（2022 初稿）；ASPILin 最新题名对应 IROS 2025；IMPACT 为 RA-L 2026 期次（2025 在线）；CoDriving 为 TPAMI 2025；Select2Drive 为 T-ITS 2025。RDAR 已确认 NeurIPS 2025 workshop，不能据 OpenReview 投稿页推断 ICLR 2026 主会录用。

<!-- FULL_TABLE -->

## 10. 检索边界与使用建议

重点检索词包括 agent relevance/prioritization/selection、conditional behavior prediction、interaction pruning、fixed-budget/top-k、Shapley/coalition/marginal contribution、set/swap conditional、cooperative forecasting、planning-oriented communication、V2X redundancy、dynamic/coalitional games。发现直接竞争工作后沿其参考文献补充经典先例，并复核 2025–2026 新工作。

正式 venue 以作者/会议/出版社证据为准，arXiv 初稿年份不直接等于发表年份。部分网页受抓取限制，表内注明只核查摘要或未复核 split 的项目；没有把聚合网站生成的总结当方法证据。没有逐篇复现，也未查询所有专利或所有 workshop。B 的潜在空缺应在确定实现前，进一步对最接近工作做 full-text related-work 和引用追踪；当前能够确定的是已有先例，不能确定的是‘首次’。

优先精读顺序：R09 RDAR → P08 BeTop → P09 IMPACT → R03/R10 Shapley 归因 → R02 条件交互 → R04/R07 因果/间接作用。若选择 V2X，再读 C02/C06/C07/C09，并比较 C04/C08 的多视角冗余。其余预测器用来选择合理第二基座，不必为了凑文献数量逐个重训。
