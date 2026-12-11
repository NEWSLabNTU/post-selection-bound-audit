# REPORT_CL241C：第四轮文献检索（Claude Code）

- 任务书：`PROMPT_CL241C_lit_round4_claudecode.md`，本地 SHA-256 = `578a951247cc79ef2a50518cc30c7c24cdf65f991592d2e5ebdc6fae6d333f02`，与派发值 `578a9512…` 一致。
- 执行日期：2026-11-17。由本会话独自完成，未开子代理，也未打开 `task-5` 下的其他目录。
- **取原文的方式（与任务书有出入，如实说明）**：本会话没有 WebFetch 工具。检索用 WebSearch；取原文用 Python 标准库 `urllib` 对公开 URL 直接发 GET 请求（arxiv.org/pdf、aclanthology.org、ies.keio.ac.jp、zenodo.org），不带 key、token、cookie，也没有登录。PDF 用本机已有的 `pdftotext` 转成文本后逐段核对。没有安装任何包，没有下载数据集。每次请求都记在 `SEARCH_LOG_CL241C.json` 的 `fetches` 里。
- 核实口径："读过正文"指本次会话取到了全文，并对照原文核过卡片中的公式、数字和表号；"只读过摘要"指只拿到公开的描述页。卡片中凡标"（换算）"的比例，都是本报告用原文表格里的数字算出来的，原文本身没有给出这个比例。
- PDF 转文本后，部分表格的列序会错乱。凡是无法把数字和列名可靠对上的表格，卡片里不引用它的数字，只引用作者在正文中的文字陈述。

---

## 1. 方法卡片

### D2　选择器的学习方式（10 张）

**D2-1　Consistent Estimators for Learning to Defer to an Expert**
- 标识：Mozannar, Sontag，2020，arXiv 2006.01862（正文首页未印会议名），https://arxiv.org/abs/2006.01862
- 核实状态：读过正文
- 设定：K 类动作，外加第 K+1 个"转交专家（弃权）"动作；名额为每个样本选 1 个动作；分类器和弃权器联合训练，专家是固定的。
- 选择器看得到的信息：样本特征 x。训练时每个样本都有全部 K+1 个动作的代价 c(1..K+1)，属于完整反馈。
- 监督信号与训练目标：代价敏感的交叉熵（式 4）：L_CE(g,x,c) = −Σ_i (max_j c(j) − c(i)) · log softmax_i(g(x))。命题 1 证明它是凸的，并且一致：argmax_i g_i = argmin_i E[c(i)|x]。把弃权当作第 K+1 类，就得到 L2D 的损失；另有参数 α 调节在"专家对、模型也对"的样本上鼓励还是抑制转交。原文附录在讨论 Table 4 时指出 α 取 1 以外的值时损失不再一致（PDF 文本中这个不等号丢失，按上下文判读）。
- 兑现程度：Table 1（Sec. 6.1，高斯混合合成数据，多类逻辑回归）显示，α = 0 时准确率平均比置信度基线高 6.39，与 oracle 基线相差 0.22。Table 2（CIFAR10H）显示，系统准确率比置信度基线高 1.2，在非转交样本上的分类器准确率高 3.1。
- 失败或局限：若模型类表达力不足，α = 1 或 0.5 时只能达到置信度基线的水平（Sec. 文中对 Table 1 的说明）；附录 Table 5 显示数据少时覆盖率偏低。
- 迁移前提：每个场景的 14×L 个替换都有完整的收益标签，"不出手"可以当作一个代价为 0 的额外动作；前提是损失权重 (max c − c_i) 在重尾标签下不被极端值主导。

**D2-2　Decision-Focused Learning: Through the Lens of Learning to Rank**
- 标识：Mandi, Bucarey, Mulamba, Guns，2022，ICML（PMLR 162），arXiv 2112.03609，https://arxiv.org/abs/2112.03609
- 核实状态：读过正文
- 设定：下游组合优化求解器固定；动作空间是可行解集合，训练时只在一个缓存的可行解子集 S 上计算损失。
- 选择器看得到的信息：特征 x；模型输出代价向量 ĉ，由求解器取最优解。
- 监督信号与训练目标：把决策聚焦学习改写成对可行解排序。逐点损失（式 6）回归每个解的目标值。成对损失（式 11）为 Σ_(p,q) max(0, margin + f(v_p,ĉ) − f(v_q,ĉ))，"最佳 vs 其余"构造（式 12）把 Mulamba 等的 NCE 作为特例。成对差损失（式 13）回归解对之间的目标差。列表损失（式 15–16）是 S 上 softmax(−f(v,c)/τ) 与 softmax(−f(v,ĉ)/τ) 的交叉熵。另有 MSE 与列表损失的凸组合（Sec. 讨论，Fig. 3）。
- 兑现程度：Table 1 报告平均百分比后悔（regret）。正文说，逐点损失在所有问题上都比纯 MSE 两阶段更差；最短路问题在 degree 4/6/8 时列表损失后悔最低；匹配问题上成对差损失最低。Table 2 显示把求解比例 p_solve 从 100% 降到 10%，后悔几乎不变（逐点损失除外）。
- 失败或局限：逐点损失附加的惩罚项与后悔不对齐（4.2 节例子）；列表损失的学习曲线不稳；为了得到 MSE 与后悔之间的折中，需要额外调凸组合的系数。
- 迁移前提：把每个场景的 14×L 个替换看作缓存的解集 S，收益就是目标值；前提是同场景内候选之间的相对收益比绝对值更可学。

**D2-3　Offline Multi-Action Policy Learning: Generalization and Optimization**
- 标识：Zhou, Athey, Wager，2018，arXiv 1810.04778（v2），https://arxiv.org/abs/1810.04778
- 核实状态：读过正文
- 设定：多动作、离线，策略限定在某个策略类 Π（例如决策树）；每个个体选 1 个动作。
- 选择器看得到的信息：协变量 X。
- 监督信号与训练目标：CAIPWL 直接最大化经验福利：π̂ = argmax_{π∈Π} (1/n) Σ_i ⟨Γ̂_i, π(X_i)⟩，其中 Γ̂_i 是各动作的双稳健得分（交叉拟合）。在完整反馈下，Γ_i 就等于观测到的各动作收益，此时问题等价于加权多类分类。二元版本见 Athey & Wager (arXiv 1702.02896v6，"Forthcoming in Econometrica") 的式 (2)：argmax (1/n) Σ (2π(X_i) − 1) Γ̂_i。
- 兑现程度：Sec. 6.4 的模拟（Table 2，400 次重复）显示，n = 2500 时 CAIPWL 已"close-to-optimal"；IPWL 的方差明显更大；贪心建树比精确树搜索差得多。
- 失败或局限：精确最优树要用 MIP 或树搜索，计算受限；贪心树会出结构性误差（作者原话）。理论结果是渐近的。
- 迁移前提：选择器写成一个容量受限的策略类，直接对每个场景"选中动作的实际收益"求和后最大化；前提是有足够多的场景，使策略类的复杂度项小于信号。

**D2-4　No Panacea in Planning: Algorithm Selection for Suboptimal Multi-Agent Path Finding**
- 标识：Chen, Wang, Li, Koenig, Dilkina，2024，arXiv 2404.03554（正文未印会议名），https://arxiv.org/abs/2404.03554
- 核实状态：读过正文
- 设定：从若干 MAPF 求解器或超参数中逐实例选 1 个，动作数很少；求解器固定。
- 选择器看得到的信息：地图与实例的图像化表示（CNN 或 ViT）。
- 监督信号与训练目标：比较三种目标：(1) CE：对"最佳求解器"做交叉熵；(2) BCE；(3) Reg：用模型给出的概率求出期望得分 E_{a~softmax}[score(a)]，再对它与 VBS 得分做 Huber 回归，等于直接优化"按 softmax 策略选择时的期望得分"。
- 兑现程度：Table 4/6 表明，准确率与 VBS–SBS gap 不一致。作者原话："having good accuracy does not necessarily guarantee a small VBS-SBS gap, and, in most cases, achieving a small gap requires a drop in accuracy"。若目标是 gap，Reg 最好；若目标是准确率，CE/BCE 更好。多个"模型 × 任务"组合的 gap 大于 1，也就是不如单一最佳求解器；MAPFASTER 始终停在输出 SBS 的局部最优。
- 失败或局限：没有任何一种训练任务能同时在准确率和 gap 上都好；没有统一最优的架构。
- 迁移前提：如果评价指标是"选中动作的实际收益"，就应当直接优化 softmax 策略下的期望收益，而不是"是否选中第一名"；前提是动作得分的尺度在场景之间可比。

**D2-5　Smart "Predict, then Optimize"**
- 标识：Elmachtoub, Grigas，arXiv 1710.08005（v5，2020），https://arxiv.org/abs/1710.08005
- 核实状态：读过正文
- 设定：下游线性目标的优化问题固定（最短路、组合投资）；预测代价向量后交给求解器。
- 选择器看得到的信息：特征 x。
- 监督信号与训练目标：SPO 损失为 c^T w*(ĉ) − z*(c)。它的凸替代 SPO+（Definition 3）为：SPO+(ĉ,c) = max_{w∈S}{c^T w − 2ĉ^T w} + 2ĉ^T w*(c) − z*(c)。二分类时，SPO+ 等于 2ĉ 处的 hinge 损失（Proposition 4）。Theorem 1：当 c|x 连续且关于均值中心对称时，SPO+ 是 Fisher 一致的。作者同时指出，最小二乘在同样条件下也是 Fisher 一致的，"a priori, one cannot claim LS or SPO+ to be better than the other"。
- 兑现程度：Sec. 6 的模拟显示，SPO+ 相对最小二乘的优势随模型设定偏误（多项式次数 deg）的增大而增大；摘要称线性 SPO+ "tend to dominate random forest"。
- 失败或局限：设定正确时，SPO+ 不一定优于最小二乘；SPO 的线回归解可能完全不拟合数据（Fig. 3 的例子）。
- 迁移前提：选择器若仍输出逐动作分数再取 argmax，可以把 MSE 换成 SPO+ 型损失；前提是"取最大"这一步可以写成线性目标的优化。

**D2-6　Fast Rates for Contextual Linear Optimization**
- 标识：Hu, Kallus, Mao，arXiv 2011.03030（v3，2021），https://arxiv.org/abs/2011.03030
- 核实状态：读过正文
- 设定：同 D2-5，下游是线性优化。
- 选择器看得到的信息：特征 X。
- 监督信号与训练目标：对比 ETO（先用回归估计 E[Y|X]，再代入优化）和 IERM（直接最小化决策损失）。
- 兑现程度：摘要说，在设定正确且满足 margin 条件时，朴素的代入法（ETO）后悔收敛率明显快于直接优化决策的方法。Fig. 2：线性模型设定正确时 ETO 更好；线性模型设定错误时 SPO+ 优于 ETO；用灵活的核模型时 ETO 的后悔接近设定正确的情形，端到端方法反而更高。
- 失败或局限：理论只覆盖设定正确的情形；设定错误时，IERM 只能保证类内最优，而类内最优本身可能很差（作者原话）。
- 迁移前提：如果逐动作的价值模型足够灵活、设定接近正确，先回归再取最大的劣势可能不是关键；本卡是反例，可以检验"直接学选择"这一前提是否成立。

**D2-7　Learning with Differentiable Perturbed Optimizers**
- 标识：Berthet, Blondel, Teboul, Cuturi, Vert, Bach，2020，arXiv 2002.08676，https://arxiv.org/abs/2002.08676
- 核实状态：读过正文
- 设定：任意 argmax 或线性规划层（分类、排序、最短路）；求解器作为黑盒调用。
- 选择器看得到的信息：特征 x，模型输出 θ = g_w(x)。
- 监督信号与训练目标：扰动最大化器 y*_ε(θ) = E[argmax_y ⟨y, θ + εZ⟩]。用 Fenchel-Young 损失（Definition 4.1）训练，梯度是 y*_ε(θ) − y，靠蒙特卡洛采样 M 次扰动得到，不需要求雅可比。监督目标 y 是观测到的最优解，可以是 one-hot 的最佳动作。
- 兑现程度：CIFAR-10 上与交叉熵相当（Fig. 2）；21 个标签排序数据集上（Fig. 3），FY 损失持平或优于平方损失与 blackbox 损失；Warcraft 最短路也有比较（Fig. 6）。
- 失败或局限：需要选温度 ε 和扰动次数 M；监督是"最优解"，没有直接用到各动作的收益大小。
- 迁移前提：选 1 个动作时，它等价于对 argmax 做平滑；前提是能接受"只用最佳动作做监督"，或者把目标换成按收益加权的分布。

**D2-8　SelectiveNet: A Deep Neural Network with an Integrated Reject Option**
- 标识：Geifman, El-Yaniv，2019，ICML（PMLR 97），arXiv 1901.09192，https://arxiv.org/abs/1901.09192
- 核实状态：读过正文
- 设定：分类或回归，外加一个选择头 g(x) ∈ [0,1]，在给定目标覆盖率 c 下决定是否作答。
- 选择器看得到的信息：输入 x，与预测头共享主干。
- 监督信号与训练目标：L = α·[ r̂(f,g) + λ·Ψ(c − φ̂(g)) ] + (1 − α)·L_h，其中 r̂ 是选择风险，φ̂ 是经验覆盖率，Ψ 是二次惩罚（内点法变体），L_h 是对全部样本的辅助预测损失，取 α = 0.5。
- 兑现程度：摘要与实验称，风险-覆盖曲线一致优于 MC-dropout 和 Softmax Response。Table 1 显示，SR 的测试覆盖率系统性低于目标覆盖率（例如目标 0.70 时只有 60.19）。
- 失败或局限：作者指出，没有辅助头时网络会过拟合"错误的子集"；测试覆盖率可能违反约束。
- 迁移前提：可用于"是否出手"这一层，目标是在给定出手率下最小化"出手样本的实际损失"；前提是出手率预先固定，或者能按验证集来定。

**D2-9　Inference on Winners**
- 标识：Andrews, Kitagawa, McCloskey；读的是 2021-12-22 版（作者在 Keio 主页上的 PDF）；检索结果显示已刊于 QJE 139(1)，本次未打开期刊版。https://ies.keio.ac.jp/upload/InfOp.pdf
- 核实状态：读过正文（2021-12 版）
- 设定：在有限个候选（政策或处理）中，选出估计值最大的那一个，再对它的真实效应做推断；候选数 |Θ| 取 2、10、50。
- 选择器看得到的信息：各候选的估计值 X(θ) 及其协方差。
- 监督信号与训练目标：不训练选择器，而是给被选中者做校正。条件中位无偏估计用截断正态构造（Sec. 3）；另有混合（hybrid）置信区间，结合条件区间和投影区间（Sec. 4）。
- 兑现程度：Fig. 1 显示，常规估计的中位偏差随候选数增大而增大。Karlan–List 应用中，校正后的点估计低于常规置信区间的下界。Chetty 数据的模拟显示，常用的经验贝叶斯校正能减小但不能消除偏差（Sec. 1、Sec. 7）。
- 失败或局限：条件置信区间在前两名接近时可能很宽，期望长度无穷（文中引用 Kivaranovic–Leeb）；经验贝叶斯只有在正态先验与真实效应分布相符时才能纠偏。
- 迁移前提：选择器取预测收益最高的动作时，这个预测值本身会被高估，可以用来校正出手阈值；前提是能估计出逐动作预测误差的协方差。

**D2-10　Decision-Focused Learning: Foundations, State of the Art, Benchmark and Future Opportunities**
- 标识：Mandi, Kotary, Berden, Mulamba, Bucarey, Guns, Fioretto，arXiv 2307.13565（v4，2024），正文注明已被 JAIR 接收，https://arxiv.org/abs/2307.13565
- 核实状态：读过正文（基准实验部分）
- 设定：7 类基准问题（最短路、组合投资、Warcraft、能源调度、背包、二部图匹配等），比较 PF（MSE 两阶段）与 SPO、DBB、I-MLE、FY、QPTL、HSD、MAP、LTR 系列。
- 选择器看得到的信息：各问题自身的特征。
- 监督信号与训练目标：同 D2-2、D2-5、D2-7 各方法。
- 兑现程度：最短路 Deg 1（模型设定正确）时 PF 后悔最低，Deg 8 时 FY 最低；Warcraft 上 PF 明显差于所有 DFL 方法，且随图像尺寸增大而变差；能源调度上，列表和成对 LTR 损失明显差于 PF，作者称其"fail to converge"；背包在容量大时，MAP、LTR、FY 表现差；组合投资（有二次约束）时，DBB、I-MLE、FY、QPTL 比 PF 还差。训练时间上，SPO、DBB、I-MLE、FY 约为 PF 的 100 倍（Fig. 12）。
- 失败或局限：没有一种方法在所有问题上都占优；结果依赖问题结构和模型设定是否正确。
- 迁移前提：本卡给出各类"直接学决策"损失在多种问题上的相对表现；前提是要把第 2 节的问题对应到其中最接近的一类，即"单选、动作数几百、标签重尾"。

### D3　轨迹预测与自动驾驶中的对象选择（8 张）

**D3-1　Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation（存档项，核查是否公开正文）**
- 标识：Yang Peisen（Tongji University），Zenodo 23266553，2026-10-09 发布 v1，类型 Software，https://zenodo.org/records/23266553
- 核实状态：只读过摘要。**正文尚未公开**：页面写明文件 Embargoed，"will be made publicly available on October 9, 2027"，理由是稿件在审。
- 设定（据描述页）：预测器冻结；每个目标有上下文名额 K；选择发生在候选编码之后、聚合之前；数据为 NGSIM US-101、inD、rounD。
- 选择器看得到的信息（据描述页）：冻结的嵌入和成对运动学量，由一个 16,832 参数的打分器一次前向给出排序。
- 监督信号与训练目标（据描述页）：离线的留一对象（LOO）教师，即删掉一个对象后冻结预测器输出的变化量，再蒸馏给学生打分器；描述页提到"exact LOO top-K surrogate minimization"，并把学生的排序损失与"non-additive approximation error"分开。
- 兑现程度（据描述页）：与最后观测帧的车道感知选择相比，ADE 降低 0.079 m（max-pooling）和 0.401 m（attention pooling），三个种子；五个种子统一重训时，每种聚合方式下学生都在 4/5 次中更好；与初始帧邻近规则相比，max-pool 学生在验证集锁定的 K = 2 时 ADE 增益 1.844 m，95% CI 为 [−1.884, −1.803] m；在 946 个场景/种子上做了穷举子集分析。
- 失败或局限（据描述页）："lane structure explains most of the margin over proximity"；"ADE-trained scorers can outperform the student"；inD、rounD 上教师相对邻近规则的优势和学生的增益都"negligible"；优势依赖聚合方式和数据集。
- 迁移前提：同样是冻结预测器加固定名额的设定，但它是"选 K 个"，而不是"在最近 14 个上做一次替换"；描述页没有给出相对事后最优的兑现比例。

**D3-2　Identifying Driver Interactions via Conditional Behavior Prediction**
- 标识：Tolstaya, Mahjourian, Downey, Varadarajan, Sapp, Anguelov，arXiv 2104.09959（v2，2021），https://arxiv.org/abs/2104.09959
- 核实状态：读过正文
- 设定：条件行为预测（CBP）模型，同一训练好的模型用于剪枝实验；为 AV 保留 top-N 个其他对象，其余删除。
- 选择器看得到的信息：CBP 给出的互信息（MI）交互分数，由条件预测和边缘预测的 GMM 计算（式 3、6，用 6 个模态做重要性采样）。
- 监督信号与训练目标：选择规则本身不训练；分数从概率第一性原理推出。
- 兑现程度：Fig. 5a（只给图，正文没有数字）中，N ≤ 4 时按 MI 选优于按距离选，N 更大时距离启发式更好。Fig. 5b：如果剪掉的对象不删除、只移到场景上下文中，那么只要保留至少 3 个交互性最强的对象，AV 的预测反而更好。Table I：条件预测比边缘预测好约 10%（wADE）。
- 失败或局限：作者建议在车上把 MI 与距离等启发式结合使用；高 MI 的近距离静止对象对 wADE 的影响很小（Sec. 关于 Fig. 4b 的说明）。
- 迁移前提：它提示在名额较大时，距离规则很难被单一交互分数超过；第 2 节 K = 14，对应的是 N 较大的那一端。

**D3-3　Importance is in your attention: agent importance prediction for autonomous driving**
- 标识：Hazard, Bhagat, Buddharaju, Liu, Shao, Lu, Omari, Cui（Motional），arXiv 2204.09121（v1，2022），https://arxiv.org/abs/2204.09121
- 核实状态：读过正文
- 设定：训练好的预测器保持不变；逐个删除按注意力排第 k 的对象，测量 ego 预测轨迹的变化。
- 选择器看得到的信息：预测器内部 ego 对其他对象的注意力权重（Table 3 比较了层间取 max、取 mean、只用最后一层，三者结果相近）。
- 监督信号与训练目标：不需要额外标签，直接读取注意力。
- 兑现程度：Table 1 中，注意力值与"删除后 ego 预测轨迹的变化"的 Pearson 相关为 0.477（k = 1）、0.341（k = 2）、0.211（k = 3），全部删除时为 0.200；**与"删除后预测误差（相对真值）的变化"的 Pearson 相关只有 0.228、0.116、0.044、0.040，R² 为 0.016、0.005、0.0008、0.014**。
- 失败或局限：用 ego 预测轨迹代替规划；Fig. 1 显示变化量的分布长尾可达约 20 m。
- 迁移前提：注意力或敏感度信号预测的是"输出会变多少"，对"误差会变多少"的预测很弱；如果用这类信号做选择器的特征或监督，需要先接受这个落差。

**D3-4　A Player Selection Network for Scalable Game-Theoretic Prediction and Planning**
- 标识：Qiu, Ouano, Palafox, Ellis, Fridovich-Keil，arXiv 2505.00213（v3，2026-04-01；正文未印会议名），https://arxiv.org/abs/2505.00213
- 核实状态：读过正文
- 设定：下游是可微的博弈求解器（iLQR 博弈，求解器本身固定）；4、10、20 个智能体以及 CITR 行人数据；20 个智能体时先用 kNN 预筛到 10 个，再交给 PSN。
- 选择器看得到的信息：PSN-Full 看全部智能体的历史状态；PSN-Partial 只看历史位置。结构是每个智能体一个 GRU 加 MLP，经 sigmoid 输出连续掩码。
- 监督信号与训练目标（式 6）：L_Pred = L_Binary + σ1·L_Sparsity + σ2·L_Similarity，L_Plan = L_Binary + σ3·L_Sparsity + σ4·L_Cost。其中 L_Binary = (1/N) Σ m_ij(1 − m_ij)；L_Sparsity = ‖M‖₁/N；L_Similarity = Σ_k ‖h(x̂_k) − p_k‖²，即掩码博弈的纳什解要复现观测到的轨迹；L_Cost 是 ego 的博弈代价。梯度经可微求解器回传到掩码。推理时用阈值 m_th = 0.5 或取 top-|U|。
- 兑现程度：作者对 Table 2 的陈述是"differences across methods are often modest"；CITR 上 PSN 的 ADE 最好，但距离规则的 FDE 最好；Table 3 中 PSN 的两项安全指标均值最好。
- 失败或局限：输入维度固定，智能体更多时要先做 kNN 预筛；训练依赖代价函数模型。
- 迁移前提：把冻结预测器当作可微的下游，直接对掩码反传 ADE 或 FDE；前提是预测器对输入掩码可微，或者可以松弛成软掩码。

**D3-5　Local Non-Cooperative Games with Principled Player Selection for Scalable Motion Planning**
- 标识：Chahine, Firoozi, Xiao, Schwager, Rus，arXiv 2310.12958（检索结果标注为 IROS 2023，正文首页未核到），https://arxiv.org/abs/2310.12958
- 核实状态：读过正文
- 设定：后退时域的局部博弈规划，每个 ego 最多考虑 p 个对手（p = 1..4）；3×3 网格时可以和"完整 9 人博弈"直接比较。
- 选择器看得到的信息：位置、速度，部分方法还需要控制量和动力学（Table I）。
- 监督信号与训练目标：不训练，比较 5 种排序规则（Jacobian、Hessian、Cost Evolution、BF、CBF）和最近邻。
- 兑现程度：Fig. 2（3×3）中，基于代价敏感度的 Jacobian 和 Hessian "perform even worse than the nearest neighbor approach"；BF、CBF、Cost Evolution 优于最近邻，在 p = 1、2 时尤其明显；p ≥ 3 时可以接近完整博弈。Fig. 5（5×5）中，p = 1 时 Cost Evolution 平均越过排斥半径 60% 以上，CBF 控制在 40% 以下。
- 失败或局限：只在合成网格场景上做了实验。
- 迁移前提：它说明"对代价的局部梯度敏感度"可能不如前瞻性的风险度量；前提是第 2 节的收益主要来自未来会发生的交互。

**D3-6　Learning Sparse Interaction Graphs of Partially Detected Pedestrians for Trajectory Prediction**
- 标识：Huang, Li, Shin, Driggs-Campbell，IEEE RA-L（PDF 页眉为"Accepted December, 2021"），arXiv 2107.07056，https://arxiv.org/abs/2107.07056
- 核实状态：读过正文
- 设定：选择器和预测器**联合训练**；每个目标在每个时间步最多关注 n 个邻居，n 是超参数。
- 选择器看得到的信息：节点和边的表示，包括部分检测到的行人。
- 监督信号与训练目标：没有单独的选择监督；Edge Gumbel Selector 用 Gumbel-Softmax 采样稀疏图，温度从 0.5 线性退火到 0.03；整体最小化轨迹 MSE；另加一个全零特征的"ghost agent"来促进稀疏。
- 兑现程度：Fig. 5 给出各数据集从全连接换成最佳稀疏配置后的改进（只有图）；正文称部分检测行人越多，改进越小。
- 失败或局限：结论中写道最佳 n 依赖场景属性，"A fixed sparse hyper-parameter would constrain generalization across the scenes"。
- 迁移前提：联合训练的稀疏选择不能直接搬到冻结的 AutoBot 上；只有在允许重训或微调预测器时才适用。

**D3-7　Rethinking Trajectory Forecasting Evaluation**
- 标识：Ivanovic, Pavone，arXiv 2107.10297（v1，2021），https://arxiv.org/abs/2107.10297
- 核实状态：读过正文
- 设定：评价指标，不是选择器；规划器以代价函数的形式出现，与具体规划器无关。
- 选择器看得到的信息：不适用；指标用的是规划代价对各对象预测的梯度。
- 监督信号与训练目标：用 CIOC 从人类轨迹学一个线性代价函数 c = θ^T φ，再用 ∇_ŝ c 的大小衡量规划对每个对象预测的敏感度，并据此给 ADE/FDE 加权（式 1）。
- 兑现程度：只有玩具实验（Fig. 2）：两条 ADE/FDE 相同的错误预测，梯度大小分别为 0.90 和 0.21，piADE/piFDE 相差 25%。
- 失败或局限：作者自称是 proof-of-concept，只在简单的避碰场景中做了实验。
- 迁移前提：如果要用"规划敏感度"做选择器的监督，这是来源之一；前提是能为 ego 定义可微的规划代价。

**D3-8　Model-Aware Agent Selection via Counterfactual Sensitivity Distillation for Motion Forecasting**
- 标识：Zenodo 23137015，https://zenodo.org/records/23137015
- 核实状态：**未能访问**（两次请求均返回 HTTP 410 GONE，记录可能已撤下）。不写方法细节。
- 迁移前提：无法判断。

> **存档项版本核查（不单独成卡）**：在 arxiv.org/abs 上查了版本历史。Super Agents and Confounders（2604.03463）在 2026-10-22 出了 v2，页眉为 IROS 2026。我对比了 v1 和 v2 的全文，Conditional Information Bottleneck、inter-model 一致性分析、BeTop 联合预测实验在 v1 中都已存在，没有发现存档外的新方法细节。其他存档项的最新版本：CausalAgents 2207.03586 v2（2022-10）；You Mostly Walk Alone 2110.05304 只有 v1；2506.18291 只有 v1；2606.10688 v2（2026-06-17）；RDAR 2509.19789 只有 v1；Snapshot 2409.01971 v2（2025-01）；Co-MTP 2502.16589 v3（2025-11）；ASPILin 2405.13152 v5（2025-06）；HOIST 2312.02467 v2（2024-10）。除 Super Agents 外，没有逐一对比这些版本的内容。

### D4　误差的可预测性（6 张）

**D4-1　Multiaccuracy: Black-Box Post-Processing for Fairness in Classification**
- 标识：Kim, Ghorbani, Zou，arXiv 1805.12317（v2，2018），https://arxiv.org/abs/1805.12317
- 核实状态：读过正文
- 设定：初始模型 f0 冻结（只能黑盒访问）；在审计集上对它的**输出**做迭代后处理。
- 选择器看得到的信息：审计器用某个表示去拟合残差 f − y。比较过的表示有：用无监督 VAE 学到的图像嵌入，以及 f0 自己最后一层和倒数第二层的表示。
- 监督信号与训练目标：多准确性的定义改编自 HKRR18：对所有 c ∈ C 有 |E[c(x)(f(x) − y)]| ≤ α。审计器 A 学一个与残差相关的 h；Multiaccuracy Boost 按 h 对预测做乘法更新，并且分别在 f0 ≤ 1/2 和 f0 > 1/2 两个分区上搜索（Algorithm 1）；有"do-no-harm"保证（Theorem 3）。
- 兑现程度：PPB（Table 2）上整体错误率从 9.9% 降到 3.9%，作为对照，白盒重训为 2.2%。LFW+a 上 f0 的整体准确率为 94.4%，女性错误率 23.1%，男性 0.7%，后处理后少数子群的错误率大幅下降（Table 1）。Table 3 显示 PPB 的整体错误率用 VAE 表示为 3.9，用 f0 最后一层为 4.3，用倒数第二层为 5.1；作者原话："auditing is more effective when using an embedding … trained using an unsupervised autoencoder compared to using the internal representation of the neural network used for prediction"，同时承认 f0 的表示也"competitive"。
- 失败或局限：审计器表达力太强会过拟合审计集；残差之所以可预测，前提是 f0 在训练时对某些子群样本不足。
- 迁移前提：如果 AutoBot 的残差（例如纵向或横向偏差）在它自己的输入表示上几乎不可预测，那么换一个它没用到的表示（地图、被截断的对象）才可能审计出可修正的部分。

**D4-2　Calibration for the (Computationally-Identifiable) Masses（多校准）及 Outcome Indistinguishability**
- 标识：Hébert-Johnson, Kim, Reingold, Rothblum，arXiv 1711.08513（v2，2018），https://arxiv.org/abs/1711.08513；Dwork, Kim, Reingold, Rothblum, Yona，arXiv 2011.13426，https://arxiv.org/abs/2011.13426
- 核实状态：两篇都读过正文的相关章节
- 设定：理论工作；预测器 p̃ 与一个函数类或集合类 C。
- 选择器看得到的信息：不适用。
- 监督信号与训练目标：多校准要求 p̃ 在 C 中每个（足够大的）子集上都校准。Theorem 3 和 Theorem 4（非正式表述）证明：学一个多校准预测器，与在 C 上做弱不可知学习在计算上等价。也就是说，若残差能被 C 中某个函数预测，就能被一个弱学习器找到并用来修正；修正到没有任何 C 能预测残差时，算法停止。OI 一文（Sec. 4）证明：no-access-OI 等价于多准确性，sample-access-OI 等价于多校准，两边的区分器类与子集类互相对应。
- 兑现程度：纯理论，没有实证数字（Theorem 1 给出多校准预测器的电路规模界）。
- 失败或局限：这里的"不可预测"只相对于选定的类 C 成立；C 之外的信息（模型没看到的输入）不在保证之内。
- 迁移前提：这是任务书所要的那条表述最接近的形式化版本：充分修正后，残差对 C 类函数不可预测，只能被 C 之外的信息预测。前提是把 AutoBot 的训练看成在它的输入表示上近似做到了多准确性；论文没有证明 SGD 训练会自动达到这一点。

**D4-3　Learning Loss for Active Learning**
- 标识：Yoo, Kweon，2019，arXiv 1905.03677，https://arxiv.org/abs/1905.03677
- 核实状态：读过正文
- 设定：目标模型与损失预测模块联合训练；作者在训练后期切断损失预测模块向目标模型回传的梯度（CIFAR 在第 120 个 epoch 之后，姿态估计在第 75 个 epoch 之后）。
- 选择器看得到的信息：目标模型多个中间层的特征（GAP 加 FC 后拼接）。
- 监督信号与训练目标：作者先试了 MSE (l̂ − l)²，结果失败："failed to learn a good loss prediction module"，原因是损失的整体尺度在训练中不断变化。他们改用成对排序损失（式 2）：L = max(0, −1(l_i, l_j)·(l̂_i − l̂_j) + ξ)，其中 1 = +1 当 l_i > l_j，否则为 −1。
- 兑现程度：成对排序准确率在 CIFAR-10 上最终达到 0.9074；目标检测约 70%；人体姿态约 75%。MPII 上预测损失与真实损失的相关系数为 0.68，熵与真实损失的相关只有 0.45（Fig. 8 附近）。
- 失败或局限：作者承认在复杂任务上损失预测的准确率"relatively low"。
- 迁移前提：在冻结的预测器上训练"误差大小"或"误差方向"的预测器时，用成对或排序目标替代 MSE；前提是需要的是排序，而不是绝对值。

**D4-4　Failure Detection for Motion Prediction of Autonomous Driving: An Uncertainty Perspective**
- 标识：Shao, Xu, Peng, Li, Wang，arXiv 2301.04421，https://arxiv.org/abs/2301.04421
- 核实状态：读过正文
- 设定：预测器（GRIP+++、Trajectron++、PGP）训练好后，按不确定性分数（US）对样本排序并过滤，与"最优排序"（按真实误差）和"随机排序"比较。
- 选择器看得到的信息：预测器自身的输出，包括多条轨迹的离散度（APE、FPE）、机动分类熵、深度集成的互信息等。
- 监督信号与训练目标：不训练，直接用不确定性分数。
- 兑现程度：改进分数 IS = (AUCOC_random − AUCOC_uncertainty)/(AUCOC_random − AUCOC_optimal)。Table VII（Trajectron++，nuScenes，单模型）：minADE 的 IS = 0.730，meanADE 的 IS = 0.912。Table VIII（PGP，单模型）：minADE 的 IS = 0.242。作者原话："direct uncertainty quantification based on output results is not very outstanding"，并把原因归于 PGP 的采样和聚类。机动阶段得到的 US 用来检测轨迹阶段的高误差，"limited potential"。
- 失败或局限：效果依赖预测器结构；只用模型不确定性（MI）时检测能力不足。
- 迁移前提：IS 公式给出了"实际兑现 / 事后最优"的一个随机参照口径；前提是把"出手与否"类比为过滤。

**D4-5　Learning Through Retrospection: Improving Trajectory Prediction for Automated Driving with Error Feedback**
- 标识：Hagedorn, Distelzweig, Hallgarten, Condurache，arXiv 2504.13785（v1，2025，注明在投），https://arxiv.org/abs/2504.13785
- 核实状态：读过正文
- 设定：LAformer 加回顾模块，在闭环 rollout 上训练（不冻结）；nuScenes 每个场景 7 步，Argoverse 每个场景 5 步。
- 选择器看得到的信息：前几次预测与随后观测到的真值之间的**误差序列**。这是原预测器在单次推理时看不到的信息。
- 监督信号与训练目标：自注意力（Ret-S）或交叉注意力（Ret-C）读取误差序列，再修正当前预测，用标准轨迹损失训练。
- 兑现程度：摘要称 minADE 最多下降 31.9%。Argoverse 上与基线的差距小于 nuScenes，作者认为原因是"systematic errors reduce when training on larger datasets"。Table III 显示误差缓冲长度从 B = 1 到 2 的增益大于从 4 到 6，说明最近的误差最有用。随机丢掉 10% 的非目标对象后，有回顾的模型能部分补偿，无回顾的基线一直维持在高误差（Fig. 6）。
- 失败或局限：长时域误差的反馈来得晚，MR 的改进较小。
- 迁移前提：它支持"残差只有在获得新信息后才可预测"这一判断；但第 2 节是单帧推理，拿不到误差反馈，所以只能作为对照。

**D4-6　Sandwich-Residuals: Parameter-Efficient Test-time Adaptation of World Models**
- 标识：Soni, Sehgal, Dave, Rueckert，arXiv 2609.21740（v1，2026-09），https://arxiv.org/abs/2609.21740
- 核实状态：读过正文
- 设定：世界模型冻结；在预测器的**输入侧**（视觉和动作残差）与**输出侧**加小残差网络，用自监督预测误差在线优化。
- 选择器看得到的信息：冻结编码器的表示、动作、本体感知。
- 监督信号与训练目标：模型自身的自监督预测误差，不用奖励或标签。
- 兑现程度：这是**输入修正与输出修正的直接比较**。Table V 的路径消融（成功率 %）：Medium Maze 完整配置 65.6，去掉输出残差降到 56.4，去掉输入残差为 64.4，即作者所说的"output-side correction accounts for most of the improvement"；PushT 完整配置 87.6，去掉输出残差降到 72.0，去掉输入残差降到 71.2，即"neither side … alone is sufficient"。
- 失败或局限：作者原话："information distorted or lost inside the frozen encoder cannot be fully recovered downstream"；只在仿真中做了实验。
- 迁移前提：领域不同（世界模型的分布偏移，不是轨迹预测），但它是检索中找到的唯一一个在同一冻结模型上并列消融"改输入"与"改输出"的工作；哪一侧占主导取决于偏移类型。

> 任务书点名的"直接修正输出与改变输入的直接比较"：在轨迹预测领域**没有找到**，只找到 D4-6 这个世界模型上的例子。

### D1　冻结大模型的上下文选择（6 张）

**D1-1　Learning To Retrieve Prompts for In-Context Learning (EPR)**
- 标识：Rubin, Herzig, Berant，arXiv 2112.08633（检索结果显示 NAACL 2022），https://arxiv.org/abs/2112.08633
- 核实状态：读过正文
- 设定：推理 LM 冻结（GPT-Neo、GPT-J、GPT-3、Codex）；从训练集中检索示例填满 2048 token 的上下文。
- 选择器看得到的信息：测试输入 x（双编码器做稠密检索）。
- 监督信号与训练目标：对每个训练样本 (x,y)，先用 BM25(y) 取 L = 50 个候选，用打分 LM 计算 Prob(y | e, x)，取 top-k 为正例、bottom-k 为负例（k = 5）。然后用 DPR 式的对比损失训练：负对数似然 −log [e^{sim(x,e⁺)} / Σ e^{sim(x,e)}]，负例包括 1 个难负例和 batch 内的样本。
- 兑现程度：原文设了两个**事后 oracle**：BM25-ORACLE 和 LM-ORACLE，后者在测试时用 y_test 让 LM 给候选排序，作者称之为 EPR 的上界。Table 2（GPT-Neo 开发集）：BREAK 上 RANDOM 1.7、BM25 26.0、EPR 31.9、LM-ORACLE 43.1；MTOP 上为 7.3、52.9、64.2、71.6；SMCALFLOW 上为 8.9、46.1、54.3、73.7。（换算：以 BM25 为基线，EPR 兑现了到 LM-ORACLE 差距的约 35%、60%、30%。）单示例设定下，ANYCORRECT-ORACLE 为 53.6%，比 LM-ORACLE 高 20 个百分点（Table 4）。
- 失败或局限：作者原话："The performance of LM-ORACLE is substantially higher than EPR"。BRUTEFORCE（随机采 200 个候选）比 BM25 更差。
- 迁移前提：EPR 用"冻结模型反馈的 top-k 对 bottom-k"做对比学习，而不是回归；前提是先由一个便宜的候选生成器（类比距离规则）圈出高质量候选。跨模型迁移：用 GPT-Neo 打分训出的检索器用于 GPT-J、GPT-3、Codex，仍比基线高 2–8 分（Table 5）。

**D1-2　Learning to Retrieve In-Context Examples for Large Language Models (LLM-R)**
- 标识：Wang, Yang, Wei（Microsoft），arXiv 2307.07164，https://arxiv.org/abs/2307.07164
- 核实状态：读过正文
- 设定：LLM 冻结（LLaMA-7B 做打分和评测）；30 个任务，检索 8 个示例。
- 选择器看得到的信息：测试输入（双编码器检索器）。
- 监督信号与训练目标：先训练一个交叉编码器奖励模型，在 1 个正例和 N 个难负例上做交叉熵；再把它蒸馏给双编码器，损失为 L = KL(p_reward ‖ p_retriever) 加 InfoNCE，可以迭代。
- 兑现程度：Table 1 平均分：BM25 63.5，LLM-R 迭代 1 次 65.7，迭代 2 次 66.5，之后不再提升。Table 2：直接用 LLM 对数似然作蒸馏目标比用奖励模型低 0.5，作者原因是"feedback scores … concentrated in a very narrow range, while other scores are more dispersed"。跨 LLM 迁移（Table 4，相对 BM25 的平均提升）：GPT-Neo-2.7B +7.4，LLaMA-13B +4.2，gpt-3.5-turbo +0.4。
- 失败或局限：闭卷问答和常识推理对示例质量不敏感；对强模型增益很小。
- 迁移前提：如果原始反馈分数的尺度在样本之间差异很大（类比第 2 节的重尾收益），先训一个奖励模型再蒸馏，比直接拟合原始分数更好；前提是有足够多的训练场景来支撑一个交叉编码器。

**D1-3　REPLUG: Retrieval-Augmented Black-Box Language Models**
- 标识：Shi, Min, Yasunaga, Seo, James, Lewis, Zettlemoyer, Yih，arXiv 2301.12652（v4），https://arxiv.org/abs/2301.12652
- 核实状态：读过正文
- 设定：LM 是黑盒、冻结的；只训练检索器；检索 top-20 文档。
- 选择器看得到的信息：输入上下文 x。
- 监督信号与训练目标（LSR，Sec. 4）：最小化 KL(P_R(d|x) ‖ Q_LM(d|x,y))，其中 Q_LM 是 LM 在给定文档 d 时对真值续写 y 的似然经 softmax 归一化后的分布，温度为 0.1；用 GPT-3 Curie 做监督。
- 兑现程度：摘要称 LSR 让 GPT-3 (175B) 的语言建模提升 6.3%，Codex 五样本 MMLU 提升 5.1%；不加 LSR 的 REPLUG 让 Codex MMLU 提升 4.5%（Sec. 1）。
- 失败或局限：原文没有报告与事后最优的差距。
- 迁移前提：选择器的目标分布直接取冻结模型在各候选下的损失经 softmax 归一化的结果（类比按真值 ADE 构造软目标）；前提是对每个训练场景都能对全部候选跑一遍冻结模型。

**D1-4　Compositional Exemplars for In-context Learning (CEIL)**
- 标识：Ye, Wu, Feng, Yu, Kong，2023，ICML（PMLR 202），arXiv 2302.05698，https://arxiv.org/abs/2302.05698
- 核实状态：读过正文
- 设定：LM 冻结；选的是**示例子集**，而不是逐个选示例；12 个数据集。
- 选择器看得到的信息：测试输入，以及候选之间的相似度。
- 监督信号与训练目标：条件 DPP，核矩阵 L̃ = Diag(r)·L·Diag(r)，其中 r_i 是相关性，用 λ 权衡相关性与多样性。每个训练样本采 50 个候选子集（每个子集 16 个示例），以 LM 对答案的概率为子集得分，用成对 margin 损失训练，margin 按两个子集的秩差缩放（Sec. 3.2）。推理时做 DPP 的 MAP。
- 兑现程度：作者称优于 EPR 等基线（Table 2；该表在 PDF 转文本后列序错乱，本卡不引用其数字）。跨 LM 迁移（Fig. 2 左，只有图）：在 GPT-Neo 上训出的检索器用于 GPT2-XL 时，在 SST5、QNLI、MTOP 上与专门训练的相当。跨数据集迁移：NLI 上训出的检索器几乎不能迁移到非 NLI 任务。
- 失败或局限：需要用 EPR 初始化（Sec. 4.7）；没有报告事后最优。
- 迁移前提：适用于成员之间有交互、需要整体选子集的情形；第 2 节是单次替换，且收益近似可加，所以只有在考虑多次替换时才相关。

**D1-5　Datamodels: Predicting Predictions from Training Data**
- 标识：Ilyas, Park, Engstrom, Leclerc, Madry，2022，arXiv 2202.00622，https://arxiv.org/abs/2202.00622
- 核实状态：读过正文（Sec. 3–4 与附录的噪声部分）
- 设定：选的是**训练集**子集，而不是推理上下文；CIFAR-10 和 FMoW 上训练了 30 万和 15 万个模型（α = 50%）。
- 选择器看得到的信息：子集的指示向量 1_S。
- 监督信号与训练目标：线性数据模型 g(S) = θ^T 1_S，用 LASSO 拟合目标样本上的 margin。
- 兑现程度：线性模型预测的 margin 与真实 margin 的 Pearson r > 0.99（Sec. 1 贡献列表；Fig. 5 中 Spearman 为 0.991–0.997）。**注意：真实值是同一子集上 T = 100 个模型的平均**（Fig. 5 图注），反事实实验中每个点平均 T = 20 个模型（附录 F）。约 50% 的 CIFAR-10 测试样本删掉少于 200 个特定训练点就会翻转。
- 失败或局限：作者定义了 OPT，即训练非确定性带来的不可约噪声，并指出要足够大的 T 才能压低噪声（附录 F.6）。
- 迁移前提：给"效应近似可加"提供了参照，但它的可加性是对多次重训平均后的期望输出；第 2 节的 R² ≈ 0.96 是对单个冻结模型而言的，两者口径不同。

**D1-6　In-context Example Selection with Influences**
- 标识：Nguyen, Wong，arXiv 2302.11042（v2，2023），https://arxiv.org/abs/2302.11042
- 核实状态：读过正文
- 设定：LLM 冻结；8 个 LLM，9 个 SuperGLUE 任务；k 取能装进上下文的最大数量；按**任务**选一组固定示例，不是逐个测试样本选。
- 选择器看得到的信息：随机子集 S_i 在验证集上的表现 f(S_i)。
- 监督信号与训练目标：上下文影响力（式 1）：I(x_j) = (1/N_j) Σ_{S_i ∋ x_j} f(S_i) − (1/(M − N_j)) Σ_{S_i ∌ x_j} f(S_i)，取影响力最大的 k 个。另有一个变体：在 ICL 上拟合线性数据模型。
- 兑现程度：在 LLaMA-13B 上，用影响力最高一档的示例构造提示，比用最低一档的高出最多 16.3%（摘要、Sec. 1）。
- 失败或局限：估计精度依赖子集数 M；选出的是任务级的固定提示。
- 迁移前提：影响力就是"包含它时的平均表现减去不包含它时的平均表现"，与第 2 节"换入对象效应 + 换出对象效应"的可加分解同构；前提是用作场景级而非全局的估计。

### D5　事后最优差距的方法论（5 张）

**D5-1　Coarse-to-fine n-best parsing and MaxEnt discriminative reranking**
- 标识：Charniak, Johnson，2005，ACL（Anthology P05-1022），https://aclanthology.org/P05-1022.pdf
- 核实状态：读过正文
- 设定：生成式句法分析器固定，产生 50-best 句法树；重排器从中选 1 个。
- 选择器看得到的信息：每棵树的特征向量（约 115 万个特征，包括 log p(y)）。
- 监督信号与训练目标：正则化 MaxEnt。由于正确的树常常不在 n-best 中，训练时把 n-best 中 f-score 最高的那些树 Y⁺(s) 作为目标（Sec. 4），并用 20 折交叉验证生成训练用的 n-best。
- 兑现程度：Table 2 给出 oracle f-score 随 n 的变化，1-best 为 0.897，50-best 为 0.968；重排器达到 91.0（摘要）。（换算：兑现了 1-best 到 oracle 差距的约 18%。）
- 失败或局限：作者原话："our reranker does not achieve anything like the oracle f-score"。
- 迁移前提：经典的"oracle 上界与实际重排"对照；前提是 oracle 由真值事后挑出，与第 2 节的事后最优在形式上相同。

**D5-2　Discriminative Reranking for Neural Machine Translation (DrNMT)**
- 标识：Lee, Auli, Ranzato，2021，ACL-IJCNLP（Anthology 2021.acl-long.563），https://aclanthology.org/2021.acl-long.563.pdf
- 核实状态：读过正文
- 设定：NMT 模型固定，beam 50；重排器从 50 个假设中选 1 个。
- 选择器看得到的信息：源句加单个假设（预训练 XLM-R 式 transformer）。
- 监督信号与训练目标：最小化 KL(p_T ‖ p_M)。p_M 是 n-best 上的 softmax；p_T 是句级 BLEU 先做 min-max 归一化、再除以温度 T 后的 softmax（Sec. 3–4）。取 T = 0.5，比用原始 BLEU 训练高 0.4 BLEU（Sec. 6.3 消融）。
- 兑现程度：Table 2（测试集，beam 50）：De-En 上 beam 27.7、DrNMT+NCD 31.8、oracle 37.4；En-De 为 26.6、29.7、35.9；En-Ta 为 6.0、6.5、9.5；Ru-En 为 34.3、37.3、47.0。（换算：兑现了 beam 到 oracle 差距的约 42%、33%、14%、24%。）作者对 oracle 的说明是"may be not achievable because of uncertainty in the translation task"。
- 失败或局限：模型很大，要靠预训练和反译数据增强；随机初始化的重排器低 0.8 BLEU（Sec. 6.3，Table 4）。
- 迁移前提：这是一个"列表级 KL 加归一化温度"训练选择器的现成方案，正是为了不做逐候选回归；前提是同一上下文里的候选能放在一起做 softmax。

**D5-3　Gaming Fluency: Evaluating the Bounds and Expectations of Segment-based Translation Memory**
- 标识：Henderson, Morgan（MITRE），2005，ACL Workshop（Anthology W05-0832），https://aclanthology.org/W05-0832.pdf
- 核实状态：读过正文
- 设定：翻译记忆检索返回 n 个候选，再从中选 1 个。
- 选择器看得到的信息：各种 MT 指标与源句参考的相似度。
- 监督信号与训练目标：不训练，比较 BLEU、WER-g、ROUGE、TF-IDF、PER、**random** 以及组合指标。
- 兑现程度：Fig. 3 给出 oracle BLEU 随 n 的增长：n = 1 为 5.87，5 为 8.47，10 为 9.51，50 为 12.09，100 为 13.18，500 为 15.36，1000 为 16.29，全部为 17.69。作者原话："As the list length is increased by a factor of ten, the oracle upper bound on performance increases by roughly 3 points of bleu"。Table 3（top-100）：最佳组合 6.56，BLEU 6.20，**random 3.32**（从 top-100 中随机选的期望得分）。（换算：最佳选择器只兑现了 1-best 到 oracle@100 差距的约 9%。）
- 失败或局限：领域较老（翻译记忆）；没有有监督的重排，作者把它留作未来工作。
- 迁移前提：同时给出 oracle 随候选数的增长和随机选择的期望，可以作为"按候选数校正 oracle"和"随机下限"的参照；前提是第 2 节每个场景的候选数 14×L 差异很大（L 的中位数 31，最大 292）。

**D5-4　ICON Challenge on Algorithm Selection**
- 标识：Kotthoff, Hurley, O'Sullivan，arXiv 1511.04326（2015），https://arxiv.org/abs/1511.04326
- 核实状态：读过正文
- 设定：ASlib 的 13 个场景，每个场景 10 次划分；逐实例选求解器。
- 选择器看得到的信息：各参赛系统的实例特征。
- 监督信号与训练目标：评测方法：把 PAR10、误分类惩罚和求解数都归一化到 0（VBS）到 1（SB，单一最佳求解器）之间（式 1），并用 1000 次 bootstrap 估计排名的稳定性。
- 兑现程度：作者原话："All systems perform well on average, closing more than half of the gap between virtual and single best solver"（Table 2）。
- 失败或局限：前两名非常接近，排名对 bootstrap 敏感（Table 3）。
- 迁移前提：用"SB 到 VBS 的差距被关闭了多少"作为统一口径；对应到第 2 节，可以取"默认最近 14 个 = SB，事后最优 = VBS"。

**D5-5　Graph Neural Network-based Algorithm Selection for the Traveling Salesman Problem: A Systematic Study of Cost and Rank Losses under Distinct Budget Regimes**
- 标识：Li, Yang, Lu, Misir（Duke Kunshan），arXiv 2607.18632（v1，2026-07），https://arxiv.org/abs/2607.18632
- 核实状态：读过正文
- 设定：5 个 TSP 求解器，10 s 和 60 s 两种预算；300 个测试实例。
- 选择器看得到的信息：原始图（GNN）。
- 监督信号与训练目标：逐一比较代价回归（MSE、MAE、Huber）、排序（RankNet、ListNet、LambdaRank）以及 0.5:0.5 的混合；目标是实例内归一化后的代价。
- 兑现程度：10 s 时 VBS 为 −0.5069，SBS 为 −0.4481，最佳选择器 MAE+LambdaRank 为 −0.4912；按代价计，聚合关闭比例为 0.7328；只在非并列子集（166/300）上计算的逐实例平均关闭比例为 0.4873；按名次计，聚合关闭比例为 −0.0182。纯 ListNet 名次最好，但代价不如混合损失。60 s 时并列率为 96.3%，Huber+ListNet 的聚合关闭比例为 0.6582，只有 11/300 个实例存在 SBS–VBS 差距（Table 3、5）。
- 失败或局限：作者承认最佳配置是在测试集上挑出来的，后续分析"post-selection and exploratory"；VBS 的 argmin 会忽略并列最优。
- 迁移前提：它把"聚合关闭比例"与"逐实例关闭比例（排除并列）"分开报告，并单独报告并列率；前提是第 2 节也有大量"事后最优 ≈ 不替换"的场景。

---

## 2. 排序表

### D2（迁移到第 2 节问题时最可能有效 → 最不可能）

| 名次 | 卡片 | 一句话理由 |
|---|---|---|
| 1 | D2-1 L2D 代价敏感交叉熵 | 直接利用每个动作都已知的收益，有一致性证明，并且自带"不出手"类，与第 2 节的数据形态（每场景完整反馈加阈值决策）最贴合。 |
| 2 | D2-2 LTR 视角的 DFL | 列表或成对损失只学同一场景内的相对次序，回避了标签尺度和重尾问题；还可以只在缓存的候选子集上训练。 |
| 3 | D2-4 MAPF 期望得分回归 | 直接优化"按 softmax 策略选择时的期望得分"，并有证据表明以准确率为目标会损害实际收益。 |
| 4 | D2-3 多动作策略学习 | 用"选中动作收益之和"做目标，把选择器写成受限策略类直接求最优，有后悔界。 |
| 5 | D2-9 Inference on Winners | 能校正"预测 +88 mm、实际 −46 mm"这种被选中者的系统性高估，可直接用来设出手阈值。 |
| 6 | D2-8 SelectiveNet | 在给定出手率下联合优化选择头，并给出覆盖率被违反的经验证据。 |
| 7 | D2-5 SPO+ | 有一致的凸替代，但它的优势依赖于模型设定错误，而且原文说明设定正确时与最小二乘没有先验优劣。 |
| 8 | D2-7 扰动优化器 | 对单选 argmax 而言近似于平滑后的交叉熵，只用最佳动作做监督，不用收益大小。 |
| 9 | D2-10 DFL 基准综述 | 提供跨问题的经验对照，但多数基准问题的结构（线性规划或整数规划）与"单选、几百个动作"相距较远。 |
| 10 | D2-6 ETO 快速率 | 是反证材料：在价值模型设定正确时，先回归再取最大更好；它解释失败原因，不提供新的选择器。 |

### D3（迁移到第 2 节问题时最可能有效 → 最不可能）

| 名次 | 卡片 | 一句话理由 |
|---|---|---|
| 1 | D3-1 LOO 敏感度蒸馏（Zenodo，仅摘要） | 唯一一个设定为"冻结预测器 + 固定名额 + 学到的选择器对比邻近规则"的工作，且报告了正增益和穷举子集分析；但只能读到摘要。 |
| 2 | D3-4 PSN | 通过固定的可微下游直接反传选择掩码，等价于用下游误差而不是代理标签监督选择器。 |
| 3 | D3-3 注意力即重要性 | 用数字表明"对输出的影响"和"对误差的影响"相关性很低（0.477 对 0.228），可以直接拿来判断敏感度类监督是否可用。 |
| 4 | D3-2 CBP 互信息剪枝 | 给出了学到的交互分数与距离规则在不同名额下的直接比较，名额大时距离规则胜出。 |
| 5 | D3-5 局部博弈选人 | 有完整博弈作为参照，并显示代价梯度敏感度（Jacobian/Hessian）不如最近邻。 |
| 6 | D3-7 PI-metric | 提供了一个规划敏感度的监督信号定义，但只有玩具实验。 |
| 7 | D3-6 Gumbel 稀疏图 | 选择器与预测器联合训练，不能直接用于冻结的 AutoBot。 |
| 8 | D3-8 Zenodo 23137015 | 无法访问，无法判断。 |

---

## 3. 两句话的事实结论

(a) **没找到**：在冻结的轨迹预测器、固定名额的设定下，没有任何能读到的工作报告学到的选择器兑现了事后最优空间的多大比例。最接近的是 D3-1（Zenodo 23266553，冻结预测器、K 名额、对比邻近规则有正增益，但正文在禁运期，描述页没有给出相对事后最优的比例），其次是 D3-2（只对比距离规则，没有事后最优）。

(b) **没找到**把"事后最优空间"本身校准到安慰剂或零参照的工作（例如在无信号的预测器上计算 oracle，或按候选数扣除纯噪声带来的极值增益）。只找到把随机选择作为下限、与 oracle 并列报告的做法：D5-3 给出随机选择的期望与 oracle 随候选数的增长，D4-4 用随机排序作分母的 IS，D1-1 的 RANDOM 列，D5-5 单独报告并列率与非并列子集。
