# Headroom / agent selection 查新表

检索与访问日期：2026-10-20（Asia/Shanghai）。覆盖 2025–2026 年公开工作，重点 2026-07-01 至 2026-10-20；较早的指定种子及相关前作保留。本文仅整理检索证据，不替用户决定研究定位，也未进行服务器操作、切分或训练。

## 判定口径与检索边界

- Q1：事后、依赖真实未来的输入 agent/subset oracle 收益，与无真实未来输入的可执行策略收益比较；“完全”还要求跨模型的系统比较及成本核算。模型专家选择、输出轨迹选择、oracle 感知输入是邻近问题，不直接算完全重合。
- Q2：输入扰动引起的 Top-1 收益/波动，主要由模态分数重排而非几何改善解释。只证明重排有用、或者训练出更好的置信度，不能直接证明这个较窄命题。
- Q3：固定输入 agent 数 K，从原截断集合外换入 agent，并核算时延/调用成本。输出模态数 K、图边稀疏度、decoder 内部 top-m 均单独注明。
- 表内“部分”含背景机制和邻近任务重合，不表示实验设置相同。“未见”只指本次阅读版本，不是世界范围不存在的证明。
- 标为部分的论文均检查了方法与实验的相关章节；定位见文末阅读索引。
- Google Scholar、Semantic Scholar 页面访问失败，Semantic Scholar 匿名 API 返回 HTTP 429。因此未完成五篇种子的完整、逐条前向引用清单。本次以精确标题检索、公开全文参考文献和官方页面补查，不能称为穷尽式引用追踪。
- 会议补漏是公开索引的关键词检索，不是对所有会议全部论文逐页审阅。覆盖 CVF、OpenReview、ECCV/NeurIPS 公开页面、Papercept 及作者公开论文页；IEEE/未索引材料仍可能遗漏。

## 查新表

| 标题 | 链接 | 日期与会议 | 测了什么（oracle、可执行策略、成本） | 数据集与模型 | 对应问题 | 重合程度 | 它没做而本计划拟做的 |
|---|---|---|---|---|---|---|---|
| Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction | [全文](https://arxiv.org/html/2604.03463v1) · [PDF](https://arxiv.org/pdf/2604.03463) | 2026-04-03，预印本 | 真值驱动 Shapley/super-agent 子集；CIB 可执行干预；跨模型 All/Super/No 比较。未见完整推理成本账 | nuScenes、WOMD；QEANet、LAformer、MTR、EDA、BeTop | 1 | 部分，强 | 已有 oracle 与实际改进的跨模型对照；尚缺成本匹配下 headroom 的预测效度检验及固定 K 外部 swap |
| Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction | [全文](https://arxiv.org/html/2506.18291v1) · [PDF](https://arxiv.org/pdf/2506.18291) | 2025-06-23；MIRU 2025 | 单人删除 oracle、学习式重要性选择；ADE/FDE 与 FLOPs。1.49G→1.37G，精度大体持平；不是实测时延 | JRDB；Social-Transmotion | 1、3 | 部分，强 | 已在单设置内同时给出 oracle、策略、成本；缺跨模型/数据集预测效度及固定 K swap |
| RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving | [全文](https://arxiv.org/html/2509.19789v1) · [PDF](https://arxiv.org/pdf/2509.19789) | 2025-09-24；作者列 CoRL/NeurIPS 2025 workshops | 固定 k 学习式 agent 选择，比较 Closest-k、随机及 LOO；闭环表现；LOO 为 N+1 次行为模型调用，RDAR 一次评分前向 | Zoox 私有驾驶数据；冻结行为模型＋RL selector | 3；邻近1 | 部分，强 | 不是逐对“截断内换出/外换入”审计；LOO 是行为差异归因，不是真值收益 oracle；缺对应预测效度 |
| Snapshot: Towards Application-centered Models for Pedestrian Trajectory Prediction in Urban Traffic Environments | [全文](https://arxiv.org/html/2409.01971v2) · [PDF](https://arxiv.org/pdf/2409.01971) | 2024-09 首稿；WACV 2025 HAVI workshop | 固定七个邻居，比较最近距离与碰撞风险选择，明确考虑更远快车；报告整模型时延与实车演示 | AV2 行人派生 benchmark；Snapshot，比较 QCNet/SIMPL/Forecast-MAE | 3 | 部分，强 | 未做 oracle 配对 swap；未单独给出两种 selector 的增量时延/成本匹配 |
| IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming | [全文](https://arxiv.org/html/2504.09103v4) · [PDF](https://arxiv.org/pdf/2504.09103v4) | 2025-04-12 首稿；2026-02-18 v4；RA-L 接收 | 编码后按模态 top-m 选 agent、top-n 选地图；agent/map 消融有 ms/scenario。选择模块不必然让整模型更快 | WOMD marginal/interactive；IMPACT；另有私有实车数据 | 3 | 部分 | 是 decoder 内部选择，不是冻结输入截断集合的外部 swap；没有 oracle→策略收益效度分析 |
| ART: Adaptive Relational Transformer for Pedestrian Trajectory Prediction with Temporal-Aware Relations | [全文](https://arxiv.org/html/2604.03649v1) · [PDF](https://arxiv.org/pdf/2604.03649) | 2026-04；作者页列 ICHMS 2026 | 学习时变关系，以累计 top-p 稀疏化；ADE/FDE 与 MACs，非固定 k 输入选择 | ETH/UCY、NBA SportVU；ART/MART 等 | 3 | 部分，背景 | 没有固定 K 外部 swap，也没有 oracle/兑现收益对照 |
| Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs | [全文](https://arxiv.org/html/2606.26424v1) · [PDF](https://arxiv.org/pdf/2606.26424) | 2026-06-24；ECCV 2026 接收 | 分析 WTA 模态概率；EM 分数头微调时固定原轨迹，只改 likelihood，比较选择质量和 Top-1 NLL；另有会改变几何的 merging 分支 | nuScenes、WOMD；Wayformer、MTR-e2e、EMP（EM 排除 EMP） | 2 | 部分，强 | 已证明“只改分数可以改善结果”；未量化输入 agent 扰动收益中重排占比。不能把 EM 分支误写为完全免训练 |
| Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features | [全文](https://arxiv.org/html/2511.00126v1) · [PDF](https://arxiv.org/pdf/2511.00126) | 2025-10-31；预印本 | 最优专家 oracle、可执行 gate、Oracle Realization Rate；报告 57.8% gap 闭合。每专家八次 MC-dropout，LLM 时延是明确限制 | nuPlan-mini 1,287 场景；GameFormer、LSTM-KF、Transformer | 1 | 部分，邻近任务 | 选模型而非输入交通 agent；不是跨 predictor 设置的 headroom 预测效度与统一成本审计 |
| RECTOR: Priority-Aware Rule-Based Reranking for Compliance-Aware Autonomous Driving Trajectory Selection | [全文](https://arxiv.org/html/2605.25095v1) · [PDF](https://arxiv.org/pdf/2605.25095) | 2026-05-24；预印本 | 同一组六条候选，仅替换选择策略；选中轨迹误差、规则代理指标及置信度攻击；报告选择开销 1.4ms | WOMD validation_interactive；自建 CVAE/规则选择器 | 2；邻近1 | 部分 | 不是输入 agent 扰动的重排/几何分解；headline 用 oracle applicability，结果不能等同部署安全收益 |
| Towards Metric-Agnostic Trajectory Forecasting | [全文](https://arxiv.org/html/2607.01133v1) · [PDF](https://arxiv.org/pdf/2607.01133) | **2026-07-01**；ECCV 2026 | 从预测分布按指标输出轨迹与分数；跨模型对照；附录报告约 0.03s/0.26s 的两类 policy 成本，明确仅用于评估 | WOMD；DONUT-NLL、MTR、QCNet | 2 | 部分 | 不是只重排固定候选，更不是输入 agent 干预；无 headroom→部署收益检验 |
| IMR: Iterative Mode-World Weighted Regression for Multi-Agent Trajectory Prediction | [全文](https://arxiv.org/html/2607.05705v1) · [PDF](https://arxiv.org/pdf/2607.05705) | **2026-07-06**；预印本 | mode-world loss、迭代 decoder、Top-1/Top-6 与 world ranking；轨迹几何和分数同时改变 | AV2 单/多 agent；IMR | 2 | 部分 | 没有冻结几何的扰动重排分解，不能视为“重排主导输入干预收益”的证据 |
| Driving on Registers, Reasoning on Risk: Risk-Aware Occupancy for Register-Based End-to-End Autonomous Driving | [全文](https://arxiv.org/html/2609.21486v1) · [PDF](https://arxiv.org/pdf/2609.21486) | **2026-09-18**；预印本 | 生成/排序分解；oracle gap、最优候选排名；真值 RiskOcc 与传感器预测 RiskOcc 比较。PDMS 0.9506 为 oracle-risk，预测 risk 为 0.9400，基线 0.9367 | NAVSIM；DrivoR/RRDrive，64 输出候选 | 2；邻近1 | 部分 | 有 oracle→可用输入退化分析，但非交通 agent 子集 headroom；未做固定 K 输入 swap。总体提升也不是全由排序贡献 |
| FutureLift: Lifting Trajectory Proposals into Bidirectional Future Graphs for Motion Forecasting | [全文](https://arxiv.org/html/2610.22215v1) · [PDF](https://arxiv.org/pdf/2610.22215) | **2026-10-15**；预印本（作者标注 WACV 2027 接收） | 冻结 proposal backbone 后，refiner 同时修正坐标和 logits；多骨干、多数据集；有 GFLOPs/时延 | AV2、WOMD；QCNet、DenseTNT、DONUT、FJMP、Forecast-MAE | 2 | 部分，邻近机制 | 不以输入 agent 扰动为对象，也未证明收益由重排主导；没有 agent oracle 兑现分析 |
| CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships | [PDF](https://arxiv.org/pdf/2207.03586) | 2022-07 首稿；ICRA 2024 | 人工 causal 标签删除测试；逐场景 minADE 变化及轨迹集合 IoU；IoU 明确忽略概率 | WOMD；MultiPath++、SceneTransformer、Wayformer | 1、2 背景 | 部分，背景 | 人工因果标签不等于模型收益 oracle；没有可执行选择器兑现率/成本；没有 Top-1 重排分解 |
| You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction | [PDF](https://arxiv.org/pdf/2110.05304) | 2021-10 首稿；ICLR 2022 | 用误差/NLL 的 Shapley 归因评估 history/邻居贡献及随机邻居鲁棒性 | ETH/UCY、SDD、nuScenes、SportVU；Trajectron++、PECNet、Social-STGCNN | 1 背景 | 部分，背景 | 多模型归因不等于 oracle 收益对部署策略收益的预测效度；无固定 K swap 成本审计 |
| Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving | [全文](https://arxiv.org/html/2410.07191v2) · [PDF](https://arxiv.org/pdf/2410.07191) | 2024 首稿；2025-03 v2；ICRA 2025 | 学习 causal graph/gating；删除非 causal agent 鲁棒性及跨域；稀疏度与鲁棒性 trade-off | WOMD、INTERACTION；MTR 衍生 CRiTIC | 1、3 背景 | 部分 | graph 稀疏度不是固定输入 K；没有 oracle headroom 兑现预测、外部 swap 或相关统一成本核算 |

## 本轮检索判定

1. **Q1：未检出满足预设全部条件的完全重合，但已有强部分重合。** Super Agents 已有跨模型 oracle/CIB 对照；Selective 已在单模型、单数据集同时报告 oracle、可执行选择与 FLOPs。不能主张“首次对比 oracle 和可执行策略”。
2. **Q2：宽命题已有，窄命题未确认已有。** Rethinking 明确固定轨迹、只调整分数并改善指标；RRDrive 和 RECTOR 亦区分候选质量/选择质量。但本轮未确认有人证明“输入 agent 扰动下的 Top-1 收益主要由重排贡献”。这项否定判断受引用检索不全限制。
3. **Q3：固定预算选 agent、纳入远邻、考虑效率均有前作。** RDAR、Snapshot、IMPACT 尤需对照。尚未检出完整相同的“冻结模型＋截断外一进一出＋配对 oracle/可执行策略＋成本匹配”审计，但不可将其中任意单一元素当作新颖性。

## 阅读定位与来源审计

以下均为论文作者的 arXiv 正文/PDF，访问日期均为 2026-10-20；表格 URL 即对应来源。保存的是短篇事实摘录/释义与定位，不是全文快照。精确的逐页访问时分秒未单独记录，不能伪造；工具调用历史保留了访问顺序。

| 来源 | 方法与实验定位 | 支撑判定的关键字段/范围 |
|---|---|---|
| Super Agents | III–V，Tables I、III–VI | All/Super/No；CIB；跨骨干收益不一致 |
| Selective | §3–5，Tables 1–2 | Importance Estimator；FLOPs；oracle 单人删除 |
| RDAR | 方法与 §5，Table 1 | 固定 k；Closest-k/LOO；行为模型调用数 |
| Snapshot | §3.3、§4.3、§5.1–5.2，Table 3 | 七个邻居；远处快车；风险排序；整模型时延 |
| IMPACT | §3.1–3.3、§4.3，Eq.2、Table 3 | modality-dependent top-m；推理时延的筛选消融 |
| ART | 方法与 Experiments | adaptive top-p 图；MACs 与预测误差 |
| Rethinking | §4–6.2，Tables 2–6、Fig.4 | 固定 64 条轨迹坐标；微调 mode head；Top-1 NLL |
| Dynamic Model Selection | Methodology、Experimental Setup/Results、Limitations | ORR；1,287 场景；MC-dropout/LLM 成本限制 |
| RECTOR | III、V–VI | 固定候选选择；oracle applicability 与 predicted applicability 分开 |
| TraDiE | §4–6、附录0.G | 改变输出策略；评估用 policy；额外时延 |
| IMR | Method、Experiments | world ranking 与几何同步训练；非扰动分解 |
| RRDrive | Method、Experiments，Tables 2、4–6，Robustness to Lossy RiskOcc | oracle-risk / predicted-risk；generation 与 ranking 路径 |
| FutureLift | §3–4、A.6，Tables 1–5、8 | 坐标和 logit residual；跨模型、成本，但非 agent oracle |
| CausalAgents | §3–4.2 | 删除定义；Abs(Δ)；概率被排除在 IoU 指标外 |
| You Mostly Walk Alone | §3–4 | 以真值误差归因；social interaction score；跨数据集 |
| Curb Your Attention | IV–V | CDN/gating；RemoveNoncausal；sparsity trade-off |

会议信息的补充一手出处：

- [ECCV 2026 官方视频论文列表](https://eccv.ecva.net/Conferences/2026/Videos)：TraDiE。
- [RDAR 作者主页](https://carlobosio.github.io/)及 [NeurIPS workshop PDF](https://openreview.net/pdf/97266bbc7507764102a0a07b278f5a76d3bc1d24.pdf)。
- [Snapshot CVF proceedings PDF](https://openaccess.thecvf.com/content/WACV2025W/HAVI/papers/Uhlemann_Snapshot_Towards_Application-centered_Models_for_Pedestrian_Trajectory_Prediction_in_Urban_WACVW_2025_paper.pdf)。
- [ART 作者论文页](https://hubertshum.com/pbl_ichms2026trajectory.htm)。
- MIRU、Rethinking/ECCV、IMPACT/RA-L、FutureLift 的接收标注来自各自 arXiv metadata；后者是作者声明而非对未来会议召开状态的推断。

## 检索范围留档

使用了用户指定三组关键词及其短语变体，另加 exact-title、oracle realization rate、fixed budget、closest-k、reranking、swap、mode probabilities、confidence corruption、agent pruning。时间限定优先采用 after:2026-07-01 before:2026-10-21；最终日期以论文提交记录核实，而非搜索引擎的抓取日期。

前向引用补查：五篇指定种子均作精确标题/引用短语检索。能确认的相关链路包括 Super Agents 对 CausalAgents、You Mostly Walk Alone、Curb Your Attention 的引用，以及 CVPR 2025 的 Sim-to-Real Causal Transfer 对 CausalAgents 的引用。未将无检索结果写成“零被引”。

另外发现但未完成方法/实验精读的线索，不用于排除新颖性：

- [Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations，CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Rahimi_Sim-to-Real_Causal_Transfer_A_Metric_Learning_Approach_to_Causally-Aware_Interaction_CVPR_2025_paper.html)。
- [Enhancing Interaction Modeling with Agent Selection and Physical Coefficient for Trajectory Prediction / ASPILin](https://arxiv.org/abs/2405.13152)，后续 IROS 2025 题名存在变化，最终版本尚未逐节核对。
- [IGP-Traj，ETRI 条目](https://ksp.etri.re.kr/ksp/article/read?id=72411)，2026 图剪枝效率研究，正文未取得。
- [Mode Collapse Happens](https://arxiv.org/abs/2506.23164)，交互模态覆盖/时序一致性，不应仅凭摘要等同 Top-1 排序分解。
- [Protocol before progress: leakage-aware evaluation of AIS trajectory prediction](https://arxiv.org/abs/2609.25827)，2026-09 的船舶预测评估邻近工作，尚未精读。

限制：这是一轮可访问公开材料查新，非正式查新证明；没有穷尽付费全文、未公开论文、完整 GS/S2 被引集合。未据此更改研究计划。
