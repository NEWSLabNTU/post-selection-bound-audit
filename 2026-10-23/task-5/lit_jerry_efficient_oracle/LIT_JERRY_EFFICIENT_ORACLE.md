# 不逐个替换也能估计 oracle？——针对 Jerry 组会意见的文献检索

日期：2026-11-10。来源：只用 web search / fetch，每篇引用都打开过 arXiv、出版方或会议页面。
标注：**[核实]** 表示原页面上确认过；**[记忆]** 表示页面未确认、凭记忆；**[推断]** 表示我的推理，供挑战。
已知背景（本次不重复核实，也不列入参考文献）：CausalAgents、Beyond Accuracy（NeurIPS 2026 D&B）、You Mostly Walk Alone（Makansi et al., ICLR 2022）、Selective Social-Interaction（MIRU 2025）、Super Agents and Confounders（arXiv 2604.03463）、ASlib 式 oracle 与可部署方法的对比。

---

## 结论摘要

1. 在 XAI、机制可解释性和数据归因里，“不逐个重跑也能估计删除/替换效应”已经是成熟方向：Shapley 采样、一阶梯度近似、随机消融回归代理、摊销解释器、bandit 式 top-k 识别。所以**近似方法本身撑不起方法新意**。可能成为新意的是：拿精确穷举真值去评测这些近似方法，场景是轨迹预测的输入选择，并用于 oracle 与可部署策略的差距审计。本次检索范围内没有找到做过这件事的轨迹预测工作。[推断；只限本次检索范围]
2. **单动作 oracle 能省的算力很少。** FastSHAP 论文报告：在其表格数据实验中，原始 KernelSHAP 要 1,200–2,000 次评估，paired 版要 250–1,000 次，才能达到 FastSHAP 的精度 [核实]。这和我们每窗 378 次精确穷举是同一量级，甚至更多。而且 Shapley 值估计的是平均边际贡献，和我们要的“单动作最优误差改善”不是同一个量；改用 Shapley 等于换了研究问题。[推断]
3. **均匀随机抽动作找不到精确最优。** 抽 m 个动作时，命中唯一最优的概率只有 m/378；要 90% 命中需要约 340 次。真正能省算力的只有利用结构的方法（一阶梯度筛选、加性/低秩分解、局部回归代理），而且候选必须再做真实前向验证。[推断；算术]
4. **一阶（Taylor / gradient × 差值）近似和穷举 oracle 只有中等秩一致性。** Molchanov 等的 Taylor 准则与“逐个移除”oracle 的 Spearman 在逐层比较时为 0.58–0.81；跨层、未归一化时降到 0.02–0.37 [核实]。AtP 报告 softmax 注意力饱和、直接/间接效应相互抵消会造成大量假阴性 [核实]。我们的 minADE/minFDE 对多个模态取最小值，不光滑，风险只会更大。[推断]
5. **Attention 不是可信的代理。** Hazard 等在 nuPlan 上用移除实验验证注意力式 agent importance：对注意力最高的 agent，注意力与“预测误差变化”的 Pearson 只有 0.228（R² 0.016）。[核实]
6. **多 swap 的建议做法**（2 个动作约 3.4 万种）：以精确单动作结果为第一层，做 greedy/beam 搜索，每层约 378 次前向。再随机抽一个窗口子集做 2-swap 穷举，作为校准集，估计搜索缺口的分布和置信区间。全量结果报告为“经过真实前向验证的下界”。这一部分最接近“统计问题”：用小样本的精确真值，给廉价方法的误差定界。[推断]
7. **Jerry 可能指的工作，前三猜测**：① Shapley 采样族（Makansi 等已用于轨迹预测）；② 随机消融 + 线性回归代理（Datamodels / ContextCite）；③ best-arm / top-k 识别（Sequential Halving、SHAP@k）。三者都是推断，口头问他一句最省事。
8. **主要风险。** 一是 agent 之间有交互（非加性、互补对），greedy 和加性代理会系统性漏掉真正最优的组合，于是多 swap headroom 被低估。二是“高效估计器”如果越做越大，会挤占主问题的时间；主问题仍然是 history-only 策略能否兑现 headroom。

---

## 方法族与精度证据

### 0. 统一框架
- **Explaining by Removing**（Covert, Lundberg, Lee, JMLR 2021）：把 26 种方法（SHAP、LIME、permutation test 等）统一到三个维度：如何移除、解释哪种模型行为、如何汇总 [核实]。可以借它在论文里给自己定位：移除方式是“删除，或替换为截断外的 agent”；被解释的行为是对 GT 的误差；汇总方式是 **max（oracle）和 min（worst-case）**，而不是平均（Shapley）。[推断]

### 1. Shapley 采样（Monte Carlo / permutation / KernelSHAP）
- **Improving KernelSHAP**（Covert & Lee, AISTATS 2021）：原版 KernelSHAP 偏差增加可以忽略，但方差显著更低。论文给出收敛检测、不确定度估计和方差缩减方法。[核实]
- **Leverage SHAP**（Musco & Witter, ICLR 2025）：用 O(n log n) 次模型评估得到可证明精确的 Shapley 估计（精确计算需要 O(2^n) 次）。与 SHAP 库里优化过的 KernelSHAP 相比，误差约降 50%。[核实]
- **精度证据的一个共同问题**：很多工作的“真值”是跑到收敛的 KernelSHAP，并不是精确值（FastSHAP 就是这样）[核实]。我们手里有每个动作的精确真值，这个条件很少见。[推断]
- **对我们的适用性**：估计量对不上（平均贡献 ≠ 最优动作），而且样本量和穷举 378 次同一量级。不建议当作 oracle 的替代。[推断]

### 2. 一阶近似（gradient × 输入差值 / Taylor / attribution patching）
- **Molchanov et al., ICLR 2017**：用 Taylor 一阶展开近似“移除一个 feature map 后损失的变化”，并与逐个移除的 oracle 比较。
  - 逐层 Spearman：0.58–0.81。
  - 跨层且未归一化：0.02–0.37。
  - 跨层且做 ℓ2 归一化：0.55–0.78。
  - [核实]
- **AtP\***（Kramár et al., Google DeepMind, arXiv 2024）：attribution patching（AtP）用梯度近似“逐个 activation patching”。论文指出两类假阴性：
  - attention softmax 饱和；
  - 直接效应与间接效应相互抵消。
  - AtP\* 的对应修正：QK fix（代价少于两次前向）和 GradDrop。论文还给出剩余假阴性概率的上界。
  - 评测协议：按 AtP 分数从高到低逐个用真实 patching 验证，统计找到真 top-x 需要多少次前向，并与知道真实排序的 oracle 对比。
  - [核实]
- **对我们的适用性**：AutoBot 每窗做 1 次前向 + 1 次反向，就能给全部 378 个动作打近似分。
  - swap 的分数：∇_{e_o} L · (e_i − e_o)，其中 e 是单 agent 编码后的嵌入。
  - 删除的分数：对 agent mask 求梯度。
  - AtP 的评测协议可以直接搬过来用。
  - 风险：多模态取 min 不光滑；softmax 饱和；替换是大幅度的离散变化，不是无穷小扰动。
  - [推断]

### 3. Influence functions / TracIn（训练数据归因，旁证）
- **Koh & Liang, ICML 2017**：用 influence function 把预测追溯到训练点。“不重训就近似上调或移除某个训练点的影响”这一表述来自 [记忆]；题目和会议 [核实]。
- **Basu, Pope, Feizi, ICLR 2021**：与 leave-one-out 重训真值相比的 Pearson / Spearman：
  - 小 CNN（MNIST）：0.95 / 0.87；
  - ResNet-50（MNIST）：0.24 / 0.22；
  - ResNet-18（CIFAR-100）：0.15 / 0.11。
  - 精度随深度、宽度增加而下降，并依赖 weight decay。
  - [核实]
- **TracIn**（Pruthi et al., NeurIPS 2020）：一阶方法，沿训练检查点追踪训练样本的影响 [核实]；“对检查点上的梯度点积求和”这一具体形式来自 [记忆]。
- **对我们的适用性**：这一族的对象是训练集，不是推理时的输入，不建议采用。只作为“一阶近似在深网中很脆弱”的旁证。[推断]

### 4. Attention 作为代理（反面证据）
- **Attention is not Explanation**（Jain & Wallace, NAACL 2019）：注意力权重常与 gradient 类重要性不一致；完全不同的注意力分布可以给出等价的预测。[核实]
- **Hazard et al., CVPRW 2022**（轨迹预测，nuPlan，2,000 个验证样本）：
  - 注意力最高的 agent：注意力与“删除后 ego 预测轨迹变化”的 Pearson 0.477（R² 0.128）；与“误差变化”的 Pearson 0.228（R² 0.016）。
  - 第 3 名 agent：与误差变化的 Pearson 只有 0.044。
  - [核实]
- **ContextCite** 的附带结果：attention 基线在 Llama-3-8B 上有竞争力，在 Phi-3-mini 上表现很差，作者认为它不可靠。[核实]

### 5. 回归代理与摊销解释器
- **Datamodels**（Ilyas et al., ICML 2022）：在随机子集上拟合“子集 → 输出”的线性代理。论文原句：在同分布的新子集上，预测与真值的 “Pearson correlation … is r>0.99”。代价是 CIFAR-10 训练了 30 万个模型。对分布外子集，预测仍有相关性。[核实]
- **ContextCite**（Cohen-Wang, Shah, Georgiev, Madry, 2024；会议为 NeurIPS 2024 来自 [记忆]，arXiv 页未注明）：
  - 做法：32–256 次随机消融，加 LASSO 稀疏线性代理。
  - 评测：top-k 删除后的 log-prob 下降，以及 LDS（代理预测与真实消融结果的 Spearman）。
  - 结果：32 次消融在这些指标上与基线持平或更好；leave-one-out 在 top-1 下降上是 oracle，但每个源要一次推理。
  - [核实]
- **FastSHAP**（Jethani et al., ICLR 2022）：训练一个解释器网络，一次前向输出 Shapley 估计。按模型评估次数计，比原始 KernelSHAP 少至少 600 倍，比最好的非摊销基线少至少 200 倍。[核实]
- **对我们的适用性**：
  - 回归代理是多 swap 最自然的工具，因为一个代理就覆盖所有组合。
  - 采样必须在默认集合附近做（1–3 个 swap）。Datamodels 式的均匀 α 子集会远离真实输入分布。
  - 摊销解释器若以 GT 误差为训练目标，学到的仍然是 oracle，不能部署，只能当 oracle 的近似。
  - [推断]

### 6. Bandit / 自适应搜索
- **Sequential Halving**（Karnin, Koren, Somekh, ICML 2013）：固定预算 T，分 log₂n 轮，每轮淘汰经验上较差的一半。以 1−δ 概率选出最优臂需要 T = O(H₂ log n · log(log n/δ))。[核实]
- **SHAP@k**（Kariyappa et al., AAAI 2024）：把“找出 top-k 个 Shapley 特征”写成 Explore-m bandit 问题，加 PAC 停止条件。在信用类数据上，样本效率平均提高约 5 倍。[核实]
- **Extreme bandits**（Carpentier & Valko, NeurIPS 2014）：目标是找出能产生最极端值的源（重尾），而不是均值最高的源。[核实]
- **关键判断**：模型冻结且确定，在一个窗口内每个动作跑一次前向就得到精确值，没有噪声，所以 bandit 的样本复杂度理论不能直接套用。它适用于两种情况：一是跨窗口分配评估预算（例如在多个候选策略之间）；二是估计本身带噪声（例如 Shapley 采样）。[推断]

### 7. Greedy / 子模
- **Submodular meets Spectral**（Das & Kempe, ICML 2011）：定义 submodularity ratio γ；Forward Regression / OMP 能达到最优值的 1−e^{−γ} 倍。[核实]
- **对我们的适用性**：这个保证要求目标函数单调且 γ 有界。swap 可能增大也可能减小误差，互补的 agent 对会让 γ 很小，所以不能先验地引用这个保证，只能在校准子集上实测 greedy 的缺口。[推断]

---

## 轨迹预测中的应用

- **Hazard et al., CVPRW 2022**：在 nuPlan 上用注意力给 agent 排重要性，再用逐个移除来验证。与误差变化的相关性很弱（见上），说明注意力排序不能代替移除效应。[核实]
- **RAIN**（Li et al., ICCV 2021）：用 RL（Double DQN）训练硬注意力，逐条边决定保留或丢弃，奖励是预测误差下降。在 nuScenes 车辆数据上：
  - soft-only：minADE/minFDE 0.63 / 1.28；
  - 完整 hybrid：0.54 / 1.12。
  - 这是学习式邻居选择，和我们“可部署策略”的那一侧对应。[核实]
- **XHGP**（Carrasco Limeros et al., arXiv 2022）：同时用三种方式解释 agent 和交互的重要性：模型内的对象级/类型级注意力、GNNExplainer（学习式解释器）、反事实掩蔽（遮挡场景元素、修改轨迹、增删动态 agent）。没有给出定量的忠实度或三者之间的一致性。[核实]
- **Zhang et al., CVPR 2022**：对目标附近一辆非目标车的历史轨迹做对抗扰动，使预测误差最大化，误差增加超过 150% [核实]。优化手段（白盒梯度 + 黑盒）来自 [记忆]。它和我们的 worst-case loss 对应，但搜索空间是连续扰动，不是离散的 swap。
- **已知工作**：Makansi（Shapley 值）、Beyond Accuracy（leave-one-out masking）、CausalAgents（移除非因果 agent）、Super Agents and Confounders、Selective Social-Interaction（学习式重要性选择）。
- **小结**：轨迹预测里的 agent 归因用过 Shapley、LOO masking、attention、反事实移除；agent 选择用过学习式硬注意力和重要性选择；worst-case 用过连续扰动优化。本次检索范围内没有找到这样的工作：在固定输入预算下，用近似方法估计“最优的单个或多个 agent 替换”，再与穷举精确值对比误差。[推断；只限本次检索范围]

---

## Jerry 可能指的工作（前三猜测，均为推断）

1. **Shapley 采样族（KernelSHAP / permutation sampling / Leverage SHAP），加上 Makansi 等的轨迹预测应用。**
   - 理由：这是轨迹预测 agent 归因里最知名的“类似工作”。它本质上是 Monte Carlo 统计估计，主打的正是“不必枚举所有组合”。
   - 需要指出：它的估计量是平均边际贡献，不是最优动作；在 n≈40 时也省不了比 378 次更多的算力。
2. **随机消融 + 回归代理（Datamodels、ContextCite）。**
   - 理由：这是“统计问题”最字面的对应：随机实验设计加回归，估计每个元素的效应，还能预测任意组合，正好对上多 swap。
   - 需要指出：交互项和采样分布决定代理是否可信。
3. **best-arm / top-k 识别（Sequential Halving、SHAP@k；求最大值的 extreme bandits）。**
   - 理由：“不逐个试也能找出最优，并带 PAC 保证”在统计学里的标准表述就是这一类。
   - 需要指出：单个窗口内没有噪声，理论不能直接套用；跨窗口分配预算时才自然。

**次选：AtP / attribution patching。** 它最贴合“避免逐个替换”这句话（用梯度近似逐个 patching），但更像机制可解释性方法，不太像“统计方法”。

**口头确认的一句话**：“您说的类似工作，是 Shapley 采样、Datamodels 式随机消融回归，还是 bandit 的 best-arm identification？”

---

## 对我们设计的具体建议与风险

### (a) 便宜地估计精确单动作 oracle，并报告近似误差
1. **先做一个不花新算力的检查。** 用现有穷举表把 swap 效应矩阵 Δ(o,i)（14×26）做双因素分解：Δ ≈ μ + d_o + a_i + 交互项。报告交互项的方差占比，以及加性模型的 top-1 命中率。这一步决定结构型的廉价估计器有没有希望。[推断]
2. **两个廉价估计器，都配真实验证。**
   - AtP 式一阶筛选：每窗 1 次前向 + 1 次反向。
   - 加性分解：K 次删除，加上 (N−K) 次“替换进删除效应最小的槽位”，约 40 次前向。
   - 两者都按估计分数排序，再对前 m 个做真实前向验证。
3. **报告指标**（沿用 AtP 的协议）：
   - 找到精确 oracle 动作所需的前向次数分布；
   - 固定 m 时的 top-1 命中率；
   - 兑现比例 = 验证所得的最优改善 / 精确 oracle 改善。分母用精确 oracle；oracle 改善为 0 的窗口单独计数，不放进比值。
   - worst-case 同样处理。
4. **误差方向。** 凡是经过真实前向验证的动作都是可达的，所以给出的是 headroom 的下界，也是 worst-case 幅度的下界。代理模型未经验证的预测最大值有赢家诅咒（偏高），论文里只报验证值。[推断]

### (b) 扩展到多 swap
1. **规模**：若模型对邻居槽位的置换不变 [推断，需核对 AutoBot 实现]，2 个动作按集合计共 C(14,2)·[1 + 2·26 + C(26,2)] = 34,398 种。greedy 2-swap 约需 2×378 次前向；宽度为 B 的 beam search 每层约需 B×378 次。
2. **校准子集**：按场景类型分层，随机抽 W 个窗口（例如 100–200 个），每窗做 2-swap 穷举（34,398 次前向），得到 greedy/beam 相对精确 2-swap oracle 的缺口分布，并用 bootstrap 给置信区间。全量窗口只跑 greedy/beam。这样，省算力就变成一个有误差界的统计估计。[推断]
3. **可选的回归代理**：在默认集合附近随机采样 1–3 个 swap 的组合，拟合“单动作效应 + 稀疏两两交互”的回归（ContextCite / Datamodels 式），用来给 beam search 提供候选。代理给出的候选必须经过验证。
4. **3 个及以上 swap**：只用 greedy/beam，表述为“经过验证的下界”，不声称精确。

### 主要风险
- **交互和互补效应。** greedy 和加性代理会系统性漏掉最优组合，多 swap headroom 被低估。如果校准子集太小或没有分层，缺口估计不能外推到全量。这个下界对“headroom 存在”这一论断是保守的，对“headroom 有多大”这一论断则不够。
- **一阶近似的失效区域。** 在 min-over-modes 指标和 softmax 饱和处，一阶近似会失效，AtP 已经报告过同类失败。
- **估计量风险。** 如果改用 Shapley 或平均贡献，研究问题就从“最优动作”变成了“平均贡献”，必须在预注册之前讲清楚。
- **新意与时间线。** 近似方法本身并不新，新意只能来自“精确真值下的近似误差评测”加上 oracle 与可部署策略的差距。高效估计器只服务于多 swap 扩展，不应阻塞主实验（history-only 策略是否兑现 headroom）。

---

## 参考文献（全部带 URL）

1. I. Covert, S. Lundberg, S.-I. Lee. *Explaining by Removing: A Unified Framework for Model Explanation.* JMLR 22(209), 2021. https://www.jmlr.org/papers/v22/20-1316.html
   把移除式解释统一成三个维度，可用来给我们定位：汇总方式取 max/min，而不是平均。
2. I. Covert, S.-I. Lee. *Improving KernelSHAP: Practical Shapley Value Estimation Using Linear Regression.* AISTATS 2021. https://proceedings.mlr.press/v130/covert21a.html （arXiv: https://arxiv.org/abs/2012.01536）
   KernelSHAP 的收敛检测和方差缩减。
3. C. Musco, R. T. Witter. *Provably Accurate Shapley Value Estimation via Leverage Score Sampling.* ICLR 2025. https://arxiv.org/abs/2410.01917 （会议页：https://iclr.cc/virtual/2025/poster/27831）
   O(n log n) 次评估的精度保证；误差比 KernelSHAP 低约 50%。
4. N. Jethani, M. Sudarshan, I. Covert, S.-I. Lee, R. Ranganath. *FastSHAP: Real-Time Shapley Value Estimation.* ICLR 2022. https://arxiv.org/abs/2107.07436 （会议页：https://iclr.cc/virtual/2022/poster/6282）
   摊销式解释器；KernelSHAP 要 1,200–2,000 次评估才达到同等精度。
5. A. Ilyas, S. M. Park, L. Engstrom, G. Leclerc, A. Madry. *Datamodels: Understanding Predictions with Data and Data with Predictions.* ICML 2022. https://proceedings.mlr.press/v162/ilyas22a.html （arXiv: https://arxiv.org/abs/2202.00622）
   随机子集上的线性代理，在同分布新子集上 r>0.99。
6. B. Cohen-Wang, H. Shah, K. Georgiev, A. Madry. *ContextCite: Attributing Model Generation to Context.* 2024（NeurIPS 2024 来自 [记忆]）. https://arxiv.org/abs/2409.00729
   32–256 次随机消融 + LASSO，用来归因推理时的输入元素。
7. P. Molchanov, S. Tyree, T. Karras, T. Aila, J. Kautz. *Pruning Convolutional Neural Networks for Resource Efficient Inference.* ICLR 2017. https://arxiv.org/abs/1611.06440
   一阶 Taylor 准则与逐个移除 oracle 的 Spearman 为 0.02–0.81。
8. J. Kramár, T. Lieberum, R. Shah, N. Nanda. *AtP\*: An efficient and scalable method for localizing LLM behaviour to components.* arXiv 2024. https://arxiv.org/abs/2403.00745
   梯度近似逐个 patching，报告失效模式和假阴性上界，并给出“验证代价”评测协议。
9. P. W. Koh, P. Liang. *Understanding Black-box Predictions via Influence Functions.* ICML 2017. https://proceedings.mlr.press/v70/koh17a.html
   influence function 的基础工作。
10. S. Basu, P. Pope, S. Feizi. *Influence Functions in Deep Learning Are Fragile.* ICLR 2021. https://arxiv.org/abs/2006.14651 （会议页：https://iclr.cc/virtual/2021/poster/2841）
    与 LOO 重训真值的相关性在小 CNN 上为 0.95/0.87，到 ResNet-50/MNIST、ResNet-18/CIFAR-100 降到 0.11–0.24。
11. G. Pruthi, F. Liu, M. Sundararajan, S. Kale. *Estimating Training Data Influence by Tracing Gradient Descent (TracIn).* NeurIPS 2020. https://arxiv.org/abs/2002.08484
    一阶的训练数据影响估计。
12. S. Jain, B. C. Wallace. *Attention is not Explanation.* NAACL 2019. https://aclanthology.org/N19-1357/
    注意力权重与重要性度量不一致。
13. C. Hazard, A. Bhagat, B. R. Buddharaju, Z. Liu, Y. Shao, L. Lu, S. Omari, H. Cui. *Importance Is in Your Attention: Agent Importance Prediction for Autonomous Driving.* CVPR Workshops 2022. https://openaccess.thecvf.com/content/CVPR2022W/Precognition/html/Hazard_Importance_Is_in_Your_Attention_Agent_Importance_Prediction_for_Autonomous_CVPRW_2022_paper.html （arXiv: https://arxiv.org/abs/2204.09121）
    nuPlan 上注意力与删除后误差变化的 R² 只有 0.016。
14. Z. Karnin, T. Koren, O. Somekh. *Almost Optimal Exploration in Multi-Armed Bandits.* ICML 2013. https://proceedings.mlr.press/v28/karnin13.html
    Sequential Halving，固定预算下的最优臂识别。
15. S. Kariyappa, L. Tsepenekas, F. Lécué, D. Magazzeni. *SHAP@k: Efficient and Probably Approximately Correct (PAC) Identification of Top-k Features.* AAAI 2024. https://arxiv.org/abs/2307.04850 （AAAI: https://ojs.aaai.org/index.php/AAAI/article/view/29205）
    用 bandit 识别 top-k，样本效率约提高 5 倍。
16. A. Carpentier, M. Valko. *Extreme Bandits.* NeurIPS 2014. https://proceedings.neurips.cc/paper/2014/hash/8c7bbbba95c1025975e548cee86dfadc-Abstract.html
    以找最大值为目标的 bandit。
17. A. Das, D. Kempe. *Submodular meets Spectral: Greedy Algorithms for Subset Selection, Sparse Approximation and Dictionary Selection.* ICML 2011. https://arxiv.org/abs/1102.3975
    submodularity ratio γ，greedy 达到 1−e^{−γ} 的近似比。
18. J. Li, F. Yang, H. Ma, S. Malla, M. Tomizuka, C. Choi. *RAIN: Reinforced Hybrid Attention Inference Network for Motion Forecasting.* ICCV 2021. https://openaccess.thecvf.com/content/ICCV2021/html/Li_RAIN_Reinforced_Hybrid_Attention_Inference_Network_for_Motion_Forecasting_ICCV_2021_paper.html （arXiv: https://arxiv.org/abs/2108.01316）
    用 DDQN 硬注意力选择交互边。
19. S. Carrasco Limeros, S. Majchrowska, J. Johnander, C. Petersson, D. Fernández Llorca. *Towards Explainable Motion Prediction using Heterogeneous Graph Representations.* arXiv 2022. https://arxiv.org/abs/2212.03806
    用注意力、GNNExplainer 和反事实增删 agent 解释运动预测。
20. Q. Zhang, S. Hu, J. Sun, Q. A. Chen, Z. M. Mao. *On Adversarial Robustness of Trajectory Prediction for Autonomous Vehicles.* CVPR 2022. https://openaccess.thecvf.com/content/CVPR2022/html/Zhang_On_Adversarial_Robustness_of_Trajectory_Prediction_for_Autonomous_Vehicles_CVPR_2022_paper.html （arXiv: https://arxiv.org/abs/2201.05057）
    扰动邻车历史轨迹使误差增加超过 150%，与我们的 worst-case 对应。
