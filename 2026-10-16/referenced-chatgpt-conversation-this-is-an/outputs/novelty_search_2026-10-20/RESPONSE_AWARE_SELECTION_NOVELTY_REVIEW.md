# Response-aware agent selection：定向查新

- 查新日期：2026-10-20（Asia/Shanghai）
- 精确问题：是否已有工作在**固定 agent 输入预算 K、冻结既有轨迹预测器**的条件下，以一次 `outside-agent ↔ inside-agent` swap 所造成的**有符号预测轨迹变化**为监督目标，学习低成本代理；再由该代理选择 swap，并系统比较事后 oracle headroom、部署时兑现收益及推理成本。
- 判定口径：仅“选择重要 agent”“预测交互响应”“反事实删 agent”“注意力/影响力排序”不算完全重合；必须同时覆盖冻结预测器、固定 K swap、输出差值监督、可执行选择、oracle—realized gain 与成本核算，才算完全重合。

## 结论

截至本次检索，**未发现完全重合工作**。但广义思想并不原创：agent 重要性预测、删 agent 反事实鲁棒性、交互/响应预测、影响归因和可微 agent 选择都已有明确先例。因此不能宣称“首次预测 agent response”或“首次用 agent influence 做选择”。

目前可守住的候选新意是一个更窄的组合：

> 对冻结的多模态预测器做固定 K 的边界 swap，把 factual 与 swapped 输出之间的有符号轨迹响应作为模型特定监督信号，学习低成本 swap 选择器，并以配对设计审计 oracle headroom 能兑现多少、通过何种机制兑现、付出多少时延。

这更像**新的问题定义、测量协议和部署审计框架**，不是新的因果理论，也不是凭空原创的基础学习范式。

## 高相关工作对照

| 工作 | 日期/会议 | 已做内容 | 与精确问题的重合 | 缺口 |
|---|---|---|---|---|
| Super Agents and Confounders | arXiv, 2026-04-03 | 多数据集/多架构分析周围 agent 的正负影响；Shapley 归因；CIB 抑制有害上下文 | 部分，且是最强近邻之一 | 不是冻结模型的固定 K outside↔inside swap；未以 swap 的有符号输出响应训练代理选择器；不是 oracle—部署兑现率配对审计 |
| Selective Social-Interaction via Individual Importance | arXiv/MIRU 2025 | 学习邻居 importance，以 Gumbel-Softmax 选择人，报告精度和 FLOPs | 部分 | 是端到端可微剪枝，不是冻结预测器的反事实输出差分监督，也不比较 post-hoc oracle 与 realized gain |
| CausalAgents | ICLR 2023 / arXiv 2022 | 人工标注 causal/non-causal agents；删除 non-causal agents 后测试预测鲁棒性；多模型比较 | 部分 | 删除而非固定 K swap；目标是鲁棒性，不预测模型自身的 signed response，也不做部署选择收益核算 |
| Importance Is in Your Attention | CVPRW 2022 | 用预测模型注意力衡量周围 agent 对 ego 规划轨迹的重要性，在 nuPlan 上排序 | 部分 | importance 来自内部 attention；不学习 factual→swap 输出增量；无固定 K 边界交换和 oracle 兑现审计 |
| ASPILin | IROS 2025 | 用物理规则选择交互 agent，并以物理相关系数替换 attention，改善精度和计算量 | 部分 | 修改/重训模型；不是冻结黑盒预测器的 swap-response surrogate |
| M2I | CVPR 2022 | influencer/reactor 关系；reactor 预测条件于 influencer 的未来，可做改变 influencer 未来的反事实推理 | 部分 | 预测真实交通参与者的交互反应，不是“预测器因输入成员变化而产生的输出响应”，也不做固定预算选择 |
| FJMP | CVPR 2023 | 学习有向 influencer→reactor 图并做条件联合预测 | 部分 | 交互关系是模型内部结构；没有冻结模型、outside swap、oracle—realized 对照 |
| Interventional Behavior Prediction | arXiv 2022 | 把 ego 计划当 intervention，预测其他 agent 的响应分布 | 部分 | intervention 是 ego future plan，不是上下文 agent inclusion/swap；没有 agent-budget 选择 |
| Human Trajectory Prediction via Counterfactual Analysis | ICCV 2021 | 对环境/历史线索构造 counterfactual，使用 factual 与 counterfactual prediction 差异缓解环境偏差 | 部分 | 差分用于训练预测器去偏，不是冻结预测器的 swap 增量代理和选择策略 |
| Tracing the Influence of Predecessors | ICCVW 2023 | 学习邻居作为 predecessor 的概率，用其运动模式指导目标轨迹预测 | 部分 | 关系标签基于接近/运动模式并端到端改模型；非反事实 swap-response 标签 |
| Predicting Responses to a Robot's Future Motion | ICRA 2020 / arXiv 2019 | 预测行人对机器人候选未来动作的响应 | 部分 | action-conditioned behavioral response；不是输入集合变化对冻结预测器输出的响应 |
| CounterScene | arXiv 2026-03 | 识别关键 agent 并进行反事实轨迹干预，用于安全关键场景生成 | 部分 | 目标是对抗场景生成/闭环世界模型，不是固定 K motion-forecasting 输入选择或 oracle 兑现率 |

## 对研究主张的约束

可以主张（若完整 nuPlan 实验支持）：

1. 提出并验证“模型特定的 signed swap response”是否比距离、attention、静态 importance 更能预测可兑现收益。
2. 在固定 K 和相近时延条件下，把 oracle headroom、可执行收益、兑现率和失败机制放进同一配对审计。
3. 区分收益来自 Top-1 槽位/分数排序改变，还是同一槽位轨迹几何改变。

不应主张：

1. 首次做 agent importance / interaction selection。
2. 首次做 counterfactual response prediction。
3. 首次通过删除或扰动周围 agent 研究轨迹预测鲁棒性。
4. 仅凭“把已有模块组合起来”就宣称算法性原创。

## 建议的最小证伪实验

在投入完整训练前，先在开发集上冻结一个足够强的 Wayformer：

1. 对同一窗口枚举少量合法边界 swap，直接计算真实 signed response 标签；
2. 比较四类低成本预测量：距离规则、现有分数/attention、只预测标量收益、预测纵/横向 response 再导出收益；
3. vehicle-day 分组的 out-of-fold 评估，避免同日泄漏；
4. 同时报告 response 预测误差、swap 排序质量、真实 ADE/FDE 兑现收益和额外时延；
5. 若 response surrogate 不优于标量收益预测或简单规则，就放弃“方法贡献”，保留机制审计主线。

## 主要公开来源

访问时间均为 2026-10-20：

- Super Agents and Confounders（arXiv，论文页）：https://arxiv.org/abs/2604.03463
- Selective Social-Interaction（arXiv，论文页）：https://arxiv.org/abs/2506.18291
- CausalAgents（arXiv，论文页）：https://arxiv.org/abs/2207.03586
- Importance Is in Your Attention（CVF，论文页/PDF）：https://openaccess.thecvf.com/content/CVPR2022W/Precognition/html/Hazard_Importance_Is_in_Your_Attention_Agent_Importance_Prediction_for_Autonomous_CVPRW_2022_paper.html
- ASPILin（arXiv，论文页）：https://arxiv.org/abs/2405.13152
- M2I（CVF，论文 PDF）：https://openaccess.thecvf.com/content/CVPR2022/papers/Sun_M2I_From_Factored_Marginal_Trajectory_Prediction_to_Interactive_Prediction_CVPR_2022_paper.pdf
- FJMP（CVF，论文 PDF）：https://openaccess.thecvf.com/content/CVPR2023/papers/Rowe_FJMP_Factorized_Joint_Multi-Agent_Motion_Prediction_Over_Learned_Directed_Acyclic_CVPR_2023_paper.pdf
- Interventional Behavior Prediction（arXiv，论文页）：https://arxiv.org/abs/2204.08665
- Human Trajectory Prediction via Counterfactual Analysis（CVF，论文 PDF）：https://openaccess.thecvf.com/content/ICCV2021/papers/Chen_Human_Trajectory_Prediction_via_Counterfactual_Analysis_ICCV_2021_paper.pdf
- Tracing the Influence of Predecessors（CVF，论文页）：https://openaccess.thecvf.com/content/ICCV2023W/ROAD%2B%2B/html/Liu_Tracing_the_Influence_of_Predecessors_on_Trajectory_Prediction_ICCVW_2023_paper.html
- Predicting Responses to a Robot's Future Motion（arXiv，论文页）：https://arxiv.org/abs/1909.13486
- CounterScene（arXiv，论文页）：https://arxiv.org/abs/2603.21104

## 限制

这是截至检索日的定向查新，不是可证明穷尽的系统综述。当前结论应表述为“在记录的数据库、关键词和近邻引用链中未发现完全重合”，而不是绝对的“从未有人做过”。投稿前仍需再跑一次增量查新，尤其检查 2026 年下半年会议录与新 arXiv 版本。
