# 固定预算 Agent 选择：近邻与可突破问题

检索日期：2026-10-04。仅把主论文、出版方、作者官方项目作为依据。标记“全文相关段落”表示已核查方法、表格或限制章节；不代表逐字读完全文。“摘要”表示只足以确认该行概述，不能据此断言作者未研究某个问题。未检索到同协议先例不等于证明首创。

## 1. 最近的选择方法：哪些动机和方案已经存在

| 主论文 / 版本或 venue | 核验深度与事实 | 对我们的新颖性压力 |
|---|---|---|
| [IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming](https://arxiv.org/html/2504.09103v4)；arXiv 2025→v4 2026-02；arXiv 作者注记 accepted RA-L | **全文相关段落**：§3.3、附录§4，用预测的 ignore/nearby/overtaking/yielding 意图加权选 **Top-24 agents**、Top-192 map segments。Table 6 接入 SIMPL/AV2 的 bFDE 2.069→1.921，HiVT/AV1 1.662→1.556。 | “学习式固定 Top-K、可接不同模型、跨数据集”已不是新点。其剪裁主要在编码后的 decoder context，不等于我们的原始 agent 输入交换；分别接入和训练，不等于同一套 selector 参数零适配跨 checkpoint。 |
| [Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction](https://arxiv.org/html/2506.18291v1)；arXiv 2025，v1 | **全文相关段落**：§3.3 先训练 trajectory predictor，再训练 IE；历史轨迹/bbox、Gumbel Softmax、分数方差辅助损失；JRDB，0.5 阈值删除。Table 1 ADE .376→.377；Table 2 单人 oracle exclusion .376→.314。 | 已有“oracle 改善大，历史信息部署选择器没有对应准确率增益”的近邻。不能把这个鸿沟本身当首次发现。不是固定 K；没有我们的完整双交换/受控种子/父日志独立验证组合。 |
| [A Player Selection Network for Scalable Game-Theoretic Prediction and Planning](https://arxiv.org/html/2505.00213v3)；arXiv 2025→v3 2026-04；早期标题 PSN Game | **全文相关段落**：历史信息 soft mask + 可微动态博弈；§4.1.3 同时有 threshold 和固定人数 rank；§4.1.2 报告时间选择一致性；模拟与 CITR。 | 历史选择、固定人数、时间稳定都已有。它是 game solver 的参与者筛选，不是 frozen neural forecaster 的 ADE-oracle 交换。**本次不确认正式 venue，只标 arXiv。** |
| [Enhancing Interaction Modeling with Agent Selection and Physical Coefficient for Trajectory Prediction](https://arxiv.org/abs/2405.13152)；arXiv 2024；ASPILin，[v1 全文](https://arxiv.org/html/2405.13152v1)旧标题 Physical Methods | **全文相关段落**：§2.2 Alg.1，SL/FL/FF/ML 四类道路角色和物理系数；INTERACTION/highD/CitySim。[官方代码](https://github.com/kkk00714/ASPILin)。 | “距离不够，用车道/TTC 类物理指标选关键邻居”并非新。原文涉及 future lane，部署来源要查实现，不能未核就视为纯历史信息。 |

两项直接校正：IMPACT Table 3 最终方案 18.27ms，低于 BeTOP 23.92ms，但高于 All+Dynamic baseline 14.67ms；不能笼统写“剪裁使其比全上下文 baseline 更快”。Selective Social-Interaction 的部署结果是保持近似准确率和降低 FLOPs，不能改写成选择器准确率提升。

作者明确提出的限制：IMPACT §5 提到瞬时意图可能忽视演化中的多 agent 博弈；Selective Social-Interaction §6 指出分数方差最大化与预测准确率的冲突。**固定 K 局部响应跨 seed 是否可预测**是我们从这些工作和自己的数据推出来的研究问题，不是作者明确声明的未解决问题。

## 2. 效率、压缩和鲁棒训练：简短定位

| 主论文 | 核验深度 / 已有方法 | 对我们的边界 |
|---|---|---|
| [HPTR: Real-Time Motion Prediction via Heterogeneous Polyline Transformer with Relative Pose Encoding](https://arxiv.org/html/2310.12970v1)，NeurIPS 2023（作者 arXiv 注记确认）；[代码](https://github.com/zhejz/HPTR) | **全文相关段落**：§3.2 KNARPE 每 query 按 L2 pose 取 K 近邻；共享上下文、异步 token 更新缓存；§5 提到拓扑距离扩展。 | attention 邻域 K 与原始输入 agent K 是两种预算。距离/拓扑替换也已有动机。 |
| [SIMPL: A Simple and Efficient Multi-agent Motion Prediction Baseline for Autonomous Driving](https://arxiv.org/html/2402.02519v1)，RA-L 2024（[作者代码页](https://github.com/HKUST-Aerial-Robotics/SIMPL)确认） | **全文相关段落**：紧凑共享全局融合，一次前向预测多个 agent，Bernstein decoding；AV1/AV2。 | 效率可以来自共享计算而非挑掉 agents。selector 必须计入自身延迟，不能只报告输入数量。 |
| [ADAPT: Efficient Multi-Agent Trajectory Prediction with Adaptation](https://arxiv.org/html/2307.14187v1)，ICCV 2023；[官方项目](https://kuis-ai.github.io/adapt) | **全文相关段落**：共享交互编码、动态适配预测 head；Argoverse/INTERACTION。 | adaptive head 不是 agent subset selector；可作准确率–延迟参照。 |
| [SEPT: Towards Efficient Scene Representation Learning for Motion Prediction](https://openreview.net/pdf?id=efeBC1sQj9)，ICLR 2024；本次方法阅读为 arXiv v2 | **全文相关段落**：三种 masking/reconstruction 场景预训练，再 finetune。 | 简单“随机 mask 提高鲁棒性”不新。原文可合并无标签 train/val/test 输入预训练，**我们不能照抄而破坏预留日志独立性**。 |
| [EigenTrajectory: Low-Rank Descriptors for Multi-Modal Trajectory Forecasting](https://openaccess.thecvf.com/content/ICCV2023/html/Bae_EigenTrajectory_Low-Rank_Descriptors_for_Multi-Modal_Trajectory_Forecasting_ICCV_2023_paper.html)，ICCV 2023；[代码](https://github.com/inhwanbae/EigenTrajectory) | **官方摘要**：低秩轨迹描述符。 | 低秩输出表示与低秩 agent 替换响应矩阵不是同一问题。 |
| [SHARP: Short-Window Streaming for Accurate and Robust Prediction in Motion Forecasting](https://openaccess.thecvf.com/content/CVPR2026/html/Prutsch_SHARP_Short-Window_Streaming_for_Accurate_and_Robust_Prediction_in_Motion_CVPR_2026_paper.html)，CVPR 2026 | **官方摘要**：instance-aware context streaming + dual objectives；AV2/nuScenes/AV1。 | 观测长度/时间鲁棒性已有强竞争；不能仅以时间平滑重新包装 selector。 |

## 3. 组合响应 surrogate 的方法先例

| 主论文 / venue | 核验深度 / 先例 | 不能直接套用的点 |
|---|---|---|
| [Faith-Shap: The Faithful Shapley Interaction Index](https://jmlr.org/papers/v24/22-0202.html)，JMLR 2023 | **出版方摘要**：把 coalition value 当伪布尔函数，最忠实线性近似扩展到高阶多项式交互。 | “一阶 surrogate + 高阶残差”不是新理论；完整掩码域的加权近似不等于固定 K 的交换局部。 |
| [The Shapley Taylor Interaction Index](https://proceedings.mlr.press/v119/sundararajan20a.html)，ICML 2020 | **出版方摘要**：集合函数多线性扩展的 Taylor 式交互分解。 | 不能把本研究 ADE 残差直接称为 Shapley interaction；定义域、基点、权重不同。 |
| [SPEX: Scaling Feature Interaction Explanations for LLMs](https://proceedings.mlr.press/v267/kang25a.html)，ICML 2025 | **出版方摘要**：稀疏 Fourier 交互 surrogate 重构黑箱输出、避免穷举。 | “稀疏交互使黑箱响应可压缩”已有；我们的具体贡献需落在受预算交换、轨迹响应和跨 seed。 |
| [ProxySPEX: Inference-Efficient Interpretability via Sparse Feature Interactions in LLMs](https://papers.neurips.cc/paper_files/paper/2025/file/68dced1638d71d4d21598f79ae91262e-Paper-Conference.pdf)，NeurIPS 2025 | **出版方 PDF 摘要**：masked outputs 上拟合 boosted-tree proxy，提取稀疏交互，支持重构和 pruning。 | 不能只把 tokens 换成 traffic agents 就声称方法创新。 |
| [Ranking Sets of Possibly Interacting Objects Using Shapley Extensions](https://cdn.aaai.org/ocs/4482/4482-21809-1-PB.pdf)，KR 2012；Stefano Moretti、Alexis Tsoukias | **全文相关段落**：同基数集合替换偏好与互补/冗余，单体偏好不必决定集合偏好。 | “个体重要性不足以决定组合”这一动机早已有；它不是 learned motion selector。 |
| [Efficient Modality Selection in Multimodal Learning](https://jmlr.org/papers/v25/23-0439.html)，JMLR 2024 | **全文相关段落**：cardinality constrained greedy；近似条件独立等假设下次模保证。其 utility 对 predictor class 取最优 population loss。 | frozen checkpoint 的逐场景 ADE 不满足同一设定；r1 小残差不证明单调性、次模性或 greedy 保证。 |

## 4. 当前最具体的突破检验：r1 能否预测 r2？

这是**待检验的诊断问题**：在固定 agent 预算下，单替换响应能否预测双替换响应、保留有益动作排序并跨受控训练种子迁移？新意应来自明确问题、受控实证与边界，而非“可加近似”公式本身。本次核查没有找到同时具有该固定 K 四交换平均、全 r2 验证、跨受控 seed 和未观察父日志确认的论文；这只是一项检索结果。

设 \(S_0\) 为原始 K 集合，\(D_1(o,i)=J(S_0)-J(S_0-\{o\}+\{i\})\)。对换出 \(o_1,o_2\)、换入 \(i_1,i_2\)，在查看 r2 结果前固定平均两种完整匹配：

\[
\widehat D_2=\frac12\left[D_1(o_1,i_1)+D_1(o_2,i_2)+D_1(o_1,i_2)+D_1(o_2,i_1)\right].
\]

优先报告与真实 r2 的误差、排序、Top-5% 覆盖/实际收益、oracle regret，以及跨 seed 的 U/E；全部使用同一 r2 合法域、场景等权和原 bootstrap 方案。不用 r2 结果挑 surrogate、调阈值或删场景。原100已经观察过，属于补充探索；new20也已经观察，不能再称全新确认。

原100场景 r1 的换出/换入主效应约占95–97%中心化变异，只说明**该 r1 局部矩阵**近似可分解。小残差可能影响极值选择；它不保证 Top-5% 不变，也不保证 r2 可加。

### ADE 非线性是必须分离的 confound

即使预测轨迹响应可加，欧氏距离范数也不保证 ADE 收益可加；若使用 minADE，模式切换再增添非线性。因此 \(D_2-\widehat D_2\) 不等于网络交互，更不等于物理/因果 agent 交互。

令 \(F_0\) 是原始预测，\(\delta F(o,i)=F(S_0-\{o\}+\{i\})-F_0\)。在与收益无关、事前固定的小重放样本上构造：

\[
\widehat F_2=F_0+\frac12\sum_{a=1}^{2}\sum_{b=1}^{2}\delta F(o_a,i_b).
\]

先比较 \(\widehat F_2\) 与真实 \(F_2\)，再比较同一目标/指标下 \(J(\widehat F_2)\) 与 \(J(F_2)\)。这需要原始预测数组；仅有 ADE 矩阵做不到。多模式输出需要按原生定义固定通道对应，避免随意重排制造误差。

若组合响应可预测但跨 seed 不稳，后续候选问题才是**跨 seed 风险受控选择**；均值/离散度/abstention 本身不是新算法，且必须用训练日志监督、测试未训练 seed。若响应本身强非可加，可考虑固定 K 输入组成鲁棒训练；random masking、预训练和 bottleneck 都已有强近邻，须验证精度–组成稳定性的 tradeoff，不能强制所有子集一致而抹去真实交互。两条算法路线都不能用已观察 Val100/new20 oracle 调参。
