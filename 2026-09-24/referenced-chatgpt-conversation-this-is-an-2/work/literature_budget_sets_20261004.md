# 固定预算 Agent 集合选择近邻检索（2026-10-04）

## 最需要防止的新颖性误判

1. IMPACT 已用预测行为意图为 agent 打分，固定选 Top-24，且在 SIMPL / AV2、HiVT / AV1 上报告模块接入收益。不能将“学习式 Top-K、多模型可接、多数据集验证”本身作为新颖性。
2. Selective Social-Interaction 已先训练 predictor，再训练重要性选择器；还做了逐人 oracle exclusion，观察到较大 oracle 改善却部署选择器几乎不改善。不能只用“oracle headroom 与可学习收益存在鸿沟”作为首次发现。
3. PSN Game 已报告固定人数 rank 与 threshold 两类、历史观测选择和时间选择一致性。不能将“学习 agent mask / 时间稳定”单独作为新口子。

## 主论文索引与阅读记录

| 文献 | 原文位置与已证实方法 | 与本工作的边界 |
|---|---|---|
| IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming，2025，最新版 v4 2026-02；arXiv标 accepted RA-L | https://arxiv.org/html/2504.09103v4 ：§3.3、Appendix §4，预测 ignore/nearby/overtaking/yielding 后加权 [0,1,1,1] 选 Top-24 agents，地图 Top-192；Table 6 模块接入 SIMPL/AV2 bFDE 2.069→1.921、HiVT/AV1 1.662→1.556。 | 主要是全上下文编码后的 decoder context 剪裁，不是 raw agent 输入固定基数 swap。模块接入收益不等于一个 selector 参数在未知 checkpoint 零适配迁移。§5 明确 instantaneous interactions 可能忽视演化中的博弈。 |
| Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction，2025 preprint | https://arxiv.org/html/2506.18291v1 ：§3.3 先训练 TP 后训练 IE，Gumbel Softmax 和分数方差损失；JRDB、0.5 阈值删除 inputs。Table 1 ADE .376→.377，Table 2 单人 oracle exclusion .376→.314。 | 已存在 oracle 与可部署选择收益的落差近邻。非严格固定 K，只有一个主要 predictor / 数据集；没有本工作受控跨 seed / 双替换迁移协议。§6 明确方差最大化与预测性能冲突。 |
| A Player Selection Network for Scalable Game-Theoretic Prediction and Planning（早期标题 PSN Game），2025 preprint，v3 2026-04 | https://arxiv.org/html/2505.00213v3 ：§3.3 历史轨迹 mask、可微 dynamic game；§4.1.3 threshold/rank；§4.1.2 和 Appendix B 时间选择一致性；CITR 与模拟、prediction/planning。 | game cost 和 solver 为训练约束，与冻结神经 motion forecaster 的 loss-oracle 子集选择不同。已有时间稳定指标，故“时间平滑”不新。当前 arXiv 页面未直接验证 TMLR 出版信息，不把第三方声称作为确定 status。 |
| Enhancing Interaction Modeling with Agent Selection and Physical Coefficient for Trajectory Prediction（v1标题 Physical Methods），2024 preprint / ASPILin | https://arxiv.org/html/2405.13152v1 ：§2.2 Alg 1，历史各时刻、当前/未来车道、SL/FL/FF/ML 四类邻居；以距离/预计最近距离/到达时间物理系数替代 attention；INTERACTION/highD/CitySim。官方代码 https://github.com/kkk00714/ASPILin | 有明确规则与道路结构，说明泛泛“距离不够、加入TTC或车道”也不是新点。§3.2 指仅限制交互人数未必改善。其 future lanes 部署来源应核验，不能照搬作部署可得标签。 |
| Real-Time Motion Prediction via Heterogeneous Polyline Transformer with Relative Pose Encoding / HPTR，NeurIPS 2023 | https://arxiv.org/html/2310.12970v1 ：§3.2 KNARPE 按 L2 距离每 token 取 K 邻居；§3.3 token 异步更新共享缓存；§5 limitation 明确可探索 map topology distance。官方代码 https://github.com/zhejz/HPTR | 局部 attention K 与原始输入 agent K 是不同预算。已经有复杂度/精度与地图拓扑近邻问题。 |
| SIMPL: A Simple and Efficient Multi-agent Motion Prediction Baseline for Autonomous Driving，RA-L 2024 | https://arxiv.org/html/2402.02519v1 ：全局对称/有向信息融合，一次前向多 agent，Bernstein trajectory decoding；AV1/AV2。官方代码 https://github.com/HKUST-Aerial-Robotics/SIMPL | 效率来自共享计算，非固定输入集合 selector。若做 selector，必须实测 selector overhead / latency，不能只报 FLOPs 或 ADE。 |
| SEPT: Towards Efficient Scene Representation Learning for Motion Prediction，ICLR 2024 | https://arxiv.org/html/2309.15289v2 ：三类输入 masking/reconstruction 自监督预训练，随后 forecasting finetune；AV1/AV2。 | 简单“随机mask训练提高鲁棒性”已有强近邻。原文§4.1 将无未来标签 train/val/test 输入合并预训练；本研究不应照抄这个做法而破坏预留日志独立性。 |
| ADAPT: Efficient Multi-Agent Trajectory Prediction with Adaptation，ICCV 2023 | https://arxiv.org/html/2307.14187v1 ：共享交互编码、动态适配轨迹 head，一次前向预测所有 agent；Argoverse / INTERACTION。官方项目 https://kuis-ai.github.io/adapt | adaptive head 不等于 agent subset selection；是准确率–延迟参照，不是直接选择监督。 |
| EigenTrajectory: Low-Rank Descriptors for Multi-Modal Trajectory Forecasting，ICCV 2023 | https://openaccess.thecvf.com/content/ICCV2023/html/Bae_EigenTrajectory_Low-Rank_Descriptors_for_Multi-Modal_Trajectory_Forecasting_ICCV_2023_paper.html ：轨迹描述符低秩空间。官方代码 https://github.com/inhwanbae/EigenTrajectory | 此“低秩”是轨迹表示，不是 swap 响应矩阵；不可称它已经解决我们的响应矩阵问题，也不能只用“low rank”术语包装新意。 |
| SHARP: Short-Window Streaming for Accurate and Robust Prediction in Motion Forecasting，CVPR 2026 | https://openaccess.thecvf.com/content/CVPR2026/html/Prutsch_SHARP_Short-Window_Streaming_for_Accurate_and_Robust_Prediction_in_Motion_CVPR_2026_paper.html ：instance-aware context streaming + dual objectives，AV2/nuScenes/AV1。 | 不同观测长度/演化场景鲁棒性已有强竞争；时间选择若另开路线工程和数据需求明显增加。 |

## 可提出但尚未成立的三个切口（我们的推断）

### A. 局部响应近似可加，最优选择是否由小残差主导？

已有原100场景 r1矩阵的 out/in主效应占中心化变异约95–97%，但这不能保证 argmax / Top5% 由主效应决定，也不推出 r2 全域可加。检验 additive surrogate 的 Top5% recall、oracle regret 和迁移 U/E；再用现有 r2 全矩阵检验单替换能否合成双替换。loss 矩阵分析不新增GPU推理，可保留原协议主结果，明确 post hoc。候选双替换近似需在看 r2 结果前固定：D2_hat=2mu+a_i+a_j+b_u+b_v；以及平均两种完整匹配的收益和，即 0.5×[D1(i,u)+D1(j,v)+D1(i,v)+D1(j,u)]，作为另一个明确区分的近似。两者仅是输入干预响应 surrogate，不是因果/真实交互。可以形成“局部集合响应的可压缩性与极值选择的不稳定性”的诊断贡献；在已查近邻未看到同样完整协议，但不能保证全领域首次。

必须区分 loss 与原始预测响应：ADE 的欧氏范数本身非线性，因此 D2 不等于单替换收益和，不能解释为神经网络的非可加交互。若输出多模式，minADE 的模式切换再增加一种非线性。应在一个与收益无关、事前固定的小样本上重放原始轨迹，先构造 F2_hat=F0+0.5×[δF(i,u)+δF(j,v)+δF(i,v)+δF(j,u)]，比较 F2_hat 与真实 F2；再用相同目标/指标比较 J(F2_hat) 与 J(F2)。需要原始预测数组；只有 ADE 矩阵不能完成这一层检验。多模式需按原生输出定义保持同通道对应，避免任意模式重排制造响应误差。

### B. 跨 seed 的风险受控 selector，而非单 checkpoint oracle模仿

用训练日志上多个受控模型生成监督，训练收益均值与跨seed离散度；部署只用历史信息，保留 K，置信不足保留S0。核心不是 ensemble/DRO公式新，而是展示跨未训练checkpoint的实际 U、伤害率、最差方向与显式 budget。必须训练 seed / 测试 seed 分开：仅3个seed做二训一测是pilot，不能宣称总体稳健。不能用已观察 Val100 / new20 的oracle监督训练或调阈值。现有mini train cache是否保留 outside agents需先核验，若只有Top18缓存不能直接产生完整swap训练监督。

### C. predictor输入集合鲁棒性，而非继续猜 agent重要性

在同历史候选池上训练不同固定基数组成，让预测精度保持而降低结构性不稳定。需要baseline监督损失、纯random-subset augmentation、masked自监督近邻、预测一致性损失分别对照。强制所有subset输出一致可能抹掉真正交互，不能直接把一致性越高视为越好；主要看未观察日志的ADE/尾部损害、预算曲线、组成扰动敏感性、时间收益。简单mask/dropout不新；必须定位为固定K、有限替换邻域的精度–组成稳定性tradeoff。需要真正训练池与足够日志，工程/novelty压力比A大。

## 推荐次序

先做A的CPU-only结构与极值诊断，充分使用已付费的r1/r2数据，再据结果决定B或C。A最贴近已有证据，B仍需部署可学与未见seed验证，C应作为独立训练分支而不是假装现诊断已经支持机制。

以上未把任何未检索到的设计称为已证明文献空白，论文/算法立项仍需对优先切口作二次精确检索。

## r1→r2 与结构 surrogate 的最近方法先例

| 文献 | 明确已有内容 | 与当前设定差异 |
|---|---|---|
| Faith-Shap: The Faithful Shapley Interaction Index，JMLR 2023 | https://jmlr.org/papers/v24/22-0202.html ：以最忠实线性近似解释 coalition value，扩展到高阶多项式交互。 | 全布尔输入掩码上的加权近似，不是固定基数交换局部、双匹配平均和跨seed实际选择迁移；“低阶 surrogate”本身已非新理论。 |
| The Shapley Taylor Interaction Index，ICML 2020 | https://proceedings.mlr.press/v119/sundararajan20a.html ：集合函数多线性扩展、Taylor/有限差分式高阶交互分解。 | 不能把固定K swap-loss 残差直接冠以 Shapley 或物理交互；域、基点、权重均不同。 |
| SPEX: Scaling Feature Interaction Explanations for LLMs，ICML 2025 | https://proceedings.mlr.press/v267/kang25a.html ：以稀疏 Fourier 交互 surrogate 重构黑箱输出，避免穷举。 | 方法对象为大上下文输入掩码，不是轨迹预测的受预算交换；“稀疏交互使穷举可压缩”也已有直接先例。 |
| ProxySPEX: Inference-Efficient Interpretability via Sparse Feature Interactions in LLMs，NeurIPS 2025 | https://papers.neurips.cc/paper_files/paper/2025/file/68dced1638d71d4d21598f79ae91262e-Paper-Conference.pdf ：masked output 上拟合 boosted-tree proxy，再提取交互，重构与 pruning。 | 需把我们的固定基数/轨迹响应/跨seed/未观察日志对照作为具体贡献，不能只改成 traffic tokens 声称方法创新。 |
| Efficient Modality Selection in Multimodal Learning，JMLR 2024 | https://jmlr.org/papers/v25/23-0439.html ：固定模态预算、在近似条件独立等假设下次模 greedy 保证。 | utility 对预测函数类取最优 population risk；frozen checkpoint 的逐场景 ADE 不满足相同保证。r1 低残差不证明单调性/次模性。 |
| Ranking Sets of Possibly Interacting Objects Using Shapley Extensions，KR 2012 | https://cdn.aaai.org/ocs/4482/4482-21809-1-PB.pdf ：讨论同基数集合的替换偏好、互补/冗余对集合排序的影响。 | 是集合偏好的公理化工作；“个体重要性不足以决定组合”作为动机早已存在。 |

建议给方向A的严格问题表述：**固定 agent 预算的局部替换响应，能否由单替换响应预测；这些近似能否保留有益动作排序，并跨受控训练种子迁移？** 这是一项待检验的具体问题，不是已证实算法，也不是声称不存在文献先例。
