# CL112检索日志（最终状态）

## 0.1访问探测表全文

| 端点 | 时间（2026-11-08，UTC+08:00） | HTTP/工具返回 | 是否可用 |
|---|---|---|---|
| [arXiv摘要](https://arxiv.org/abs/2207.03586) | 13:07:35 | 200 | 是 |
| [arXiv全文](https://arxiv.org/pdf/2207.03586) | 13:07:35 | 200 | 是，有效PDF头 |
| [arXiv API（HTTP）](http://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [arXiv API（HTTPS）](https://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [S2前向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/citations?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [S2网页](https://www.semanticscholar.org/search?q=agent%20selection%20trajectory%20prediction&sort=relevance) | 13:07:36 | 202，空响应 | 否 |
| [S2后向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/references?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [OpenReview首页](https://openreview.net) | 13:07:36 | 200 | 是 |
| [Google Scholar](https://scholar.google.com/scholar?q=agent+selection+trajectory+prediction) | 13:07:36 | 200 | 未核验：转Google sgsync，非有效检索结果 |
| [OpenAlex关键词](https://api.openalex.org/works?search=CausalAgents&per-page=30) | 13:07:36 | 200 | 是 |
| [IEEE首页](https://ieeexplore.ieee.org) | 13:07:37 | 200 | 是 |
| [ACM首页](https://dl.acm.org) | 13:07:39 | 403 | 否 |
| [CVF首页](https://openaccess.thecvf.com) | 13:07:37 | 200 | 是 |
| [S2关键词](https://api.semanticscholar.org/graph/v1/paper/search?query=agent%20selection%20trajectory&fields=title,year,externalIds,venue,abstract&limit=100) | 13:07:35—13:08:08 | 429 → 429 → 429 → 429 → 429 | 否 |
| [OpenAlex后向记录](https://api.openalex.org/works/W4401413975) | 13:08:08 | 200 | 是，referenced_works 42条 |
| [OpenAlex前向](https://api.openalex.org/works?filter=cites:W4401413975&per-page=30) | 13:08:09 | 200 | 是 |
| web.run 通用搜索 | 当日；工具未给具体时间戳 | 28组原分面均有返回；无HTTP/全网总命中数 | 搜索可用，不代表结果原站可用 |
| [作者原稿PDF](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf) | 13:14:24 | 200，有效PDF，6页 | 是 |
| [KnowMTP OpenReview](https://openreview.net/forum?id=UrAfgOOzMd) | 当日；工具未给具体时分秒 | browser verification | 该页不可用，未绕过 |
| [Ko出版记录](https://doi.org/10.1016/j.patcog.2007.10.015)、[Cruz出版记录](https://doi.org/10.1016/j.inffus.2017.09.010) | 当日；工具未给具体时分秒 | 出版方直接打开403；公开搜索返回摘要/设定片段 | 片段可用，全文未取得 |
| R3 [r3_public_arxiv_abs](https://arxiv.org/abs/2207.03586) | 14:20:37 | 200 | 是 |
| R3 [r3_public_arxiv_api](https://export.arxiv.org/api/query?search_query=all%3ACausalAgents&max_results=1) | 14:20:38 | 200 | 是 |
| R3 [r3_public_arxiv_pdf](https://arxiv.org/pdf/2207.03586) | 14:20:38 | 200 | 是 |
| R3 [r3_public_oa_citations](https://api.openalex.org/works?filter=cites:W4401413975&per-page=1) | 14:20:40 | 200 | 是 |
| R3 [r3_public_oa_record](https://api.openalex.org/works/W4401413975) | 14:20:40 | 200 | 是 |
| R3 [r3_public_oa_search](https://api.openalex.org/works?search=CausalAgents&per-page=1) | 14:20:39 | 200 | 是 |
| R3 [r3_knowmtp](https://openaccess.thecvf.com/content/CVPR2026F/papers/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.pdf) | 14:26:06 | 200 | 是 |
| R3 [r3_know_openreview](https://openreview.net/pdf?id=UrAfgOOzMd) | 14:28:52 | 403 | 否 |
| R3 [r3_know_cvf_page](https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html) | 14:28:52 | 200 | 是 |
| R3 [r3_know_supp](https://openaccess.thecvf.com/content/CVPR2026F/supplemental/Bai_KnowMTP_A_Knowledge-Guided_CVPRF_2026_supplemental.pdf) | 14:28:53 | 200 | 是 |
| R3 [r3_resp_s2](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/IROS55552.2023.10341712?fields=title,year,venue,openAccessPdf,externalIds) | 14:29:45 | 200 | 是 |
| R3 [r3_resp_oa](https://api.openalex.org/works/https://doi.org/10.1109/IROS55552.2023.10341712) | 14:28:55 | 200 | 是 |
| R3 [r3_resp_ieee](https://ieeexplore.ieee.org/document/10341712) | 14:29:46 | 202 | 否 |
| R3默认沙箱网络 | 14:20:21 | arXiv摘要/PDF/API均DNS失败 | 环境限制；公开GET获准后均200，非必需源不可用 |
| R3网页检索 | 当日；工具未给时分秒 | 题名/作者/域名查询有返回；精确目标无匹配时另记 | 可用；不把无匹配当不可访问 |
| R4 [r4_arxiv_abs](https://arxiv.org/abs/2207.03586) | 14:47:48 | 200 | 是 |
| R4 [r4_arxiv_pdf](https://arxiv.org/pdf/2207.03586) | 14:47:48 | 200 | 是 |
| R4 [r4_arxiv_api](https://export.arxiv.org/api/query?search_query=all:CausalAgents&max_results=1) | 14:47:48 | 200 | 是 |
| R4 [r4_oa_search](https://api.openalex.org/works?search=CausalAgents&per-page=1) | 14:47:48 | 200 | 是 |
| R4 [r4_oa_record](https://api.openalex.org/works/W4401413975) | 14:47:49 | 200 | 是 |
| R4 [r4_oa_cites](https://api.openalex.org/works?filter=cites:W4401413975&per-page=1) | 14:47:49 | 200 | 是 |

必需A与B通过；所有请求为公开无认证GET/网页搜索，无API key、token、cookie、mailto或已登录状态；不使用镜像或绕过禁运。

**最终交付，保留未核实项；未达到收敛。** A级55项：49篇全文及所提供附录已读，2篇正文已读但补充未取得，4项未取得全文；B级52项：49项直接阅读摘要及实验设定，2项仅出版方公开摘要/设定片段，1项仅摘要所述实验范围、详细设定未取得。两项Zenodo记录仍是书目身份未确认的风险候选，不能称55篇均已核实发表。

按用户最终裁定：A上限60；保留原已读20篇和既有A级；新增A只收轨迹预测的输入agent动作，且有冻结模型/输入oracle或事后最优/随机选择对照之一。#37直接agent删除与随机删除增强，升回A。最后一轮仅从已核实高度重叠的7篇出发；不追查#47/#48/#32，不从新增论文继续滚雪球。C2宽泛范式与C6评估纪律不再主张新颖性。

## 分面请求总账（2026-11-08）

每个分面4组，每组arXiv+OpenAlex+网页。API前30题名已检查；下表“选中”按最终登记标题匹配，完整原始返回及早期筛查见raw和下方历史记录。网页无HTTP或全网总命中数，不编造。

|分面/组|来源|查询词|总命中/实际返回|最终登记匹配条目|
|---|---|---|---|---|
|F1/1|arxiv|(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"agent selection" OR all:"relevant agents") AND submittedDate:[199001010000 TO 202611082359]|5/5|#8 SIMMF: Semantics-aware Interactive Multiagent Motion Forecasting for Autonomous Vehicle Driving; #42 Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction; #11 Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient; #43 Efficient Baselines for Motion Prediction in Autonomous Driving; #44 Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling|
|F1/2|arxiv|(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"neighbor selection" OR all:"context selection") AND submittedDate:[199001010000 TO 202611082359]|0/0|无最终题名精确匹配；范围筛查见原返回|
|F1/3|arxiv|(all:"trajectory prediction" OR all:"motion prediction") AND (all:"interaction relevance" OR all:"irrelevant agents") AND submittedDate:[199001010000 TO 202611082359]|3/3|#16 IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming; #44 Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling|
|F1/4|arxiv|(all:"motion prediction" OR all:"trajectory prediction") AND all:"surrounding agents" AND (all:selection OR all:budget) AND submittedDate:[199001010000 TO 202611082359]|12/12|#22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction; #11 Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient; #45 SmartRefine: A Scenario-Adaptive Refinement Framework for Efficient Motion Prediction|
|F2/1|arxiv|(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"agent removal" OR all:"agent deletion") AND submittedDate:[199001010000 TO 202611082359]|0/0|无最终题名精确匹配；范围筛查见原返回|
|F2/2|arxiv|(all:"motion forecasting" OR all:"trajectory prediction") AND (all:counterfactual OR all:perturbation) AND submittedDate:[199001010000 TO 202611082359]|52/30|#56 Human Trajectory Prediction via Counterfactual Analysis; #57 SocialCircle+: Learning the Angle-based Conditioned Interaction Representation for Pedestrian Trajectory Prediction; #6 CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships; #13 Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving; #22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction; #85 Are socially-aware trajectory prediction models really socially-aware?; #39 Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving; #66 Learning When to Listen: Gated Affect Fusion for Human Motion Prediction|
|F2/3|arxiv|all:"trajectory prediction" AND (all:replacement OR all:"random neighbors") AND submittedDate:[199001010000 TO 202611082359]|28/28|#9 Tracing the Influence of Predecessors on Trajectory Prediction; #11 Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient; #65 Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction; #24 Rethinking Foundation Model Collaboration: Enhancing Specialized Models through Proxy Task Reasoning; #58 Learning Adaptive Neighborhoods for Graph Neural Networks; #59 Soft Attention: Does it Actually Help to Learn Social Interactions in Pedestrian Trajectory Prediction?|
|F2/4|arxiv|(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"causal agents" OR all:confounders) AND submittedDate:[199001010000 TO 202611082359]|11/11|#90 Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective; #6 CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships; #22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction; #13 Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving; #92 CILF: Causality Inspired Learning Framework for Out-of-Distribution Vehicle Trajectory Prediction; #60 Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations|
|F3/1|arxiv|(all:"trajectory prediction" OR all:"motion forecasting") AND all:Shapley AND submittedDate:[199001010000 TO 202611082359]|4/4|#14 Scene-Aware Explainable Multimodal Trajectory Prediction; #4 You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction; #22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction|
|F3/2|arxiv|(all:"trajectory prediction" OR all:"motion forecasting") AND all:attribution AND submittedDate:[199001010000 TO 202611082359]|35/30|#4 You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction; #22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction; #6 CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships; #67 Efficient Dense Crowd Trajectory Prediction Via Dynamic Clustering|
|F3/3|arxiv|all:"trajectory prediction" AND (all:"agent importance" OR all:"importance estimation") AND submittedDate:[199001010000 TO 202611082359]|3/3|#5 Importance is in your attention: agent importance prediction for autonomous driving; #18 Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction|
|F3/4|arxiv|(all:"motion prediction" OR all:"trajectory prediction") AND (all:influence AND all:explainability) AND submittedDate:[199001010000 TO 202611082359]|2/2|#14 Scene-Aware Explainable Multimodal Trajectory Prediction|
|F4/1|arxiv|(all:"motion forecasting" OR all:"trajectory prediction") AND all:"token pruning" AND submittedDate:[199001010000 TO 202611082359]|0/0|无最终题名精确匹配；范围筛查见原返回|
|F4/2|arxiv|all:"trajectory prediction" AND (all:"agent pruning" OR all:budget) AND submittedDate:[199001010000 TO 202611082359]|7/7|#65 Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction; #99 Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles|
|F4/3|arxiv|all:"motion forecasting" AND (all:efficient OR all:"sparse attention") AND submittedDate:[199001010000 TO 202611082359]|83/30|无最终题名精确匹配；范围筛查见原返回|
|F4/4|arxiv|all:"trajectory prediction" AND (all:"load aware" OR all:"computational budget" OR all:sparsification) AND submittedDate:[199001010000 TO 202611082359]|4/4|无最终题名精确匹配；范围筛查见原返回|
|F5/1|arxiv|all:Who2com OR all:When2com AND submittedDate:[199001010000 TO 202611082359]|2/2|#76 Who2com: Collaborative Perception via Learnable Handshake Communication; #77 When2com: Multi-Agent Perception via Communication Graph Grouping|
|F5/2|arxiv|all:Where2comm OR (all:"cooperative perception" AND all:"collaborator selection") AND submittedDate:[199001010000 TO 202611082359]|8/8|#78 SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data; #79 Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps; #80 HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems|
|F5/3|arxiv|all:V2X AND (all:"selective transmission" OR all:"trajectory prediction") AND submittedDate:[199001010000 TO 202611082359]|21/21|#21 V2X-RECT: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction; #15 Co-MTP: A Cooperative Trajectory Prediction Framework with Multi-Temporal Fusion for Autonomous Driving|
|F5/4|arxiv|all:"collaborative perception" AND (all:"agent selection" OR all:"bandwidth budget") AND submittedDate:[199001010000 TO 202611082359]|0/0|无最终题名精确匹配；范围筛查见原返回|
|F6/1|arxiv|all:"autonomous driving" AND (all:"planning aware" OR all:"agent relevance") AND submittedDate:[199001010000 TO 202611082359]|13/13|#19 RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving; #96 Planning-Aware Diffusion Networks for Enhanced Motion Forecasting in Autonomous Driving; #98 Rethinking Trajectory Forecasting Evaluation|
|F6/2|arxiv|all:planning AND all:agents AND (all:relevance OR all:importance) AND submittedDate:[199001010000 TO 202611082359]|1150/30|#5 Importance is in your attention: agent importance prediction for autonomous driving|
|F6/3|arxiv|all:"autonomous driving" AND all:selection AND (all:risk OR all:criticality) AND submittedDate:[199001010000 TO 202611082359]|274/30|#13 Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving|
|F6/4|arxiv|all:planning AND all:"critical agents" AND submittedDate:[199001010000 TO 202611082359]|27/27|#72 SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection|
|F7/1|arxiv|all:oracle AND (all:"feature selection" OR all:"subset selection") AND submittedDate:[199001010000 TO 202611082359]|50/30|#7 Learning to Maximize Mutual Information for Dynamic Feature Selection|
|F7/2|arxiv|all:oracle AND (all:"trajectory prediction" OR all:"motion forecasting") AND (all:selection OR all:selector) AND submittedDate:[199001010000 TO 202611082359]|4/4|#20 Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features; #99 Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles|
|F7/3|arxiv|(all:"realizable gain" OR all:"oracle gap") AND all:selection AND submittedDate:[199001010000 TO 202611082359]|24/24|#25 Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration; #26 Opportunity Is Not Realizability: Selection-Valid Diagnostics for Multi-LLM Routing; #27 Picking the Right Image to Classify: Reliable-Input Selection in Teledermatology; #29 When Learned Context Planning Fails to Beat Strong Retrieval: A Controlled Study of Planning, Routing, and Reranking for Long-Context QA|
|F7/4|arxiv|all:"algorithm selection" AND (all:oracle OR all:"prospective evaluation") AND submittedDate:[199001010000 TO 202611082359]|11/11|#28 Partition Scores Are Not System Scores: Deployment-Fidelity Gaps in Decomposed Algorithm Selection|
|F1/1|openalex|trajectory prediction agent selection relevant agents|114952/30|#41 KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving; #101 Atten-LTC-Enhanced MoE Model for Agent Trajectory Prediction in Autonomous Driving|
|F1/2|openalex|motion forecasting neighbor selection context selection|12777/30|#47 Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation; #47 Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation; #3 RAIN: Reinforced Hybrid Attention Inference Network for Motion Forecasting; #48 CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift; #48 CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift; #49 CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution|
|F1/3|openalex|trajectory prediction interaction relevance irrelevant agents selection|10169/30|#11 Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient; #50 Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction; #51 PLMT-Net: A Physics-Aware Lightweight Network for Multi-Agent Trajectory Prediction in Interactive Driving Scenarios; #52 Trajectory prediction via proposal guided transformer with out way attention; #53 Sparse Pedestrian Character Learning for Trajectory Prediction; #16 IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming|
|F1/4|openalex|motion prediction surrounding agents selection fixed budget|5430/30|#47 Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation; #47 Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation; #54 World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning; #20 Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features; #49 CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution|
|F2/1|openalex|trajectory prediction agent removal robustness|31829/30|#22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction; #13 Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving; #39 Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving; #5 Importance is in your attention: agent importance prediction for autonomous driving; #50 Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction|
|F2/2|openalex|motion forecasting counterfactual agents perturbation|894/30|#49 CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution; #10 Object Importance Estimation using Counterfactual Reasoning for Intelligent Driving; #61 Towards explainable motion prediction using heterogeneous graph representations; #62 DRIV-EX: Counterfactual Explanations for Driving LLMs; #54 World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning; #63 CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation; #38 Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift|
|F2/3|openalex|trajectory prediction random neighbor replacement robustness|9835/30|#64 EdgeVTP: Exploration of Latency-efficient Trajectory Prediction for Edge-based Embedded Vision Applications|
|F2/4|openalex|causal agents trajectory prediction confounders|13425/30|#22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction; #13 Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving; #88 A Generalizable Physics-guided Causal Model for Trajectory Prediction in Autonomous Driving; #56 Human Trajectory Prediction via Counterfactual Analysis|
|F3/1|openalex|trajectory prediction Shapley agent importance|4205/30|#22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction; #14 Scene-Aware Explainable Multimodal Trajectory Prediction; #68 An Interpretable and Edge Deployable Spatio-Temporal Trajectory Prediction for Autonomous Driving|
|F3/2|openalex|motion forecasting feature attribution agents|4698/30|#49 CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution; #90 Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective; #4 You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction; #61 Towards explainable motion prediction using heterogeneous graph representations|
|F3/3|openalex|trajectory prediction agent importance estimation influence|54797/30|#5 Importance is in your attention: agent importance prediction for autonomous driving; #82 AdvDO: Realistic Adversarial Attacks for Trajectory Prediction|
|F3/4|openalex|motion prediction interaction influence explainability agents|95426/30|#61 Towards explainable motion prediction using heterogeneous graph representations; #69 FJMP: Factorized Joint Multi-Agent Motion Prediction over Learned Directed Acyclic Interaction Graphs; #22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction|
|F4/1|openalex|motion forecasting token pruning efficient|1075/30|#70 FastDriveVLA: Efficient End-to-End Driving via Plug-and-Play Reconstruction-based Token Pruning; #71 Efficient Transformer-based 3D Object Detection with Dynamic Token Halting; #72 SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection; #73 Revisiting Token Compression for Accelerating ViT-based Sparse Multi-View 3D Object Detectors; #74 Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models|
|F4/2|openalex|trajectory prediction agent pruning budget|3882/30|#2 Identifying Driver Interactions via Conditional Behavior Prediction|
|F4/3|openalex|efficient motion forecasting sparse attention|20248/30|#90 Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective; #43 Efficient Baselines for Motion Prediction in Autonomous Driving|
|F4/4|openalex|trajectory prediction load aware agent selection computational budget|6763/30|#75 Downstream-Aware Context Selection for Online In-Context Reinforcement Learning|
|F5/1|openalex|Who2com When2com collaborator selection bandwidth|73/30|#77 When2com: Multi-Agent Perception via Communication Graph Grouping; #81 Select2Col: Leveraging Spatial-Temporal Importance of Semantic Information for Efficient Collaborative Perception; #79 Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps; #80 HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems|
|F5/2|openalex|Where2comm cooperative perception communication selection|223/30|#79 Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps|
|F5/3|openalex|V2X selective transmission trajectory prediction|961/30|无最终题名精确匹配；范围筛查见原返回|
|F5/4|openalex|collaborative perception agent selection bandwidth budget|4267/30|#79 Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps; #80 HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems|
|F6/1|openalex|planning aware agent relevance autonomous driving|49679/30|#19 RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving; #35 Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis|
|F6/2|openalex|which agents matter planning autonomous driving|87897/30|无最终题名精确匹配；范围筛查见原返回|
|F6/3|openalex|risk aware agent selection autonomous driving prediction|30660/30|#41 KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving; #100 CASTNet: A Context-Aware, Spatio-Temporal Dynamic Motion Prediction Ensemble for Autonomous Driving; #101 Atten-LTC-Enhanced MoE Model for Agent Trajectory Prediction in Autonomous Driving; #102 STRAP: Spatial-Temporal Risk-Attentive Vehicle Trajectory Prediction for Autonomous Driving; #103 SWIFT: A Small-World Interaction Framework for Flow-Aware Trajectory Prediction in Autonomous Driving|
|F6/4|openalex|planning critical agents identification prediction importance|185283/30|#42 Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction|
|F7/1|openalex|oracle gap learned feature subset selection|10804/30|#25 Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration|
|F7/2|openalex|oracle upper bound deployable selector trajectory prediction|465/30|#20 Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features; #99 Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles|
|F7/3|openalex|realizable gain oracle dynamic feature selection|686/30|无最终题名精确匹配；范围筛查见原返回|
|F7/4|openalex|prospective evaluation learned selection oracle algorithm selection|1807/30|无最终题名精确匹配；范围筛查见原返回|
|F1/1|web.run|trajectory prediction agent selection relevant agents|工具未提供总数；实际条目见raw/F1_1_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F1/2|web.run|motion forecasting neighbor selection context selection|工具未提供总数；实际条目见raw/F1_2_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F1/3|web.run|trajectory prediction interaction relevance irrelevant agents selection|工具未提供总数；实际条目见raw/F1_3_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F1/4|web.run|motion prediction surrounding agents selection fixed budget|工具未提供总数；实际条目见raw/F1_4_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F2/1|web.run|trajectory prediction agent removal robustness|工具未提供总数；实际条目见raw/F2_1_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F2/2|web.run|motion forecasting counterfactual agents perturbation|工具未提供总数；实际条目见raw/F2_2_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F2/3|web.run|trajectory prediction random neighbor replacement robustness|工具未提供总数；实际条目见raw/F2_3_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F2/4|web.run|causal agents trajectory prediction confounders|工具未提供总数；实际条目见raw/F2_4_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F3/1|web.run|trajectory prediction Shapley agent importance|工具未提供总数；实际条目见raw/F3_1_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F3/2|web.run|motion forecasting feature attribution agents|工具未提供总数；实际条目见raw/F3_2_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F3/3|web.run|trajectory prediction agent importance estimation influence|工具未提供总数；实际条目见raw/F3_3_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F3/4|web.run|motion prediction interaction influence explainability agents|工具未提供总数；实际条目见raw/F3_4_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F4/1|web.run|motion forecasting token pruning efficient|工具未提供总数；实际条目见raw/F4_1_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F4/2|web.run|trajectory prediction agent pruning budget|工具未提供总数；实际条目见raw/F4_2_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F4/3|web.run|efficient motion forecasting sparse attention|工具未提供总数；实际条目见raw/F4_3_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F4/4|web.run|trajectory prediction load aware agent selection computational budget|工具未提供总数；实际条目见raw/F4_4_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F5/1|web.run|Who2com When2com collaborator selection bandwidth|工具未提供总数；实际条目见raw/F5_1_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F5/2|web.run|Where2comm cooperative perception communication selection|工具未提供总数；实际条目见raw/F5_2_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F5/3|web.run|V2X selective transmission trajectory prediction|工具未提供总数；实际条目见raw/F5_3_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F5/4|web.run|collaborative perception agent selection bandwidth budget|工具未提供总数；实际条目见raw/F5_4_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F6/1|web.run|planning aware agent relevance autonomous driving|工具未提供总数；实际条目见raw/F6_1_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F6/2|web.run|which agents matter planning autonomous driving|工具未提供总数；实际条目见raw/F6_2_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F6/3|web.run|risk aware agent selection autonomous driving prediction|工具未提供总数；实际条目见raw/F6_3_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F6/4|web.run|planning critical agents identification prediction importance|工具未提供总数；实际条目见raw/F6_4_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F7/1|web.run|oracle gap learned feature subset selection|工具未提供总数；实际条目见raw/F7_1_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F7/2|web.run|oracle upper bound deployable selector trajectory prediction|工具未提供总数；实际条目见raw/F7_2_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F7/3|web.run|realizable gain oracle dynamic feature selection|工具未提供总数；实际条目见raw/F7_3_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|
|F7/4|web.run|prospective evaluation learned selection oracle algorithm selection|工具未提供总数；实际条目见raw/F7_4_web.txt|跨源去重按上述卡片；新闻/Oracle品牌/普通agentic非论文结果剔除|

## 最后一轮（用户将9篇更正为7篇）

仅七起点；复用同日已取得的公开API引用边，补齐Soft Attention及Dynamic前向兜底，不冒称所有边重新抓取。

|起点arXiv|后向|S2前向|额外来源|
|---|---:|---:|---|
|2506.18291|18|0|原始probe时间见raw/r4_final_edge_counts.json|
|2509.19789|19|0|原始probe时间见raw/r4_final_edge_counts.json|
|2511.00126|40|0|S2前向五次429后OpenAlex 1条|
|2410.07191|64|12|原始probe时间见raw/r4_final_edge_counts.json|
|2606.31157|36|1|原始probe时间见raw/r4_final_edge_counts.json|
|2106.15321|38|0|原始probe时间见raw/r4_final_edge_counts.json|
|2312.04540|75|12|原始probe时间见raw/r4_final_edge_counts.json|

新增A：#83 GP-Graph（Curb后向）、#84 RobustTraj与#85 S-ATTack（Sim-to-Real后向）；#82 AdvDO此前已入A，不重复算末轮新增。#37升回A来自原B复核，不是新雪球发现。原已有Human Counterfactual仍保留A，不受新增范围重新降级。
完整278记录筛查见FINAL_SNOWBALL_SCREENING.md及raw/r4_final_screening.json；新候选未再滚雪球。**本轮新增A=3，因此不收敛。**

## 本轮补完与范围检索

原26未完成A：21篇完成正文及附录，GameAD正文完成但补充缺失，4项全文缺失。另#37升A并全读，三篇新增A中GP-Graph/RobustTraj全读、S-ATTack正文读完但补充未取得。
F6/F7剩余API前30题名及网页返回已检查。新增B包括Social/Multi-Transmotion、SGCN、因果域表示/潜变量工作及F6规划/上下文边界；逐项摘要/设定及理由见卡片。SWIFT模拟退火的随机增删换是拓扑代价优化内部提案，不是随机选择基线或未来误差oracle；Conductor是V2X贡献者选择，遵用户指定只记B。
F7附加算法选择两篇：ASlib、Automated Algorithm Selection综述；动态分类器两篇：Ko等、Cruz等。只用于范式出处，不入A，不计60上限。
公开全文补齐优先使用arXiv及出版方；MDPI页面/PDF部分429或403后使用同一出版方公开mdpi-res交付地址；未登录、未使用镜像。
本轮末尾网页查询（工具未给精确时分秒/总数）：完整题名+supplementary检索S-ATTack；Conductor+2609.04364；SWIFT+3709672；四个DOI 3709672/3648622/11423718/3672627；CASTNet Motion Prediction pdf Mortlock；SWIFT Small-World Interaction arxiv；STRAP Risk-Attentive arxiv；SC-Mamba Causal Disentanglement；Atten-LTC-MoE及10.3390/s26020479；Rethinking Trajectory Forecasting Evaluation dataset；#33完整题名pdf；GameAD 2604.05449 supplementary；S-ATTack supplementary Saadatnejad。
关键结果：SWIFT arXiv2607.09741，STRAP2507.08563；CHGNet机构公开PDF22页；SC-Mamba作者预印本preprints.org/manuscript/202607.2010；CASTNet作者索引web502、公开GET200但仅链接ACM摘要页；S-ATTack项目与GitHub无单列supp；#33未找到开放稿。

## R4公开GET逐请求索引

|probe|首次时间|状态序列|端点|
|---|---|---|---|
|paper_2104.01528_probe.json|2026-11-08T15:22:11+08:00|200|https://arxiv.org/pdf/2104.01528|
|paper_2107.10297_probe.json|2026-11-08T15:32:45+08:00|200|https://arxiv.org/pdf/2107.10297|
|paper_2107.14202_probe.json|2026-11-08T15:22:09+08:00|200|https://arxiv.org/pdf/2107.14202|
|paper_2108.10879_probe.json|2026-11-08T15:22:05+08:00|200|https://arxiv.org/pdf/2108.10879|
|paper_2111.14820_probe.json|2026-11-08T15:22:06+08:00|200|https://arxiv.org/pdf/2111.14820|
|paper_2205.12423_probe.json|2026-11-08T15:13:02+08:00|200|https://arxiv.org/pdf/2205.12423|
|paper_2207.09953_probe.json|2026-11-08T15:22:13+08:00|200|https://arxiv.org/pdf/2207.09953|
|paper_2208.00094_probe.json|2026-11-08T15:22:04+08:00|200|https://arxiv.org/pdf/2208.00094|
|paper_2209.08744_probe.json|2026-11-08T14:48:28+08:00|200|https://arxiv.org/pdf/2209.08744|
|paper_2210.14222_probe.json|2026-11-08T14:48:23+08:00|200|https://arxiv.org/pdf/2210.14222|
|paper_2211.16197_probe.json|2026-11-08T14:52:20+08:00|200|https://arxiv.org/pdf/2211.16197|
|paper_2212.03806_probe.json|2026-11-08T14:50:32+08:00|200|https://arxiv.org/pdf/2212.03806|
|paper_2302.08635_probe.json|2026-11-08T15:22:14+08:00|200|https://arxiv.org/pdf/2302.08635|
|paper_2303.05078_probe.json|2026-11-08T15:19:00+08:00|200|https://arxiv.org/pdf/2303.05078|
|paper_2307.05624_probe.json|2026-11-08T15:22:17+08:00|200|https://arxiv.org/pdf/2307.05624|
|paper_2307.09065_probe.json|2026-11-08T14:48:23+08:00|200|https://arxiv.org/pdf/2307.09065|
|paper_2307.10026_probe.json|2026-11-08T15:13:02+08:00|200|https://arxiv.org/pdf/2307.10026|
|paper_2307.16517_probe.json|2026-11-08T15:19:00+08:00|200|https://arxiv.org/pdf/2307.16517|
|paper_2311.15512_probe.json|2026-11-08T15:19:31+08:00|200|https://arxiv.org/pdf/2311.15512|
|paper_2312.16168_probe.json|2026-11-08T15:22:04+08:00|200|https://arxiv.org/pdf/2312.16168|
|paper_2409.14984_probe.json|2026-11-08T14:48:23+08:00|200|https://arxiv.org/pdf/2409.14984|
|paper_2410.19639_probe.json|2026-11-08T15:32:45+08:00|404|https://arxiv.org/pdf/2410.19639|
|paper_2411.02673_probe.json|2026-11-08T15:22:04+08:00|200|https://arxiv.org/pdf/2411.02673|
|paper_2505.00213_probe.json|2026-11-08T14:50:32+08:00|200|https://arxiv.org/pdf/2505.00213|
|paper_2507.08563_probe.json|2026-11-08T15:31:01+08:00|200|https://arxiv.org/pdf/2507.08563|
|paper_2507.23318_probe.json|2026-11-08T15:13:13+08:00|200|https://arxiv.org/pdf/2507.23318|
|paper_2509.10080_probe.json|2026-11-08T15:32:45+08:00|200|https://arxiv.org/pdf/2509.10080|
|paper_2602.13936_probe.json|2026-11-08T15:22:06+08:00|200|https://arxiv.org/pdf/2602.13936|
|paper_2603.00696_probe.json|2026-11-08T15:19:30+08:00|200|https://arxiv.org/pdf/2603.00696|
|paper_2603.18166_probe.json|2026-11-08T14:48:26+08:00|200|https://arxiv.org/pdf/2603.18166|
|paper_2603.21104_probe.json|2026-11-08T15:13:04+08:00|200|https://arxiv.org/pdf/2603.21104|
|paper_2604.12425_probe.json|2026-11-08T15:22:20+08:00|200|https://arxiv.org/pdf/2604.12425|
|paper_2604.14563_probe.json|2026-11-08T15:13:15+08:00|200|https://arxiv.org/pdf/2604.14563|
|paper_2604.16783_probe.json|2026-11-08T14:48:26+08:00|200|https://arxiv.org/pdf/2604.16783|
|paper_2605.14110_probe.json|2026-11-08T15:13:13+08:00|200|https://arxiv.org/pdf/2605.14110|
|paper_2607.00191_probe.json|2026-11-08T15:13:24+08:00|200|https://arxiv.org/pdf/2607.00191|
|paper_2607.00296_probe.json|2026-11-08T15:13:12+08:00|200|https://arxiv.org/pdf/2607.00296|
|paper_2607.09741_probe.json|2026-11-08T15:31:01+08:00|200|https://arxiv.org/pdf/2607.09741|
|paper_2607.10630_probe.json|2026-11-08T15:13:03+08:00|200|https://arxiv.org/pdf/2607.10630|
|paper_2609.04364_probe.json|2026-11-08T15:31:01+08:00|200|https://arxiv.org/pdf/2609.04364|
|paper_2609.22582_probe.json|2026-11-08T15:13:02+08:00|200|https://arxiv.org/pdf/2609.22582|
|paper_2609.32863_probe.json|2026-11-08T15:13:22+08:00|200|https://arxiv.org/pdf/2609.32863|
|paper_2609.33166_probe.json|2026-11-08T15:13:22+08:00|200|https://arxiv.org/pdf/2609.33166|
|paper_2610.40935_probe.json|2026-11-08T15:13:18+08:00|200|https://arxiv.org/pdf/2610.40935|
|r4_33_arxiv_probe.json|2026-11-08T14:51:24+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22Enhancing%20pedestrian%20trajectory%20prediction%20with%20dynamic%20interaction%20pruning%20and%20dual-path%20encoding%22&max_results=5|
|r4_33_oa_corrected_probe.json|2026-11-08T14:51:24+08:00|200|https://api.openalex.org/works/https://doi.org/10.1007/s13042-025-02973-7|
|r4_33_oa_probe.json|2026-11-08T14:50:28+08:00|404|https://api.openalex.org/works/10.1007/s13042-025-02973-7|
|r4_33_publisher_probe.json|2026-11-08T14:51:25+08:00|200|https://doi.org/10.1007/s13042-025-02973-7|
|r4_40_probe.json|2026-11-08T14:52:11+08:00|403|https://ietresearch.onlinelibrary.wiley.com/doi/pdf/10.1049/itr2.12502|
|r4_46_arxiv_probe.json|2026-11-08T14:51:24+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22PSN%20Game%3A%20Game-theoretic%20Prediction%20and%20Planning%20via%20a%20Player%20Selection%20Network%22&max_results=5|
|r4_46_final_probe.json|2026-11-08T14:52:11+08:00|403|https://openreview.net/pdf?id=Deic1dC9fU|
|r4_46_oa_corrected_probe.json|2026-11-08T14:51:24+08:00|200|https://api.openalex.org/works/https://doi.org/10.65109/nzap5192|
|r4_46_oa_probe.json|2026-11-08T14:50:28+08:00|404|https://api.openalex.org/works/10.65109/nzap5192|
|r4_46_publisher_probe.json|2026-11-08T14:51:25+08:00|403|https://doi.org/10.65109/nzap5192|
|r4_49_publisher_probe.json|2026-11-08T15:20:05+08:00|200|https://mdpi-res.com/d_attachment/vehicles/vehicles-08-00177/article_deploy/vehicles-08-00177.pdf|
|r4_50_arxiv_probe.json|2026-11-08T14:51:24+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22Physics-Guided%20Interaction%20Sparsification%20for%20Efficient%20Ego%20Trajectory%20Prediction%22&max_results=5|
|r4_50_oa_corrected_probe.json|2026-11-08T14:51:24+08:00|200|https://api.openalex.org/works/https://doi.org/10.47001/irjiet/2026.106001|
|r4_50_oa_probe.json|2026-11-08T14:50:28+08:00|404|https://api.openalex.org/works/10.47001/irjiet/2026.106001|
|r4_50_probe.json|2026-11-08T14:52:11+08:00|200|https://irjiet.com/common_src/article_file/IRJIET1060011780650244.pdf|
|r4_50_publisher_probe.json|2026-11-08T14:51:25+08:00|200|https://doi.org/10.47001/irjiet/2026.106001|
|r4_51_arxiv_probe.json|2026-11-08T14:51:25+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22PLMT-Net%3A%20A%20Physics-Aware%20Lightweight%20Network%20for%20Multi-Agent%20Trajectory%20Prediction%20in%20Interactive%20Driving%20Scenarios%22&max_results=5|
|r4_51_oa_corrected_probe.json|2026-11-08T14:51:25+08:00|200|https://api.openalex.org/works/https://doi.org/10.3390/drones9120826|
|r4_51_oa_probe.json|2026-11-08T14:50:29+08:00|404|https://api.openalex.org/works/10.3390/drones9120826|
|r4_51_probe.json|2026-11-08T14:52:11+08:00|403|https://www.mdpi.com/2504-446X/9/12/826/pdf?version=1764332513|
|r4_51_publisher_probe.json|2026-11-08T15:08:34+08:00|200|https://mdpi-res.com/d_attachment/drones/drones-09-00826/article_deploy/drones-09-00826.pdf|
|r4_52_arxiv_probe.json|2026-11-08T14:51:27+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22Trajectory%20prediction%20via%20proposal%20guided%20transformer%20with%20out%20way%20attention%22&max_results=5|
|r4_52_oa_corrected_probe.json|2026-11-08T14:51:27+08:00|200|https://api.openalex.org/works/https://doi.org/10.1038/s41598-025-97244-4|
|r4_52_oa_probe.json|2026-11-08T14:50:29+08:00|404|https://api.openalex.org/works/10.1038/s41598-025-97244-4|
|r4_52_probe.json|2026-11-08T14:52:11+08:00|200|https://www.nature.com/articles/s41598-025-97244-4.pdf|
|r4_52_publisher_probe.json|2026-11-08T14:51:28+08:00|200|https://doi.org/10.1038/s41598-025-97244-4|
|r4_61_arxiv_probe.json|2026-11-08T14:51:28+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22Towards%20explainable%20motion%20prediction%20using%20heterogeneous%20graph%20representations%22&max_results=5|
|r4_61_oa_corrected_probe.json|2026-11-08T14:51:29+08:00|200|https://api.openalex.org/works/https://doi.org/10.1016/j.trc.2023.104405|
|r4_61_oa_probe.json|2026-11-08T14:50:30+08:00|404|https://api.openalex.org/works/10.1016/j.trc.2023.104405|
|r4_61_publisher_probe.json|2026-11-08T14:51:29+08:00|200|https://doi.org/10.1016/j.trc.2023.104405|
|r4_68_arxiv_probe.json|2026-11-08T14:51:29+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22An%20Interpretable%20and%20Edge%20Deployable%20Spatio-Temporal%20Trajectory%20Prediction%20for%20Autonomous%20Driving%22&max_results=5|
|r4_68_oa_corrected_probe.json|2026-11-08T14:51:29+08:00|200|https://api.openalex.org/works/https://doi.org/10.3390/s26154692|
|r4_68_oa_probe.json|2026-11-08T14:50:30+08:00|404|https://api.openalex.org/works/10.3390/s26154692|
|r4_68_probe.json|2026-11-08T15:07:51+08:00|403|https://www.researchgate.net/publication/journal/Sensors-1424-8220/publication/410761539_An_Interpretable_and_Edge_Deployable_Spatio-Temporal_Trajectory_Prediction_for_Autonomous_Driving/links/6a7cf94f88c14164adf9fa26/An-Interpretable-and-Edge-Deployable-Spatio-Temporal-Trajectory-Prediction-for-Autonomous-Driving.pdf|
|r4_68_publisher_probe.json|2026-11-08T15:08:32+08:00|200|https://mdpi-res.com/d_attachment/sensors/sensors-26-04692/article_deploy/sensors-26-04692.pdf|
|r4_69_arxiv_probe.json|2026-11-08T14:51:31+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22FJMP%3A%20Factorized%20Joint%20Multi-Agent%20Motion%20Prediction%20over%20Learned%20Directed%20Acyclic%20Interaction%20Graphs%22&max_results=5|
|r4_69_oa_corrected_probe.json|2026-11-08T14:51:31+08:00|200|https://api.openalex.org/works/https://doi.org/10.1109/cvpr52729.2023.01321|
|r4_69_oa_probe.json|2026-11-08T14:50:30+08:00|404|https://api.openalex.org/works/10.1109/cvpr52729.2023.01321|
|r4_69_publisher_probe.json|2026-11-08T14:51:32+08:00|202|https://doi.org/10.1109/cvpr52729.2023.01321|
|r4_arxiv_abs_probe.json|2026-11-08T14:47:48+08:00|200|https://arxiv.org/abs/2207.03586|
|r4_arxiv_api_probe.json|2026-11-08T14:47:48+08:00|200|https://export.arxiv.org/api/query?search_query=all:CausalAgents&max_results=1|
|r4_arxiv_pdf_probe.json|2026-11-08T14:47:48+08:00|200|https://arxiv.org/pdf/2207.03586|
|r4_atten_probe.json|2026-11-08T15:32:50+08:00|200|https://mdpi-res.com/d_attachment/sensors/sensors-26-00479/article_deploy/sensors-26-00479.pdf|
|r4_cast_author_probe.json|2026-11-08T15:39:51+08:00|200|https://aicps.eng.uci.edu/2024-2/|
|r4_dgg_supp_probe.json|2026-11-08T14:59:47+08:00|200|https://openaccess.thecvf.com/content/ICCV2023/supplemental/Saha_Learning_Adaptive_Neighborhoods_ICCV_2023_supplemental.pdf|
|r4_dynamic_oa_citations_probe.json|2026-11-08T15:20:38+08:00|200|https://api.openalex.org/works?filter=cites:W4415935661&per-page=200|
|r4_dynamic_oa_probe.json|2026-11-08T15:20:37+08:00|200|https://api.openalex.org/works/https://doi.org/10.48550/arXiv.2511.00126|
|r4_oa_cites_probe.json|2026-11-08T14:47:49+08:00|200|https://api.openalex.org/works?filter=cites:W4401413975&per-page=1|
|r4_oa_record_probe.json|2026-11-08T14:47:49+08:00|200|https://api.openalex.org/works/W4401413975|
|r4_oa_search_probe.json|2026-11-08T14:47:48+08:00|200|https://api.openalex.org/works?search=CausalAgents&per-page=1|
|r4_plant_supp_probe.json|2026-11-08T14:54:54+08:00|200|https://www.katrinrenz.de/plant/resources/PlanT_supp.pdf|
|s2_arXiv_2106.15321_citations_0_probe.json|2026-11-08T15:13:34+08:00|429→200|https://api.semanticscholar.org/graph/v1/paper/arXiv:2106.15321/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0|
|s2_arXiv_2106.15321_record_probe.json|2026-11-08T15:13:31+08:00|429→200|https://api.semanticscholar.org/graph/v1/paper/arXiv:2106.15321?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl|
|s2_arXiv_2106.15321_references_0_probe.json|2026-11-08T15:13:37+08:00|200|https://api.semanticscholar.org/graph/v1/paper/arXiv:2106.15321/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0|

## 历史批次：仅保留审计轨迹，旧规模停止/未读数量均已被上文更新

以下为R3交付原文；不代表当前结论。

# CL112检索日志（R3最新状态）

## 0.1访问探测表全文

| 端点 | 时间（2026-11-08，UTC+08:00） | HTTP/工具返回 | 是否可用 |
|---|---|---|---|
| [arXiv摘要](https://arxiv.org/abs/2207.03586) | 13:07:35 | 200 | 是 |
| [arXiv全文](https://arxiv.org/pdf/2207.03586) | 13:07:35 | 200 | 是，有效PDF头 |
| [arXiv API（HTTP）](http://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [arXiv API（HTTPS）](https://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [S2前向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/citations?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [S2网页](https://www.semanticscholar.org/search?q=agent%20selection%20trajectory%20prediction&sort=relevance) | 13:07:36 | 202，空响应 | 否 |
| [S2后向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/references?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [OpenReview首页](https://openreview.net) | 13:07:36 | 200 | 是 |
| [Google Scholar](https://scholar.google.com/scholar?q=agent+selection+trajectory+prediction) | 13:07:36 | 200 | 未核验：转Google sgsync，非有效检索结果 |
| [OpenAlex关键词](https://api.openalex.org/works?search=CausalAgents&per-page=30) | 13:07:36 | 200 | 是 |
| [IEEE首页](https://ieeexplore.ieee.org) | 13:07:37 | 200 | 是 |
| [ACM首页](https://dl.acm.org) | 13:07:39 | 403 | 否 |
| [CVF首页](https://openaccess.thecvf.com) | 13:07:37 | 200 | 是 |
| [S2关键词](https://api.semanticscholar.org/graph/v1/paper/search?query=agent%20selection%20trajectory&fields=title,year,externalIds,venue,abstract&limit=100) | 13:07:35—13:08:08 | 429 → 429 → 429 → 429 → 429 | 否 |
| [OpenAlex后向记录](https://api.openalex.org/works/W4401413975) | 13:08:08 | 200 | 是，referenced_works 42条 |
| [OpenAlex前向](https://api.openalex.org/works?filter=cites:W4401413975&per-page=30) | 13:08:09 | 200 | 是 |
| web.run 通用搜索 | 当日；工具未给具体时间戳 | 28组原分面均有返回；无HTTP/全网总命中数 | 搜索可用，不代表结果原站可用 |
| [作者原稿PDF](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf) | 13:14:24 | 200，有效PDF，6页 | 是 |
| [KnowMTP OpenReview](https://openreview.net/forum?id=UrAfgOOzMd) | 当日；工具未给具体时分秒 | browser verification | 该页不可用，未绕过 |
| [Ko出版记录](https://doi.org/10.1016/j.patcog.2007.10.015)、[Cruz出版记录](https://doi.org/10.1016/j.inffus.2017.09.010) | 当日；工具未给具体时分秒 | 出版方直接打开403；公开搜索返回摘要/设定片段 | 片段可用，全文未取得 |
| R3 [r3_public_arxiv_abs](https://arxiv.org/abs/2207.03586) | 14:20:37 | 200 | 是 |
| R3 [r3_public_arxiv_api](https://export.arxiv.org/api/query?search_query=all%3ACausalAgents&max_results=1) | 14:20:38 | 200 | 是 |
| R3 [r3_public_arxiv_pdf](https://arxiv.org/pdf/2207.03586) | 14:20:38 | 200 | 是 |
| R3 [r3_public_oa_citations](https://api.openalex.org/works?filter=cites:W4401413975&per-page=1) | 14:20:40 | 200 | 是 |
| R3 [r3_public_oa_record](https://api.openalex.org/works/W4401413975) | 14:20:40 | 200 | 是 |
| R3 [r3_public_oa_search](https://api.openalex.org/works?search=CausalAgents&per-page=1) | 14:20:39 | 200 | 是 |
| R3 [r3_knowmtp](https://openaccess.thecvf.com/content/CVPR2026F/papers/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.pdf) | 14:26:06 | 200 | 是 |
| R3 [r3_know_openreview](https://openreview.net/pdf?id=UrAfgOOzMd) | 14:28:52 | 403 | 否 |
| R3 [r3_know_cvf_page](https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html) | 14:28:52 | 200 | 是 |
| R3 [r3_know_supp](https://openaccess.thecvf.com/content/CVPR2026F/supplemental/Bai_KnowMTP_A_Knowledge-Guided_CVPRF_2026_supplemental.pdf) | 14:28:53 | 200 | 是 |
| R3 [r3_resp_s2](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/IROS55552.2023.10341712?fields=title,year,venue,openAccessPdf,externalIds) | 14:29:45 | 200 | 是 |
| R3 [r3_resp_oa](https://api.openalex.org/works/https://doi.org/10.1109/IROS55552.2023.10341712) | 14:28:55 | 200 | 是 |
| R3 [r3_resp_ieee](https://ieeexplore.ieee.org/document/10341712) | 14:29:46 | 202 | 否 |
| R3默认沙箱网络 | 14:20:21 | arXiv摘要/PDF/API均DNS失败 | 环境限制；公开GET获准后均200，非必需源不可用 |
| R3网页检索 | 当日；工具未给时分秒 | 题名/作者/域名查询有返回；精确目标无匹配时另记 | 可用；不把无匹配当不可访问 |

必需A arXiv摘要/全文/API通过；必需B OpenAlex搜索/参考文献/前向通过。公开无认证GET，无key、cookie、mailto、镜像、禁运绕过或实验服务器。

**收窄范围后的规模停止报告，非完成版审计。** A 级去重候选 51 项：全文及附录已读 25 篇，未完成 26 项；B 级 35 项：4 篇 F7 范式文献及4篇降级边界项已读摘要/实验设定，其余27项实验设定未完成。A从50增至51，触发用户最新“超过50篇停下报告”。两项Zenodo软件/论文线索的书目身份仍待核，按直接风险候选计数；不冒称51篇均已核实发表。没有达到连续两轮无新增。

已读20篇按用户要求保留A；其余按输入agent操作或预测中的oracle/部署选择比较筛选，原81项中31项降B、50项保留A；A滚雪球新增AdvDO为第51项。C2宽泛范式和C6纪律不再主张新颖性。

## R3优先检索与阅读专项

2026-11-08；详细时间和端点见下列原始probe。#47完整题名、#48 ti:CauseGuard、作者au:Peisen_Yang OR au:Yang_Peisen，arXiv各0；三个查询原文及返回保存在raw/r3_priority_sources.json。
网页查询（总命中数工具未提供）：`"Model-aware neighbor selection" "Peisen"`；`"CauseGuard" "Peisen"`；`"leave-one-agent-out sensitivity distillation"`；`"CauseGuard" "mechanism-consistency"`；`"Model-aware neighbor selection"`；`"CauseGuard" "Yang"`；`"Peisen Yang" trajectory forecasting`；`"Model-aware neighbor selection" OR "CauseGuard"`（arxiv/openreview域）；`"Model-aware neighbor selection" site:arxiv.org OR site:openreview.net`；`"CauseGuard" site:arxiv.org OR site:openreview.net`；`"Peisen Yang" "Tongji" homepage`；`"Yang Peisen" "neighbor"`；`"Model-aware neighbor selection" site:openreview.net`；`"CauseGuard" site:arxiv.org`。选中：Zenodo两条软件记录；未找到可核的公开论文稿/作者主页。raw/r3_priority_web1–3.json保留前12组返回。
KnowMTP查询：`"KnowMTP" trajectory paper`、`"KnowMTP" Lu`，arXiv `all:KnowMTP`0；OpenReview PDF403；第三方目录只作CVF链接发现，不作内容证据。CVF正文/补充PDF及HTML公开GET200；作者主页KnowMTP链接误复用另一论文DOI，不据此核实内容。读10+1页。
其余优先查询：`"Interpretable Trajectory Prediction" "pdf" Hsu`、`"responsibility" "Hsu" site:web.stanford.edu pdf`、`"Interpretable Trajectory Prediction" site:arxiv.org`、`"Interpretable Trajectory Prediction" site:openreview.net`；arXiv题名+responsibility0；OA/S2 closed；IEEE空；Princeton/NVIDIA/Hsu/UW公开页面未见论文原稿。#35/59/60/56 arXiv PDF各200，读5/8/17/11页。

## R3 A级滚雪球（第一轮续做，未收敛）

起点 #60 arXiv:2312.04540。S2单篇记录五次429（14:32:00–14:32:32），OpenAlex关键词备用14:32:50成功并匹配CVPR2025正式记录；后向75、前向12均200。查阅全部题名，后向前11条摘要已筛。新增：AdvDO arXiv:2209.08744（2022），随后arXiv摘要页在线核对题名/作者/任务；A从50到51，立即停止检索和阅读。其他masking/攻击等候选未完成范围判定，不记无关、不擅自降B。
未对B滚雪球；未满足两轮无新增。原始返回raw/snowball_arXiv_2312.04540.json；新停止点raw/SCALE_STOP_R3.json。

## R3逐请求索引

|probe|时间|状态|端点|
|---|---|---|---|
|focused_Sim_to_Real_Causal_Transfer_oa_probe.json|2026-11-08T14:32:50+08:00|200|https://api.openalex.org/works?search=Sim-to-Real+Causal+Transfer&per-page=10|
|paper_2312.04540_probe.json|2026-11-08T14:26:14+08:00|200|https://arxiv.org/pdf/2312.04540|
|r3_arxiv_abs_probe.json|2026-11-08T14:20:21+08:00|None|https://arxiv.org/abs/2207.03586|
|r3_arxiv_api_probe.json|2026-11-08T14:20:21+08:00|None|https://export.arxiv.org/api/query?search_query=all%3ACausalAgents&max_results=1|
|r3_arxiv_pdf_probe.json|2026-11-08T14:20:21+08:00|None|https://arxiv.org/pdf/2207.03586|
|r3_author_probe.json|2026-11-08T14:21:49+08:00|200|https://export.arxiv.org/api/query?search_query=au%3A%22Peisen_Yang%22+OR+au%3A%22Yang_Peisen%22&max_results=100|
|r3_cause_title_probe.json|2026-11-08T14:21:48+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22CauseGuard%22&max_results=100|
|r3_know_arxiv_probe.json|2026-11-08T14:28:52+08:00|200|https://export.arxiv.org/api/query?search_query=all%3AKnowMTP&max_results=50|
|r3_know_cvf_page_probe.json|2026-11-08T14:28:52+08:00|200|https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html|
|r3_know_openreview_probe.json|2026-11-08T14:28:52+08:00|403|https://openreview.net/pdf?id=UrAfgOOzMd|
|r3_know_supp_probe.json|2026-11-08T14:28:53+08:00|200|https://openaccess.thecvf.com/content/CVPR2026F/supplemental/Bai_KnowMTP_A_Knowledge-Guided_CVPRF_2026_supplemental.pdf|
|r3_knowmtp_probe.json|2026-11-08T14:26:06+08:00|200|https://openaccess.thecvf.com/content/CVPR2026F/papers/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.pdf|
|r3_model_title_probe.json|2026-11-08T14:21:48+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22Model-aware+neighbor+selection+for+vehicle+motion+forecasting+via+leave-one-agent-out+sensitivity+distillation%22&max_results=100|
|r3_orcid_probe.json|2026-11-08T14:21:51+08:00|200|https://orcid.org/0009-0006-0214-5301|
|r3_public_arxiv_abs_probe.json|2026-11-08T14:20:37+08:00|200|https://arxiv.org/abs/2207.03586|
|r3_public_arxiv_api_probe.json|2026-11-08T14:20:38+08:00|200|https://export.arxiv.org/api/query?search_query=all%3ACausalAgents&max_results=1|
|r3_public_arxiv_pdf_probe.json|2026-11-08T14:20:38+08:00|200|https://arxiv.org/pdf/2207.03586|
|r3_public_oa_citations_probe.json|2026-11-08T14:20:40+08:00|200|https://api.openalex.org/works?filter=cites:W4401413975&per-page=1|
|r3_public_oa_record_probe.json|2026-11-08T14:20:40+08:00|200|https://api.openalex.org/works/W4401413975|
|r3_public_oa_search_probe.json|2026-11-08T14:20:39+08:00|200|https://api.openalex.org/works?search=CausalAgents&per-page=1|
|r3_resp_arxiv_probe.json|2026-11-08T14:28:54+08:00|200|https://export.arxiv.org/api/query?search_query=ti%3A%22Interpretable%20Trajectory%20Prediction%22%20AND%20all%3Aresponsibility&max_results=50|
|r3_resp_ieee_probe.json|2026-11-08T14:29:46+08:00|202|https://ieeexplore.ieee.org/document/10341712|
|r3_resp_oa_probe.json|2026-11-08T14:28:55+08:00|200|https://api.openalex.org/works/https://doi.org/10.1109/IROS55552.2023.10341712|
|r3_resp_s2_probe.json|2026-11-08T14:29:45+08:00|200|https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/IROS55552.2023.10341712?fields=title,year,venue,openAccessPdf,externalIds|
|r3_zenodo_23255636_probe.json|2026-11-08T14:21:51+08:00|410|https://zenodo.org/api/records/23255636|
|r3_zenodo_23261309_probe.json|2026-11-08T14:21:50+08:00|200|https://zenodo.org/api/records/23261309|
|r3_zenodo_23266553_probe.json|2026-11-08T14:21:49+08:00|200|https://zenodo.org/api/records/23266553|
|s2_arXiv_2312.04540_citations_0_probe.json|2026-11-08T14:32:33+08:00|200|https://api.semanticscholar.org/graph/v1/paper/arXiv:2312.04540/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0|
|s2_arXiv_2312.04540_record_probe.json|2026-11-08T14:32:00+08:00|429→429→429→429→429|https://api.semanticscholar.org/graph/v1/paper/arXiv:2312.04540?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl|
|s2_arXiv_2312.04540_references_0_probe.json|2026-11-08T14:32:33+08:00|200|https://api.semanticscholar.org/graph/v1/paper/arXiv:2312.04540/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0|

## 之前批次的查询与停止历史（原样保留）

下文81/80、20篇已读、A/B分级及“未完成KnowMTP”等表述仅描述R3恢复前历史，不代表当前状态；以本文件开头和AB_RECLASSIFICATION为准。保留原查询、命中清单及错误记录以供审计。

# CL112 v2 检索日志

## 0.1 访问探测全文

| 端点 | 时间（2026-11-08，UTC+08:00） | HTTP/工具返回 | 是否可用 |
|---|---|---|---|
| [arXiv摘要](https://arxiv.org/abs/2207.03586) | 13:07:35 | 200 | 是 |
| [arXiv全文](https://arxiv.org/pdf/2207.03586) | 13:07:35 | 200 | 是，有效PDF头 |
| [arXiv API（HTTP）](http://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [arXiv API（HTTPS）](https://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [S2前向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/citations?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [S2网页](https://www.semanticscholar.org/search?q=agent%20selection%20trajectory%20prediction&sort=relevance) | 13:07:36 | 202，空响应 | 否 |
| [S2后向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/references?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [OpenReview首页](https://openreview.net) | 13:07:36 | 200 | 是 |
| [Google Scholar](https://scholar.google.com/scholar?q=agent+selection+trajectory+prediction) | 13:07:36 | 200 | 未核验：转Google sgsync，非有效检索结果 |
| [OpenAlex关键词](https://api.openalex.org/works?search=CausalAgents&per-page=30) | 13:07:36 | 200 | 是 |
| [IEEE首页](https://ieeexplore.ieee.org) | 13:07:37 | 200 | 是 |
| [ACM首页](https://dl.acm.org) | 13:07:39 | 403 | 否 |
| [CVF首页](https://openaccess.thecvf.com) | 13:07:37 | 200 | 是 |
| [S2关键词](https://api.semanticscholar.org/graph/v1/paper/search?query=agent%20selection%20trajectory&fields=title,year,externalIds,venue,abstract&limit=100) | 13:07:35—13:08:08 | 429 → 429 → 429 → 429 → 429 | 否 |
| [OpenAlex后向记录](https://api.openalex.org/works/W4401413975) | 13:08:08 | 200 | 是，referenced_works 42条 |
| [OpenAlex前向](https://api.openalex.org/works?filter=cites:W4401413975&per-page=30) | 13:08:09 | 200 | 是 |
| web.run 通用搜索 | 当日；工具未给具体时间戳 | 28组原分面均有返回；无HTTP/全网总命中数 | 搜索可用，不代表结果原站可用 |
| [作者原稿PDF](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf) | 13:14:24 | 200，有效PDF，6页 | 是 |
| [KnowMTP OpenReview](https://openreview.net/forum?id=UrAfgOOzMd) | 当日；工具未给具体时分秒 | browser verification | 该页不可用，未绕过 |
| [Ko出版记录](https://doi.org/10.1016/j.patcog.2007.10.015)、[Cruz出版记录](https://doi.org/10.1016/j.inffus.2017.09.010) | 当日；工具未给具体时分秒 | 出版方直接打开403；公开搜索返回摘要/设定片段 | 片段可用，全文未取得 |

必需A通过：arXiv摘要、全文、检索API有效。必需B通过：OpenAlex搜索、前向与后向记录有效。S2关键词5次429，按2/4/8/16秒退避后换OpenAlex；记录/引用端点部分可用。可选平台拒绝只记录，不整体停止。只用无认证公开GET，无key、token、cookie、登录、mailto、镜像或绕过付费墙。

A 级去重候选81项，全文已读20篇、待核实61项；用户新增F7两组各2篇B级，共4篇，均不计入A/80。按用户更新的规模停止条件停止继续检索/阅读，保留未完成事项，不宣称审计完成或检索收敛。

## 原协议分面检索

截止2026-11-08。7分面×4组×3来源，共84次原协议查询请求；56次API返回1209条（含重复），每次最多30条。请求完成不等于全部人工筛查完成。F1–F5的API题名已查看，选中摘要深筛只是部分；F6/F7原分面及网页结果未全面人工核查。规模停止时未筛条目不记为无关。

### F1_1_arxiv

- 查询：`(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"agent selection" OR all:"relevant agents") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:20+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3A%22agent+selection%22+OR+all%3A%22relevant+agents%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：5；返回：5。
- 已进入A清单的命中：#1 [SIMMF: Semantics-aware Interactive Multiagent Motion Forecasting for Autonomous Vehicle Driving](http://arxiv.org/abs/2306.14941v2)；#2 [Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction](http://arxiv.org/abs/2203.04421v2)；#3 [Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](http://arxiv.org/abs/2405.13152v5)；#4 [Efficient Baselines for Motion Prediction in Autonomous Driving](http://arxiv.org/abs/2309.03387v2)；#5 [Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling](http://arxiv.org/abs/2605.13646v2)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [SIMMF: Semantics-aware Interactive Multiagent Motion Forecasting for Autonomous Vehicle Driving](http://arxiv.org/abs/2306.14941v2)
2. [Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction](http://arxiv.org/abs/2203.04421v2)
3. [Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](http://arxiv.org/abs/2405.13152v5)
4. [Efficient Baselines for Motion Prediction in Autonomous Driving](http://arxiv.org/abs/2309.03387v2)
5. [Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling](http://arxiv.org/abs/2605.13646v2)

### F1_1_openalex

- 查询：`trajectory prediction agent selection relevant agents`
- 日期：2026-11-08T13:09:20+08:00
- 端点：https://api.openalex.org/works?search=trajectory+prediction+agent+selection+relevant+agents&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：114952；返回：30。
- 已进入A清单的命中：#2 [KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/cvprf71909.2026.00099)；#23 [PSN Game: Game-theoretic Prediction and Planning via a Player Selection Network](https://doi.org/10.65109/nzap5192)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [LaPred: Lane-Aware Prediction of Multi-Modal Future Trajectories of Dynamic Agents](https://doi.org/10.1109/cvpr46437.2021.01440)
2. [KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/cvprf71909.2026.00099)
3. [Agent-as-a-Judge: Evaluate Agents with Agents](https://doi.org/10.48550/arxiv.2410.10934)
4. [Visual attention prediction improves performance of autonomous drone racing agents](https://doi.org/10.1371/journal.pone.0264471)
5. [Human motion trajectory prediction: a survey](https://doi.org/10.1177/0278364920917446)
6. [MTP-GO: Graph-Based Probabilistic Multi-Agent Trajectory Prediction With Neural ODEs](https://doi.org/10.1109/tiv.2023.3282308)
7. [Reducing Cost of LLM Agents with Trajectory Reduction](https://doi.org/10.1145/3797084)
8. [MementoGUI: Learning Agentic Multimodal Memory Control for Long-Horizon GUI Agents](https://doi.org/10.48550/arxiv.2605.18652)
9. [SE-Agent: Self-Evolution Trajectory Optimization in Multi-Step Reasoning with LLM-Based Agents](https://doi.org/10.48550/arxiv.2508.02085)
10. [Predictions, precision, and agentive attention](https://doi.org/10.1016/j.concog.2017.06.013)
11. [AdapTraj: A Multi-Source Domain Generalization Framework for Multi-Agent Trajectory Prediction](https://doi.org/10.1109/icde60146.2024.00113)
12. [Query-Informed Multi-Agent Motion Prediction](https://doi.org/10.3390/s24010009)
13. [Recent Advances in Multi-Agent Human Trajectory Prediction: A Comprehensive Review](https://doi.org/10.48550/arxiv.2506.14831)
14. [Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG](https://doi.org/10.48550/arxiv.2501.09136)
15. [A Generalist Agent](https://doi.org/10.48550/arxiv.2205.06175)
16. [Multimodal Trajectory Predictions for Autonomous Driving using Deep Convolutional Networks](https://doi.org/10.1109/icra.2019.8793868)
17. [M2I: From Factored Marginal Trajectory Prediction to Interactive Prediction](https://doi.org/10.1109/cvpr52688.2022.00643)
18. [A Review of Tracking and Trajectory Prediction Methods for Autonomous Driving](https://doi.org/10.3390/math9060660)
19. [Smart-City Spatiotemporal Data-Driven Trajectory Prediction for Autonomous Vehicles via Attention Mechanisms and Self-Supervised Learning](https://doi.org/10.1109/tce.2025.3603330)
20. [Don't double it: Efficient Agent Prediction in Occlusions](https://doi.org/10.48550/arxiv.2601.21504)
21. [Agent Workflow Memory](https://doi.org/10.48550/arxiv.2409.07429)
22. [MSN: Multi-Style Network for Trajectory Prediction](https://doi.org/10.1109/tits.2023.3274777)
23. [PSN Game: Game-theoretic Prediction and Planning via a Player Selection Network](https://doi.org/10.65109/nzap5192)
24. [Autonomous agents modelling other agents: A comprehensive survey and open problems](https://doi.org/10.1016/j.artint.2018.01.002)
25. [Atten-LTC-Enhanced MoE Model for Agent Trajectory Prediction in Autonomous Driving](https://doi.org/10.3390/s26020479)
26. [Understanding Software Engineering Agents: A Study of Thought-Action-Result Trajectories](https://doi.org/10.1109/ase63991.2025.00234)
27. [Optimal-Agent-Selection: State-Aware Routing Framework for Efficient Multi-Agent Collaboration](https://doi.org/10.48550/arxiv.2511.02200)
28. [AMENet: Attentive Maps Encoder Network for trajectory prediction](https://doi.org/10.1016/j.isprsjprs.2020.12.004)
29. [AutoRefine: Compiling Trajectories into Validated Typed Agent Artifacts](https://doi.org/10.48550/arxiv.2601.22758)
30. [Beyond Features: How Dataset Design Influences Multi-Agent Trajectory Prediction Performance](https://doi.org/10.1109/itsc60802.2025.11423077)

### F1_2_arxiv

- 查询：`(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"neighbor selection" OR all:"context selection") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:24+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3A%22neighbor+selection%22+OR+all%3A%22context+selection%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：0；返回：0。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

无返回记录。

### F1_2_openalex

- 查询：`motion forecasting neighbor selection context selection`
- 日期：2026-11-08T13:09:24+08:00
- 端点：https://api.openalex.org/works?search=motion+forecasting+neighbor+selection+context+selection&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：12777；返回：30。
- 已进入A清单的命中：#1 [Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23261714)；#2 [Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23266552)；#5 [RAIN: Reinforced Hybrid Attention Inference Network for Motion Forecasting](https://doi.org/10.1109/iccv48922.2021.01579)；#13 [CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift](https://doi.org/10.5281/zenodo.23261308)；#14 [CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift](https://doi.org/10.5281/zenodo.23255636)；#21 [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23261714)
2. [Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23266552)
3. [TPCN: Temporal Point Cloud Networks for Motion Forecasting](https://doi.org/10.1109/cvpr46437.2021.01116)
4. [Feature selection and extraction in spatiotemporal traffic forecasting: a systematic literature review](https://doi.org/10.1186/s12544-019-0345-9)
5. [RAIN: Reinforced Hybrid Attention Inference Network for Motion Forecasting](https://doi.org/10.1109/iccv48922.2021.01579)
6. [Forecasting, hindcasting and feature selection of ocean waves via recurrent and sequence-to-sequence networks](https://doi.org/10.1016/j.oceaneng.2020.107424)
7. [Time-Series Feature Selection for Solar Flare Forecasting](https://doi.org/10.3390/universe10090373)
8. [Motion Style Transfer: Modular Low-Rank Adaptation for Deep Motion Forecasting](https://doi.org/10.48550/arxiv.2211.03165)
9. [Implicit Latent Variable Model for Scene-Consistent Motion Forecasting](https://doi.org/10.1007/978-3-030-58592-1_37)
10. [XGB+FM for Severe Convection Forecast and Factor Selection](https://doi.org/10.3390/electronics10030321)
11. [Multi-Head Attention for Multi-Modal Joint Vehicle Motion Forecasting](https://doi.org/10.1109/icra40945.2020.9197340)
12. [Data-Driven Goal-Based Motion Forecasting in urban environments Integrating Physics and Scene Context](https://doi.org/10.70675/9a4b93dfz4cd9z45b1z8b4bz3e24b1db5431)
13. [CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift](https://doi.org/10.5281/zenodo.23261308)
14. [CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift](https://doi.org/10.5281/zenodo.23255636)
15. [An Efficient Marine Predators Algorithm for Feature Selection](https://doi.org/10.1109/access.2021.3073261)
16. [Investigating Pose Representations and Motion Contexts Modeling for 3D Motion Prediction](https://doi.org/10.1109/tpami.2021.3139918)
17. [Adaptive Prediction Ensemble: Improving Out-of-Distribution Generalization of Motion Forecasting](https://doi.org/10.1109/lra.2024.3522848)
18. [Atmospheric Turbulence-Driven Chaotic Cloud Drift Optimization for Feature Selection and Forecasting](https://doi.org/10.21203/rs.3.rs-10373695/v1)
19. [FutureLift: Lifting Trajectory Proposals into Bidirectional Future Graphs for Motion Forecasting](https://doi.org/10.48550/arxiv.2610.22215)
20. [Towards Motion Forecasting with Real-World Perception Inputs: Are End-to-End Approaches Competitive?](https://doi.org/10.1109/icra57147.2024.10610201)
21. [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)
22. [Online Portfolio Selection: A Survey](https://doi.org/10.48550/arxiv.1212.2129)
23. [Argoverse 2: Next Generation Datasets for Self-Driving Perception and Forecasting](https://doi.org/10.48550/arxiv.2301.00493)
24. [A series of forecasting models for seismic evaluation of dams based on ground motion meta-features](https://doi.org/10.1016/j.engstruct.2019.109657)
25. [CDSM: C ascaded D eep S emantic M atching on Textual Graphs Leveraging Ad-hoc Neighbor Selection](https://doi.org/10.1145/3573204)
26. [Integrated Multimodal Perception and Predictive Motion Forecasting via Cross-Modal Adaptive Attention](https://doi.org/10.3390/futuretransp6020064)
27. [Motion and Object Recognition for Crime Prediction and Forecasting: A Review](https://doi.org/10.31219/osf.io/2q8wp)
28. [DePIN-Enabled Solar Forecasting: Location-Aware Data Selection and Its Impact on Imbalance Costs](https://doi.org/10.2139/ssrn.7619688)
29. [Using Motion Forecasting for Behavior-Based Virtual Reality (VR) Authentication](https://doi.org/10.1109/aixvr59861.2024.00012)
30. [Feature Selection and ANN Solar Power Prediction](https://doi.org/10.1155/2017/2437387)

### F1_3_arxiv

- 查询：`(all:"trajectory prediction" OR all:"motion prediction") AND (all:"interaction relevance" OR all:"irrelevant agents") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:27+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+prediction%22%29+AND+%28all%3A%22interaction+relevance%22+OR+all%3A%22irrelevant+agents%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：3；返回：3。
- 已进入A清单的命中：#1 [IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming](http://arxiv.org/abs/2504.09103v4)；#3 [Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling](http://arxiv.org/abs/2605.13646v2)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming](http://arxiv.org/abs/2504.09103v4)
2. [A4A: Cross-Embodiment Transfer of Action-Oriented 4D Affordances from Human Demonstrations](http://arxiv.org/abs/2609.05892v1)
3. [Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling](http://arxiv.org/abs/2605.13646v2)

### F1_3_openalex

- 查询：`trajectory prediction interaction relevance irrelevant agents selection`
- 日期：2026-11-08T13:09:26+08:00
- 端点：https://api.openalex.org/works?search=trajectory+prediction+interaction+relevance+irrelevant+agents+selection&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：10169；返回：30。
- 已进入A清单的命中：#1 [Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](https://doi.org/10.1109/iros60139.2025.11246119)；#2 [Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction](https://doi.org/10.47001/irjiet/2026.106001)；#4 [PLMT-Net: A Physics-Aware Lightweight Network for Multi-Agent Trajectory Prediction in Interactive Driving Scenarios](https://doi.org/10.3390/drones9120826)；#6 [Trajectory prediction via proposal guided transformer with out way attention](https://doi.org/10.1038/s41598-025-97244-4)；#8 [Sparse Pedestrian Character Learning for Trajectory Prediction](https://doi.org/10.1109/tmm.2024.3443591)；#14 [IMPACT: Behavioral Intention-Aware Multimodal Trajectory Prediction With Adaptive Context Trimming](https://doi.org/10.1109/lra.2025.3634880)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](https://doi.org/10.1109/iros60139.2025.11246119)
2. [Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction](https://doi.org/10.47001/irjiet/2026.106001)
3. [Video2GUI: Synthesizing Large-Scale Interaction Trajectories for Generalized GUI Agent Pretraining](https://doi.org/10.48550/arxiv.2605.14747)
4. [PLMT-Net: A Physics-Aware Lightweight Network for Multi-Agent Trajectory Prediction in Interactive Driving Scenarios](https://doi.org/10.3390/drones9120826)
5. [Agent AI: Surveying the Horizons of Multimodal Interaction](https://doi.org/10.48550/arxiv.2401.03568)
6. [Trajectory prediction via proposal guided transformer with out way attention](https://doi.org/10.1038/s41598-025-97244-4)
7. [DIRECT: Directional Relevance in Conversational Trajectories](https://doi.org/10.18653/v1/2026.eacl-industry.71)
8. [Sparse Pedestrian Character Learning for Trajectory Prediction](https://doi.org/10.1109/tmm.2024.3443591)
9. [ParkDiffusion++: Ego Intention Conditioned Joint Multi-Agent Trajectory Prediction for Automated Parking using Diffusion Models](https://doi.org/10.1109/icra57385.2026.11696838)
10. [Lane-driven and goal-focused refinement transformer for multimodal trajectory prediction](https://doi.org/10.1016/j.inffus.2026.104640)
11. [Models for Pedestrian Trajectory Prediction and Navigation in Dynamic Environments](https://doi.org/10.15368/theses.2017.34)
12. [Conservative Estimation of Perception Relevance of Dynamic Objects for Safe Trajectories in Automotive Scenarios](https://doi.org/10.1109/most57249.2023.00017)
13. [Motion Trajectory Prediction in Warehouse Management Systems: A Systematic Literature Review](https://doi.org/10.3390/app13179780)
14. [IMPACT: Behavioral Intention-Aware Multimodal Trajectory Prediction With Adaptive Context Trimming](https://doi.org/10.1109/lra.2025.3634880)
15. [RecTTA: Reconstruction-based Test-Time Adaptation For Robust Trajectory Prediction In Dynamic Environments](https://openalex.org/W7166971901)
16. [TRACE: Trajectory-robust Admission with Evidence Ordering for Efficient GUI Agents](https://doi.org/10.48550/arxiv.2609.10297)
17. [BEVTraj: Map-free multimodal trajectory prediction with sensor-derived BEV context and sparse goal reasoning](https://doi.org/10.1093/jcde/qwag088)
18. [DDIAgents: Mechanism-Conditioned Context Flow for Drug-Drug Interaction Prediction](https://doi.org/10.1145/3770855.3818959)
19. [Hedonic Prediction and Likeability Effects in Evaluating Biodata for Selection](https://openalex.org/W140608347)
20. [TRACE: Trajectory Risk-Aware Compression for Long-Horizon Agent Safety](https://doi.org/10.48550/arxiv.2606.00611)
21. [Learning to Adjudicate: Verifier-Guided Multi-Agent Reasoning for E-Commerce Relevance](https://doi.org/10.48550/arxiv.2611.02758)
22. [Agent Workflow Memory](https://doi.org/10.48550/arxiv.2409.07429)
23. [Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG](https://doi.org/10.48550/arxiv.2501.09136)
24. [Prediction of Social Dynamic Agents and Long-Tailed Learning Challenges: A Survey](https://doi.org/10.1613/jair.1.14749)
25. [Optimal Skill Selection for LLM Agents with Provable Bicriteria Guarantees](https://doi.org/10.48550/arxiv.2608.19993)
26. [GGBound: A Genome-Grounded Agent for Microbial Life-Boundary Prediction](https://doi.org/10.48550/arxiv.2605.14442)
27. [GraphWalker: Agentic Knowledge Graph Question Answering via Synthetic Trajectory Curriculum](https://doi.org/10.48550/arxiv.2603.28533)
28. [Agentic Feature Augmentation: Unifying Selection and Generation with Teaming, Planning, and Memories](https://doi.org/10.48550/arxiv.2505.15076)
29. [Plan-and-Avoid: Real-Time Aircraft Trajectory Coordination in a Multi-Agent Environment](https://doi.org/10.48550/arxiv.2608.06648)
30. [Decoding Maritime Encounters: Game‐Theoretic Feature Selection for Vessel Intent Prediction](https://doi.org/10.1049/itr2.70305)

### F1_4_arxiv

- 查询：`(all:"motion prediction" OR all:"trajectory prediction") AND all:"surrounding agents" AND (all:selection OR all:budget) AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:31+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22motion+prediction%22+OR+all%3A%22trajectory+prediction%22%29+AND+all%3A%22surrounding+agents%22+AND+%28all%3Aselection+OR+all%3Abudget%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：12；返回：12。
- 已进入A清单的命中：#1 [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)；#3 [Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](http://arxiv.org/abs/2405.13152v5)；#8 [SmartRefine: A Scenario-Adaptive Refinement Framework for Efficient Motion Prediction](http://arxiv.org/abs/2403.11492v2)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)
2. [Chatting about Conditional Trajectory Prediction](http://arxiv.org/abs/2604.18126v1)
3. [Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](http://arxiv.org/abs/2405.13152v5)
4. [From Cues to Horizons: Dynamic Risk Horizon Profiling for Trajectory Prediction](http://arxiv.org/abs/2606.00857v1)
5. [BEVTraj: Map-Free Multimodal Trajectory Prediction with Sensor-Derived BEV Context and Sparse Goal Reasoning](http://arxiv.org/abs/2509.10080v3)
6. [COTTA: Context-Aware Transfer Adaptation for Trajectory Prediction in Autonomous Driving](http://arxiv.org/abs/2604.00402v2)
7. [Heterogeneous Edge-Enhanced Graph Attention Network For Multi-Agent Trajectory Prediction](http://arxiv.org/abs/2106.07161v1)
8. [SmartRefine: A Scenario-Adaptive Refinement Framework for Efficient Motion Prediction](http://arxiv.org/abs/2403.11492v2)
9. [Predictive Planner for Autonomous Driving with Consistency Models](http://arxiv.org/abs/2502.08033v3)
10. [PDB: Not All Drivers Are the Same -- A Personalized Dataset for Understanding Driving Behavior](http://arxiv.org/abs/2503.06477v2)
11. [Measuring What Matters: Scenario-Driven Evaluation for Trajectory Predictors in Autonomous Driving](http://arxiv.org/abs/2512.12211v1)
12. [Unified Prediction and Planning via Conflict-Aware Disjoint Parameter Training](http://arxiv.org/abs/2607.19971v2)

### F1_4_openalex

- 查询：`motion prediction surrounding agents selection fixed budget`
- 日期：2026-11-08T13:09:30+08:00
- 端点：https://api.openalex.org/works?search=motion+prediction+surrounding+agents+selection+fixed+budget&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：5430；返回：30。
- 已进入A清单的命中：#1 [Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23261714)；#2 [Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23266552)；#15 [World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning](https://doi.org/10.48550/arxiv.2607.10630)；#16 [Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](https://doi.org/10.48550/arxiv.2511.00126)；#21 [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23261714)
2. [Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23266552)
3. [Deep Inverse Reinforcement Learning for Behavior Prediction in Autonomous Driving: Accurate Forecasts of Vehicle Motion](https://doi.org/10.1109/msp.2020.2988287)
4. [Self-evaluation of automated vehicles based on physics, state-of-the-art motion prediction and user experience](https://doi.org/10.1038/s41598-023-39811-1)
5. [Physics-Guided Multi-Modal Motion Prediction with Interaction-Aware GRU](https://doi.org/10.3390/technologies14070433)
6. [Mode-as-Sequence: Translating Multimodal Motion Prediction into Unified Sequential Mode Modeling](https://doi.org/10.48550/arxiv.2605.24037)
7. [OccamView: Object-Conditioned View Selection for Frame-Budgeted Active 3D Gaussian Reconstruction](https://doi.org/10.48550/arxiv.2608.16499)
8. [Planning-Inspired Hierarchical Trajectory Prediction via Lateral-Longitudinal Decomposition for Autonomous Driving](https://doi.org/10.1109/tiv.2023.3307116)
9. [LLM-based Agents for Forecasting and Prediction: Methods, Training, Evaluation, and Applications](https://doi.org/10.48550/arxiv.2608.23058)
10. [Active Client Selection in Federated Trajectory Prediction with Uncertainty-Awareness and Heterogeneous Complexity](https://doi.org/10.48550/arxiv.2609.29600)
11. [Recent Advances in Multi-Agent Human Trajectory Prediction: A Comprehensive Review](https://doi.org/10.48550/arxiv.2506.14831)
12. [Boogu-Image-0.1: Boosting Open Agentic Multimodal Generation via Understanding under a Minimal Budget](https://doi.org/10.48550/arxiv.2607.13125)
13. [Transformation-based Adversarial Video Prediction on Large-Scale Data](https://doi.org/10.48550/arxiv.2003.04035)
14. [Determining the Range of Predictions for Calibrated Agent-based Simulation Models.](https://openalex.org/W2302010483)
15. [World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning](https://doi.org/10.48550/arxiv.2607.10630)
16. [Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](https://doi.org/10.48550/arxiv.2511.00126)
17. [Survey of optimal motion planning](https://doi.org/10.1049/iet-csr.2018.0003)
18. [Functionalization via Structure Completion and Motion Rectification](https://doi.org/10.48550/arxiv.2605.18010)
19. [Environment-aware Motion Matching](https://doi.org/10.1145/3763334)
20. [Code as Agent Harness](https://doi.org/10.48550/arxiv.2605.18747)
21. [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)
22. [Unified Prediction and Planning via Conflict-Aware Disjoint Parameter Training](https://doi.org/10.1007/978-3-032-37013-6_19)
23. [Agent Technology: Enabling Next Generation Computing (A Roadmap for Agent Based Computing)](https://openalex.org/W24275207)
24. [THOMAS: Trajectory Heatmap Output with learned Multi-Agent Sampling](https://doi.org/10.48550/arxiv.2110.06607)
25. [VITAL: From Visual Motion to Precise Action](https://doi.org/10.48550/arxiv.2610.20604)
26. [Feedback Enhanced Motion Planning for Autonomous Vehicles](https://doi.org/10.1109/iros45743.2020.9340951)
27. [TAROT: Targeted Data Selection via Optimal Transport](https://doi.org/10.48550/arxiv.2412.00420)
28. [Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction](https://doi.org/10.1101/2025.06.14.659707)
29. [Econophysics review: II. Agent-based models](https://doi.org/10.1080/14697688.2010.539249)
30. [Object Concepts Emerge from Motion](https://doi.org/10.48550/arxiv.2609.04348)

### F2_1_arxiv

- 查询：`(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"agent removal" OR all:"agent deletion") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:35+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3A%22agent+removal%22+OR+all%3A%22agent+deletion%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：0；返回：0。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

无返回记录。

### F2_1_openalex

- 查询：`trajectory prediction agent removal robustness`
- 日期：2026-11-08T13:09:33+08:00
- 端点：https://api.openalex.org/works?search=trajectory+prediction+agent+removal+robustness&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：31829；返回：30。
- 已进入A清单的命中：#2 [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://doi.org/10.48550/arxiv.2604.03463)；#3 [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/icra55743.2025.11128367)；#6 [Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving](https://doi.org/10.1016/j.ifacol.2023.10.1256)；#18 [Importance is in your attention: agent importance prediction for autonomous driving](https://doi.org/10.1109/cvprw56347.2022.00284)；#29 [Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction](https://doi.org/10.47001/irjiet/2026.106001)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Robustness in trajectory prediction for autonomous vehicles: a survey](https://doi.org/10.1109/iv55156.2024.10588389)
2. [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://doi.org/10.48550/arxiv.2604.03463)
3. [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/icra55743.2025.11128367)
4. [Improving trajectory prediction in dynamic multi-agent environment by dropping waypoints](https://doi.org/10.1016/j.knosys.2024.112240)
5. [MTP-GO: Graph-Based Probabilistic Multi-Agent Trajectory Prediction With Neural ODEs](https://doi.org/10.1109/tiv.2023.3282308)
6. [Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving](https://doi.org/10.1016/j.ifacol.2023.10.1256)
7. [A Cognitive-Based Trajectory Prediction Approach for Autonomous Driving](https://doi.org/10.1109/tiv.2024.3376074)
8. [Recovering Policy-Induced Errors: Benchmarking and Trajectory Synthesis for Robust GUI Agents](https://doi.org/10.48550/arxiv.2605.29447)
9. [AdapTraj: A Multi-Source Domain Generalization Framework for Multi-Agent Trajectory Prediction](https://doi.org/10.1109/icde60146.2024.00113)
10. [Recent Advances in Multi-Agent Human Trajectory Prediction: A Comprehensive Review](https://doi.org/10.48550/arxiv.2506.14831)
11. [TRACE: Trajectory-robust Admission with Evidence Ordering for Efficient GUI Agents](https://doi.org/10.48550/arxiv.2609.10297)
12. [Reducing Cost of LLM Agents with Trajectory Reduction](https://doi.org/10.1145/3797084)
13. [Deep Context Maps: Agent Trajectory Prediction Using Location-Specific Latent Maps](https://doi.org/10.1109/lra.2020.3004800)
14. [Trajectory prediction uncertainty modelling for Air Traffic Management](https://openalex.org/W2586721332)
15. [Watermarking LLM Agent Trajectories](https://doi.org/10.48550/arxiv.2602.18700)
16. [Beyond Features: How Dataset Design Influences Multi-Agent Trajectory Prediction Performance](https://doi.org/10.1109/itsc60802.2025.11423077)
17. [Vehicle Motion Prediction Using Locally Conditioned Trajectory Sets](https://openalex.org/W7132915324)
18. [Importance is in your attention: agent importance prediction for autonomous driving](https://doi.org/10.1109/cvprw56347.2022.00284)
19. [Beyond Patterns: Harnessing Causal Logic for Autonomous Driving Trajectory Prediction](https://doi.org/10.24963/ijcai.2025/1102)
20. [Graph-Based Spatial-Temporal Convolutional Network for Vehicle Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/tits.2022.3155749)
21. [New Reliability Studies of Data-Driven Aircraft Trajectory Prediction](https://doi.org/10.3390/aerospace7100145)
22. [Beyond Patterns: Harnessing Causal Logic for Autonomous Driving Trajectory Prediction](https://doi.org/10.48550/arxiv.2505.06856)
23. [Adversarial Backdoor Attack by Naturalistic Data Poisoning on Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/cvpr52733.2024.01410)
24. [Diff-Pre: A Diffusion Framework for Trajectory Prediction](https://doi.org/10.3390/s25154603)
25. [Evaluating the Robustness of Collaborative Agents](https://doi.org/10.65109/ynaj2080)
26. [Research on the Lifetime Prediction of Natural Gas Mercury Removal Agent Based on Improved GRU Neural Network](https://doi.org/10.2991/978-94-6463-902-5_39)
27. [Social Force Embedded Mixed Graph Convolutional Network for Multi-Class Trajectory Prediction](https://doi.org/10.1109/tiv.2024.3352180)
28. [Risk-aware Trajectory Prediction by Incorporating Spatio-temporal Traffic Interaction Analysis](https://doi.org/10.1109/icra57147.2024.10611023)
29. [Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction](https://doi.org/10.47001/irjiet/2026.106001)
30. [Models for Pedestrian Trajectory Prediction and Navigation in Dynamic Environments](https://doi.org/10.15368/theses.2017.34)

### F2_2_arxiv

- 查询：`(all:"motion forecasting" OR all:"trajectory prediction") AND (all:counterfactual OR all:perturbation) AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:39+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22motion+forecasting%22+OR+all%3A%22trajectory+prediction%22%29+AND+%28all%3Acounterfactual+OR+all%3Aperturbation%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：52；返回：30。
- 已进入A清单的命中：#2 [Human Trajectory Prediction via Counterfactual Analysis](http://arxiv.org/abs/2107.14202v1)；#6 [SocialCircle+: Learning the Angle-based Conditioned Interaction Representation for Pedestrian Trajectory Prediction](http://arxiv.org/abs/2409.14984v1)；#9 [CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships](http://arxiv.org/abs/2207.03586v2)；#10 [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](http://arxiv.org/abs/2410.07191v2)；#13 [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)；#19 [Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving](http://arxiv.org/abs/2304.01895v1)；#25 [Learning When to Listen: Gated Affect Fusion for Human Motion Prediction](http://arxiv.org/abs/2607.00296v1)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Semi-supervised Semantics-guided Adversarial Training for Trajectory Prediction](http://arxiv.org/abs/2205.14230v2)
2. [Human Trajectory Prediction via Counterfactual Analysis](http://arxiv.org/abs/2107.14202v1)
3. [Bootstrap Motion Forecasting With Self-Consistent Constraints](http://arxiv.org/abs/2204.05859v4)
4. [Realistic Adversarial Attacks for Robustness Evaluation of Trajectory Prediction Models via Future State Perturbation](http://arxiv.org/abs/2505.06134v1)
5. [A survey on robustness in trajectory prediction for autonomous vehicles](http://arxiv.org/abs/2402.01397v3)
6. [SocialCircle+: Learning the Angle-based Conditioned Interaction Representation for Pedestrian Trajectory Prediction](http://arxiv.org/abs/2409.14984v1)
7. [Evaluating randomized smoothing as a defense against adversarial attacks in trajectory prediction](http://arxiv.org/abs/2603.10821v1)
8. [On Adversarial Robustness of Trajectory Prediction for Autonomous Vehicles](http://arxiv.org/abs/2201.05057v3)
9. [CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships](http://arxiv.org/abs/2207.03586v2)
10. [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](http://arxiv.org/abs/2410.07191v2)
11. [Fooling Neural Networks for Motion Forecasting via Adversarial Attacks](http://arxiv.org/abs/2403.04954v2)
12. [DTP-Attack: A decision-based black-box adversarial attack on trajectory prediction](http://arxiv.org/abs/2603.26462v1)
13. [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)
14. [Robust aircraft conflict resolution under trajectory prediction uncertainty](http://arxiv.org/abs/2012.08230v1)
15. [Adversarial Backdoor Attack by Naturalistic Data Poisoning on Trajectory Prediction in Autonomous Driving](http://arxiv.org/abs/2306.15755v2)
16. [Are socially-aware trajectory prediction models really socially-aware?](http://arxiv.org/abs/2108.10879v2)
17. [Hacking Predictors Means Hacking Cars: Using Sensitivity Analysis to Identify Trajectory Prediction Vulnerabilities for Autonomous Driving Security](http://arxiv.org/abs/2401.10313v2)
18. [Trajectory Prediction for Autonomous Driving with Topometric Map](http://arxiv.org/abs/2105.03869v1)
19. [Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving](http://arxiv.org/abs/2304.01895v1)
20. [A First Physical-World Trajectory Prediction Attack via LiDAR-induced Deceptions in Autonomous Driving](http://arxiv.org/abs/2406.11707v1)
21. [Towards Explainable Deep Learning for Ship Trajectory Prediction in Inland Waterways](http://arxiv.org/abs/2603.04472v1)
22. [Robustness of LLM-enabled vehicle trajectory prediction under data security threats](http://arxiv.org/abs/2511.13753v1)
23. [Pre-Training Protein Encoder via Siamese Sequence-Structure Diffusion Trajectory Prediction](http://arxiv.org/abs/2301.12068v2)
24. [Adversarial Attacks on Downstream Weather Forecasting Models: Application to Tropical Cyclone Trajectory Prediction](http://arxiv.org/abs/2510.10140v2)
25. [Learning When to Listen: Gated Affect Fusion for Human Motion Prediction](http://arxiv.org/abs/2607.00296v1)
26. [Fine-tuning LLMs for Tourist Trajectory Prediction using Field Experiment Data](http://arxiv.org/abs/2608.20830v1)
27. [Addressing Corner Cases in Autonomous Driving: A World Model-based Approach with Mixture of Experts and LLMs](http://arxiv.org/abs/2510.21867v1)
28. [Individualized multi-horizon MRI trajectory prediction for Alzheimer's Disease](http://arxiv.org/abs/2408.02018v1)
29. [Emotion-Conditioned Short-Horizon Human Pose Forecasting with a Lightweight Predictive World Model](http://arxiv.org/abs/2604.23532v1)
30. [ParkDiffusion++: Ego Intention Conditioned Joint Multi-Agent Trajectory Prediction for Automated Parking using Diffusion Models](http://arxiv.org/abs/2602.20923v1)

### F2_2_openalex

- 查询：`motion forecasting counterfactual agents perturbation`
- 日期：2026-11-08T13:09:36+08:00
- 端点：https://api.openalex.org/works?search=motion+forecasting+counterfactual+agents+perturbation&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：894；返回：30。
- 已进入A清单的命中：#5 [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)；#9 [Object Importance Estimation Using Counterfactual Reasoning for Intelligent Driving](https://doi.org/10.1109/lra.2024.3368301)；#10 [Towards explainable motion prediction using heterogeneous graph representations](https://doi.org/10.1016/j.trc.2023.104405)；#12 [DRIV-EX: Counterfactual Explanations for Driving LLMs](https://doi.org/10.18653/v1/2026.findings-acl.1152)；#13 [World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning](https://doi.org/10.48550/arxiv.2607.10630)；#14 [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://doi.org/10.48550/arxiv.2603.21104)；#21 [Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift](https://doi.org/10.48550/arxiv.2609.22582)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [From allostatic agents to counterfactual cognisers: active inference, biological regulation, and the origins of cognition](https://doi.org/10.1007/s10539-020-09746-2)
2. [Counterfactual Explanations and Algorithmic Recourses for Machine Learning: A Review](https://doi.org/10.1145/3677119)
3. [Can Persona-Conditioned Language Agents Simulate Counterfactual Online Discourse Dynamics?](https://doi.org/10.18653/2026.emnlp-main.1733)
4. [Counterfactual Contrastive Decoding for Noisy Multilingual Summarization Streams Under Noisy Multilingual Input Stream Perturbations](https://doi.org/10.66238/jaiec63)
5. [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)
6. [SciGame: Let Agents Play the Scientific Discovery Games in the Real and Counterfactual World](https://doi.org/10.48550/arxiv.2610.37919)
7. [Pedestrian Trajectory Prediction Based on Motion Pattern De-Perturbation Strategy](https://doi.org/10.3390/electronics13061135)
8. [LLM-based Agents for Forecasting and Prediction: Methods, Training, Evaluation, and Applications](https://doi.org/10.48550/arxiv.2608.23058)
9. [Object Importance Estimation Using Counterfactual Reasoning for Intelligent Driving](https://doi.org/10.1109/lra.2024.3368301)
10. [Towards explainable motion prediction using heterogeneous graph representations](https://doi.org/10.1016/j.trc.2023.104405)
11. [CRONOS: Benchmarking Counterfactual Physical Consistency in Video Models](https://doi.org/10.48550/arxiv.2605.23699)
12. [DRIV-EX: Counterfactual Explanations for Driving LLMs](https://doi.org/10.18653/v1/2026.findings-acl.1152)
13. [World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning](https://doi.org/10.48550/arxiv.2607.10630)
14. [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://doi.org/10.48550/arxiv.2603.21104)
15. [Prompt-Counterfactual Explanations for Generative AI System Behavior](https://doi.org/10.48550/arxiv.2601.03156)
16. [DSGE as a Structured World Model:Benchmarking Counterfactual Generalization in Economic Worlds](https://doi.org/10.48550/arxiv.2607.03144)
17. [Monte Carlo Pass Search: Using Trajectory Generation for 3D Counterfactual Pass Evaluation in Football](https://doi.org/10.48550/arxiv.2606.11120)
18. [Revisiting the Forecasts of Others](https://doi.org/10.3386/w33794)
19. [Evaluating Monetary Policy Counterfactuals: When Do We Need Structural Models?](https://doi.org/10.3386/w32988)
20. [Addressing data scarcity in autonomous systems through trustworthy counterfactual generation](https://doi.org/10.5525/gla.thesis.85670)
21. [Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift](https://doi.org/10.48550/arxiv.2609.22582)
22. [TRiSM for Agentic AI: A review of Trust, Risk, and Security Management in LLM-based Agentic Multi-Agent Systems](https://doi.org/10.1016/j.aiopen.2026.02.006)
23. [LLM-based feature selection and counterfactual explanations applied to functional connectivity analysis in schizophrenia](https://doi.org/10.3389/fnins.2025.1732013)
24. [Trends in motion prediction toward deployable and generalizable autonomy: a revisit and perspectives](https://doi.org/10.1108/ftrob-05-2025-0079)
25. [PreScience: A Dataset and Benchmark for Scientific Forecasting](https://doi.org/10.48550/arxiv.2602.20459)
26. [EigenTrajectory: Low-Rank Descriptors for Multi-Modal Trajectory Forecasting](https://doi.org/10.1109/iccv51070.2023.00919)
27. [Why Did This Model Forecast This Future? Closed-Form Temporal Saliency Towards Causal Explanations of Probabilistic Forecasts](https://doi.org/10.48550/arxiv.2206.00679)
28. [Encore: Conditioning Trajectory Forecasting via Biased Ego Rehearsals](https://doi.org/10.48550/arxiv.2605.11463)
29. [Asset Pricing with Limited Risk Sharing and Heterogeneous Agents](https://doi.org/10.1093/rfs/hhm063)
30. [Intervenable Concept Dynamics for Video Activity Forecasting](https://doi.org/10.48550/arxiv.2611.00020)

### F2_3_arxiv

- 查询：`all:"trajectory prediction" AND (all:replacement OR all:"random neighbors") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:43+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22trajectory+prediction%22+AND+%28all%3Areplacement+OR+all%3A%22random+neighbors%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：28；返回：28。
- 已进入A清单的命中：#1 [Tracing the Influence of Predecessors on Trajectory Prediction](http://arxiv.org/abs/2308.05634v1)；#8 [Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](http://arxiv.org/abs/2405.13152v5)；#13 [Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction](http://arxiv.org/abs/2609.25942v1)；#15 [Rethinking Foundation Model Collaboration: Enhancing Specialized Models through Proxy Task Reasoning](http://arxiv.org/abs/2606.31157v1)；#17 [Learning Adaptive Neighborhoods for Graph Neural Networks](http://arxiv.org/abs/2307.09065v1)；#21 [Soft Attention: Does it Actually Help to Learn Social Interactions in Pedestrian Trajectory Prediction?](http://arxiv.org/abs/2106.15321v1)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Tracing the Influence of Predecessors on Trajectory Prediction](http://arxiv.org/abs/2308.05634v1)
2. [STGDPM:Vessel Trajectory Prediction with Spatio-Temporal Graph Diffusion Probabilistic Model](http://arxiv.org/abs/2503.08065v1)
3. [DyTTP: Trajectory Prediction with Normalization-Free Transformers](http://arxiv.org/abs/2504.05356v2)
4. [Machine Learning for Autonomous Vehicle's Trajectory Prediction: A comprehensive survey, Challenges, and Future Research Directions](http://arxiv.org/abs/2307.07527v1)
5. [Virtual Target Trajectory Prediction for Stochastic Targets](http://arxiv.org/abs/2504.01851v2)
6. [Physical Plausibility-aware Trajectory Prediction via Locomotion Embodiment](http://arxiv.org/abs/2503.17267v1)
7. [SemanticFormer: Holistic and Semantic Traffic Scene Representation for Trajectory Prediction using Knowledge Graphs](http://arxiv.org/abs/2404.19379v3)
8. [Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](http://arxiv.org/abs/2405.13152v5)
9. [Kinematic Single Vehicle Trajectory Prediction Baselines and Applications with the NGSIM Dataset](http://arxiv.org/abs/1908.11472v4)
10. [Social-Implicit: Rethinking Trajectory Prediction Evaluation and The Effectiveness of Implicit Maximum Likelihood Estimation](http://arxiv.org/abs/2203.03057v2)
11. [Spatial and social situation-aware transformer-based trajectory prediction of autonomous systems](http://arxiv.org/abs/2406.02767v1)
12. [Artificial neural networks for disease trajectory prediction in the context of sepsis](http://arxiv.org/abs/2007.14542v1)
13. [Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction](http://arxiv.org/abs/2609.25942v1)
14. [Generating Synthetic Training Data for Deep Learning-Based UAV Trajectory Prediction](http://arxiv.org/abs/2107.00422v2)
15. [Rethinking Foundation Model Collaboration: Enhancing Specialized Models through Proxy Task Reasoning](http://arxiv.org/abs/2606.31157v1)
16. [Model-Free Reconstruction of Capacity Degradation Trajectory of Lithium-Ion Batteries Using Early Cycle Data](http://arxiv.org/abs/2303.18195v1)
17. [Learning Adaptive Neighborhoods for Graph Neural Networks](http://arxiv.org/abs/2307.09065v1)
18. [Box-WAM: Box Trajectories as Compact State Representations for World Action Models](http://arxiv.org/abs/2610.17526v1)
19. [Triplet Attention Transformer for Spatiotemporal Predictive Learning](http://arxiv.org/abs/2310.18698v1)
20. [Trajectory Planning for Autonomous Driving in Unstructured Scenarios Based on Graph Neural Network and Numerical Optimization](http://arxiv.org/abs/2406.08855v1)
21. [Soft Attention: Does it Actually Help to Learn Social Interactions in Pedestrian Trajectory Prediction?](http://arxiv.org/abs/2106.15321v1)
22. [AnchorDP3: 3D Affordance Guided Sparse Diffusion Policy for Robotic Manipulation](http://arxiv.org/abs/2506.19269v2)
23. [JPPD: Joint Prediction_Planning Diffusion with Differentiable Safety Guidance for Dynamic Obstacle Avoidance in Intelligent Transportation Systems](http://arxiv.org/abs/2606.20686v1)
24. [AID4AD: Aerial Image Data for Automated Driving Perception](http://arxiv.org/abs/2508.02140v1)
25. [MapLightning: Online Vectorized HD Map Construction with 1D Map Tokens](http://arxiv.org/abs/2610.01905v1)
26. [See4D: Pose-Free 4D Generation via Auto-Regressive Video Inpainting](http://arxiv.org/abs/2510.26796v2)
27. [Latency Analysis and Optimization of Alpamayo 1 via Efficient Trajectory Generation](http://arxiv.org/abs/2605.08975v1)
28. [V2X Intention Sharing for Cooperative Electrically Power-Assisted Cycles](http://arxiv.org/abs/2506.22223v1)

### F2_3_openalex

- 查询：`trajectory prediction random neighbor replacement robustness`
- 日期：2026-11-08T13:09:39+08:00
- 端点：https://api.openalex.org/works?search=trajectory+prediction+random+neighbor+replacement+robustness&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：9835；返回：30。
- 已进入A清单的命中：#22 [EdgeVTP: Exploration of Latency-efficient Trajectory Prediction for Edge-based Embedded Vision Applications](https://doi.org/10.48550/arxiv.2604.16783)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Holistic transformer: A joint neural network for trajectory prediction and decision-making of autonomous vehicles](https://doi.org/10.1016/j.patcog.2023.109592)
2. [Tailored meta-learning for dual trajectory transformer: advancing generalized trajectory prediction](https://doi.org/10.1007/s40747-025-01802-2)
3. [$k$-Neighbor Based Curriculum Sampling for Sequence Prediction](https://doi.org/10.48550/arxiv.2101.09313)
4. [Rolling horizon predictions of bus trajectories](https://openalex.org/W2133388047)
5. [The Unsupervised Method of Vessel Movement Trajectory Prediction](https://doi.org/10.48550/arxiv.2007.13712)
6. [Flight trajectory prediction for aeronautical communications.](https://doi.org/10.18297/etd/3906)
7. [Likely, Light, and Accurate Context-Free Clusters-based Trajectory Prediction](https://doi.org/10.1109/itsc57777.2023.10422479)
8. [An Ensemble Learning Framework for Vehicle Trajectory Prediction in Interactive Scenarios](https://doi.org/10.1109/iv51971.2022.9827070)
9. [Using Trajectory Subclustering to Improve Destination Prediction](https://doi.org/10.1155/2022/3623881)
10. [Random Forest-Based Machine Failure Prediction: A Performance Comparison](https://doi.org/10.3390/app15168841)
11. [Recovering Policy-Induced Errors: Benchmarking and Trajectory Synthesis for Robust GUI Agents](https://doi.org/10.48550/arxiv.2605.29447)
12. [Location Estimation and Trajectory Prediction for Collision Risk Assessment in Connected Vehicle Environment](https://doi.org/10.11575/prism/37088)
13. [Evolutionary Pathways and Trajectories in Antibiotic Resistance](https://doi.org/10.1128/cmr.00050-19)
14. [Robust Methods for the Automatic Quantification and Prediction of Affect in Spoken Interactions](https://doi.org/10.7302/29)
15. [Trajectory planning in the presence of obstacles, prediction and real-time scheduling](https://doi.org/10.70675/1fbb4b9bz0ed0z4bb3z8c9dz156bd693c09e)
16. [Data-driven trajectory performance prediction for industrial robots via multi-modal retrieval](https://doi.org/10.1007/s00170-026-18597-2)
17. [Revisiting Numerical Forecasting Models for Language-Based Trajectory Prediction](https://doi.org/10.48550/arxiv.2610.07954)
18. [Recent Advances in Multi-Agent Human Trajectory Prediction: A Comprehensive Review](https://doi.org/10.48550/arxiv.2506.14831)
19. [Predictability of Evolutionary Trajectories in Fitness Landscapes](https://doi.org/10.1371/journal.pcbi.1002302)
20. [Spatiotemporal Downscaling Model for Solar Irradiance Forecast Using Nearest-Neighbor Random Forest and Gaussian Process](https://doi.org/10.3390/en18102447)
21. [scPRINT: pre-training on 50 million cells allows robust gene network predictions](https://doi.org/10.1038/s41467-025-58699-1)
22. [EdgeVTP: Exploration of Latency-efficient Trajectory Prediction for Edge-based Embedded Vision Applications](https://doi.org/10.48550/arxiv.2604.16783)
23. [Performance Prediction Model for Predictive Maintenance Based on K-Nearest Neighbor Method for Air Navigation Equipment Facilities](https://doi.org/10.3844/jcssp.2025.800.809)
24. [Extremely randomized trees](https://doi.org/10.1007/s10994-006-6226-1)
25. [LATS: Robust Trajectory Similarity Computation via Hybrid LSTM-Attention and Adaptive Contrastive Learning](https://doi.org/10.3390/app16031383)
26. [Beyond Loss Values: Robust Dynamic Pruning via Loss Trajectory Alignment](https://doi.org/10.48550/arxiv.2604.07306)
27. [Hamiltonian Graph Inference Networks: Joint structure discovery and dynamics prediction for lattice Hamiltonian systems from trajectory data](https://doi.org/10.48550/arxiv.2604.23606)
28. [Evidence-Aware Multi-Modal Data Fusion and its Application to Total Knee Replacement Prediction](https://doi.org/10.1109/dicta63115.2024.00042)
29. [Robustness of CNN-augmented sequential models for Li-ion battery RUL prediction under data scarcity](https://doi.org/10.1371/journal.pone.0339528)
30. [Dual knowledge-guided data augmentation for robust clinical prediction models](https://doi.org/10.1038/s41598-026-46459-0)

### F2_4_arxiv

- 查询：`(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"causal agents" OR all:confounders) AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:47+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3A%22causal+agents%22+OR+all%3Aconfounders%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：11；返回：11。
- 已进入A清单的命中：#2 [CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships](http://arxiv.org/abs/2207.03586v2)；#3 [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)；#4 [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](http://arxiv.org/abs/2410.07191v2)；#11 [Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations](http://arxiv.org/abs/2312.04540v2)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective](http://arxiv.org/abs/2111.14820v4)
2. [CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships](http://arxiv.org/abs/2207.03586v2)
3. [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)
4. [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](http://arxiv.org/abs/2410.07191v2)
5. [CARLA-Round: A Multi-Factor Simulation Dataset for Roundabout Trajectory Prediction](http://arxiv.org/abs/2601.12119v1)
6. [CILF:Causality Inspired Learning Framework for Out-of-Distribution Vehicle Trajectory Prediction](http://arxiv.org/abs/2307.05624v1)
7. [C$^{2}$INet: Realizing Incremental Trajectory Prediction with Prior-Aware Continual Causal Intervention](http://arxiv.org/abs/2411.12313v1)
8. [Conditioning Aircraft Trajectory Prediction on Meteorological Data with a Physics-Informed Machine Learning Approach](http://arxiv.org/abs/2601.03152v2)
9. [CTP:A Causal Interpretable Model for Non-Communicable Disease Progression Prediction](http://arxiv.org/abs/2308.09735v2)
10. [Predicting Trajectories of Long COVID in Adult Women: The Critical Role of Causal Disentanglement](http://arxiv.org/abs/2603.17722v1)
11. [Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations](http://arxiv.org/abs/2312.04540v2)

### F2_4_openalex

- 查询：`causal agents trajectory prediction confounders`
- 日期：2026-11-08T13:09:43+08:00
- 端点：https://api.openalex.org/works?search=causal+agents+trajectory+prediction+confounders&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：13425；返回：30。
- 已进入A清单的命中：#2 [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://doi.org/10.48550/arxiv.2604.03463)；#6 [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/icra55743.2025.11128367)；#13 [Human Trajectory Prediction via Counterfactual Analysis](https://doi.org/10.1109/iccv48922.2021.00968)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Reliable trajectory prediction in scene fusion based on spatio-temporal Structure Causal Model](https://doi.org/10.1016/j.inffus.2024.102309)
2. [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://doi.org/10.48550/arxiv.2604.03463)
3. [C$^{2}$INet: Realizing Incremental Trajectory Prediction with Prior-Aware Continual Causal Intervention](https://doi.org/10.48550/arxiv.2411.12313)
4. [Causal Intervention for Human Trajectory Prediction with Cross Attention Mechanism](https://doi.org/10.1609/aaai.v37i1.25142)
5. [Beyond Patterns: Harnessing Causal Logic for Autonomous Driving Trajectory Prediction](https://doi.org/10.24963/ijcai.2025/1102)
6. [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/icra55743.2025.11128367)
7. [Beyond Patterns: Harnessing Causal Logic for Autonomous Driving Trajectory Prediction](https://doi.org/10.48550/arxiv.2505.06856)
8. [A Generalizable Physics-guided Causal Model for Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/icra57385.2026.11695983)
9. [Causal Intervention and Counterfactual Reasoning for Multimodal Pedestrian Trajectory Prediction](https://doi.org/10.3390/jimaging11110379)
10. [Causal Imitation Learning with Unobserved Confounders](https://doi.org/10.48550/arxiv.2208.06267)
11. [Unravelling uncertainty in trajectory prediction using a non-parametric approach](https://doi.org/10.1016/j.trc.2024.104659)
12. [Deconfounding Physical Dynamics with Global Causal Relation and Confounder Transmission for Counterfactual Prediction](https://doi.org/10.1609/aaai.v36i2.20044)
13. [Human Trajectory Prediction via Counterfactual Analysis](https://doi.org/10.1109/iccv48922.2021.00968)
14. [Causal Graph ODE: Continuous Treatment Effect Modeling in Multi-agent Dynamical Systems](https://doi.org/10.1145/3589334.3648148)
15. [Learning Socio-Temporal Graphs for Multi-Agent Trajectory Prediction](https://doi.org/10.1145/3688865.3689481)
16. [Causal Agent Replay: Counterfactual Attribution for LLM-Agent Failures](https://doi.org/10.48550/arxiv.2606.08275)
17. [NeuroCause-Fog: Distributed Causal Edge Intelligence for Autonomous Schizophrenia Symptom Trajectory Forecasting Networks](https://doi.org/10.1109/jiot.2026.3741112)
18. [Bad Habits: Policy Confounding and Out-of-Trajectory Generalization in RL](https://doi.org/10.48550/arxiv.2306.02419)
19. [Confounding Robust Deep Reinforcement Learning: A Causal Approach](https://doi.org/10.52202/085713-4617)
20. [Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference](https://doi.org/10.48550/arxiv.2509.08682)
21. [ORCA: ORchestrating Causal Agent](https://doi.org/10.1145/3772363.3798444)
22. [Causal Imitation Learning under Expert-Observable and Expert-Unobservable Confounding](https://doi.org/10.48550/arxiv.2502.07656)
23. [It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories](https://doi.org/10.48550/arxiv.2609.03436)
24. [Mapping of machine learning approaches for description, prediction, and causal inference in the social and health sciences](https://doi.org/10.1126/sciadv.abk1942)
25. [CausalGame: Benchmarking Causal Thinking of LLM Agents in Games](https://doi.org/10.48550/arxiv.2607.04293)
26. [A Survey of Deep Learning-Based Pedestrian Trajectory Prediction: Challenges and Solutions](https://doi.org/10.3390/s25030957)
27. [Causal Analysis of Agent Behavior for AI Safety](https://doi.org/10.48550/arxiv.2103.03938)
28. [MotionLM: Multi-Agent Motion Forecasting as Language Modeling](https://doi.org/10.1109/iccv51070.2023.00788)
29. [Passive learning of active causal strategies in agents and language models](https://doi.org/10.52202/075280-0062)
30. [CausalVAD: De-confounding End-to-End Autonomous Driving via Causal Intervention](https://doi.org/10.48550/arxiv.2603.18561)

### F3_1_arxiv

- 查询：`(all:"trajectory prediction" OR all:"motion forecasting") AND all:Shapley AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:51+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+all%3AShapley+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：4；返回：4。
- 已进入A清单的命中：#1 [Scene-Aware Explainable Multimodal Trajectory Prediction](http://arxiv.org/abs/2410.16795v2)；#2 [You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction](http://arxiv.org/abs/2110.05304v1)；#3 [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Scene-Aware Explainable Multimodal Trajectory Prediction](http://arxiv.org/abs/2410.16795v2)
2. [You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction](http://arxiv.org/abs/2110.05304v1)
3. [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)
4. [Probabilistic Prediction of Longitudinal Trajectory Considering Driving Heterogeneity with Interpretability](http://arxiv.org/abs/2312.12123v1)

### F3_1_openalex

- 查询：`trajectory prediction Shapley agent importance`
- 日期：2026-11-08T13:09:46+08:00
- 端点：https://api.openalex.org/works?search=trajectory+prediction+Shapley+agent+importance&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：4205；返回：30。
- 已进入A清单的命中：#1 [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://doi.org/10.48550/arxiv.2604.03463)；#5 [Scene-Aware Explainable Multimodal Trajectory Prediction](https://doi.org/10.1109/icra55743.2025.11128379)；#15 [An Interpretable and Edge Deployable Spatio-Temporal Trajectory Prediction for Autonomous Driving](https://doi.org/10.3390/s26154692)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://doi.org/10.48550/arxiv.2604.03463)
2. [HAVING IT ALL: Multi-Agents, Accuracy and Interpretability in Trajectory Prediction for Autonomous Driving](https://doi.org/10.36227/techrxiv.173152254.49960816/v1)
3. [Shapley Counterfactual Credits for Multi-Agent Reinforcement Learning](https://doi.org/10.1145/3447548.3467420)
4. [Understanding and Optimizing Agentic Workflows via Shapley value](https://doi.org/10.48550/arxiv.2502.00510)
5. [Scene-Aware Explainable Multimodal Trajectory Prediction](https://doi.org/10.1109/icra55743.2025.11128379)
6. [Shapley-Coop: Credit Assignment for Emergent Cooperation in Self-Interested LLM Agents](https://doi.org/10.52202/085713-2965)
7. [MAStrike: Shapley-Guided Collusive Red-Teaming on Multi-Agent Systems](https://doi.org/10.48550/arxiv.2606.12918)
8. [Counterfactual Shapley Credit Assignment](https://doi.org/10.48550/arxiv.2607.16999)
9. [A context-aware pedestrian trajectory prediction framework for automated vehicles](https://doi.org/10.1016/j.trc.2021.103453)
10. [Approximating Shapley Explanations in Reinforcement Learning](https://doi.org/10.52202/085713-0752)
11. [A Historical Interaction-Enhanced Shapley Policy Gradient Algorithm for Multi-Agent Credit Assignment](https://doi.org/10.48550/arxiv.2511.07778)
12. [E 2 CoPre: Energy Efficient and Cooperative Collision Avoidance for UAV Swarms With Trajectory Prediction](https://doi.org/10.1109/tits.2023.3342161)
13. [A Theoretical Framework for Explaining Reinforcement Learning with Shapley Values](https://doi.org/10.48550/arxiv.2505.07797)
14. [Faithful Group Shapley Value](https://doi.org/10.52202/085713-5437)
15. [An Interpretable and Edge Deployable Spatio-Temporal Trajectory Prediction for Autonomous Driving](https://doi.org/10.3390/s26154692)
16. [Probabilistic Prediction of Longitudinal Trajectory Considering Driving Heterogeneity With Interpretability](https://doi.org/10.1109/mits.2024.3399597)
17. [Trajectory-Aware Retrieval Agents for Temporal Decision- Making](https://doi.org/10.48550/arxiv.2607.21625)
18. [TrafPS: A shapley-based visual analytics approach to interpret traffic](https://doi.org/10.1007/s41095-023-0351-7)
19. [Generalized Priority-Aware Shapley Value](https://doi.org/10.48550/arxiv.2605.15018)
20. [Shapley Value Based Multi-Agent Reinforcement Learning: Theory, Method and Its Application to Energy Network](https://doi.org/10.25560/109306)
21. [Explaining Large Language Models Decisions Using Shapley Values](https://doi.org/10.2139/ssrn.4759713)
22. [Learning Group Interactions and Semantic Intentions for Multi-Object Trajectory Prediction](https://doi.org/10.1109/tpami.2026.3740986)
23. [Interpretable classifiers for prediction of disability trajectories using a nationwide longitudinal database](https://doi.org/10.1186/s12877-022-03295-x)
24. [Causal Intervention and Counterfactual Reasoning for Multimodal Pedestrian Trajectory Prediction](https://doi.org/10.3390/jimaging11110379)
25. [Feature Importance to Explain Multimodal Prediction Models. a Clinical Use Case](https://doi.org/10.1007/978-3-031-63803-9_5)
26. [SAVOIR: Learning Social Savoir-Faire via Shapley-based Reward Attribution](https://doi.org/10.48550/arxiv.2604.18982)
27. [Unsupervised ship trajectory modeling and prediction using compression and clustering](https://openalex.org/W63506086)
28. [Robotic Lever Manipulation using Hindsight Experience Replay and Shapley Additive Explanations](https://doi.org/10.23919/ecc54610.2021.9654850)
29. [Hacking Predictors Means Hacking Cars: Using Sensitivity Analysis to Identify Trajectory Prediction Vulnerabilities for Autonomous Driving Security](https://doi.org/10.48550/arxiv.2401.10313)
30. [ProMed: Shapley Information Gain Guided Reinforcement Learning for Proactive Medical LLMs](https://doi.org/10.18653/v1/2026.acl-long.1500)

### F3_2_arxiv

- 查询：`(all:"trajectory prediction" OR all:"motion forecasting") AND all:attribution AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:54+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+all%3Aattribution+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：35；返回：30。
- 已进入A清单的命中：#1 [You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction](http://arxiv.org/abs/2110.05304v1)；#3 [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)；#7 [CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships](http://arxiv.org/abs/2207.03586v2)；#13 [Efficient Dense Crowd Trajectory Prediction Via Dynamic Clustering](http://arxiv.org/abs/2603.18166v2)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction](http://arxiv.org/abs/2110.05304v1)
2. [SurgGMF: Fully Causal Gaussian Motion Forecasting for Anticipatory Surgical Scene Rendering](http://arxiv.org/abs/2609.34733v1)
3. [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](http://arxiv.org/abs/2604.03463v2)
4. [Spatiotemporal Capsule Neural Network for Vehicle Trajectory Prediction](http://arxiv.org/abs/2303.02880v1)
5. [Citation Trajectory Prediction via Publication Influence Representation Using Temporal Knowledge Graph](http://arxiv.org/abs/2210.00450v1)
6. [GD-GAN: Generative Adversarial Networks for Trajectory Prediction and Group Detection in Crowds](http://arxiv.org/abs/1812.07667v1)
7. [CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships](http://arxiv.org/abs/2207.03586v2)
8. [Heterogeneous Graph-based Trajectory Prediction using Local Map Context and Social Interactions](http://arxiv.org/abs/2311.18553v1)
9. [LTMSformer: A Local Trend-Aware Attention and Motion State Encoding Transformer for Multi-Agent Trajectory Prediction](http://arxiv.org/abs/2507.04634v1)
10. [ADAPT: Efficient Multi-Agent Trajectory Prediction with Adaptation](http://arxiv.org/abs/2307.14187v1)
11. [Spatial Temporal Attention based Target Vehicle Trajectory Prediction for Internet of Vehicles](http://arxiv.org/abs/2501.00890v1)
12. [SAIL: Scene-aware Adaptive Iterative Learning for Long-Tail Trajectory Prediction in Autonomous Vehicles](http://arxiv.org/abs/2604.04573v1)
13. [Efficient Dense Crowd Trajectory Prediction Via Dynamic Clustering](http://arxiv.org/abs/2603.18166v2)
14. [Interaction-aware Kalman Neural Networks for Trajectory Prediction](http://arxiv.org/abs/1902.10928v4)
15. [M3-Former: Multimodal Transformer with Mixture-of-Experts for Long-Term Vessel Trajectory Prediction](http://arxiv.org/abs/2609.10559v1)
16. [From Recognition to Prediction: Analysis of Human Action and Trajectory Prediction in Video](http://arxiv.org/abs/2011.10670v3)
17. [Hybrid Machine Learning Model with a Constrained Action Space for Trajectory Prediction](http://arxiv.org/abs/2501.03666v2)
18. [Lane-Aware Graph Attention Network for Multi-Vehicle Trajectory Prediction in Expressway Merge Zones](http://arxiv.org/abs/2605.11940v2)
19. [GContextFormer: A global context-aware hybrid multi-head attention approach with scaled additive aggregation for multimodal trajectory prediction](http://arxiv.org/abs/2511.18874v1)
20. [4D flight trajectory prediction using a hybrid Deep Learning prediction method based on ADS-B technology: a case study of Hartsfield-Jackson Atlanta International Airport(ATL)](http://arxiv.org/abs/2110.07774v1)
21. [How Physics and Background Attributes Impact Video Transformers in Robotic Manipulation: A Case Study on Planar Pushing](http://arxiv.org/abs/2310.02044v4)
22. [Generalizability Analysis of Graph-based Trajectory Predictor with Vectorized Representation](http://arxiv.org/abs/2208.03578v1)
23. [Controllable Generative Trajectory Prediction via Weak Preference Alignment](http://arxiv.org/abs/2510.10731v1)
24. [VN-Transformer: Rotation-Equivariant Attention for Vector Neurons](http://arxiv.org/abs/2206.04176v3)
25. [Contrast & Compress: Learning Lightweight Embeddings for Short Trajectories](http://arxiv.org/abs/2506.02571v1)
26. [Predicting Trajectories of Long COVID in Adult Women: The Critical Role of Causal Disentanglement](http://arxiv.org/abs/2603.17722v1)
27. [LLaTSA: Large Language Model-Aligned General-Purpose Transient Stability Analysis](http://arxiv.org/abs/2609.14374v1)
28. [Swapping Faces, Saving Features: A Dual-Purpose Pipeline for Pedestrian Privacy in ITS](http://arxiv.org/abs/2607.08402v1)
29. [Dynamic PDB: A New Dataset and a SE(3) Model Extension by Integrating Dynamic Behaviors and Physical Properties in Protein Structures](http://arxiv.org/abs/2408.12413v3)
30. [BlurBall: Joint Ball and Motion Blur Estimation for Table Tennis Ball Tracking](http://arxiv.org/abs/2509.18387v3)

### F3_2_openalex

- 查询：`motion forecasting feature attribution agents`
- 日期：2026-11-08T13:09:49+08:00
- 端点：https://api.openalex.org/works?search=motion+forecasting+feature+attribution+agents&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：4698；返回：30。
- 已进入A清单的命中：#2 [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)；#7 [You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction](https://doi.org/10.48550/arxiv.2110.05304)；#16 [Towards explainable motion prediction using heterogeneous graph representations](https://doi.org/10.1016/j.trc.2023.104405)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Forecast-MAE: Self-supervised Pre-training for Motion Forecasting with Masked Autoencoders](https://doi.org/10.1109/iccv51070.2023.00797)
2. [CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution](https://doi.org/10.3390/vehicles8080177)
3. [ShuttleSHAP: A Turn-Based Feature Attribution Approach for Analyzing Forecasting Models in Badminton](https://doi.org/10.1007/978-981-96-8295-9_33)
4. [FFINet: Future Feedback Interaction Network for Motion Forecasting](https://doi.org/10.1109/tits.2024.3381631)
5. [Raising context awareness in motion forecasting](https://doi.org/10.1109/cvprw56347.2022.00487)
6. [Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective](https://doi.org/10.1109/cvpr52688.2022.01657)
7. [You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction](https://doi.org/10.48550/arxiv.2110.05304)
8. [ScaleCanon: Agent-Specific Motion-Scale Reconditioning for Canonical Pedestrian Trajectory Forecasting](https://doi.org/10.2139/ssrn.7493758)
9. [Diffusion Integrated Gradients: Controllable Path Generation for Flexible Feature Attribution](https://doi.org/10.1007/978-3-032-37435-6_15)
10. [G-MARK: Grounded Multi-Agent Reasoning for Cooperative Driving via Knowledge Graphs](https://doi.org/10.1109/icmla69890.2026.00050)
11. [MoCAR: Motion-code Coordinate-aware AutoRegression for Continuous Trajectory Forecasting](https://doi.org/10.48550/arxiv.2610.06210)
12. [SMEMO: Social Memory for Trajectory Forecasting](https://doi.org/10.1109/tpami.2024.3356755)
13. [A Survey on Motion Prediction of Pedestrians and Vehicles for Autonomous Driving](https://doi.org/10.1109/access.2021.3118224)
14. [Words in Motion: Extracting Interpretable Control Vectors for Motion Transformers](https://doi.org/10.48550/arxiv.2406.11624)
15. [TraceBench: Controlled Evaluation of LLM Agents for Time-Series Root-Cause Attribution](https://doi.org/10.48550/arxiv.2608.27182)
16. [Towards explainable motion prediction using heterogeneous graph representations](https://doi.org/10.1016/j.trc.2023.104405)
17. [ProMAS: Proactive Error Forecasting for Multi-Agent Systems Using Markov Transition Dynamics](https://doi.org/10.48550/arxiv.2603.20260)
18. [Stochastic Trajectory Prediction via Motion Indeterminacy Diffusion](https://doi.org/10.1109/cvpr52688.2022.01660)
19. [MC-DeTra: Motion-Consistent Joint Object Detection and Socially-Aware Trajectory Forecasting in Bird’s-Eye-View Images](https://doi.org/10.1007/978-3-032-41546-2_19)
20. [Seeing thought in the future: literate forecasting and forecasting literacy](https://doi.org/10.1007/s41809-021-00085-6)
21. [Temporal and Behavioural Feature Attribution Analysis for E-commerce Transaction Fraud Detection: A Comparative Study of Explainability Methods](https://doi.org/10.66372/jger.v2i2.2)
22. [4DLidarOpen: An Open 4D FMCW Lidar Dataset for Motion-Aware Autonomous Driving](https://doi.org/10.48550/arxiv.2605.18074)
23. [Sustainable Marine Ecosystems: Deep Learning for Water Quality Assessment and Forecasting](https://doi.org/10.1109/access.2021.3109216)
24. [CrossFeat: Semantic Cross-modal Attention for Pedestrian Behavior Forecasting](https://doi.org/10.1109/tiv.2024.3449046)
25. [TRiSM for Agentic AI: A review of Trust, Risk, and Security Management in LLM-based Agentic Multi-Agent Systems](https://doi.org/10.1016/j.aiopen.2026.02.006)
26. [PRISM: An Agentic Multi-Model Architecture for Proactive Safety in Autonomous Transportation Systems](https://doi.org/10.48550/arxiv.2609.01623)
27. [Preventing Road Accidents Through Early Detection of Driver Behavior Using Smartphone Motion Sensor Data: An Ensemble Feature Engineering Approach](https://doi.org/10.1109/access.2023.3340304)
28. [Forecasting Models of Electricity Prices](https://doi.org/10.3390/books978-3-03842-414-7)
29. [When Accurate Forecasts Are Not Fair Forecasts: Deep Learning Load Prediction and Equity Across Districts](https://doi.org/10.32628/shisrrj247102)
30. [Methods for forecasting the market penetration of electric drivetrains in the passenger car market](https://doi.org/10.1080/01441647.2017.1326538)

### F3_3_arxiv

- 查询：`all:"trajectory prediction" AND (all:"agent importance" OR all:"importance estimation") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:09:58+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22trajectory+prediction%22+AND+%28all%3A%22agent+importance%22+OR+all%3A%22importance+estimation%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：3；返回：3。
- 已进入A清单的命中：#1 [Importance is in your attention: agent importance prediction for autonomous driving](http://arxiv.org/abs/2204.09121v1)；#2 [Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction](http://arxiv.org/abs/2506.18291v1)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Importance is in your attention: agent importance prediction for autonomous driving](http://arxiv.org/abs/2204.09121v1)
2. [Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction](http://arxiv.org/abs/2506.18291v1)
3. [Important Object Identification with Semi-Supervised Learning for Autonomous Driving](http://arxiv.org/abs/2203.02634v1)

### F3_3_openalex

- 查询：`trajectory prediction agent importance estimation influence`
- 日期：2026-11-08T13:09:52+08:00
- 端点：https://api.openalex.org/works?search=trajectory+prediction+agent+importance+estimation+influence&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：54797；返回：30。
- 已进入A清单的命中：#5 [Importance is in your attention: agent importance prediction for autonomous driving](https://doi.org/10.1109/cvprw56347.2022.00284)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [GATraj: A graph- and attention-based multi-agent trajectory prediction model](https://doi.org/10.1016/j.isprsjprs.2023.10.001)
2. [Stepwise Goal-Driven Networks for Trajectory Prediction](https://doi.org/10.1109/lra.2022.3145090)
3. [Multi-Agent Trajectory Prediction With Heterogeneous Edge-Enhanced Graph Attention Network](https://doi.org/10.1109/tits.2022.3146300)
4. [Human motion trajectory prediction: a survey](https://doi.org/10.1177/0278364920917446)
5. [Importance is in your attention: agent importance prediction for autonomous driving](https://doi.org/10.1109/cvprw56347.2022.00284)
6. [MultiPath: Multiple Probabilistic Anchor Trajectory Hypotheses for Behavior Prediction](https://doi.org/10.48550/arxiv.1910.05449)
7. [MANTRA: Memory Augmented Networks for Multiple Trajectory Prediction](https://doi.org/10.1109/cvpr42600.2020.00717)
8. [LOKI: Long Term and Key Intentions for Trajectory Prediction](https://doi.org/10.1109/iccv48922.2021.00966)
9. [HDGT: Heterogeneous Driving Graph Transformer for Multi-Agent Trajectory Prediction via Scene Encoding](https://doi.org/10.1109/tpami.2023.3298301)
10. [HPNet: Dynamic Trajectory Forecasting with Historical Prediction Attention](https://doi.org/10.1109/cvpr52733.2024.01445)
11. [Traj-MAE: Masked Autoencoders for Trajectory Prediction](https://doi.org/10.1109/iccv51070.2023.00767)
12. [A Hierarchical Hybrid Learning Framework for Multi-Agent Trajectory Prediction](https://doi.org/10.1109/tits.2024.3357479)
13. [MART: MultiscAle Relational Transformer Networks for Multi-agent Trajectory Prediction](https://doi.org/10.1007/978-3-031-72848-8_6)
14. [Dynamic-group-aware networks for multi-agent trajectory prediction with relational reasoning](https://doi.org/10.1016/j.neunet.2023.11.005)
15. [Improving trajectory prediction in dynamic multi-agent environment by dropping waypoints](https://doi.org/10.1016/j.knosys.2024.112240)
16. [Traffic Agents Trajectory Prediction Based on Spatial–Temporal Interaction Attention](https://doi.org/10.3390/s23187830)
17. [AdvDO: Realistic Adversarial Attacks for Trajectory Prediction](https://doi.org/10.1007/978-3-031-20065-6_3)
18. [Recursive Social Behavior Graph for Trajectory Prediction](https://doi.org/10.1109/cvpr42600.2020.00074)
19. [Action-Based Contrastive Learning for Trajectory Prediction](https://doi.org/10.1007/978-3-031-19842-7_9)
20. [Unlimited Neighborhood Interaction for Heterogeneous Trajectory Prediction](https://doi.org/10.1109/iccv48922.2021.01292)
21. [LAformer: Trajectory Prediction for Autonomous Driving with Lane-Aware Scene Constraints](https://doi.org/10.1109/cvprw63382.2024.00209)
22. [Lane-Aware Transformers for Multi-Agent Trajectory Prediction](https://doi.org/10.1145/3653081.3653192)
23. [Traffic Agent Trajectory Prediction Using Social Convolution and Attention Mechanism](https://doi.org/10.1109/iv47402.2020.9304645)
24. [Multi-Agent Inverted Transformer for Flight Trajectory Prediction](https://doi.org/10.1109/tits.2026.3689290)
25. [Lane Transformer: A High-Efficiency Trajectory Prediction Model](https://doi.org/10.1109/ojits.2023.3233952)
26. [MTP-GO: Graph-Based Probabilistic Multi-Agent Trajectory Prediction With Neural ODEs](https://doi.org/10.1109/tiv.2023.3282308)
27. [SocialVAE: Human Trajectory Prediction Using Timewise Latents](https://doi.org/10.1007/978-3-031-19772-7_30)
28. [A Cognitive-Based Trajectory Prediction Approach for Autonomous Driving](https://doi.org/10.1109/tiv.2024.3376074)
29. [Parametric Motion Models for Long-Term Trajectory Predictions in Interactive Traffic Scenarios](https://doi.org/10.26083/tuda-7517)
30. [Human Trajectory Prediction via Neural Social Physics](https://doi.org/10.1007/978-3-031-19830-4_22)

### F3_4_arxiv

- 查询：`(all:"motion prediction" OR all:"trajectory prediction") AND (all:influence AND all:explainability) AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:02+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22motion+prediction%22+OR+all%3A%22trajectory+prediction%22%29+AND+%28all%3Ainfluence+AND+all%3Aexplainability%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：2；返回：2。
- 已进入A清单的命中：#1 [Scene-Aware Explainable Multimodal Trajectory Prediction](http://arxiv.org/abs/2410.16795v2)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Scene-Aware Explainable Multimodal Trajectory Prediction](http://arxiv.org/abs/2410.16795v2)
2. [PEDESTRIANQA: A Benchmark for Vision-Language Models on Pedestrian Intention and Trajectory Prediction](http://arxiv.org/abs/2605.24562v1)

### F3_4_openalex

- 查询：`motion prediction interaction influence explainability agents`
- 日期：2026-11-08T13:09:55+08:00
- 端点：https://api.openalex.org/works?search=motion+prediction+interaction+influence+explainability+agents&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：95426；返回：30。
- 已进入A清单的命中：#1 [Towards explainable motion prediction using heterogeneous graph representations](https://doi.org/10.1016/j.trc.2023.104405)；#4 [FJMP: Factorized Joint Multi-Agent Motion Prediction over Learned Directed Acyclic Interaction Graphs](https://doi.org/10.1109/cvpr52729.2023.01321)；#27 [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://doi.org/10.48550/arxiv.2604.03463)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Towards explainable motion prediction using heterogeneous graph representations](https://doi.org/10.1016/j.trc.2023.104405)
2. [A survey on motion prediction and risk assessment for intelligent vehicles](https://doi.org/10.1186/s40648-014-0001-z)
3. [Human motion trajectory prediction: a survey](https://doi.org/10.1177/0278364920917446)
4. [FJMP: Factorized Joint Multi-Agent Motion Prediction over Learned Directed Acyclic Interaction Graphs](https://doi.org/10.1109/cvpr52729.2023.01321)
5. [TPNet: Trajectory Proposal Network for Motion Prediction](https://doi.org/10.1109/cvpr42600.2020.00683)
6. [MTR++: Multi-Agent Motion Prediction With Symmetric Scene Modeling and Guided Intention Querying](https://doi.org/10.1109/tpami.2024.3352811)
7. [GPU-Accelerated Interaction-Aware Motion Prediction](https://doi.org/10.3390/electronics12183751)
8. [Deep Interactive Motion Prediction and Planning: Playing Games with Motion Prediction Models](https://doi.org/10.48550/arxiv.2204.02392)
9. [Learning Interaction-Aware Motion Prediction Model for Decision-Making in Autonomous Driving](https://doi.org/10.1109/itsc57777.2023.10422695)
10. [Multimodal Motion Prediction with Stacked Transformers](https://doi.org/10.1109/cvpr46437.2021.00749)
11. [Multimodal interaction-aware motion prediction in urban environments](https://doi.org/10.20868/upm.thesis.80749)
12. [Qualitative Prediction of Multi-Agent Spatial Interactions](https://doi.org/10.48550/arxiv.2307.00065)
13. [A Survey on Motion Prediction of Pedestrians and Vehicles for Autonomous Driving](https://doi.org/10.1109/access.2021.3118224)
14. [Towards Consistent and Explainable Motion Prediction using Heterogeneous Graph Attention](https://doi.org/10.1109/iv55156.2024.10588630)
15. [DESIRE: Distant Future Prediction in Dynamic Scenes with Interacting Agents](https://doi.org/10.1109/cvpr.2017.233)
16. [Large Scale Interactive Motion Forecasting for Autonomous Driving : The Waymo Open Motion Dataset](https://doi.org/10.1109/iccv48922.2021.00957)
17. [Neural Interaction Energy for Multi-Agent Trajectory Prediction](https://doi.org/10.1145/3664647.3680792)
18. [Knowledge Transfer for Scene-Specific Motion Prediction](https://doi.org/10.1007/978-3-319-46448-0_42)
19. [Spatiotemporal Human Motion Prediction with Interaction-Constrained Learning](https://doi.org/10.17051/jwise/03.01.03)
20. [Learning Latent Representations to Influence Multi-Agent Interaction](https://doi.org/10.48550/arxiv.2011.06619)
21. [Motion prediction of multi-agent systems with multi-view clustering](https://doi.org/10.1016/j.robot.2026.105471)
22. [FloMo: Tractable Motion Prediction with Normalizing Flows](https://doi.org/10.1109/iros51168.2021.9636445)
23. [Path-Aware Graph Attention for HD Maps in Motion Prediction](https://doi.org/10.1109/icra46639.2022.9812100)
24. [INTERACTION Dataset: An INTERnational, Adversarial and Cooperative moTION Dataset in Interactive Driving Scenarios with Semantic Maps](https://doi.org/10.48550/arxiv.1910.03088)
25. [Disentangled Neural Relational Inference for Interpretable Motion Prediction](https://doi.org/10.1109/lra.2023.3342554)
26. [Human Motion Prediction Under Unexpected Perturbation](https://doi.org/10.1109/cvpr52733.2024.00149)
27. [Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://doi.org/10.48550/arxiv.2604.03463)
28. [Human-Robot Interaction with Skeleton-Based Action Recognition and Motion Prediction](https://doi.org/10.1007/s10846-025-02333-1)
29. [Agent AI: Surveying the Horizons of Multimodal Interaction](https://doi.org/10.48550/arxiv.2401.03568)
30. [GIMO: Gaze-Informed Human Motion Prediction in Context](https://doi.org/10.1007/978-3-031-19778-9_39)

### F4_1_arxiv

- 查询：`(all:"motion forecasting" OR all:"trajectory prediction") AND all:"token pruning" AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:05+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22motion+forecasting%22+OR+all%3A%22trajectory+prediction%22%29+AND+all%3A%22token+pruning%22+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：0；返回：0。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

无返回记录。

### F4_1_openalex

- 查询：`motion forecasting token pruning efficient`
- 日期：2026-11-08T13:09:58+08:00
- 端点：https://api.openalex.org/works?search=motion+forecasting+token+pruning+efficient&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：1075；返回：30。
- 已进入A清单的命中：#4 [FastDriveVLA: Efficient End-to-End Driving via Plug-and-Play Reconstruction-based Token Pruning](https://doi.org/10.48550/arxiv.2507.23318)；#15 [Efficient Transformer-based 3D Object Detection with Dynamic Token Halting](https://doi.org/10.1109/iccv51070.2023.00775)；#21 [SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection](https://doi.org/10.48550/arxiv.2605.14110)；#23 [Revisiting Token Compression for Accelerating ViT-based Sparse Multi-View 3D Object Detectors](https://doi.org/10.48550/arxiv.2604.14563)；#25 [Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models](https://doi.org/10.48550/arxiv.2610.40935)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Bridging the Semantic-Action Gap in Visual Token Pruning for Efficient VLA Inference](https://doi.org/10.48550/arxiv.2511.16449)
2. [SAFE-Pruner: Semantic Attention–Guided Future-Aware Token Pruning for Efficient Vision-Language-Action Manipulation](https://doi.org/10.1007/978-3-032-37362-5_9)
3. [Complementary Future Token Pruning for World Action Models](https://doi.org/10.48550/arxiv.2610.19957)
4. [FastDriveVLA: Efficient End-to-End Driving via Plug-and-Play Reconstruction-based Token Pruning](https://doi.org/10.48550/arxiv.2507.23318)
5. [Learning Cooperative Trajectory Representations for Motion Forecasting](https://doi.org/10.52202/079017-0429)
6. [Recall to Predict: Grounding Motion Forecasting in Interpretable Motion Bank](https://doi.org/10.48550/arxiv.2605.01393)
7. [TRIAGE: Efficient Vision-Language-Action Inference Needs Both Reuse and Pruning](https://doi.org/10.48550/arxiv.2610.34519)
8. [SEPT: Towards Efficient Scene Representation Learning for Motion Prediction](https://doi.org/10.48550/arxiv.2309.15289)
9. [Adaptive Token Pruning for Transformers in Real-Time Monitoring Applications](https://doi.org/10.71465/csb168)
10. [TrimTokenator-LC: Towards Adaptive Visual Token Pruning for Large Multimodal Models with Long Contexts](https://doi.org/10.48550/arxiv.2512.22748)
11. [Language-Guided Transformer Tokenizer for Human Motion Generation](https://doi.org/10.1007/978-3-032-37041-9_17)
12. [Token Radius Attention for Efficient Video Generation](https://doi.org/10.48550/arxiv.2608.02504)
13. [OWLed: Outlier-weighed Layerwise Pruning for Efficient Autonomous Driving Framework](https://doi.org/10.1109/ijcnn64981.2025.11227233)
14. [EVTP-IVS: Effective Visual Token Pruning For Unifying Instruction Visual Segmentation In Multi-Modal Large Language Models](https://doi.org/10.1109/wacv61042.2026.00691)
15. [Efficient Transformer-based 3D Object Detection with Dynamic Token Halting](https://doi.org/10.1109/iccv51070.2023.00775)
16. [Modality-Aware Zero-Shot Pruning and Sparse Attention for Efficient Multimodal Edge Inference](https://doi.org/10.48550/arxiv.2604.08971)
17. [Motion-Aware Caching for Efficient Autoregressive Video Generation](https://doi.org/10.48550/arxiv.2605.01725)
18. [Motion-aware Event Suppression for Event Cameras](https://doi.org/10.48550/arxiv.2602.23204)
19. [GleanVID: Complementary Token Selection for Efficient Video Large Language Models](https://doi.org/10.48550/arxiv.2609.37042)
20. [Training-Free Efficient Video Generation via Dynamic Token Carving](https://doi.org/10.52202/085713-2738)
21. [SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection](https://doi.org/10.48550/arxiv.2605.14110)
22. [On-Device Multimodal Small Language Models for Privacy- Preserving Edge Intelligence Through Quantization Pruning Distillation and Energy-Efficient Inference](https://doi.org/10.56201/wjimt.v9.no12.2025.pg271.302)
23. [Revisiting Token Compression for Accelerating ViT-based Sparse Multi-View 3D Object Detectors](https://doi.org/10.48550/arxiv.2604.14563)
24. [Forecast the Principal, Stabilize the Residual: Subspace-Aware Feature Caching for Efficient Diffusion Transformers](https://doi.org/10.48550/arxiv.2601.07396)
25. [Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models](https://doi.org/10.48550/arxiv.2610.40935)
26. [From Reusing to Forecasting: Accelerating Diffusion Models With Taylorseers](https://doi.org/10.1109/iccv51701.2025.01471)
27. [Forecasting when to forecast: Accelerating diffusion models with confidence-gated taylor](https://doi.org/10.1016/j.knosys.2025.114635)
28. [Uncertainty-DTW for Sequences and Visual Tokens](https://doi.org/10.48550/arxiv.2605.25110)
29. [Sol Video Inference Engine: Agent-Native Full-Stack Acceleration Framework for Efficient Video Generation](https://doi.org/10.48550/arxiv.2606.23743)
30. [Smarter AI Agents: Optimizing Tokens the Right Way](https://doi.org/10.67228/3142788x/ijmlpa-2025pi3w9k)

### F4_2_arxiv

- 查询：`all:"trajectory prediction" AND (all:"agent pruning" OR all:budget) AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:09+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22trajectory+prediction%22+AND+%28all%3A%22agent+pruning%22+OR+all%3Abudget%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：7；返回：7。
- 已进入A清单的命中：#1 [Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction](http://arxiv.org/abs/2609.25942v1)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction](http://arxiv.org/abs/2609.25942v1)
2. [Yggdrasil: a Layer-First 3D Scene Graph for Real-Time Querying](http://arxiv.org/abs/2609.38640v1)
3. [Predictive Planner for Autonomous Driving with Consistency Models](http://arxiv.org/abs/2502.08033v3)
4. [Motion Prediction Under Multimodality with Conditional Stochastic Networks](http://arxiv.org/abs/1705.02082v1)
5. [Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles](http://arxiv.org/abs/2609.04364v1)
6. [UDAV: Uncertainty-Driven Adaptive VLM Waypoint Planner](http://arxiv.org/abs/2609.16368v1)
7. [CTP-FL: Common-Trajectory Gradient Prediction for Federated Learning](http://arxiv.org/abs/2609.35130v1)

### F4_2_openalex

- 查询：`trajectory prediction agent pruning budget`
- 日期：2026-11-08T13:10:01+08:00
- 端点：https://api.openalex.org/works?search=trajectory+prediction+agent+pruning+budget&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：3882；返回：30。
- 已进入A清单的命中：#24 [Identifying Driver Interactions via Conditional Behavior Prediction](https://doi.org/10.1109/icra48506.2021.9561967)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [TAP: Efficient Long-Horizon Agent Pruning via Trajectory-Anchored Recovery](https://doi.org/10.48550/arxiv.2610.09074)
2. [Reducing Cost of LLM Agents with Trajectory Reduction](https://doi.org/10.1145/3797084)
3. [Recent Advances in Multi-Agent Human Trajectory Prediction: A Comprehensive Review](https://doi.org/10.48550/arxiv.2506.14831)
4. [TimePrune: Budgeted Temporal Pruning for Efficient Multimodal Time Series Analysis](https://doi.org/10.18653/2026.emnlp-main.805)
5. [Jointly Training and Pruning CNNs via Learnable Agent Guidance and Alignment](https://doi.org/10.1109/cvpr52733.2024.01520)
6. [Spatio-Temporal Token Pruning for Efficient High-Resolution GUI Agents](https://doi.org/10.48550/arxiv.2602.23235)
7. [HYPER: Learned Hybrid Trajectory Prediction via Factored Inference and Adaptive Sampling](https://doi.org/10.1109/icra46639.2022.9812254)
8. [Harnesses for Inference-Time Alignment over Execution Trajectories](https://doi.org/10.48550/arxiv.2605.21516)
9. [Context Pruning for Coding Agents via Multi-Rubric Latent Reasoning](https://doi.org/10.48550/arxiv.2605.15315)
10. [DORA: Dynamic Online Reinforcement Agent for Token Pruning in Vision Transformers](https://doi.org/10.48550/arxiv.2609.34325)
11. [TRACE: Trajectory-robust Admission with Evidence Ordering for Efficient GUI Agents](https://doi.org/10.48550/arxiv.2609.10297)
12. [STP-GUI: Spatially-Aware Token Pruning for Efficient Web-GUI Agents](https://doi.org/10.48550/arxiv.2610.20390)
13. [CoMaPOI: A Collaborative Multi-Agent Framework for Next POI Prediction Bridging the Gap Between Trajectory and Language](https://doi.org/10.1145/3726302.3729930)
14. [Rethinking Table Pruning in TableQA: From Sequential Revisions to Gold Trajectory-Supervised Parallel Search](https://doi.org/10.18653/v1/2026.acl-long.591)
15. [BitTP: The Lightweight Trajectory Prediction Model with BitLLM for Edge-Devices](https://doi.org/10.48550/arxiv.2605.29705)
16. [Parallelism-Aligned Pruning and Round-Aware Context Reuse for On-Device Multimodal Agents](https://doi.org/10.48550/arxiv.2611.02601)
17. [AutoRefine: Compiling Trajectories into Validated Typed Agent Artifacts](https://doi.org/10.48550/arxiv.2601.22758)
18. [Den-TP: A Density-Balanced Data Curation and Evaluation Framework for Trajectory Prediction](https://doi.org/10.48550/arxiv.2409.17385)
19. [A Survey on Deep Neural Network Pruning: Taxonomy, Comparison, Analysis, and Recommendations](https://doi.org/10.1109/tpami.2024.3447085)
20. [Agentic RAG Optimization via MDP Modeling and Pruning: The DecEx-RAG Framework](https://doi.org/10.22541/au.176478094.40436687/v1)
21. [Cortex: Measurement-Gated Evolution and Pruning of Coding-Agent Skills and Rules](https://doi.org/10.48550/arxiv.2610.14216)
22. [Modeling Boundedly Rational Agents with Latent Inference Budgets](https://doi.org/10.48550/arxiv.2312.04030)
23. [Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets](https://doi.org/10.48550/arxiv.2604.02460)
24. [Identifying Driver Interactions via Conditional Behavior Prediction](https://doi.org/10.1109/icra48506.2021.9561967)
25. [MessageSieve: Runtime Message Pruning for Accurate and Efficient LLM-Based Multi-Agent Communication](https://doi.org/10.18653/2026.emnlp-main.2179)
26. [Sparsity in Deep Learning: Pruning and growth for efficient inference and training in neural networks](https://doi.org/10.3929/ethz-b-000519202)
27. [When Replanning Becomes the Bottleneck: Budgeted Replanning for Embodied Agents](https://doi.org/10.48550/arxiv.2608.01428)
28. [Slipstream: Trajectory-Grounded Compaction Validation for Long-Horizon Agents](https://doi.org/10.48550/arxiv.2605.08580)
29. [OpenMobile: Building Open Mobile Agents with Task and Trajectory Synthesis](https://doi.org/10.48550/arxiv.2604.15093)
30. [Agentic Search for Counterfactual Recourse under Fixed LLM Budgets](https://doi.org/10.48550/arxiv.2606.08696)

### F4_3_arxiv

- 查询：`all:"motion forecasting" AND (all:efficient OR all:"sparse attention") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:13+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22motion+forecasting%22+AND+%28all%3Aefficient+OR+all%3A%22sparse+attention%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：83；返回：30。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [QML for Argoverse 2 Motion Forecasting Challenge](http://arxiv.org/abs/2207.06553v1)
2. [Wayformer: Motion Forecasting via Simple & Efficient Attention Networks](http://arxiv.org/abs/2207.05844v1)
3. [Forecast-PEFT: Parameter-Efficient Fine-Tuning for Pre-trained Motion Forecasting Models](http://arxiv.org/abs/2407.19564v2)
4. [CoT-Drive: Efficient Motion Forecasting for Autonomous Driving with LLMs and Chain-of-Thought Prompting](http://arxiv.org/abs/2503.07234v1)
5. [LaserFlow: Efficient and Probabilistic Object Detection and Motion Forecasting](http://arxiv.org/abs/2003.05982v4)
6. [Motion Forecasting in Continuous Driving](http://arxiv.org/abs/2410.06007v1)
7. [ProphNet: Efficient Agent-Centric Motion Forecasting with Anchor-Informed Proposals](http://arxiv.org/abs/2303.12071v3)
8. [EqDrive: Efficient Equivariant Motion Forecasting with Multi-Modality for Autonomous Driving](http://arxiv.org/abs/2310.17540v3)
9. [LaneRCNN: Distributed Representations for Graph-Centric Motion Forecasting](http://arxiv.org/abs/2101.06653v1)
10. [SurgGMF: Fully Causal Gaussian Motion Forecasting for Anticipatory Surgical Scene Rendering](http://arxiv.org/abs/2609.34733v1)
11. [Efficient Data Representation for Motion Forecasting: A Scene-Specific Trajectory Set Approach](http://arxiv.org/abs/2407.20732v2)
12. [Motron: Multimodal Probabilistic Human Motion Forecasting](http://arxiv.org/abs/2203.04132v3)
13. [Differentiable Semantic Meta-Learning Framework for Long-Tail Motion Forecasting in Autonomous Driving](http://arxiv.org/abs/2511.06649v1)
14. [Robot Interaction Behavior Generation based on Social Motion Forecasting for Human-Robot Interaction](http://arxiv.org/abs/2402.04768v2)
15. [Complementary Learning System Empowers Online Continual Learning of Vehicle Motion Forecasting in Smart Cities](http://arxiv.org/abs/2508.19597v2)
16. [DeMo: Decoupling Motion Forecasting into Directional Intentions and Dynamic States](http://arxiv.org/abs/2410.05982v1)
17. [MoDAR: Using Motion Forecasting for 3D Object Detection in Point Cloud Sequences](http://arxiv.org/abs/2306.03206v1)
18. [Occupancy Flow Fields for Motion Forecasting in Autonomous Driving](http://arxiv.org/abs/2203.03875v1)
19. [Scaling Laws of Motion Forecasting and Planning -- Technical Report](http://arxiv.org/abs/2506.08228v2)
20. [Narrowing the Coordinate-frame Gap in Behavior Prediction Models: Distillation for Efficient and Accurate Scene-centric Motion Forecasting](http://arxiv.org/abs/2206.03970v2)
21. [SPARC: Single-Pass Scaling for Motion Forecasting with Conformal Bayesian Last Layers](http://arxiv.org/abs/2608.20802v1)
22. [KI-PMF: Knowledge Integrated Plausible Motion Forecasting](http://arxiv.org/abs/2310.12007v3)
23. [HUMOF: Human Motion Forecasting in Interactive Social Scenes](http://arxiv.org/abs/2506.03753v3)
24. [Future-Aware Interaction Network For Motion Forecasting](http://arxiv.org/abs/2503.06565v1)
25. [Physics-Informed Neural Controlled Differential Equations for Scalable Long Horizon Multi-Agent Motion Forecasting](http://arxiv.org/abs/2510.00401v1)
26. [Robust Human Motion Forecasting using Transformer-based Model](http://arxiv.org/abs/2302.08274v3)
27. [RV-FuseNet: Range View Based Fusion of Time-Series LiDAR Data for Joint 3D Object Detection and Motion Forecasting](http://arxiv.org/abs/2005.10863v3)
28. [GoRela: Go Relative for Viewpoint-Invariant Motion Forecasting](http://arxiv.org/abs/2211.02545v2)
29. [Motion Style Transfer: Modular Low-Rank Adaptation for Deep Motion Forecasting](http://arxiv.org/abs/2211.03165v1)
30. [Fast and Furious: Real Time End-to-End 3D Detection, Tracking and Motion Forecasting with a Single Convolutional Net](http://arxiv.org/abs/2012.12395v1)

### F4_3_openalex

- 查询：`efficient motion forecasting sparse attention`
- 日期：2026-11-08T13:10:04+08:00
- 端点：https://api.openalex.org/works?search=efficient+motion+forecasting+sparse+attention&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：20248；返回：30。
- 已进入A清单的命中：#24 [Efficient Baselines for Motion Prediction in Autonomous Driving](https://doi.org/10.1109/tits.2023.3331143)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Wayformer: Motion Forecasting via Simple & Efficient Attention Networks](https://doi.org/10.1109/icra48891.2023.10160609)
2. [Learning Lane Graph Representations for Motion Forecasting](https://doi.org/10.1007/978-3-030-58536-5_32)
3. [LaserFlow: Efficient and Probabilistic Object Detection and Motion Forecasting](https://doi.org/10.1109/lra.2020.3047793)
4. [ProphNet: Efficient Agent-Centric Motion Forecasting with Anchor-Informed Proposals](https://doi.org/10.1109/cvpr52729.2023.02106)
5. [Self-Distillation Attention for Efficient and Accurate Motion Prediction in Autonomous Driving](https://doi.org/10.1109/tits.2025.3535772)
6. [TPCN: Temporal Point Cloud Networks for Motion Forecasting](https://doi.org/10.1109/cvpr46437.2021.01116)
7. [Occupancy Flow Fields for Motion Forecasting in Autonomous Driving](https://doi.org/10.1109/lra.2022.3151613)
8. [Forecasting Motion in the Wild](https://doi.org/10.1007/978-3-032-37359-5_15)
9. [Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective](https://doi.org/10.1109/cvpr52688.2022.01657)
10. [Motion forecasting for autonomous vehicles: a survey](https://doi.org/10.1007/s13042-025-02859-8)
11. [PoseGPT: Quantization-Based 3D Human Motion Generation and Forecasting](https://doi.org/10.1007/978-3-031-20068-7_24)
12. [Learning Cooperative Trajectory Representations for Motion Forecasting](https://doi.org/10.52202/079017-0429)
13. [Class-Incremental Motion Forecasting](https://doi.org/10.48550/arxiv.2603.09420)
14. [Integrated Multimodal Perception and Predictive Motion Forecasting via Cross-Modal Adaptive Attention](https://doi.org/10.3390/futuretransp6020064)
15. [FFINet: Future Feedback Interaction Network for Motion Forecasting](https://doi.org/10.1109/tits.2024.3381631)
16. [Efficient Human Motion Prediction in 3D Using Parallel Enhanced Attention with Sparse Spatiotemporal Modeling](https://doi.org/10.3390/electronics14091773)
17. [DeMo: Decoupling Motion Forecasting into Directional Intentions and Dynamic States](https://doi.org/10.52202/079017-3383)
18. [WOMD-LiDAR: Raw Sensor Dataset Benchmark for Motion Forecasting](https://doi.org/10.1109/icra57147.2024.10610651)
19. [Sparse VideoGen: Accelerating Video Diffusion Transformers with Spatial-Temporal Sparsity](https://doi.org/10.48550/arxiv.2502.01776)
20. [Data-Efficient Probabilistic Learning for Human Motion Forecasting](https://openalex.org/W7219933088)
21. [Annealed Winner-Takes-All for Motion Forecasting](https://doi.org/10.1109/icra55743.2025.11128554)
22. [Dynamic Scenario Representation Learning for Motion Forecasting With Heterogeneous Graph Convolutional Recurrent Networks](https://doi.org/10.1109/lra.2023.3262150)
23. [Modality-Aware Zero-Shot Pruning and Sparse Attention for Efficient Multimodal Edge Inference](https://doi.org/10.48550/arxiv.2604.08971)
24. [Efficient Baselines for Motion Prediction in Autonomous Driving](https://doi.org/10.1109/tits.2023.3331143)
25. [Radial Attention: $\mathcal{O}(n\log n)$ Sparse Attention with Energy Decay for Long Video Generation](https://doi.org/10.52202/085713-0568)
26. [Argoverse: 3D Tracking and Forecasting With Rich Maps](https://doi.org/10.1109/cvpr.2019.00895)
27. [KI-PMF: Knowledge Integrated Plausible Motion Forecasting](https://doi.org/10.1109/iv55156.2024.10588640)
28. [SEPT: Towards Efficient Scene Representation Learning for Motion Prediction](https://doi.org/10.48550/arxiv.2309.15289)
29. [SparseAD: Sparse Query-Centric Paradigm for Efficient End-to-End Autonomous Driving](https://doi.org/10.1109/tai.2025.3639457)
30. [Trajectory Mamba: Efficient Attention-Mamba Forecasting Model Based on Selective SSM](https://doi.org/10.1109/cvpr52734.2025.01126)

### F4_4_arxiv

- 查询：`all:"trajectory prediction" AND (all:"load aware" OR all:"computational budget" OR all:sparsification) AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:17+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22trajectory+prediction%22+AND+%28all%3A%22load+aware%22+OR+all%3A%22computational+budget%22+OR+all%3Asparsification%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：4；返回：4。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Mobility-Aware Asynchronous Federated Learning with Dynamic Sparsification](http://arxiv.org/abs/2506.07328v1)
2. [FedPGT: Progressive Gradient Transmission for Vehicular Federated Learning over Time-Varying Channels](http://arxiv.org/abs/2609.18089v1)
3. [Predictive Planner for Autonomous Driving with Consistency Models](http://arxiv.org/abs/2502.08033v3)
4. [CTP-FL: Common-Trajectory Gradient Prediction for Federated Learning](http://arxiv.org/abs/2609.35130v1)

### F4_4_openalex

- 查询：`trajectory prediction load aware agent selection computational budget`
- 日期：2026-11-08T13:10:06+08:00
- 端点：https://api.openalex.org/works?search=trajectory+prediction+load+aware+agent+selection+computational+budget&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：6763；返回：30。
- 已进入A清单的命中：#30 [Downstream-Aware Context Selection for Online In-Context Reinforcement Learning](https://doi.org/10.48550/arxiv.2609.33166)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Active Client Selection in Federated Trajectory Prediction with Uncertainty-Awareness and Heterogeneous Complexity](https://doi.org/10.48550/arxiv.2609.29600)
2. [TRACER: Trajectory-Aware Tool Retrieval for LLM Agents](https://doi.org/10.48550/arxiv.2610.21267)
3. [SkillSelect-Serve: QoS-Aware Budgeted Skill Service Recommendation for LLM Agents](https://doi.org/10.48550/arxiv.2607.00011)
4. [Uncertainty-Aware Marketing Attribution Inference and Budget Decision-Making with Intelligent Agents](https://doi.org/10.1145/3813822.3814087)
5. [Recent Advances in Multi-Agent Human Trajectory Prediction: A Comprehensive Review](https://doi.org/10.48550/arxiv.2506.14831)
6. [Trajectory-Derived Confidence for Reliable, Resource-Aware Clinical Text-to-SQL Agents](https://doi.org/10.48550/arxiv.2610.04156)
7. [Edge-deployed streaming real-time trajectory prediction](https://doi.org/10.1007/s00138-026-01939-1)
8. [Review of Pedestrian Trajectory Prediction Methods: Comparing Deep Learning and Knowledge-Based Approaches](https://doi.org/10.1109/tits.2022.3205676)
9. [AutoRefine: Compiling Trajectories into Validated Typed Agent Artifacts](https://doi.org/10.48550/arxiv.2601.22758)
10. [Cross-Layer Misalignment Detection in Agent Skills: A Progressive Loading-Aware Contrastive Learning Approach](https://doi.org/10.48550/arxiv.2607.10534)
11. [Prediction-Uncertainty-Aware Adaptive Dual-Timescale Multi- Agent Resource Orchestration for Integrated Energy Lakehouses](https://doi.org/10.21203/rs.3.rs-10774990/v1)
12. [TRACE: Trajectory-robust Admission with Evidence Ordering for Efficient GUI Agents](https://doi.org/10.48550/arxiv.2609.10297)
13. [Context-Aware RL for Agentic and Multimodal LLMs](https://doi.org/10.48550/arxiv.2606.17053)
14. [Optimal Skill Selection for LLM Agents with Provable Bicriteria Guarantees](https://doi.org/10.48550/arxiv.2608.19993)
15. [On the Clock: Towards Punctual and Productive Time-Budgeted AI Agents](https://doi.org/10.48550/arxiv.2610.10833)
16. [EnCost: uplink-cost-aware cluster-head selection with sink-trajectory look-ahead for energy-efficient mobile-sink wireless sensor networks](https://doi.org/10.1038/s41598-026-69620-1)
17. [SafeComm-Agent: A Security-Aware Communication and Inference Optimization Framework for Multi-Agent Embodied Intelligence Systems](https://doi.org/10.66238/fsrma139)
18. [Trajectory planning in the presence of obstacles, prediction and real-time scheduling](https://doi.org/10.70675/1fbb4b9bz0ed0z4bb3z8c9dz156bd693c09e)
19. [When Should Agents Check External State? Budgeting Observations for Stored Intentions](https://doi.org/10.48550/arxiv.2609.37125)
20. [CellScientist: From Execution Feedback to Auditable Model-Revision Trajectories for Cellular Perturbation Prediction](https://doi.org/10.48550/arxiv.2605.07335)
21. [TAP: Efficient Long-Horizon Agent Pruning via Trajectory-Anchored Recovery](https://doi.org/10.48550/arxiv.2610.09074)
22. [RAP: Research Attention Prediction in Language Agents](https://doi.org/10.48550/arxiv.2609.10092)
23. [Networking-Aware Energy Efficiency in Agentic AI Inference: A Survey](https://doi.org/10.48550/arxiv.2604.07857)
24. [Dependency-Aware Reward Shaping for Agentic Reinforcement Learning](https://doi.org/10.48550/arxiv.2610.01207)
25. [Quality-Aware Cross-Model Computation Reuse](https://doi.org/10.48550/arxiv.2610.05285)
26. [ExRole: From Team Trajectories to Executable Roles in Multi-Agent Language Models](https://doi.org/10.48550/arxiv.2608.11949)
27. [Balancing Cost and Risk in High-Load Power Systems: An Integrated Prediction–Optimization Strategy](https://doi.org/10.3390/math14081247)
28. [NOVA: A Verification-Aware Agent Harness for Architecture Evolution in Industrial Recommender Systems](https://doi.org/10.48550/arxiv.2606.27243)
29. [Automating SKILL.md Generation for Computer-Using Agents via Interaction Trajectory Mining](https://doi.org/10.48550/arxiv.2606.20363)
30. [Downstream-Aware Context Selection for Online In-Context Reinforcement Learning](https://doi.org/10.48550/arxiv.2609.33166)

### F5_1_arxiv

- 查询：`all:Who2com OR all:When2com AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:21+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3AWho2com+OR+all%3AWhen2com+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：2；返回：2。
- 已进入A清单的命中：#1 [Who2com: Collaborative Perception via Learnable Handshake Communication](http://arxiv.org/abs/2003.09575v1)；#2 [When2com: Multi-Agent Perception via Communication Graph Grouping](http://arxiv.org/abs/2006.00176v2)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Who2com: Collaborative Perception via Learnable Handshake Communication](http://arxiv.org/abs/2003.09575v1)
2. [When2com: Multi-Agent Perception via Communication Graph Grouping](http://arxiv.org/abs/2006.00176v2)

### F5_1_openalex

- 查询：`Who2com When2com collaborator selection bandwidth`
- 日期：2026-11-08T13:10:09+08:00
- 端点：https://api.openalex.org/works?search=Who2com+When2com+collaborator+selection+bandwidth&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：73；返回：30。
- 已进入A清单的命中：#1 [When2com: Multi-Agent Perception via Communication Graph Grouping](https://doi.org/10.1109/cvpr42600.2020.00416)；#4 [Select2Col: Leveraging Spatial-Temporal Importance of Semantic Information for Efficient Collaborative Perception](https://doi.org/10.1109/tvt.2024.3390414)；#5 [Where2comm: Communication-Efficient Collaborative Perception Via Spatial Confidence Maps](https://doi.org/10.52202/068431-0352)；#12 [HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems](https://doi.org/10.48550/arxiv.2607.00191)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [When2com: Multi-Agent Perception via Communication Graph Grouping](https://doi.org/10.1109/cvpr42600.2020.00416)
2. [UMC: A Unified Bandwidth-efficient and Multi-resolution based Collaborative Perception Framework](https://doi.org/10.1109/iccv51070.2023.00752)
3. [Pragmatic Communication in Multi-Agent Collaborative Perception](https://doi.org/10.1109/tpami.2026.3680062)
4. [Select2Col: Leveraging Spatial-Temporal Importance of Semantic Information for Efficient Collaborative Perception](https://doi.org/10.1109/tvt.2024.3390414)
5. [Where2comm: Communication-Efficient Collaborative Perception Via Spatial Confidence Maps](https://doi.org/10.52202/068431-0352)
6. [Collaborative Perception in Autonomous Driving: Methods, Datasets, and Challenges](https://doi.org/10.1109/mits.2023.3298534)
7. [WhisperNet: A Scalable Solution for Bandwidth-Efficient Collaboration](https://doi.org/10.48550/arxiv.2603.01708)
8. [Overcoming Obstructions via Bandwidth-Limited Multi-Agent Spatial Handshaking](https://doi.org/10.1109/iros51168.2021.9636761)
9. [Communication-Efficient Collaborative Perception via Information Filling with Codebook](https://doi.org/10.1109/cvpr52733.2024.01466)
10. [Data optimization strategies for collaborative perception](https://doi.org/10.2352/ei.2025.37.15.avm-110)
11. [Towards Vehicle-to-everything Autonomous Driving: A Survey on Collaborative Perception](https://doi.org/10.48550/arxiv.2308.16714)
12. [HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems](https://doi.org/10.48550/arxiv.2607.00191)
13. [CoSDH: Communication-Efficient Collaborative Perception via Supply-Demand Awareness and Intermediate-Late Hybridization](https://doi.org/10.1109/cvpr52734.2025.00641)
14. [Attention Based Feature Fusion For Multi-Agent Collaborative Perception](https://doi.org/10.48550/arxiv.2305.02061)
15. [CABLE: Cloud-Assisted Bandwidth-efficient LMM-based Encoding for V2X Systems](https://doi.org/10.48550/arxiv.2606.19258)
16. [A Survey on Intermediate Fusion Methods for Collaborative Perception Categorized by Real World Challenges](https://doi.org/10.1109/iv55156.2024.10588382)
17. [Is Intermediate Fusion All You Need for UAV-Based Collaborative Perception?](https://doi.org/10.1109/itsc60802.2025.11423195)
18. [LCV2I: Communication-Efficient and High-Performance Collaborative Perception Framework with Low-Resolution LiDAR](https://doi.org/10.48550/arxiv.2502.17039)
19. [V2X-DSC: Multi-Agent Collaborative Perception with Distributed Source Coding Guided Communication](https://doi.org/10.48550/arxiv.2602.00687)
20. [MCOP: Multi-UAV Collaborative Occupancy Prediction](https://doi.org/10.1109/iccv51701.2025.02529)
21. [UECP: Uncertainty-Enhanced Collaborative Perception](https://doi.org/10.1007/978-3-032-37095-2_7)
22. [CoLC: Communication-Efficient Collaborative Perception with LiDAR Completion](https://doi.org/10.48550/arxiv.2603.00682)
23. [STAMP: Scalable Task And Model-agnostic Collaborative Perception](https://doi.org/10.48550/arxiv.2501.18616)
24. [INTELLIGENT BANDWIDTH ALLOCATION FOR COOPERATIVE PERCEPTION IN EDGE–IOT VEHICULAR SYSTEMS: LEARNING WHAT TO SHARE UNDER COMMUNICATION BUDGETS](https://doi.org/10.30574/wjarr.2026.31.3.2478)
25. [V2X-PC: Vehicle-to-everything Collaborative Perception via Point Cluster](https://doi.org/10.48550/arxiv.2403.16635)
26. [What Makes Good Collaborative Views? Contrastive Mutual Information Maximization for Multi-Agent Perception](https://doi.org/10.1609/aaai.v38i16.29705)
27. [DCP-Net: A Distributed Collaborative Perception Network for Remote Sensing Semantic Segmentation](https://doi.org/10.36227/techrxiv.24082554)
28. [Birdcast: Interest-aware BEV Multicasting for Infrastructure-assisted Collaborative Perception](https://doi.org/10.48550/arxiv.2604.00701)
29. [RC-GeoCP: Geometric Consensus for 4D Radar-Camera Collaborative Perception](https://doi.org/10.48550/arxiv.2603.00654)
30. [Toward Collaborative Autonomous Driving: Simulation Platform and End-to-End System](https://doi.org/10.1109/tpami.2025.3560327)

### F5_2_arxiv

- 查询：`all:Where2comm OR (all:"cooperative perception" AND all:"collaborator selection") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:24+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3AWhere2comm+OR+%28all%3A%22cooperative+perception%22+AND+all%3A%22collaborator+selection%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：8；返回：8。
- 已进入A清单的命中：#1 [SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data](http://arxiv.org/abs/2609.32863v1)；#2 [Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps](http://arxiv.org/abs/2209.12836v1)；#3 [HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems](http://arxiv.org/abs/2607.00191v1)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data](http://arxiv.org/abs/2609.32863v1)
2. [Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps](http://arxiv.org/abs/2209.12836v1)
3. [HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems](http://arxiv.org/abs/2607.00191v1)
4. [Communication-Efficient Collaborative Perception via Information Filling with Codebook](http://arxiv.org/abs/2405.04966v1)
5. [InfoCom: Kilobyte-Scale Communication-Efficient Collaborative Perception with Information Bottleneck](http://arxiv.org/abs/2512.10305v1)
6. [Communication-Efficient Multi-Agent 3D Detection via Hybrid Collaboration](http://arxiv.org/abs/2508.07092v1)
7. [Sparse2comm: Towards Robust Cooperative 3D Object Detection](http://arxiv.org/abs/2610.08573v1)
8. [GLST: Defending Confidence-Driven V2X Collaborative Perception Against Stealthy Multi-Attacker Feature Injection](http://arxiv.org/abs/2607.23059v1)

### F5_2_openalex

- 查询：`Where2comm cooperative perception communication selection`
- 日期：2026-11-08T13:10:12+08:00
- 端点：https://api.openalex.org/works?search=Where2comm+cooperative+perception+communication+selection&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：223；返回：30。
- 已进入A清单的命中：#1 [Where2comm: Communication-Efficient Collaborative Perception Via Spatial Confidence Maps](https://doi.org/10.52202/068431-0352)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [Where2comm: Communication-Efficient Collaborative Perception Via Spatial Confidence Maps](https://doi.org/10.52202/068431-0352)
2. [Learning for Vehicle-to-Vehicle Cooperative Perception Under Lossy Communication](https://doi.org/10.1109/tiv.2023.3260040)
3. [Interruption-Aware Cooperative Perception for V2X Communication-Aided Autonomous Driving](https://doi.org/10.1109/tiv.2024.3371974)
4. [Semantic Communication for Cooperative Perception Using HARQ](https://doi.org/10.1109/tccn.2025.3579540)
5. [Vehicle-to-Everything Cooperative Perception for Autonomous Driving](https://doi.org/10.1109/jproc.2025.3600903)
6. [Task-Oriented Communication for Vehicle-to-Infrastructure Cooperative Perception](https://doi.org/10.1109/mlsp58920.2024.10734780)
7. [Reason-to-Transmit: Deliberative Adaptive Communication for Cooperative Perception](https://doi.org/10.48550/arxiv.2603.20308)
8. [COOPERTRIM: Adaptive Data Selection for Uncertainty-Aware Cooperative Perception](https://doi.org/10.48550/arxiv.2602.13287)
9. [Data optimization strategies for collaborative perception](https://doi.org/10.2352/ei.2025.37.15.avm-110)
10. [Communication-Efficient Collaborative Perception via Information Filling with Codebook](https://doi.org/10.1109/cvpr52733.2024.01466)
11. [SemRD-V2X: Closure-Guided Communication with Bounded Inference for Cooperative Perception](https://doi.org/10.48550/arxiv.2609.34353)
12. [JigsawComm: Joint Semantic Feature Encoding and Transmission for Communication-Efficient Cooperative Perception](https://doi.org/10.48550/arxiv.2511.17843)
13. [Wireless Communication as an Information Sensor for Multi-agent Cooperative Perception: A Survey](https://doi.org/10.48550/arxiv.2505.00747)
14. [Coop-WD: Cooperative Perception With Weighting and Denoising for Robust V2V Communication](https://doi.org/10.1109/tits.2026.3703542)
15. [QUEST: Query Stream for Practical Cooperative Perception](https://doi.org/10.1109/icra57147.2024.10610214)
16. [MirrorComm: A Communication-Efficient Cooperative Perception Framework via Mirrored World Models](https://doi.org/10.48550/arxiv.2611.02405)
17. [mmCooper: A Multi-Agent Multi-Stage Communication-Efficient and Collaboration-Robust Cooperative Perception Framework](https://doi.org/10.1109/iccv51701.2025.02637)
18. [Behaviour-Aware Vehicle Prioritization for Bandwidth-Efficient Cooperative Perception in Constrained V2V Communication](https://doi.org/10.1109/iccworkshops63917.2026.11586311)
19. [EcoCert-V2X: Risk-Aware Adaptive Cooperation for Communication-Efficient V2X Cooperative Perception](https://doi.org/10.3390/s26196025)
20. [Spontaneous Risk-Aware Selective Cooperative Perception](https://doi.org/10.2139/ssrn.5765967)
21. [LLM-Assisted Coalition Formation for Cooperative Perception in Autonomous Driving](https://doi.org/10.48550/arxiv.2608.00690)
22. [CoMamba: Real-time Cooperative Perception Unlocked with State-Space Models](https://doi.org/10.1109/iros60139.2025.11245863)
23. [AdaMap: High-Scalable Real-Time Cooperative Perception at the Edge](https://doi.org/10.1145/3583740.3626612)
24. [Understanding and Repairing Cooperative Perception under Adverse Weather](https://doi.org/10.48550/arxiv.2610.35110)
25. [INTELLIGENT BANDWIDTH ALLOCATION FOR COOPERATIVE PERCEPTION IN EDGE–IOT VEHICULAR SYSTEMS: LEARNING WHAT TO SHARE UNDER COMMUNICATION BUDGETS](https://doi.org/10.30574/wjarr.2026.31.3.2478)
26. [CATNet: Collaborative Alignment and Transformation Network for Cooperative Perception](https://doi.org/10.48550/arxiv.2603.05255)
27. [HMS-SCP: Task-Oriented Multi-Scale Semantic Communication for V2X Cooperative Perception](https://doi.org/10.48550/arxiv.2608.14603)
28. [Dense Coverage, Sparse Refinement: Byte-Constrained Cooperative Perception](https://doi.org/10.48550/arxiv.2609.29456)
29. [Communication-Efficient Cooperative SLAMMOT via Determining the Number of Collaboration Vehicles](https://doi.org/10.48550/arxiv.2411.17432)
30. [RCooper: A Real-world Large-scale Dataset for Roadside Cooperative Perception](https://doi.org/10.1109/cvpr52733.2024.02109)

### F5_3_arxiv

- 查询：`all:V2X AND (all:"selective transmission" OR all:"trajectory prediction") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:28+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3AV2X+AND+%28all%3A%22selective+transmission%22+OR+all%3A%22trajectory+prediction%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：21；返回：21。
- 已进入A清单的命中：#2 [V2X-RECT: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction](http://arxiv.org/abs/2511.17941v1)；#9 [Co-MTP: A Cooperative Trajectory Prediction Framework with Multi-Temporal Fusion for Autonomous Driving](http://arxiv.org/abs/2502.16589v3)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [CoPAD : Multi-source Trajectory Fusion and Cooperative Trajectory Prediction with Anchor-oriented Decoder in V2X Scenarios](http://arxiv.org/abs/2509.15984v1)
2. [V2X-RECT: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction](http://arxiv.org/abs/2511.17941v1)
3. [Spatiotemporal Capsule Neural Network for Vehicle Trajectory Prediction](http://arxiv.org/abs/2303.02880v1)
4. [Digital-Twin Losses for Lane-Compliant Trajectory Prediction at Urban Intersections](http://arxiv.org/abs/2603.05546v1)
5. [Digital Twin-Empowered Routing Management for Reliable Multi-Hop Millimeter Wave V2X](http://arxiv.org/abs/2409.00040v1)
6. [Mind the Noise: Sensitivity of Transformer-based Interaction-Aware Trajectory Prediction Models to Noisy Data](http://arxiv.org/abs/2606.21344v1)
7. [Digital Twin-Enabled Blockage-Aware Dynamic mmWave Multi-Hop V2X Communication](http://arxiv.org/abs/2503.03590v3)
8. [SemAgent: Semantic-Driven Agentic AI Empowered Trajectory Prediction in Vehicular Networks](http://arxiv.org/abs/2512.00834v1)
9. [Co-MTP: A Cooperative Trajectory Prediction Framework with Multi-Temporal Fusion for Autonomous Driving](http://arxiv.org/abs/2502.16589v3)
10. [Knowledge-Informed Multi-Agent Trajectory Prediction at Signalized Intersections for Infrastructure-to-Everything](http://arxiv.org/abs/2501.13461v2)
11. [Conformal Trajectory Prediction with Multi-View Data Integration in Cooperative Driving](http://arxiv.org/abs/2408.00374v3)
12. [Predicting Networks Before They Happen: Experimentation on a Real-Time V2X Digital Twin](http://arxiv.org/abs/2601.16559v2)
13. [PAMPOS: Causal Transformer-based Trajectory Prediction for Attack-Agnostic Misbehavior Detection in V2X Networks](http://arxiv.org/abs/2605.06833v1)
14. [V2X Intention Sharing for Cooperative Electrically Power-Assisted Cycles](http://arxiv.org/abs/2506.22223v1)
15. [CAMASA: A CAM-based Dataset from the MASA Living Lab](http://arxiv.org/abs/2606.10641v1)
16. [Hypergame-based Cognition Modeling and Intention Interpretation for Human-Driven Vehicles in Connected Mixed Traffic](http://arxiv.org/abs/2510.15573v1)
17. [Importance of Intent-Sharing for V2X-based Maneuver Coordination](http://arxiv.org/abs/2606.24203v1)
18. [EffiComm: Bandwidth Efficient Multi Agent Communication](http://arxiv.org/abs/2507.19354v1)
19. [Context-Aware Target Classification with Hybrid Gaussian Process prediction for Cooperative Vehicle Safety systems](http://arxiv.org/abs/2212.12819v1)
20. [From Stealthy Data Fabrication to Unsafe Driving: Realistic Scenario Attacks on Collaborative Perception](http://arxiv.org/abs/2605.01301v2)
21. [LLM-Based Multi-Agent Systems over Wireless Networks: A Joint Agent--Network Design Perspective](http://arxiv.org/abs/2609.37094v1)

### F5_3_openalex

- 查询：`V2X selective transmission trajectory prediction`
- 日期：2026-11-08T13:10:14+08:00
- 端点：https://api.openalex.org/works?search=V2X+selective+transmission+trajectory+prediction&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：961；返回：30。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [A Tutorial on 5G NR V2X Communications](https://doi.org/10.1109/comst.2021.3057017)
2. [Securing Vehicle-to-Everything (V2X) Communication Platforms](https://doi.org/10.1109/tiv.2020.2987430)
3. [6G for Vehicle-to-Everything (V2X) Communications: Enabling Technologies, Challenges, and Opportunities](https://doi.org/10.1109/jproc.2022.3173031)
4. [Spatiotemporal Semantic V2X Framework for Cooperative Collision Prediction](https://doi.org/10.1109/icc59461.2026.11587981)
5. [A Comprehensive Survey of V2X Cybersecurity Mechanisms and Future Research Paths](https://doi.org/10.1109/ojcoms.2023.3239115)
6. [Deep Reinforcement Learning Assisted Beam Tracking and Data Transmission for 5G V2X Networks](https://doi.org/10.1109/tits.2023.3272548)
7. [V2X-Based Vehicular Positioning: Opportunities, Challenges, and Future Directions](https://doi.org/10.1109/mwc.001.2000259)
8. [Digital Twin-Enabled Blockage-Aware Dynamic mmWave Multi-Hop V2X Communication](https://doi.org/10.1109/access.2025.3583879)
9. [Leveraging the edge and cloud for V2X-based real-time object detection in autonomous driving](https://doi.org/10.1016/j.comcom.2023.11.025)
10. [V2X Communication Reliability Improvement through QoS Prediction and Reservation Using Network Virtualization Technology](https://doi.org/10.4236/cn.2026.183004)
11. [On the Design of Sidelink for Cellular V2X: A Literature Review and Outlook for Future](https://doi.org/10.1109/access.2021.3094161)
12. [Trajectory prediction for autonomous driving: Progress, limitations, and future directions](https://doi.org/10.1016/j.inffus.2025.103588)
13. [Cooperative Safety Intelligence Over V2X Networks: A Survey](https://doi.org/10.1109/comst.2026.3723946)
14. [Deep Learning of Transferable MIMO Channel Modes for 6G V2X Communications](https://doi.org/10.1109/tap.2022.3169950)
15. [Predicting CAM generation times through machine learning for cellular V2X communication](https://doi.org/10.1016/j.icte.2022.08.006)
16. [V2X Communication Computing Resource Collaboration Technology Based on Deep Reinforcement Learning](https://doi.org/10.62051/ijcsit.v4n1.08)
17. [Robust cooperative positioning using DGPS and UWB for V2X applications](https://openalex.org/W2745336177)
18. [A Survey of Autonomous Driving Trajectory Prediction: Methodologies, Challenges, and Future Prospects](https://doi.org/10.3390/machines13090818)
19. [UniMM-V2X: MoE-Enhanced Multi-Level Fusion for End-to-End Cooperative Autonomous Driving](https://doi.org/10.1609/aaai.v40i11.37870)
20. [UniMM-V2X: MoE-Enhanced Multi-Level Fusion for End-to-End Cooperative Autonomous Driving](https://doi.org/10.48550/arxiv.2511.09013)
21. [Sensor-Drop: Improving Robustness of Cooperative Perception under V2X Message Loss](https://openalex.org/W7220349034)
22. [An Empirical Study on V2X Enhanced Low-Cost GNSS Cooperative Positioning in Urban Environments](https://doi.org/10.3390/s19235201)
23. [Fastening the initial access in 5G NR sidelink for 6G V2X networks](https://doi.org/10.1016/j.vehcom.2021.100402)
24. [Scalable Multimodal Beam Alignment in V2X: An Anti-Imbalance Graph Learning Approach](https://doi.org/10.48550/arxiv.2604.21585)
25. [V2X Sidelink Positioning in FR1: Scenarios, Algorithms, and Performance Evaluation](https://doi.org/10.1109/jsac.2024.3414579)
26. [A Cyber Resilient Framework for V2X Enabled Roundabouts in Intelligent Transportation Systems](https://doi.org/10.1109/access.2025.3604095)
27. [Differentially private federated adversarial learning–based intrusion prevention for V2X communications](https://doi.org/10.1007/s10791-026-10398-1)
28. [Novel Actor-Critic Algorithm for Robust Decision Making of CAV under Delays and Loss of V2X Data](https://doi.org/10.48550/arxiv.2405.05072)
29. [Protocol Solutions for IEEE 802.11bd by Enhancing IEEE 802.11ad to Address Common Technical Challenges Associated With mmWave-Based V2X](https://doi.org/10.1109/access.2022.3208235)
30. [V2X-WAM: A Cooperative World Action Model for End-to-End Autonomous Driving](https://doi.org/10.48550/arxiv.2609.37098)

### F5_4_arxiv

- 查询：`all:"collaborative perception" AND (all:"agent selection" OR all:"bandwidth budget") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:32+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22collaborative+perception%22+AND+%28all%3A%22agent+selection%22+OR+all%3A%22bandwidth+budget%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：0；返回：0。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

无返回记录。

### F5_4_openalex

- 查询：`collaborative perception agent selection bandwidth budget`
- 日期：2026-11-08T13:10:17+08:00
- 端点：https://api.openalex.org/works?search=collaborative+perception+agent+selection+bandwidth+budget&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：4267；返回：30。
- 已进入A清单的命中：#2 [Where2comm: Communication-Efficient Collaborative Perception Via Spatial Confidence Maps](https://doi.org/10.52202/068431-0352)；#15 [HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems](https://doi.org/10.48550/arxiv.2607.00191)
- 筛查范围：API题名已检查，相关摘要部分已读；未完成所有边界项核对。

前30条返回清单：

1. [WhisperNet: A Scalable Solution for Bandwidth-Efficient Collaboration](https://doi.org/10.48550/arxiv.2603.01708)
2. [Where2comm: Communication-Efficient Collaborative Perception Via Spatial Confidence Maps](https://doi.org/10.52202/068431-0352)
3. [Pragmatic Communication in Multi-Agent Collaborative Perception](https://doi.org/10.1109/tpami.2026.3680062)
4. [Attention Based Feature Fusion For Multi-Agent Collaborative Perception](https://doi.org/10.48550/arxiv.2305.02061)
5. [Adaptation-Free Heterogeneous Collaborative Perception with Unseen Agent Configurations](https://doi.org/10.48550/arxiv.2605.26642)
6. [Communication-Efficient Collaborative Perception via Information Filling with Codebook](https://doi.org/10.1109/cvpr52733.2024.01466)
7. [LR-V2X: Loss-Resilient Collaborative Perception under Low-Bandwidth Communication](https://doi.org/10.48550/arxiv.2610.11264)
8. [Towards Vehicle-to-everything Autonomous Driving: A Survey on Collaborative Perception](https://doi.org/10.48550/arxiv.2308.16714)
9. [INTELLIGENT BANDWIDTH ALLOCATION FOR COOPERATIVE PERCEPTION IN EDGE–IOT VEHICULAR SYSTEMS: LEARNING WHAT TO SHARE UNDER COMMUNICATION BUDGETS](https://doi.org/10.30574/wjarr.2026.31.3.2478)
10. [V2X-DSC: Multi-Agent Collaborative Perception with Distributed Source Coding Guided Communication](https://doi.org/10.48550/arxiv.2602.00687)
11. [GCP: Guarded Collaborative Perception With Spatial-Temporal Aware Malicious Agent Detection](https://doi.org/10.1109/tdsc.2026.3693684)
12. [DinoLink: A Token-Centric Representation Compression Framework for Bandwidth-Constrained Collaborative V2X Perception](https://doi.org/10.48550/arxiv.2606.26398)
13. [RSU-Assisted Resource Allocation for Collaborative Perception](https://doi.org/10.48550/arxiv.2509.17691)
14. [Extensible Heterogeneous Collaborative Perception in Autonomous Vehicles with Codebook Compression](https://doi.org/10.3390/robotics14120186)
15. [HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems](https://doi.org/10.48550/arxiv.2607.00191)
16. [CoLC: Communication-Efficient Collaborative Perception with LiDAR Completion](https://doi.org/10.48550/arxiv.2603.00682)
17. [Collaborative Perception—The Missing Piece in Realizing Fully Autonomous Driving](https://doi.org/10.3390/s23187854)
18. [SlimComm: Doppler-Guided Sparse Queries for Bandwidth-Efficient Cooperative 3-D Perception](https://doi.org/10.1109/iccvw69036.2025.00190)
19. [WaveComm: Lightweight Communication for Collaborative Perception via Wavelet Feature Distillation](https://doi.org/10.1109/icra57385.2026.11696382)
20. [Behaviour-Aware Vehicle Prioritization for Bandwidth-Efficient Cooperative Perception in Constrained V2V Communication](https://doi.org/10.1109/iccworkshops63917.2026.11586311)
21. [R-ACP: Real-Time Adaptive Collaborative Perception Leveraging Robust Task-Oriented Communications](https://doi.org/10.1109/jsac.2025.3623179)
22. [CoRA: A Collaborative Robust Architecture with Hybrid Fusion for Efficient Perception](https://doi.org/10.48550/arxiv.2512.13191)
23. [SGCP: A Self-Organized Game-Theoretic Framework For Collaborative Perception](https://doi.org/10.48550/arxiv.2601.12524)
24. [CoSDH: Communication-Efficient Collaborative Perception via Supply-Demand Awareness and Intermediate-Late Hybridization](https://doi.org/10.1109/cvpr52734.2025.00641)
25. [RC-GeoCP: Geometric Consensus for 4D Radar-Camera Collaborative Perception](https://doi.org/10.48550/arxiv.2603.00654)
26. [Birdcast: Interest-aware BEV Multicasting for Infrastructure-assisted Collaborative Perception](https://doi.org/10.48550/arxiv.2604.00701)
27. [Timeliness-Oriented Scheduling and Resource Allocation in Multi-Region Collaborative Perception](https://doi.org/10.1109/tvt.2026.3750285)
28. [Wireless Agentic AI with Retrieval-Augmented Multimodal Semantic Perception](https://doi.org/10.1109/mcom.001.2500293)
29. [Learning from Distributed Eyes: Leveraging Collaborative Perception for Automated Model Adaptation](https://doi.org/10.48550/arxiv.2609.18511)
30. [IFTR: An Instance-Level Fusion Transformer for Visual Collaborative Perception](https://doi.org/10.1007/978-3-031-73021-4_8)

### F6_1_arxiv

- 查询：`all:"autonomous driving" AND (all:"planning aware" OR all:"agent relevance") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:36+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22autonomous+driving%22+AND+%28all%3A%22planning+aware%22+OR+all%3A%22agent+relevance%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：13；返回：13。
- 已进入A清单的命中：#1 [RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving](http://arxiv.org/abs/2509.19789v1)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving](http://arxiv.org/abs/2509.19789v1)
2. [Planning-Aware Diffusion Networks for Enhanced Motion Forecasting in Autonomous Driving](http://arxiv.org/abs/2410.19639v2)
3. [V2V-GoT: Vehicle-to-Vehicle Cooperative Autonomous Driving with Multimodal Large Language Models and Graph-of-Thoughts](http://arxiv.org/abs/2509.18053v4)
4. [iPad: Iterative Proposal-centric End-to-End Autonomous Driving](http://arxiv.org/abs/2505.15111v1)
5. [ProDrive: Proactive Planning for Autonomous Driving via Ego-Environment Co-Evolution](http://arxiv.org/abs/2604.25329v1)
6. [DriveTransformer: Unified Transformer for Scalable End-to-End Autonomous Driving](http://arxiv.org/abs/2503.07656v2)
7. [Injecting Planning-Awareness into Prediction and Detection Evaluation](http://arxiv.org/abs/2110.03270v1)
8. [VR-Drive: Viewpoint-Robust End-to-End Driving with Feed-Forward 3D Gaussian Splatting](http://arxiv.org/abs/2510.23205v1)
9. [Rethink 3D Object Detection from Physical World](http://arxiv.org/abs/2507.00190v1)
10. [Rethinking Trajectory Forecasting Evaluation](http://arxiv.org/abs/2107.10297v1)
11. [Traffic Scene Generation from Natural Language Description for Autonomous Vehicles with Large Language Model](http://arxiv.org/abs/2409.09575v4)
12. [What's Hidden Matters: Identifying Planning-Critical Occluded Agents using Vision-Language Models](http://arxiv.org/abs/2607.00283v1)
13. [BEVTraj: Map-Free Multimodal Trajectory Prediction with Sensor-Derived BEV Context and Sparse Goal Reasoning](http://arxiv.org/abs/2509.10080v3)

### F6_1_openalex

- 查询：`planning aware agent relevance autonomous driving`
- 日期：2026-11-08T13:10:20+08:00
- 端点：https://api.openalex.org/works?search=planning+aware+agent+relevance+autonomous+driving&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：49679；返回：30。
- 已进入A清单的命中：#5 [RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving](https://doi.org/10.48550/arxiv.2509.19789)；#27 [Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis](https://doi.org/10.48550/arxiv.2606.10688)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [A Language Agent for Autonomous Driving](https://doi.org/10.48550/arxiv.2311.10813)
2. [Motion Planning for Autonomous Driving: The State of the Art and Future Perspectives](https://doi.org/10.1109/tiv.2023.3274536)
3. [Explanations in Autonomous Driving: A Survey](https://doi.org/10.1109/tits.2021.3122865)
4. [Autonomous Driving](https://doi.org/10.1007/978-3-662-48847-8)
5. [RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving](https://doi.org/10.48550/arxiv.2509.19789)
6. [Control-Aware Prediction Objectives for Autonomous Driving](https://doi.org/10.1109/icra46639.2022.9811884)
7. [Game-Theoretic Planning for Autonomous Driving among Risk-Aware Human Drivers](https://doi.org/10.1109/icra46639.2022.9811865)
8. [Multi-Agent Reinforcement Learning for Autonomous Driving: A Survey](https://doi.org/10.48550/arxiv.2408.09675)
9. [A Survey of Autonomous Driving: Common Practices and Emerging Technologies](https://doi.org/10.1109/access.2020.2983149)
10. [3D Object Detection for Autonomous Driving: A Survey](https://doi.org/10.1016/j.patcog.2022.108796)
11. [Milestones in Autonomous Driving and Intelligent Vehicles—Part II: Perception and Planning](https://doi.org/10.1109/tsmc.2023.3283021)
12. [Vehicle-to-Everything Cooperative Perception for Autonomous Driving](https://doi.org/10.1109/jproc.2025.3600903)
13. [Synthetic Datasets for Autonomous Driving: A Survey](https://doi.org/10.1109/tiv.2023.3331024)
14. [Autonomous Tester Agent Benchmark](https://doi.org/10.48550/arxiv.2307.13854)
15. [Vision Language Models in Autonomous Driving: A Survey and Outlook](https://doi.org/10.1109/tiv.2024.3402136)
16. [A Review of Multi-Sensor Fusion in Autonomous Driving](https://doi.org/10.3390/s25196033)
17. [CALMM-Drive: Confidence-Aware Autonomous Driving with Large Multimodal Model](https://doi.org/10.48550/arxiv.2412.04209)
18. [Traffic-Aware Autonomous Driving with Differentiable Traffic Simulation](https://doi.org/10.1109/icra48891.2023.10161408)
19. [Spatial-aware Vision Language Model for Autonomous Driving](https://doi.org/10.48550/arxiv.2512.24331)
20. [Social Coordination and Altruism in Autonomous Driving](https://doi.org/10.1109/tits.2022.3207872)
21. [PLOP: Probabilistic poLynomial Objects trajectory Planning for autonomous driving](https://doi.org/10.48550/arxiv.2003.08744)
22. [Verifiable Self-Aware Agent-Based Autonomous Systems](https://doi.org/10.1109/jproc.2020.2991262)
23. [Intention-aware Policy Graphs for Explainable Autonomous Driving](https://doi.org/10.1109/iv64158.2025.11097511)
24. [Explainable AI for Safe and Trustworthy Autonomous Driving: A Systematic Review](https://doi.org/10.1109/tits.2024.3474469)
25. [nuPlan-R: A Closed-Loop Planning Benchmark for Autonomous Driving via Reactive Multi-Agent Simulation](https://doi.org/10.1109/iv66570.2026.11623929)
26. [WHALES: A Multi-Agent Scheduling Dataset for Enhanced Cooperation in Autonomous Driving](https://doi.org/10.1109/iros60139.2025.11247472)
27. [Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis](https://doi.org/10.48550/arxiv.2606.10688)
28. [Self-Aware Active Learning Enables Continual Improvement in Autonomous Driving](https://doi.org/10.48550/arxiv.2608.29772)
29. [Explainability of Deep Vision-Based Autonomous Driving Systems: Review and Challenges](https://doi.org/10.1007/s11263-022-01657-x)
30. [DriveAgent: Multi-Agent Structured Reasoning With LLM and Multimodal Sensor Fusion for Autonomous Driving](https://doi.org/10.1109/lra.2025.3619807)

### F6_2_arxiv

- 查询：`all:planning AND all:agents AND (all:relevance OR all:importance) AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:40+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3Aplanning+AND+all%3Aagents+AND+%28all%3Arelevance+OR+all%3Aimportance%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：1150；返回：30。
- 已进入A清单的命中：#14 [Importance is in your attention: agent importance prediction for autonomous driving](http://arxiv.org/abs/2204.09121v1)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Efficient Multi-agent Epistemic Planning: Teaching Planners About Nested Belief](http://arxiv.org/abs/2110.02480v1)
2. [CTRMs: Learning to Construct Cooperative Timed Roadmaps for Multi-agent Path Planning in Continuous Spaces](http://arxiv.org/abs/2201.09467v1)
3. [Decentralized Multi-agent Plan Repair in Dynamic Environments](http://arxiv.org/abs/1202.2773v1)
4. [REVECA: Adaptive Planning and Trajectory-based Validation in Cooperative Language Agents using Information Relevance and Relative Proximity](http://arxiv.org/abs/2405.16751v2)
5. [Agents: An Open-source Framework for Autonomous Language Agents](http://arxiv.org/abs/2309.07870v3)
6. [Guiding Robot Exploration in Reinforcement Learning via Automated Planning](http://arxiv.org/abs/2004.11456v2)
7. [Towards Zero-Shot, Controllable Dialog Planning with LLMs](http://arxiv.org/abs/2410.05821v2)
8. [Reducing Onboard Processing Time for Path Planning in Dynamically Evolving Polygonal Maps](http://arxiv.org/abs/2305.04614v1)
9. [Visualizations for an Explainable Planning Agent](http://arxiv.org/abs/1709.04517v2)
10. [ToMCAT: Theory-of-Mind for Cooperative Agents in Teams via Multiagent Diffusion Policies](http://arxiv.org/abs/2502.18438v2)
11. [FMAP: Distributed Cooperative Multi-Agent Planning](http://arxiv.org/abs/1501.07250v1)
12. [Plan-and-Patch: Diffusion Language Models for Agentic Planning](http://arxiv.org/abs/2610.10786v1)
13. [FocalAD: Local Motion Planning for End-to-End Autonomous Driving](http://arxiv.org/abs/2506.11419v1)
14. [Importance is in your attention: agent importance prediction for autonomous driving](http://arxiv.org/abs/2204.09121v1)
15. [Cooperative Multi-Agent Planning: A Survey](http://arxiv.org/abs/1711.09057v1)
16. [Factorised Active Inference for Strategic Multi-Agent Interactions](http://arxiv.org/abs/2411.07362v2)
17. [Inferring the Goals of Communicating Agents from Actions and Instructions](http://arxiv.org/abs/2306.16207v1)
18. [Learning of Agent Capability Models with Applications in Multi-agent Planning](http://arxiv.org/abs/1411.1112v1)
19. [Agentic AI for Trip Planning Optimization Application](http://arxiv.org/abs/2605.00276v1)
20. [A Consciousness-Inspired Planning Agent for Model-Based Reinforcement Learning](http://arxiv.org/abs/2106.02097v3)
21. [EvoMem: Improving Multi-Agent Planning with Dual-Evolving Memory](http://arxiv.org/abs/2511.01912v2)
22. [UItron: Foundational GUI Agent with Advanced Perception and Planning](http://arxiv.org/abs/2508.21767v1)
23. [Decentralized Multi-Agent Goal Assignment for Path Planning using Large Language Models](http://arxiv.org/abs/2510.23824v1)
24. [LLM-Powered Decentralized Generative Agents with Adaptive Hierarchical Knowledge Graph for Cooperative Planning](http://arxiv.org/abs/2502.05453v1)
25. [From Plan to Action: How Well Do Agents Follow the Plan?](http://arxiv.org/abs/2604.12147v3)
26. [MSI-Agent: Incorporating Multi-Scale Insight into Embodied Agents for Superior Planning and Decision-Making](http://arxiv.org/abs/2409.16686v2)
27. [Interactive Speculative Planning: Enhance Agent Efficiency through Co-design of System and User Interface](http://arxiv.org/abs/2410.00079v1)
28. [Reward Bound for Behavioral Guarantee of Model-based Planning Agents](http://arxiv.org/abs/2402.13419v1)
29. [From Coarse to Fine: Self-Adaptive Hierarchical Planning for LLM Agents](http://arxiv.org/abs/2604.23194v1)
30. [Prioritize Team Actions: Multi-Agent Temporal Logic Task Planning with Ordering Constraints](http://arxiv.org/abs/2403.17704v3)

### F6_2_openalex

- 查询：`which agents matter planning autonomous driving`
- 日期：2026-11-08T13:10:24+08:00
- 端点：https://api.openalex.org/works?search=which+agents+matter+planning+autonomous+driving&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：87897；返回：30。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Planning-oriented Autonomous Driving](https://doi.org/10.1109/cvpr52729.2023.01712)
2. [Monocular Plan View Networks for Autonomous Driving](https://doi.org/10.1109/iros40897.2019.8967897)
3. [Autonomous Driving](https://doi.org/10.1007/978-3-662-48847-8)
4. [Deep Reinforcement Learning for Autonomous Driving: A Survey](https://doi.org/10.1109/tits.2021.3054625)
5. [SMARTS: Scalable Multi-Agent Reinforcement Learning Training School for Autonomous Driving](https://doi.org/10.48550/arxiv.2010.09776)
6. [Exploring the Limitations of Behavior Cloning for Autonomous Driving](https://doi.org/10.1109/iccv.2019.00942)
7. [Agent Architecture for Adaptive Behaviors in Autonomous Driving](https://doi.org/10.1109/access.2020.3007018)
8. [3D Object Detection for Autonomous Driving: A Survey](https://doi.org/10.1016/j.patcog.2022.108796)
9. [Risk Assessment and Planning with Bidirectional Reachability for Autonomous Driving](https://doi.org/10.1109/icra40945.2020.9197491)
10. [Autonomous Vehicles and Autonomous Driving in Freight Transport](https://doi.org/10.1007/978-3-662-48847-8_18)
11. [Multi-Modal Fusion Transformer for End-to-End Autonomous Driving](https://doi.org/10.1109/cvpr46437.2021.00700)
12. [Milestones in Autonomous Driving and Intelligent Vehicles: Survey of Surveys](https://doi.org/10.1109/tiv.2022.3223131)
13. [Reasoning Multi-Agent Behavioral Topology for Interactive Autonomous Driving](https://doi.org/10.52202/079017-2941)
14. [What Truly Matters in Trajectory Prediction for Autonomous Driving?](https://doi.org/10.52202/075280-3123)
15. [End-to-End Autonomous Driving: Challenges and Frontiers](https://doi.org/10.1109/tpami.2024.3435937)
16. [TransFuser: Imitation With Transformer-Based Sensor Fusion for Autonomous Driving](https://doi.org/10.1109/tpami.2022.3200245)
17. [A Fast Integrated Planning and Control Framework for Autonomous Driving via Imitation Learning](https://doi.org/10.1115/dscc2018-9249)
18. [Perfect Prediction or Plenty of Proposals? What Matters Most in Planning for Autonomous Driving](https://doi.org/10.1109/icra57385.2026.11697367)
19. [DriveVLM: The Convergence of Autonomous Driving and Large Vision-Language Models](https://doi.org/10.48550/arxiv.2402.12289)
20. [Failure Prediction for Autonomous Driving](https://doi.org/10.1109/ivs.2018.8500495)
21. [Perception, Planning, Control, and Coordination for Autonomous Vehicles](https://doi.org/10.3390/machines5010006)
22. [Explainable AI for Safe and Trustworthy Autonomous Driving: A Systematic Review](https://doi.org/10.1109/tits.2024.3474469)
23. [Autonomous Driving: Mapping and Behavior Planning for Crosswalks](https://openalex.org/W2993297167)
24. [ROAD: The Road Event Awareness Dataset for Autonomous Driving](https://doi.org/10.1109/tpami.2022.3150906)
25. [Deep Learning for Safe Autonomous Driving: Current Challenges and Future Directions](https://doi.org/10.1109/tits.2020.3032227)
26. [Multi-Agent Deep Reinforcement Learning for autonomous driving](https://doi.org/10.34626/eqdc-m292)
27. [A Prediction and Planning Framework for Scalable Autonomous Driving in Urban Areas](https://doi.org/10.7302/4737)
28. [A review of path planning algorithms in automobile autonomous driving](https://doi.org/10.54254/2755-2721/79/20241661)
29. [Explainability of Deep Vision-Based Autonomous Driving Systems: Review and Challenges](https://doi.org/10.1007/s11263-022-01657-x)
30. [Model-free Deep Reinforcement Learning for Urban Autonomous Driving](https://doi.org/10.1109/itsc.2019.8917306)

### F6_3_arxiv

- 查询：`all:"autonomous driving" AND all:selection AND (all:risk OR all:criticality) AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:44+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22autonomous+driving%22+AND+all%3Aselection+AND+%28all%3Arisk+OR+all%3Acriticality%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：274；返回：30。
- 已进入A清单的命中：#22 [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](http://arxiv.org/abs/2410.07191v2)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Selective Communication for Cooperative Perception in End-to-End Autonomous Driving](http://arxiv.org/abs/2305.17181v1)
2. [DriveE2E: Closed-Loop Benchmark for End-to-End Autonomous Driving through Real-to-Simulation](http://arxiv.org/abs/2509.23922v1)
3. [Do Not Forget the Obvious - RISC: A Risk-Informed Slice-Coverage Protocol for Safe Autonomous Driving](http://arxiv.org/abs/2608.12051v1)
4. [RiskWorld: Object-Centric Latent World Modeling for Autonomous Driving Risk Identification](http://arxiv.org/abs/2608.21414v1)
5. [Industry Practices for Challenging Autonomous Driving Systems with Critical Scenarios](http://arxiv.org/abs/2305.14146v1)
6. [READ: Learning Risk-Informed Fields for End-to-End Autonomous Driving](http://arxiv.org/abs/2609.12371v1)
7. [Driving on Registers, Reasoning on Risk: Risk-Aware Occupancy for Register-Based End-to-End Autonomous Driving](http://arxiv.org/abs/2609.21486v1)
8. [Reinforcement Learning for Joint V2I Network Selection and Autonomous Driving Policies](http://arxiv.org/abs/2208.02249v1)
9. [LaVida Drive: Vision-Text Interaction VLM for Autonomous Driving with Token Selection, Recovery and Enhancement](http://arxiv.org/abs/2411.12980v3)
10. [Risk-Aware World Model Predictive Control for Generalizable End-to-End Autonomous Driving](http://arxiv.org/abs/2602.23259v1)
11. [From Failures to Fixes: LLM-Driven Scenario Repair for Self-Evolving Autonomous Driving](http://arxiv.org/abs/2505.22067v1)
12. [H-MBA: Hierarchical MamBa Adaptation for Multi-Modal Video Understanding in Autonomous Driving](http://arxiv.org/abs/2501.04302v1)
13. [SARS: A Resource Selection Algorithm for Autonomous Driving Tasks in Heterogeneous Mobile Edge Computing](http://arxiv.org/abs/2411.15989v1)
14. [Deep Reinforcement Learning for Autonomous Driving](http://arxiv.org/abs/1811.11329v3)
15. [Coverage-Guided Road Selection and Prioritization for Efficient Testing in Autonomous Driving Systems](http://arxiv.org/abs/2601.08609v1)
16. [RCG: Safety-Critical Scenario Generation for Robust Autonomous Driving via Real-World Crash Grounding](http://arxiv.org/abs/2507.10749v1)
17. [Towards Corner Case Detection for Autonomous Driving](http://arxiv.org/abs/1902.09184v2)
18. [Commonsense Visual Sensemaking for Autonomous Driving: On Generalised Neurosymbolic Online Abduction Integrating Vision and Semantics](http://arxiv.org/abs/2012.14359v1)
19. [SimADFuzz: Simulation-Feedback Fuzz Testing for Autonomous Driving Systems](http://arxiv.org/abs/2412.13802v1)
20. [Security of Deep Reinforcement Learning for Autonomous Driving: A Survey](http://arxiv.org/abs/2212.06123v4)
21. [CODA: A Real-World Road Corner Case Dataset for Object Detection in Autonomous Driving](http://arxiv.org/abs/2203.07724v3)
22. [Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](http://arxiv.org/abs/2410.07191v2)
23. [ICSFuzz: Collision Detector Bug Discovery in Autonomous Driving Simulators](http://arxiv.org/abs/2408.05694v1)
24. [MARS: An Instance-aware, Modular and Realistic Simulator for Autonomous Driving](http://arxiv.org/abs/2307.15058v1)
25. [Explaining Autonomous Driving Actions with Visual Question Answering](http://arxiv.org/abs/2307.10408v1)
26. [FuncPoison: Poisoning Function Library to Hijack Multi-agent Autonomous Driving Systems](http://arxiv.org/abs/2509.24408v2)
27. [Edge-Cloud Collaborative Motion Planning for Autonomous Driving with Large Language Models](http://arxiv.org/abs/2408.09972v1)
28. [MomADv2: Reliable Temporal Memory for End-to-End Autonomous Driving](http://arxiv.org/abs/2608.23405v2)
29. [DyRoNet: Dynamic Routing and Low-Rank Adapters for Autonomous Driving Streaming Perception](http://arxiv.org/abs/2403.05050v4)
30. [Learning Based MPC for Autonomous Driving Using a Low Dimensional Residual Model](http://arxiv.org/abs/2412.03874v1)

### F6_3_openalex

- 查询：`risk aware agent selection autonomous driving prediction`
- 日期：2026-11-08T13:10:28+08:00
- 端点：https://api.openalex.org/works?search=risk+aware+agent+selection+autonomous+driving+prediction&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：30660；返回：30。
- 已进入A清单的命中：#2 [KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/cvprf71909.2026.00099)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Uncertainty-aware Short-term Motion Prediction of Traffic Actors for Autonomous Driving](https://doi.org/10.1109/wacv45572.2020.9093332)
2. [KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/cvprf71909.2026.00099)
3. [Interaction-Aware Motion Prediction for Autonomous Driving: A Multiple Model Kalman Filtering Scheme](https://doi.org/10.1109/lra.2020.3032079)
4. [BAT: Behavior-Aware Human-Like Trajectory Prediction for Autonomous Driving](https://doi.org/10.1609/aaai.v38i9.28900)
5. [A Review of Tracking and Trajectory Prediction Methods for Autonomous Driving](https://doi.org/10.3390/math9060660)
6. [MARC: Multipolicy and Risk-Aware Contingency Planning for Autonomous Driving](https://doi.org/10.1109/lra.2023.3310431)
7. [ROAD: The Road Event Awareness Dataset for Autonomous Driving](https://doi.org/10.1109/tpami.2022.3150906)
8. [Vehicle-to-Everything Cooperative Perception for Autonomous Driving](https://doi.org/10.1109/jproc.2025.3600903)
9. [Interruption-Aware Cooperative Perception for V2X Communication-Aided Autonomous Driving](https://doi.org/10.1109/tiv.2024.3371974)
10. [Autonomous Driving](https://doi.org/10.1007/978-3-662-48847-8)
11. [Uncertainty-Aware Prediction and Application in Planning for Autonomous Driving: Definitions, Methods, and Comparison](https://doi.org/10.48550/arxiv.2403.02297)
12. [Trajectory prediction for autonomous driving: Progress, limitations, and future directions](https://doi.org/10.1016/j.inffus.2025.103588)
13. [Multi-Agent Reinforcement Learning for Autonomous Driving: A Survey](https://doi.org/10.48550/arxiv.2408.09675)
14. [Multi-Modal Attention Networks for Driving Style-Aware Trajectory Prediction in Autonomous Driving](https://doi.org/10.32604/cmc.2025.066423)
15. [Attention and Risk-Aware Decision Framework for Safe Autonomous Driving](https://doi.org/10.48550/arxiv.2509.07412)
16. [Interaction-aware Model Predictive Control for Autonomous Driving](https://doi.org/10.23919/ecc57647.2023.10178332)
17. [Motion Planning for Autonomous Driving: The State of the Art and Future Perspectives](https://doi.org/10.1109/tiv.2023.3274536)
18. [Agent Architecture for Adaptive Behaviors in Autonomous Driving](https://doi.org/10.1109/access.2020.3007018)
19. [Integrated perception and prediction for autonomous driving: A survey and perspectives](https://doi.org/10.1016/j.atres.2026.08.004)
20. [Alpamayo-R1: Bridging Reasoning and Action Prediction for Generalizable Autonomous Driving in the Long Tail](https://doi.org/10.48550/arxiv.2511.00088)
21. [CAR-VLA: Complexity-Aware and Risk-Adaptive Reasoning for Autonomous Driving](https://doi.org/10.48550/arxiv.2609.34387)
22. [CASTNet: A Context-Aware, Spatio-Temporal Dynamic Motion Prediction Ensemble for Autonomous Driving](https://doi.org/10.1145/3648622)
23. [A Survey of Autonomous Driving: Common Practices and Emerging Technologies](https://doi.org/10.1109/access.2020.2983149)
24. [Generic Tracking and Probabilistic Prediction Framework and Its Application in Autonomous Driving](https://doi.org/10.1109/tits.2019.2930310)
25. [Atten-LTC-Enhanced MoE Model for Agent Trajectory Prediction in Autonomous Driving](https://doi.org/10.3390/s26020479)
26. [STRAP: Spatial-Temporal Risk-Attentive Vehicle Trajectory Prediction for Autonomous Driving](https://doi.org/10.1109/itsc60802.2025.11423718)
27. [Driving on Registers, Reasoning on Risk: Risk-Aware Occupancy for Register-Based End-to-End Autonomous Driving](https://doi.org/10.48550/arxiv.2609.21486)
28. [Autonomous Driving Ethics: from Trolley Problem to Ethics of Risk](https://doi.org/10.1007/s13347-021-00449-4)
29. [SWIFT: A Small-World Interaction Framework for Flow-Aware Trajectory Prediction in Autonomous Driving](https://doi.org/10.1109/tpami.2026.3709672)
30. [A Survey of World Models for Autonomous Driving](https://doi.org/10.48550/arxiv.2501.11260)

### F6_4_arxiv

- 查询：`all:planning AND all:"critical agents" AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:48+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3Aplanning+AND+all%3A%22critical+agents%22+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：27；返回：27。
- 已进入A清单的命中：#19 [SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection](http://arxiv.org/abs/2605.14110v1)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Profile-Aware Trustworthy Recipe Generation with Planner-Critic Agentic Remediation](http://arxiv.org/abs/2610.02969v1)
2. [Hi-Drive: Hierarchical POMDP Planning for Safe Autonomous Driving in Diverse Urban Environments](http://arxiv.org/abs/2409.18411v2)
3. [What's Hidden Matters: Identifying Planning-Critical Occluded Agents using Vision-Language Models](http://arxiv.org/abs/2607.00283v1)
4. [PathWise: Planning through World Model for Automated Heuristic Design via Self-Evolving LLMs](http://arxiv.org/abs/2601.20539v3)
5. [PlanFlip: Attacking Multi-Agent LLM Systems via Planning-Phase Prompt Injection](http://arxiv.org/abs/2607.16199v1)
6. [What Is Your Agent's GPA? A Framework for Evaluating Agent Goal-Plan-Action Alignment](http://arxiv.org/abs/2510.08847v2)
7. [BeyondSight: Object Permanence for End-to-End Autonomous Driving](http://arxiv.org/abs/2607.09138v1)
8. [Improving Retrieval-Augmented Generation without Taxonomy-based Error Categorization](http://arxiv.org/abs/2605.18772v1)
9. [DepsRAG: Towards Agentic Reasoning and Planning for Software Dependency Management](http://arxiv.org/abs/2405.20455v5)
10. [SGDrive: Scene-to-Goal Hierarchical World Cognition for Autonomous Driving](http://arxiv.org/abs/2601.05640v2)
11. [Emergence of Spatial Representation in an Actor-Critic Agent with Hippocampus-Inspired Sequence Generator](http://arxiv.org/abs/2510.09951v3)
12. [Integrating LMM Planners and 3D Skill Policies for Generalizable Manipulation](http://arxiv.org/abs/2501.18733v1)
13. [FantasyHSI: Video-Generation-Centric 4D Human Synthesis In Any Scene through A Graph-based Multi-Agent Framework](http://arxiv.org/abs/2509.01232v1)
14. [S1-NexusAgent: a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](http://arxiv.org/abs/2602.01550v2)
15. [PhySGA: A Physics-Space Grounded Agentic Framework for Generalizable and Interactive 3D Composition](http://arxiv.org/abs/2610.20560v1)
16. [Auto-Director: Leveraging Multi-Agent Collaboration for Autonomous Video Editing](http://arxiv.org/abs/2610.28346v2)
17. [Better Call CineCrew: Consistent Ultra-Long Narrative-to-Film Generation](http://arxiv.org/abs/2609.07720v1)
18. [AutoAdapt: An Automated Domain Adaptation Framework for LLMs](http://arxiv.org/abs/2603.08181v1)
19. [SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection](http://arxiv.org/abs/2605.14110v1)
20. [EmoAgent: A Multi-Agent Framework for Diverse Affective Image Manipulation](http://arxiv.org/abs/2503.11290v3)
21. [Sequence Aware SAC Control for Engine Fuel Consumption Optimization in Electrified Powertrain](http://arxiv.org/abs/2508.04874v1)
22. [CogenPVG: Cognitive-Enhanced Reflective Multi-Agent Framework for Persuasive Video Generation](http://arxiv.org/abs/2609.25821v1)
23. [A Survey on the Optimization of Large Language Model-based Agents](http://arxiv.org/abs/2503.12434v2)
24. [Agentic Mixed-Source Multi-Modal Misinformation Detection with Adaptive Test-Time Scaling](http://arxiv.org/abs/2603.02519v1)
25. [Describe-Then-Act: Proactive Agent Steering via Distilled Language-Action World Models](http://arxiv.org/abs/2603.23149v2)
26. [Socratic agents for autonomous scientific discovery in high-dimensional physical systems](http://arxiv.org/abs/2606.26722v1)
27. [InterleaveThinker: Reinforcing Agentic Interleaved Generation](http://arxiv.org/abs/2606.13679v2)

### F6_4_openalex

- 查询：`planning critical agents identification prediction importance`
- 日期：2026-11-08T13:10:31+08:00
- 端点：https://api.openalex.org/works?search=planning+critical+agents+identification+prediction+importance&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：185283；返回：30。
- 已进入A清单的命中：#29 [Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction](https://doi.org/10.1109/icra46639.2022.9811718)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Adaptive Planning and Prediction in Agent-Supported Distributed Collaboration.](https://doi.org/10.12794/metadc4702)
2. [Use of models in identification and prediction of physiology in critically ill surgical patients](https://doi.org/10.1002/bjs.7798)
3. [Data based identification and prediction of nonlinear and complex dynamical systems](https://doi.org/10.1016/j.physrep.2016.06.004)
4. [The Importance of Credit for Macroeconomic Activity: Identification through Heterogeneity](https://doi.org/10.1007/978-1-349-26732-3_5)
5. [ATLAS: Agent Tuning via Learning Critical Steps](https://doi.org/10.18653/v1/2025.findings-acl.1299)
6. [FutureX: An Advanced Live Benchmark for LLM Agents in Future Prediction](https://doi.org/10.48550/arxiv.2508.11987)
7. [Agent Planning Benchmark: A Diagnostic Framework for Planning Capabilities in LLM Agents](https://doi.org/10.18653/2026.findings-emnlp.1041)
8. [The practice and rhetoric of prediction – the case in agent-based modelling](https://doi.org/10.1080/13645579.2022.2137921)
9. [UP-VLA: A Unified Understanding and Prediction Model for Embodied Agent](https://doi.org/10.48550/arxiv.2501.18867)
10. [LaPred: Lane-Aware Prediction of Multi-Modal Future Trajectories of Dynamic Agents](https://doi.org/10.1109/cvpr46437.2021.01440)
11. [Multi-Agent Systems for Transportation Planning and Coordination](https://openalex.org/W2168305115)
12. [Identification of critical components of wind turbines using FTA over the time](https://doi.org/10.1016/j.renene.2015.09.038)
13. [Neural system prediction and identification challenge](https://doi.org/10.3389/fninf.2013.00043)
14. [What's Hidden Matters: Identifying Planning-Critical Occluded Agents using Vision-Language Models](https://doi.org/10.48550/arxiv.2607.00283)
15. [Contaminant Source Identification in Aquifers: A Critical View](https://doi.org/10.1007/s11004-021-09976-4)
16. [Risk Identification, Assessments, and Prediction for Mega Construction Projects: A Risk Prediction Paradigm Based on Cross Analytical-Machine Learning Model](https://doi.org/10.3390/buildings11040172)
17. [Agent-as-a-Judge: Evaluate Agents with Agents](https://doi.org/10.48550/arxiv.2410.10934)
18. [The identification and validation of change agent competencies](https://openalex.org/W2625583162)
19. [Using Machine Learning for Agent Specifications in Agent-Based Models and Simulations: A Critical Review and Guidelines](https://doi.org/10.18564/jasss.5016)
20. [The Cerebellum: Adaptive Prediction for Movement and Cognition](https://doi.org/10.1016/j.tics.2017.02.005)
21. [Farmer Behaviour as Reasoned Action: A Critical Review of Research with the Theory of Planned Behaviour](https://doi.org/10.1111/1477-9552.12408)
22. [Planning with roots and wings : Critical and constructive reflections on social learning in planning](https://doi.org/10.18174/540630)
23. [Multi-Agent Inverted Transformer for Flight Trajectory Prediction](https://doi.org/10.1109/tits.2026.3689290)
24. [An Exploration of Agentic Information Fusion for Test Maintenance Prediction](https://doi.org/10.48550/arxiv.2607.04786)
25. [Visual attention prediction improves performance of autonomous drone racing agents](https://doi.org/10.1371/journal.pone.0264471)
26. [It Is Not the Journey But the Destination: Endpoint Conditioned Trajectory Prediction](https://doi.org/10.1007/978-3-030-58536-5_45)
27. [Human motion trajectory prediction: a survey](https://doi.org/10.1177/0278364920917446)
28. [Agnostic System Identification for Monte Carlo Planning](https://doi.org/10.1609/aaai.v29i1.9616)
29. [Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction](https://doi.org/10.1109/icra46639.2022.9811718)
30. [UItron: Foundational GUI Agent with Advanced Perception and Planning](https://doi.org/10.48550/arxiv.2508.21767)

### F7_1_arxiv

- 查询：`all:oracle AND (all:"feature selection" OR all:"subset selection") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:51+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3Aoracle+AND+%28all%3A%22feature+selection%22+OR+all%3A%22subset+selection%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：50；返回：30。
- 已进入A清单的命中：#5 [Learning to Maximize Mutual Information for Dynamic Feature Selection](http://arxiv.org/abs/2301.00557v2)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Doubly Robust Feature Selection with Mean and Variance Outlier Detection and Oracle Properties](http://arxiv.org/abs/2106.11941v1)
2. [Minimax and Communication-Efficient Distributed Best Subset Selection with Oracle Property](http://arxiv.org/abs/2408.17276v1)
3. [LASSO, Iterative Feature Selection and the Correlation Selector: Oracle Inequalities and Numerical Performances](http://arxiv.org/abs/0710.4466v4)
4. [Efficient Sparse Group Feature Selection via Nonconvex Optimization](http://arxiv.org/abs/1205.5075v2)
5. [Learning to Maximize Mutual Information for Dynamic Feature Selection](http://arxiv.org/abs/2301.00557v2)
6. [A Consistent and Scalable Algorithm for Best Subset Selection in Single Index Models](http://arxiv.org/abs/2309.06230v2)
7. [Best Subset Selection: Statistical Computing Meets Quantum Computing](http://arxiv.org/abs/2107.08359v1)
8. [A General Framework of Nonparametric Feature Selection in High-Dimensional Data](http://arxiv.org/abs/2103.16438v1)
9. [Ranking Perspective for Tree-based Methods with Applications to Symbolic Feature Selection](http://arxiv.org/abs/2410.02623v1)
10. [Bidder Subset Selection Problem in Auction Design](http://arxiv.org/abs/2211.10969v1)
11. [FAStEN: An Efficient Adaptive Method for Feature Selection and Estimation in High-Dimensional Functional Regressions](http://arxiv.org/abs/2303.14801v3)
12. [Simultaneous Feature Selection and Outlier Detection with Optimality Guarantees](http://arxiv.org/abs/2007.06114v1)
13. [META-DES.Oracle: Meta-learning and feature selection for ensemble selection](http://arxiv.org/abs/1811.00217v1)
14. [New Computational and Statistical Aspects of Regularized Regression with Application to Rare Feature Selection and Aggregation](http://arxiv.org/abs/1904.05338v1)
15. [Simultaneous Best Subset Selection and Dimension Reduction via Primal-Dual Iterations](http://arxiv.org/abs/2211.15889v2)
16. [Objective-Driven Ensembles: Bridging the Gap Between Interpretable Sparsity and Algorithmic Prediction](http://arxiv.org/abs/1812.05678v7)
17. [A Memoization Framework for Scaling Submodular Optimization to Large Scale Problems](http://arxiv.org/abs/1902.10176v1)
18. [Individualized Multi-directional Variable Selection](http://arxiv.org/abs/1709.05062v2)
19. [Learning Set Functions with Implicit Differentiation](http://arxiv.org/abs/2412.11239v2)
20. [Selective Factor Extraction in High Dimensions](http://arxiv.org/abs/1403.6212v4)
21. [Fractional Ridge Regression](http://arxiv.org/abs/2505.23925v3)
22. [A Support Detection and Root Finding Approach for Learning High-dimensional Generalized Linear Models](http://arxiv.org/abs/2001.05819v1)
23. [Scaling Submodular Optimization Approaches for Control Applications in Networked Systems](http://arxiv.org/abs/1810.02837v1)
24. [Thompson Sampling for the MNL-Bandit](http://arxiv.org/abs/1706.00977v7)
25. [TwinPoSI: Statistical Twins for Powerful Post-Selection Inference on Population-Based Regression Coefficients](http://arxiv.org/abs/2610.39274v1)
26. [Detecting Sparse Mixtures: Rate of Decay of Error Probability](http://arxiv.org/abs/1509.07566v2)
27. [Shapley Features for Robust Signal Prediction in Tactile Internet](http://arxiv.org/abs/2509.21032v2)
28. [Inference for possibly high-dimensional inhomogeneous Gibbs point processes](http://arxiv.org/abs/2003.09830v2)
29. [Binacox: automatic cut-point detection in high-dimensional Cox model with applications in genetics](http://arxiv.org/abs/1807.09813v4)
30. [High-dimensional prediction for count response via sparse exponential weights](http://arxiv.org/abs/2410.15381v1)

### F7_1_openalex

- 查询：`oracle gap learned feature subset selection`
- 日期：2026-11-08T13:10:34+08:00
- 端点：https://api.openalex.org/works?search=oracle+gap+learned+feature+subset+selection&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：10804；返回：30。
- 已进入A清单的命中：#9 [Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration](https://doi.org/10.48550/arxiv.2607.17531)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Extended Comparisons of Best Subset Selection, Forward Stepwise Selection, and the Lasso](https://doi.org/10.48550/arxiv.1707.08692)
2. [Automated Oracle Data Selection Support](https://doi.org/10.1109/tse.2015.2436920)
3. [A Feature Selection Method for Multivariate Performance Measures](https://doi.org/10.1109/tpami.2012.266)
4. [Learning Neural Set Functions Under the Optimal Subset Oracle](https://doi.org/10.52202/068431-2538)
5. [Multi-model subset selection](https://doi.org/10.1016/j.csda.2024.108073)
6. [The Anatomy of the CTC Oracle Gap: Acoustic Exhaustion and Linguistic Recovery](https://doi.org/10.48550/arxiv.2606.23306)
7. [Advancing Optimal Subset Oracle via Learning Relaxation of Neural Set Functions](https://doi.org/10.48550/arxiv.2607.11555)
8. [Closed-Loop Generative Selection: Convergence, Memory, and Noisy Oracles](https://doi.org/10.48550/arxiv.2607.22211)
9. [Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration](https://doi.org/10.48550/arxiv.2607.17531)
10. [LoRA as Oracle](https://doi.org/10.48550/arxiv.2601.11207)
11. [Online Feature Selection with Group Structure Analysis](https://doi.org/10.1109/tkde.2015.2441716)
12. [Mathematical Theories of Interaction with Oracles](https://doi.org/10.1184/r1/6720509)
13. [Variable Selection for Feature-Based Newsvendor](https://doi.org/10.48550/arxiv.2609.01544)
14. [Towards Oracle Knowledge Distillation with Neural Architecture Search](https://doi.org/10.1609/aaai.v34i04.5866)
15. [Rules Before Oracles: Auditable, User-Configurable Argument Selection for Deliberative Polling](https://doi.org/10.48550/arxiv.2608.23979)
16. [Hypernetworks for Dynamic Feature Selection](https://doi.org/10.48550/arxiv.2605.12278)
17. [Autofocused oracles for model-based design](https://doi.org/10.48550/arxiv.2006.08052)
18. [Less is More: Feature Selection for Adversarial Robustness with Compressive Counter-Adversarial Attacks](https://doi.org/10.48550/arxiv.2106.10252)
19. [Massively-Parallel Feature Selection for Big Data](https://doi.org/10.48550/arxiv.1708.07178)
20. [Oracle Based Active Set Algorithm for Scalable Elastic Net Subspace Clustering](https://doi.org/10.1109/cvpr.2016.426)
21. [Comparative Study on Oracle, Neo4J, Cassandra, Redis, and MongoDB](https://doi.org/10.5530/irc.1.2.13)
22. [Boosting decision stumps for dynamic feature selection on data streams](https://doi.org/10.1016/j.is.2019.02.003)
23. [Structured Variable Selection with Sparsity-Inducing Norms](https://doi.org/10.48550/arxiv.0904.3523)
24. [A Moonshot for AI Oracles in the Sciences](https://doi.org/10.48550/arxiv.2406.17836)
25. [Prism-OBI: a novel framework for oracle bone inscription recognition via visual perception and feature decoupling](https://doi.org/10.1038/s40494-026-02493-9)
26. [A Review on Oracle Issues in Machine Learning](https://doi.org/10.48550/arxiv.2105.01407)
27. [Before Ethereum. The Origin and Evolution of Blockchain Oracles](https://doi.org/10.1109/access.2023.3279106)
28. [Feature Selection and Decoder Design for Closed-loop Neural Interface Learning](https://openalex.org/W7155455127)
29. [Model-Agnostic Dynamic Feature Selection with Uncertainty Quantification](https://doi.org/10.48550/arxiv.2508.02566)
30. [Best Subset, Forward Stepwise or Lasso? Analysis and Recommendations Based on Extensive Comparisons](https://doi.org/10.1214/19-sts733)

### F7_2_arxiv

- 查询：`all:oracle AND (all:"trajectory prediction" OR all:"motion forecasting") AND (all:selection OR all:selector) AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:10:57+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3Aoracle+AND+%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3Aselection+OR+all%3Aselector%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：4；返回：4。
- 已进入A清单的命中：#1 [Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](http://arxiv.org/abs/2511.00126v1)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](http://arxiv.org/abs/2511.00126v1)
2. [Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles](http://arxiv.org/abs/2609.04364v1)
3. [Driving on Registers, Reasoning on Risk: Risk-Aware Occupancy for Register-Based End-to-End Autonomous Driving](http://arxiv.org/abs/2609.21486v1)
4. [DocScope: Benchmarking Verifiable Reasoning for Trustworthy Long-Document Understanding](http://arxiv.org/abs/2605.08888v2)

### F7_2_openalex

- 查询：`oracle upper bound deployable selector trajectory prediction`
- 日期：2026-11-08T13:10:37+08:00
- 端点：https://api.openalex.org/works?search=oracle+upper+bound+deployable+selector+trajectory+prediction&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：465；返回：30。
- 已进入A清单的命中：#2 [Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](https://doi.org/10.48550/arxiv.2511.00126)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [When Offline Selectors Cannot Beat the Best Single Model: A Diagnostic Study on edX Dropout Prediction](https://doi.org/10.48550/arxiv.2606.04161)
2. [Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](https://doi.org/10.48550/arxiv.2511.00126)
3. [PULNS: Positive-Unlabeled Learning with Effective Negative Sample Selector](https://doi.org/10.1609/aaai.v35i10.17064)
4. [Uncertainty-Driven Reliability: Selective Prediction and Trustworthy Deployment in Modern Machine Learning](https://doi.org/10.48550/arxiv.2508.07556)
5. [Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles](https://doi.org/10.48550/arxiv.2609.04364)
6. [Autoregressive Learning in Joint KL: Sharp Oracle Bounds and Lower Bounds](https://doi.org/10.48550/arxiv.2605.12316)
7. [Oracle bone inscriptions information processing: a comprehensive survey](https://doi.org/10.1038/s40494-026-02511-w)
8. [Exploring and Learning in Sparse Linear MDPs without Computationally Intractable Oracles](https://doi.org/10.1145/3618260.3649710)
9. [Proximal policy learning with latent confounding and limited overlap: identification and oracle-calibrated regret bounds](https://doi.org/10.3934/math.20261212)
10. [Reference-Tail Trust: Certified Probability Floors for Learned Updates Inside a Deployed Network](https://doi.org/10.2139/ssrn.7576335)
11. [ARBITER: Reasoning Trajectory Basins and Majority Vote Failures in Test-Time Sampling](https://doi.org/10.48550/arxiv.2605.26172)
12. [Correctness-Trace Replay of Commercial LLMs on CROP: Paired Performance, Shortcut Risk, and Oracle Referral Bounds](https://doi.org/10.61424/xbzn8d61)
13. [RECTOR: Priority-Aware Rule-Based Reranking for Compliance-Aware Autonomous Driving Trajectory Selection](https://doi.org/10.48550/arxiv.2605.25095)
14. [Evaluating Trajectory Features for Routing Final-Layer Attention](https://doi.org/10.48550/arxiv.2610.09272)
15. [BranchDrive: A Branch-Structured Dataset for Action-Conditioned Driving Prediction](https://doi.org/10.48550/arxiv.2609.27275)
16. [Learning Deployable Causal Action Geometry under Temporal Non-Stationarity](https://doi.org/10.48550/arxiv.2610.16644)
17. [When Do Surrogate Updates Improve Decisions? A Local Theory of Trajectory-Wise Transfer](https://doi.org/10.48550/arxiv.2608.01130)
18. [KVFormer: token importance prediction via attention accumulation](https://doi.org/10.17760/d20859599)
19. [Machine Learning for Scheduling Decision Systems: A Critical Review of Architecture, Assurance, and Deployment](https://doi.org/10.48550/arxiv.2512.22642)
20. [Wrong but Useful: Trajectory Value Beyond Answer Correctness in Multi-Agent Messages](https://doi.org/10.48550/arxiv.2608.14375)
21. [AdaSwitch: An Adaptive Switching Meta-Algorithm for Learning-Augmented Bounded-Influence Problems](https://doi.org/10.2139/ssrn.5432797)
22. [Mind the Privileged-to-Camera Gap: Actor-Centric Sidecar Supervision for Camera-First Open-Loop Waypoint Prediction](https://doi.org/10.1109/icmla69890.2026.00175)
23. [TRACE: Trajectory-robust Admission with Evidence Ordering for Efficient GUI Agents](https://doi.org/10.48550/arxiv.2609.10297)
24. [Decoding Self-Knowledge from Latent Reasoning Models for Selective Prediction and Adaptive Routing](https://doi.org/10.18653/2026.findings-emnlp.1187)
25. [Checking Leakage Witnesses versus Certifying Bounded Non-Leakage](https://doi.org/10.48550/arxiv.2609.32134)
26. [Software quality and reliability prediction using Dempster -Shafer theory](https://doi.org/10.33915/etd.2112)
27. [Compact Visuotactile World Models for Lifting: Prediction, Reward Alignment, and Force Constraints](https://doi.org/10.48550/arxiv.2609.09597)
28. [Software World Models: From Consequence Prediction to Decision Value](https://doi.org/10.48550/arxiv.2610.04940)
29. [Beyond Visual Quality: A Study of Test-Time Planning with World Action Models](https://doi.org/10.48550/arxiv.2609.24745)
30. [Correct but Unselectable: The Hidden Interface Tax in Multi-Candidate Reasoning](https://doi.org/10.48550/arxiv.2610.32235)

### F7_3_arxiv

- 查询：`(all:"realizable gain" OR all:"oracle gap") AND all:selection AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:11:01+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22realizable+gain%22+OR+all%3A%22oracle+gap%22%29+AND+all%3Aselection+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：24；返回：24。
- 已进入A清单的命中：#1 [Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration](http://arxiv.org/abs/2607.17531v1)；#6 [Opportunity Is Not Realizability: Selection-Valid Diagnostics for Multi-LLM Routing](http://arxiv.org/abs/2608.08265v1)；#8 [Picking the Right Image to Classify: Reliable-Input Selection in Teledermatology](http://arxiv.org/abs/2608.16198v1)；#13 [When Learned Context Planning Fails to Beat Strong Retrieval: A Controlled Study of Planning, Routing, and Reranking for Long-Context QA](http://arxiv.org/abs/2609.26976v1)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration](http://arxiv.org/abs/2607.17531v1)
2. [Oracle Gaps in Reliability Coverage: Sampling Noise or Policy Specialization?](http://arxiv.org/abs/2609.32996v1)
3. [The Anatomy of the CTC Oracle Gap: Acoustic Exhaustion and Linguistic Recovery](http://arxiv.org/abs/2606.23306v1)
4. [Differential Evolution-Based End-Fire Realized Gain Optimization of Active and Parasitic Arrays](http://arxiv.org/abs/2410.16014v2)
5. [Rethinking Neural Decompilation: Candidate Selection as the Hidden Bottleneck](http://arxiv.org/abs/2611.02788v1)
6. [Opportunity Is Not Realizability: Selection-Valid Diagnostics for Multi-LLM Routing](http://arxiv.org/abs/2608.08265v1)
7. [Select-then-Solve: Paradigm Routing as Inference-Time Optimization for LLM Agents](http://arxiv.org/abs/2604.06753v1)
8. [Picking the Right Image to Classify: Reliable-Input Selection in Teledermatology](http://arxiv.org/abs/2608.16198v1)
9. [Probe Generalization as Subspace Selection for OOD Deception Detection](http://arxiv.org/abs/2609.02893v1)
10. [Wavering Oracles: Selective Updating and Correlated Failures in LLMs and Their Implications for Scientific Workflows](http://arxiv.org/abs/2609.11428v1)
11. [Looking Is Not Picking: An Attention-Segment Account of Tool-Selection Failures in LLM Agents](http://arxiv.org/abs/2606.16364v2)
12. [Inference-Time Amplification of Weak Reasoning Models](http://arxiv.org/abs/2605.14163v2)
13. [When Learned Context Planning Fails to Beat Strong Retrieval: A Controlled Study of Planning, Routing, and Reranking for Long-Context QA](http://arxiv.org/abs/2609.26976v1)
14. [Beyond Static Policies: Dynamic Selection Among Modern Microarchitectural Policies](http://arxiv.org/abs/2608.01038v1)
15. [TrustMargin: Training-Free Arbitration between Parametric Memory and Retrieved Evidence in Large Language Models](http://arxiv.org/abs/2606.08397v1)
16. [Beyond Recognition: Compact Multi-Domain Arabic Manuscript HTR with Candidate-Selection Analysis and Evidence-Preserving Review](http://arxiv.org/abs/2608.19385v1)
17. [When Strong Reasoners Join the Pool: Small Union Premiums and Costly Runaway Generations in LLM Routing](http://arxiv.org/abs/2611.04098v1)
18. [Return or Revise? Learning When Revision Helps Retrieval-Augmented QA](http://arxiv.org/abs/2609.30087v1)
19. [A Storage-Retrieval Gap in Parametric Knowledge Graph Memory](http://arxiv.org/abs/2608.25489v4)
20. [Measurement-Access Risk Frontiers for Autonomous Scientific Control](http://arxiv.org/abs/2607.05696v1)
21. [Separating Expert Retention from Autonomous Source Inference in Raw-ECG-Replay-Free Continual ECG Deployment](http://arxiv.org/abs/2607.01674v4)
22. [Ancestral origins of environmental (in)attention](http://arxiv.org/abs/2509.09598v2)
23. [Who Should Know What? Empirical Information Design for Multi-Agent LLM Economies](http://arxiv.org/abs/2611.07667v1)
24. [Fully 3D-Printed Wideband Metasurface Folded Reflectarray Antenna](http://arxiv.org/abs/2603.17526v1)

### F7_3_openalex

- 查询：`realizable gain oracle dynamic feature selection`
- 日期：2026-11-08T13:10:39+08:00
- 端点：https://api.openalex.org/works?search=realizable+gain+oracle+dynamic+feature+selection&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：686；返回：30。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Oracle Complementarity Is Not Realizable Complementarity in Frozen-Encoder Audio-Visual Emotion Recognition](https://doi.org/10.48550/arxiv.2609.31764)
2. [Sample-Efficient Reinforcement Learning Is Feasible for Linearly Realizable MDPs with Limited Revisiting](https://doi.org/10.48550/arxiv.2105.08024)
3. [Necessary and Sufficient Oracles: Toward a Computational Taxonomy For Reinforcement Learning](https://doi.org/10.48550/arxiv.2502.08632)
4. [Autoregressive Learning in Joint KL: Sharp Oracle Bounds and Lower Bounds](https://doi.org/10.48550/arxiv.2605.12316)
5. [What Does a Routing Oracle Measure Under Stochastic Decoding? Coupling, Scorer Choice, and Single-Commit Ceilings](https://doi.org/10.48550/arxiv.2607.03436)
6. [Assessing the effectiveness of design contracts as test oracles in the detection of faults in concurrent object-oriented software](https://doi.org/10.22215/etd/2010-09638)
7. [Semantic Feature Construction](https://openalex.org/W1482049873)
8. [IMPULSE: Push First, Then Predict in V-JEPA 2 Feature Space](https://doi.org/10.48550/arxiv.2610.23968)
9. [Embedding by Elicitation: Dynamic Representations for Bayesian Optimization of System Prompts](https://doi.org/10.48550/arxiv.2605.19093)
10. [Dynamic Resource Allocation Games](https://doi.org/10.1007/978-3-662-53354-3_13)
11. [Provably Efficient Reinforcement Learning in Partially Observable Dynamical Systems](https://doi.org/10.52202/068431-0042)
12. [Dynamic Budget Throttling in Repeated Second-Price Auctions](https://doi.org/10.1609/aaai.v38i9.28816)
13. [Cognification of Program Synthesis—A Systematic Feature-Oriented Analysis and Future Direction](https://doi.org/10.3390/computers9020027)
14. [When Branch-Local Shunting Helps: A Gain-Load-Alignment Principle for Dendritic E/I Networks](https://doi.org/10.48550/arxiv.2607.24990)
15. [Revisiting Bellman Errors for Offline Model Selection](https://doi.org/10.48550/arxiv.2302.00141)
16. [TETRIS: Optimal Draft Token Selection for Batch Speculative Decoding](https://doi.org/10.18653/v1/2025.acl-long.1598)
17. [Scaffold-Constrained Subset Dynamic Programming for Exact SSE Clustering](https://doi.org/10.48550/arxiv.2609.30477)
18. [Provably Efficient Reinforcement Learning Under Linear Model Structures: From Tabular to Feature Based Exploration](https://doi.org/10.7302/3873)
19. [A Reinforcement Learning Approach for Dynamic Rebalancing in Bike-Sharing Systems](https://openalex.org/W7148219161)
20. [Offline Dynamic Inventory and Pricing Strategy: Addressing Censored and Dependent Demand](https://doi.org/10.48550/arxiv.2504.09831)
21. [Chance-constrained selection of sequential intervention strategies from counterfactual estimates](https://doi.org/10.48550/arxiv.2608.13209)
22. [Off-Policy Selection for Initiating Human-Centric Experimental Design](https://doi.org/10.52202/079017-4408)
23. [Automated Testing Techniques for Event-Driven and Dynamically Typed Software Applications](https://openalex.org/W2790177563)
24. [C2ST-Bandit for collaborative multi-category retail dynamic pricing with causal contrastive learning and contextual bandit](https://doi.org/10.1007/s10791-026-10701-0)
25. [On multi-contact dynamic motion using reduced models](https://doi.org/10.70675/d85735a7z2e8az422ezb915z926d9b346702)
26. [Which Models Work Well Together? Measuring Heterogeneity for LLM Team Selection](https://doi.org/10.48550/arxiv.2609.38274)
27. [Contextual Bandits in Payment Processing: Non-uniform Exploration and Supervised Learning](https://doi.org/10.48550/arxiv.2412.00569)
28. [Towards Natural Gas Contract Selection via Quantum-Guided Independent Set Reduction](https://doi.org/10.48550/arxiv.2609.00881)
29. [Learning Principal-Agent Contracts for Equitable Smallholder Carbon Farming under Moral Hazard and Adverse Selection](https://doi.org/10.48550/arxiv.2609.20404)
30. [Exponential Lower Bounds for Batch Reinforcement Learning: Batch RL can be Exponentially Harder than Online RL](https://doi.org/10.48550/arxiv.2012.08005)

### F7_4_arxiv

- 查询：`all:"algorithm selection" AND (all:oracle OR all:"prospective evaluation") AND submittedDate:[199001010000 TO 202611082359]`
- 日期：2026-11-08T13:11:05+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22algorithm+selection%22+AND+%28all%3Aoracle+OR+all%3A%22prospective+evaluation%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance
- 总命中：11；返回：11。
- 已进入A清单的命中：#3 [Partition Scores Are Not System Scores: Deployment-Fidelity Gaps in Decomposed Algorithm Selection](http://arxiv.org/abs/2609.13785v1)
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Molecular Embedding-Based Algorithm Selection in Protein-Ligand Docking](http://arxiv.org/abs/2512.02328v2)
2. [Algorithm Selection for Image Quality Assessment](http://arxiv.org/abs/1908.06911v1)
3. [Partition Scores Are Not System Scores: Deployment-Fidelity Gaps in Decomposed Algorithm Selection](http://arxiv.org/abs/2609.13785v1)
4. [Algorithm Selection for Recommender Systems via Meta-Learning on Algorithm Characteristics](http://arxiv.org/abs/2508.04419v1)
5. [Automated Algorithm Selection: from Feature-Based to Feature-Free Approaches](http://arxiv.org/abs/2203.13392v1)
6. [EEG-AS: Instance-Level Foundation Model Selection for EEG Foundation Models via Behavior Reconstruction](http://arxiv.org/abs/2609.00653v2)
7. [POPQC: Parallel Optimization for Quantum Circuits (Extended Version)](http://arxiv.org/abs/2506.13720v1)
8. [ExPairT-LLM: Exact Learning for LLM Code Selection by Pairwise Queries](http://arxiv.org/abs/2511.10855v3)
9. [A Combinatorial $(1/2-\varepsilon)$-Approximation for $k$-Submodular Maximization under Multiple Knapsacks](http://arxiv.org/abs/2610.24505v1)
10. [BridgeRouter: Gain-Aware Instance Routing over Cross-Modal Bridge Portfolios](http://arxiv.org/abs/2610.38152v1)
11. [Bootstrapping Dynamic APSP via Sparsification](http://arxiv.org/abs/2408.11375v1)

### F7_4_openalex

- 查询：`prospective evaluation learned selection oracle algorithm selection`
- 日期：2026-11-08T13:10:42+08:00
- 端点：https://api.openalex.org/works?search=prospective+evaluation+learned+selection+oracle+algorithm+selection&per-page=30&filter=to_publication_date%3A2026-11-08
- 总命中：1807；返回：30。
- 已进入A清单的命中：当前未映射到A；不代表已排除全部相关项。
- 筛查范围：原分面结果未全面人工核查；已定位种子/候选另记。

前30条返回清单：

1. [Multi-objective approaches for automated algorithm configuration and selection](https://doi.org/10.3990/1.9789036567739)
2. [ALGORITHM SELECTION FOR THE CAPACITATED VEHICLE ROUTING PROBLEM USING MACHINE LEARNING CLASSIFIERS](https://doi.org/10.23860/thesis-fellers-justin-2021)
3. [Certify the Decision, Not Every Score: Exact Top-k Selection from Few Evaluations](https://doi.org/10.48550/arxiv.2610.14996)
4. [Algorithmic Fairness in Recruitment: Designing AI-Powered Hiring Tools to Identify and Reduce Biases in Candidate Selection](https://doi.org/10.22178/pos.116-10)
5. [Decision support for COTS selection](https://doi.org/10.11575/prism/515)
6. [Input-Blind Controls Produce Substantial Oracle Headroom for Layer Programs in Multiple-Choice Evaluation](https://doi.org/10.48550/arxiv.2610.10368)
7. [Analyzing Learned Molecular Representations for Property Prediction](https://doi.org/10.1021/acs.jcim.9b00237)
8. [Selection-Aware Stress Testing for Interactive Agents](https://doi.org/10.48550/arxiv.2608.30916)
9. [Automatic Model Selection Based on Task Complexity](https://doi.org/10.36948/ijfmr.2026.v08i05.87791)
10. [Variable Selection in Logistic Regression with Applications.](https://openalex.org/W2770307764)
11. [Evaluating Algorithmic Risk Assessment](https://doi.org/10.1525/nclr.2021.24.2.156)
12. [A SuperLearner Approach to Predict Run-In Selection in Clinical Trials](https://doi.org/10.1155/2022/4306413)
13. [Variable selection and statistical learning for censored data](https://doi.org/10.17615/53md-qy48)
14. [Using GIS to Assist Location and Site Selection](https://openalex.org/W2242242510)
15. [Metamorphic Relation Automation: State of the Art in Detection, Selection, and Generation Over Two Decades](https://doi.org/10.22541/au.175872613.39541241/v1)
16. [LANDMark: an ensemble approach to the supervised selection of biomarkers in high-throughput sequencing data](https://doi.org/10.1186/s12859-022-04631-z)
17. [Exact Dice Degradation Envelopes for Label-Free Segmentation Update Selection](https://doi.org/10.48550/arxiv.2611.00021)
18. [Threshold Compatibility and Support-Selection Diagnostics in Neural Discovery of Partial Differential Equations](https://doi.org/10.48550/arxiv.2610.37726)
19. [Supervising the Visible State: Separating Representation from View Selection in Streaming Video](https://doi.org/10.48550/arxiv.2610.34926)
20. [Adaptive Bayesian Partner Selection for Federated Clinical Centers](https://doi.org/10.48550/arxiv.2609.16446)
21. [Collaborative Representations for Targeted Causal Inference Under Outcome Selection](https://doi.org/10.1007/978-3-032-37654-1_36)
22. [Off-Policy Selection for Initiating Human-Centric Experimental Design](https://doi.org/10.52202/079017-4408)
23. [Resample or Reroute? Recoverable Stopping Debt Without Identified Action Selection](https://doi.org/10.21203/rs.3.rs-11021599/v1)
24. [Study on the evolution of Chinese characters based on few-shot learning: From oracle bone inscriptions to regular script](https://doi.org/10.1371/journal.pone.0272974)
25. [From Masks to Biomarkers: A Pathology-Style Tool with Novel Oracle-Bounded Model Fusion](https://doi.org/10.11159/icbes26.156)
26. [VascFlux-GEO: Comparator selection and auditability in vascular transcriptome module prediction](https://doi.org/10.64898/2026.10.25.26366405)
27. [Assessing a biomarker’s ability to reduce invasive procedures in patients with benign lung nodules: Results from the ORACLE study](https://doi.org/10.1371/journal.pone.0287409)
28. [Statistical and Computational Approaches for Data Integration and Constrained Variable Selection in Large Datasets](https://doi.org/10.7302/8411)
29. [Reinforcement learning for financial trading: algorithms, evaluations and platforms](https://doi.org/10.32657/10356/182059)
30. [Software Tool Selection for a U.S. Navy Software Maintenance Organization.](https://openalex.org/W1537752520)

### F1_1_web

- 查询：`trajectory prediction agent selection relevant agents`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F1_1_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F1_2_web

- 查询：`motion forecasting neighbor selection context selection`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F1_2_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F1_3_web

- 查询：`trajectory prediction interaction relevance irrelevant agents selection`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F1_3_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F1_4_web

- 查询：`motion prediction surrounding agents selection fixed budget`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F1_4_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F2_1_web

- 查询：`trajectory prediction agent removal robustness`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F2_1_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F2_2_web

- 查询：`motion forecasting counterfactual agents perturbation`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F2_2_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F2_3_web

- 查询：`trajectory prediction random neighbor replacement robustness`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F2_3_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F2_4_web

- 查询：`causal agents trajectory prediction confounders`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F2_4_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F3_1_web

- 查询：`trajectory prediction Shapley agent importance`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F3_1_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F3_2_web

- 查询：`motion forecasting feature attribution agents`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F3_2_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F3_3_web

- 查询：`trajectory prediction agent importance estimation influence`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F3_3_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F3_4_web

- 查询：`motion prediction interaction influence explainability agents`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F3_4_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F4_1_web

- 查询：`motion forecasting token pruning efficient`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F4_1_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F4_2_web

- 查询：`trajectory prediction agent pruning budget`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F4_2_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F4_3_web

- 查询：`efficient motion forecasting sparse attention`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F4_3_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F4_4_web

- 查询：`trajectory prediction load aware agent selection computational budget`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F4_4_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F5_1_web

- 查询：`Who2com When2com collaborator selection bandwidth`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F5_1_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F5_2_web

- 查询：`Where2comm cooperative perception communication selection`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F5_2_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F5_3_web

- 查询：`V2X selective transmission trajectory prediction`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F5_3_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F5_4_web

- 查询：`collaborative perception agent selection bandwidth budget`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F5_4_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F6_1_web

- 查询：`planning aware agent relevance autonomous driving`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F6_1_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F6_2_web

- 查询：`which agents matter planning autonomous driving`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F6_2_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F6_3_web

- 查询：`risk aware agent selection autonomous driving prediction`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F6_3_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F6_4_web

- 查询：`planning critical agents identification prediction importance`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F6_4_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F7_1_web

- 查询：`oracle gap learned feature subset selection`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F7_1_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F7_2_web

- 查询：`oracle upper bound deployable selector trajectory prediction`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F7_2_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F7_3_web

- 查询：`realizable gain oracle dynamic feature selection`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F7_3_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

### F7_4_web

- 查询：`prospective evaluation learned selection oracle algorithm selection`
- 来源：web.run；日期2026-11-08；总命中数未提供。
- 原始返回：`raw/F7_4_web.txt`；前30条筛查未完成。
- 已选中种子/候选以A进度表及其发现来源为准；尚未形成每条网页查询的完整选中清单，不补造。

## 用户新增F7：只追溯范式的两组B级检索

两组各选2篇，全部不进入A级、不计入80篇。算法选择关键词含per-instance algorithm selection、virtual best solver/single best solver、closed gap和ASlib；动态选择含dynamic classifier selection、dynamic ensemble selection、oracle accuracy upper bound。

### F7新增 AS / arxiv

- 查询：`all:"algorithm selection" AND (all:"virtual best" OR all:ASlib OR all:"closed gap")`
- 日期：2026-11-08T13:50:54+08:00
- 端点：https://export.arxiv.org/api/query?search_query=all%3A%22algorithm+selection%22+AND+%28all%3A%22virtual+best%22+OR+all%3AASlib+OR+all%3A%22closed+gap%22%29&max_results=30&sortBy=relevance
- 命中：17；返回：17。
- 状态：成功；原始记录 `raw/f7_foundation_search.json`。
- 选中：ASlib；Automated Algorithm Selection: Survey and Perspectives（含后续定向题名查询）

1. [ASlib: A Benchmark Library for Algorithm Selection](http://arxiv.org/abs/1506.02465v3)
2. [sunny-as2: Enhancing SUNNY for Algorithm Selection](http://arxiv.org/abs/2009.03107v3)
3. [Frugal Algorithm Selection](http://arxiv.org/abs/2405.11059v1)
4. [Run2Survive: A Decision-theoretic Approach to Algorithm Selection based on Survival Analysis](http://arxiv.org/abs/2007.02816v2)
5. [Machine Learning for Online Algorithm Selection under Censored Feedback](http://arxiv.org/abs/2109.06234v1)
6. [HARRIS: Hybrid Ranking and Regression Forests for Algorithm Selection](http://arxiv.org/abs/2210.17341v1)
7. [Molecular Embedding-Based Algorithm Selection in Protein-Ligand Docking](http://arxiv.org/abs/2512.02328v2)
8. [Algorithm Selection with Zero Domain Knowledge via Text Embeddings](http://arxiv.org/abs/2604.19753v3)
9. [Greedy Restart Schedules: A Baseline for Dynamic Algorithm Selection on Numerical Black-box Optimization Problems](http://arxiv.org/abs/2504.11440v1)
10. [Partition Scores Are Not System Scores: Deployment-Fidelity Gaps in Decomposed Algorithm Selection](http://arxiv.org/abs/2609.13785v1)
11. [MO-ELA: Rigorously Expanding Exploratory Landscape Features for Automated Algorithm Selection in Continuous Multi-Objective Optimisation](http://arxiv.org/abs/2602.00098v1)
12. [On the Influence of the Feature Computation Budget on Per-Instance Algorithm Selection for Black-Box Optimization](http://arxiv.org/abs/2605.04954v3)
13. [Deep Learning as a Competitive Feature-Free Approach for Automated Algorithm Selection on the Traveling Salesperson Problem](http://arxiv.org/abs/2006.15968v1)
14. [Identifying Easy Instances to Improve Efficiency of ML Pipelines for Algorithm-Selection](http://arxiv.org/abs/2406.16999v1)
15. [PS-AAS: Portfolio Selection for Automated Algorithm Selection in Black-Box Optimization](http://arxiv.org/abs/2310.10685v1)
16. [Exploratory Landscape Analysis for Mixed-Variable Problems](http://arxiv.org/abs/2402.16467v1)
17. [Similarity-based Portfolio Construction for Black-box Optimization](http://arxiv.org/abs/2604.18196v1)

### F7新增 AS / s2

- 查询：`per-instance algorithm selection virtual best solver single best solver closed gap ASlib`
- 日期：2026-11-08T13:50:55+08:00
- 端点：https://api.semanticscholar.org/graph/v1/paper/search?query=per-instance+algorithm+selection+virtual+best+solver+single+best+solver+closed+gap+ASlib&fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=30
- 命中：请求未成功/未提供；返回：0。
- 状态：5次429后使用OpenAlex兜底；原始记录 `raw/f7_foundation_search.json`。
- 选中：ASlib；Automated Algorithm Selection: Survey and Perspectives（含后续定向题名查询）


### F7新增 AS / openalex

- 查询：`per-instance algorithm selection virtual best solver single best solver closed gap ASlib`
- 日期：2026-11-08T13:51:28+08:00
- 端点：https://api.openalex.org/works?search=per-instance+algorithm+selection+virtual+best+solver+single+best+solver+closed+gap+ASlib&per-page=30
- 命中：52；返回：30。
- 状态：成功；原始记录 `raw/f7_foundation_search.json`。
- 选中：ASlib；Automated Algorithm Selection: Survey and Perspectives（含后续定向题名查询）

1. [ASlib: A benchmark library for algorithm selection](https://doi.org/10.1016/j.artint.2016.04.003)
2. [Automated Algorithm Selection: Survey and Perspectives](https://doi.org/10.1162/evco_a_00242)
3. [The algorithm selection competitions 2015 and 2017](https://doi.org/10.1016/j.artint.2018.10.004)
4. [Deep Learning as a Competitive Feature-Free Approach for Automated Algorithm Selection on the Traveling Salesperson Problem](https://doi.org/10.1007/978-3-030-58112-1_4)
5. [On the Evaluation of (Meta-)solver Approaches](https://doi.org/10.1613/jair.1.14102)
6. [AutoFolio: An Automatically Configured Algorithm Selector](https://doi.org/10.1613/jair.4726)
7. [Automatic Parallel Portfolio Selection](https://doi.org/10.3233/faia230398)
8. [sunny-as2: Enhancing SUNNY for Algorithm Selection (Extended Abstract)](https://doi.org/10.24963/ijcai.2022/804)
9. [Best Practices For Empirical Meta-Algorithmic Research: Guidelines from the COSEAL Research Network](https://doi.org/10.48550/arxiv.2512.16491)
10. [Explainable Model-specific Algorithm Selection for Multi-Label Classification](https://doi.org/10.1109/ssci51031.2022.10022177)
11. [Opening the Black Box: Automatically Characterizing Software for Algorithm Selection (Student Abstract)](https://doi.org/10.1609/aaai.v34i10.7222)
12. [Graph Neural Network-based Algorithm Selection for the Traveling Salesman Problem: A Systematic Study of Cost and Rank Losses under Distinct Budget Regimes](https://doi.org/10.2139/ssrn.7288498)
13. [No Panacea in Planning: Algorithm Selection for Suboptimal Multi-Agent Path Finding](https://doi.org/10.48550/arxiv.2404.03554)
14. [Solver-Informed Evolution of Interpretable Dispatching Rules for the Stochastic Team Orienteering Problem with Time Windows](https://doi.org/10.21203/rs.3.rs-10744997/v1)
15. [Cold-start recommendation : from Algorithm Portfolios to Job Applicant Matching](https://doi.org/10.70675/222c3b16z7046z4cf2za432zc050f4bd04e7)
16. [Exploratory Landscape Analysis for Mixed-Variable Problems](https://doi.org/10.1109/tevc.2024.3399560)
17. [Innovative Applications of Constraint Programming](https://doi.org/10.6092/unibo/amsdottorato/9068)
18. [The Evolution of the Digital Parliament: Enabling Technologies, Research Gaps, and Future Directions](https://doi.org/10.3390/info17070633)
19. [The Liberalities and Tyrannies of ICTs for Vulnerable Migrants: The Status Quo, Gaps and Directions](https://doi.org/10.48550/arxiv.2108.09782)
20. [Scheduling resource-constrained projects with alternative subgraphs to minimise cost](https://doi.org/10.1016/j.ejco.2026.100134)
21. [Automated Machine Learning](https://doi.org/10.1007/978-3-030-05318-5)
22. [GraphBench: Next-generation graph learning benchmarking](https://doi.org/10.48550/arxiv.2512.04475)
23. [From Question Answering to Visual Exploration](https://openalex.org/W1482201314)
24. [Sustainable open data ecosystems in smart cities: A platform theory-based analysis of 19 European cities](https://doi.org/10.1016/j.cities.2024.104851)
25. [Methods for building semantic portals](https://openalex.org/W2231257496)
26. [Rubrik's Cube: Testing a New Rubric for Evaluating Explanations on the CUBE dataset](https://doi.org/10.48550/arxiv.2503.23899)
27. [84 Automated machine learning](https://doi.org/10.1515/9783110629453-084)
28. [Large Language Models for Combinatorial Optimization: A Systematic Review](https://doi.org/10.1145/3801961)
29. [Agile Research Delivery](https://openalex.org/W2968687480)
30. [Proceedings of the 1st International Workshop on Knowledge Extraction & Consolidation from Social Media (KECSM-2012), Boston, USA, November 12, 2012](https://openalex.org/W582279275)

### F7新增 DS / arxiv

- 查询：`(all:"dynamic classifier selection" OR all:"dynamic ensemble selection") AND all:oracle`
- 日期：2026-11-08T13:51:30+08:00
- 端点：https://export.arxiv.org/api/query?search_query=%28all%3A%22dynamic+classifier+selection%22+OR+all%3A%22dynamic+ensemble+selection%22%29+AND+all%3Aoracle&max_results=30&sortBy=relevance
- 命中：2；返回：2。
- 状态：成功；原始记录 `raw/f7_foundation_search.json`。
- 选中：From dynamic classifier selection to dynamic ensemble selection；Dynamic classifier selection: Recent advances and perspectives（含定向查询）

1. [K-Nearest Oracles Borderline Dynamic Classifier Ensemble Selection](http://arxiv.org/abs/1804.06943v1)
2. [META-DES.Oracle: Meta-learning and feature selection for ensemble selection](http://arxiv.org/abs/1811.00217v1)

### F7新增 DS / s2

- 查询：`dynamic classifier selection dynamic ensemble selection oracle accuracy upper bound`
- 日期：2026-11-08T13:51:31+08:00
- 端点：https://api.semanticscholar.org/graph/v1/paper/search?query=dynamic+classifier+selection+dynamic+ensemble+selection+oracle+accuracy+upper+bound&fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=30
- 命中：请求未成功/未提供；返回：0。
- 状态：5次429后使用OpenAlex兜底；原始记录 `raw/f7_foundation_search.json`。
- 选中：From dynamic classifier selection to dynamic ensemble selection；Dynamic classifier selection: Recent advances and perspectives（含定向查询）


### F7新增 DS / openalex

- 查询：`dynamic classifier selection dynamic ensemble selection oracle accuracy upper bound`
- 日期：2026-11-08T13:52:04+08:00
- 端点：https://api.openalex.org/works?search=dynamic+classifier+selection+dynamic+ensemble+selection+oracle+accuracy+upper+bound&per-page=30
- 命中：2143；返回：30。
- 状态：成功；原始记录 `raw/f7_foundation_search.json`。
- 选中：From dynamic classifier selection to dynamic ensemble selection；Dynamic classifier selection: Recent advances and perspectives（含定向查询）

1. [Static and dynamic selection of ensemble of classifiers](https://openalex.org/W1729381495)
2. [Dynamic Ensemble Selection Using Fuzzy Hyperboxes](https://doi.org/10.1109/ijcnn55064.2022.9892635)
3. [Ensemble Learning, Comparative Analysis and Further Improvements with Dynamic Ensemble Selection](https://doi.org/10.70675/97d237daz3673z44efz9966z518011aed5e6)
4. [DRES: Fake news detection by dynamic representation and ensemble selection](https://doi.org/10.18653/v1/2025.emnlp-main.1013)
5. [Dynamic ensemble selection forecasting system based on trend classification](https://openalex.org/W7120454176)
6. [What composition selection buys in heterogeneous ensembles, and why oracle bounds overstate it](https://doi.org/10.21203/rs.3.rs-10666378/v1)
7. [Boosting decision stumps for dynamic feature selection on data streams](https://doi.org/10.1016/j.is.2019.02.003)
8. [Multi-stage Dynamic Selection for Cross-Project Defect Prediction](https://doi.org/10.1109/ijcnn69854.2026.11729596)
9. [The role of confidence and diversity in dynamic ensemble class prediction systems](https://doi.org/10.17077/etd.c0xcmefv)
10. [Less Is More: A Comprehensive Framework for the Number of Components of Ensemble Classifiers](https://doi.org/10.1109/tnnls.2018.2886341)
11. [Dynamic Ensemble Active Learning: A Non-Stationary Bandit with Expert Advice](https://doi.org/10.1109/icpr.2018.8545422)
12. [Unsupervised Image Classification with Adaptive Nearest Neighbor Selection and Cluster Ensembles](https://doi.org/10.48550/arxiv.2511.16213)
13. [Model-agnostic quality assessment for LLM-generated code via dynamic internal representation selection](https://doi.org/10.1016/j.jss.2026.112852)
14. [Automated Algorithm Selection: Survey and Perspectives](https://doi.org/10.1162/evco_a_00242)
15. [Tracking Recurrent Concept Drift in Streaming Data Using Ensemble Classifiers](https://doi.org/10.1109/icmla.2007.109)
16. [Weakly-Supervised Neural Response Selection from an Ensemble of Task-Specialised Dialogue Agents](https://doi.org/10.48550/arxiv.2005.03066)
17. [Classifier Pool Generation based on a Two-level Diversity Approach](https://doi.org/10.1109/icpr48806.2021.9412137)
18. [Evolutionary algorithms for learning ensembles of interpretable classifiers](https://openalex.org/W7120324773)
19. [SegFusion: A Lattice-Based Dynamic Ensemble Framework for Chinese Word Segmentation with Unsupervised Statistical Features](https://doi.org/10.3390/app16052463)
20. [Kernel machines and classifier ensemble learning for biomedical applications](https://doi.org/10.32657/10356/3452)
21. [Feature selection in credit risk modeling: an international evidence](https://doi.org/10.1080/1331677x.2020.1867213)
22. [Activity recognition through interactive machine learning in a dynamic sensor setting](https://doi.org/10.1007/s00779-020-01414-2)
23. [ALEC: Active learning with ensemble of classifiers for clinical diagnosis of coronary artery disease](https://doi.org/10.1016/j.compbiomed.2023.106841)
24. [Hyper-distance oracles in hypergraphs](https://doi.org/10.1007/s00778-024-00851-2)
25. [BPE: Behavioral Profiling Ensemble](https://doi.org/10.48550/arxiv.2601.10024)
26. [Discrete Bayesian Network Classifiers](https://doi.org/10.1145/2576868)
27. [Customer churn prediction from Internet banking transactions data using an ensemble meta-classifier algorithm](https://doi.org/10.21203/rs.3.rs-1630808/v1)
28. [Hybrid Random Feature Selection and Recurrent Neural Network for Diabetes Prediction](https://doi.org/10.3390/math13040628)
29. [Dynamic prediction of psychological treatment outcomes: development and validation of a prediction model using routinely collected symptom data](https://doi.org/10.1016/s2589-7500(21)00018-2)
30. [Variable Selection with ABC Bayesian Forests](https://doi.org/10.1111/rssb.12423)

新增网页搜索原始结果：`raw/f7_added_web.json`、`raw/f7_foundation_targetweb.json`、`raw/f7_foundation_web3.json`；出版方片段/403：`raw/f7_ds_primary.json`。日期2026-11-08；总命中数工具未提供。选中四篇的定义、实验设定和可用范围见PAPER_CARDS.md，不将片段称为全文。

- 新增网页原始查询：`"per-instance algorithm selection" "virtual best solver" "ASlib" survey`；日期2026-11-08；命中总数未提供；选中结果为上述四篇。
- 新增网页原始查询：`"dynamic classifier selection" "dynamic ensemble selection" "oracle" survey`；日期2026-11-08；命中总数未提供；选中结果为上述四篇。

补充定向网页返回的部分查询词未另存，原始返回可审计但查询词记录不完整；不凭记忆补造。

## 第一轮滚雪球（未完成）

17个已定位arXiv起点有S2双向请求记录；不等于17个均成功，也不等于覆盖全部第2节种子。前向重点2024–2026，但整轮人工题名/摘要核查未完成。原始返回见raw/s2_*及snowball_*。

| 起点 | 后向返回数 | 前向返回数 | 请求状态 |
|---|---:|---:|---|
| arXiv:2104.09959 | 31 | 97 | s2_arXiv_2104.09959_citations_0:成功；s2_arXiv_2104.09959_references_0:成功 |
| arXiv:2110.05304 | 45 | 39 | s2_arXiv_2110.05304_citations_0:成功；s2_arXiv_2110.05304_references_0:成功 |
| arXiv:2207.03586 | 50 | 32 | s2_arXiv_2207.03586_citations_0:成功；s2_arXiv_2207.03586_references_0:成功 |
| arXiv:2306.14941 | 28 | 3 | s2_arXiv_2306.14941_citations_0:成功；s2_arXiv_2306.14941_references_0:成功 |
| arXiv:2312.02467 | 35 | 7 | s2_arXiv_2312.02467_citations_0:成功；s2_arXiv_2312.02467_references_0:成功 |
| arXiv:2405.13152 | 38 | 4 | s2_arXiv_2405.13152_citations_0:成功；s2_arXiv_2405.13152_references_0:成功 |
| arXiv:2409.01971 | 58 | 5 | s2_arXiv_2409.01971_citations_0:成功；s2_arXiv_2409.01971_references_0:成功 |
| arXiv:2410.07191 | 64 | 12 | s2_arXiv_2410.07191_citations_0:成功；s2_arXiv_2410.07191_references_0:成功 |
| arXiv:2502.16589 | 36 | 24 | s2_arXiv_2502.16589_citations_0:成功；s2_arXiv_2502.16589_references_0:成功 |
| arXiv:2504.09103 | 53 | 0 | s2_arXiv_2504.09103_citations_0:失败；s2_arXiv_2504.09103_references_0:成功 |
| arXiv:2505.17495 | 66 | 20 | s2_arXiv_2505.17495_citations_0:成功；s2_arXiv_2505.17495_references_0:成功 |
| arXiv:2506.18291 | 18 | 0 | s2_arXiv_2506.18291_citations_0:成功；s2_arXiv_2506.18291_references_0:成功 |
| arXiv:2509.19789 | 19 | 0 | s2_arXiv_2509.19789_citations_0:成功；s2_arXiv_2509.19789_references_0:成功 |
| arXiv:2511.00126 | 40 | 0 | s2_arXiv_2511.00126_citations_0:失败；s2_arXiv_2511.00126_references_0:成功 |
| arXiv:2511.17941 | 0 | 0 | s2_arXiv_2511.17941_citations_0:成功；s2_arXiv_2511.17941_references_0:失败 |
| arXiv:2604.03463 | 29 | 0 | s2_arXiv_2604.03463_citations_0:成功；s2_arXiv_2604.03463_references_0:成功 |
| arXiv:2606.31157 | 36 | 1 | s2_arXiv_2606.31157_citations_0:成功；s2_arXiv_2606.31157_references_0:成功 |

失败方向的0不是零引用。合并索引726个去重题名字符串含解析碎片；尚未核实为726篇论文。第一轮已新增A级候选如下：

- [Interpretable Trajectory Prediction for Autonomous Vehicles via Counterfactual Responsibility](https://doi.org/10.1109/IROS55552.2023.10341712)：C1/C5：反事实责任量度与已有预测器的模块化结合，需查清是否含输入扰动收益及排序。；来源 [['arXiv:2104.09959', 'citations']]。
- [Enhancing pedestrian trajectory prediction with dynamic interaction pruning and dual-path encoding](https://doi.org/10.1007/s13042-025-02973-7)：C2/C4：基于每个观测时刻的规则剪枝和动态交互，可能与历史输入选择部分重叠。；来源 [['arXiv:2110.05304', 'citations']]。
- [PlanT: Explainable Planning Transformers via Object-Level Representations](https://arxiv.org/abs/2210.14222)：C2/C4：规划器关注相关对象的量化评估，需核对删减/选择基线；不能仅因是规划就排除。；来源 [['arXiv:2312.02467', 'references']]。
- [Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis](https://arxiv.org/abs/2606.10688)：C2/C4：反事实自监督得到实时 relevance 模型，需核对真实决策收益和输入筛选。；来源 [['arXiv:2312.02467', 'citations']]。
- [Deletion and Insertion Tests in Regression Models](https://arxiv.org/abs/2205.12423)：C3/C4：删除—插入检验及随机排序 AUC 精确期望，可能覆盖随机对照的数学子主张。；来源 [['arXiv:2604.03463', 'references']]。
- [Contextual Reliability: When Different Features Matter in Different Contexts](https://arxiv.org/abs/2307.10026)：C2：按上下文先预测可靠特征再训练预测器，需区分可部署特征筛选及 oracle 信息。；来源 [['arXiv:2207.03586', 'citations']]。
- [Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift](https://arxiv.org/abs/2609.22582)：C5/C6：移除行人/无关光照的诊断与预登记跨域测试，可能覆盖敏感性和评估纪律子主张。；来源 [['arXiv:2207.03586', 'citations']]。
- [Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving](https://arxiv.org/abs/2304.01895)：C1/C5：扰动输入可能改善预测，且量化不同扰动下误差变化，需全文排除最坏/最好扰动诊断。；来源 [['arXiv:2207.03586', 'citations']]。

第二轮/第三轮未启动；没有连续两轮零新增。超过1000引用的年份过滤分支未在有效已完成起点触发；错误匹配CaDeT记录全部排除，不能用其引用数充作本审计覆盖。

### 错配与部分成功记录

CaDeT原误查DOI尾号01408，返回另一篇论文，48条参考文献/308条引用均排除。正确DOI为10.1109/CVPR52733.2024.01409；其record和citations_0返回200已保存，references_0返回data:null引发脚本异常，OpenAlex兜底未完成。IMPACT/Dynamic前向、V2X-RECT后向以及Load-Aware准确记录/引用链仍未完成。Curb和FAT新增高度重叠判定后的补充滚雪球尚未执行。

## 新增A与规模停止

初期41项；F1新增13项及GMM消歧1项到55；F2/F3新增14项到69；F4/F5新增12项到81，触发用户规模停止。分批纳入理由保存在raw/f1_admissions.json、f2_f3_admissions.json、f4_f5_admissions.json；去重、ID纠正、完整一句理由见A_READING_PROGRESS.md。

Who2com、When2com、Where2comm、Efficient Baselines原仅临时邻近候选，经相关性复核升A；从未以数量为由将未读A降B。四篇新增算法/动态分类器B文献是用户明确例外，不升A、不计80。

两项Zenodo项目按题名/概念版本各计1项；别名不重复计。公开API显示软件与禁运，论文身份待核，仍保留A候选而非未经全文排除。

停止时间与计数：`raw/SCALE_STOP.json`。P1已定位18种子+2消歧候选全文已读；P2未完，故未到“P1/P2完成后继续P3”的阶段。INTERIM_RED_FLAGS.md为规模停止时提前快照，并未伪称该阶段完成。

## 逐请求审计索引

下表只索引已产生的probe，不触发新请求。完整响应/错误留在raw；相同名称的历史文件覆盖风险及早期补充网页查询词未单独持久化的限制，不补写缺失历史。

| probe文件 | 首次时间 | 状态序列 | 端点 |
|---|---|---|---|
| arxiv_abs_probe.json | 2026-11-08T13:07:35+08:00 | 200 | https://arxiv.org/abs/2207.03586 |
| arxiv_api_http_probe.json | 2026-11-08T13:07:35+08:00 | 200 | http://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50 |
| arxiv_api_https_probe.json | 2026-11-08T13:07:35+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50 |
| arxiv_pdf_probe.json | 2026-11-08T13:07:35+08:00 | 200 | https://arxiv.org/pdf/2207.03586 |
| causeguard_arxiv_probe.json | 2026-11-08T13:57:00+08:00 | 200 | https://export.arxiv.org/api/query?search_query=ti%3A%22CauseGuard+Online+mechanism-consistency+attribution+for+vehicle+motion+forecasting+under+operator+shift%22&max_results=10 |
| causeguard_doi_probe.json | 2026-11-08T13:57:01+08:00 | 200 | https://doi.org/10.5281/zenodo.23261308 |
| causeguard_zenodo_record_probe.json | 2026-11-08T13:57:03+08:00 | 200 | https://zenodo.org/api/records/23261308 |
| F1_1_arxiv_probe.json | 2026-11-08T13:09:20+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3A%22agent+selection%22+OR+all%3A%22relevant+agents%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F1_1_openalex_probe.json | 2026-11-08T13:09:20+08:00 | 200 | https://api.openalex.org/works?search=trajectory+prediction+agent+selection+relevant+agents&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F1_2_arxiv_probe.json | 2026-11-08T13:09:24+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3A%22neighbor+selection%22+OR+all%3A%22context+selection%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F1_2_openalex_probe.json | 2026-11-08T13:09:24+08:00 | 200 | https://api.openalex.org/works?search=motion+forecasting+neighbor+selection+context+selection&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F1_3_arxiv_probe.json | 2026-11-08T13:09:27+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+prediction%22%29+AND+%28all%3A%22interaction+relevance%22+OR+all%3A%22irrelevant+agents%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F1_3_openalex_probe.json | 2026-11-08T13:09:26+08:00 | 200 | https://api.openalex.org/works?search=trajectory+prediction+interaction+relevance+irrelevant+agents+selection&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F1_4_arxiv_probe.json | 2026-11-08T13:09:31+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22motion+prediction%22+OR+all%3A%22trajectory+prediction%22%29+AND+all%3A%22surrounding+agents%22+AND+%28all%3Aselection+OR+all%3Abudget%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F1_4_openalex_probe.json | 2026-11-08T13:09:30+08:00 | 200 | https://api.openalex.org/works?search=motion+prediction+surrounding+agents+selection+fixed+budget&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F2_1_arxiv_probe.json | 2026-11-08T13:09:35+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3A%22agent+removal%22+OR+all%3A%22agent+deletion%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F2_1_openalex_probe.json | 2026-11-08T13:09:33+08:00 | 200 | https://api.openalex.org/works?search=trajectory+prediction+agent+removal+robustness&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F2_2_arxiv_probe.json | 2026-11-08T13:09:39+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22motion+forecasting%22+OR+all%3A%22trajectory+prediction%22%29+AND+%28all%3Acounterfactual+OR+all%3Aperturbation%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F2_2_openalex_probe.json | 2026-11-08T13:09:36+08:00 | 200 | https://api.openalex.org/works?search=motion+forecasting+counterfactual+agents+perturbation&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F2_3_arxiv_probe.json | 2026-11-08T13:09:43+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22trajectory+prediction%22+AND+%28all%3Areplacement+OR+all%3A%22random+neighbors%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F2_3_openalex_probe.json | 2026-11-08T13:09:39+08:00 | 200 | https://api.openalex.org/works?search=trajectory+prediction+random+neighbor+replacement+robustness&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F2_4_arxiv_probe.json | 2026-11-08T13:09:47+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3A%22causal+agents%22+OR+all%3Aconfounders%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F2_4_openalex_probe.json | 2026-11-08T13:09:43+08:00 | 200 | https://api.openalex.org/works?search=causal+agents+trajectory+prediction+confounders&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F3_1_arxiv_probe.json | 2026-11-08T13:09:51+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+all%3AShapley+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F3_1_openalex_probe.json | 2026-11-08T13:09:46+08:00 | 200 | https://api.openalex.org/works?search=trajectory+prediction+Shapley+agent+importance&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F3_2_arxiv_probe.json | 2026-11-08T13:09:54+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+all%3Aattribution+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F3_2_openalex_probe.json | 2026-11-08T13:09:49+08:00 | 200 | https://api.openalex.org/works?search=motion+forecasting+feature+attribution+agents&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F3_3_arxiv_probe.json | 2026-11-08T13:09:58+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22trajectory+prediction%22+AND+%28all%3A%22agent+importance%22+OR+all%3A%22importance+estimation%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F3_3_openalex_probe.json | 2026-11-08T13:09:52+08:00 | 200 | https://api.openalex.org/works?search=trajectory+prediction+agent+importance+estimation+influence&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F3_4_arxiv_probe.json | 2026-11-08T13:10:02+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22motion+prediction%22+OR+all%3A%22trajectory+prediction%22%29+AND+%28all%3Ainfluence+AND+all%3Aexplainability%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F3_4_openalex_probe.json | 2026-11-08T13:09:55+08:00 | 200 | https://api.openalex.org/works?search=motion+prediction+interaction+influence+explainability+agents&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F4_1_arxiv_probe.json | 2026-11-08T13:10:05+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22motion+forecasting%22+OR+all%3A%22trajectory+prediction%22%29+AND+all%3A%22token+pruning%22+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F4_1_openalex_probe.json | 2026-11-08T13:09:58+08:00 | 200 | https://api.openalex.org/works?search=motion+forecasting+token+pruning+efficient&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F4_2_arxiv_probe.json | 2026-11-08T13:10:09+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22trajectory+prediction%22+AND+%28all%3A%22agent+pruning%22+OR+all%3Abudget%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F4_2_openalex_probe.json | 2026-11-08T13:10:01+08:00 | 200 | https://api.openalex.org/works?search=trajectory+prediction+agent+pruning+budget&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F4_3_arxiv_probe.json | 2026-11-08T13:10:13+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22motion+forecasting%22+AND+%28all%3Aefficient+OR+all%3A%22sparse+attention%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F4_3_openalex_probe.json | 2026-11-08T13:10:04+08:00 | 200 | https://api.openalex.org/works?search=efficient+motion+forecasting+sparse+attention&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F4_4_arxiv_probe.json | 2026-11-08T13:10:17+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22trajectory+prediction%22+AND+%28all%3A%22load+aware%22+OR+all%3A%22computational+budget%22+OR+all%3Asparsification%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F4_4_openalex_probe.json | 2026-11-08T13:10:06+08:00 | 200 | https://api.openalex.org/works?search=trajectory+prediction+load+aware+agent+selection+computational+budget&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F5_1_arxiv_probe.json | 2026-11-08T13:10:21+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3AWho2com+OR+all%3AWhen2com+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F5_1_openalex_probe.json | 2026-11-08T13:10:09+08:00 | 200 | https://api.openalex.org/works?search=Who2com+When2com+collaborator+selection+bandwidth&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F5_2_arxiv_probe.json | 2026-11-08T13:10:24+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3AWhere2comm+OR+%28all%3A%22cooperative+perception%22+AND+all%3A%22collaborator+selection%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F5_2_openalex_probe.json | 2026-11-08T13:10:12+08:00 | 200 | https://api.openalex.org/works?search=Where2comm+cooperative+perception+communication+selection&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F5_3_arxiv_probe.json | 2026-11-08T13:10:28+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3AV2X+AND+%28all%3A%22selective+transmission%22+OR+all%3A%22trajectory+prediction%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F5_3_openalex_probe.json | 2026-11-08T13:10:14+08:00 | 200 | https://api.openalex.org/works?search=V2X+selective+transmission+trajectory+prediction&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F5_4_arxiv_probe.json | 2026-11-08T13:10:32+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22collaborative+perception%22+AND+%28all%3A%22agent+selection%22+OR+all%3A%22bandwidth+budget%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F5_4_openalex_probe.json | 2026-11-08T13:10:17+08:00 | 200 | https://api.openalex.org/works?search=collaborative+perception+agent+selection+bandwidth+budget&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F6_1_arxiv_probe.json | 2026-11-08T13:10:36+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22autonomous+driving%22+AND+%28all%3A%22planning+aware%22+OR+all%3A%22agent+relevance%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F6_1_openalex_probe.json | 2026-11-08T13:10:20+08:00 | 200 | https://api.openalex.org/works?search=planning+aware+agent+relevance+autonomous+driving&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F6_2_arxiv_probe.json | 2026-11-08T13:10:40+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3Aplanning+AND+all%3Aagents+AND+%28all%3Arelevance+OR+all%3Aimportance%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F6_2_openalex_probe.json | 2026-11-08T13:10:24+08:00 | 200 | https://api.openalex.org/works?search=which+agents+matter+planning+autonomous+driving&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F6_3_arxiv_probe.json | 2026-11-08T13:10:44+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22autonomous+driving%22+AND+all%3Aselection+AND+%28all%3Arisk+OR+all%3Acriticality%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F6_3_openalex_probe.json | 2026-11-08T13:10:28+08:00 | 200 | https://api.openalex.org/works?search=risk+aware+agent+selection+autonomous+driving+prediction&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F6_4_arxiv_probe.json | 2026-11-08T13:10:48+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3Aplanning+AND+all%3A%22critical+agents%22+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F6_4_openalex_probe.json | 2026-11-08T13:10:31+08:00 | 200 | https://api.openalex.org/works?search=planning+critical+agents+identification+prediction+importance&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F7_1_arxiv_probe.json | 2026-11-08T13:10:51+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3Aoracle+AND+%28all%3A%22feature+selection%22+OR+all%3A%22subset+selection%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F7_1_openalex_probe.json | 2026-11-08T13:10:34+08:00 | 200 | https://api.openalex.org/works?search=oracle+gap+learned+feature+subset+selection&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F7_2_arxiv_probe.json | 2026-11-08T13:10:57+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3Aoracle+AND+%28all%3A%22trajectory+prediction%22+OR+all%3A%22motion+forecasting%22%29+AND+%28all%3Aselection+OR+all%3Aselector%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F7_2_openalex_probe.json | 2026-11-08T13:10:37+08:00 | 200 | https://api.openalex.org/works?search=oracle+upper+bound+deployable+selector+trajectory+prediction&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F7_3_arxiv_probe.json | 2026-11-08T13:11:01+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22realizable+gain%22+OR+all%3A%22oracle+gap%22%29+AND+all%3Aselection+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F7_3_openalex_probe.json | 2026-11-08T13:10:39+08:00 | 200 | https://api.openalex.org/works?search=realizable+gain+oracle+dynamic+feature+selection&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F7_4_arxiv_probe.json | 2026-11-08T13:11:05+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22algorithm+selection%22+AND+%28all%3Aoracle+OR+all%3A%22prospective+evaluation%22%29+AND+submittedDate%3A%5B199001010000+TO+202611082359%5D&start=0&max_results=30&sortBy=relevance |
| F7_4_openalex_probe.json | 2026-11-08T13:10:42+08:00 | 200 | https://api.openalex.org/works?search=prospective+evaluation+learned+selection+oracle+algorithm+selection&per-page=30&filter=to_publication_date%3A2026-11-08 |
| F7_foundation_AS_arxiv_probe.json | 2026-11-08T13:50:54+08:00 | 200 | https://export.arxiv.org/api/query?search_query=all%3A%22algorithm+selection%22+AND+%28all%3A%22virtual+best%22+OR+all%3AASlib+OR+all%3A%22closed+gap%22%29&max_results=30&sortBy=relevance |
| F7_foundation_AS_openalex_probe.json | 2026-11-08T13:51:28+08:00 | 200 | https://api.openalex.org/works?search=per-instance+algorithm+selection+virtual+best+solver+single+best+solver+closed+gap+ASlib&per-page=30 |
| F7_foundation_AS_s2_probe.json | 2026-11-08T13:50:55+08:00 | 429→429→429→429→429 | https://api.semanticscholar.org/graph/v1/paper/search?query=per-instance+algorithm+selection+virtual+best+solver+single+best+solver+closed+gap+ASlib&fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=30 |
| F7_foundation_DS_arxiv_probe.json | 2026-11-08T13:51:30+08:00 | 200 | https://export.arxiv.org/api/query?search_query=%28all%3A%22dynamic+classifier+selection%22+OR+all%3A%22dynamic+ensemble+selection%22%29+AND+all%3Aoracle&max_results=30&sortBy=relevance |
| F7_foundation_DS_openalex_probe.json | 2026-11-08T13:52:04+08:00 | 200 | https://api.openalex.org/works?search=dynamic+classifier+selection+dynamic+ensemble+selection+oracle+accuracy+upper+bound&per-page=30 |
| F7_foundation_DS_s2_probe.json | 2026-11-08T13:51:31+08:00 | 429→429→429→429→429 | https://api.semanticscholar.org/graph/v1/paper/search?query=dynamic+classifier+selection+dynamic+ensemble+selection+oracle+accuracy+upper+bound&fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=30 |
| focused_ASlib_A_Benchmark_Library_for_Algorithm_Selection_oa_probe.json | 2026-11-08T13:54:41+08:00 | 200 | https://api.openalex.org/works?search=ASlib+A+Benchmark+Library+for+Algorithm+Selection&per-page=10 |
| focused_Automated_Algorithm_Selection_Survey_and_Perspectives_oa_probe.json | 2026-11-08T13:54:43+08:00 | 200 | https://api.openalex.org/works?search=Automated+Algorithm+Selection+Survey+and+Perspectives&per-page=10 |
| focused_CaDeT_causal_disentanglement_oa_probe.json | 2026-11-08T13:21:53+08:00 | 200 | https://api.openalex.org/works?search=CaDeT+causal+disentanglement&per-page=10 |
| focused_Dynamic_classifier_selection_Recent_advances_and_perspectives_oa_probe.json | 2026-11-08T13:54:45+08:00 | 200 | https://api.openalex.org/works?search=Dynamic+classifier+selection+Recent+advances+and+perspectives&per-page=10 |
| focused_Enhancing_pedestrian_trajectory_prediction_with_dynamic_interaction_pruning_oa_probe.json | 2026-11-08T13:21:55+08:00 | 200 | https://api.openalex.org/works?search=Enhancing+pedestrian+trajectory+prediction+with+dynamic+interaction+pruning&per-page=10 |
| focused_From_dynamic_classifier_selection_to_dynamic_ensemble_selection_oa_probe.json | 2026-11-08T13:54:48+08:00 | 200 | https://api.openalex.org/works?search=From+dynamic+classifier+selection+to+dynamic+ensemble+selection&per-page=10 |
| focused_KnowMTP_oa_probe.json | 2026-11-08T13:21:51+08:00 | 200 | https://api.openalex.org/works?search=KnowMTP&per-page=10 |
| focused_Load_Aware_Agent_Selection_via_Delay_Prediction_oa_probe.json | 2026-11-08T13:21:57+08:00 | 200 | https://api.openalex.org/works?search=Load-Aware+Agent+Selection+via+Delay+Prediction&per-page=10 |
| modelaware_arxiv_probe.json | 2026-11-08T13:56:56+08:00 | 200 | https://export.arxiv.org/api/query?search_query=ti%3A%22Model-aware+neighbor+selection+for+vehicle+motion+forecasting+via+leave-one-agent-out+sensitivity+distillation%22&max_results=10 |
| modelaware_doi_probe.json | 2026-11-08T13:56:56+08:00 | 200 | https://doi.org/10.5281/zenodo.23266552 |
| modelaware_zenodo_record_probe.json | 2026-11-08T13:56:58+08:00 | 200 | https://zenodo.org/api/records/23266552 |
| openalex_citations_probe.json | 2026-11-08T13:08:09+08:00 | 200 | https://api.openalex.org/works?filter=cites:W4401413975&per-page=30 |
| openalex_record_probe.json | 2026-11-08T13:08:08+08:00 | 200 | https://api.openalex.org/works/W4401413975 |
| openalex_search_probe.json | 2026-11-08T13:07:36+08:00 | 200 | https://api.openalex.org/works?search=CausalAgents&per-page=30 |
| optional_acm_probe.json | 2026-11-08T13:07:39+08:00 | 403 | https://dl.acm.org |
| optional_cvf_probe.json | 2026-11-08T13:07:37+08:00 | 200 | https://openaccess.thecvf.com |
| optional_ieee_probe.json | 2026-11-08T13:07:37+08:00 | 200 | https://ieeexplore.ieee.org |
| optional_openreview_probe.json | 2026-11-08T13:07:36+08:00 | 200 | https://openreview.net |
| optional_s2_web_probe.json | 2026-11-08T13:07:36+08:00 | 202 | https://www.semanticscholar.org/search?q=agent%20selection%20trajectory%20prediction&sort=relevance |
| optional_scholar_probe.json | 2026-11-08T13:07:36+08:00 | 200 | https://scholar.google.com/scholar?q=agent+selection+trajectory+prediction |
| paper_1506.02465_probe.json | 2026-11-08T13:53:54+08:00 | 200 | https://arxiv.org/pdf/1506.02465 |
| paper_1811.11597_probe.json | 2026-11-08T13:54:09+08:00 | 200 | https://arxiv.org/pdf/1811.11597 |
| paper_1909.08792_probe.json | 2026-11-08T13:13:34+08:00 | 200 | https://arxiv.org/pdf/1909.08792 |
| paper_2003.09575_probe.json | 2026-11-08T13:13:40+08:00 | 200 | https://arxiv.org/pdf/2003.09575 |
| paper_2006.00176_probe.json | 2026-11-08T13:13:41+08:00 | 200 | https://arxiv.org/pdf/2006.00176 |
| paper_2104.09959_metadata_probe.json | 2026-11-08T13:11:21+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2104.09959 |
| paper_2104.09959_probe.json | 2026-11-08T13:11:22+08:00 | 200 | https://arxiv.org/pdf/2104.09959 |
| paper_2108.01316_probe.json | 2026-11-08T13:13:31+08:00 | 200 | https://arxiv.org/pdf/2108.01316 |
| paper_2110.05304_metadata_probe.json | 2026-11-08T13:11:21+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2110.05304 |
| paper_2110.05304_probe.json | 2026-11-08T13:11:22+08:00 | 200 | https://arxiv.org/pdf/2110.05304 |
| paper_2204.09121_probe.json | 2026-11-08T13:13:35+08:00 | 200 | https://arxiv.org/pdf/2204.09121 |
| paper_2207.03586_metadata_probe.json | 2026-11-08T13:11:21+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2207.03586 |
| paper_2207.03586_probe.json | 2026-11-08T13:11:22+08:00 | 200 | https://arxiv.org/pdf/2207.03586 |
| paper_2209.12836_probe.json | 2026-11-08T13:13:41+08:00 | 200 | https://arxiv.org/pdf/2209.12836 |
| paper_2301.00557_probe.json | 2026-11-08T13:13:39+08:00 | 200 | https://arxiv.org/pdf/2301.00557 |
| paper_2306.14941_metadata_probe.json | 2026-11-08T13:11:31+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2306.14941 |
| paper_2306.14941_probe.json | 2026-11-08T13:11:31+08:00 | 200 | https://arxiv.org/pdf/2306.14941 |
| paper_2308.05634_probe.json | 2026-11-08T13:13:36+08:00 | 200 | https://arxiv.org/pdf/2308.05634 |
| paper_2309.03387_probe.json | 2026-11-08T13:13:36+08:00 | 200 | https://arxiv.org/pdf/2309.03387 |
| paper_2312.02467_metadata_probe.json | 2026-11-08T13:11:29+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2312.02467 |
| paper_2312.02467_probe.json | 2026-11-08T13:11:30+08:00 | 200 | https://arxiv.org/pdf/2312.02467 |
| paper_2405.13152_metadata_probe.json | 2026-11-08T13:11:28+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2405.13152 |
| paper_2405.13152_probe.json | 2026-11-08T13:11:28+08:00 | 200 | https://arxiv.org/pdf/2405.13152 |
| paper_2409.01971_metadata_probe.json | 2026-11-08T13:11:26+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2409.01971 |
| paper_2409.01971_probe.json | 2026-11-08T13:11:27+08:00 | 200 | https://arxiv.org/pdf/2409.01971 |
| paper_2410.07191_metadata_probe.json | 2026-11-08T13:11:30+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2410.07191 |
| paper_2410.07191_probe.json | 2026-11-08T13:11:33+08:00 | 200 | https://arxiv.org/pdf/2410.07191 |
| paper_2410.16795_probe.json | 2026-11-08T13:13:35+08:00 | 200 | https://arxiv.org/pdf/2410.16795 |
| paper_2502.16589_metadata_probe.json | 2026-11-08T13:11:29+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2502.16589 |
| paper_2502.16589_probe.json | 2026-11-08T13:11:30+08:00 | 200 | https://arxiv.org/pdf/2502.16589 |
| paper_2504.09103_probe.json | 2026-11-08T13:13:31+08:00 | 200 | https://arxiv.org/pdf/2504.09103 |
| paper_2505.17495_metadata_probe.json | 2026-11-08T13:11:31+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2505.17495 |
| paper_2505.17495_probe.json | 2026-11-08T13:11:31+08:00 | 200 | https://arxiv.org/pdf/2505.17495 |
| paper_2506.18291_metadata_probe.json | 2026-11-08T13:11:23+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2506.18291 |
| paper_2506.18291_probe.json | 2026-11-08T13:11:23+08:00 | 200 | https://arxiv.org/pdf/2506.18291 |
| paper_2509.19789_metadata_probe.json | 2026-11-08T13:11:33+08:00 | 429→429→429→429→429 | https://export.arxiv.org/api/query?id_list=2509.19789 |
| paper_2509.19789_probe.json | 2026-11-08T13:12:05+08:00 | 200 | https://arxiv.org/pdf/2509.19789 |
| paper_2511.00126_metadata_probe.json | 2026-11-08T13:11:34+08:00 | 429→429→429→429→429 | https://export.arxiv.org/api/query?id_list=2511.00126 |
| paper_2511.00126_probe.json | 2026-11-08T13:12:06+08:00 | 200 | https://arxiv.org/pdf/2511.00126 |
| paper_2511.17941_metadata_probe.json | 2026-11-08T13:11:32+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2511.17941 |
| paper_2511.17941_probe.json | 2026-11-08T13:11:33+08:00 | 200 | https://arxiv.org/pdf/2511.17941 |
| paper_2604.03463_metadata_probe.json | 2026-11-08T13:11:23+08:00 | 200 | https://export.arxiv.org/api/query?id_list=2604.03463 |
| paper_2604.03463_probe.json | 2026-11-08T13:11:25+08:00 | 200 | https://arxiv.org/pdf/2604.03463 |
| paper_2604.05449_probe.json | 2026-11-08T13:13:36+08:00 | 200 | https://arxiv.org/pdf/2604.05449 |
| paper_2606.26424_metadata_probe.json | 2026-11-08T13:11:34+08:00 | 429→429→429→429→429 | https://export.arxiv.org/api/query?id_list=2606.26424 |
| paper_2606.26424_probe.json | 2026-11-08T13:12:06+08:00 | 200 | https://arxiv.org/pdf/2606.26424 |
| paper_2606.31157_probe.json | 2026-11-08T13:13:31+08:00 | 200 | https://arxiv.org/pdf/2606.31157 |
| paper_2607.17531_probe.json | 2026-11-08T13:13:37+08:00 | 200 | https://arxiv.org/pdf/2607.17531 |
| paper_2608.08265_probe.json | 2026-11-08T13:13:37+08:00 | 200 | https://arxiv.org/pdf/2608.08265 |
| paper_2608.16198_probe.json | 2026-11-08T13:13:38+08:00 | 200 | https://arxiv.org/pdf/2608.16198 |
| paper_2609.13785_probe.json | 2026-11-08T13:13:39+08:00 | 200 | https://arxiv.org/pdf/2609.13785 |
| paper_2609.26976_probe.json | 2026-11-08T13:13:39+08:00 | 200 | https://arxiv.org/pdf/2609.26976 |
| paper_cadet_probe.json | 2026-11-08T13:14:24+08:00 | 200 | https://openaccess.thecvf.com/content/CVPR2024/papers/Pourkeshavarz_CaDeT_a_Causal_Disentanglement_Approach_for_Robust_Trajectory_Prediction_in_CVPR_2024_paper.pdf |
| paper_cadet_supp_probe.json | 2026-11-08T13:14:24+08:00 | 200 | https://openaccess.thecvf.com/content/CVPR2024/supplemental/Pourkeshavarz_CaDeT_a_Causal_CVPR_2024_supplemental.pdf |
| paper_load_probe.json | 2026-11-08T13:14:24+08:00 | 200 | https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf |
| paper_ymwa_final_probe.json | 2026-11-08T13:14:24+08:00 | 403 | https://openreview.net/pdf?id=POxF-LEqnF |
| s2_arXiv_2104.09959_citations_0_probe.json | 2026-11-08T13:13:46+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2104.09959/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2104.09959_record_probe.json | 2026-11-08T13:13:45+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2104.09959?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2104.09959_references_0_probe.json | 2026-11-08T13:13:47+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2104.09959/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2110.05304_citations_0_probe.json | 2026-11-08T13:13:41+08:00 | 429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2110.05304/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2110.05304_record_probe.json | 2026-11-08T13:13:41+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2110.05304?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2110.05304_references_0_probe.json | 2026-11-08T13:13:45+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2110.05304/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2207.03586_citations_0_probe.json | 2026-11-08T13:13:42+08:00 | 429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2207.03586_record_probe.json | 2026-11-08T13:13:41+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2207.03586_references_0_probe.json | 2026-11-08T13:13:45+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2306.14941_citations_0_probe.json | 2026-11-08T13:14:46+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2306.14941/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2306.14941_record_probe.json | 2026-11-08T13:14:42+08:00 | 429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2306.14941?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2306.14941_references_0_probe.json | 2026-11-08T13:14:46+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2306.14941/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2312.02467_citations_0_probe.json | 2026-11-08T13:14:25+08:00 | 429→429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2312.02467/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2312.02467_record_probe.json | 2026-11-08T13:14:09+08:00 | 429→429→429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2312.02467?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2312.02467_references_0_probe.json | 2026-11-08T13:14:32+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2312.02467/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2405.13152_citations_0_probe.json | 2026-11-08T13:14:06+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2405.13152/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2405.13152_record_probe.json | 2026-11-08T13:14:03+08:00 | 429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2405.13152?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2405.13152_references_0_probe.json | 2026-11-08T13:14:06+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2405.13152/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2409.01971_citations_0_probe.json | 2026-11-08T13:14:01+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2409.01971/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2409.01971_record_probe.json | 2026-11-08T13:13:54+08:00 | 429→429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2409.01971?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2409.01971_references_0_probe.json | 2026-11-08T13:14:02+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2409.01971/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2410.07191_citations_0_probe.json | 2026-11-08T13:14:30+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2410.07191/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2410.07191_record_probe.json | 2026-11-08T13:14:23+08:00 | 429→429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2410.07191?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2410.07191_references_0_probe.json | 2026-11-08T13:14:31+08:00 | 429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2410.07191/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2502.16589_citations_0_probe.json | 2026-11-08T13:14:07+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2502.16589/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2502.16589_record_probe.json | 2026-11-08T13:14:07+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2502.16589?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2502.16589_references_0_probe.json | 2026-11-08T13:14:08+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2502.16589/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2504.09103_citations_0_probe.json | 2026-11-08T13:14:36+08:00 | 429→429→429→429→429 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2504.09103/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2504.09103_record_probe.json | 2026-11-08T13:14:33+08:00 | 429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2504.09103?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2504.09103_references_0_probe.json | 2026-11-08T13:15:09+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2504.09103/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2505.17495_citations_0_probe.json | 2026-11-08T13:14:40+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2505.17495/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2505.17495_record_probe.json | 2026-11-08T13:14:34+08:00 | 429→429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2505.17495?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2505.17495_references_0_probe.json | 2026-11-08T13:14:41+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2505.17495/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2506.18291_citations_0_probe.json | 2026-11-08T13:14:19+08:00 | 429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2506.18291/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2506.18291_record_probe.json | 2026-11-08T13:13:47+08:00 | 429→429→429→429→429 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2506.18291?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2506.18291_references_0_probe.json | 2026-11-08T13:14:22+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2506.18291/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2509.19789_citations_0_probe.json | 2026-11-08T13:15:17+08:00 | 429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2509.19789/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2509.19789_record_probe.json | 2026-11-08T13:15:09+08:00 | 429→429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2509.19789?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2509.19789_references_0_probe.json | 2026-11-08T13:15:20+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2509.19789/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2511.00126_citations_0_probe.json | 2026-11-08T13:15:21+08:00 | 429→429→429→429→429 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2511.00126/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2511.00126_record_probe.json | 2026-11-08T13:15:20+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2511.00126?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2511.00126_references_0_probe.json | 2026-11-08T13:15:53+08:00 | 429→429→429→429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2511.00126/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2511.17941_citations_0_probe.json | 2026-11-08T13:15:19+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2511.17941/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2511.17941_record_probe.json | 2026-11-08T13:14:47+08:00 | 429→429→429→429→429 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2511.17941?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2511.17941_references_0_probe.json | 2026-11-08T13:15:20+08:00 | 429→429→429→429→429 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2511.17941/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2604.03463_citations_0_probe.json | 2026-11-08T13:13:53+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2604.03463/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2604.03463_record_probe.json | 2026-11-08T13:13:46+08:00 | 429→429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2604.03463?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2604.03463_references_0_probe.json | 2026-11-08T13:13:53+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2604.03463/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2606.31157_citations_0_probe.json | 2026-11-08T13:16:27+08:00 | 429→429→200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2606.31157/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_arXiv_2606.31157_record_probe.json | 2026-11-08T13:15:55+08:00 | 429→429→429→429→429 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2606.31157?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_arXiv_2606.31157_references_0_probe.json | 2026-11-08T13:16:35+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2606.31157/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_citations_probe.json | 2026-11-08T13:07:36+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/citations?fields=title,year,externalIds,venue&limit=1000 |
| s2_DOI_10.1109_CVPR52733.2024.01408_citations_0_probe.json | 2026-11-08T13:15:52+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/CVPR52733.2024.01408/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_DOI_10.1109_CVPR52733.2024.01408_record_probe.json | 2026-11-08T13:15:52+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/CVPR52733.2024.01408?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_DOI_10.1109_CVPR52733.2024.01408_references_0_probe.json | 2026-11-08T13:15:54+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/CVPR52733.2024.01408/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_DOI_10.1109_CVPR52733.2024.01409_citations_0_probe.json | 2026-11-08T13:44:30+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/CVPR52733.2024.01409/citations?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_DOI_10.1109_CVPR52733.2024.01409_record_probe.json | 2026-11-08T13:44:30+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/CVPR52733.2024.01409?fields=title%2Cauthors%2Cyear%2Cvenue%2CexternalIds%2Cabstract%2CopenAccessPdf%2CcitationCount%2CreferenceCount%2Curl |
| s2_DOI_10.1109_CVPR52733.2024.01409_references_0_probe.json | 2026-11-08T13:44:31+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/CVPR52733.2024.01409/references?fields=title%2Cyear%2CexternalIds%2Cvenue%2Cabstract&limit=1000&offset=0 |
| s2_references_probe.json | 2026-11-08T13:07:36+08:00 | 200 | https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/references?fields=title,year,externalIds,venue&limit=1000 |
| s2_search_probe.json | 2026-11-08T13:07:35+08:00 | 429→429→429→429→429 | https://api.semanticscholar.org/graph/v1/paper/search?query=agent%20selection%20trajectory&fields=title,year,externalIds,venue,abstract&limit=100 |
| zenodo_23261714_probe.json | 2026-11-08T14:03:22+08:00 | 410 | https://zenodo.org/api/records/23261714 |
