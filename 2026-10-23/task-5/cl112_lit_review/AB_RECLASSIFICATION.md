# A/B重新分级表

**最终交付，保留未核实项；未达到收敛。** A级55项：49篇全文及所提供附录已读，2篇正文已读但补充未取得，4项未取得全文；B级52项：49项直接阅读摘要及实验设定，2项仅出版方公开摘要/设定片段，1项仅摘要所述实验范围、详细设定未取得。两项Zenodo记录仍是书目身份未确认的风险候选，不能称55篇均已核实发表。

按用户最终裁定：A上限60；保留原已读20篇和既有A级；新增A只收轨迹预测的输入agent动作，且有冻结模型/输入oracle或事后最优/随机选择对照之一。#37直接agent删除与随机删除增强，升回A。最后一轮仅从已核实高度重叠的7篇出发；不追查#47/#48/#32，不从新增论文继续滚雪球。C2宽泛范式与C6评估纪律不再主张新颖性。

原已读20篇全部保留；旧81项在收窄时31项降B，#37本轮因直接agent删除/随机删除对照升回A，因此旧81项最终51A/30B；另AdvDO及三项末轮新增A、四篇F7基础B和18项末轮/补筛B。

|原编号|题目、年份|级别|逐项理由|阅读状态|
|---|---|---|---|---|
|1|[Agent Prioritization for Autonomous Navigation](https://arxiv.org/abs/1909.08792)；2019（预印本）|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：根据昂贵的离线 planner 重要度监督学习实时 agent 排序，需核对留出选择收益与 oracle 的区别。|全文及所提供附录已读|
|2|[Identifying Driver Interactions via Conditional Behavior Prediction](https://arxiv.org/abs/2104.09959)；2021|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|3|[RAIN: Reinforced Hybrid Attention Inference Network for Motion Forecasting](https://arxiv.org/abs/2108.01316)；2021（预印本）|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：学习硬/软混合 attention 选择关键输入，需核对冻结、随机删除及上限比较。|全文及所提供附录已读|
|4|[You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction](https://arxiv.org/abs/2110.05304)；2021 预印本；ICLR 年份待出版方进一步核对|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|5|[Importance is in your attention: agent importance prediction for autonomous driving](https://arxiv.org/abs/2204.09121)；2022（预印本）|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C1/C5：nuPlan agent 重要度与移除影响，需核对误差变化、排序及因果/敏感性区别。|全文及所提供附录已读|
|6|[CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships](https://arxiv.org/abs/2207.03586)；2022 预印本；正式年份未以出版方核定|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|7|[Learning to Maximize Mutual Information for Dynamic Feature Selection](https://arxiv.org/abs/2301.00557)；2023（预印本）|B|选择动态特征而非输入 agent；按新范围降为 B。|仅读摘要与实验设定；非全文|
|8|[SIMMF: Semantics-aware Interactive Multiagent Motion Forecasting for Autonomous Vehicle Driving](https://arxiv.org/abs/2306.14941)；2023；实读 v2|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|9|[Tracing the Influence of Predecessors on Trajectory Prediction](https://arxiv.org/abs/2308.05634)；2023（预印本）|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2：从同场景邻居选择 predecessor 引导预测，需核对候选预算、决策时信息及选择收益。|全文及所提供附录已读|
|10|[Object Importance Estimation using Counterfactual Reasoning for Intelligent Driving](https://arxiv.org/abs/2312.02467)；2023；实读 v2 (2024)|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|11|[Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](https://arxiv.org/abs/2405.13152)；2024 预印本，实读 2025-06-28 v5|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|12|[Snapshot: Towards Application-centered Models for Pedestrian Trajectory Prediction in Urban Traffic Environments](https://arxiv.org/abs/2409.01971)；2024 预印本／2025 WACVW|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|13|[Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](https://arxiv.org/abs/2410.07191)；2024；实读 v2 (2025)|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|14|[Scene-Aware Explainable Multimodal Trajectory Prediction](https://arxiv.org/abs/2410.16795)；2024（预印本）|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C1/C5：以 Shapley 量化场景输入贡献，需核对扰动范围和性能诊断。|全文及所提供附录已读|
|15|[Co-MTP: A Cooperative Trajectory Prediction Framework with Multi-Temporal Fusion for Autonomous Driving](https://arxiv.org/abs/2502.16589)；2025；实读 v3|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|16|[IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming](https://arxiv.org/abs/2504.09103)；2025；实读 v4 (2026)|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|17|[ProxySPEX: Inference-Efficient Interpretability via Sparse Feature Interactions in LLMs](https://arxiv.org/abs/2505.17495)；2025；实读v2|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|18|[Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction](https://arxiv.org/abs/2506.18291)；2025|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|19|[RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving](https://arxiv.org/abs/2509.19789)；2025|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|20|[Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](https://arxiv.org/abs/2511.00126)；2025|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|21|[V2X-RECT: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction](https://arxiv.org/abs/2511.17941)；2025|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|22|[Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://arxiv.org/abs/2604.03463)；2026|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|23|[Not All Agents Matter: From Global Attention Dilution to Risk-Prioritized Game Planning](https://arxiv.org/abs/2604.05449)；2026（预印本）|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：风险优先稀疏 attention 筛选 agent，需核对是否只属改架构，以及删除/随机基线。|正文已读；补充未取得，深度未完成|
|24|[Rethinking Foundation Model Collaboration: Enhancing Specialized Models through Proxy Task Reasoning](https://arxiv.org/abs/2606.31157)；2026|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|25|[Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration](https://arxiv.org/abs/2607.17531)；2026（预印本）|B|跨领域 oracle fidelity，C2 宽泛范式不再主张新颖性。|仅读摘要与实验设定；非全文|
|26|[Opportunity Is Not Realizability: Selection-Valid Diagnostics for Multi-LLM Routing](https://arxiv.org/abs/2608.08265)；2026（预印本）|B|跨领域机会分解与选择上限，非预测输入 agent 选择。|仅读摘要与实验设定；非全文|
|27|[Picking the Right Image to Classify: Reliable-Input Selection in Teledermatology](https://arxiv.org/abs/2608.16198)；2026（预印本）|B|图像输入选择，非轨迹预测或驾驶输入 agent。|仅读摘要与实验设定；非全文|
|28|[Partition Scores Are Not System Scores: Deployment-Fidelity Gaps in Decomposed Algorithm Selection](https://arxiv.org/abs/2609.13785)；2026（预印本）|B|跨领域分区选择推断，非轨迹输入 agent。|仅读摘要与实验设定；非全文|
|29|[When Learned Context Planning Fails to Beat Strong Retrieval: A Controlled Study of Planning, Routing, and Reranking for Long-Context QA](https://arxiv.org/abs/2609.26976)；2026（预印本）|B|上下文规划/选择的跨领域范式，非驾驶输入 agent。|仅读摘要与实验设定；非全文|
|30|[CaDeT: a Causal Disentanglement Approach for Robust Trajectory Prediction in Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/papers/Pourkeshavarz_CaDeT_a_Causal_Disentanglement_Approach_for_Robust_Trajectory_Prediction_in_CVPR_2024_paper.pdf)；2024|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|31|[Load-Aware Agent Selection via Delay Prediction in V2X Cooperative Perception](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf)；2026（作者稿）|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|32|[Interpretable Trajectory Prediction for Autonomous Vehicles via Counterfactual Responsibility](https://doi.org/10.1109/IROS55552.2023.10341712)；2023（API 年份）|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C1/C5：反事实责任量度与已有预测器的模块化结合，需查清是否含输入扰动收益及排序。|全文未取得；保留A，不作全文排除|
|33|[Enhancing pedestrian trajectory prediction with dynamic interaction pruning and dual-path encoding](https://doi.org/10.1007/s13042-025-02973-7)；2026（API 年份）|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：基于每个观测时刻的规则剪枝和动态交互，可能与历史输入选择部分重叠。|全文未取得；保留A，不作全文排除|
|34|[PlanT: Explainable Planning Transformers via Object-Level Representations](https://arxiv.org/abs/2210.14222)；2022（API 年份）|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：规划器关注相关对象的量化评估，需核对删减/选择基线；不能仅因是规划就排除。|全文及所提供附录已读|
|35|[Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis](https://arxiv.org/abs/2606.10688)；2026|A|保留 A：用户优先项，已完成全文及附录；C2/C4：反事实自监督得到实时 relevance 模型，需核对真实决策收益和输入筛选。|全文及所提供附录已读|
|36|[Deletion and Insertion Tests in Regression Models](https://arxiv.org/abs/2205.12423)；2022（API 年份）|B|解释方法的通用删除/插入检验，按用户指定跨领域 B 范围。|仅读摘要与实验设定；非全文|
|37|[Contextual Reliability: When Different Features Matter in Different Contexts](https://arxiv.org/abs/2307.10026)；2023（API 年份）|A|B摘要与§6.3/附录D显示WOMD直接删除输入agent，且有随机删除训练增强对照，按用户规则升回A。|全文及所提供附录已读|
|38|[Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift](https://arxiv.org/abs/2609.22582)；2026（API 年份）|B|评估纪律/鲁棒性基准；C6 不再主张新颖性。|仅读摘要与实验设定；非全文|
|39|[Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving](https://arxiv.org/abs/2304.01895)；2023（API 年份）|A|§3.3 在道路使用者预测中裁剪历史观察并扰动目标朝向，保守保留为输入 agent 扰动 A。|全文及所提供附录已读|
|40|[Multi-agent trajectory prediction with adaptive perception-guided transformers](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/itr2.12502)；2024|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2：依速度/旋转调整邻居感受野并与 HiVT 比较；需核对固定预算/冻结与选择效应。|全文及所提供附录已读|
|41|[KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html)；2026|A|保留 A：用户优先项，已完成全文及附录；C1/C2：作者称基于驾驶安全/行为知识重组 MTP 输入；是原生 agent 选择设定的直接风险项。二手摘要的冻结/收益数字尚不采用。|全文及所提供附录已读|
|42|[Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction](http://arxiv.org/abs/2203.04421v2)；2022|B|§III/IV 为全连接邻居软注意力与时间平滑，无实际 agent 筛除或门控；稀疏图仅列未来工作。|仅读摘要与实验设定；非全文|
|43|[Efficient Baselines for Motion Prediction in Autonomous Driving](http://arxiv.org/abs/2309.03387v2)；2023|B|§III/IV 主要选择地图中心线、社交为全连接；训练随机点增强不等于以 agent 为对象的选择/反事实诊断，降 B。|仅读摘要与实验设定；非全文|
|44|[Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling](http://arxiv.org/abs/2605.13646v2)；2026|B|§3.2 Eq.2–4 的选择限定训练监督目标；未选 agent 仍有边际监督，非输入 agent 筛除。|仅读摘要与实验设定；非全文|
|45|[SmartRefine: A Scenario-Adaptive Refinement Framework for Efficient Motion Prediction](http://arxiv.org/abs/2403.11492v2)；2024|A|§3.1–3.2.1/Fig.1 将附近 agent 与地图纳入 context，并以自适应半径检索，保留输入 agent 裁剪 A。|全文及所提供附录已读|
|46|[A Player Selection Network for Scalable Game-Theoretic Prediction and Planning (PSN Game)](https://arxiv.org/abs/2505.00213)；2025首版；2026 v3|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：仅用过去轨迹学player选择mask，报告预测准确性和规划安全对基线优势。|全文及所提供附录已读|
|47|[Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23266552)；2026|A|摘要描述冻结预测器的邻居选择与消融蒸馏，属于直接风险；仅软件禁运记录也保留待核 A。|全文未取得；保留A，不作全文排除|
|48|[CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift](https://doi.org/10.5281/zenodo.23261308)；2026|A|摘要涉及轨迹预测输入 agent 的机制扰动与诊断，保留直接风险 A；仅禁运记录不冒称全文已读。|全文未取得；保留A，不作全文排除|
|49|[CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)；2026|B|筛选观察时间窗而非 agent 身份；按输入 agent 范围降级。|仅读摘要与实验设定；非全文|
|50|[Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction](https://doi.org/10.47001/irjiet/2026.106001)；2026|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：top-five关键邻居硬选择、物理门控及缺失/损坏输入鲁棒性，直接输入选择风险。|全文及所提供附录已读|
|51|[PLMT-Net: A Physics-Aware Lightweight Network for Multi-Agent Trajectory Prediction in Interactive Driving Scenarios](https://doi.org/10.3390/drones9120826)；2025|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：约束引导过滤不相关邻居并用物理attention，需核对固定预算和收益对照。|全文及所提供附录已读|
|52|[Trajectory prediction via proposal guided transformer with out way attention](https://doi.org/10.1038/s41598-025-97244-4)；2025|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：out-way attention允许交互退出，可能构成学习删除/选择竞争策略。|全文及所提供附录已读|
|53|[Sparse Pedestrian Character Learning for Trajectory Prediction](https://doi.org/10.1109/tmm.2024.3443591)；2024|B|摘要为行人动作/外观特征及类别/时间稀疏图，非周围输入 agent 选择。|仅读摘要与实验设定；非全文|
|54|[World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning](https://doi.org/10.48550/arxiv.2607.10630)；2026|B|世界模型反事实诊断，属于用户明定 B 范围。|仅读摘要与实验设定；非全文|
|55|[Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs](https://arxiv.org/abs/2606.26424)；2026|A|用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。|全文及所提供附录已读|
|56|[Human Trajectory Prediction via Counterfactual Analysis](https://arxiv.org/abs/2107.14202)；2021|A|保留 A：用户优先项，已完成全文及附录；C1/C2：反事实切断轨迹/环境线索并作为plug-and-play模块，需全文区分输入干预与训练去混杂。|全文及所提供附录已读|
|57|[SocialCircle+: Learning the Angle-based Conditioned Interaction Representation for Pedestrian Trajectory Prediction](http://arxiv.org/abs/2409.14984v1)；2024|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C1/C5：明确做社交/物理上下文反事实干预检验，需核对删除、替换与预测响应。|全文及所提供附录已读|
|58|[Learning Adaptive Neighborhoods for Graph Neural Networks](http://arxiv.org/abs/2307.09065v1)；2023|A|虽为通用 GNN，摘要明确将自适应邻居选择用于轨迹预测，符合用户要求升回/保留 A。|全文及所提供附录已读|
|59|[Soft Attention: Does it Actually Help to Learn Social Interactions in Pedestrian Trajectory Prediction?](https://arxiv.org/abs/2106.15321)；2021|A|保留 A：用户优先项，已完成全文及附录；C4/C5：随机噪声替代社交输入和L0门控剪掉交互组件，直接检验删除无损与社会信息无用解释。|全文及所提供附录已读|
|60|[Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations](https://arxiv.org/abs/2312.04540)；2023首版；CVPR 2025|A|保留 A：用户优先项，已完成全文及附录；C5：直接质疑非因果agent鲁棒性指标，比较非因果扰动与间接因果作用，可能覆盖敏感性解释。|全文及所提供附录已读|
|61|[Towards explainable motion prediction using heterogeneous graph representations](https://doi.org/10.1016/j.trc.2023.104405)；2023|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C1/C3/C5：明确mask场景元素、增加/移除agent与改轨迹；需核对删除和插入是否已分解。|全文及所提供附录已读|
|62|[DRIV-EX: Counterfactual Explanations for Driving LLMs](https://doi.org/10.18653/v1/2026.findings-acl.1152)；2026|B|端到端/VLA 解释诊断，属于用户明定 B 范围。|仅读摘要与实验设定；非全文|
|63|[CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://doi.org/10.48550/arxiv.2603.21104)；2026|B|端到端驾驶反事实诊断，属于用户明定 B 范围。|仅读摘要与实验设定；非全文|
|64|[EdgeVTP: Exploration of Latency-efficient Trajectory Prediction for Edge-based Embedded Vision Applications](https://doi.org/10.48550/arxiv.2604.16783)；2026|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2：明确硬邻居上限限制交互复杂度，并评估预测性能，需核对具体选择与基线。|全文及所提供附录已读|
|65|[Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction](http://arxiv.org/abs/2609.25942v1)；2026|B|摘要、§III/IV：修复输出轨迹假设集合；随机 donor/candidate 对照不等于 oracle 对可部署选择，无输入 agent 操作。|仅读摘要与实验设定；非全文|
|66|[Learning When to Listen: Gated Affect Fusion for Human Motion Prediction](http://arxiv.org/abs/2607.00296v1)；2026|B|人体姿态/情感特征，非车辆/行人周边输入 agent 选择。|仅读摘要与实验设定；非全文|
|67|[Efficient Dense Crowd Trajectory Prediction Via Dynamic Clustering](http://arxiv.org/abs/2603.18166v2)；2026|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C1/C2：聚类质心替代现有预测器的行人输入，可能构成可部署输入替换/压缩先例。|全文及所提供附录已读|
|68|[An Interpretable and Edge Deployable Spatio-Temporal Trajectory Prediction for Autonomous Driving](https://doi.org/10.3390/s26154692)；2026|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C1/C5：明确报告interaction-aware perturbation和graph复杂度削减，需核对邻居删除与敏感性实验。|全文及所提供附录已读|
|69|[FJMP: Factorized Joint Multi-Agent Motion Prediction over Learned Directed Acyclic Interaction Graphs](https://doi.org/10.1109/cvpr52729.2023.01321)；2023|A|任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：学习稀疏agent交互图并剪为DAG，需核对选择/剪枝收益及训练/推理边界。|全文及所提供附录已读|
|70|[FastDriveVLA: Efficient End-to-End Driving via Plug-and-Play Reconstruction-based Token Pruning](https://doi.org/10.48550/arxiv.2507.23318)；2025|B|VLA token 剪枝，用户指定降为 B。|仅读摘要与实验设定；非全文|
|71|[Efficient Transformer-based 3D Object Detection with Dynamic Token Halting](https://doi.org/10.1109/iccv51070.2023.00775)；2023|B|视觉 token 剪枝，非输入 agent。|仅读摘要与实验设定；非全文|
|72|[SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection](https://doi.org/10.48550/arxiv.2605.14110)；2026|B|3D 检测 token 剪枝，用户指定降为 B。|仅读摘要与实验设定；非全文|
|73|[Revisiting Token Compression for Accelerating ViT-based Sparse Multi-View 3D Object Detectors](https://doi.org/10.48550/arxiv.2604.14563)；2026|B|视觉 patch/token 选择，非轨迹输入 agent。|仅读摘要与实验设定；非全文|
|74|[Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models](https://doi.org/10.48550/arxiv.2610.40935)；2026|B|跨领域 token 选择，非轨迹输入 agent。|仅读摘要与实验设定；非全文|
|75|[Downstream-Aware Context Selection for Online In-Context Reinforcement Learning](https://doi.org/10.48550/arxiv.2609.33166)；2026|B|LLM 历史上下文选择，非轨迹输入 agent。|仅读摘要与实验设定；非全文|
|76|[Who2com: Collaborative Perception via Learnable Handshake Communication](http://arxiv.org/abs/2003.09575v1)；2020|B|协同感知通信者选择，用户指定 B；非轨迹预测输入筛选。|仅读摘要与实验设定；非全文|
|77|[When2com: Multi-Agent Perception via Communication Graph Grouping](http://arxiv.org/abs/2006.00176v2)；2020|B|协同感知通信时机/伙伴选择，用户指定 B。|仅读摘要与实验设定；非全文|
|78|[SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data](http://arxiv.org/abs/2609.32863v1)；2026|B|V2V 协同感知选择，用户指定 B。|仅读摘要与实验设定；非全文|
|79|[Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps](http://arxiv.org/abs/2209.12836v1)；2022|B|协同感知空间通信选择，用户指定 B。|仅读摘要与实验设定；非全文|
|80|[HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems](http://arxiv.org/abs/2607.00191v1)；2026|B|协同感知伙伴选择，用户指定 B。|仅读摘要与实验设定；非全文|
|81|[Select2Col: Leveraging Spatial-Temporal Importance of Semantic Information for Efficient Collaborative Perception](https://doi.org/10.1109/tvt.2024.3390414)；2024|B|协同感知协作者选择，用户指定 B。|仅读摘要与实验设定；非全文|
|F7|[ASlib: A Benchmark Library for Algorithm Selection](https://arxiv.org/abs/1506.02465)；2015预印本；2016期刊版|B|用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。|仅读摘要与实验设定；非全文|
|F7|[Automated Algorithm Selection: Survey and Perspectives](https://arxiv.org/abs/1811.11597)；2018（预印本及OpenAlex年份）|B|用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。|仅读摘要与实验设定；非全文|
|F7|[From dynamic classifier selection to dynamic ensemble selection](https://doi.org/10.1016/j.patcog.2007.10.015)；2007在线/API年份；2008卷期（出版方）|B|用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。|仅读摘要与实验设定；非全文|
|F7|[Dynamic classifier selection: Recent advances and perspectives](https://doi.org/10.1016/j.inffus.2017.09.010)；2017在线/API年份；2018卷期（出版方）|B|用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。|仅读摘要与实验设定；非全文|
|82|[AdvDO: Realistic Adversarial Attacks for Trajectory Prediction](https://arxiv.org/abs/2209.08744)；2022|A|新增：A论文 Sim-to-Real Causal Transfer 的后向引用；预测任务的对抗轨迹扰动及规划影响，保守纳入A全文候选。|全文及所提供附录已读|
|83|[Learning Pedestrian Group Representations for Multi-modal Trajectory Prediction](https://arxiv.org/abs/2207.09953)；2022|A|轨迹预测交互分组/边门控并比较真实分组oracle。|全文及所提供附录已读|
|84|[Robust Trajectory Prediction against Adversarial Attacks](https://arxiv.org/abs/2208.00094)；2022|A|固定预测模型的单agent历史输入对抗扰动；符合新增A交集标准。|全文及所提供附录已读|
|85|[Are socially-aware trajectory prediction models really socially-aware?](https://arxiv.org/abs/2108.10879)；2021|A|固定预测模型的单agent历史输入对抗扰动；符合新增A交集标准。|正文已读；补充未取得，深度未完成|
|86|[Social-Transmotion: Promptable Human Trajectory Prediction](https://arxiv.org/abs/2312.16168)；2023|B|遮蔽模态/身体关键点/时间步，未选择整个输入agent身份。|仅读摘要与实验设定；非全文|
|87|[Multi-Transmotion: Pre-trained Model for Human Motion Prediction](https://arxiv.org/abs/2411.02673)；2024|B|预训练缺失身体关键点/时间步，不是选择整agent。|仅读摘要与实验设定；非全文|
|88|[A Generalizable Physics-guided Causal Model for Trajectory Prediction in Autonomous Driving](https://arxiv.org/abs/2602.13936)；2026|B|干预潜在因果变量而非输入agent身份。|仅读摘要与实验设定；非全文|
|89|[SGCN:Sparse Graph Convolution Network for Pedestrian Trajectory Prediction](https://arxiv.org/abs/2104.01528)；2021|B|有交互边门控，但未见冻结预测器选择实验、输入oracle或随机agent选择对照，不满足新增A交集。|仅读摘要与实验设定；非全文|
|90|[Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective](https://arxiv.org/abs/2111.14820)；2021|B|域/特征扰动与因果表征学习，非整个输入agent选择或反事实替换。|仅读摘要与实验设定；非全文|
|91|[Generative Causal Representation Learning for Out-of-Distribution Motion Forecasting](https://arxiv.org/abs/2302.08635)；2023|B|域生成与潜在因果表示，非输入agent删换选择。|仅读摘要与实验设定；非全文|
|92|[CILF: Causality Inspired Learning Framework for Out-of-Distribution Vehicle Trajectory Prediction](https://arxiv.org/abs/2307.05624)；2023|B|因果域表示与风格迁移，非整agent选择。|仅读摘要与实验设定；非全文|
|93|[Forecasting the Past: Gradient-Based Distribution Shift Detection in Trajectory Prediction](https://arxiv.org/abs/2604.12425)；2026|B|重构历史片段诊断分布漂移，未作用于输入agent身份。|仅读摘要与实验设定；非全文|
|94|[Causally-Aware Hierarchical Graph Neural Networks for Robust Trajectory Prediction](https://ira.lib.polyu.edu.hk/handle/10397/120309?mode=simple)；2026|B|图注意力/时间帧屏蔽和传感噪声，不是整个agent的删换/反事实；不满足新增A交集。|仅读摘要与实验设定；非全文|
|95|[SC-Mamba: Causal Disentanglement of Driver Intent and Style for Autonomous Driving Motion Forecasting](https://doi.org/10.1109/IISA71656.2026.11705543)；2026|B|反事实作用于intent/style潜变量，非输入agent身份；无同动作H。|仅读摘要与实验设定；非全文|
|96|[Planning-Aware Diffusion Networks for Enhanced Motion Forecasting in Autonomous Driving](https://arxiv.org/html/2410.19639v1)；2024|B|全agent多模态融合和规划信息，非输入agent删换选择。|仅读摘要与实验设定；非全文|
|97|[BEVTraj: Map-Free End-to-End Trajectory Prediction in Bird’s-Eye View with Deformable Attention and Sparse Goal Proposals](https://arxiv.org/abs/2509.10080)；2025|B|选择BEV位置和输出目标候选，不是整agent身份选择。|仅读摘要与实验设定；非全文|
|98|[Rethinking Trajectory Forecasting Evaluation](https://arxiv.org/abs/2107.10297)；2021|B|评估指标加权，不是输入agent选择；不是所找ECCV2026。|仅读摘要与实验设定；非全文|
|99|[Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles](https://arxiv.org/abs/2609.04364)；2026|B|V2X感知贡献者选择，用户指定B；其oracle不是预测输入动作ADE。|仅读摘要与实验设定；非全文|
|100|[CASTNet: A Context-Aware, Spatio-Temporal Dynamic Motion Prediction Ensemble for Autonomous Driving](https://doi.org/10.1145/3648622)；2024|B|选择专家输出而非输入agent；新增A严格标准下只计B。|摘要及公开实验范围；详细实验设定未取得|
|101|[Atten-LTC-Enhanced MoE Model for Agent Trajectory Prediction in Autonomous Driving](https://doi.org/10.3390/s26020479)；2026|B|MoE专家/特征融合，非agent删除或输入oracle。|仅读摘要与实验设定；非全文|
|102|[STRAP: Spatial-Temporal Risk-Attentive Vehicle Trajectory Prediction for Autonomous Driving](https://arxiv.org/abs/2507.08563)；2025|B|风险注意力训练，未见冻结输入选择、输入oracle或随机选择基线。|仅读摘要与实验设定；非全文|
|103|[SWIFT: A Small-World Interaction Framework for Flow-Aware Trajectory Prediction in Autonomous Driving](https://arxiv.org/abs/2607.09741)；2026|B|随机增删换是结构优化内部提案，不是随机agent选择对照；拓扑最优不是未来误差oracle，未见冻结预测器的选择比较。|仅读摘要与实验设定；非全文|
