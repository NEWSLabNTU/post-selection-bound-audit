# CL112未核实与阅读限制

**最终交付，保留未核实项；未达到收敛。** A级55项：49篇全文及所提供附录已读，2篇正文已读但补充未取得，4项未取得全文；B级52项：49项直接阅读摘要及实验设定，2项仅出版方公开摘要/设定片段，1项仅摘要所述实验范围、详细设定未取得。两项Zenodo记录仍是书目身份未确认的风险候选，不能称55篇均已核实发表。

## A级缺口

- **#32**：此前arXiv精确题名0，OpenAlex/S2无开放PDF，IEEE202空；Princeton/NVIDIA/作者/UW页只见项目或出版链接。本轮按用户要求不再追查。
- **#33**：[动态交互剪枝](https://doi.org/10.1007/s13042-025-02973-7)。本轮arXiv精确题名未找到，OpenAlex closed、oa_url=null；Springer公开页只有摘要和订阅获取信息，无正文；完整题名网页检索仅书目/摘要，未找到作者开放稿。保留A，不能由摘要判高度重叠。
- **#47/#48**：两项当前Zenodo软件记录禁运、空文件；旧记录410，题名/作者arXiv及OpenReview网页检索此前无可读稿。按用户要求本轮不再追查，维持RED_FLAGS疑似。
- **#23 GameAD**：arXiv正文17页读完，文内所指补充不在PDF；公开项目/作者线索及补充关键词检索未定位独立材料。正文判断有效，但不计完整附录阅读完成。
- **#85 S-ATTack**：arXiv v2正文17页全读，文内所指supplemental未取得；作者项目s-attack.github.io/social-attack与官方GitHub未找到单列补充，DOI直接打开失败。ICCV workshop短稿不替代完整补充。

## Rethinking 消歧：未找到满足全部线索的确切目标

两篇候选均已全文读完。[ECCV 2026 官方接受列表](https://eccv.ecva.net/Conferences/2026/AcceptedPapers)有 **Rethinking Training and Inference for Trajectory Forecasting: Linking Winner-Take-All back to GMMs**；[arXiv:2606.26424](https://arxiv.org/abs/2606.26424)标题略不同且作者对应，其全文是输出模式合并/概率头微调，没有同动作输入oracle兑现。[FAT/ProxySelect](https://arxiv.org/abs/2606.31157)确实给出宽泛C2对照，但未核实ECCV2026身份。不能把两篇的会议与内容线索拼成一篇。另核2021年Rethinking Trajectory Forecasting Evaluation为规划感知指标，不符合ECCV2026/兑现线索；仍未找到确切目标，不断言不存在。

## 已读版本/出处限制

- You Mostly Walk Alone实读arXiv v1；OpenReview PDF曾403，ICLR正式年份未以出版方复核。
- ASPILin实读v5；CausalAgents API与PDF版本题名/年份存在差异；Super Agents稿头会议自述不等同API正式venue。
- Co-MTP/SIMMF题名已按实读原文纠正；V2X-RECT稿头日期XX不是正式出版凭证。
- IMPACT的RA-L DOI已由OpenAlex命中，但本地简化结果不保留venue字段，不仅凭DOI字符串推定正式卷期；卡片保持出处核实限制。
- Load-Aware作者稿称GLOBECOM2026 to appear，未核实正式出版。
- Dynamic Model Selection的正文/附录配置和表格、ProxySPEX正文/附录模型规格、V2X-RECT的validation/test称谓均有版本内不一致；仅记录，不猜原因。



## B级限制

下列全部只读摘要/设定，不是全文；Ko与Cruz仅出版方公开片段。CASTNet仅作者机构摘要所述nuScenes/骨干/消融范围，作者索引web502、公开GET200但仅链接ACM摘要页，详细实验设定未取得。
- [Learning to Maximize Mutual Information for Dynamic Feature Selection](https://arxiv.org/abs/2301.00557)：仅读摘要与实验设定；非全文；选择动态特征而非输入 agent；按新范围降为 B。
- [Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration](https://arxiv.org/abs/2607.17531)：仅读摘要与实验设定；非全文；跨领域 oracle fidelity，C2 宽泛范式不再主张新颖性。
- [Opportunity Is Not Realizability: Selection-Valid Diagnostics for Multi-LLM Routing](https://arxiv.org/abs/2608.08265)：仅读摘要与实验设定；非全文；跨领域机会分解与选择上限，非预测输入 agent 选择。
- [Picking the Right Image to Classify: Reliable-Input Selection in Teledermatology](https://arxiv.org/abs/2608.16198)：仅读摘要与实验设定；非全文；图像输入选择，非轨迹预测或驾驶输入 agent。
- [Partition Scores Are Not System Scores: Deployment-Fidelity Gaps in Decomposed Algorithm Selection](https://arxiv.org/abs/2609.13785)：仅读摘要与实验设定；非全文；跨领域分区选择推断，非轨迹输入 agent。
- [When Learned Context Planning Fails to Beat Strong Retrieval: A Controlled Study of Planning, Routing, and Reranking for Long-Context QA](https://arxiv.org/abs/2609.26976)：仅读摘要与实验设定；非全文；上下文规划/选择的跨领域范式，非驾驶输入 agent。
- [Deletion and Insertion Tests in Regression Models](https://arxiv.org/abs/2205.12423)：仅读摘要与实验设定；非全文；解释方法的通用删除/插入检验，按用户指定跨领域 B 范围。
- [Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift](https://arxiv.org/abs/2609.22582)：仅读摘要与实验设定；非全文；评估纪律/鲁棒性基准；C6 不再主张新颖性。
- [Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction](http://arxiv.org/abs/2203.04421v2)：仅读摘要与实验设定；非全文；§III/IV 为全连接邻居软注意力与时间平滑，无实际 agent 筛除或门控；稀疏图仅列未来工作。
- [Efficient Baselines for Motion Prediction in Autonomous Driving](http://arxiv.org/abs/2309.03387v2)：仅读摘要与实验设定；非全文；§III/IV 主要选择地图中心线、社交为全连接；训练随机点增强不等于以 agent 为对象的选择/反事实诊断，降 B。
- [Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling](http://arxiv.org/abs/2605.13646v2)：仅读摘要与实验设定；非全文；§3.2 Eq.2–4 的选择限定训练监督目标；未选 agent 仍有边际监督，非输入 agent 筛除。
- [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)：仅读摘要与实验设定；非全文；筛选观察时间窗而非 agent 身份；按输入 agent 范围降级。
- [Sparse Pedestrian Character Learning for Trajectory Prediction](https://doi.org/10.1109/tmm.2024.3443591)：仅读摘要与实验设定；非全文；摘要为行人动作/外观特征及类别/时间稀疏图，非周围输入 agent 选择。
- [World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning](https://doi.org/10.48550/arxiv.2607.10630)：仅读摘要与实验设定；非全文；世界模型反事实诊断，属于用户明定 B 范围。
- [DRIV-EX: Counterfactual Explanations for Driving LLMs](https://doi.org/10.18653/v1/2026.findings-acl.1152)：仅读摘要与实验设定；非全文；端到端/VLA 解释诊断，属于用户明定 B 范围。
- [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://doi.org/10.48550/arxiv.2603.21104)：仅读摘要与实验设定；非全文；端到端驾驶反事实诊断，属于用户明定 B 范围。
- [Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction](http://arxiv.org/abs/2609.25942v1)：仅读摘要与实验设定；非全文；摘要、§III/IV：修复输出轨迹假设集合；随机 donor/candidate 对照不等于 oracle 对可部署选择，无输入 agent 操作。
- [Learning When to Listen: Gated Affect Fusion for Human Motion Prediction](http://arxiv.org/abs/2607.00296v1)：仅读摘要与实验设定；非全文；人体姿态/情感特征，非车辆/行人周边输入 agent 选择。
- [FastDriveVLA: Efficient End-to-End Driving via Plug-and-Play Reconstruction-based Token Pruning](https://doi.org/10.48550/arxiv.2507.23318)：仅读摘要与实验设定；非全文；VLA token 剪枝，用户指定降为 B。
- [Efficient Transformer-based 3D Object Detection with Dynamic Token Halting](https://doi.org/10.1109/iccv51070.2023.00775)：仅读摘要与实验设定；非全文；视觉 token 剪枝，非输入 agent。
- [SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection](https://doi.org/10.48550/arxiv.2605.14110)：仅读摘要与实验设定；非全文；3D 检测 token 剪枝，用户指定降为 B。
- [Revisiting Token Compression for Accelerating ViT-based Sparse Multi-View 3D Object Detectors](https://doi.org/10.48550/arxiv.2604.14563)：仅读摘要与实验设定；非全文；视觉 patch/token 选择，非轨迹输入 agent。
- [Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models](https://doi.org/10.48550/arxiv.2610.40935)：仅读摘要与实验设定；非全文；跨领域 token 选择，非轨迹输入 agent。
- [Downstream-Aware Context Selection for Online In-Context Reinforcement Learning](https://doi.org/10.48550/arxiv.2609.33166)：仅读摘要与实验设定；非全文；LLM 历史上下文选择，非轨迹输入 agent。
- [Who2com: Collaborative Perception via Learnable Handshake Communication](http://arxiv.org/abs/2003.09575v1)：仅读摘要与实验设定；非全文；协同感知通信者选择，用户指定 B；非轨迹预测输入筛选。
- [When2com: Multi-Agent Perception via Communication Graph Grouping](http://arxiv.org/abs/2006.00176v2)：仅读摘要与实验设定；非全文；协同感知通信时机/伙伴选择，用户指定 B。
- [SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data](http://arxiv.org/abs/2609.32863v1)：仅读摘要与实验设定；非全文；V2V 协同感知选择，用户指定 B。
- [Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps](http://arxiv.org/abs/2209.12836v1)：仅读摘要与实验设定；非全文；协同感知空间通信选择，用户指定 B。
- [HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems](http://arxiv.org/abs/2607.00191v1)：仅读摘要与实验设定；非全文；协同感知伙伴选择，用户指定 B。
- [Select2Col: Leveraging Spatial-Temporal Importance of Semantic Information for Efficient Collaborative Perception](https://doi.org/10.1109/tvt.2024.3390414)：仅读摘要与实验设定；非全文；协同感知协作者选择，用户指定 B。
- [ASlib: A Benchmark Library for Algorithm Selection](https://arxiv.org/abs/1506.02465)：仅读摘要与实验设定；非全文；用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。
- [Automated Algorithm Selection: Survey and Perspectives](https://arxiv.org/abs/1811.11597)：仅读摘要与实验设定；非全文；用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。
- [From dynamic classifier selection to dynamic ensemble selection](https://doi.org/10.1016/j.patcog.2007.10.015)：仅读摘要与实验设定；非全文；用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。
- [Dynamic classifier selection: Recent advances and perspectives](https://doi.org/10.1016/j.inffus.2017.09.010)：仅读摘要与实验设定；非全文；用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。
- [Social-Transmotion: Promptable Human Trajectory Prediction](https://arxiv.org/abs/2312.16168)：仅读摘要与实验设定；非全文；遮蔽模态/身体关键点/时间步，未选择整个输入agent身份。
- [Multi-Transmotion: Pre-trained Model for Human Motion Prediction](https://arxiv.org/abs/2411.02673)：仅读摘要与实验设定；非全文；预训练缺失身体关键点/时间步，不是选择整agent。
- [A Generalizable Physics-guided Causal Model for Trajectory Prediction in Autonomous Driving](https://arxiv.org/abs/2602.13936)：仅读摘要与实验设定；非全文；干预潜在因果变量而非输入agent身份。
- [SGCN:Sparse Graph Convolution Network for Pedestrian Trajectory Prediction](https://arxiv.org/abs/2104.01528)：仅读摘要与实验设定；非全文；有交互边门控，但未见冻结预测器选择实验、输入oracle或随机agent选择对照，不满足新增A交集。
- [Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective](https://arxiv.org/abs/2111.14820)：仅读摘要与实验设定；非全文；域/特征扰动与因果表征学习，非整个输入agent选择或反事实替换。
- [Generative Causal Representation Learning for Out-of-Distribution Motion Forecasting](https://arxiv.org/abs/2302.08635)：仅读摘要与实验设定；非全文；域生成与潜在因果表示，非输入agent删换选择。
- [CILF: Causality Inspired Learning Framework for Out-of-Distribution Vehicle Trajectory Prediction](https://arxiv.org/abs/2307.05624)：仅读摘要与实验设定；非全文；因果域表示与风格迁移，非整agent选择。
- [Forecasting the Past: Gradient-Based Distribution Shift Detection in Trajectory Prediction](https://arxiv.org/abs/2604.12425)：仅读摘要与实验设定；非全文；重构历史片段诊断分布漂移，未作用于输入agent身份。
- [Causally-Aware Hierarchical Graph Neural Networks for Robust Trajectory Prediction](https://ira.lib.polyu.edu.hk/handle/10397/120309?mode=simple)：仅读摘要与实验设定；非全文；图注意力/时间帧屏蔽和传感噪声，不是整个agent的删换/反事实；不满足新增A交集。
- [SC-Mamba: Causal Disentanglement of Driver Intent and Style for Autonomous Driving Motion Forecasting](https://doi.org/10.1109/IISA71656.2026.11705543)：仅读摘要与实验设定；非全文；反事实作用于intent/style潜变量，非输入agent身份；无同动作H。
- [Planning-Aware Diffusion Networks for Enhanced Motion Forecasting in Autonomous Driving](https://arxiv.org/html/2410.19639v1)：仅读摘要与实验设定；非全文；全agent多模态融合和规划信息，非输入agent删换选择。
- [BEVTraj: Map-Free End-to-End Trajectory Prediction in Bird’s-Eye View with Deformable Attention and Sparse Goal Proposals](https://arxiv.org/abs/2509.10080)：仅读摘要与实验设定；非全文；选择BEV位置和输出目标候选，不是整agent身份选择。
- [Rethinking Trajectory Forecasting Evaluation](https://arxiv.org/abs/2107.10297)：仅读摘要与实验设定；非全文；评估指标加权，不是输入agent选择；不是所找ECCV2026。
- [Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles](https://arxiv.org/abs/2609.04364)：仅读摘要与实验设定；非全文；V2X感知贡献者选择，用户指定B；其oracle不是预测输入动作ADE。
- [CASTNet: A Context-Aware, Spatio-Temporal Dynamic Motion Prediction Ensemble for Autonomous Driving](https://doi.org/10.1145/3648622)：摘要及公开实验范围；详细实验设定未取得；选择专家输出而非输入agent；新增A严格标准下只计B。
- [Atten-LTC-Enhanced MoE Model for Agent Trajectory Prediction in Autonomous Driving](https://doi.org/10.3390/s26020479)：仅读摘要与实验设定；非全文；MoE专家/特征融合，非agent删除或输入oracle。
- [STRAP: Spatial-Temporal Risk-Attentive Vehicle Trajectory Prediction for Autonomous Driving](https://arxiv.org/abs/2507.08563)：仅读摘要与实验设定；非全文；风险注意力训练，未见冻结输入选择、输入oracle或随机选择基线。
- [SWIFT: A Small-World Interaction Framework for Flow-Aware Trajectory Prediction in Autonomous Driving](https://arxiv.org/abs/2607.09741)：仅读摘要与实验设定；非全文；随机增删换是结构优化内部提案，不是随机agent选择对照；拓扑最优不是未来误差oracle，未见冻结预测器的选择比较。

## 检索边界

最终只从七个高度重叠起点做一轮，277个S2去重paperId/题名索引加1个OA前向记录；这不是278篇独立有效论文。逐项题名筛查、去重/残片标注见FINAL_SNOWBALL_SCREENING.md。新增三项A，不再递归，不满足零新增收敛。
先前第2节全种子滚雪球并未全部完成，旧CaDeT null引用、部分起点引用覆盖缺口保留；后续用户明确限为七起点一轮，未擅自补跑其他起点。不能声称完成了原版两轮无新增协议。
原七分面56个API请求返回1209条含重复，前30题名已核，相关候选按卡片与日志记录；网页28组无可用全网命中总数。早期部分额外网页查询未完整持久化；本轮补充检索词和关键来源另列日志。
B范围核验不开展引用滚雪球；一般原理/数据集/普通骨干题名筛除不等于读全文排除。
