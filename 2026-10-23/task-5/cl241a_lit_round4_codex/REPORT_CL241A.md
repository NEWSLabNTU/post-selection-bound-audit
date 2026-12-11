# REPORT_CL241A｜第四轮文献检索

检索日期：2026-11-17。任务简报 SHA256 已核对为 `20bcc214009aff1f18f5f04245f56c136317f6133c2afe9d7f1f3fc327308e71`。共 24 张卡片：D2 7、D3 5、D4 4、D1 4、D5 4。只使用公开原文。卡片的“读过正文”指核对了所列方法与结果位置；并不表示复现结果。下文将**原文报告的数字**与**由表中数值计算的比例**分开。D3 的已有条目只摘录本轮从正文取得的可定位实现、消融或对照细节；未读取项目存档，不判定存档是否已有其中某条。

## 1｜方法卡片

### D2｜直接学习选择

#### D2-1 · Smart “Predict, then Optimize”
Adam N. Elmachtoub、Paul Grigas，*Management Science* 2022，DOI 10.1287/mnsc.2020.3922，[arXiv:1710.08005 正文](https://arxiv.org/pdf/1710.08005)。**读过正文**。
- **设定与可见信息：** 特征 (x) 映射到预测代价向量 (ĉ)；下游求解器固定，在已知可行域 (S) 中最小化线性代价。原文做最短路和投资组合；不是学习一个下游网络。
- **监督与目标：** 训练见真实代价向量 (c)。定义1（固定平局规则）的决策损失为 (c^T[w^*(ĉ)-w^*(c)])；定义3的 SPO+ 为 (max_{w∈S}(c-2ĉ)^Tw+2ĉ^Tw^*(c)-c^Tw^*(c))。单选可令 (w=e_a, c_a=-u_a)，这是本轮对有限动作的代数改写；原文可行域不统一限定候选数量。它把梯度集中在可能改变决策的竞争动作，而不是要求每个收益都拟合准确。
- **兑现与局限：** §6、图4/5 比较归一化决策损失：模型错设增强时，SPO+ 优于平方损失的情形更明显；不是每个设定都胜。原文的一致性条件涉及代价分布及其几何性质；没有重尾动作收益或本题式数百候选的直接实证。
- **迁移前提：** 每场景的可行动作及对应训练成本向量可对齐，并能在该动作集中求解最小代价。

#### D2-2 · Policy Learning With Observational Data
Susan Athey、Stefan Wager，*Econometrica* 2021，DOI 10.3982/ECTA15732，[arXiv:1702.02896 正文](https://arxiv.org/pdf/1702.02896)。**读过正文**。
- **设定与可见信息：** 给定协变量 (X)，从受限策略类选二元动作、每次选一；不是冻结预测器实验。原始数据只观察实际处理的结果。
- **监督与目标：** 式(18)的评分 (Γ̂_i) 由交叉拟合双重稳健估计生成；二元编码下最大化 (n^{-1}Σᵢ (2π(X_i)-1)Γ̂_i)。若两个方向的真实效用都已观察到，使用其差即可写出相应的全反馈目标；多动作自然形式为最大化 (Σᵢ u_i(π(X_i)))，这是本轮把目标改写成全反馈形式，不是论文实证。
- **兑现与局限：** §3 给相对策略类内最优的遗憾保证，不是与逐场景事后全知最优的兑现比。定理1除识别与复杂度条件外，明确要求一致次高斯噪声与有界处理效应，不提供重尾或数百动作泛化保证；效用原值仍可能使少数极端样本支配目标。
- **迁移前提：** 可提供可比较的训练效用，并固定决策时可见的特征与策略类。

#### D2-3 · The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis
James E. Smith、Robert L. Winkler，*Management Science* 2006，DOI 10.1287/MNSC.1050.0451，[出版信息](https://scholars.duke.edu/publication/798952)／[正文副本](https://gwern.net/doc/statistics/decision/2006-smith.pdf)。**读过正文**。
- **设定与可见信息：** 多方案选一；看带误差的价值估值及误差/先验模型，下游不训练。即使每个估值边际无偏，取最大后仍有条件乐观偏差。
- **监督与目标：** §2–3 从 (argmaxᵢ v̂ᵢ) 改为 (argmaxᵢ E[Vᵢ | v̂]（v̂ 为整个估值向量）)。§3.1 的独立正态特例为 m_i + τ_i²/(τ_i²+σ_i²)·(v̂_i−m_i)；原文另讨论相关误差。本轮代数推论：若所有候选使用相同单调收缩，在场景内不会改变排名，但会改变所报收益或过阈值的动作。
- **兑现与局限：** §2、图1/2 的等真值、独立正态估计误差例中，3 个候选的平均失望约 0.85σ，10 个约 1.54σ；不是学到的选择器在实测数据上的兑现比例。先验和误差结构不可靠时，没有原文给出的无条件修正保证。
- **迁移前提：** 能从独立或交叉拟合证据估计候选组间不同的先验、误差幅度或相关性。

#### D2-4 · SIMPLE: A Gradient Estimator for k-Subset Sampling
Kareem Ahmed、Zhe Zeng、Mathias Niepert、Guy Van den Broeck，ICLR 2023，[arXiv:2210.01941 正文](https://arxiv.org/pdf/2210.01941)。**读过正文**。
- **设定与可见信息：** 网络为 (n) 项出分，固定选 (k)；不是固定预测器上的专门实验。前向采样为恰好 (k) 个 1 的条件分布。
- **监督与目标：** §3，(pθ(z | Σⱼ zⱼ = k) ∝ exp(θᵀz))。前向用离散样本，反向以条件边际向量 (μ(θ)) 的 Jacobian 替代离散样本导数。式(8)反传近似为 ∇θL≈(∂θμ)∇zL；目标仍来自任务损失，不要求真实重要性标签。
- **兑现与局限：** 表2 Appearance、k=10：SIMPLE/SoftSub 的 MSE×100 为 2.35±0.28/2.48±0.10，precision×100 为 66.81±7.56/52.86±7.08；但表3 Aroma、k=15 的 MSE×100 为 3.20±0.04/2.52±0.07，SIMPLE 较差。§5.1 的合成例 n=10、k=5；未给数百重尾效用候选的 oracle 兑现结果，反向梯度仍有偏。
- **迁移前提：** 目标可通过下游对已选项传播梯度；单次合法交换需将整个交换对视为一项，或另保留进出约束。

#### D2-5 · Consistent Estimators for Learning to Defer to an Expert
Hussein Mozannar、David Sontag，ICML 2020，PMLR 119，arXiv:2006.01862，[会议正文](https://proceedings.mlr.press/v119/mozannar20b/mozannar20b.pdf)。**读过正文**。
- **设定与可见信息：** 输入 x，从 K 个类别加一个转交动作中选一；训练分类器与拒绝器，外部专家不训练。一般构造允许训练时看到完整动作成本向量 c，在线只看 x。
- **监督与目标：** §4、式(3)的通用代价敏感替代损失为 L(g,c)=−Σ_a(max_b c_b−c_a)log softmax(g)_a；命题1对应 argmin_a E[c_a|x] 的一致性。同节式(6)的分类转交特例是 −log p_y−1[m=y]log p_⊥，监督为真值 y 和专家答案 m。
- **兑现：** §6.1、表1 合成数据中，调过 α 的转交损失相对 Confidence 的准确率差为 +6.39 个百分点，95% 区间 [3.71,9.06]；这是调整版目标的实验，不是一般成本向量上的数百动作实验。
- **原文局限与证据边界：** §5 的受限函数类例子说明分别估置信度再比较可能不理想；一致性不等于有限样本必胜。目标按成本差加权，并不截断大成本；未报告重尾收益稳定性或连续效用 oracle 兑现率。
- **迁移前提：** 默认不修改也能作为一个有完整训练成本的动作，与其余动作共同学习。

#### D2-6 · Loss Functions for Top-k Error: Analysis and Insights
Maksim Lapin、Matthias Hein、Bernt Schiele，CVPR 2016，[arXiv:1512.00486 正文](https://arxiv.org/pdf/1512.00486)。**读过正文**。
- **设定与可见信息：** 多分类分数取前 k，类别数由数据集决定；训练分数模型，未采用冻结下游网络。输入为样本特征，监督只有正确类 y，而非完整动作收益。
- **监督与目标：** §2.3、式(6)/(7)，令 a_j=f_j−f_y、c=1−e_y，排序项为 (a+c)_[j]：L_α=max(0,k⁻¹Σ_{j≤k}(a+c)_[j])；L_β=k⁻¹Σ_{j≤k}max(0,(a+c)_[j])。k=1 是多分类 hinge；§2.2 分析 top-k 校准。
- **兑现与局限：** 表2 三类合成例中，平滑 SVM 的 top-1/top-2 准确率为 65.7/83.9，而 top-2 truncated entropy 为 58.4/96.1，显示优化 top-2 可牺牲 top-1。没有完整连续效用或重尾对照，正确类标签也没有保留输家代价大小。
- **迁移前提：** winner 分类目标与实际动作收益的关系足够明确，且训练损失的 k 与最终决策口径一致。

#### D2-7 · Cost-Sensitive Learning by Cost-Proportionate Example Weighting
Bianca Zadrozny、John Langford、Naoki Abe，ICDM 2003，DOI 10.1109/ICDM.2003.1250950，[IBM 书目](https://research.ibm.com/publications/cost-sensitive-learning-by-cost-proportionate-example-weighting)／[正文副本](https://hunch.net/~jl/projects/reductions/costing/finalICDM2003.pdf)。**读过正文**。
- **设定与可见信息：** 二选一，是否寄送；给分类器的是客户特征，训练时各样本的两动作利润差可构造，不依赖固定预测器。
- **监督与目标：** §2、§3.1 将标签设为利润较大的动作，权重设为 w=|u_1−u_0|。最小化 E[w·1(π(X)≠a*)] 等价于最小化期望决策遗憾；给框架直接传权重，或按成本比例变换分布后做分类；原文 Costing 采用拒绝采样，区别于有放回重采样。上述利润差等价式为本轮二元改写。
- **兑现与局限：** 表1 KDD-98 测试利润：Boosted NB 无权重 −1.36、有权重 14,489；C4.5 为 0→118。表2/§3.2.2 发现权重变化很大时，有放回重采样可能重复极端样本而过拟合，C4.5 的测试利润随抽样数增长反而下降。原文是权重异质的二元问题，不是数百动作下的实证。
- **迁移前提：** 对同场景一对动作能构造有单位意义的收益差，并以相同的可见信息比较这两个动作。

### D3｜对象排序与上下文裁剪

#### D3-1 · Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction
Yota Urano、Hiromu Taketsugu、Norimichi Ukita，2025，arXiv 预印本 [2506.18291v1](https://arxiv.org/html/2506.18291v1)。**读过正文**。
- **设定与可见信息：** JRDB 行人预测；先训练 Transformer 预测器，再训练 importance estimator，§3.3 明确采用分阶段训练。选择器看历史运动和 2D 框；推理按 0.5 重要性阈值保留邻人，数量可变，不是固定 K。
- **监督与目标：** §3.3–3.4 式(1)–(3)：未来轨迹 MSE 加负对数方差项，L = L_traj − α log(Var(s)+ε)，α=1；Gumbel–Softmax 前向离散取样、反向走软分数梯度。不需要邻人重要性的显式标签。
- **兑现：** 表1 原预测器 vs 学习裁剪 ADE 0.376→0.377、FDE 0.741→0.747；表2 在原预测器上逐人掩掉一个，事后取最好，ADE 0.376→0.314、FDE 0.741→0.589。两表动作集不同，因此不能把两表当作匹配分母计算兑现率。
- **原文局限：** §4.2、图4 去掉方差项后重要性塌缩，全留，FLOPs 1.49G→1.59G；带方差项为 1.37G。§6 将准确性未提高归因于方差最大化与轨迹目标的冲突；未给同 K 最近邻或联训/冻结正面对照。
- **迁移前提：** 能训练或读取基于候选遮罩的下游损失，并将变长阈值裁剪与固定名额下的动作规则区分。

#### D3-2 · Agent Prioritization for Autonomous Navigation
Khaled S. Refaat、Kai Ding、Natalia Ponomareva、Stéphane Ross，IROS 2019，[arXiv:1909.08792](https://arxiv.org/abs/1909.08792)／[作者版正文](https://khaledrefaat.com/iros.pdf)。**读过正文**。
- **设定与可见信息：** 外挂优先级排序服务于 AV 规划；对场景周围对象全排序，不把固定 K 裁剪后 ADE 当作主指标。§IV-A/B 输入含地图栅格、对象运动、可得的上一规划周期未来预测和计划中的 ego 轨迹所定义的距离、重叠时间等特征；混合模型拼接 CNN 分数与手工交互特征，并非只看对象历史。
- **监督与目标：** §III–IV：在真实日志的模拟重放中取规划器刹车和绕避的归因，对象按影响赋重要等级。§IV-A.1 成对 logistic 损失为 log(1+exp(s_j−s_i))（l_i>l_j；否则为0）；从同一规划迭代的不同等级组采样训练排序 GBDT，CNN 也比较逐点与成对监督。
- **兑现：** 表I 的 NDCG@1：启发式 0.4743、逐点 GBDT 0.7444、成对 GBDT 0.8792、成对 CNN+GBDT 0.9291；是归因标签排序分，不是轨迹误差增益。
- **原文局限：** §V 用树深与树数对照权衡排序质量和在线延迟，§VI 讨论进一步改进数据生成；目标由规划器行为定义。未报告固定预算下预测误差或替换 oracle 的兑现比例。
- **迁移前提：** 有与最终选取目标同向、可在同场景形成可比较序对的训练标签。

#### D3-3 · Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis
Luca Lusvarghi、Javier Gozalvez、Pablo Urbano Hidalgo，VTC 2026-Spring（作者上传版），[arXiv:2606.10688 正文](https://arxiv.org/pdf/2606.10688)。**读过正文**。
- **设定与可见信息：** §II.A 在 SUMO 交通仿真中使用由 CARLA Town01 导入的 T 形路口地图，Autoware 规划器分别见空场景与单对象场景；固定规划器制标签，无固定 K。输入含 ego 状态/目标、对象类别/尺寸/运动、未来路径和路口编码；实验对象未来 10 秒由推进 SUMO 获得，是仿真真值，不是仅由历史估计的未来。
- **监督与目标：** §II.B、III.B：对象标签为两条**规划输出**的平均点距 ADE_n = (1/T) Σ_t‖ψ_with(t) − ψ_empty(t)‖；不是到未来真值的误差差。用 LightGBM 回归，RMSE 早停；正文把 ADE_n>0 视为相关。
- **兑现：** §III.B 测试集 RMSE 0.5 m、R² 0.79；图3/4 在同一自车条件下，一个左转来车引起 6.1 m 规划变化，一个停车让行对象为 0 m。不是预测准确性提升或 oracle 兑现。
- **原文局限：** 在限定路口、对象和模拟条件演示；逐对象效应由空场景的对照构造，不测多对象在固定预算中的联合作用。
- **迁移前提：** 能取得可靠的对象未来/意图与下游反事实输出，并区分输出敏感度和准确性增益。

#### D3-4 · ScePT: Scene-Consistent, Policy-Based Trajectory Predictions for Planning
Yuxiao Chen、Boris Ivanovic、Marco Pavone，CVPR 2022，[arXiv:2206.13387](https://arxiv.org/abs/2206.13387)／[arXiv 正文](https://arxiv.org/pdf/2206.13387)。**读过正文**。
- **设定与可见信息：** 构建可交互场景图，用图划分形成有最大大小的 clique，在 clique 内联合预测，不是训练外挂对象 selector。§3.1、式(1) 用恒速外推下的最小未来距离构图，再用 Louvain 分组；预测使用历史及场景编码。
- **监督与目标：** §3.1 固定上限划分图；§3.4 轨迹模型通过未来真值、场景一致性损失及式(4)的 CVaR 训练。没有逐对象价值监督；可学习的是 clique 内预测，不是划分排序。
- **兑现与局限：** §4.5、表7 最大 clique 为 2/4/6 时，4 秒 FDE 为 2.68/2.58/2.90；表6 流距离构图为 2.58，当前距离构图为 2.71。§4.2 的 UCY 结果暴露跨 clique 交互遗漏；联合潜变量空间随 clique 大小指数增长。无学习对象选择器或对象 oracle。
- **迁移前提：** 允许用交互结构替代简单距离做分组，并把分组预算与固定单目标邻居名额区分。

#### D3-5 · SRA: Spatial Reasoning Adapter via Evolving Social Interaction Graphs for Trajectory Prediction
Jaewoo Jeong、Seonkyu Song、Hyeonwoo Park、Jegyeong Cho、Yujin Bae、Giwon Lee、Daehee Park、Kuk-Jin Yoon，2026 预印本，[arXiv:2611.10506v1 正文](https://arxiv.org/html/2611.10506v1)。**读过正文**。
- **设定与可见信息：** 每个逆生成步固定选 5 个邻人；NBA 场景共 11 个 agent，输出模态数 K=20 是另一预算。图网络看主模型预测的干净未来轨迹、不确定性和节点表示。MID/MoFlow 联训；附录算法3的 LED 冻结核心 Φ，但更新初始化器 ψ 和图模块 G，因此不是完全冻结预测器。
- **监督与目标：** §3.3、式(3)/(4)：s_ij=〈W_q u_i,W_k u_j〉/√d_s+MLP(几何摘要)，u_i=W_u[预测轨迹,σ]；几何含平均/波动相对位置、最小未来距离及航向差。式(12) L_σ=½E[log σ²+‖r‖²/σ²]，残差目标停止梯度；总目标 L_gen+0.01L_σ，没有重要性标签。
- **兑现：** §5.3、表4 NBA，同取 5 个邻人，按平均预测未来距离选取→学习几何+语义排序的 best-of-20 ADE/FDE：MID 0.963/1.367→0.957/1.346；LED 0.780/1.182→0.778/1.161；MoFlow 0.701/0.881→0.695/0.870。该距离基线不是当前距离最近邻；没有对象选择 oracle。
- **原文局限：** §5.3 不带不确定性的稀疏图在九个数据集/主模型组合中四个改善、五个变差；附录H说明适配依赖主模型训练方式和预测质量。
- **迁移前提：** 能读取主模型的未来预测及不确定性，且允许其论文所需的主模型相关训练。

**指定线索核验：** [Zenodo 23266553](https://zenodo.org/records/23266553) 记录页与公开元数据端点本轮均未能取回；不能确认正文已经公开，也未采用题名推断方法或数据。已核卡片中，未找到相同预测器、候选池、固定 K 下，联训与冻结外挂的直接消融。

### D4｜误差是否可预测

#### D4-1 · SmartRefine: A Scenario-Adaptive Refinement Framework for Efficient Motion Prediction
Yang Zhou、Hao Shao、Letian Wang、Steven L. Waslander、Hongsheng Li、Yu Liu，CVPR 2024，[arXiv:2403.11492 正文](https://arxiv.org/html/2403.11492)。**读过正文**。
- **设定与可见信息：** 已预测轨迹与嵌入、沿预测轨迹自适应取的地图/场景片段；可不修、修一次或多次。在多个 backbone 上对照，原文未建立统一的“所有主干权重冻结”对照。
- **监督与目标：** §3.2.4 式(1)从训练时各步真值误差 d_i 得标签 q_i=(d_max−d_i)/(d_max−d_min)；GRU/MLP 读轨迹嵌入预测 q_i。§3.3 的质量项是各迭代 |q̂_i−q_i| 平均，轨迹项是最近真值模态的 Laplace NLL，另有模态分类交叉熵；子模块直接输出坐标残余偏移。
- **兑现与局限：** 表3 Argoverse 2 测试 QCNet(no ref) 加模块后三列（minFDE/minADE/MR）1.29/0.65/0.16→1.24/0.64/0.15。图2比较固定/自适应次数；§4 说明边际改进会趋缓。未单独测已冻结模型残差向量的方向准确率。
- **迁移前提：** 决策时能看到初始预测及有关场景表示，而非只看运动摘要。

#### D4-2 · R-Pred: Two-Stage Motion Prediction Via Tube-Query Attention-Based Trajectory Refinement
Sehwan Choi、Jungho Kim、Junyong Yun、Jun Won Choi，ICCV 2023，[arXiv:2211.08609 正文](https://arxiv.org/html/2211.08609)。**读过正文**。
- **设定与可见信息：** 提议网络给多个初始轨迹；第二阶段看轨迹周围的局部地图/对象及不同提议之间交互。对象不是从固定 K 替换，§4.4 明确从随机初始化端到端训练。
- **监督与目标：** §4 的式(8)以两个提议在预测窗的最短同步距离筛交互，另先按置信度阈值筛；§4.4 总损失是提议和细化两阶段的 Laplace NLL + 模态交叉熵的加权和，回归只用 ADE 最小的真值匹配模态。
- **兑现与局限：** §5.1 表2 的 nuScenes ITPNet baseline→R-Pred：minADE_5 由 1.29 降到 1.19，minFDE_5 由 2.58 到 2.28；不是 Top-1 signed direction，也不是独立评估冻结残差的实验。
- **迁移前提：** 初始预测可读，且提议附近的局部上下文在决策时可构造。

#### D4-3 · Task-Relevant Failure Detection for Trajectory Predictors in Autonomous Vehicles
Alec Farid、Sushant Veer、Boris Ivanovic、Karen Leung、Marco Pavone，CoRL 2022（PMLR 2023），[arXiv:2207.12380](https://arxiv.org/abs/2207.12380)／[正文](https://proceedings.mlr.press/v205/farid23a/farid23a.pdf)。**读过正文**。
- **设定与可见信息：** 给既有预测器配监测器；不重训预测器；输出报警/不报警，无对象名额。输入有预测分布、规划代价与运行中观察到的轨迹；检测时间点允许用已发生的部分未来，所以不是预测发出前的纯历史残差预测。
- **监督与目标：** §4 将已见部分的实际轨迹用规划代价评分，与预测样本导出的代价分位比较（QAD）；基于假设检验和校准，不训练方向回归器。评价标签由人工观察真实/预测轨迹生成，不使用规划代价或预测似然；§5.1 的正例仅占 3.5%，作者说明类别不平衡影响 FPR/FNR。
- **兑现与局限：** 表1 AUROC 0.946±0.002，PDT 0.932±0.005、Likelihood 0.693±0.006；§4.3 说明不能同时强保证 FPR 和 FNR。它检测下游任务相关失败，不输出偏左/偏右或超前/滞后的符号。
- **迁移前提：** 可以取得预测分布及相关联的下游代价，并允许等待部分真实观测。

#### D4-4 · Greedy Function Approximation: A Gradient Boosting Machine
Jerome H. Friedman，*Annals of Statistics* 2001，DOI 10.1214/aos/1013203451，[正文副本](https://www.cse.iitb.ac.in/~soumen/readings/papers/Friedman1999GreedyFuncApprox.pdf)。**读过正文**（链接为 1999 作者稿，下述定位随该稿）。
- **设定与可见信息：** 每一步把前一预测函数当作固定项，用相同的 X 拟合增量；无固定候选名额。
- **监督与目标：** §4.1、算法2，平方损失的负梯度是 r_i=Y_i−F_(m−1)(X_i)，对 r 拟合后加到已有函数。平方损失的总体最优 f*(X)=E[Y|X]（本轮按条件风险推导），故 E[Y−f*(X)|X]=0；若新增信息 Z，则 E[Y−f*(X)|X,Z]=E[Y|X,Z]−E[Y|X]，可能非零但不保证非零（本轮条件期望恒等式）；这只约束条件均值，不保证方向符号、分位数或绝对误差不可预测，也不适用于任意现实模型或任意损失。
- **兑现与局限：** 原文报告模拟及真实数据的 boosting 对照，而非已校准冻结轨迹模型的误差方向；§4 对长尾另给 LAD/Huber 类目标。若现有模型没有达到条件均值最优，同一 X 仍可能留下可学习残差。
- **迁移前提：** 问题必须先指定所说的残差统计量、信息集以及基模型对应的最优损失口径。

### D1｜冻结语言模型的上下文选择

#### D1-1 · Learning To Retrieve Prompts for In-Context Learning（EPR）
Ohad Rubin、Jonathan Herzig、Jonathan Berant，NAACL 2022，DOI 10.18653/v1/2022.naacl-main.191，[arXiv:2112.08633](https://arxiv.org/abs/2112.08633)／[正文](https://aclanthology.org/2022.naacl-main.191.pdf)。**读过正文**。
- **设定与可见信息：** scoring 和 inference LM 都不训练，只训练稠密检索器；在线输入测试问题与可检索训练样例，不能看测试金标。训练每题先用金标输出进行 BM25 检索取得 50 个候选，取评分前/后各 5 个作正负例。表4单独报告单例和填满上下文两种协议。
- **监督与目标：** §3、§4.2：冻结 LM 看测试形式的输入与候选示例，训练时用金标输出的条件概率给候选排序；式(1)训练双编码器：−log[exp sim(x,e⁺)/(exp sim(x,e⁺)+Σ_e⁻exp sim(x,e⁻))]，含批内负例。
- **兑现：** 表4 BREAK 单例 LF-EM：BM25 15.2、EPR 23.0、LM-Oracle 33.3、AnyCorrect-Oracle 53.6。由原值计算，EPR 对 BM25 的增量是相对 LM-Oracle 差距的 43.1%，相对 AnyCorrect-Oracle 的 20.3%；两个 oracle 不同，且其金标候选筛选与在线检索不同，这两个比例只是表内数字的描述性比值，不是匹配动作池的兑现率。表5 的跨 LM 应用中，GPT-3 推理在 MTop 以 BM25 为 52.5、EPR 为 62.6。
- **原文局限：** §4.2/4.4 的 LM-Oracle 用金标文字先筛候选再由 LM 排，不是所有组合的穷举上界；单例与 fill-context 不是同一动作预算。
- **迁移前提：** 训练时能用固定下游模型给候选打分，推理时有不看未来真值的候选特征。

#### D1-2 · Learning to Retrieve In-Context Examples for Large Language Models（LLM-R）
Liang Wang、Nan Yang、Furu Wei，EACL 2024，DOI 10.18653/v1/2024.eacl-long.105，[arXiv:2307.07164](https://arxiv.org/abs/2307.07164)／[正文](https://aclanthology.org/2024.eacl-long.105.pdf)。**读过正文**。
- **设定与可见信息：** 冻结 LLM 的反馈监督 cross-encoder 奖励模型，推理只用双编码检索器根据输入与候选示例打分；§5.1 的池跨数据集约 630 万条，附录A每题重排前 100 条，测试选 8 个示例并按 1,024 tokens 截断，不枚举组合。
- **监督与目标：** §4.1–4.3：真值输出似然给候选相对顺序，reward model 同时可见真值标签，学习排序；式(3) L_retriever=αL_cont+L_KL，KL 在 hard negatives 上对齐奖励模型与检索器分布，α=0.2（表7），迭代挖掘负例。部署不让选择器看标签。
- **兑现与局限：** 表1 跨任务均值两轮 66.5，BM25 61.3、EPR 重实现 63.5；第三轮 66.4。表2 同为一轮时，完整模型 65.7，去奖励模型 64.9、用原始 LLM 分数作蒸馏 65.2、奖励模型看不到真值标签 63.8。§6.1 指出不同实例的原始 LLM 分数尺度不一致，使其不适合作为直接 KL 教师；无同池事后最优比，继续迭代也不单调改进。
- **迁移前提：** 训练反馈可离线计算，并能把只在训练可见的教师信息蒸馏到在线检索器。

#### D1-3 · REPLUG: Retrieval-Augmented Black-Box Language Models
Weijia Shi 等，NAACL 2024，DOI 10.18653/v1/2024.naacl-long.463，[arXiv:2301.12652](https://arxiv.org/abs/2301.12652)／[正文](https://aclanthology.org/2024.naacl-long.463.pdf)。**读过正文**。
- **设定与可见信息：** LM 冻结；检索器只看文档和输入上下文。每篇入选文档分别拼接运行 LM，按检索分数加权输出概率，不把 top-k 文档一起拼成一条上下文来建模其交互。§5.1 训练取前 20 篇，§6.1 推理取前 10 篇。
- **监督与目标：** §4.1–4.3，以冻结 LM 对真实后续词串的概率构造教师分布 Q(d|x,y)∝exp(P_LM(y|d,x)/β)，检索分布 P_R∝exp(s(x,d)/γ)，目标 KL(Q‖P_R)；此处按原文显示公式写概率 P_LM，没有自行改成 log P_LM。没有人工文档相关度。
- **兑现与局限：** 表1 GPT-3 175B 的 BPB（越低越好）由 0.80 降到 REPLUG 0.77、REPLUG LSR 0.75；不是事后 oracle。§3.2/4.4 的逐文档前向与索引刷新有计算成本，无法由该表推断一次多对象交换的作用。
- **迁移前提：** 训练可负担逐候选下游评分，且可用连续可比较的分数生成教师排序。

#### D1-4 · Data Curation Alone Can Stabilize In-context Learning
Ting-Yun Chang、Robin Jia，ACL 2023，DOI 10.18653/v1/2023.acl-long.452，arXiv:2212.10378，[会议正文](https://aclanthology.org/2023.acl-long.452.pdf)。**读过正文**。
- **设定与可见信息：** 冻结 GPT-J 6B / OPT 13B；从约 1,000 个训练示例（Scicite 为 999）选一个所有测试输入共用的 20 例稳定子集，再抽取 3/4-shot prompt。datamodel 特征是示例身份及其位置，不是语义编码或每个新输入的状态。
- **监督与目标：** §3.2、式(2)/(3)：每个开发样例 x 拟合 g_x(Z)=b+Σ_j w_x(id(z_j),j)，以 MSE 逼近冻结 LM 的金标 logit margin f_x(Z)；式(4)按各开发样例和位置上正权重的次数给示例打分，非直接平均权重。附录A.4先共享训练，再按 prompt 标签模式分别微调 datamodel。
- **兑现：** 表6 未见过的示例组合上，预测 margin 的 Pearson 相关：GPT-J 的 SST2/AGNews 为 0.962/0.891，OPT 为 0.930/0.840；不是 R²。表1 五任务平均准确率，All→Datamodels：GPT-J 65.2→72.4，OPT 63.8→69.1；无 oracle。
- **原文局限：** §5.1 单例重要性不能直接外推多例 prompt；标签模式强烈影响输出，附录A.4需分模式训练。其可加性是条件化代理的经验近似，不是无条件可加定理。
- **迁移前提：** 能以固定模型的组合反馈拟合候选身份效应，并明确该论文共享子集与逐场景选择的区别。

### D5｜事后最优差距的校准

#### D5-1 · How Much Can Best-of-N Help a World Action Model? Measuring Selectable Headroom and Realizing It in Closed Loop
Haojia Gao、Yue Cao、Yumin Liu、Haohua Que、Mingkai Liu、Guanqiu Guo、Zhuo Zou、Bokui Chen、Xueqian Wang，2026，预印本 [arXiv:2610.37196 正文](https://arxiv.org/html/2610.37196)。**读过正文**。
- **设定与可见信息：** 固定已训练的机器人 world-action policy，在同一决策点分支；原生候选有 16 项的设置，结构化 oracle 有策略本身加六个轴向偏移的设置，实际 fail-gated ranker 有十二个偏移。门看当前策略的内部表征来预测失败，排序器读候选条件化的想象未来表征。
- **监督与目标：** §3 的单次 oracle 对每列结果算 max_c Y_cj − mean_c Y_cj。留出 oracle 在若干重复 continuation 上选动作，在独立的 continuation 上重新算相对同列均值的增量；附录 C 给出按列独立置换候选标签的零参照：它保持单次 oracle 不变，而消除可跨重复使用的候选身份信号。附录G的 fail gate 是 L2 正则 logistic 分类；排序器以候选组内居中的特征/目标做 dual ridge（平方误差 + L2）。
- **兑现：** 表2 E5 对三模型的留出/单次 oracle 比例 0.134 [0.024, 0.260]；E5+ Cosmos 17 次重复的同样本比 0.519 [0.433, 0.648]，用 8–9 次选、留出评估的比 0.224 [0.089, 0.367]。表1 E9 同一门下，学到的排序 +2.0 [0.7,3.4] 个成功率百分点，随机偏移 −1.9 [−3.5,−0.3]。这里不跨 E5/E9 拼算兑现比例。
- **原文局限：** 表2 原 ridge 加弃权的 E7→E6 没学到偏离策略；§7 说明外推与重复模拟条件有关。这里的零参照用于**随机延续**，不是跨驾驶场景置换未来。
- **迁移前提：** 能构造保持同一候选集、却在选择和评分之间提供独立重复结果的对照，或明确使用的是不同的零参照。

#### D5-2 · On the Effect of Training Data Selection in Automated Algorithm Selection
Erdem Kuş、Özgür Akgün、Nguyen Dang、Lars Kotthoff、Ian Miguel，CP 2026，DOI 10.4230/LIPIcs.CP.2026.38，[正文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.38/LIPIcs.CP.2026.38.html)。**读过正文**。
- **设定与可见信息：** 给定实例特征，从固定求解器组合中选一个，求解器不训练；§4、表2 的 16 个 ASLib 组合各有 2–31 个算法，每次选一；训练可用各实例、各求解器的实测运行时间或部分标签。
- **监督与目标：** §2–3 比较多类/成对分类和成对/独立回归；随机森林回归以平方误差拟合性能。每个实例的最优求解器是 VBS；SBS 为全实例共用的单一求解器。评价以 (PAR10_sel−PAR10_VBS)/(PAR10_SBS−PAR10_VBS) 归一化，VBS=0、SBS=1。
- **兑现与局限：** §5、图1：全标签被动设置中回归方法总体较强、多类分类较弱，在主动获取训练样本时多类分类可追平较强被动方法；该结果不支持排序/分类普遍胜过回归。作者指出成对分类主动采样可能被 timeout 主导（表3/4 的实例）。SBS 是有决策含义的基线，不是候选与标签脱钩的安慰剂。
- **迁移前提：** 各候选在同一组上下文中以同一损失计量，并为比值明确指定一致的 oracle 和基线。

#### D5-3 · Large-scale discriminative language model reranking for voice-search
Preethi Jyothi、Leif Johnson、Ciprian Chelba、Brian Strope，NAACL-HLT 2012 Workshop on the Future of Language Modeling for HLT，ACL Anthology [W12-2706 正文](https://aclanthology.org/W12-2706.pdf)（官方记录 DOI 栏为空，未核得 arXiv，故保留会议文献标识）。**读过正文**。
- **设定与可见信息：** 第一遍语音识别形成固定 N-best 列表，第二遍看词 n-gram 及识别打分，选择一个转录，不训练原声学模型。图4 随 N 改变 oracle，约 N=100 后曲线趋平。
- **监督与目标：** §2–3，训练参考是强识别器经置信度过滤的伪转录，用较弱声学模型生成候选错误；评估用人工转录。列表内低编辑距离结果作 oracle，感知机作 w←w+φ(y_oracle)−φ(y_hat)（算法1的更新改写）。图4 的 WER oracle 和按句匹配 oracle 是不同目标。
- **兑现与局限：** 表4 强声学模型 voice-search-test，WER 14.9→14.3（ML-3gram 14.6）；弱声学模型测试 39.1→34.2（ML-3gram 36.7）。§3.3 把弱到强迁移缩水的一部分归因于口语/书面转录归一化不一致。同表没有以完全相同评分口径报告可直接相除的 oracle 差距。
- **迁移前提：** 可对同一候选池按同一评价口径比较列表深度与 oracle/实际选择。

#### D5-4 · Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features
Lu Bowen，2025 预印本，[arXiv:2511.00126v1 正文](https://arxiv.org/html/2511.00126)。**读过正文**。
- **设定与可见信息：** 预先训练 GameFormer、LSTM–KF、Transformer 三个专家并缓存预测，再逐样本选一；未报告专家与门联训。nuPlan-mini 验证集 1,287 例。门读 36 维 meta-features，包括 MC-dropout 不确定性、输入扰动稳定性和物理约束违反；另比较仅几何特征的门。
- **监督与目标：** Methodology / Hybrid Gating 与附录A，按专家真实 FDE 比较生成成对监督，采用 RankNet。论文未列完整代数式；标准二元写法为 −t_ij log σ(s_i−s_j)−(1−t_ij)log[1−σ(s_i−s_j)]，t_ij=1[FDE_i<FDE_j]（本轮等价表达，非原文编号公式）。模糊样本另可交给 LLM supervisor。
- **兑现：** 表2 三专家池的 ORR=(FDE_GameFormer−FDE_gate)/(FDE_GameFormer−FDE_oracle)：几何 MLP 2.1%、meta-features FDE 回归 −2.5%、meta-features 分类 41.8%、排序 49.6%、加 LLM 57.8%；正文三专家基线/全方法/oracle FDE 为 2.835/2.567/2.371 m。
- **原文局限及核对注：** 作者讨论 meta-features 的额外计算成本和有限规模验证；只比较三个专家，不是对象子集。正文讨论把几何门写作 ≤1.7%，与表2的 2.1% 不一致；附录两专家表另有 ORR 算术不一致，本卡只采用表2三专家口径，不合并两专家结果。
- **迁移前提：** 能读取各候选所对应模型的输出与内部稳定性信号，而非只有几何历史摘要。

## 2｜迁移相关性排序

### D2

| 排名 | 卡片 | 理由 |
|---:|---|---|
| 1 | D2-5 Learning to Defer | 通用成本向量损失直接学习最小条件期望成本动作，并可纳入默认不修改。 |
| 2 | D2-1 SPO+ | 用真实决策代价训练替代目标，固定单选可用统一的可行域表达。 |
| 3 | D2-7 Cost-Proportionate Weighting | 二动作利润差直接转成分类权重，并有高异质权重下失败的实证。 |
| 4 | D2-2 策略福利最大化 | 全反馈改写可直接最大化效用，但原文是二元策略类与次高斯条件下的保证。 |
| 5 | D2-3 Optimizer’s Curse | 直接解释选最大后的乐观偏差，差异化先验/误差收缩可改变动作排名。 |
| 6 | D2-4 SIMPLE | 固定基数采样给出具体反传机制，但依赖下游任务梯度且不保证胜过其他替代方法。 |
| 7 | D2-6 Top-k loss | 提供排序截断目标，但仅监督类别身份，缺少动作收益幅度。 |

### D3

| 排名 | 卡片 | 理由 |
|---:|---|---|
| 1 | D3-1 Selective Social-Interaction | 最接近先训练预测器再外接对象选择，并同时报告学习裁剪与逐人删除 oracle 的差距。 |
| 2 | D3-5 SRA | 给出同取五邻人的学习排序对距离排序实数对照，但需预测未来表示且主模型并非完全冻结。 |
| 3 | D3-2 Agent Prioritization | 同场景成对监督优于逐点监督的对照明确，标签与特征依赖规划器。 |
| 4 | D3-3 Self-Supervised Relevance | 反事实输出蒸馏直接绑定下游模型，但实验使用仿真未来真值且目标不是准确性。 |
| 5 | D3-4 ScePT | 明确对照交互距离与分组容量，但选择机制是规则图划分，学习发生在联合预测器中。 |

## 3｜两句话的事实结论

(a) **没找到**：本轮已核正文中，没有工作同时满足冻结轨迹预测器、同一固定对象名额和学到选择器兑现可观同池 oracle 空间，D3-1 名额可变且 oracle 动作集不同，D3-5 仅部分冻结且没有对象 oracle，D5-4 则是在三个预测器之间选一。  
(b) **找到**：D5-1 用重复 continuation、留出评分和按列置换候选身份的零参照校准 best-of-N oracle，而 D5-2 的 SBS/VBS 标准化本身不是安慰剂。
