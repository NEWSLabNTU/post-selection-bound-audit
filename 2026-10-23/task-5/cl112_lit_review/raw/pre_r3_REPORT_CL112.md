# CL112 文献缺口审计：81项规模停止报告

A 级去重候选81项，全文已读20篇、待核实61项；用户新增F7两组各2篇B级，共4篇，均不计入A/80。按用户更新的规模停止条件停止继续检索/阅读，保留未完成事项，不宣称审计完成或检索收敛。

v2 SHA-256重新核验：`1eb8362c88276ae9170aa4b7ba4a722bb6389ffd7accefdd195b703bd0465b48`，与用户给定值一致；原始prompt未修改。40篇旧上限已按用户指示取消，0.2只控制访问问题。停止依据是随后更新的A>80规模规则，不是可选平台拒绝。

## 已完成与未完成

- 18篇可明确定位的第2节种子全部完成正文、方法、实验和所提供附录阅读；另完成FAT和WTA/GMM两篇Rethinking消歧候选，共20篇A全文。
- A级去重候选81项，待核实61项。包含两项Zenodo软件记录对应的论文线索，书目身份未确认；不冒称81篇已出版或81篇已读。
- 新增F7：算法选择2篇、动态分类器/集成选择2篇B级；读摘要及实验设定/相关定义，未读全文。出版方403项仅使用可公开索引的摘要/实验片段。
- 原协议84次请求已执行：28 arXiv、28 OpenAlex、28网页；API返回1209条（含重复），不是独立论文总数。新增F7另有2 arXiv、2 S2失败后2 OpenAlex及定向网页/书目查询。
- F1–F5 API题名筛查与部分摘要审查已有记录；F6/F7原分面及网页结果未全面人工核查。第一轮引用链只完成部分；不满足连续两轮无新增。
- 全部A项及一句纳入理由、优先级、阅读状态、当前最高等级见A_READING_PROGRESS.md；全部81行也列入CLAIM_OVERLAP_MATRIX.md。未读项留待判，不强填方法或结论。
- P2未读完，因此用户指定的P1/P2完成后中间报告里程碑尚未到达。已提前保存INTERIM_RED_FLAGS.md作为规模停止快照；未继续P3全文阅读。P1中ProxySPEX虽属其他领域，仍依指定种子优先阅读。

| 分面 | 原查询组数 | arXiv返回 | OpenAlex返回 | 网页查询 | 状态 |
|---|---:|---:|---:|---:|---|
| F1 | 4 | 20 | 120 | 4 | API题名已查看、摘要部分深筛 |
| F2 | 4 | 69 | 120 | 4 | API题名已查看、摘要部分深筛 |
| F3 | 4 | 39 | 120 | 4 | API题名已查看、摘要部分深筛 |
| F4 | 4 | 41 | 120 | 4 | API题名已查看、摘要部分深筛 |
| F5 | 4 | 31 | 120 | 4 | API题名已查看、摘要部分深筛 |
| F6 | 4 | 100 | 120 | 4 | 未全面人工筛查 |
| F7 | 4 | 69 | 120 | 4 | 未全面人工筛查 |

## 当前证据能支持什么

已确认的核心高度重叠：Selective Social-Interaction的单删oracle/学习删减；Dynamic Model Selection的ORR；FAT同候选集oracle/selector对照；RDAR冻结驾驶策略后学习筛选并比较随机；Curb Your Attention关于忽略社交造成伪鲁棒性的解释。它们均不等于整个CL112设定完全相同。

四篇新增B级将C2宽泛范式追溯到成熟算法选择和动态分类器/集成选择背景，特别是ASlib的SBS/VBS closed gap。不能将“oracle上限 vs 可部署选择器”本身写成新范式。

**已认证未覆盖缺口：0项。** 未读61项和引用链未收敛阻止了排他性结论；报告只保留已读工作的具体差异和待核风险，不提出新方法或实验方案。

## 最不确定的三处判断

1. **两项近似同题Zenodo线索的身份和真实覆盖。** Model-aware摘要接近冻结输入选择/oracle，CauseGuard接近诊断/分组推断；公开记录却是禁运软件，论文全文未取得。两项不因无法阅读而降B，但不能当作已证实结果。
2. **指定Rethinking究竟是哪篇。** 官方ECCV名单与GMM候选对应；FAT内容覆盖宽泛C2但会议身份未证实。两篇均已读，仍不能拼合线索作唯一认定；结论是“未找到满足全部线索的确切目标”。
3. **剩余候选对C1–C6边界的收缩程度。** KnowMTP、输入选择/插入删除检验、选择有效推断与预登记诊断等未读；因此固定K单换、F_excess和封存车日协议都不能认证为无人覆盖。

## 平台限制与程序记录

arXiv和OpenAlex必需访问通过。S2关键词429后回退OpenAlex，部分引用方向仍待兜底；ACM403、S2网页202空响应、Google Scholar转sgsync、特定OpenReview403/browser verification均已记录。Springer订阅预览、ScienceDirect直开403及Zenodo禁运未绕过。CVF与作者原稿正常取得若干全文。检索日志首页为完整访问探测表。

CaDeT错配DOI及null引用响应、Zenodo配对查询脚本异常、未完成筛查和额外查询词记录缺失均保留在SEARCH_LOG/UNVERIFIED，未把失败当零结果。所有产出、脚本和下载仅在cl112_lit_review下；未安装包、使用凭据或连接实验服务器。

## A级完整清单及逐篇纳入理由

| # | 题目 | 年份 | 优先级/状态 | 纳入理由 |
|---:|---|---|---|---|
| 1 | [Agent Prioritization for Autonomous Navigation](https://arxiv.org/abs/1909.08792) | 2019（预印本） | P2：待读：PDF已取得，未完成全文审读 | C2/C4：根据昂贵的离线 planner 重要度监督学习实时 agent 排序，需核对留出选择收益与 oracle 的区别。 |
| 2 | [Identifying Driver Interactions via Conditional Behavior Prediction](https://arxiv.org/abs/2104.09959) | 2021 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 3 | [RAIN: Reinforced Hybrid Attention Inference Network for Motion Forecasting](https://arxiv.org/abs/2108.01316) | 2021（预印本） | P2：待读：PDF已取得，未完成全文审读 | C2/C4：学习硬/软混合 attention 选择关键输入，需核对冻结、随机删除及上限比较。 |
| 4 | [You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction](https://arxiv.org/abs/2110.05304) | 2021 预印本；ICLR 年份待出版方进一步核对 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 5 | [Importance is in your attention: agent importance prediction for autonomous driving](https://arxiv.org/abs/2204.09121) | 2022（预印本） | P2：待读：PDF已取得，未完成全文审读 | C1/C5：nuPlan agent 重要度与移除影响，需核对误差变化、排序及因果/敏感性区别。 |
| 6 | [CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships](https://arxiv.org/abs/2207.03586) | 2022 预印本；正式年份未以出版方核定 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 7 | [Learning to Maximize Mutual Information for Dynamic Feature Selection](https://arxiv.org/abs/2301.00557) | 2023（预印本） | P3：待读：PDF已取得，未完成全文审读 | F7/C2：动态特征选择、oracle 数据分布访问与学习策略之间的差别，不能仅凭摘要排除。 |
| 8 | [SIMMF: Semantics-aware Interactive Multiagent Motion Forecasting for Autonomous Vehicle Driving](https://arxiv.org/abs/2306.14941) | 2023；实读 v2 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 9 | [Tracing the Influence of Predecessors on Trajectory Prediction](https://arxiv.org/abs/2308.05634) | 2023（预印本） | P2：待读：PDF已取得，未完成全文审读 | C2：从同场景邻居选择 predecessor 引导预测，需核对候选预算、决策时信息及选择收益。 |
| 10 | [Object Importance Estimation using Counterfactual Reasoning for Intelligent Driving](https://arxiv.org/abs/2312.02467) | 2023；实读 v2 (2024) | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 11 | [Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](https://arxiv.org/abs/2405.13152) | 2024 预印本，实读 2025-06-28 v5 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 12 | [Snapshot: Towards Application-centered Models for Pedestrian Trajectory Prediction in Urban Traffic Environments](https://arxiv.org/abs/2409.01971) | 2024 预印本／2025 WACVW | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 13 | [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](https://arxiv.org/abs/2410.07191) | 2024；实读 v2 (2025) | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 14 | [Scene-Aware Explainable Multimodal Trajectory Prediction](https://arxiv.org/abs/2410.16795) | 2024（预印本） | P2：待读：PDF已取得，未完成全文审读 | C1/C5：以 Shapley 量化场景输入贡献，需核对扰动范围和性能诊断。 |
| 15 | [Co-MTP: A Cooperative Trajectory Prediction Framework with Multi-Temporal Fusion for Autonomous Driving](https://arxiv.org/abs/2502.16589) | 2025；实读 v3 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 16 | [IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming](https://arxiv.org/abs/2504.09103) | 2025；实读 v4 (2026) | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 17 | [ProxySPEX: Inference-Efficient Interpretability via Sparse Feature Interactions in LLMs](https://arxiv.org/abs/2505.17495) | 2025；实读v2 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 18 | [Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction](https://arxiv.org/abs/2506.18291) | 2025 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 19 | [RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving](https://arxiv.org/abs/2509.19789) | 2025 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 20 | [Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](https://arxiv.org/abs/2511.00126) | 2025 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 21 | [V2X-RECT: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction](https://arxiv.org/abs/2511.17941) | 2025 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 22 | [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://arxiv.org/abs/2604.03463) | 2026 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 23 | [Not All Agents Matter: From Global Attention Dilution to Risk-Prioritized Game Planning](https://arxiv.org/abs/2604.05449) | 2026（预印本） | P2：待读：PDF已取得，未完成全文审读 | C2/C4：风险优先稀疏 attention 筛选 agent，需核对是否只属改架构，以及删除/随机基线。 |
| 24 | [Rethinking Foundation Model Collaboration: Enhancing Specialized Models through Proxy Task Reasoning](https://arxiv.org/abs/2606.31157) | 2026 | P1：已读：全文、实验和所提供附录已完成 | F7/C2：bounded ProxySelect 在专门预测器输出池上选择，可能覆盖 oracle 与可部署策略的宽泛范式；不是已确认的 ECCV 指定论文。 |
| 25 | [Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration](https://arxiv.org/abs/2607.17531) | 2026（预印本） | P3：待读：PDF已取得，未完成全文审读 | F7/C2/C5：固定候选池下 oracle gap、选择收益及 harm 的直接评估。 |
| 26 | [Opportunity Is Not Realizability: Selection-Valid Diagnostics for Multi-LLM Routing](https://arxiv.org/abs/2608.08265) | 2026（预印本） | P3：待读：PDF已取得，未完成全文审读 | F7/C2/C6：区分 outcome oracle、可实现选择与留出 router，并处理选择后推断。 |
| 27 | [Picking the Right Image to Classify: Reliable-Input Selection in Teledermatology](https://arxiv.org/abs/2608.16198) | 2026（预印本） | P3：待读：PDF已取得，未完成全文审读 | F7/C1/C2：九个冻结分类器的同病例输入图像 oracle 与可部署输入选择器对比。 |
| 28 | [Partition Scores Are Not System Scores: Deployment-Fidelity Gaps in Decomposed Algorithm Selection](https://arxiv.org/abs/2609.13785) | 2026（预印本） | P3：待读：PDF已取得，未完成全文审读 | F7/C2：oracle-style partition 分数与可部署 end-to-end utility 的差距。 |
| 29 | [When Learned Context Planning Fails to Beat Strong Retrieval: A Controlled Study of Planning, Routing, and Reranking for Long-Context QA](https://arxiv.org/abs/2609.26976) | 2026（预印本） | P3：待读：PDF已取得，未完成全文审读 | F7/C2/C6：有限上下文输入选择、oracle gap、无泄漏 router 与 untouched test 比较。 |
| 30 | [CaDeT: a Causal Disentanglement Approach for Robust Trajectory Prediction in Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/papers/Pourkeshavarz_CaDeT_a_Causal_Disentanglement_Approach_for_Robust_Trajectory_Prediction_in_CVPR_2024_paper.pdf) | 2024 | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 31 | [Load-Aware Agent Selection via Delay Prediction in V2X Cooperative Perception](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf) | 2026（作者稿） | P1：已读：全文、实验和所提供附录已完成 | 第 2 节指定种子，必须全文复核。 |
| 32 | [Interpretable Trajectory Prediction for Autonomous Vehicles via Counterfactual Responsibility](https://doi.org/10.1109/IROS55552.2023.10341712) | 2023（API 年份） | P2：待读：全文未取得或未完成获取流程 | C1/C5：反事实责任量度与已有预测器的模块化结合，需查清是否含输入扰动收益及排序。 |
| 33 | [Enhancing pedestrian trajectory prediction with dynamic interaction pruning and dual-path encoding](https://doi.org/10.1007/s13042-025-02973-7) | 2026（API 年份） | P2：待读：全文未取得或未完成获取流程 | C2/C4：基于每个观测时刻的规则剪枝和动态交互，可能与历史输入选择部分重叠。 |
| 34 | [PlanT: Explainable Planning Transformers via Object-Level Representations](https://arxiv.org/abs/2210.14222) | 2022（API 年份） | P2：待读：全文未取得或未完成获取流程 | C2/C4：规划器关注相关对象的量化评估，需核对删减/选择基线；不能仅因是规划就排除。 |
| 35 | [Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis](https://arxiv.org/abs/2606.10688) | 2026（API 年份） | P2：待读：全文未取得或未完成获取流程 | C2/C4：反事实自监督得到实时 relevance 模型，需核对真实决策收益和输入筛选。 |
| 36 | [Deletion and Insertion Tests in Regression Models](https://arxiv.org/abs/2205.12423) | 2022（API 年份） | P3：待读：全文未取得或未完成获取流程 | C3/C4：删除—插入检验及随机排序 AUC 精确期望，可能覆盖随机对照的数学子主张。 |
| 37 | [Contextual Reliability: When Different Features Matter in Different Contexts](https://arxiv.org/abs/2307.10026) | 2023（API 年份） | P3：待读：全文未取得或未完成获取流程 | C2：按上下文先预测可靠特征再训练预测器，需区分可部署特征筛选及 oracle 信息。 |
| 38 | [Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift](https://arxiv.org/abs/2609.22582) | 2026（API 年份） | P3：待读：全文未取得或未完成获取流程 | C5/C6：移除行人/无关光照的诊断与预登记跨域测试，可能覆盖敏感性和评估纪律子主张。 |
| 39 | [Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving](https://arxiv.org/abs/2304.01895) | 2023（API 年份） | P3：待读：全文未取得或未完成获取流程 | C1/C5：扰动输入可能改善预测，且量化不同扰动下误差变化，需全文排除最坏/最好扰动诊断。 |
| 40 | [Multi-agent trajectory prediction with adaptive perception-guided transformers](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/itr2.12502) | 2024 | P2：待读：全文未取得或未完成获取流程 | C2：依速度/旋转调整邻居感受野并与 HiVT 比较；需核对固定预算/冻结与选择效应。 |
| 41 | [KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/CVPRF71909.2026.00099) | 2026 | P2：待读：全文未取得或未完成获取流程 | C1/C2：作者称基于驾驶安全/行为知识重组 MTP 输入；是原生 agent 选择设定的直接风险项。二手摘要的冻结/收益数字尚不采用。 |
| 42 | [Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction](http://arxiv.org/abs/2203.04421v2) | 2022 | P2：待读：全文未取得或未完成获取流程 | C2：用时间平滑先验只关注相关agent，须核对是否有可部署选择与下游收益。 |
| 43 | [Efficient Baselines for Motion Prediction in Autonomous Driving](http://arxiv.org/abs/2309.03387v2) | 2023 | P2：待读：PDF已取得，未完成全文审读 | C2：按运动学约束预筛地图上下文，须读全文核对选择作用，不能因已下载待B而排除。 |
| 44 | [Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling](http://arxiv.org/abs/2605.13646v2) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C5：ego与交互相关agent的因果联合场景建模，须核对选择及扰动检验。 |
| 45 | [SmartRefine: A Scenario-Adaptive Refinement Framework for Efficient Motion Prediction](http://arxiv.org/abs/2403.11492v2) | 2024 | P2：待读：全文未取得或未完成获取流程 | C2：由初步轨迹选择关键上下文并按剩余改善潜力调节，可能覆盖选择与可兑现收益。 |
| 46 | [PSN Game: Game-theoretic Prediction and Planning via a Player Selection Network](https://doi.org/10.65109/nzap5192) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C4：仅用过去轨迹学player选择mask，报告预测准确性和规划安全对基线优势。 |
| 47 | [Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23266552) | 2026 | P2：待读：公开记录是软件且文件禁运；未取得论文全文，书目身份待核 | C1/C2/C4/C5/C6：摘要明确冻结、固定K、LOO蒸馏、验证锁定、穷举子集及recording-level区间，疑似高重叠。 |
| 48 | [CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift](https://doi.org/10.5281/zenodo.23261308) | 2026 | P2：待读：公开记录是软件且文件禁运；未取得论文全文，书目身份待核 | C2/C5/C6：冻结预测器邻居上下文扰动、历史签名、recording分离统计及纠错收益失败，可能覆盖敏感性与可用性差距。 |
| 49 | [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C4/C5：top-k历史窗口选择及选择/未选择窗口删除验证，可能覆盖输入筛选与敏感性子主张。 |
| 50 | [Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction](https://doi.org/10.47001/irjiet/2026.106001) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C4：top-five关键邻居硬选择、物理门控及缺失/损坏输入鲁棒性，直接输入选择风险。 |
| 51 | [PLMT-Net: A Physics-Aware Lightweight Network for Multi-Agent Trajectory Prediction in Interactive Driving Scenarios](https://doi.org/10.3390/drones9120826) | 2025 | P2：待读：全文未取得或未完成获取流程 | C2/C4：约束引导过滤不相关邻居并用物理attention，需核对固定预算和收益对照。 |
| 52 | [Trajectory prediction via proposal guided transformer with out way attention](https://doi.org/10.1038/s41598-025-97244-4) | 2025 | P2：待读：全文未取得或未完成获取流程 | C2/C4：out-way attention允许交互退出，可能构成学习删除/选择竞争策略。 |
| 53 | [Sparse Pedestrian Character Learning for Trajectory Prediction](https://doi.org/10.1109/tmm.2024.3443591) | 2024 | P2：待读：全文未取得或未完成获取流程 | C2/C4：显式去除负面行人上下文特征并有不去除对照，不能仅因不是agent槽位就降B。 |
| 54 | [World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning](https://doi.org/10.48550/arxiv.2607.10630) | 2026 | P2：待读：全文未取得或未完成获取流程 | C1/C5：反事实credit选择稀疏agent攻击联盟、冻结世界模型并分析regret，需核对最好/最坏输入扰动。 |
| 55 | [Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs](https://arxiv.org/abs/2606.26424) | 2026 | P1：已读：全文、实验和所提供附录已完成 | 第2节Rethinking种子消歧候选，必须全文核对后才能排除；此前未列A计数，现补入。 |
| 56 | [Human Trajectory Prediction via Counterfactual Analysis](http://arxiv.org/abs/2107.14202v1) | 2021 | P2：待读：全文未取得或未完成获取流程 | C1/C2：反事实切断轨迹/环境线索并作为plug-and-play模块，需全文区分输入干预与训练去混杂。 |
| 57 | [SocialCircle+: Learning the Angle-based Conditioned Interaction Representation for Pedestrian Trajectory Prediction](http://arxiv.org/abs/2409.14984v1) | 2024 | P2：待读：全文未取得或未完成获取流程 | C1/C5：明确做社交/物理上下文反事实干预检验，需核对删除、替换与预测响应。 |
| 58 | [Learning Adaptive Neighborhoods for Graph Neural Networks](http://arxiv.org/abs/2307.09065v1) | 2023 | P2：待读：全文未取得或未完成获取流程 | C2/C4：每节点学习选择邻居及邻域大小，并在轨迹任务验证；需读硬选集与预算对照。 |
| 59 | [Soft Attention: Does it Actually Help to Learn Social Interactions in Pedestrian Trajectory Prediction?](http://arxiv.org/abs/2106.15321v1) | 2021 | P2：待读：全文未取得或未完成获取流程 | C4/C5：随机噪声替代社交输入和L0门控剪掉交互组件，直接检验删除无损与社会信息无用解释。 |
| 60 | [Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations](http://arxiv.org/abs/2312.04540v2) | 2023 | P2：待读：全文未取得或未完成获取流程 | C5：直接质疑非因果agent鲁棒性指标，比较非因果扰动与间接因果作用，可能覆盖敏感性解释。 |
| 61 | [Towards explainable motion prediction using heterogeneous graph representations](https://doi.org/10.1016/j.trc.2023.104405) | 2023 | P2：待读：全文未取得或未完成获取流程 | C1/C3/C5：明确mask场景元素、增加/移除agent与改轨迹；需核对删除和插入是否已分解。 |
| 62 | [DRIV-EX: Counterfactual Explanations for Driving LLMs](https://doi.org/10.18653/v1/2026.findings-acl.1152) | 2026 | P3：待读：全文未取得或未完成获取流程 | C1/C5：驾驶LLM的最小语义反事实输入编辑诊断，可能部分覆盖上下文扰动与真实决策关系。 |
| 63 | [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://doi.org/10.48550/arxiv.2603.21104) | 2026 | P2：待读：全文未取得或未完成获取流程 | C1/C2/C5：选择因果关键agent后进行最小反事实干预，需核对选择准则与最坏结果。 |
| 64 | [EdgeVTP: Exploration of Latency-efficient Trajectory Prediction for Edge-based Embedded Vision Applications](https://doi.org/10.48550/arxiv.2604.16783) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2：明确硬邻居上限限制交互复杂度，并评估预测性能，需核对具体选择与基线。 |
| 65 | [Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction](http://arxiv.org/abs/2609.25942v1) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C3：冻结host并固定集合大小、从临时候选银行替换冗余条目；虽为输出假设，仍需全文核对收益分解与历史信息限制。 |
| 66 | [Learning When to Listen: Gated Affect Fusion for Human Motion Prediction](http://arxiv.org/abs/2607.00296v1) | 2026 | P3：待读：全文未取得或未完成获取流程 | C4/C5：学习门控与无上下文基线及打乱/随机上下文比较，可部分覆盖学习删除和无关敏感性解释。 |
| 67 | [Efficient Dense Crowd Trajectory Prediction Via Dynamic Clustering](http://arxiv.org/abs/2603.18166v2) | 2026 | P2：待读：全文未取得或未完成获取流程 | C1/C2：聚类质心替代现有预测器的行人输入，可能构成可部署输入替换/压缩先例。 |
| 68 | [An Interpretable and Edge Deployable Spatio-Temporal Trajectory Prediction for Autonomous Driving](https://doi.org/10.3390/s26154692) | 2026 | P2：待读：全文未取得或未完成获取流程 | C1/C5：明确报告interaction-aware perturbation和graph复杂度削减，需核对邻居删除与敏感性实验。 |
| 69 | [FJMP: Factorized Joint Multi-Agent Motion Prediction over Learned Directed Acyclic Interaction Graphs](https://doi.org/10.1109/cvpr52729.2023.01321) | 2023 | P2：待读：全文未取得或未完成获取流程 | C2/C4：学习稀疏agent交互图并剪为DAG，需核对选择/剪枝收益及训练/推理边界。 |
| 70 | [FastDriveVLA: Efficient End-to-End Driving via Plug-and-Play Reconstruction-based Token Pruning](https://doi.org/10.48550/arxiv.2507.23318) | 2025 | P2：待读：全文未取得或未完成获取流程 | C2/C4：训练可迁移的plug-and-play视觉token剪枝器，驾驶场景比较不同保留预算，可能已有部署选择收益。 |
| 71 | [Efficient Transformer-based 3D Object Detection with Dynamic Token Halting](https://doi.org/10.1109/iccv51070.2023.00775) | 2023 | P2：待读：全文未取得或未完成获取流程 | C2/C4：学习动态停止token并回收被停止特征，需全文核对删除与恢复的信息收益和基线。 |
| 72 | [SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection](https://doi.org/10.48550/arxiv.2605.14110) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C3：联合选择图像token和3D对象query并保存被滤特征待再激活，需核对预算/补回对照。 |
| 73 | [Revisiting Token Compression for Accelerating ViT-based Sparse Multi-View 3D Object Detectors](https://doi.org/10.48550/arxiv.2604.14563) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C3：驾驶3D感知按语义选patch并注入细节，比较pruning/merging，需核对选择信息与随机对照。 |
| 74 | [Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models](https://doi.org/10.48550/arxiv.2610.40935) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C4/C5：摘要明确随机删75%token优于全量，再以传感器几何选择；直接涉及删除收益与无关上下文敏感性。 |
| 75 | [Downstream-Aware Context Selection for Online In-Context Reinforcement Learning](https://doi.org/10.48550/arxiv.2609.33166) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C4/C6：不更新LLM参数、预测删历史的下游影响以决定保留顺序，在留出驾驶场景评估，需核对选择收益与评估隔离。 |
| 76 | [Who2com: Collaborative Perception via Learnable Handshake Communication](http://arxiv.org/abs/2003.09575v1) | 2020 | P3：待读：PDF已取得，未完成全文审读 | C2/C4：学习谁可提供有用上下文并在带宽约束下决定连接对象；是输入来源选择先例，原临时B候选现升A全文核对。 |
| 77 | [When2com: Multi-Agent Perception via Communication Graph Grouping](http://arxiv.org/abs/2006.00176v2) | 2020 | P2：待读：PDF已取得，未完成全文审读 | C2/C4：同时学习通信分组和不通信决策，可能覆盖选择/弃权收益；原临时B候选现升A。 |
| 78 | [SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data](http://arxiv.org/abs/2609.32863v1) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2：车辆候选集合上自适应选择协作者，以性能和带宽权衡评价，需核对预算、公平基线及最优上限。 |
| 79 | [Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps](http://arxiv.org/abs/2209.12836v1) | 2022 | P2：待读：PDF已取得，未完成全文审读 | C2/C4：在驾驶数据根据空间confidence动态选择共享上下文区域并评估预算收益；原临时B候选现升A。 |
| 80 | [HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems](http://arxiv.org/abs/2607.00191v1) | 2026 | P2：待读：全文未取得或未完成获取流程 | C2/C4：动态选择有用传感器特征与融合方式，需核对预算下学习选择和删特征收益。 |
| 81 | [Select2Col: Leveraging Spatial-Temporal Importance of Semantic Information for Efficient Collaborative Perception](https://doi.org/10.1109/tvt.2024.3390414) | 2024 | P2：待读：全文未取得或未完成获取流程 | C2/C4：GNN估计协作者信息重要性，明确排除可能有负面影响的协作者，可能覆盖学习删除相对不删的收益。 |

## 交付文件

原协议七文件均已更新；另附A_READING_PROGRESS.md、INTERIM_RED_FLAGS.md与原始证据。七文件SHA-256保存在DELIVERY_SHA256.md，并在交回消息列出。停止时未完成事项属于本次规模停止的明确边界，不声称整项审计完成。
