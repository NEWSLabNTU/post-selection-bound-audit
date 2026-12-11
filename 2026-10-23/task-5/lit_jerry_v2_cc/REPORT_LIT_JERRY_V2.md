# 文献检索 v2 报告：不穷举也能得到（或可信地估计）agent 替换 oracle 吗？

日期：2026-11-10。执行：Claude Code（本机）。PROMPT `PROMPT_LIT_JERRY_V2.md`，SHA256 `315f8d63c38fb747fa499416af133febb6067f26228bea396903c257bc6bcb9a`（开始前已核，一致）。初版 `..\lit_jerry_efficient_oracle\LIT_JERRY_EFFICIENT_ORACLE.md` 的 SHA256 `58be4618…29f8` 也已核，一致。

**标注**
- [核实·主]：主代理用脚本取回页面原文并看过命中处上下文（`VERIFY_LOG.md`），或亲自读过本地文件。
- [核实·子]：只有子代理一层核实（经 WebFetch 小模型转述），主代理没有抽到。
- [记忆]：未核实。[推断]：本报告的推理。【估计】：数量级估计，不是实测。
- 文献用方括号编号，对应第 10 节；卡片编号（如 S1-01）对应 `PAPER_CARDS.md`。

**检索范围**：7 个检索流，112 张卡片（A 级 26 张），两轮滚雪球。所有"未见"都只指这个范围。

---

## 1. 一页结论

1. **单 swap 穷举在我们的规模下不贵。** 每窗 1+K+K·L_w 次前向。假设每窗 N_w 都是 40，development 上限 2,920 窗共约 111 万次前向；按本机能找到的唯一 GPU 实测（AutoBot 训练步，约 1,051 样本/秒，`..\cl121_trainspeed_241\REPORT_CL121.md` 第 88 行 [核实·主]）折算，约 18 分钟。N_w 都是 80 时约 274 万次，按 250 / 1000 / 4000 前向/秒三档为 3.0 小时 / 46 分钟 / 11 分钟【估计】。纯推理吞吐没有实测，Wayformer 没有任何实测，逐窗 N_w 分布没有登记。在这些前提下，**对 r=1 用抽样或代理替换穷举，省下的算力很少，却要放弃 "exact full-outside swap oracle" 这个名称**。
2. **"统计问题"这句话在两个位置成立，在一个位置不成立。**
   - 成立①：均值型的量（R_swap、F excess 里的行期望、任何"逐窗量的总体均值"）。"廉价代理覆盖全部单元 + 随机子集做精确计算 + 校正"有成熟理论和有效置信区间：prediction-powered inference [1][2]、active statistical inference [3]、分层 PPI [4]，以及它们在调查抽样里的原型（两阶段抽样、差分/回归估计量、控制变量）[6][8]。PPI 的附录 B 处理的正是"有限总体、全体有预测、均匀无放回子集有精确值"的设定 [核实·主]。
   - 成立②：把"窗口"当抽样单元。对一个随机窗口子集做穷举，得到这些窗口的精确 H_w；其余窗口只有廉价下界（例如贪心搜索值）。H 的总体均值是"逐窗量的均值"，所以 PPI 式估计量直接适用，并带有效区间 [推断]。这对多 swap 有用，对单 swap 没有必要。
   - 不成立：**单窗内**的最大值。窗内每个动作一次前向就得到精确值，没有噪声。只评估一部分动作得到的最大值，逐窗不大于真值，是确定性的单侧下界，不是统计区间。Best-arm 理论的样本复杂度随噪声方差缩小，噪声为零时退回"每个动作评估一次"[推断，依据 17、19]。本次检索范围内没有见到"对有限集合上确定性函数的最大值，用代理校正并给出有效上界"的方法。
3. **一阶（梯度）近似相对精确真值的命中率不稳，且对我们的主损失有结构性盲区。** Taylor 准则对逐个移除 oracle 的 Spearman：逐层 0.58–0.81，跨层不归一化 0.02–0.37 [42，核实·主]；edge attribution patching 对精确 patching 的 R²=0.27 [40，核实·主]；EAP-IG 的 Pearson 高于 0.8 [41，核实·主]。这些都来自可微指标。我们的主损失 J 是 Top-1 ADE：Top-1 模态不变时，J 的梯度不经过模态置信度头，所以一阶估计对"swap 是否触发 m0→m1 切换"不敏感 [推断]。本次检索范围内没有找到讨论"含 argmax 的指标上一阶归因精度"的文献。
4. **多 swap 是"避免穷举"真正有意义的地方。** r=2 的每窗动作数按定义不同为 29,575 / 59,150 / 132,496（K=14、N=40）；development 全量穷举约 0.86 亿到 3.9 亿次前向，按 1000 前向/秒为 1 到 4.5 天【估计】。r=3 全量穷举在三档吞吐下都以月或年计。文献对"加性/贪心近似找最优子集"给的是反面证据：个体效应即使精确，按单项之和取最大也会选错 [31]；在 OLS 上的系统比较里，只有递归贪心没有在任何测试中失败 [32，摘要级]。
5. **Jerry 可能指的工作**（全部 [推断]）：最可能是①Shapley 值的蒙特卡洛抽样一类（轨迹预测里已有应用）；其次是②"代理 + 小规模精确子集 + 统计校正"（PPI、两阶段抽样）；再次是③bandit / 贝叶斯优化式的最优动作搜索；④梯度式 attribution patching。口头确认问句见第 7 节。
6. **新意判断**（限检索范围）：近似方法本身已被大量研究。"用精确穷举真值评测廉价估计器"在别的领域已有多例（[42][39][35][23][51]），在运动预测的**单删**上也已有 [57]；在"固定预算下替换输入 agent（swap）、以 Top-1 ADE 计、逐窗取 max"这一组合上，本次检索范围内未见。"给 oracle headroom 配置信区间"在驾驶/轨迹预测方向本次检索范围内未见。风险项：[58]（文件禁运，自述有"穷举子集分析"，内容不可读）。
7. **对设计的建议**：r=1 保留精确穷举作主结果；把"廉价估计器评测"（路线 A）和"多 swap 的搜索 + 随机校准子集 + PPI 式区间"（路线 B）写成次要或探索性分析，在第一次看 dev oracle 标签之前登记；两条都不进确认性假设族。需要用户裁定的 12 项在第 9 节。

---

## 2. 初版的问题及更正

| # | 初版写法 | 问题 | 更正 |
|---|---|---|---|
| 1 | "我们的 minADE/minFDE 对多个模态取最小值，不光滑" | 主损失写错 | 主损失 J = ego Top-1 ADE（前 3 秒）；minADE@6 是次要指标。不光滑来自 Top-1 模态的 argmax 切换。后果比"取 min"更具体：在 Top-1 不变的区域内 J 可微，但梯度不含模态置信度头的贡献，一阶估计对切换没有信号 [推断，见 S4 专项二]。凡依赖"取 min"的论证作废。 |
| 2 | "每窗 378 次精确穷举" | 把示例当固定值 | 378 = K(N−K+1) = K 个删除 + K·L 个 swap，是 K=14、N=40 的示例。swap 动作数是 K·L_w = 364；协议 v0.70 草案 §11 的每窗前向数是 1+K+K·L_w = 379 [核实·主]。真实 N_w 分布未登记；task-5 里没有找到更新的逐窗计数。 |
| 3 | 没有检索"代理 + 小规模精确子集" | 漏掉最字面的"统计"路线 | 新增 S1 流 18 张卡片与 S7 的 3 张 A 级卡片：PPI [1]、PPI++ [2]、active inference [3]、分层 PPI [4]、有限总体的 active inference [13]、矩阵补全作控制变量 [14]，以及调查抽样的原型 [6][8]。 |
| 4 | 把 oracle 当成一个量来讨论 | 没有按估计量区分 | 第 4 节的估计量表：总体均值 / 逐窗极值 / 训练标签，三类能省什么、保证是什么、偏差方向各不相同。 |
| 5 | 只讨论近似 | 没有考虑保持精确的加速 | 新增 S5 流：结论是 AutoBot 可缓存的子计算约 30%【估计】、Wayformer 约 49%–60%【估计】，都要重写注意力；批量前向是不改计算图的省法；批大小会改变浮点结果（第 3 节 Q2、第 8 节）。 |
| 6a | ContextCite 的会议为 [记忆] | — | NeurIPS 2024，论文集页 [核实·主]。 |
| 6b | Koh & Liang "不重训就近似移除某个训练点的影响"为 [记忆] | — | 正文 §4.1：对一个测试点、影响最大的 500 个训练点逐个移除并重训，预测与实际变化 "matched closely"；非凸 CNN 上 Pearson R=0.86 [44，核实·主]。它不是对全体训练点的对比。 |
| 6c | TracIn "检查点上梯度点积求和"为 [记忆] | — | TracInCP = Σ_i η_i ∇ℓ(w_{t_i}, z)·∇ℓ(w_{t_i}, z′)，带学习率权重 [46，核实·子；未被抽中，主代理没有复核]。 |
| 6d | Zhang et al. CVPR 2022 "白盒梯度 + 黑盒"为 [记忆] | — | 白盒 PGD；黑盒 PSO，10 个粒子，最多 100 次迭代 [59，核实·主]。 |
| 6e | 2 个动作共 34,398 种（假设槽位置换不变） | 把"删 2 个、补 0/1/2 个"合在一起数，与第 1 节动作语义不符 | 按第 1 节语义重算（`cost_table.py` 表 5）：恰好 2 次 swap，K=14、N=40 时，M-set 29,575；M-ord 59,150；M-path 132,496。定义见第 3 节 Q3。 |
| 7 | "抽 m 个动作命中唯一最优的概率 m/378；90% 需约 340 次" | 分母用错 | 分母是 swap 数 364：m/364；达到 0.9 需要 m ≥ 328（`cost_table.py` 表 5）。 |
| 8 | Molchanov 的三个 Spearman 区间 | — | 主代理重排了表 1，初版的三个区间是对的：逐层 0.58–0.81，跨层未归一化 0.02–0.37，归一化 0.55–0.78。本次 S4 子代理的卡片反而写窄了，已更正（`VERIFY_LOG.md`）。 |
| 9 | "加性分解：K 次删除 + (N−K) 次替换进删除效应最小的槽位" | 说法不精确 | "只补入 i、不删除"的输入有 K+1 个对象，模型无法表示，所以 i 的主效应不能单独测，只能从 swap 表的抽样格子里用二因素可加拟合识别 [推断，S3 的 G3]。 |

初版里这次没有重新核对的数字：FastSHAP 的 1,200–2,000 次评估（S3-15 未被抽中）、Basu 等 [45] 的相关系数（S4-08 未被抽中；子代理这次读到的行与初版引用的行不完全相同：共同的两行——小 CNN/MNIST 0.95/0.87、ResNet-50/MNIST 0.24/0.22——一致，初版的 ResNet-18/CIFAR-100 一行这次没有读到）、Hazard 等的 0.477 / 0.228（来自 cl112 #5，本次没有重开）。

---

## 3. Q1–Q6 的回答

### Q1 哪些文献在不穷举的前提下求出或估计离散输入干预的最大值、最小值、均值或排序？在精确真值下的误差证据是什么？

每一行先写清比较的两个量。

**(a) 均值：代理 + 随机精确子集**

| 文献 | 比较的是什么（度量；基线） | 数字与出处 | 真值 | 核实 |
|---|---|---|---|---|
| PPI [1] | 达到同一结论所需的精确标注数；PPI 对只用精确标注的经典推断 | 316 对 799；5,569 对 6,653 等六组（§3 Table 2） | 全量真实标签 | 核实·主 |
| Active inference [3] | 标注预算；主动抽样 对 经典推断、对 均匀抽样 | 省 >85%、>70%（两个民调问题）；相对均匀抽样约 25%（§8） | 全量真实标签 | 核实·主 |
| 分层 PPI [4] | 区间宽度相当时的人工评分数；分层 PPI 对 经典 | 300 对 600（§5.2） | 人工评分 | 核实·主 |
| 控制变量 [9] | 人工标注成本；自动指标作控制变量 对 只用人工 | 只省 7–13%（摘要） | 人工评分 | 核实·子，未抽查 |
| 控制变量 [10] | 同上 | 现成评估器省 5.7%–12.2%，微调后 10.9%–24.8%（Table 1）；方差 = (1−ρ²)×原方差（Prop. 4.1） | 人工评分 | 核实·子，未抽查 |
| 有限总体 active inference [13] | 有效样本量；对强基线 | 最多 5 倍（摘要） | 题库全量 | 核实·主（摘要） |
| 矩阵补全作控制变量 [14] | 区间宽度；对经典推断 | 最多缩小 30%（引言） | 分数矩阵全量 | 核实·主 |

读法：能省多少取决于代理与精确值的相关 ρ，文献里的实测从个位数百分比到 85% 都有。不能事先假定我们的代理落在哪一档。

**(b) 最大值 / top-k：代理排序后精确验证**

| 文献 | 比较的是什么 | 数字与出处 | 真值 | 核实 |
|---|---|---|---|---|
| Graff 等 [23] | top-k 召回；代理引导的迭代筛选 对 全库穷举打分 | 评估 2.4% 找回 top-50000 的 87.9%（9,950 万库）；top-1000 的 97.7%（210 万库）；但 1 万小库评估 6% 只找回 top-100 的 51.6%–66.8% | 全库穷举打分（查表） | 核实·主 |
| Kang 等 [24] | 达到召回/精确率目标的失败率；无置信界的朴素阈值法 | 失败率最高 75%（§6.2）；带抽样与置信界的方法质量最多提高 30 倍 | oracle 标注 | 核实·主 |
| Everest [25] | 交给 oracle 的帧比例；Top-K 查询 | 0.16%–0.76% 的帧；效率 14.3×–20.6×；精确率门槛 0.9 | oracle 逐帧打分 | 核实·主 |
| AtP* [39] | 把真 top-K 全部验证到所需的前向次数；一阶排序 对 知道真实排序的 oracle | 定量结果只在图中，没有读出；失效模式：注意力饱和、直接与间接效应相消 | 逐节点精确 patching | 核实·主（文字部分） |
| GCG [47] | 攻击成功率；梯度出候选 + 精确前向选最优 对 只用梯度 | 88% / 57%，只用梯度或连续松弛的两个基线为 0%（Table 1，后者未抽查） | 无穷举真值 | 核实·主（88/57） |

读法：这一类的保证都不是对"最大值的数值"的。Graff 的小库结果提示：候选池越小，同比例预算的召回越低；我们单窗只有几百个动作，比它最小的库还小两个数量级 [推断]。

**(c) 排序：一阶近似对逐个移除的精确值**

| 文献 | 比较的是什么 | 数字与出处 | 核实 |
|---|---|---|---|
| Molchanov 2017 [42] | Spearman；Taylor 准则 对 逐个移除 feature map 的 oracle | 逐层 0.58–0.81；跨层不归一化 0.02–0.37；加逐层 ℓ2 归一化 0.55–0.78（表 1，五组） | 核实·主 |
| Molchanov 2019 [43] | 同上，换了线性化位置 | 0.932–0.999；同一公式把 gate 放在 BN 之前跌到 0.275 | 核实·子，未抽查 |
| Syed 等 [40] | R²；edge attribution patching 对 精确 patching 分数 | R²=0.27，斜率 0.531（§5.1） | 核实·主 |
| Hanna 等 [41] | Pearson；EAP-IG 对 精确 patching | 高于 0.8；但 IOI 上 EAP/EAP-IG 回路的 faithfulness 停在精确 patching 之下 | 核实·主 |
| Zhang & Wang [48] | 一阶误差的来源 | 网络级 Hessian 比局部曲率大 2–66 倍，二者相关 r=0.04 | 核实·主 |
| Koh & Liang [44] | Pearson；影响函数 对 LOO 重训（只在选出的高影响点上） | R=0.86（非凸 CNN）；hinge 换成平滑版后 R=0.95 | 核实·主 |

**(d) 回归代理与交互**

- Datamodels [28]：代理预测的效应与重训得到的实际效应 Spearman ρ=0.98（CIFAR-10）、0.94（FMoW）[核实·主]。这衡量的是"对给定集合的效应预测"，不是"是否找到了最优集合"；它的"真值"是多次重训的平均。
- ContextCite [27]：论文称 leave-one-out 是 top-k log-probability drop 指标的 oracle [核实·主]。结果数值只在图里。
- SPEX [29]、ProxySPEX [30]：在代理上求"移除 r 个特征使输出变化最大"的集合，再到真模型上读数；没有以穷举最优作分母 [核实·子对正文的转述；主代理只核了摘要数字]。
- MISS [31]：定理 3.5 等给出反例——个体效应精确时，加性贪心也会选错最有影响的子集 [核实·主，定理编号与小节标题]。Huang 等 [32]：摘要结论见第 1 节第 4 条 [核实·主，摘要]。
- "代理的 argmax 对精确穷举最优"的直接对比数字：本次检索范围内未找到。

**(e) 轨迹预测与驾驶**

- Park 等 [57]（NeurIPS 2026）：对 UniTraj 的 AutoBot、Wayformer 等 5 个模型做逐 agent 屏蔽的 LOO，Δ_i 用 minADE6 对未来真值计算。以精确 LOO 为参照：注意力排名与 LOO 排名的模型内 Spearman ρ 在 0.003–0.033；LOO top-1 与蒙特卡洛 Shapley top-1 的一致率 49.4%（AV2）/ 48.9%（Waymo），随机水平约 4% [核实·主，项目页]。Shapley 一侧本身是近似。论文正文没有读到。
- 对抗/最坏场景搜索（[59][60][61][62]）：都用固定查询预算、固定梯度步数或小候选集控制代价；子代理读到的范围内无一与穷举得到的真实最坏值对比。KING 的 Table 2 里，同预算随机搜索的碰撞率 66.67%，KING 82.50% [61，核实·主]——随机搜索是强基线。
- Ivanovic & Pavone [63]：用规划代价的梯度作 agent 敏感度，没有与"删除后重新规划"的精确反事实对比 [核实·子；主代理只核了 0.627、0.90、0.21 三个数]。

### Q2 对每个估计量，哪类方法能省算力？省多少？保证与偏差方向？

记 M_w = K·L_w（窗 w 的 swap 数），D_w(a) 为精确收益，g_w(a) 为对全部动作都算了的廉价代理，W 为窗口数。详表在第 4 节，这里给公式。

**均值型（R_swap、F excess 里"同一 o 的随机补入期望"、任何固定规则的平均收益）**
- 不用代理：每窗均匀无放回抽 n_w 个动作，R̂_w = 样本均值。设计无偏；窗内方差 (1 − n_w/M_w)·S²_w / n_w（S²_w 为窗内 D 的方差）。前向数从 M_w 降到 n_w。
- 用代理（差分 / PPI++ 形式）：R̂_w = mean_全体(λ·g_w) + mean_样本(D_w − λ·g_w)。对任何事先固定的 λ 设计无偏；窗内方差里的 S²_w 换成 S²_w(D − λg)，λ 取最优时约为 (1 − ρ_w²)·S²_w [2][10]。达到同样方差所需的精确前向数约乘以 (1 − ρ²)：ρ=0.5 省 25%，ρ=0.71 省一半，ρ=0.9 省 81% [推断，算术]。
- 区间：有限总体无放回 CLT [1，附录 B/E]；非渐近的无放回区间 [12]，需要残差有界；分层版本 [4]。视觉模型评测里"分层 + 模型辅助估计量"的先例见 [15]（摘要称相对简单随机抽样效率增益可达 10 倍，核实·主，仅摘要）。窗口嵌套在 vehicle-day 里，总体层面的区间仍应按协议的日级 bootstrap 做，窗内抽样只是多加一层方差 [推断；整群情形见 7]。
- 一个与代理无关的事实 [推断]：若目标是 vehicle-day 总体上的均值，总方差 = 日间方差项 + 窗内抽样方差项。窗内穷举只消掉后一项。是否值得用代理，取决于后一项相对前一项的大小，这要用数据估。
- 偏差方向：无偏（设计无偏；λ 用同一样本估计时有 O(1/n) 的小偏差，交叉拟合可去掉 [5]）。
- 对我们的实际含义：R_swap 的精确值可以从单 swap 穷举账本里直接读出。只要 r=1 保持穷举，这一节的方法对 r=1 没有用武之地；它们的用处在多 swap 的均值量和交互量上。

**逐窗极值型（H_w、L_d、固定 o 的行 F oracle）**
- 只评估子集 A ⊂ 全部动作：max_{a∈A} D_w(a) ≤ max_a D_w(a) 逐窗成立，所以 Ĥ_w ≤ H_w；对窗取均值后仍是下界。L_d 同理：子集里的最坏损失不比真值更坏。两者都低估极端程度。这是确定性的单侧界 [推断；S2-01 正文有同样的论述 17]。
- 均匀随机抽 m 个：命中 argmax 的概率 m/M；命中前 t 名之一的概率 1 − C(M−t, m)/C(M, m)。M=364、m=36：前 1 名 0.099，前 18 名之一 0.854 [S2 流用标准库算出；m/M 一项主代理在 `cost_table.py` 表 5 重算]。
- 用代理选 top-m 再精确验证：仍是下界，通常更紧；没有命中概率的保证。朴素阈值法在别的领域的失败率见 Q1(b) [24]。
- 跨窗的最优识别是另一回事：若要比较的是"哪条固定规则在窗口总体上的平均收益最高"，臂值是均值，best-arm 加代理并保持区间有效的做法是有的 [16，摘要级]。这不是窗内的 H_w。
- 上界：需要结构。已知 Lipschitz 常数时可以精确剪枝 [20]；分支定界需要可计算的松弛 [26，未抽查]。Top-1 模态切换使 J 跳变，有效 Lipschitz 常数可能很大，这类上界可能没有用 [推断]。
- 有保证的替代量（换了问法，不是估 H_w）[推断]：①逐窗 q 分位数，PPI 的 Corollary B.2 可给区间 [1]；②"随机抽 n 个 swap、取最好一个"的期望收益，用 U 统计量可无偏估计，它随 n 上升、n=M 时等于 max [11]；③高收益动作集合的召回率保证 [24]。
- 另一条提醒：对最大值类的量，percentile bootstrap 的覆盖率会掉——名义 95% 在 n=20 时降到约 0.7 [11，核实·主]。那是带噪声的 i.i.d. 设定；我们的日级 bootstrap 重抽的是 vehicle-day，H_w 在每个窗口内是确定值，情形不同，但若将来对抽样版的 max 做 bootstrap，要先查覆盖率 [推断]。

**训练标签（G_direct、SR-error）**
- 若回归目标是逐动作的 D_w(a)（或 30 步误差响应），每窗只随机抽一部分动作做精确前向：被抽中的标签是精确的，缺失由设计决定，不引入偏差；代价线性下降，选择器质量会不会下降是经验问题 [推断]。
- 若回归目标是聚合量（如行均值），抽样均值是无偏带噪标签；文献结论是无偏带噪标签只减慢收敛，有偏标签留下不可消除的误差 [33，核实·主："unbiased"与 0.81 对 0.58]。
- "子集里的最优动作"当分类标签是有偏的（偏低），不宜用 [推断]。
- 对我们：r=1 穷举账本已经给了全表标签，这一条只在将来想省 dev 标签成本时有用。用户 11/08 已裁定不加 G_direct 的学习曲线；"按动作抽样的标签"是另一件事，是否考虑见第 9 节。

**保持精确的加速（所有估计量通用）**
- 批量前向：不改计算图。同一窗口的地图张量在批内重复。
- 缓存不受 swap 影响的子计算（模型见 AutoBots [54]、Wayformer [55]，实现为 UniTraj [56]）[S5 流读本机源码，核实·子；AutoBot 的社交注意力一段主代理复核过]：
  - AutoBot：地图编码器用 ego 的社交-时间编码作 query，输出依赖全部 agent，不能整体缓存。可缓存的只有道路点嵌入、道路 K/V 投影、未变 agent 的第 1 层时间注意力，约 30%【估计，手算乘加次数】，加速上限约 1.4 倍。
  - Wayformer：early fusion，但第一次交叉注意力的 query 是常量 latent，占输入约 94% 的道路 token 的嵌入、K/V 投影、logits 与 agent 无关，可缓存约 49%–60%【估计】。
  - 两者都要重写注意力，结果只在实数意义上相等，不再与原生前向逐位一致 [推断]。
- 文献里保持精确的复用有两类先例：卷积局部性 [50] 与因果前缀 KV 缓存 [51]。AutoBot 和 Wayformer 两个前提都不具备。AttriBoT 报告 KV 缓存"应当无损"，实测加速约 1.6 倍，且观察到浮点累积造成的小差异 [51，核实·主]。
- 批大小与逐位确定性：PyTorch 文档写明批量计算不保证与逐元素计算逐位相同 [53，核实·子]。影响见第 8 节。

### Q3 多 swap（r=2、3）怎么定义和估计？

**候选定义（只列出并计数，不替用户选）**。记号：K 槽位，L = max(N−K, 0)。

| 代号 | 定义 | 每窗动作数 | K=14, N=40, r=2 | r=3 |
|---|---|---|---:|---:|
| M-set | 同时删除 S0 的 r 个对象；其余保持原生顺序并压缩；补入 r 个截断外对象，按事先固定的规范顺序（例如原生距离序）放在最后 r 个占用槽 | C(K,r)·C(L,r) | 29,575 | 946,400 |
| M-ord | 同上，但补入对象在末尾 r 个槽内的先后也算不同动作。等于"连续做 r 次单 swap，且后一次不删除前一次补入的对象"能到达的不同终态 | C(K,r)·P(L,r) | 59,150 | 5,678,400 |
| M-path | 连续做 r 次单 swap 的路径：每步可删当前集合里任一对象（含刚补入的），可补当前截断外任一对象（含刚删除的） | (K·L)^r（路径数，多条路径可到同一终态） | 132,496 | 48,228,544 |
| "至多 r 次" | 对 1…r 求并，再加弃权 | 上面各项求和 | — | — |

数字由 `cost_table.py` 算出（`cost_table_output.md` 表 1）。

需要用户知道的三点：
1. AutoBot 的社交注意力没有槽位位置编码（`autobot.py` 第 280–290 行 [核实·主]），ego 的输出在实数意义上与其他 agent 的槽位顺序无关。因此在 AutoBot 上 M-set 与 M-ord 数学上是同一个动作集（浮点上不保证逐位相同）[推断]。Wayformer 有槽位位置嵌入（S5 流读源码 [核实·子]），顺序有影响。
2. M-path 允许"删掉刚补入的"和"把刚删的补回来"，包含了回到 S0 或等价于单 swap 的路径，终态数少于路径数。
3. 分解也要跟着定义：r-swap = r 个删除的联合分量 + 补入增量。"单 swap 收益之和"与"联合收益"的差 D(a1,a2) − D(a1) − D(a2)，是以 S0 为参照点的二阶混合差分（[36] 的 ArchDetect 与 [35] 的低阶项是同型的定义；Shapley 类交互指数是随机上下文上的平均，不是这个量）[推断]。

**估计方法与能给的保证**

| 目标量 | 方法 | 代价（每窗） | 保证 | 偏差方向 |
|---|---|---|---|---|
| 逐窗 H_w^(r) | 递归贪心：做最好的单 swap，在新输入上重扫全部单 swap，重复 r 次 | 约 r·K·L 次前向 | 无近似比保证（需要单调与弱子模，我们不满足）；经过精确前向验证，所以是可达值 | 下界（低估 H^(r)） |
| 逐窗 H_w^(r) | 宽度 B 的 beam | 约 (1+B(r−1))·K·L | 同上 | 下界 |
| 逐窗 H_w^(r) | 带交互的回归代理 → 在代理上求约束 argmax → 精确验证 [29][30] | 代理拟合的抽样数 + 验证数 | 无；原论文的掩码空间与固定 K 槽位的 swap 不匹配 | 下界 |
| **H^(r) 的总体均值** | 全部窗口算贪心值 g_w；随机抽 W_c 个窗口做 r-swap 穷举得 H_w；θ̂ = mean_全体(g_w) + mean_子集(H_w − g_w) | 全量贪心 + W_c 窗穷举 | 设计无偏；渐近有效的置信区间（PPI 的有限总体版 [1] 或日级 bootstrap）；对贪心质量没有假设 | 无偏 |
| 贪心缺口 H_w − g_w 的分布 | 同一个校准子集 | 同上 | 均值与分位数可给区间；最大缺口不能 | — |
| 平均交互 E[D(a1,a2) − D(a1) − D(a2)] | 均匀抽不相交的 swap 对，各做一次联合前向 | n 对 n 次 | 无偏，有区间 | 无偏 |
| "抽 n 个 r-swap 取最好"的期望 | 均匀抽样 + U 统计量 [11] | n 次 | 无偏；是 H^(r) 的下界曲线 | 该量本身无偏 |

规模（`cost_table_output.md` 表 4；每窗 N_w 都取 40，development 2,920 窗）：贪心 r=2 全量约 213 万次前向；beam(B=8) 约 957 万次；校准子集 W_c=100 的 M-set 穷举约 296 万次，W_c=300 约 887 万次。按 1000 前向/秒，W_c=300 约 2.5 小时【估计】。N_w 都是 80 时，W_c=300 的 M-set 穷举约 5,856 万次，约 16 小时【估计】。

r=3：只有下界与抽样类的量可行；带区间的均值估计仍可用上面第 4 行的办法，但校准子集的穷举每窗 94.6 万次（M-set，N=40），W_c=100 需要 9,464 万次，约 26 小时【估计，按 1000 前向/秒】。

### Q4 Jerry 最可能指的是哪类工作？

见第 7 节。

### Q5 新意在哪里？

| 方向 | 检索范围内的情况 | 判断 |
|---|---|---|
| ① 近似方法本身 | 七个流里每一族都有成熟工作 | 已被做过；不宜作为贡献 |
| ② 用精确穷举真值评测廉价估计器 | 别的领域已有：逐个移除 oracle 对 Taylor 准则 [42]；精确 patching 对一阶 patching [39][40][41]；2^d 枚举对交互指数估计器 [35，未抽查]；全库打分对代理筛选 [23]；精确 LOO 对小模型代理 [51]。运动预测的**单删**上已有：精确 LOO 对注意力、距离、蒙特卡洛 Shapley [57] | 做法不新。在"swap 动作集 + Top-1 ADE + 逐窗 max"这一组合上，本次检索范围内未见 |
| ③ 带有效置信区间的 headroom 估计 | PPI 系列估的是均值、分位数、回归系数 [1]；用于模型评测的很多 [4][13][14]。"逐单元最大值的总体均值"：若在随机单元子集上有精确最大值，PPI 直接适用（这是本报告的 [推断]，没有见到文献这样用）。驾驶/轨迹预测方向给 oracle headroom 配区间：本次检索范围内未见 | 本次检索范围内未见；方法部件都是现成的 |
| ④-a 含 argmax 的指标上一阶估计的失效分析 | 未找到直接文献（S4 专项一）；最接近的是不可微损失先平滑 [44] 与饱和处重算 softmax [39] | 本次检索范围内未见 |
| ④-b "exact" 的数值定义（批形状、近平局） | 推理非确定性有文献 [52，未抽查]；与 oracle 命名的关系没有见到 | 属于方法学细节，不是贡献点 |
| ④-c 预算化 headroom 曲线（抽 n 个取最好的期望） | 估计量在 NLP 调参报告里已有 [11] | 可以借用，登记为描述性量 |

两个会改变判断的未知项：[57] 的正文没有读到（是否报告逐场景 max、是否含替换）；[58] 文件禁运。两者的公开页面上都没有出现 swap / replace 字样 [核实·主]，这只是弱证据。

### Q6 对设计的具体建议

**建议在 dev 第一次看 oracle 标签之前登记为次要或探索性分析的事项**（估计器定义、种子、预算、指标、报告方式的草案在第 6 节）：
1. "exact" 的数值配置：精度、批形状与批内顺序、确定性开关、硬件与库版本；近平局阈值 τ 及其处理。理由见第 8 节。
2. 路线 A 的估计器清单、预算网格、指标、分层报告方式。
3. 从穷举账本里不花新算力就能得到的三个描述性量：二因素可加分解的交互方差占比；"抽 n 个取最好"的期望收益曲线；argmax 动作里触发 Top-1 切换的比例。
4. 若做多 swap：r 的定义、搜索器、校准子集的抽样设计与种子、估计量公式、区间方法、名称。
5. 任何非穷举量的名称（不得用 "exact full-outside swap oracle"）。

**不建议做的**
- 用抽样或代理替换 r=1 的穷举（省得少，丢名称）。
- 用 Shapley / KernelSHAP 类估计器（如 [37][38]，均未抽查）替代 oracle：估计对象是随机上下文上的平均边际贡献，不是任何一个动作的收益；掩码空间与固定 K 槽位不匹配。按 [34，未抽查] 的框架，H_w 与 L_d 属于"在大小约束下对集合函数取极值"的子集选择类汇总，Shapley 属于归因类汇总，两者回答的不是同一个问题 [推断]。
- IG 式路径积分：路径随 (o,i) 变，每个动作要 m 次前向加反向（[41] 取 m=5），比精确的一次前向更贵 [推断]。
- Lipschitz / 分支定界式的认证上界：定界函数的开发成本可能高于几百次前向，且 Top-1 切换可能使界无用 [推断]。
- AutoBot 的缓存重写：上限约 1.4 倍【估计】，换来与原生前向不逐位一致。
- 用"子集里的最优动作"训练选择器。
- extreme / max-k bandit [21]、单 swap 上的组合贝叶斯优化 [22，未抽查]：前者的"臂"是分布，后者的对口场景是 2^d 量级的空间。

**算力**：见第 5 节。

---

## 4. 估计量表

| 估计量（第 1 节） | 类型 | 精确计算的前向次数（每窗） | 可用的方法族 | 能得到的保证 | 偏差方向 | 是否改变协议里的名称或估计量 |
|---|---|---|---|---|---|---|
| H_w = max(0, max_a D_w(a))；报告其日等权均值 | 逐窗极值，再取总体均值 | K·L_w（另加 S0 一次） | 穷举；子集或代理筛选后验证；随机窗口子集穷举 + PPI | 穷举：精确（在登记的数值配置下）。子集：单侧界。随机窗口子集 + PPI：总体均值无偏、区间渐近有效 | 子集：低估 | 穷举：不变。其余：必须改名（协议 §5.1） |
| 描述性最坏可达损失 L_d | 逐窗极值，按 vehicle-day 汇总 | 与 H_w 共用同一批前向 | 同上 | 同上 | 子集：最坏损失偏小（低估极端程度） | 同上；它只作描述，不进门槛（11/08 裁定） |
| R_swap：随机 swap 的精确期望 | 总体均值（窗内均值的均值） | K·L_w | 穷举；窗内抽样；窗内抽样 + 代理（差分 / PPI++） | 抽样：设计无偏，区间有效 | 无偏 | 抽样后不再是"精确期望"，名称要改；估计量本身不变 |
| 零扩展删除分量 Del_p | 总体均值 | 每个策略每窗 1 次（D(o)）；全部删除 K 次 | 直接算 | 精确 | — | 不变。已经很便宜，不需要省 |
| 补入增量 F_p | 总体均值 | 每个策略每窗 2 次（R(o,i) 与 D(o)） | 直接算 | 精确 | — | 不变 |
| F excess_p = F_p − E[F ∣ 同一 o，i 均匀随机] | 总体均值，含一个行期望 | 该策略选中的 o 那一行：L_w 次 | 从账本读；或行内抽样（可加代理） | 抽样：无偏，区间有效 | 无偏 | 协议写"期望从全部合法动作的账本精确计算"；改抽样要改这句话 |
| 策略收益 U_p 与动作率 | 总体均值 | 每个策略每窗 1 次 | 直接算 | 精确 | — | 不变 |
| 固定 o 的行 F oracle；固定 gate 的删除 oracle（尺度描述） | 逐窗极值 | L_w；K | 同 H_w | 同 H_w | 子集：低估 | 同 H_w |
| 训练标签（G_direct、SR-error） | 训练标签 | 全表 K·L_w | 全表；按动作随机抽样；跨窗训练的代理 | 逐动作标签：抽中的是精确值，缺失不引入偏差。聚合标签：无偏带噪 | 逐动作：无。"子集最优"标签：偏低 | 选择器尚未冻结；若抽样，要登记抽样设计 |
| （若做）H_w^(r)，r=2、3 | 逐窗极值，再取总体均值 | 第 3 节 Q3 的计数 | 贪心 / beam；校准子集 + PPI | 贪心：验证过的下界。校准子集 + PPI：总体均值无偏、区间渐近有效 | 贪心：低估 | 新增的量，需要新名称与新登记 |

读表的要点：r=1 时，H_w 需要的 K·L_w 次前向已经覆盖了 R_swap、F excess 的行期望、行 oracle 和全表训练标签。只要 H_w 穷举，其余各量都从同一本账里读，不产生新的前向。

---

## 5. 算力表

脚本 `cost_table.py`，输出 `cost_table_output.md`（全表）与 `cost_table_output.csv`。下面是摘录。

**前提**
- 窗口数取上限：development 146×20 = 2,920（协议 v0.70 草案 §1 登记的锚点数是 2,915）；confirmation 243×20 = 4,860。
- 每一行都假设**全部窗口的 N_w 等于该行的 N**。真实分布未登记，所以这是敏感性，不是预测。
- 吞吐：本机找到的唯一 GPU 实测是 AutoBot 训练步（前向 + 反向 + Adam），batch 128，RTX 5090，计算时间 0.1218 秒/批，即 128/0.1218 ≈ 1,051 样本/秒；含等数据时间为 848.7 样本/秒（`..\cl121_trainspeed_241\REPORT_CL121.md` 第 88 行 [核实·主]）。纯推理没有实测。下表用 250 / 1000 / 4000 前向/秒三档【估计】；1000 档约等于训练步实测，推理不做反向，通常不慢于训练步 [推断]。Wayformer 三档全是【估计】。
- 没有计入：构造反事实输入张量的 CPU 时间、读盘、float64 复核、重复运行自检。

**单 swap 精确穷举（每窗 1+K+K·L 次前向）**

| 模型 | N | 每窗前向 | 数据 | 总前向 | @250/s | @1000/s | @4000/s |
|---|---:|---:|---|---:|---:|---:|---:|
| AutoBot K=14 | 20 | 99 | dev | 289,080 | 19.3 min | 4.8 min | 1.2 min |
| | 40 | 379 | dev | 1,106,680 | 1.2 h | 18.4 min | 4.6 min |
| | 40 | 379 | conf | 1,841,940 | 2.0 h | 30.7 min | 7.7 min |
| | 60 | 659 | dev | 1,924,280 | 2.1 h | 32.1 min | 8.0 min |
| | 80 | 939 | dev | 2,741,880 | 3.0 h | 45.7 min | 11.4 min |
| | 80 | 939 | conf | 4,563,540 | 5.1 h | 1.3 h | 19.0 min |
| Wayformer K=31 | 20、30 | 32 | dev | 93,440 | 6.2 min | 1.6 min | 23.4 s |
| | 40 | 311 | dev | 908,120 | 1.0 h | 15.1 min | 3.8 min |
| | 60 | 931 | dev | 2,718,520 | 3.0 h | 45.3 min | 11.3 min |
| | 80 | 1,551 | dev | 4,528,920 | 5.0 h | 1.3 h | 18.9 min |
| | 80 | 1,551 | conf | 7,537,860 | 8.4 h | 2.1 h | 31.4 min |

（K=31 时 N ≤ 31 的窗口没有合法 swap，只有 S0 与 K 个删除。）

**"单 swap 穷举在我们的规模下到底贵不贵？"** 在上述前提下不贵：表里最坏的一行（Wayformer、N 全为 80、confirmation、250 前向/秒）是 8.4 GPU 小时【估计】；AutoBot 在 development 上各行都在 3 小时以内。会推翻这个回答的情况：纯推理吞吐远低于 250 前向/秒（例如被数据构造拖住），或 N_w 的分布有很重的右尾。两者都需要服务器上的实测，本任务不做。

**多 swap 穷举（恰好 r 次；development，AutoBot K=14）**

| N | r | 定义 | 每窗前向 | 总前向 | @250/s | @1000/s | @4000/s |
|---:|---:|---|---:|---:|---:|---:|---:|
| 40 | 2 | M-set | 29,575 | 86,359,000 | 4.0 d | 24.0 h | 6.0 h |
| 40 | 2 | M-ord | 59,150 | 172,718,000 | 8.0 d | 48.0 h | 12.0 h |
| 40 | 2 | M-path | 132,496 | 386,888,320 | 17.9 d | 4.5 d | 26.9 h |
| 80 | 2 | M-set | 195,195 | 569,969,400 | 26.4 d | 6.6 d | 39.6 h |
| 80 | 2 | M-ord | 390,390 | 1,139,938,800 | 52.8 d | 13.2 d | 3.3 d |
| 40 | 3 | M-set | 946,400 | 2,763,488,000 | 127.9 d | 32.0 d | 8.0 d |
| 40 | 3 | M-ord | 5,678,400 | 16,580,928,000 | 2.1 y | 191.9 d | 48.0 d |
| 80 | 3 | M-set | 16,656,640 | 48,637,388,800 | 6.17 y | 1.54 y | 140.7 d |

**路线 B 的规模（r=2，development）**

| 模型 | N | 贪心全量 | beam(B=8) 全量 | W_c | 校准穷举 M-set | 校准穷举 M-ord | 校准 M-ord @1000/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| AutoBot | 40 | 2,125,760 | 9,565,920 | 100 | 2,957,500 | 5,915,000 | 1.6 h |
| | 40 | | | 300 | 8,872,500 | 17,745,000 | 4.9 h |
| | 80 | 5,396,160 | 24,282,720 | 100 | 19,519,500 | 39,039,000 | 10.8 h |
| | 80 | | | 300 | 58,558,500 | 117,117,000 | 32.5 h |
| Wayformer | 40 | 1,629,360 | 7,332,120 | 300 | 5,022,000 | 10,044,000 | 2.8 h |
| | 80 | 8,870,960 | 39,919,320 | 300 | 164,052,000 | 328,104,000 | 3.8 d |

---

## 6. 路线 A / B 草案

两条路线可以都做、只做一条或都不做；都不改变主实验的任何已登记内容。下面写的是"若做，要登记什么"，数值都是建议值，待用户定。

### 路线 A：保留精确单 swap 穷举作主结果，用它当真值评测廉价估计器

**与主问题的关系**：主问题不变。路线 A 回答一个附属问题："在我们的预测器与损失上，文献里的廉价估计器离精确 oracle 有多远？"它为"为什么需要穷举"提供证据，也回应 Jerry 的意见。它不产生任何进入确认性假设族的量。

**真值**：主实验的单 swap 穷举账本（每窗全部 D_w(a)，以及每个动作的 Top-1 模态编号与最高、次高模态概率之差）。

**候选估计器（建议选 2–3 个）**

| 代号 | 定义 | 每窗额外代价 | 依据 |
|---|---|---|---|
| E-rand | 均匀随机无放回抽 m 个动作，取最好 | 0（命中概率有解析式，可从账本直接算） | 基线；[61] 显示随机搜索是强基线 |
| E-grad | score(o,i) = ⟨ΔX(o,i), ∇_X J(S0)⟩，ΔX 是整个输入张量之差（swap 改动了 o 之后的所有槽位），按分数排序 | 1 次前向 + 1 次反向 | [39][40][42][47] |
| E-add | 在 swap 表上抽 m 格做精确前向，最小二乘拟合 a_o + b_i，按拟合值排序 | m 次前向（m ≥ K+L_w−1） | [14][27]；S3 的 G3 |
| E-sel | 选择器（G_direct）的 OOF 预测分数排序 | 0（主实验已经产生） | [23]："代理应跨窗训练" |
| E-prox | 历史可见的启发式（如 H_cv 的最小接近距离）排序 | 0 | 协议里已有的 H_cv |

E-grad 需要给模型加一条反向通路，是五个里唯一要写新推理代码的。

**预算网格**：m ∈ {1, 5, 10, ⌈5%·M_w⌉, ⌈10%·M_w⌉, ⌈25%·M_w⌉}；E-add 另加 m ∈ {K+L_w−1, 2(K+L_w)}。

**指标**（全部按协议的日等权汇总，区间用协议已登记的日级 studentized bootstrap）
1. 窗内 Spearman（估计分数对 D_w(a)），只在 L_w ≥ 1 的窗口算，先窗内算再汇总（[42] 的教训：跨单元直接合并会掉到 0.02–0.37）。
2. top-1 命中率@m：估计排序的前 m 个里是否含精确 argmax。
3. 兑现比例@m = 前 m 个里精确验证的最好收益 / H_w，只在 H_w > 0 的窗口算；H_w = 0 的窗口单独计数。
4. verified-recall 代价：按估计排序逐个验证，直到精确 argmax 被验证所需的前向数（[39] 的协议）。
5. 最坏侧同样四项（对 min_a D_w(a)）。
6. 分层：按"精确 argmax 动作是否使 Top-1 模态相对 S0 切换"分两层报告；另按 L_w 分位数分层。
7. 次要指标（Top-1 FDE、minADE@6）下重复第 1–3 项，报告排序是否一致。依据：即使是精确干预，指标的形状也会改变"谁最重要"的结论——同一组精确 patching，概率指标下的效应比是 4.33 倍，logit difference 下是 1.22 倍 [49，核实·主]。

**种子**：E-rand 与 E-add 的抽样需要一个登记的种子和一条"逐窗子流"的派生规则（例如由种子与窗口 ID 做哈希），使结果不依赖窗口处理顺序。具体种子值待用户定。

**报告方式**：一张"指标 × 估计器 × m"的表和一张命中率-预算曲线；写明这是探索性（或次要）分析，不做显著性判读；任何由估计器选出的最大值都叫"验证过的下界"。

**会不会占用主实验的时间**：E-rand、E-sel、E-prox 与全部指标是账本的后处理，不占 GPU。E-add 的精确前向已经在账本里，也是后处理。E-grad 要新代码和每窗一次反向，建议放在主实验 dev 阶段结束之后。

### 路线 B：多 swap 上的"搜索 + 随机校准子集"与 PPI 式区间

**与主问题的关系**：把"能选到多少"从单 swap 扩到 r=2（r=3 可选）。这是新的估计量，按协议应作为对已批准登记的补充单独登记，或明确标为探索性。

**要登记的内容**
1. r 与动作集定义（M-set / M-ord / M-path；"恰好 r 次"还是"至多 r 次"）——用户选。
2. 搜索器：递归贪心（每层重扫全部单 swap）；可选 beam，宽度 B。
3. 校准子集：抽样单位（建议窗口，按 vehicle-day 分层，使每个 vehicle-day 都有窗口被抽中）、每层抽取数、W_c、种子。
4. 估计量：
   - 逐窗：g_w = 搜索器找到并经精确前向验证的最好收益，名称如 "verified greedy r-swap value"。
   - 总体均值：θ̂ = 日等权 mean_全体(g_w) + 日等权 mean_校准(H_w^(r) − g_w)。校正项逐窗非负。λ 固定为 1（不调参，避免再登记一个量），或登记 PPI++ 的 λ 与交叉拟合方式。
   - 缺口分布：校准子集上 H_w^(r) − g_w 的均值、中位数、P90，及 g_w = H_w^(r) 的窗口比例。
5. 区间：与协议一致的日级 bootstrap（重抽 vehicle-day，校准指示量随窗口一起重抽）；写明覆盖率是渐近的，且受协议 §1 已记录的跨日依赖影响。
6. 数值配置与近平局处理：同 r=1。
7. 名称：全量结果叫"验证过的下界"；总体均值叫"PPI 估计的 r-swap headroom 均值"。两者都不叫 exact oracle。

**同一框架下的两个便宜的附加量**
- 平均交互：均匀抽 n 对不相交的单 swap，各做一次联合前向，估计 E[D(a1,a2) − D(a1) − D(a2)] 及其符号份额。它直接回答"单 swap 的收益能不能相加"。
- 预算化 headroom 曲线："随机抽 n 个 r-swap 取最好"的期望，n 取几个固定值。

**会不会占用主实验的时间**：会。需要新的 r-swap 输入构造与核对（不变量 T1–T6 的 r=2 版本），GPU 时间见第 5 节（N=40 时，贪心全量加 W_c=300 的 M-set 校准约 1,100 万次前向，按 1000 前向/秒约 3 小时【估计】；N=80 时约 6,400 万次，约 18 小时【估计】）。建议排在 r=1 的 dev 阶段冻结之后；在那之前只做登记。

**路线 B 的退路用法**：若 Wayformer 的实测吞吐或 N_w 分布使 r=1 穷举超出预算，同一套"随机窗口子集穷举 + 其余窗口廉价下界 + PPI 式均值"可以用在 r=1 上。那时主结果的名称要改，需要用户裁定。

---

## 7. Jerry 可能指的工作，以及繁体问句

Jerry 的三句话：这个题目"部分是一个统计问题"；有类似的工作；建议避免逐个替换的穷举。下面的排序全部是 [推断]，把握不大。

| 排序 | 候选 | 理由 | 需要向他说明的 |
|---|---|---|---|
| 1 | Shapley 值的蒙特卡洛 / 置换抽样（KernelSHAP 一类），以及它在轨迹预测里的应用（[66]；[65] 用 ApproShapley，只在不超过 24 个 agent 的场景上做 [核实·主]） | 同时符合三句话："不必枚举所有组合"是这族方法的卖点；本质是抽样估计；在本领域有直接的"类似工作" | 它估计的是平均边际贡献，不是最优动作的收益；掩码空间与固定 K 槽位不同 |
| 2 | 代理 + 小规模精确子集 + 统计校正：prediction-powered inference [1][2]、active statistical inference [3]，或它们的经典原型（两阶段抽样、回归估计量、控制变量、重要性抽样）。驾驶方向的同类是罕见事件的重要性抽样估计 [64] | 对"统计问题"最字面的对应；近三年在模型评测里用得很多 | 它对均值有保证，对单窗内的最大值没有 |
| 3 | 最优动作的自适应搜索：best-arm identification、successive halving [17][18]、贝叶斯优化；驾驶方向的对抗场景搜索 [60][61] | "不逐个试也能找到最好的" | 单窗内评估无噪声，bandit 理论在窗内退回穷举；可用的位置在跨窗 |
| 4 | 梯度式一次算出全部干预效应：attribution patching [39][40] | 最贴"避免逐个替换" | 更像可解释性方法，不太像"统计"；对 Top-1 切换没有信号 |
| 5 | 同题材的具体论文：[57]（对 UniTraj 的 AutoBot、Wayformer 做 agent 移除审计） | "类似的工作"也可能是指题材相近 | 它做的是线性代价的单删，不涉及避免穷举 |

口头确认问句（繁体，一句）：

> 老師，您上次說這個題目有類似的工作、可以不用逐個替換去窮舉——您指的是像 Shapley 值那樣用抽樣估計每個 agent 的貢獻，還是「用便宜的代理模型算全部、再抽一小部分做精確計算來校正」這一類統計方法（像 prediction-powered inference），或者是別的，方便給我一個關鍵字或作者名字嗎？

---

## 8. 风险

1. **批大小与 Top-1 argmax。** 把几百个反事实拼成一批前向，与逐个前向，不保证逐位相同 [53，核实·子]。轨迹坐标的差可以忽略，但最高与次高模态概率接近时，argmax 可能随批组成翻转，J 随之跳到另一个模态的 ADE；H_w 是逐窗 max，对单个动作的翻转敏感 [推断]。`unitraj\train.py` 第 4 行设了 `torch.set_float32_matmul_precision('medium')` [核实·主]；该设置是否启用 TF32、评估脚本是否带同一设置，没有核对。协议 v0.70 草案 §4 的 T5 确定性容差（模态分数差 ≤ 1e-6、Top-1 槽位相同）[核实·主] 针对"同一输入重复前向"，没有覆盖"批组成不同"。建议的处理（[推断]，S5 流 3.3 节）：固定批形状与批内顺序；登记精度设置与确定性开关；对一个固定子集做重复运行自检；记录每个动作的最高-次高概率差，登记近平局阈值；对近平局动作和每窗取到 max 的动作做 float64 复核；一次性的批量-逐个对照。"exact" 的定义写成"在登记的数值配置下穷举全部合法动作"。
2. **吞吐与 N_w 未知。** 第 5 节的结论建立在训练步吞吐与假设的 N 上。
3. **[57] 与 [58] 的重叠程度未知。** [57] 在删除分量上与我们直接可比（同为 UniTraj 的 AutoBot/Wayformer、同按距离截断），其逐场景 LOO 分数已公开。若它的正文里有逐场景 max 或替换，新意判断要收窄。[58] 自述有"穷举子集分析"，禁运到 2027-10-09。
4. **路线 A 的分叉。** 估计器、预算、指标如果在看到账本之后才定，等于在真值上挑估计器。所以要在第一次看 dev oracle 标签之前登记，或明确标为探索性且不做判读。
5. **PPI 式区间的前提。** 覆盖率是渐近的；校准子集小、缺口分布重尾时可能不准；协议 §1 已记录跨 vehicle-day 的依赖（27 个车辆 token、86 个日期），日级 bootstrap 不处理它。
6. **多 swap 的下界不能回答"有多大"。** 贪心下界对"多 swap 有 headroom"是保守的证据，对"headroom 的大小"不够；这要靠校准子集。[31][32] 说明加性搜索会系统性漏掉互补的组合。
7. **高效估计器挤占主问题。** 主问题仍是删除分量、条件补入增量、以及只读历史的策略能否兑现。路线 B 需要新的推理代码路径，排期不当会拖住主实验。
8. **一阶估计器的结果可能很差。** 那仍是一个可报告的结果（"为什么需要穷举"），但不要预期它能用来省算力。
9. **核实的层次。** 112 张卡片中主代理抽查了 50 张的关键项（外加亲自做的 13 张）；其余 49 张的数字只有子代理一层核实。抽查发现 1 处数字范围写窄（S4-05）、2 处引文在页面上找不到。报告正文引用的未抽查数字都标了"未抽查"。

---

## 9. 需要用户裁定的事项

1. **r=1 是否保留精确穷举作主结果。** 按第 5 节的算力，建议保留；但纯推理吞吐与 N_w 分布未知。是否先做 7a 的 N/L/A 扫描与吞吐抽样，再定。（"V1_2 §4.3 第 182 行规定的 7a 吞吐抽样名单，每模型至多 100 窗"这句话主代理是在 `..\cl107_formal_v3\DEVIATION_TRAINING_ORDER_A.md` 第 66 行读到的转述，没有打开协议 V1.2 原文。）
2. **是否做多 swap。** 若做：r 取 2 还是也做 3；动作集定义选 M-set、M-ord 还是 M-path；"恰好 r 次"还是"至多 r 次"；Wayformer 上补入顺序怎么定。
3. **路线 A、路线 B：做哪条，各自登记为次要还是探索性。** 路线 A 选哪 2–3 个估计器。
4. **区间的目标总体。** 是"这批窗口本身"（有限总体）还是"vehicle-day 的超总体"。两者对应不同的方差公式；后者与协议现有的日级 bootstrap 一致。
5. **"exact" 的数值定义与近平局阈值 τ。** 是否把第 8 节第 1 条的处理写进登记；T5 是否补一条"批组成不同"的检查。
6. **`set_float32_matmul_precision('medium')`。** 评估时保留还是改为 'highest'；改了之后与训练期验证的数值配置不同，是否接受。
7. **非穷举量的名称。** 建议："verified … lower bound"、"PPI-estimated mean … headroom"、"budget-n expected best swap gain"。
8. **选择器训练标签是否允许按动作抽样。** 11/08 已裁定不加 G_direct 的学习曲线（按 vehicle-day 数）；按动作抽样是另一个维度，默认不做。
9. **路线 A 是否纳入从账本免费得到的三个描述性量**（交互方差占比、预算化 headroom 曲线、argmax 的 Top-1 切换比例）。
10. **是否由用户亲自打开 [57] 的 OpenReview 正文**（本任务没有绕过验证页），核对它是否报告逐场景 max、是否含替换、有无置信区间；并决定是否用它公开的 LOO 分数作外部对照。
11. **向 Jerry 口头确认**（第 7 节的问句）。他的回答会改变第 7 节的排序，可能也改变路线的选择。
12. **抽样种子与逐窗子流的派生规则**（路线 A 的 E-rand / E-add，路线 B 的校准子集）。

---

## 10. 参考文献

核实层次写在每条末尾：主 = 主代理抽查或亲读；子 = 只有子代理核实。会议名后标 [记忆] 的没有在所开页面上核到。

**统计估计**
1. A. N. Angelopoulos, S. Bates, C. Fannjiang, M. I. Jordan, T. Zrnic. *Prediction-Powered Inference.* arXiv 2301.09633（Science 2023 [记忆]）. https://arxiv.org/abs/2301.09633 ；https://arxiv.org/html/2301.09633v4 。主
2. A. N. Angelopoulos, J. C. Duchi, T. Zrnic. *PPI++: Efficient Prediction-Powered Inference.* arXiv 2311.01453. https://arxiv.org/abs/2311.01453 。主
3. T. Zrnic, E. J. Candès. *Active Statistical Inference.* arXiv 2403.03208（ICML 2024 [记忆]）. https://arxiv.org/abs/2403.03208 。主
4. A. Fisch, J. Maynez, R. A. Hofer, B. Dhingra, A. Globerson, W. W. Cohen. *Stratified Prediction-Powered Inference for Hybrid Language Model Evaluation.* arXiv 2406.04291（NeurIPS 2024 [记忆]）. https://arxiv.org/abs/2406.04291 。主
5. T. Zrnic, E. J. Candès. *Cross-Prediction-Powered Inference.* arXiv 2309.16598（PNAS 2024 [记忆]）. https://arxiv.org/abs/2309.16598 。子
6. J. Gronsbell, J. Gao, Z. R. McCaw, Y. Shi, D. Cheng. *Another look at statistical inference with machine learning-imputed data.* arXiv 2411.19908. https://arxiv.org/html/2411.19908v7 。子
7. D. M. Kluger, K. Lu, T. Zrnic, S. Wang, S. Bates. *Prediction-Powered Inference with Imputed Covariates and Nonuniform Sampling.* arXiv 2501.18577. https://arxiv.org/abs/2501.18577 。子
8. F. J. Breidt, J. D. Opsomer. *Model-Assisted Survey Estimation with Modern Prediction Techniques.* Statistical Science 32(2):190–205, 2017. https://www.projecteuclid.org/euclid.ss/1494489811 。子
9. A. T. Chaganty, S. Mussman, P. Liang. *The price of debiasing automatic metrics in natural language evaluation.* ACL 2018. https://arxiv.org/abs/1807.02202 。子
10. Z. Zhou, Y. Song, A. Zanette. *Accelerating Unbiased LLM Evaluation via Synthetic Feedback.* arXiv 2502.10563. https://arxiv.org/html/2502.10563v2 。子
11. R. Tang, J. Lee, J. Xin, X. Liu, Y. Yu, J. Lin. *Showing Your Work Doesn't Always Work.* ACL 2020. https://arxiv.org/abs/2004.13705 ；https://ar5iv.labs.arxiv.org/html/2004.13705 。主
12. I. Waudby-Smith, A. Ramdas. *Confidence sequences for sampling without replacement.* NeurIPS 2020. https://proceedings.neurips.cc/paper/2020/hash/e96c7de8f6390b1e6c71556e4e0a4959-Abstract.html 。主（书目）
13. S. Wu, Y. Nair, E. J. Candès. *Efficient Evaluation of LLM Performance with Statistical Guarantees.* arXiv 2601.20251. https://arxiv.org/abs/2601.20251 。主
14. A. Fisch, D. Deutsch, J. Maynez, A. Agarwal, J. Berant, W. Cohen, A. Globerson, J. Eisenstein. *CollabEval: Statistically Efficient Collaborative Model Evaluation via Matrix Completion.* arXiv 2607.05046. https://arxiv.org/abs/2607.05046 。主
15. R. Fogliato, P. Patil, M. Monfort, P. Perona. *A Framework for Efficient Model Evaluation through Stratification, Sampling, and Estimation.* ECCV 2024. https://arxiv.org/abs/2406.07320 。主（摘要）
16. E. Tolochinsky, Y. Tenzer, Y. Romano. *Valid Best-Model Identification for LLM Evaluation via Low-Rank Factorization.* arXiv 2605.10405. https://arxiv.org/abs/2605.10405 。主（摘要）

**少量评估找最优动作**
17. K. Jamieson, A. Talwalkar. *Non-stochastic Best Arm Identification and Hyperparameter Optimization.* arXiv 1502.07943（AISTATS 2016 [记忆]）. https://arxiv.org/abs/1502.07943 。主
18. L. Li, K. Jamieson, G. DeSalvo, A. Rostamizadeh, A. Talwalkar. *Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization.* JMLR 18 (2018) 1–52. https://arxiv.org/abs/1603.06560 。主
19. A. Garivier, E. Kaufmann. *Optimal Best Arm Identification with Fixed Confidence.* COLT 2016. https://arxiv.org/abs/1602.04589 。主（摘要）
20. C. Malherbe, N. Vayatis. *Global optimization of Lipschitz functions.* arXiv 1703.02628（ICML 2017 [记忆]）. https://arxiv.org/abs/1703.02628 。主
21. A. Carpentier, M. Valko. *Extreme bandits.* NeurIPS 2014. https://arxiv.org/abs/2604.24545 。主（书目）
22. R. Baptista, M. Poloczek. *Bayesian Optimization of Combinatorial Structures.* ICML 2018. https://arxiv.org/abs/1806.08838 。子
23. D. E. Graff, E. I. Shakhnovich, C. W. Coley. *Accelerating high-throughput virtual screening through molecular pool-based active learning.* arXiv 2012.07127；DOI 10.1039/d0sc06805e. https://arxiv.org/abs/2012.07127 。主
24. D. Kang, E. Gan, P. Bailis, T. Hashimoto, M. Zaharia. *Approximate Selection with Guarantees using Proxies.* PVLDB 2020. https://arxiv.org/abs/2004.00827 。主
25. Z. Lai, C. Han, C. Liu, P. Zhang, E. Lo, B. Kao. *Top-K Deep Video Analytics: A Probabilistic Approach.* SIGMOD 2021. https://arxiv.org/abs/2003.00773 。主
26. R. Bunel, J. Lu, I. Turkaslan, P. H. S. Torr, P. Kohli, M. P. Kumar. *Branch and Bound for Piecewise Linear Neural Network Verification.* JMLR 21 (2020). https://arxiv.org/abs/1909.06588 。子

**基于移除的归因与交互**
27. B. Cohen-Wang, H. Shah, K. Georgiev, A. Mądry. *ContextCite: Attributing Model Generation to Context.* NeurIPS 2024. https://arxiv.org/abs/2409.00729 ；https://proceedings.neurips.cc/paper_files/paper/2024/hash/adbea136219b64db96a9941e4249a857-Abstract-Conference.html 。主
28. A. Ilyas, S. M. Park, L. Engstrom, G. Leclerc, A. Madry. *Datamodels: Understanding Predictions with Data and Data with Predictions.* ICML 2022, PMLR 162:9525–9587（arXiv 题目为 Datamodels: Predicting Predictions from Training Data）. https://proceedings.mlr.press/v162/ilyas22a.html ；https://arxiv.org/abs/2202.00622 。主
29. J. S. Kang, L. Butler, A. Agarwal, Y. E. Erginbas, R. Pedarsani, B. Yu, K. Ramchandran. *SPEX: Scaling Feature Interaction Explanations for LLMs.* ICML 2025, PMLR 267:28878–28903. https://arxiv.org/abs/2502.13870 ；https://proceedings.mlr.press/v267/kang25a.html 。主（书目与摘要）
30. L. Butler, A. Agarwal, J. S. Kang, Y. E. Erginbas, B. Yu, K. Ramchandran. *ProxySPEX: Inference-Efficient Interpretability via Sparse Feature Interactions in LLMs.* NeurIPS 2025（Spotlight）. https://arxiv.org/abs/2505.17495 ；https://neurips.cc/virtual/2025/poster/118659 。主（书目与摘要）
31. Y. Hu, P. Hu, H. Zhao, J. W. Ma. *Most Influential Subset Selection: Challenges, Promises, and Beyond.* NeurIPS 2024. https://arxiv.org/abs/2409.18153 。主
32. J. Y. Huang, D. R. Burt, Y. Shen, T. D. Nguyen, T. Broderick. *Approximations to worst-case data dropping: unmasking failure modes.* arXiv 2408.09008. https://arxiv.org/abs/2408.09008 。主（摘要）
33. I. Covert, C. Kim, S.-I. Lee, J. Zou, T. Hashimoto. *Stochastic Amortization: A Unified Approach to Accelerate Feature and Data Attribution.* NeurIPS 2024. https://arxiv.org/abs/2401.15866 。主
34. I. Covert, S. Lundberg, S.-I. Lee. *Explaining by Removing: A Unified Framework for Model Explanation.* JMLR 22(209):1–90, 2021. https://jmlr.org/papers/v22/20-1316.html 。子
35. C.-P. Tsai, C.-K. Yeh, P. Ravikumar. *Faith-Shap: The Faithful Shapley Interaction Index.* JMLR 24(94):1–42, 2023. https://jmlr.org/papers/v24/22-0202.html 。子
36. M. Tsang, S. Rambhatla, Y. Liu. *How does This Interaction Affect Me? Interpretable Attribution for Feature Interactions.* NeurIPS 2020. https://arxiv.org/abs/2006.10965 。子
37. C. Musco, R. T. Witter. *Provably Accurate Shapley Value Estimation via Leverage Score Sampling.* ICLR 2025. https://arxiv.org/abs/2410.01917 。子
38. N. Jethani, M. Sudarshan, I. Covert, S.-I. Lee, R. Ranganath. *FastSHAP: Real-Time Shapley Value Estimation.* ICLR 2022. https://arxiv.org/abs/2107.07436 。子

**一阶与机制可解释性近似**
39. J. Kramár, T. Lieberum, R. Shah, N. Nanda. *AtP\*: An efficient and scalable method for localizing LLM behaviour to components.* arXiv 2403.00745. https://arxiv.org/abs/2403.00745 。主
40. A. Syed, C. Rager, A. Conmy. *Attribution Patching Outperforms Automated Circuit Discovery.* NeurIPS 2023 ATTRIB Workshop. https://arxiv.org/abs/2310.10348 。主
41. M. Hanna, S. Pezzelle, Y. Belinkov. *Have Faith in Faithfulness: Going Beyond Circuit Overlap When Finding Model Mechanisms.* COLM 2024. https://arxiv.org/abs/2403.17806 。主
42. P. Molchanov, S. Tyree, T. Karras, T. Aila, J. Kautz. *Pruning Convolutional Neural Networks for Resource Efficient Inference.* ICLR 2017. https://arxiv.org/abs/1611.06440 ；https://ar5iv.labs.arxiv.org/html/1611.06440 。主
43. P. Molchanov, A. Mallya, S. Tyree, I. Frosio, J. Kautz. *Importance Estimation for Neural Network Pruning.* arXiv 1906.10771（CVPR 2019 [记忆]）. https://arxiv.org/abs/1906.10771 。子
44. P. W. Koh, P. Liang. *Understanding Black-box Predictions via Influence Functions.* ICML 2017, PMLR 70:1885–1894. https://proceedings.mlr.press/v70/koh17a.html ；https://ar5iv.labs.arxiv.org/html/1703.04730 。主
45. S. Basu, P. Pope, S. Feizi. *Influence Functions in Deep Learning Are Fragile.* ICLR 2021. https://arxiv.org/abs/2006.14651 。子
46. G. Pruthi, F. Liu, M. Sundararajan, S. Kale. *Estimating Training Data Influence by Tracing Gradient Descent.* NeurIPS 2020. https://arxiv.org/abs/2002.08484 。子
47. A. Zou, Z. Wang, N. Carlini, M. Nasr, J. Z. Kolter, M. Fredrikson. *Universal and Transferable Adversarial Attacks on Aligned Language Models.* arXiv 2307.15043. https://arxiv.org/abs/2307.15043 。主
48. L. Zhang, J. Wang. *When Attribution Patching Lies: Diagnosis and a Second-Order Correction.* arXiv 2606.09899. https://arxiv.org/abs/2606.09899 。主
49. F. Zhang, N. Nanda. *Towards Best Practices of Activation Patching in Language Models: Metrics and Methods.* ICLR 2024. https://arxiv.org/abs/2309.16042 。主

**保持精确的加速与数值确定性**
50. S. Nakandala, A. Kumar, Y. Papakonstantinou. *Incremental and Approximate Inference for Faster Occlusion-based Deep CNN Explanations.* SIGMOD 2019. https://doi.org/10.1145/3299869.3319874 。子（未读到正文）
51. F. Liu, N. Kandpal, C. Raffel. *AttriBoT: A Bag of Tricks for Efficiently Approximating Leave-One-Out Context Attribution.* arXiv 2411.15102. https://arxiv.org/abs/2411.15102 。主
52. J. Yuan, H. Li, et al. *Understanding and Mitigating Numerical Sources of Nondeterminism in LLM Inference.* arXiv 2506.09501. https://arxiv.org/abs/2506.09501 。子
53. PyTorch 文档. *Numerical accuracy.* https://docs.pytorch.org/docs/stable/notes/numerical_accuracy.html 。子
54. R. Girgis, F. Golemo, F. Codevilla, M. Weiss, J. A. D'Souza, S. E. Kahou, F. Heide, C. Pal. *Latent Variable Sequential Set Transformers For Joint Multi-Agent Motion Prediction.* arXiv 2104.00563（ICLR 2022 [记忆]）. https://arxiv.org/abs/2104.00563 。子
55. N. Nayakanti, R. Al-Rfou, A. Zhou, K. Goel, K. S. Refaat, B. Sapp. *Wayformer: Motion Forecasting via Simple & Efficient Attention Networks.* arXiv 2207.05844（ICRA 2023 [记忆]）. https://arxiv.org/abs/2207.05844 。主（书目）
56. L. Feng, M. Bahari, K. Messaoud Ben Amor, É. Zablocki, M. Cord, A. Alahi. *UniTraj: A Unified Framework for Scalable Vehicle Trajectory Prediction.* ECCV 2024. https://arxiv.org/abs/2403.15098 。主（书目）

**轨迹预测与自动驾驶**
57. G. Park, B. Park, N. Kim, K. Kim, S. Hwang. *Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting*（项目页题名 Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting）. NeurIPS 2026. https://neurips.cc/virtual/2026/poster/139732 ；https://beyond-accuracy.github.io ；https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores 。主（会议页、项目页、数据卡；正文未读）
58. P. Yang. *Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation.* Zenodo 软件记录，2026-10-09，文件禁运. https://zenodo.org/records/23266552 。主（仅记录页描述）
59. Q. Zhang, S. Hu, J. Sun, Q. A. Chen, Z. M. Mao. *On Adversarial Robustness of Trajectory Prediction for Autonomous Vehicles.* CVPR 2022. https://arxiv.org/abs/2201.05057 ；https://ar5iv.labs.arxiv.org/html/2201.05057 。主
60. J. Wang, A. Pun, J. Tu, S. Manivasagam, A. Sadat, S. Casas, M. Ren, R. Urtasun. *AdvSim: Generating Safety-Critical Scenarios for Self-Driving Vehicles.* CVPR 2021. https://arxiv.org/abs/2101.06549 。子
61. N. Hanselmann, K. Renz, K. Chitta, A. Bhattacharyya, A. Geiger. *KING: Generating Safety-Critical Driving Scenarios for Robust Imitation via Kinematics Gradients.* arXiv 2204.13683（ECCV 2022 [记忆]）. https://arxiv.org/abs/2204.13683 。主
62. L. Zhang, Z. Peng, Q. Li, B. Zhou. *CAT: Closed-loop Adversarial Training for Safe End-to-End Driving.* CoRL 2023. https://arxiv.org/abs/2310.12432 。子
63. B. Ivanovic, M. Pavone. *Injecting Planning-Awareness into Prediction and Detection Evaluation.* arXiv 2110.03270（IV 2022，未核）. https://arxiv.org/abs/2110.03270 。主（三个数字）
64. M. O'Kelly, A. Sinha, H. Namkoong, J. Duchi, R. Tedrake. *Scalable End-to-End Autonomous Vehicle Testing via Rare-event Simulation.* arXiv 1811.00145（NeurIPS 2018 [记忆]）. https://arxiv.org/abs/1811.00145 。子
65. *Super Agents and Confounders*（cl112 卡片 #22）. arXiv 2604.03463. https://arxiv.org/html/2604.03463v2 。主（Table III 标题与一句引文；作者名本次没有核，见 cl112 原卡）
66. *You Mostly Walk Alone*（Makansi et al.；cl112 卡片 #4）. arXiv 2110.05304. https://ar5iv.labs.arxiv.org/html/2110.05304 。子（补充卡 S6-S3）
