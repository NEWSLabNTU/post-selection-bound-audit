# 邻车组成鲁棒性与迁移：原始文献核验笔记

检索日期：2026-10-04。此笔记是候选切口核查，不是新颖性证明。优先读论文原文/作者仓库；没有核查的实现细节不作肯定结论。

## 最接近的原始工作

| 文献与原始来源 | 实际方法、监督和保留关键邻车方式 | 与本项目的关系及边界 |
|---|---|---|
| **CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships**，2022预印本／ICLR 2023。[论文](https://arxiv.org/abs/2207.03586)，[官方数据仓库](https://github.com/google-research/causal-agents) | 人工标注WOMD中的因果相关邻车；删除非因果邻车作扰动；随机丢弃非因果邻车作为训练增强。相关邻车由人工标签保留。还提供RemoveNoncausalEqual，控制删除数量；RemoveStatic不被视作与非因果等价。 | “删掉无关邻车能提高鲁棒性”和“针对性agent dropout”已存在。我们的真实固定K替换不会改变场景物理世界，也没有对应因果标签；不能把负ADE贡献叫非因果。 |
| **CaDeT: a Causal Disentanglement Approach for Robust Trajectory Prediction in Autonomous Driving**，CVPR 2024。[论文](https://openaccess.thecvf.com/content/CVPR2024/papers/Pourkeshavarz_CaDeT_a_Causal_Disentanglement_Approach_for_Robust_Trajectory_Prediction_in_CVPR_2024_paper.pdf) | 解耦不变/变化latent，用mini-batch统计不确定性构造变化latent干预。目标为任务loss加干预下holistic预测loss的方差；推理只用不变部分。训练需要轨迹GT，无额外人工因果标签。 | “latent干预+不变性loss”不是空白。论文不是固定K组合选择，也不直接测试最佳组合跨checkpoint收益；其因果命名与识别假设不能自动成为我们论据。 |
| **Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving (CRiTIC)**，2024预印本，核查v2。[论文](https://arxiv.org/html/2410.07191v2) | 历史交互构图，Bernoulli边先验KL稀疏正则；历史特征去噪重构自监督；预测/DFP任务loss；attention gate向被判非因果token注入噪声。人工因果标签用于鲁棒性评价，不是其CDN直接GT监督。 | “历史识别相关agent+稀疏attention+噪声抑制”已覆盖。它修改MTR编码交互，不是前端固定K候选选择；论文对正确识别关系的前提有明确假设。 |
| **Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction**，2026预印本。[论文](https://arxiv.org/html/2604.03463v1) | NLL-Shapley posthoc归因、插入测试、跨训练seed一致性；条件信息瓶颈压缩neighbor features并以目标agent编码为条件。归因需GT，CIB无额外因果监督。nuScenes/WOMD，多架构与多个seed。 | 最直接竞争者。CIB不是所有模型精度均提升；LAformer/BeTop若干主精度变差。Discussion明确CIB没有解决识别因果邻车的核心问题。只加CIB不能当新算法；可核查“通常鲁棒性提高是否转为固定预算选择可靠性”。 |
| **IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming**，2025预印本。[论文](https://arxiv.org/html/2504.09103v1) | 编码全部context后，预测模态条件的neighbor意图与地图occupancy，Top-m/Top-n筛给decoder。训练意图/occupancy来自future自动标签，另有GMM和mode loss；部署使用预测标签。 | “预测意图保护关键邻车/按未来proposal剪枝”已有强近邻。训练future辅助标签不是部署泄漏，但不能在测试输入真实future。其编码后剪枝不等于我们的编码前固定输入预算。 |
| **A Generalizable Physics-guided Causal Model for Trajectory Prediction in Autonomous Driving (PCM)**，2026预印本。[论文](https://arxiv.org/html/2602.13936v1)，[官方repo](https://github.com/ZY-Zong/Physics-guided-Causal-Model) | 原始/干预latent两路GT GMM loss，加两路预测平方一致性；车辆运动学ODE与context融合。nuPlan→nuScenes、WOMD→nuPlan，三seed；nuPlan训练Pittsburgh，控制跨数据集共享城市。 | “物理先验+不变latent+一致性+跨数据集”已存在，不足以作为新方向概括。它不是输入成员身份的固定K替换问题。 |
| **Forecast-MAE: Self-supervised Pre-training for Motion Forecasting with Masked Autoencoders**，ICCV 2023。[论文](https://openaccess.thecvf.com/content/ICCV2023/papers/Cheng_Forecast-MAE_Self-supervised_Pre-training_for_Motion_Forecasting_with_Masked_Autoencoders_ICCV_2023_paper.pdf)，[官方repo](https://github.com/jchengai/forecast-mae) | 历史/未来互补mask、地图随机mask，重构整个场景后fine-tune。预训练使用已有轨迹GT作为自监督重构目标，不需要agent重要性标签。 | 仅提出agent/map随机mask训练也不新。它重构缺失信息，目标不是约束固定预算组成的有害变化。 |
| **Scenario-aware Uncertainty Quantification for Trajectory Prediction with Statistical Guarantees**，2025预印本。[论文](https://arxiv.org/html/2512.05682v1) | nuPlan、Frenet参考路线、按场景CopulaCPTS校准轨迹区间，区间/平均误差构建可靠性判别。离线校准需GT；实时路侧GT在线校准只被提议，原文明确未实验验证。 | “nuPlan上校准不确定性”已存在；它校准轨迹误差，不是选择后的损失差，不能直接保证某个swap有益。 |
| **Conformal Decision Theory: Safe Autonomous Decisions from Imperfect Predictions**，2023预印本，核查v3。[论文](https://arxiv.org/html/2310.05921v3) | 用决策后真实损失在线调整保守程度；有界loss、存在最终安全决策族等条件下控制长期实现平均风险，可非IID。保证有回顾性平均性质。 | “有校准的拒绝/回退”本身已有一般理论。它不保证单场景提升，不可直接把离线新日志测试包装成无分布假设的安全保证。 |

## 可证伪的狭窄切口A：固定预算变化的损害约束训练

问题不是所有邻车扰动都应该不变；移除关键上下文时允许有合理变化。目标改为：在真实合法K-subset局部变化中减少对GT预测loss的尾部损害，而不是让每个输出一致。

训练样本为历史x、固定基准集合S0、合法单/双替换a、轨迹GT y。保留ego、地图、K和顺序规则。示意目标：

L = Lpred(fθ(x,S0),y) + β E_a Lpred(fθ(x,S_a),y) + λ CVaR_q([Lpred(fθ(x,S_a),y) − b(x,y) − δ]_+).

b应为冻结参考模型的基准loss或严格控制的detach基准；必须说明参考基准质量与训练漂移。δ、q、λ仅在训练/开发日志选择。不存在一条仅凭history能可靠判断谁真的不重要的保证。

与常见一致性不同点：固定K和合法真实候选；保留GT方向，不抑制一切有利变化；明确报告尾部损害而不是只报告oracle收益。与一般DRO/adversarial training仍高度相关，单个hinge/CVaR本身不能claim novelty。需要证实其在同成本uniform swap augmentation、agent dropout、CIB/常规consistency之上有实际改善，同时不损害关键交互场景。

最低可行证据：三训练seed，未用于调参的新父日志；原S0精度、随机swap与高损害swap尾部、self G1/G2、跨seed U/E、关键交互代理分层。若模型只是忽略所有邻车而变稳，必须判作失败，而非成功。关键性代理可使用history几何/相对速度/短期可达冲突，并只称代理；不能把其当因果GT。

工程前提：1195训练数值缓存通常只有原输入预算，不能保证含全部outside候选；先核查能否从mini数据库重建合法训练候选池。Val100、新20及正在运行r2面板不用于训练/阈值选择。

## 可证伪的狭窄切口B：先选择再校准的有害替换拒绝

固定历史提议器aπ(x)，预测其相对S0的loss差/损害概率，用独立日志校准整条“提议→选择→拒绝”策略。接受动作否则保留S0。目标不是每景最优，而是有非零覆盖率的同时控制明确的平均损害。

动作a的归一化gain g=(J0−Ja)/max(J0,ε)。可用非负有界损害ℓ=clip((Ja−J0−δ)_+/c,0,1)。阈值族控制拒绝，必须同时报告接受率、全场景U/E、被接受场景收益、损害率与损害幅度。始终拒绝为安全却无效的退化策略，必须显式报告。

三模型ensemble disagreement最多是可学特征，不能替代真实校准。训练/校准可以用future作为标签，测试决策只history+允许的预测。不能在大量候选逐动作校准后挑最大再声称原覆盖率仍成立；要校准冻结选后动作或做明确多重选择调整。标准离线conformal还需要交换性/匹配采样假设，mini→Val shift不能自动满足。在线CDT则需要决策后GT反馈且只给长期平均保证。

可利用现有矩阵作**探索性**离线交叉拟合分析，但不能变成全新独立确认；未来验证需未观察日志。这个切口比继续追求全部Top-K都最优更窄，也更容易设置明确停止规则。其新颖性仍需补查selective prediction、learning to defer、conservative policy improvement和safe combinatorial selection，不能以加conformal命名为新。

## 综合判断

目前更稳的研究问题是“固定预算上下文变化下，如何降低选择的损害并保留有用交互”，而不是继续宣称通用agent重要性。A改预测器，B改选择策略；两条都是候选，不应同时扩张。当前r2提供局部搜索阶数的诊断依据，不能替代算法训练或部署可用性检验。

最省成本起步：不占当前r2 GPU，先用已有r1三seed矩阵画gain与harm覆盖/幅度曲线，核查是否有历史可用的拒绝信号，以及是否需要换出/换入分开建模。这仍是已观察面板探索；即使结果好也先不给部署保证。
