# PAPER_CARDS：合并去重后的全部卡片

日期：2026-11-10。由 `tools\build_logs.py` 从 `cards\S1.md` … `cards\S7.md` 合并生成；各流原件保留在 `cards\`。

## 说明

- 共 112 张卡片：S1 18 张、S2 18 张、S3 21 张、S4 16 张、S5 10 张、S6 16 张（13 张新卡 + 3 张补充卡）、S7 13 张。三处重复已合并：S1-19→S2-17，S5-07→S3-01，S6-06→S4-14（原位置留了指针）。另有不计入卡片数的简记：S1 的 C 级 5 条、S2 的背景条目 7 条。
- **核实等级有两层**：S1–S6 卡片里的 [核实] 是子代理通过 WebFetch 打开页面、由小模型转述后填写的；主代理另外按固定种子抽查了 50 张（含全部 A 级），用脚本对页面原文做字面匹配，结果在 `VERIFY_LOG.md`。没被抽中的卡片，数字只有子代理这一层核实。S7 卡片由主代理直接读页面原文。
- “对应到我们”一栏全部是 [推断]，不是论文的结论。
- A 级卡片共 26 张：S1-01、S1-02、S1-04、S1-05、S1-16；S2-01、S2-08、S2-16、S2-17、S2-18；S3-01、S3-02、S3-03、S3-04、S3-05；S4-02、S4-03、S4-04、S4-05、S4-13；S5-06；S6-01、S6-S1；S7-01、S7-02、S7-03。

## 主代理核对后的更正与作废（优先于下面各卡的原文）

| 卡片 | 原写法 | 更正 |
|---|---|---|
| S4-05 | Taylor 对 oracle 的 Spearman：同层 0.73–0.81，跨层未归一化 0.14–0.37 | 表 1 五组合计：逐层 0.58–0.81，跨层未归一化 0.02–0.37，加逐层 ℓ2 归一化 0.55–0.78（卡内已加注） |
| S1-01 | 引文 “no assumptions on the machine-learning algorithm” | 页面上没有命中，作废 |
| S3-10 | 引文 “providing a factor of two improvement over the naive approach” | arXiv 摘要页没有命中，作废 |
| S1-16 | 引文 “statistically biased, under weak conditions” | 原文为 “their estimator is biased under weak conditions”；“negatively biased”见摘要 |
| S2-18 | 会议 SIGMOD 2021 为 [记忆] | 正文页眉写明 SIGMOD ’21，已核实 |
| S3-01 / S5-07 | S5-07 把 NeurIPS 2024 标为 [记忆] | NeurIPS 论文集页已核实 |
| S4-01 | 博客年份 [记忆] 2023 | 页面里的 “Feb-March 2022” 是项目时间，不是发帖年份；年份仍未核 |
| S4-15 | ICLR 2024 为 [记忆] | arXiv comments 写明 ICLR 2024，已核实 |
| S6-01 | 跨模型 LOO 排名平均两两 Spearman ρ：AV2 0.026、Waymo 0.021（数据卡） | 主代理没有核到这两个数；项目页写的是 ρ≈0.02。报告只用“约 0.02” |
| S6-10 | CVPR 2020 据检索结果 | arXiv comments 写 “CVPR 2020 poster”，已核实 |
| S2-14、S4-13 | 引文超过 15 个英文词 | 报告不引用这两句 |
| S7-04 | S4 流把它记为 “NeurIPS 2026”，只读到摘要 | arXiv 号 2606.09899，主代理读了摘要并匹配了正文；会议未核 |


---

## S1 卡片：统计估计（代理 + 小规模精确子集）

检索日期：2026-11-10。检索流：S1。共 19 张卡片 + 文末 C 级简记 5 条。

通用说明：
- "核实"均指本次用 WebFetch 打开页面；WebFetch 返回的是页面内容经小模型抽取后的结果，不是逐字原文。因此卡片里的数字与引号内短语都来自该抽取结果，**主代理复核 A 级卡片时应再对一次原页**。
- arXiv 2023 年以后的论文用 `arxiv.org/html/<id>` 读正文；该工具每次只读前 100,000 字符，卡片里写明读到哪里。
- 出版方信息（会议/期刊）若 arXiv 页面未显示，则单独标 [记忆]。
- "对应到我们"一栏全部是 [推断]，不是论文的结论。

记号（[推断] 用）：窗口 w 的动作集大小 M_w = K×max(N_w−K,0)；精确收益 D_w(a)；廉价代理 g_w(a)（对全部 M_w 个动作都算）；每窗随机抽 n_w 个动作做精确前向。

---

### S1-01
- 作者：Anastasios N. Angelopoulos, Stephen Bates, Clara Fannjiang, Michael I. Jordan, Tijana Zrnic
- 题目：Prediction-Powered Inference
- 出处：arXiv 2301.09633（v1 2023-01-23，v4 2023-11-09）[核实]；Science 2023 [记忆，arXiv 页未显示期刊信息]
- URL：https://arxiv.org/abs/2301.09633 ；全文 https://arxiv.org/html/2301.09633v4 ；出版方 URL 未打开
- 核实状态：[核实] 摘要页；正文 §1.3、§2.1、§3 的 Table 2；附录 B（finite population）与附录 E 的命题编号。HTML 最后约 5,000 字符未读。
- 估计对象：均值、分位数、线性/逻辑回归系数（凸 M 估计）；另有 mode（§4.1）。**未覆盖 max / argmax**。
- 方法：用全部无标注样本上的预测均值，减去有标注子集上的平均预测误差（rectifier），再对两项分别建区间后合并。均值估计量见 §1.3 式 (1)，区间见式 (2)。
- 代价：n 个带金标的样本 + N 个仅有预测的样本（n ≪ N）。
- 精度证据：§3 Table 2，"在 95% 水平拒绝原假设所需的标注样本数"，PPI vs 经典：316 vs 799；189 vs 449；764 vs 900；21 vs 35；5569 vs 6653；177 vs 282。这里的"真值"是全量金标数据，属于真实标签，不是近似。
- 前提假设：i.i.d. 情形下 Algorithm 1–5 为渐近保证；Theorem 1 给有限样本保证（前提是 rectifier 区间本身有效）。**附录 B 处理有限总体**：N 个单元固定、全部有预测，标注子集为均匀无放回随机子集；Corollary B.1（均值）、B.2（分位数）；区间工具为附录 E 的 Proposition E.4（无放回 CLT，要求 n/N→p∈(0,1)）或 Proposition E.3（Waudby-Smith & Ramdas 的非渐近区间，只需 rectifier 有界）。对预测器质量没有假设。
- 对应到我们 [推断]：R_swap、删除分量均值、F、F excess 都是"有限动作集上的均值"，与附录 B 的设定同构：g_w 覆盖全部 M_w 个动作，D_w 只在随机子集上算。Corollary B.2 可给逐窗分位数的区间，但 H_w 是 q=1 的端点，不在其范围内。会改变的设计点：抽样必须是登记了种子的均匀无放回抽样（或已知概率的抽样），否则有限总体保证不成立。
- 相关度：A
- 原文引用："no assumptions on the machine-learning algorithm"（摘要）

### S1-02
- 作者：Anastasios N. Angelopoulos, John C. Duchi, Tijana Zrnic
- 题目：PPI++: Efficient Prediction-Powered Inference
- 出处：arXiv 2311.01453（v1 2023-11-02，v2 2024-03-26）[核实]；正式发表处未找到
- URL：https://arxiv.org/abs/2311.01453 ；https://arxiv.org/html/2311.01453v2
- 核实状态：[核实] 摘要页；正文 §2、§4、§6（Example 6.1、Proposition 2、式 (8)）、§7.1。HTML 后约 31,000 字符（附录）未读。
- 估计对象：均值与一般 M 估计参数。
- 方法：在 PPI 的预测项前加权重 λ（power tuning）：θ̂_λ = 标注均值 + λ×(全体预测均值 − 标注子集预测均值)；均值情形最优 λ* = Cov(Y,f)/((1+n/N)Var(f))（§6，Example 6.1）。λ=0 退化为经典估计，λ=1 为原 PPI。
- 代价：同 S1-01。
- 精度证据：正文没有给出数值表；§7.1 的 Figure 1–8 只有定性描述（中等噪声下调参后的 PPI 同时优于经典与原 PPI）。**具体数字：未找到**。
- 前提假设：i.i.d.；区间为渐近（Theorem 1、Corollary 3）；"不劣于经典"是渐近结论，且 λ̂ 落到 [0,1] 外时需截断（§6.2）。**正文未讨论有限总体、无放回或分层**。
- 对应到我们 [推断]：R_swap 等均值量应采用带 λ 的版本，这样代理很差时渐近方差不超过"只用精确子集"。均值情形的方差缩减约为 1−ρ²（ρ 为 D 与 g 的相关系数，n≪N 时），即达到同样方差所需的精确前向数约乘以 (1−ρ²)。该式是控制变量的标准结果，与 S1-13 的 Proposition 4.1 一致。
- 相关度：A
- 原文引用："essentially never worse than either classical or prediction-powered inference"（引言）

### S1-03
- 作者：Tijana Zrnic, Emmanuel J. Candès
- 题目：Cross-Prediction-Powered Inference
- 出处：arXiv 2309.16598（v3 2024-02-28）[核实]；PNAS 2024 [记忆]
- URL：https://arxiv.org/abs/2309.16598
- 核实状态：[核实] 仅摘要页。
- 估计对象：均值等（摘要未逐一列出）。
- 方法：没有现成预测器时，用标注数据做交叉拟合训练预测器，再做去偏。
- 代价：小规模标注集 + 大规模无标注集。
- 精度证据：摘要只有定性表述（比只用标注数据更有功效，区间更稳定）。数字：未找到（未读正文）。
- 前提假设：未读正文，未核实。
- 对应到我们 [推断]：如果代理 g_w 是用 development 上的精确标签训练出来的（例如 G_direct 自身当代理），则"训练代理"和"校正偏差"不能用同一批标签而不做交叉拟合。会改变的设计点：若把选择器当代理，需登记折的划分（按 vehicle-day 分折）。
- 相关度：B
- 原文引用：无（仅读摘要，不摘录）

### S1-04
- 作者：Tijana Zrnic, Emmanuel J. Candès
- 题目：Active Statistical Inference
- 出处：arXiv 2403.03208（v1 2024-03-05，v3 2026-04-07）[核实]；ICML 2024 [记忆]
- URL：https://arxiv.org/abs/2403.03208 ；https://arxiv.org/html/2403.03208v3
- 核实状态：[核实] 摘要页；正文 §2、§4–§8.2。§8.3 以后与附录（约 52,000 字符）未读。
- 估计对象：均值、分位数、回归系数（凸 M 估计）。
- 方法：按模型不确定性决定每个单元被标注的概率 π(x)，再用增广逆概率加权（预测作基线，标注残差除以 π）。均值的最优规则 π_opt(x) ∝ sqrt(E[(Y−f(X))²|X])（§7.1 式 32）；实践中与均匀规则混合以保稳定（§7.2）。
- 代价：固定标注预算。
- 精度证据：§8.1（Pew 选后调查）：相对经典推断节省预算 >85% 与 >70%，相对均匀抽样约 25%；§8.2（人口普查收入回归）：相对经典约 80%，相对均匀 >60%。真值为全量真实标签。
- 前提假设：批量情形为 CLT 渐近保证（Proposition 1、Theorem 1）；序贯情形用鞅 CLT，要求模型与抽样规则收敛（Proposition 2、Theorem 2）。π 必须已知且处处为正。
- 对应到我们 [推断]：若代理能同时给出"误差大小"的估计（例如 Top-1 模态接近切换的动作），可对这些动作提高抽样概率。会改变的设计点：抽样概率要在看 oracle 标签之前固定并登记；不等概率抽样后必须用加权估计量，不能再用简单均值。
- 相关度：A
- 原文引用：无（抽取结果未给出可靠的逐字短语）

### S1-05
- 作者：Adam Fisch, Joshua Maynez, R. Alex Hofer, Bhuwan Dhingra, Amir Globerson, William W. Cohen
- 题目：Stratified Prediction-Powered Inference for Hybrid Language Model Evaluation
- 出处：arXiv 2406.04291（v1 2024-06-06，v2 2024-12-03）[核实]；NeurIPS 2024 [记忆]
- URL：https://arxiv.org/abs/2406.04291 ；https://arxiv.org/html/2406.04291v2
- 核实状态：[核实] 摘要页；正文 §4（§4.1–§4.3）、§5.1、§5.2、§6。末尾约 9,000 字符未读。
- 估计对象：均值（及 M 估计）。
- 方法：把总体预先分成 K 个层，每层各自做带 λ_k 的 PPI，再按层权重 w_k 加权；Proposition 3 给出方差最小的抽样率（Neyman 式，∝ w_k×层内条件标准差），Example 2 给实用近似 ρ_k ∝ w_k σ̂_k。
- 代价：n 个人工标注 + N 个自动评分。
- 精度证据：§5.2 Figure 2：相对 PPI++，区间宽度的缩减百分比提高约 10 个百分点（三个数据集上抽取结果给出的写法为 0.10→0.20、0.20→0.30、0.25→0.35，原文记号有歧义，**需复核**）；Seahorse 上 300 个人工标注达到经典方法 600 个标注的置信度。正文无数值表。
- 前提假设：层与层权重已知；区间为渐近（Corollary 2）；对自动评分器无假设。实验里按自动评分器输出分层（离散值各成一层，或等质量分位数，K=10）。
- 对应到我们 [推断]：窗口本身就是天然的层（层权重已知：对"逐窗均值再对窗取均值"是 1/W）；窗内还可按代理值分位数再分层。会改变的设计点：每窗精确预算 n_w 的分配规则（等额、按 M_w 比例，或按代理残差标准差的 Neyman 分配）应事先登记。
- 相关度：A
- 原文引用：无

### S1-06
- 作者：Jessica Gronsbell, Jianhui Gao, Zachary R. McCaw, Yaqi Shi, David Cheng
- 题目：Another look at statistical inference with machine learning-imputed data
- 出处：arXiv 2411.19908（读的是 v7）[核实]；发表处未找到
- URL：https://arxiv.org/html/2411.19908v7
- 核实状态：[核实] 正文 §1、§3–§7。末尾约 18,000 字符未读。摘要页未单独打开。
- 估计对象：回归系数等参数。
- 方法：指出 PPI 是带特定增广函数的 AIPW 估计量（§3 Proposition 1），并把两阶段抽样文献里的 Chen & Chen 估计量搬过来；§5 把它与 seemingly unrelated regression、调查抽样中的增广估计量、控制变量并列。
- 代价：同 PPI。
- 精度证据：§7（UK Biobank，5,397 人中 288 人有金标）：预测模型 R²=0.8 时，CC 估计量相对 PPI 的标准误再降 11%（性别）与 20%（BMI）；R²=0.5 时 PPI 的区间宽度比 ≥1.35（即比经典更宽）。
- 前提假设：渐近；Corollary 1.1 给出 PPI 优于经典的充要条件；Corollary 2.1：CC 估计量渐近不劣于经典。
- 对应到我们 [推断]：这篇把"PPI = 两阶段抽样/回归估计量/控制变量"说清楚，可用于回应"类似的工作"；并提醒：不调权重的原始 PPI 在代理差时会比只用精确子集更差，所以我们应登记带权重的版本（S1-02）。
- 相关度：B
- 原文引用：无
- 附带核实的书目：其参考文献列有 Y. Chen and H. Chen, "A unified approach to regression analysis under double-sampling designs," JRSS-B 62(3):449–460, 2000（只在该文参考文献中见到，原文未打开，见 S1_unverified.md）。

### S1-07
- 作者：Dan M. Kluger, Kerri Lu, Tijana Zrnic, Sherrie Wang, Stephen Bates
- 题目：Prediction-Powered Inference with Imputed Covariates and Nonuniform Sampling
- 出处：arXiv 2501.18577（v1 2025-01-30，v3 2025-11-15）[核实]；发表处未找到
- URL：https://arxiv.org/abs/2501.18577
- 核实状态：[核实] 仅摘要页。
- 估计对象：一般参数（回归等）。
- 方法：Predict-Then-Debias 估计量加 bootstrap 区间，适用于完整数据为**加权、分层或整群**抽样的情形。
- 代价：小规模完整样本 + 大规模代理。
- 精度证据：摘要无数字。未找到（未读正文）。
- 前提假设：摘要称区间对任意质量的预测模型有效，且不宽于不用预测的方法；具体条件未核实。
- 对应到我们 [推断]：我们的数据是嵌套的（vehicle-day → recording → 窗口 → 动作），窗口不是独立同分布。若把窗口视为从更大总体抽来的，区间必须按 vehicle-day 整群计算；这篇是"PPI + 整群/分层"的直接出处。会改变的设计点：bootstrap 的重抽单位登记为 vehicle-day。
- 相关度：B
- 原文引用："renders standard statistical procedures invalid"（摘要）

### S1-08
- 作者：Dan M. Kluger, Stephen Bates
- 题目：M-estimation under Two-Phase Multiwave Sampling with Applications to Prediction-Powered Inference
- 出处：arXiv 2602.16933（v1 2026-02-18，v2 2026-03-17）[核实]
- URL：https://arxiv.org/abs/2602.16933
- 核实状态：[核实] 仅摘要页。
- 估计对象：M 估计参数。
- 方法：两阶段、多波次抽样：廉价测量覆盖大样本，昂贵测量分波次自适应地加在子集上；提出多波次 predict-then-debias 估计量与近似贪心的抽样策略。
- 代价：未读正文。
- 精度证据：摘要只有定性表述（优于均匀抽样）。数字：未找到。
- 前提假设：渐近线性与渐近正态（摘要）。
- 对应到我们 [推断]：对应"先抽一小批精确动作估残差方差，再按 Neyman 分配追加第二批"的两波设计，且区间仍有效。是否采用应由用户定；若采用，波次数与每波预算要事先登记。
- 相关度：B
- 原文引用：无

### S1-09
- 作者：Jyotishka Datta, Nicholas G. Polson
- 题目：Prediction-Powered Inference with Inverse Probability Weighting
- 出处：arXiv 2508.10149（v1 2025-08-13，v2 2026-03-24）[核实]
- URL：https://arxiv.org/abs/2508.10149
- 核实状态：[核实] 仅摘要页。
- 估计对象：均值。
- 方法：把 PPI 的校正项解释为设计基的调查抽样估计，用 Horvitz–Thompson 与 Hájek 式加权处理不等的标注概率。
- 代价：未读正文。
- 精度证据：摘要称模拟中用估计概率与用已知概率的表现接近，覆盖率达名义水平；数字未找到。
- 前提假设：标注概率已知，或由正确设定的模型估计。
- 对应到我们 [推断]：我们的抽样概率由自己设计，是已知的，属于最有利的情形；这篇给出"PPI 校正项 = HT 残差估计"的明文出处。
- 相关度：B
- 原文引用：无

### S1-10
- 作者：F. Jay Breidt, Jean D. Opsomer
- 题目：Model-Assisted Survey Estimation with Modern Prediction Techniques
- 出处：Statistical Science 32(2):190–205, 2017；DOI 10.1214/16-STS589 [核实]
- URL：https://www.projecteuclid.org/euclid.ss/1494489811
- 核实状态：[核实] 出版方摘要页（书目与摘要）。正文未读（`.full` 页面返回空内容）。
- 估计对象：有限总体的总量与均值。
- 方法：综述设计基、模型辅助估计：全体单元上的模型预测之和，加上按设计权重加权的样本残差校正（差分估计量；线性工作模型时为 GREG）。[摘要核实了"一般配方 + 设计基渐近分析"；括号内的公式形式来自检索摘要与 [记忆]]
- 代价：不适用（综述）。
- 精度证据：未找到（未读正文）。
- 前提假设：概率抽样设计已知；模型只是"辅助"，模型错了估计量仍（渐近）设计无偏。[记忆 + 检索摘要]
- 对应到我们 [推断]：这是"统计问题"一说在调查抽样里的经典对应：差分估计量 = 代理总量 + HT 残差。与 PPI 相比，它本来就针对有限总体与无放回抽样。可作为 Jerry 所指工作的候选之一。
- 相关度：B
- 原文引用："design-based asymptotic analysis for such estimators is reviewed"（摘要）

### S1-11
- 作者：Mehdi Dagdoug, Camelia Goga, David Haziza
- 题目：Model-assisted estimation through random forests in finite population sampling
- 出处：arXiv 2002.09736（v3 2021-06-17）[核实]；arXiv 页列出相关 DOI 10.1080/01621459.2021.1987250，据 DOI 前缀为 JASA [推断]
- URL：https://arxiv.org/abs/2002.09736
- 核实状态：[核实] 仅摘要页。
- 估计对象：有限总体总量与均值。
- 方法：用随机森林作工作模型的模型辅助估计量，并给出方差估计量。
- 代价：不适用。
- 精度证据：摘要称模拟中偏差、效率与正态区间覆盖率表现良好；数字未找到。
- 前提假设：未读正文。
- 对应到我们 [推断]：说明"黑箱 ML 预测器 + 设计基方差估计"在调查抽样里已有理论，早于或并行于 PPI。背景支撑。
- 相关度：C
- 原文引用：无

### S1-12
- 作者：Arun Tejasvi Chaganty, Stephen Mussman, Percy Liang
- 题目：The price of debiasing automatic metrics in natural language evaluation
- 出处：ACL 2018；arXiv 1807.02202 [核实]
- URL：https://arxiv.org/abs/1807.02202
- 核实状态：[核实] 仅摘要页。
- 估计对象：均值（系统的平均人工评分）。
- 方法：把自动指标当控制变量与人工评测结合，得到无偏估计量；并证明该估计量在无偏估计量中最优。
- 代价：人工标注数。
- 精度证据：摘要：在摘要生成与开放式问答上只省 7–13% 的成本。
- 前提假设：未读正文。
- 对应到我们 [推断]：一个重要的反面数字：代理与真值的相关性不高时，控制变量省得很少。按 1−ρ² 反推，7–13% 对应 ρ 约 0.26–0.36 [推断，本卡自行换算]。我们若想省一半精确前向，需要 ρ ≥ 约 0.71。会改变的设计点：先在一个小的预实验子集上估 ρ，再决定是否值得做。
- 相关度：B
- 原文引用："7-13% cost reduction"（摘要）

### S1-13
- 作者：Zhaoyi Zhou, Yuda Song, Andrea Zanette
- 题目：Accelerating Unbiased LLM Evaluation via Synthetic Feedback
- 出处：arXiv 2502.10563（读的是 v2，2025-02-25）[核实]；会议：页面关键词含 "ICML"，未明示，[未核实]
- URL：https://arxiv.org/html/2502.10563v2
- 核实状态：[核实] 正文 §4、§4.1、§4.2、§5.2（Table 1）、§5.4。摘要页未单独打开。
- 估计对象：均值（两模型对战的胜率）。
- 方法：Control Variates Evaluation：估计量 = 人工标注均值 − α×(同一子集上的合成评分均值 − 全体合成评分均值)，α* = Cov/Var（§4、式 3、Proposition 4.1）。
- 代价：k 个人工标注 + 全体合成评分。
- 精度证据：Proposition 4.1：方差 = (1−ρ²)Var[z]，"human annotation saving ratio" 定义为 ρ²（Definition 4.2）。Table 1 平均节省比：现成评估器 5.7%–12.2%；微调后 10.9%–24.8%（Chatbot Arena 上 Skywork-8B 微调后 24.8%）。
- 前提假设：α 与全体合成均值已知时无偏；α 用样本估计时"技术上有偏"但作者认为可忽略（§4.2）。**不报告置信区间**，用 bootstrap 的均方误差刻画。
- 对应到我们 [推断]：给出节省量公式的直接出处：精确前向数 ≈ (1−ρ²)×原需求。对 R_swap、F、F excess 适用。
- 相关度：B
- 原文引用："technically biased"（§4.2，指用样本估计 α 的情形）

### S1-14
- 作者：Pierre Boyeau, Anastasios N. Angelopoulos, Nir Yosef, Jitendra Malik, Michael I. Jordan
- 题目：AutoEval Done Right: Using Synthetic Data for Model Evaluation
- 出处：arXiv 2403.07008（v1 2024-03-09，v3 2026-06-01，注明为 camera-ready 版）[核实]；会议名页面未显示，未找到
- URL：https://arxiv.org/abs/2403.07008
- 核实状态：[核实] 仅摘要页。
- 估计对象：均值类评测指标（摘要层面）。
- 方法：用 AI 标注的合成数据加少量人工标注做模型评测（基于 PPI 系列方法 [记忆]），保持统计无偏。
- 代价：人工标注数。
- 精度证据：摘要：GPT-4 实验中有效人工样本量最多提高 50%。
- 前提假设：未读正文。
- 对应到我们 [推断]："代理 + 少量精确标签评测模型"的直接先例，但其对象是模型平均表现，不是逐单元极值。
- 相关度：B
- 原文引用：无

### S1-15
- 作者：Jannik Kossen, Sebastian Farquhar, Yarin Gal, Tom Rainforth
- 题目：Active Testing: Sample-Efficient Model Evaluation
- 出处：ICML 2021；arXiv 2103.05331 [核实]
- URL：https://arxiv.org/abs/2103.05331
- 核实状态：[核实] 仅摘要页。
- 估计对象：均值（测试风险）。
- 方法：主动挑选要标注的测试点，再对选择造成的偏差做校正，同时降低方差。
- 代价：测试标签数。
- 精度证据：摘要无数字（实验为 WideResNet 与高斯过程，Fashion-MNIST、CIFAR-100）。未找到。
- 前提假设：未读正文。
- 对应到我们 [推断]：与 S1-04 同类（重要性/主动抽样估均值）。若采用非均匀抽样，这篇是 ML 评测侧的先例。
- 相关度：B
- 原文引用：无

### S1-16
- 作者：Raphael Tang, Jaejun Lee, Ji Xin, Xinyu Liu, Yaoliang Yu, Jimmy Lin
- 题目：Showing Your Work Doesn't Always Work
- 出处：ACL 2020；arXiv 2004.13705 [核实]
- URL：https://arxiv.org/abs/2004.13705 ；正文 https://ar5iv.labs.arxiv.org/html/2004.13705（arXiv 官方实验站的 HTML 转换）
- 核实状态：[核实] 摘要页；正文 §3（式 3.6）、§3.1（Theorem 1）、§4.2–§4.3（Figure 2–4）。
- 估计对象：最大值的期望：从分布中抽 n 次、取最大的期望值 θ_n（"best-of-n 的期望"）。
- 方法：分析 Dodge et al. 的 MeanMax（把经验分布代入期望最大值公式，相当于有放回的 V 统计量）；给出无偏替代：对样本的全部 n 元子集取最大再平均（无放回的 U 统计量）。
- 代价：B 次评估用于估计 n ≤ B 的 θ_n。
- 精度证据：Theorem 1：MeanMax **负偏**（低估期望最大值），n=1 时无偏，n>1 且分布非退化时严格为负。Figure 4：名义 95% 的 percentile bootstrap 区间在 n=20 时（B=50）经验覆盖率降到约 0.7。真值由 1,000,000 次蒙特卡洛得到（近似真值，但误差很小）。
- 前提假设：评估值 i.i.d.；估计对象是"n 次抽取的最大值的期望"，**不是总体最大值**。
- 对应到我们 [推断]：(1) "每窗随机抽 n 个 swap、取最好一个"的期望收益 E[max of n] 是一个可无偏估计的均值型量（U 统计量），可以作为 H_w 之外的、有保证的预算化 headroom 曲线；(2) 它随 n 单调上升，n=M_w 时等于 max_a D_w(a)，所以任何 n<M_w 的版本都从下方逼近 H_w；(3) 对最大值类量用 bootstrap 区间不可靠。会改变的设计点：若报告抽样版 headroom，名称应是"budget-n 期望最优 swap 收益"之类，并写明是 H_w 的下界。
- 相关度：A
- 原文引用："statistically biased, under weak conditions"

### S1-17
- 作者：Jesse Dodge, Suchin Gururangan, Dallas Card, Roy Schwartz, Noah A. Smith
- 题目：Expected Validation Performance and Estimation of a Random Variable's Maximum
- 出处：arXiv 2110.00613（2021-10-01）[核实]；检索结果显示 ACL Anthology 编号 2021.findings-emnlp.342（Findings of EMNLP 2021），该页未打开 [未核实]
- URL：https://arxiv.org/abs/2110.00613
- 核实状态：[核实] 仅摘要页。前作 Show Your Work: Improved Reporting of Experimental Results（同一批作者，arXiv 1909.03004）的摘要页也已打开核实题目与作者。
- 估计对象：最大值的期望（同 S1-16）。
- 方法：比较三个估计量的偏差、方差与均方误差。
- 代价：同 S1-16。
- 精度证据：摘要：无偏估计量方差最大；方差最小的偏差最大；两个有偏估计量在"比较两个模型谁更好"时导致的错误结论最少。数字未找到。
- 前提假设：未读正文。
- 对应到我们 [推断]：若报告 budget-n 期望最优收益曲线，无偏的 U 统计量未必是均方误差最小的；应事先登记用哪一个估计量。
- 相关度：B
- 原文引用：无

### S1-18
- 作者：Ian Waudby-Smith, Aaditya Ramdas
- 题目：Confidence sequences for sampling without replacement
- 出处：NeurIPS 2020（Advances in Neural Information Processing Systems 33）[核实]
- URL：https://proceedings.neurips.cc/paper/2020/hash/e96c7de8f6390b1e6c71556e4e0a4959-Abstract.html
- 核实状态：[核实] 出版方摘要页。arXiv 编号未找到。
- 估计对象：有限总体均值（及超几何参数）。
- 方法：对无放回抽样构造 Hoeffding 型与 empirical-Bernstein 型的时间一致置信序列，以及固定时刻的置信区间。
- 代价：不适用。
- 精度证据：摘要称优于此前的界；数字未找到。
- 前提假设：观测有界；无放回均匀抽样。
- 对应到我们 [推断]：S1-01 附录 E 的 Proposition E.3 引用的就是这一工具。用于：窗内精确样本数很小（CLT 不可信）时，对残差 D−λg 的窗内均值给非渐近区间；也支持"边抽边看、达到精度就停"而不破坏覆盖率。前提是残差有已知上下界，对 ADE 差需要另行给界（例如截断），这一点要用户裁定。
- 相关度：B
- 原文引用：无

### S1-19
- **已并入 S2-17**（同一篇：Kang et al., Approximate Selection with Guarantees using Proxies）。S1 流只读了摘要，S2 流读了正文。

---

### 附：C 级简记（不单独成卡）
- Naoki Egami, Musashi Hinck, Brandon M. Stewart, Hanying Wei. Using Imperfect Surrogates for Downstream Inference: Design-based Supervised Learning for Social Science Applications of Large Language Models. NeurIPS 2023. arXiv 2306.04746。[核实：摘要页] 通过控制金标抽样概率得到双稳健估计；代理准确率 80–90% 时直接使用仍会有明显偏差。
- Kristina Gligorić, Tijana Zrnic, Cinoo Lee, Emmanuel J. Candès, Dan Jurafsky. Can Unconfident LLM Annotations Be Used for Confident Conclusions? NAACL 2025. arXiv 2408.15204。[核实：摘要页] 按 LLM 置信度选人工标注对象；摘要称各设定下人工标注减少 25% 以上。
- Ivi Chatzi, Eleni Straitouri, Suhas Thejaswi, Manuel Gomez Rodriguez. Prediction-Powered Ranking of Large Language Models. NeurIPS 2024. arXiv 2402.17826。[核实：摘要页] 用 PPI 给每个模型输出 rank-set，渐近覆盖真实名次。是 PPI 用于"排序"的例子，对象是少数模型的名次，不是大量动作的 argmax。
- Hado van Hasselt. Estimating the Maximum Expected Value: An Analysis of (Nested) Cross Validation and the Maximum Sample Average. arXiv 1302.7175。[核实：摘要页] 摘要称最大期望值不存在无偏估计量。针对的是**带噪声**的多个随机变量；我们单窗内无噪声，其"样本均值最大值正偏"的结论不适用于我们（该偏差方向本身未在摘要页核实，属 [记忆]）。
- James Bergstra, Yoshua Bengio. Random Search for Hyper-Parameter Optimization. JMLR 13:281–305, 2012。[核实：JMLR 摘要页] 随机搜索作为基线。常被引用的"抽 n 个点，至少一个落入最好的 q 比例的概率为 1−(1−q)^n"未在摘要页见到，属 [记忆]。

---

### 本流综合判断（全部为 [推断]，供主代理使用）

**(a) R_swap 一类"均值的均值"。**
- 被比较的两种做法：①每窗穷举全部 M_w 个动作；②每窗对全部动作算代理 g_w，并对均匀无放回的 n_w 个动作算精确 D_w。度量：估计量的方差与区间宽度；基线：做法①（窗内无抽样误差）。
- 估计量：R̂_w = mean_all(λ g_w) + mean_sample(D_w − λ g_w)。在已知抽样设计下对任意固定 λ 设计无偏；窗内方差 = (1 − n_w/M_w) × S²_w(D − λg) / n_w。λ 取最优时 S² ≈ (1−ρ_w²) S²_w(D)。
- 区间：有文献支持的三条路——有限总体无放回 CLT（S1-01 附录 B/E.4）、非渐近无放回区间（S1-18，需有界）、分层 PPI（S1-05，渐近）。
- 能省多少取决于 ρ。文献里的实测节省跨度很大：7–13%（S1-12）、5.7–24.8%（S1-13）、最多 50% 有效样本量（S1-14）、Table 2 的 15–60%（S1-01）、相对经典 70–85%（S1-04）。不能事先假定我们的代理属于哪一档。
- 一个与代理无关的要点：若目标是"窗口总体"上的均值（把 development 窗口看作样本），总方差 = 窗间方差/W + 窗内抽样方差的平均/W。窗内穷举只消掉第二项；第一项不变。因此即使不用代理，每窗只抽 n_w 个动作的简单随机抽样本身就是无偏的，方差增量可以直接算出来。是否需要代理，取决于第二项相对第一项的大小，这需要一个小的预实验来估。若目标是"这 W 个窗口本身"的有限总体量，则只有第二项。两种目标对应不同的区间，需用户裁定并登记。
- 窗口嵌套在 recording 与 vehicle-day 内，窗间不独立；整群处理见 S1-07。

**(b) H_w = max(0, max_a D_w(a)) 一类逐窗极值的均值。**
- 偏差方向：单次评估无噪声时，任何子集 A⊂全部动作都有 max_{a∈A} D_w(a) ≤ max_a D_w(a)，因此 Ĥ_w = max(0, max_{a∈A} D_w) ≤ H_w **逐窗、以概率 1 成立**，对窗取均值后仍是下界。即抽样版 headroom 低估真值，是确定性的单侧界，不是统计意义上的区间。这与带噪声情形（最大样本均值正偏）方向相反。L_d 若为逐窗最坏损失（对 D 取 min），则抽样版同理给出相反方向的单侧界。
- 用代理挑子集（例如代理 top-m）不改变这个方向：仍是下界，只是通常更紧。
- 上界：本次 S1 检索范围内，**未见**对"有限集合上确定性函数的最大值"用代理校正并给出有效上界或双侧区间的方法。PPI 系列覆盖分位数（q<1），不覆盖端点。没有结构假设（Lipschitz、代理误差有界等）时，上界只能来自穷举。若愿意假设 |D_w(a) − g_w(a)| ≤ ε_w 对全部动作成立，则 max_a g_w − ε_w ≤ max_a D_w ≤ max_a g_w + ε_w，但 ε_w 本身无法从子集得到保证，只能用分位数代替（由此得到的是"除去至多 q 比例动作后"的界）。
- 有保证的替代量（改问法，不是估 H_w）：
  1. 逐窗 q 分位数（S1-01 Corollary B.2），可带区间；
  2. budget-n 期望最优收益 E[max of n 个随机 swap]（S1-16 的 U 统计量），无偏，是 H_w 的下界曲线；
  3. 高收益动作集合的召回率保证（S1-19）；
  4. 均匀抽 n 个动作时，样本最大值不低于窗内 (1−q) 分位数的概率为 1−(1−q)^n（标准结论，[记忆]，本次未找到可核实的出处）。
- 与协议的关系：协议 §5.1 已规定未穷举不得称 "exact full-outside swap oracle"。以上任何抽样版都只能以下界或替代量的名义报告。

**对"Jerry 可能指的工作"的线索（S1 范围内）**：最贴近"部分是统计问题 + 避免穷举"的是 PPI 系列（S1-01/02/04/05）以及它在调查抽样里的原型（两阶段抽样、回归/差分估计量、控制变量；S1-06、S1-10）。这只是候选排序的输入，不是结论。


---

## S2 卡片：少量评估找最优或最差离散动作

检索日期：2026-11-10。子代理：S2。共 18 张完整卡片（S2-01 … S2-18），另附 7 条"仅书目/摘要级"背景条目（S2-B1 … S2-B7，不计入卡片数）。

**核实方式说明（适用于全部卡片）**：[核实] 指本次用 WebFetch 打开了所列页面。WebFetch 返回的是小模型对页面的抽取结果，不是我逐字阅读原文；arXiv PDF 直接抓取得到的是二进制，无法读取，因此"正文"级核实都来自 arXiv HTML 或 ar5iv（arXiv Labs 的 HTML 渲染）页面，且多数只覆盖页面前 100,000 字符（各卡片注明）。卡片里的英文引句同样经由该抽取得到，主代理复核时请以原页面为准。凡写"[推断]"的段落是我对"单窗无噪声、动作数 M_w = K×max(N_w−K,0)"设定的推演，不是论文的结论。

**贯穿全流的三条推断（供主代理使用，均为 [推断]）**

1. 记 M = M_w，只评估其中 m < M 个动作、得到最大值 Ĥ(m)。因为评估无噪声，Ĥ(m) ≤ H_w 对每个窗口都成立，是**单侧下界**；对"最坏可达损失" L_d 同理，只评估子集得到的最坏值不比真值更极端。两者的偏差方向都是"低估极端程度"，窗口均值也继承这一方向。没有结构假设时，m < M 无法给出 H_w 的上界（见 S2-01、S2-10 的原文论述）。
2. 随机不放回抽 m 个动作时，命中"前 t 名之一"的概率是 1 − C(M−t, m)/C(M, m)。M=364 时（本次用 Python 标准库算出）：m=36 → t=1: 0.099，t=4: 0.342，t=18: 0.854，t=36: 0.981；m=73 → t=1: 0.200，t=18: 0.984；m=182 → t=1: 0.500。这是分位数意义上的保证（与 S2-02 的 Corollary 3 同型），对 argmax 本身的命中率恰为 m/M。
3. 随机 bandit 的样本复杂度形如 Σ σ²/Δ_a²（S2-06）。σ→0 时每个臂拉一次即得精确值，复杂度退化为 M 次——即穷举。这类理论在我们的单窗问题里不提供低于 M 的节省；它们可用的位置是"跨窗/跨 recording 的随机性"或"带噪声的廉价代理"，不是单窗内的精确评估。

---

### S2-01
- **作者**：Kevin Jamieson, Ameet Talwalkar
- **题目**：Non-stochastic Best Arm Identification and Hyperparameter Optimization
- **出处**：arXiv 2015（arXiv 页面未列会议；[记忆] 后发表于 AISTATS 2016，本次未核实）
- **URL**：https://arxiv.org/abs/1502.07943 ；正文 https://ar5iv.labs.arxiv.org/html/1502.07943
- **核实状态**：[核实] 摘要（arXiv abs）＋正文（ar5iv，Section 2、3、5）。
- **估计对象**：最小值/最优臂识别（argmin 极限损失）。
- **方法**：把每个臂看成一条由 oblivious adversary 事先固定、收敛到 ν_i 的损失序列，不假设 i.i.d. 噪声；分析 Successive Halving（逐轮淘汰一半）。
- **代价**：Theorem 1：预算 B > z = 2⌈log₂n⌉·max_{i≥2} i·(1+γ̄⁻¹((ν_i−ν₁)/2)) 时返回最优臂；只观测 2n+1 次损失（Table 1）。Theorem 2/3：均匀分配需要 B > max_i n·γ̄⁻¹((ν_i−ν₁)/2)，且最坏情况下是紧的。Example 2：约 4n·log₂n 对约 n²。
- **相对精确真值的精度证据**：理论为"预算足够则精确返回最优臂"，但阈值 z 依赖未知的包络 γ̄。实验（Section 5.2，Figure 5，kernel SVM）：墙钟时间比均匀分配和 Successive Rejects 快一个数量级以上；Section 5.3（Figure 6）：均匀分配慢 2–8 倍。未见"相对穷举真值的命中率"表格。
- **前提假设**：序列收敛；不需要噪声模型、光滑性或单调性；收敛速度未知。
- **无噪声情形是否适用**：框架本身不含随机噪声，是本流里与"确定性"最接近的 BAI 理论。但它的"臂"是**可以部分拉动、逐步逼近极限**的序列。我们的动作一次前向即得精确值（相当于 γ ≡ 0，拉一次到位），不存在可淘汰的"低保真中间值"，于是 SH 退化为"每个臂评估一次"= 穷举。[推断] 只有当存在廉价、收敛到 D_w(a) 的多保真近似（如截短的模型、更少的时间步）时，这个框架才能省算力。
- **只评估 m 个动作时的保证**：论文 Section 2 明确指出，不知道收敛速度就既不能否定也不能验证某个臂最优或 ε-最优。对应到我们：未评估的动作没有任何界，只有单侧下界。
- **对应估计量与设计影响**：H_w、L_d。支持协议 §5.1 的命名规定：未穷举时不得称 exact oracle。
- **相关度**：A（直接给出"无假设则无法认证最大值"的文献依据）。
- **原文引用**："we introduce the non-stochastic best-arm identification problem"（摘要）

### S2-02
- **作者**：Lisha Li, Kevin Jamieson, Giulia DeSalvo, Afshin Rostamizadeh, Ameet Talwalkar
- **题目**：Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization
- **出处**：Journal of Machine Learning Research 18 (2018) 1–52（arXiv 页面的 journal ref）
- **URL**：https://arxiv.org/abs/1603.06560 ；正文 https://ar5iv.labs.arxiv.org/html/1603.06560
- **核实状态**：[核实] 摘要＋正文（ar5iv 前 100,000 字符：Section 3、4、5 的部分）。
- **估计对象**：最小值（从随机抽取的配置中找近优者）。
- **方法**：对"配置数 n 与每个配置的资源 B/n"做几何网格，每档运行一次 SuccessiveHalving。
- **代价**：约为单次 SuccessiveHalving 的 (s_max+1) 倍（Section 3.2）。
- **相对精确真值的精度证据**：Corollary 3（Section 5）给的是**分位数保证**：以概率 ≥1−δ，返回的配置落在分布的约 log(2/δ)/n 顶部分位内，不保证全局最优。经验加速：摘要/引言称比贝叶斯优化快 5×–30×；Section 4.2.2（Figure 8）对随机搜索 70×。这些比较的对象是其他搜索方法，不是穷举真值。
- **前提假设**：损失序列收敛（Assumption 1）；极限值 i.i.d. 来自未知分布 F（Assumption 2）；包络 γ。
- **无噪声情形是否适用**：分位数论证不依赖噪声，可直接转写为我们的随机子集保证（见文首推断 2）；逐步淘汰的部分同 S2-01，在"一次前向即精确"的设定下不产生节省。
- **只评估 m 个动作时的保证**：命中前 q 分位的概率 1−(1−q)^m 型；对 max 的数值没有上界。
- **对应估计量与设计影响**：H_w 的"随机 m 子集下界"应报告为"前 q 分位命中概率"，而不是 oracle。
- **相关度**：B。
- **原文引用**："Hyperband performs a geometric search in the average budget per configuration."（Section 3.2）

### S2-03
- **作者**：Zohar Karnin, Tomer Koren, Oren Somekh
- **题目**：Almost Optimal Exploration in Multi-Armed Bandits
- **出处**：ICML 2013，PMLR 28(3):1238–1246
- **URL**：https://proceedings.mlr.press/v28/karnin13.html
- **核实状态**：[核实] 摘要（PMLR 页面）。正文未打开；Sequential Halving 的具体误差界公式本卡不写（我只有 [记忆]，见 S2_unverified）。
- **估计对象**：最优臂识别（固定预算与固定置信度各一个算法）。
- **方法**：无参数的逐轮减半（固定预算）与指数间隔淘汰（固定置信度）。
- **代价**：摘要称上界与下界之间只差问题参数的双对数因子；公式未在摘要页给出。
- **相对精确真值的精度证据**：摘要级未找到数字。
- **前提假设**：随机（stochastic）臂。
- **无噪声情形是否适用**：[推断] 噪声为零时每臂一次即精确，算法的淘汰逻辑没有可利用的信息增量；不提供低于 M 次的保证。
- **只评估 m 个动作时的保证**：无（理论对象是重复采样，不是子集评估）。
- **对应估计量与设计影响**：若把"窗口"当作随机性来源、要找"跨窗平均收益最大的固定规则"，这类算法才对口；那是策略选择问题，不是 H_w。
- **相关度**：B。
- **原文引用**："only doubly-logarithmic in the problem parameters"（摘要，片段）

### S2-04
- **作者**：Sébastien Bubeck, Tengyao Wang, Nitin Viswanathan
- **题目**：Multiple Identifications in Multi-Armed Bandits
- **出处**：arXiv 2012（[记忆] ICML 2013，本次未核实会议）
- **URL**：https://arxiv.org/abs/1205.3181 ；正文 https://ar5iv.labs.arxiv.org/html/1205.3181
- **核实状态**：[核实] 正文（ar5iv：引言、Theorem 1、实验）。
- **估计对象**：top-m 识别（固定预算）。
- **方法**：SAR（Successive Accepts and Rejects）：每阶段接受或拒绝一个臂。
- **代价**：Theorem 1：e_n ≤ 2K²·exp(−(n−K)/(8·loḡ(K)·H₂^⟨m⟩))，H₂^⟨m⟩ = max_i i·(Δ_(i)^⟨m⟩)⁻²。
- **相对精确真值的精度证据**：理论误差概率界如上；实验中指出 Successive Rejects 在 m>1 时表现差，有时不如均匀采样（论文实验节）。引言称 SR 用 O(H log²K) 次评估找到最优臂。
- **前提假设**：奖励 i.i.d.、支撑在 [0,1]（可推广到 σ-subgaussian）；均值互异。
- **无噪声情形是否适用**：界里的 n−K 表明至少每臂一次；[推断] 无噪声时 n=K 即零误差，界本身不再有信息。
- **只评估 m 个动作时的保证**：无。
- **对应估计量与设计影响**：训练标签阶段若想"只精确标注 top-m 动作"，这类算法在无噪声下帮不上忙，需要代理模型（见 S2-16 至 S2-18）。
- **相关度**：B。
- **原文引用**："SR performs badly for m-best arms identification when m>1"（实验节，片段）

### S2-05
- **作者**：Aurélien Garivier, Emilie Kaufmann
- **题目**：Optimal Best Arm Identification with Fixed Confidence
- **出处**：COLT 2016（arXiv 页面 comments）
- **URL**：https://arxiv.org/abs/1602.04589 ；正文 https://ar5iv.labs.arxiv.org/html/1602.04589
- **核实状态**：[核实] 摘要＋正文（ar5iv 前 100,000 字符：Theorem 1、Section 2.2）。
- **估计对象**：最优臂识别（固定置信度）。
- **方法**：Track-and-Stop：跟踪下界给出的最优采样比例，配 Chernoff 型停止规则。
- **代价**：Theorem 1：E[τ_δ] ≥ T*(μ)·kl(δ,1−δ)。高斯情形 Σ_a 2σ²/Δ_a² ≤ T*(μ) ≤ 2Σ_a 2σ²/Δ_a²（Section 2.2；上界在论文中带条件陈述）。
- **相对精确真值的精度证据**：渐近最优性是定理，不是相对穷举真值的经验命中率；未找到后者。
- **前提假设**：单参数指数族、最优臂唯一。
- **无噪声情形是否适用**：论文未讨论确定性奖励。[推断] T* 与 σ² 成正比，σ→0 时下界趋于 0，而"每臂至少一次"这一平凡下界接管——即 M 次。因此固定置信度理论在单窗内给不出比穷举更省的方案。
- **只评估 m 个动作时的保证**：无。
- **对应估计量与设计影响**：回应"这是统计问题"时需要说清：统计性在跨窗总体（S1 的范围），不在单窗内的 max。
- **相关度**：B。
- **原文引用**："We prove a new, tight lower bound on the sample complexity."（摘要）

### S2-06
- **作者**：Rémi Munos
- **题目**：Optimistic Optimization of a Deterministic Function without the Knowledge of its Smoothness
- **出处**：Advances in Neural Information Processing Systems 24 (NIPS 2011)（页码 783–791 来自搜索结果，未在所开页面上看到）
- **URL**：https://proceedings.neurips.cc/paper/2011/hash/7e889fb76e0e07c11733550f2a6c7a5a-Abstract.html
- **核实状态**：[核实] 摘要（NeurIPS proceedings 页面）。正文未打开。
- **估计对象**：最大值（确定性函数，有限评估预算 n）。
- **方法**：DOO（已知半度量，按层次划分做乐观展开）与 SOO（不需要知道半度量，同时在各尺度上展开）。
- **代价**：n 次函数评估；摘要称 DOO 的有限样本界由"近优状态的数量"刻画，SOO 接近最优调参的 DOO。具体速率未在摘要页给出。
- **相对精确真值的精度证据**：摘要级未找到数字。
- **前提假设**：f 在某个全局最大点附近相对某半度量局部光滑；需要空间的层次划分。
- **无噪声情形是否适用**：本文就是无噪声设定。可用的前提是动作空间上有一个使 D_w 局部光滑的半度量与层次划分。[推断] 我们的动作是 (o,i) 网格，o 是槽位、i 是截断外对象；是否存在这样的度量（例如按 i 的距离排序、按 o 的删除分量排序）是经验问题，并且主损失的 Top-1 模态切换会造成跳变，直接违反局部光滑的可能性不能排除。
- **只评估 m 个动作时的保证**：简单遗憾界（依赖近优维数）；假设不成立时无保证，结果仍是单侧下界。
- **对应估计量与设计影响**：H_w 的结构化搜索候选；需要先用穷举真值检验光滑性假设（路线 A 的评测对象之一）。
- **相关度**：B。
- **原文引用**："The function f is assumed to be locally smooth."（摘要，经抽取，可能为片段）

### S2-07
- **作者**：Nando de Freitas, Alex Smola, Masrour Zoghi
- **题目**：Exponential Regret Bounds for Gaussian Process Bandits with Deterministic Observations
- **出处**：ICML 2012（arXiv 页面 comments）
- **URL**：https://arxiv.org/abs/1206.6457
- **核实状态**：[核实] 摘要（arXiv abs）。ar5iv 无该文 HTML（307 跳回 abs），正文未读。
- **估计对象**：最大值（简单遗憾）。
- **方法**：与 GP-UCB 相关的 branch-and-bound：用置信上界剔除区域。
- **代价**：t 次观测；遗憾以高概率按 O(e^{−τt/(ln t)^{d/4}}) 衰减，对比有噪声时约 O(1/√t)。
- **相对精确真值的精度证据**：摘要只有速率，未找到经验数字。
- **前提假设**：摘要只写"some regularity assumptions"；[记忆] 需要已知核、连续紧定义域、最优点附近的二次型行为，本次未核实。
- **无噪声情形是否适用**：专为无噪声而写，说明去掉噪声后速率可从多项式变为指数——**前提是 GP/核结构成立**。对有限、无结构的动作集不适用。
- **只评估 m 个动作时的保证**：结构成立时给高概率简单遗憾界；[推断] 核设错时界失效，仍只有单侧下界。
- **对应估计量与设计影响**：若要在 (o,i) 上用 GP 代理搜索 H_w，应登记为探索性，并以穷举真值报告命中率。
- **相关度**：B。
- **原文引用**："we attack the deterministic case and attain a much faster exponential convergence rate"（摘要）

### S2-08
- **作者**：Cédric Malherbe, Nicolas Vayatis
- **题目**：Global optimization of Lipschitz functions
- **出处**：arXiv 2017（[记忆] ICML 2017，本次未核实会议）
- **URL**：https://arxiv.org/abs/1703.02628 ；正文 https://ar5iv.labs.arxiv.org/html/1703.02628
- **核实状态**：[核实] 摘要＋正文（ar5iv 前 100,000 字符：Section 2.2，Proposition 3/5/6，Lemma 9，Theorem 16/17，AdaLIPO 部分）。
- **估计对象**：最大值（无噪声黑箱，仅假设 Lipschitz）。
- **方法**：LIPO：均匀抽候选点，仅当上界 min_i(f(X_i)+k‖x−X_i‖) 不低于当前最好值时才评估；AdaLIPO 在线估计 k。
- **代价**：n 次函数评估；Proposition 6：固定 k 时极小极大速率为 k·n^{−1/d} 阶；Theorem 16：在局部单侧 Hölder 条件下 κ=1 时为指数速率。
- **相对精确真值的精度证据**：理论速率如上；论文有标准全局优化基准的数值实验，本次未抽取具体数字（未找到）。
- **前提假设**：无噪声；Lipschitz 常数有限；LIPO 需已知 k。
- **无噪声情形是否适用**：是无噪声理论。两条与我们直接相关：(a) Proposition 3 及其后的论述：任何一致的方法最终都要覆盖整个输入空间；Proposition 5：有限步时任何算法在 Lipschitz 类上都可能有任意大的损失。(b) Lemma 9：已知 k 时，上界低于当前最好值的点**可证明不可能是最大点**，可以跳过而不损失精确性。
- **只评估 m 个动作时的保证**：若我们能给出有效的 k（对动作间某个距离），则得到 H_w 的**双侧界**：下界为已评估最大值，上界为 max over 未评估点的 min_i(D(a_i)+k·d(a,a_i))。[推断] k 由数据估计时（AdaLIPO 型），上界只在概率意义或渐近意义下成立，不能称精确；且 Top-1 模态切换使有效 k 可能很大，上界变得无用。
- **对应估计量与设计影响**：H_w、L_d。给出"带上界的剪枝"在什么条件下保持精确的判据；可作为路线 A 中一个被评测的估计器（报告上界覆盖率与剪枝比例）。
- **相关度**：A。
- **原文引用**："the design of any consistent method ends up to covering the whole input space"（Section 2.2）

### S2-09
- **作者**：Alexandra Carpentier, Michal Valko
- **题目**：Extreme bandits
- **出处**：NeurIPS 2014（arXiv 页面 comments；该 arXiv 记录提交于 2026-04-27，是 2014 年论文的后补上传。页码 1089–1097 仅来自搜索结果，未核实）
- **URL**：https://arxiv.org/abs/2604.24545 ；正文 https://arxiv.org/html/2604.24545
- **核实状态**：[核实] 摘要＋正文（arXiv HTML：Section 1–7，Definition 1/2，Theorem 2；抽取时注明 Theorem 2 的渲染有乱码，界取自 Section 6）。
- **估计对象**：最大值（n 次采样中出现过的最大样本值）。
- **方法**：ExtremeHunter：估计各臂尾指数，偏向尾部最重的臂。
- **代价**：n 次采样；extreme regret 相对 oracle 期望最大值的比例为 O(n^{−b/((b+1)α*)})。
- **相对精确真值的精度证据**：只有遗憾速率；未找到相对穷举的命中率。
- **前提假设**：各臂为二阶 Pareto 重尾分布，min α_k > 1，需已知 b ≤ min β_k。论文说明其前身 max-k-armed bandit（Cicirello & Smith；Streeter & Smith）假设 Gumbel/Fréchet 参数族。
- **无噪声情形是否适用**：不适用。extreme/max-k bandit 的"臂"是一个**分布**，重复拉动得到不同样本，目标是样本最大值。我们的每个动作是一个确定值。[推断] 只有把"臂"重新定义为一组动作（例如固定 o 的一行、或按某特征分的桶），在桶内随机抽动作，才构成 max-k 问题；但 D_w 有界且桶内动作有限，重尾假设不成立，论文的定理不覆盖。
- **只评估 m 个动作时的保证**：无可迁移的保证。
- **对应估计量与设计影响**：说明"max-k bandit"这一名称与我们的问题只是表面相似；Jerry 若指此类，应先确认臂的定义。
- **相关度**：C。
- **原文引用**："We focus on Fréchet distributions in this work."（Section 3）

### S2-10
- **作者**：Ricardo Baptista, Matthias Poloczek
- **题目**：Bayesian Optimization of Combinatorial Structures
- **出处**：ICML 2018（arXiv 页面 comments）
- **URL**：https://arxiv.org/abs/1806.08838 ；正文 https://ar5iv.labs.arxiv.org/html/1806.08838
- **核实状态**：[核实] 摘要＋正文（ar5iv：模型、实验 Table 1–3）。
- **估计对象**：最大/最小值（二值组合空间上的黑箱）。
- **方法**：BOCS：二阶（一次项＋两两交互）稀疏贝叶斯线性回归（horseshoe 先验）作代理，采集步用 SDP 松弛或模拟退火。
- **代价**：d=10 用 100 次评估（BQP）；d=24 用 150 次（Ising）；d=25 用 250 次（contamination）。
- **相对精确真值的精度证据**：只有 BQP（d=10，可穷举 2¹⁰）报告了相对全局最优的简单遗憾：Table 1，L_c=1、λ=0 时 EI 0.49±0.13，BOCS-SA 0.02±0.02，BOCS-SDP 0.03±0.02（表中数值为 ×10 后）。Ising（2²⁴）论文称穷举不可行，只比较找到的最好值。
- **前提假设**：目标近似二阶可加；观测模型含高斯噪声项，但多个基准按定义是确定性计算。
- **无噪声情形是否适用**：算法可用于无噪声；没有"找到最大值"的保证，唯一的理论界针对采集步的 SDP 舍入（O(log d) 近似）。
- **只评估 m 个动作时的保证**：无；经验上的简单遗憾。单侧下界。
- **对应估计量与设计影响**：[推断] 单 swap 的动作空间只有 K×(N_w−K)（几百个），不是 2^d；BOCS 类方法的对口场景是**多 swap（r≥2）**的子集选择，那里二阶模型恰好对应"单 swap 主效应＋两两交互"。
- **相关度**：B（多 swap）。
- **原文引用**："Note that the worst case guarantee is essentially the best possible under standard complexity assumptions."（采集步一节）

### S2-11
- **作者**：Changyong Oh, Jakub M. Tomczak, Efstratios Gavves, Max Welling
- **题目**：Combinatorial Bayesian Optimization using the Graph Cartesian Product
- **出处**：NeurIPS 2019（arXiv 页面 comments）
- **URL**：https://arxiv.org/abs/1902.00448 ；正文 https://ar5iv.labs.arxiv.org/html/1902.00448
- **核实状态**：[核实] 摘要＋正文（ar5iv：§2–§4，Table 1–3）。
- **估计对象**：最大/最小值（有序与类别变量的组合空间）。
- **方法**：COMBO：在各变量子图的笛卡尔积图上用 ARD 扩散核的 GP，horseshoe 先验做变量选择。
- **代价**：每个基准 100–320 次评估，搜索空间 ≈2.1×10⁶ 到 ≈1.15×10¹⁸（§4，Table 1–3）。
- **相对精确真值的精度证据**：**未找到**。论文没有报告任何基准的已知全局最优，也未说明是否达到；比较对象是其他方法的最好值（例如 contamination λ=0：COMBO 21.28±0.03 对 BOCS-SDP 21.37±0.03，Table 1；Ising 上 COMBO 并非最好）。
- **前提假设**：目标在组合图上平滑（扩散核）；NAS 基准明确带噪声。
- **无噪声情形是否适用**：可用；无遗憾界，采集函数的优化本身是启发式局部搜索。
- **只评估 m 个动作时的保证**：无。
- **对应估计量与设计影响**：同 S2-10，对口多 swap。抽取中发现一处论文内部不一致（pest control 的变量数 21 对 25），记入 S2_unverified。
- **相关度**：B。
- **原文引用**："COMBO outperforms consistently the latest state-of-the-art while maintaining computational and statistical efficiency."（摘要）

### S2-12
- **作者**：Xingchen Wan, Vu Nguyen, Huong Ha, Binxin Ru, Cong Lu, Michael A. Osborne
- **题目**：Think Global and Act Local: Bayesian Optimisation over High-Dimensional Categorical and Mixed Search Spaces
- **出处**：ICML 2021（arXiv 页面 comments）。方法名 CASMOPOLITAN。
- **URL**：https://arxiv.org/abs/2102.07188 ；正文 https://ar5iv.labs.arxiv.org/html/2102.07188
- **核实状态**：[核实] 摘要＋正文（ar5iv 前 100,000 字符：Section 3 定理、Section 4）。
- **估计对象**：最大值（高维类别与混合空间）。
- **方法**：Hamming 距离信赖域内的局部 GP＋定制核，停滞时用 UCB 规则重启。
- **代价**：对抗攻击实验 250 次查询；其余基准的预算在已读部分未找到。墙钟：Table 1 中约为 COMBO 的 1/3（如 Pest 1130±80 s 对 3330±50 s）。
- **相对精确真值的精度证据**：未找到相对穷举真值的数字；Fig. 3 为相对基线的收敛曲线。
- **前提假设**：Assumption 3.1（f 有界）、3.2（局部 GP 在小信赖域内准确，作者说明只在渐近意义下成立）；分析采用带噪声的观测模型。
- **无噪声情形是否适用**：可用。Theorem 3.2：每次重启后有限步内到达**局部**最大或全局最大；Theorem 3.3/3.4：对重启次数的遗憾界。
- **只评估 m 个动作时的保证**：有限预算下只保证局部最优性（在 Hamming 邻域意义上），不给出全局 max 的界。
- **对应估计量与设计影响**：多 swap 时"Hamming 邻域"= 改动一个 swap，局部搜索的自然邻域结构；单 swap 不需要。
- **相关度**：B。
- **原文引用**："Overall, it is evident that casmopolitan performs the best"（Section 4.2）

### S2-13
- **作者**：Leonard Papenmeier, Luigi Nardi, Matthias Poloczek
- **题目**：Bounce: Reliable High-Dimensional Bayesian Optimization for Combinatorial and Mixed Spaces
- **出处**：NeurIPS 2023（arXiv 页面 journal ref）
- **URL**：https://arxiv.org/abs/2307.00618 ；正文 https://arxiv.org/html/2307.00618
- **核实状态**：[核实] 摘要＋正文（arXiv HTML 前 100,000 字符：Section 4，Appendix A/H 的部分）。
- **估计对象**：最大/最小值（组合与混合空间）。
- **方法**：把各类变量映射到逐步加维的嵌套嵌入，配信赖域 BO。
- **代价**：多数基准 200 次评估，LABS 与 MaxSat125 为 500 次；50 次重复（Section 4）。
- **相对精确真值的精度证据**：未找到相对穷举真值的数字。与本流最相关的是**失效证据**：把最优点随机搬移（二值变量以 0.5 概率翻转、类别标签置换）后，BODi 在 7 个基准中的 5 个上退化；COMBO 在 PestControl 上退到约等于随机搜索的水平（Section 4.6、Figure 4、Figure 7、Appendix H）。
- **前提假设**：一致性证明假设无噪声观测；Appendix A：样本数→∞ 时以概率 1 收敛到全局最优。
- **无噪声情形是否适用**：适用，但保证是渐近的。
- **只评估 m 个动作时的保证**：有限 m 无保证。
- **对应估计量与设计影响**：提醒：组合 BO 在基准上的好成绩可能来自"最优点恰好有特殊结构"。我们若评测搜索类估计器，应在真实穷举真值上报告，不外推基准结论。
- **相关度**：B。
- **原文引用**："the current state-of-the-art methods are not reliable"（摘要，片段）

### S2-14
- **作者**：Shali Jiang, Gustavo Malkomes, Benjamin Moseley, Roman Garnett
- **题目**：Efficient nonmyopic active search with applications in drug and materials discovery
- **出处**：arXiv 2018；页面说明它综述了 ICML 2017（"Efficient Nonmyopic Active Search"，PMLR 70:1714–1723，页码来自搜索结果）与 NeurIPS 2018 两篇论文
- **URL**：https://arxiv.org/abs/1811.08871 ；正文 https://ar5iv.labs.arxiv.org/html/1811.08871
- **核实状态**：[核实] 正文（ar5iv：Section 1–5，Table 1–3）。
- **估计对象**：在预算 T 内找到尽可能多的"目标"（二值标签），不是最大值。
- **方法**：ENS：一步收益加上"把剩余预算当作一个批次"的期望收益近似。
- **代价**：T 次 oracle 查询（实验 T=500 或 100–900）。
- **相对精确真值的精度证据**：Table 1（金属玻璃，900 次查询）：ENS 找到 815 个目标，two-step 802，one-step 798。Table 2（药物筛选，120 个活性类别，T=500）：ecfp4 上 303 对 297；gpidaph3 上 276 对 261。Table 3（批大小 100）：batch-ENS-32 263.5 对 greedy-batch 208.2。标签来自已全量标注的数据集。
- **前提假设**：oracle 为确定性指示函数（无标签噪声）；需要一个给出后验概率的分类模型；模型错设被列为开放问题（Section 5）。
- **无噪声情形是否适用**：设定本身无噪声。Theorem 1：任何多项式时间策略都不能在常数因子内逼近最优策略的期望效用。
- **只评估 m 个动作时的保证**：无最坏情况保证；经验召回。
- **对应估计量与设计影响**：若把"D_w(a) > 0 的动作"定义为目标，active search 给出的是"在 m 次内找到多少有益动作"，对应训练标签的高效采集与"是否存在有益 swap"（H_w>0 的指示），不对应 max 的数值。
- **相关度**：B。
- **原文引用**："No polynomial-time policy for active search can have expected utility within a constant factor of the optimal policy."（Theorem 1 的表述，经抽取；超过 15 词，主代理引用时请截短）

### S2-15
- **作者**：Rudy Bunel, Jingyue Lu, Ilker Turkaslan, Philip H.S. Torr, Pushmeet Kohli, M. Pawan Kumar
- **题目**：Branch and Bound for Piecewise Linear Neural Network Verification
- **出处**：Journal of Machine Learning Research 21 (2020)（JMLR 页面 https://www.jmlr.org/beta/papers/v21/19-468.html 出现在搜索结果中，未单独打开；arXiv HTML 页眉含 "21 2020"）
- **URL**：https://arxiv.org/abs/1909.06588 ；正文 https://arxiv.org/html/1909.06588v5
- **核实状态**：[核实] 正文（arXiv HTML v5 前 100,000 字符：Section 4、5.3、7.1）。
- **估计对象**：网络输出在输入域上的最小值（带可证明的上下界）。
- **方法**：分支定界：对子域用凸松弛算下界、用可行点算上界；下界超过全局上界的子域被剪掉。
- **代价**：ACAS 数据集上 BaBSB 一小时内成功率 98.40%，最好的基线 Reluplex 两小时 79.26%（Section 7.1）；达到同等成功率的运行时间约少两个数量级。
- **相对精确真值的精度证据**：方法本身是精确的（终止时上下界差小于容差）；上述数字是求解成功率，不是近似误差。
- **前提假设**：分段线性网络（ReLU、线性/卷积、max-pooling）；有界的**连续**输入域；需要可计算的松弛下界。Section 5.3 称给出合适的定界函数可推广到其他网络。
- **无噪声情形是否适用**：本身是确定性的精确方法。[推断] 迁移到我们的问题有两个障碍：(a) 动作是离散的 agent 替换，不是连续盒域，需要把"第 K 槽放入哪个 i"松弛成对象特征的凸包；(b) AutoBot/Wayformer 含注意力与 softmax，J 还经过 Top-1 模态选择，本文的松弛不覆盖。未找到针对此类结构、在几百个离散候选上优于直接穷举的结果。
- **只评估 m 个动作时的保证**：若有有效上界函数，可得到 H_w 的认证上界并保持精确；没有上界函数就退回单侧下界。
- **对应估计量与设计影响**：把"带界的剪枝"列为不做或远期事项的依据：定界函数的开发成本可能高于几百次前向。
- **相关度**：B。
- **原文引用**："The original problem is repeatedly split into sub-problems"（Section 4）

### S2-16
- **作者**：David E. Graff, Eugene I. Shakhnovich, Connor W. Coley
- **题目**：Accelerating high-throughput virtual screening through molecular pool-based active learning
- **出处**：arXiv 2020；arXiv 页面给出相关 DOI 10.1039/d0sc06805e（[记忆] Chemical Science 2021；RSC 页面返回 403，期刊卷期未核实）
- **URL**：https://arxiv.org/abs/2012.07127 ；正文 https://ar5iv.labs.arxiv.org/html/2012.07127
- **核实状态**：[核实] 摘要＋正文（ar5iv 前 100,000 字符：§2.1–§2.5、§3、§5；Table S1–S8 的数字经正文/补充表抽取）。
- **估计对象**：top-k 集合的召回（有限候选池上，确定性打分）。
- **方法**：代理模型（RF / NN / MPN）在已评估子集上训练，预测全池，按采集函数（greedy、UCB、TS、EI）选下一批做精确评估，迭代若干轮。
- **代价**：评估候选池的 0.6%–6%。
- **相对精确真值的精度证据**（真值 = 对全池的穷举对接打分，回顾式查表，§5.7）：
  - 10k 库，评估 6%，top-100 召回：RF 51.6%、NN 66.8%、MPN 67.0%；随机基线 5.6%（§2.1，Table S1）。
  - 50k 库，评估 6%，top-500：NN 74.8%、MPN 72.9%、RF 59.1%（Table S2）。
  - 2.1M 库，评估 2.4%，top-1000：MPN 97.7%、NN 95.7%、RF 84.3%（§2.2，Table S3）；评估 0.6% 时 MPN 82.2%（Table S5）。
  - 99.5M 库（AmpC），评估 2.4%，top-50,000：MPN-greedy 87.9%，MPN-UCB 94.8%（§2.3，Table S6）；评估 0.6% 时 52.0%（Table S8）。
  - 单轮"先随机 0.4% 再取 2.4%"：top-1000 召回 94.9%，对比多轮 97.7%（§2.4）。
- **前提假设**：打分确定、可查表；代理能从结构特征学到排序；候选池大（召回随池规模与模型容量上升）。
- **无噪声情形是否适用**：适用，评估即确定性真值，与我们同型。
- **只评估 m 个动作时的保证**：无理论保证；经验召回 < 100%，漏掉的 top 元素使估计的 max 偏低（单侧）。失效模式：小池（10k）上 6% 预算只有约 52%–67% 的 top-100 召回；在线更新不重训时 MPN 在 10k 上降到 44.6%（Table S1）；UCB 并不稳定优于 greedy；批次变小召回下降。
- **对应估计量与设计影响**：H_w、L_d、训练标签。[推断] 我们的单窗候选池只有几百个，比该文最小的库还小两个数量级；按该文"池越小、同比例预算下召回越低"的趋势，单窗内训练代理不划算，代理应**跨窗训练**（即 G_direct / SR-error 这类选择器），再在每窗做 top-m 精确验证。这使"screen then verify 的 top-1 命中率 vs m"成为路线 A 可直接登记的指标。
- **相关度**：A。
- **原文引用**："Structure-based virtual screening is an important tool in early stage drug discovery."（摘要）

### S2-17
- **作者**：Daniel Kang, Edward Gan, Peter Bailis, Tatsunori Hashimoto, Matei Zaharia
- **题目**：Approximate Selection with Guarantees using Proxies
- **出处**：PVLDB 2020（arXiv 页面 journal ref）
- **URL**：https://arxiv.org/abs/2004.00827 ；正文 https://ar5iv.labs.arxiv.org/html/2004.00827
- **核实状态**：[核实] 摘要＋正文（ar5iv 前 100,000 字符：Section 3–6、8，Figure 5/6/10/12，Table 4）。
- **估计对象**：满足谓词的记录集合（选择查询），带召回或精确率目标。
- **方法**：SUPG：全体记录都有廉价代理分数；按 ∝√(代理分数) 做重要性抽样（与均匀抽样 90/10 混合）取 s 次 oracle 标注，再用置信界选代理阈值。
- **代价**：s 次 oracle 调用（实验中 1,000 或 10,000）。
- **相对精确真值的精度证据**：无置信界的朴素阈值法（NoScope 类）在 90% 精确率目标下失败率高达 75%，精确率低至 20%（Figure 5，Section 6.2）；90% 召回目标下失败率高达 50%（Figure 6）；分布漂移下每个设定都未达标（Table 4）。SUPG 在 δ=0.05、100 次试验下达标，结果质量最多提升 30×（Section 6.3）。抽取注明论文内"75%"与 Section 5.1 的"up to 80%"两处表述不完全一致。
- **前提假设**：oracle 视为真值（无噪声模型）；**有效性不要求代理校准或相关**，只依赖抽样设计与置信界；置信界是渐近正态近似（Lemma 1），作者报告 s>100 时经验成立，没有有限样本证明（Section 8）；效率依赖代理近似校准且单调。
- **无噪声情形是否适用**：适用（oracle 确定）。
- **只评估 m 个动作时的保证**：给的是**集合召回**的概率保证（以 ≥1−δ 的概率召回 ≥γ），不是 max 数值的界。[推断] 转写到我们：把"目标"定为 D_w(a) 超过某阈值的动作，可在跨窗总体上保证"有益动作召回 ≥γ"；但每窗只有一个 argmax，对逐窗 max 无法给出同类保证。
- **对应估计量与设计影响**：路线 B 的一个具体形态；也提供了"朴素 screen-then-verify 无保证且经常失败"的数字，支持在登记里要求随机精确子集而不是只验证代理的 top-m。
- **相关度**：A。
- **原文引用**："existing approaches can catastrophically fail in satisfying these recall and precision targets"（摘要，片段）

### S2-18
- **作者**：Ziliang Lai, Chenxia Han, Chris Liu, Pengfei Zhang, Eric Lo, Ben Kao
- **题目**：Top-K Deep Video Analytics: A Probabilistic Approach
- **出处**：arXiv 2020（v3，2021-03-29；[记忆] SIGMOD 2021，本次未核实会议）。系统名 Everest。
- **URL**：https://arxiv.org/abs/2003.00773 ；正文 https://ar5iv.labs.arxiv.org/html/2003.00773
- **核实状态**：[核实] 摘要＋正文（ar5iv 前 100,000 字符：Section 3、4）。
- **估计对象**：按精确 oracle 分数的 Top-K 集合，带概率保证 Pr(R̂ = R) ≥ thres。
- **方法**：代理（CMDN）给每个候选一个分数**分布**；反复挑选候选交给 oracle 精确打分（"clean"），在 possible-worlds 语义下重算当前 Top-K 为真 Top-K 的概率，达到阈值即停；返回的每个元素都经 oracle 确认。
- **代价**：只有 0.16%–0.76% 的帧被 oracle 评估（Section 4.2，Table 8b）；相对逐帧扫描快 16.3×–18.3×（Section 4.1，Figure 5），摘要给 14.3×–20.6×。
- **相对精确真值的精度证据**：默认查询上精确率 >90%，分数误差 <0.1（Section 4.1）；rank distance 只有定性描述，具体数字未找到。
- **前提假设**：概率保证由代理输出的分布在 x-tuple 独立假设下算出，**其可信度取决于代理分布是否校准**；论文没有做校准分析，只以 holdout NLL 选模型并报告经验精确率。
- **无噪声情形是否适用**：适用（oracle 分数确定；被 clean 的候选变为确定值）。这是本流里与"无噪声精确评估＋廉价代理＋找 Top-K"结构最接近的工作，K=1 即 max。
- **只评估 m 个动作时的保证**：停时自适应；保证是"模型内"的概率，不是无分布假设的保证。[推断] 代理过度自信时会过早停止，漏掉真 max，偏差方向仍是低估 H_w。
- **对应估计量与设计影响**：H_w、L_d。给出一个可登记的估计器形态：选择器输出预测分布 → 逐个精确验证 → 以模型内置信度停止；并以穷举真值报告"声称置信度 vs 实际命中率"的校准曲线。按协议 §5.1，这样得到的量不能叫 exact oracle。
- **相关度**：A。
- **原文引用**："Everest ranks and identifies the most interesting frames/moments from videos with probabilistic guarantees."（摘要）

---

### 附：背景条目（只做了书目或摘要级核实，不计入卡片数）

- **S2-B1** Jean-Yves Audibert, Sébastien Bubeck, Rémi Munos. *Best Arm Identification in Multi-Armed Bandits*. COLT 2010, pp. 41–53. https://mlanthology.org/colt/2010/audibert2010colt-best 。[核实] 书目与摘要（mlanthology 页面）；HAL 页面被反爬拦截未读到。提出 UCB-E 与 Successive Rejects；摘要称识别最优臂约需 Σ 1/Δ_i² 次采样（差 log K 因子）。随机设定，C。作者数存在来源差异，见 S2_unverified。
- **S2-B2** Shivaram Kalyanakrishnan, Ambuj Tewari, Peter Auer, Peter Stone. *PAC Subset Selection in Stochastic Multi-armed Bandits*. ICML 2012, pp. 655–662. https://www.cs.utexas.edu/~pstone/Papers/bib2html/b2hd-ICML12-shivaram.html 。[核实] 书目与摘要（作者主页条目）。LUCB，top-m 的 PAC 识别。随机设定，C。
- **S2-B3** Kevin Jamieson, Matthew Malloy, Robert Nowak, Sébastien Bubeck. *lil' UCB : An Optimal Exploration Algorithm for Multi-Armed Bandits*. arXiv:1312.7308（[记忆] COLT 2014）。https://arxiv.org/abs/1312.7308 。[核实] 摘要。固定置信度，样本数在迭代对数律下界的常数倍内。随机设定，C。
- **S2-B4** Emilie Kaufmann, Olivier Cappé, Aurélien Garivier. *On the Complexity of Best Arm Identification in Multi-Armed Bandit Models*. JMLR 17 (2016) 1–42. https://arxiv.org/abs/1407.4443 。[核实] 摘要。top-m 固定置信度下界；固定预算可能比固定置信度更容易。随机设定，C。
- **S2-B5** Sébastien Bubeck, Rémi Munos, Gilles Stoltz. *Pure Exploration for Multi-Armed Bandit Problems*. arXiv:0802.2655。https://arxiv.org/abs/0802.2655 。[核实] 摘要。定义 simple regret，并给出与累积遗憾的此消彼长下界。C。
- **S2-B6** Oded Maron, Andrew W. Moore. *Hoeffding Races: Accelerating Model Selection Search for Classification and Function Approximation*. NIPS 6 (1993)。https://proceedings.neurips.cc/paper/1993/hash/02a32ad2669e6fe298e607fe7cc0e1a0-Abstract.html 。[核实] 摘要。racing 的源头：用 Hoeffding 界在留一交叉验证的逐点误差上提前淘汰模型。[推断] racing 的"样本"是数据点；对应到我们是"跨窗比较固定规则"，不是单窗内找 max。C。
- **S2-B7** Colin White, Arber Zela, Binxin Ru, Yang Liu, Frank Hutter. *How Powerful are Performance Predictors in Neural Architecture Search?* NeurIPS 2021. https://arxiv.org/abs/2104.01177 。[核实] 摘要。比较 31 种性能预测器的相关与排序指标；摘要无具体数字。可作"代理排序质量如何评测"的方法参照，C。

### 本流未覆盖或未找到的内容

- "无结构的有限集合上找精确最大值必须评估全部元素"这一下界：本次没有找到把它作为定理单独陈述的可核实来源（一次搜索返回 10 条，均不直接陈述）。最接近的可核实论述是 S2-01（不知收敛速度则无法验证最优）与 S2-08（Proposition 3/5）。对抗者论证本身是 [推断]：未评估的动作可取任意值，故 m<M 时不存在非平凡上界。Wolpert & Macready 的 NFL 定理只有 [记忆]，见 S2_unverified。
- 线性/低秩结构下的**无噪声**搜索（例如把 D_w(o,i) 视为 K×(N_w−K) 的低秩矩阵，用少量条目恢复并找最大条目）：本次没有检索到并打开对应文献，属于缺口。[推断] 若 D_w(o,i) ≈ a(o)+b(i)（可加），K+(N_w−K)−1 个条目即可确定全部并得到 max；Top-1 模态切换会破坏可加性。这一条建议交给 S3（交互/稀疏恢复）或 S7 滚雪球处理。
- max-k-armed bandit 的原始论文（Cicirello & Smith 2005；Streeter & Smith 2006）未打开，只通过 S2-09 的转述了解。
- 经典分支定界综述（Land & Doig 1960；Lawler & Wood 1966）未打开。


---

## S3 文献卡片：基于移除的归因与交互

检索日期：2026-11-10。检索流：S3。共 21 张卡片。
标注约定：[核实] = 本次亲自打开过页面（写明看的是摘要/正文/附录）；[记忆] = 未核实；[推断] = 本子代理的推理，不是论文结论。
读取方式说明：全文均通过 WebFetch 读取（由小模型转述页面文本），**图中的数值读不到**；arXiv HTML / ar5iv 页面单次只读到前 100000 字符，各卡片注明了没读到的部分。主代理复核数字时请以原 PDF 的表格为准。

---

### 0. 本流通用的设定匹配判断（各卡片"对应估计量"一栏引用本节）[推断]

以下全部是本子代理的推理，不来自任何一篇文献。

**G1 掩码空间不匹配。** 本流几乎所有方法都把模型看作集合函数 v: 2^n → R，并在 {0,1}^n 上（均匀或按 Shapley 核）随机抽掩码。我们的输入若编码成 N_w 个"是否在输入中"的指示量，合法状态要满足"恰好 K 个为 1"（swap）或"K−1 个为 1"（删除），是超立方体上的一个切片。Bernoulli(0.5) 掩码平均含 N_w/2 个 agent：多于 K 的状态模型无法表示，少于 K 的状态是多重删除，不在动作集内。所以这些估计器的抽样分布、核权重和样本复杂度定理不能原样搬用；要用就得改成"在 K×(N_w−K) 的 swap 表上抽样"或"在固定大小切片上抽样"，改完以后原论文的保证不再覆盖。

**G2 槽位顺序。** swap 语义是"删除 o、压缩、把 i 放到最后一个被占用的槽位"。集合函数假设输出只依赖集合成员、不依赖顺序。若预测器对槽位顺序不严格不变，同一个集合对应多个输入，需要先固定规范顺序（协议已固定），并且"i 的主效应"里混入了"位于末位"的效应。

**G3 加性代理在单 swap 表上的含义。** 把 D_w(o,i) 写成 a_o + b_i + δ_{o,i}。加性（一阶）代理只估计 a_o、b_i，参数 N_w−1 个，而表有 K(N_w−K) 格（K=14、N_w=40 时为 39 对 364）。a_o 对应删除分量，b_i + δ_{o,i} 对应条件补入增量 F；δ_{o,i} 即 F 对 o 的依赖。代理的 argmax 是 (argmax a_o, argmax b_i)，它与精确 argmax 的差由 δ 决定。注意"只补入 i、不删除"的状态有 K+1 个对象，模型无法表示，所以 b_i 不能单独测量，只能从 swap 表的抽样格子里用二因素加性拟合识别（至少要 N_w−1 个格子）。

**G4 max 的偏差方向。** "代理选 top-m，再精确验证"得到的 max 是真实 max 的下界（只在已评估的动作里取最大），因此 H_w 的估计只会偏低或相等，L_d（最坏可达损失）同理只会偏乐观。按协议 §5.1，这样得到的量不得称为 "exact full-outside swap oracle"。本流没有一篇文献给出"代理 top-m 命中精确 argmax"的概率保证。

**G5 噪声。** 我们单窗内的评估是确定性的。本流的样本复杂度结论里的随机性大多来自"抽哪些子集"，这部分对确定性函数依然成立；针对"效用本身有噪声"的结论（Data Banzhaf 的 safety margin、Beta Shapley 的信噪比论证、TMC 的截断容差）在我们这里不提供额外好处。

**G6 主损失不光滑。** J 是 Top-1 ADE，Top-1 模态切换时 D_w 会跳变。本流方法报告的 R²、LDS、MSE 都是在随机掩码上的平均拟合度量，不是对极值位置的度量；平均拟合好不保证 argmax 命中。

**G7 多 swap（r=2）与交互指数。** 对两个不相交的 swap a1=(o1,i1)、a2=(o2,i2)，"联合收益 − 单 swap 收益之和" = D(a1,a2) − D(a1) − D(a2)，这正是以 S0 为参照点的二阶离散混合差分（S3-18、S3-19、S3-21 的定义）。要得到某一对的精确差，必须做那一次联合前向；交互指数的估计器能做的是用抽样加稀疏/低阶假设去预测未评估的对。Shapley 类交互指数是在随机上下文上平均的混合差分，与"以 S0 为参照点"的差不是同一个量；Archipelago 的 ArchDetect（只在目标点和基线点两个上下文求差分）和 Shapley-Taylor 的低阶项（在空集处求差分）更接近我们需要的"固定参照点"版本。

---

### S3-01 ContextCite
- 作者：Benjamin Cohen-Wang, Harshay Shah, Kristian Georgiev, Aleksander Mądry
- 题目：ContextCite: Attributing Model Generation to Context
- 会议与年份：NeurIPS 2024（Advances in Neural Information Processing Systems 37，Main Conference Track）
- URL：https://arxiv.org/abs/2409.00729 ；https://proceedings.neurips.cc/paper_files/paper/2024/hash/adbea136219b64db96a9941e4249a857-Abstract-Conference.html
- 核实状态：[核实] arXiv abs 页（摘要）；arXiv HTML v2 正文与附录（经 WebFetch 分两段读完）；NeurIPS proceedings 摘要页（会议与年份）。**初版标 [记忆] 的"发表会议"一项现已核实为 NeurIPS 2024。**
- 估计对象：归因（每个上下文来源的线性权重）；评测里间接涉及"移除 top-k 来源后的最大下降"。
- 方法：在 {0,1}^d 上均匀抽取消融掩码，被排除的来源直接从上下文中删掉；对 logit 变换后的回答概率拟合 Lasso 稀疏线性代理，权重即归因分数。
- 代价：32 次消融为默认（另测 64、128、256）；论文称归因成本约为一次生成的 32 倍（附录 B.3/C.3）。图 2 的例子是 98 个句子级来源配 32 次消融。
- 相对精确真值的精度证据：评测指标是 top-k log-probability drop（k∈{1,3,5}，式 1）和 LDS（预测值与随机消融实际值的 Spearman 相关，式 2），结果在图 4、图 12–15，**页面文本中没有数值，未找到可引用的数字**。文本中唯一成表的数字是提示注入检测的 top-1/top-3 命中率（表 8：90%/100%、85%/85%、98.8%/100%）。**没有与穷举最优子集的对比**；论文把 leave-one-out 称作 k=1 时 top-k drop 的 oracle，但认为代价过高，未见把它作为对照跑出来的数字。"真值"是模型在随机消融上的实际输出，不是穷举。
- 前提假设：稀疏（少数来源起作用）、近似加性（图 2 说明两来源的联合效应接近各自效应之和）；评估无噪声（确定性的概率计算）。词级归因时 LDS 明显变低，作者归因于依赖不够稀疏（附录 B.5.1）。
- 对应到我们哪个估计量：H_w（"稀疏线性代理 → 取 top-m → 精确验证"这条路的最近模板）、训练标签（代理权重作为廉价标签）。不匹配处见 G1、G2、G3：它的掩码是任意子集删除，我们是固定 K 槽位的 swap。它**没有**提供"代理 argmax 对精确 argmax"的命中率，所以不能引用它来支持"代理找得到最优 swap"。会改变的设计点：若走路线 A，可把"在 swap 表上抽 m 格拟合二因素加性模型"登记为一个廉价估计器，用我们自己的穷举真值去评测它，这一对比在 ContextCite 中未见。
- 相关度：A
- 原文引用："we find that linear surrogate models are often quite faithful"

### S3-02 Datamodels
- 作者：Andrew Ilyas, Sung Min Park, Logan Engstrom, Guillaume Leclerc, Aleksander Madry
- 题目：Datamodels: Predicting Predictions from Training Data（arXiv v1 题目）；PMLR 页面题目为 Datamodels: Understanding Predictions with Data and Data with Predictions（题目不一致，见 S3_unverified.md）
- 会议与年份：ICML 2022，PMLR 162:9525–9587
- URL：https://arxiv.org/abs/2202.00622 ；https://proceedings.mlr.press/v162/ilyas22a.html
- 核实状态：[核实] arXiv abs 页（摘要）；PMLR 页（书目）；ar5iv 全文前 100000 字符（正文第 1–4 节；附录大部分未读）。
- 估计对象：归因（每个训练样本的线性权重）；并用它定位"使预测翻转的最小移除集"（一种极值搜索）。
- 方法：对训练集随机取 α 比例子集，重训模型，记录目标样本的 margin；对"子集指示向量 → margin"做 Lasso 线性回归。
- 代价：表 1：CIFAR-10 上 α=0.1/0.2/0.5/0.75 分别训练 1,500,000 / 750,000 / 300,000 / 600,000 个模型；FMoW 上 α=0.2/0.5/0.75 为 375,000 / 150,000 / 300,000。
- 相对精确真值的精度证据：图 8：对按启发式选出的移除集（六种大小 k=10…1280、五种选法），代理预测的效应与重训得到的实际效应 Spearman ρ = 0.98（CIFAR-10）、0.94（FMoW），Pearson r = 0.96、0.90。§4.1.1：约一半 CIFAR-10 测试图像的估计 data support ≤ 250 个训练点；最好的基线要移除 600 个以上才能让 20% 测试样本翻转。**没有与穷举最优子集对比**：算法 1 的穷举版本被论文称为不可行，找到的子集只是上界（"估计的 support"）。**"真值"本身是近似**：每个子集用 T=100 个模型取平均（图 5 说明），反事实真值也是重训若干次的平均。
- 前提假设：近似加性；效用有训练噪声，需多次重训平均；稀疏正则。
- 对应到我们哪个估计量：H_w / L_d（"线性代理取 top-k → 实际验证"的先例，得到的是单侧界，方向见 G4）；训练标签。不匹配：它的掩码是固定比例 α 的子集（大小固定，这一点比 Bernoulli 掩码更接近我们的固定 K 切片，见 G1），但动作是多点删除，不是 swap。它的 ρ=0.98 衡量的是"对给定集合的效应预测"，不是"是否找到最优集合"。
- 相关度：A
- 原文引用：未摘录（转述页未给出可逐字核对的短句）。

### S3-03 SPEX
- 作者：Justin Singh Kang, Landon Butler, Abhineet Agarwal, Yigit Efe Erginbas, Ramtin Pedarsani, Bin Yu, Kannan Ramchandran（PMLR 页顺序；arXiv 页把 Ramchandran 放在 Bin Yu 之前）
- 题目：SPEX: Scaling Feature Interaction Explanations for LLMs
- 会议与年份：ICML 2025，PMLR 267:28878–28903
- URL：https://arxiv.org/abs/2502.13870 ；https://proceedings.mlr.press/v267/kang25a.html
- 核实状态：[核实] arXiv abs 页（摘要）；arXiv HTML v1 正文与附录（分两段读；第二段转述很粗，表 2、表 3 的数值未读到）；PMLR 页（书目）。
- 估计对象：交互（稀疏 Fourier 系数，可换算成 Möbius、Banzhaf、Shapley、Faith 类指数）；另有"求使输出变化最大的移除集合"的实验。
- 方法：把 f 在二值掩码上展开为 Fourier（奇偶）基，假设系数稀疏；用随机线性码加 BCH 码设计掩码，用稀疏 Fourier 变换加信道译码恢复重要交互。被掩特征替换成 [MASK]/[UNK]。
- 代价：约 C·2^b·t·log(n) 次推理，C=3、t=5、b=8（§5.1、§6）；上界 C(p+1)2^b（附录 A.3 式 12）。按此上界，n=64 时为 27,648、n=1000 时为 39,168（这两个数是转述模型按论文公式代入算的，不是论文表中的数，标【估计】）。ProxySPEX 一文称 SPEX 在 n=100、5 阶交互时约需 2×10^4 次推理。
- 相对精确真值的精度证据：faithfulness 定义为 R² = 1 − ‖f̂−f‖²/‖f−f̄‖²（式 7），在每个样本的 10,000 个随机测试掩码上平均（§6.1）。摘要称在大输入上比边际归因方法最多高约 20%。具体 R² 数值在图 4 和附录表 3，**文本中未读到数值**。移除实验（§6.3，式 8、图 6）：Rem(r) = |f(1) − f(m*)|/|f(1)|，m* 是在代理 f̂ 上使 |f̂(1) − f̂(m)| 最大的、恰好移除 r 个特征的掩码；结论是 n∈[32,63] 时与二阶方法相当，在 DROP 和 HotpotQA 上最好，**无数值，且没有与穷举最优移除集对比**。"真值"是留出的随机掩码上的模型输出，不是 2^n 穷举；小 n 的基线交互指数是否精确计算，页面只说"n 足够小时计算"。
- 前提假设：二值掩码；Fourier 稀疏且低阶；评估确定性。
- 对应到我们哪个估计量：多 swap（r=2、3）下的 H_w 搜索与"联合收益 vs 单项之和"（G7）；单 swap 用不上（单 swap 表只有 K(N_w−K) 格，远小于 SPEX 的 10^4 量级预算）。不匹配见 G1：它的码设计依赖 F_2^n 上的线性结构，固定 K 的切片不是线性子空间，不能直接套用。它的 Rem(r) 实验在形式上最接近我们的问题（固定移除个数 r，对代理求 argmax，再在真模型上读数），但读出的是"代理选中的集合的真实效应"，没有精确最优作分母。
- 相关度：A
- 原文引用：未摘录。

### S3-04 ProxySPEX
- 作者：Landon Butler, Abhineet Agarwal, Justin Singh Kang, Yigit Efe Erginbas, Bin Yu, Kannan Ramchandran
- 题目：ProxySPEX: Inference-Efficient Interpretability via Sparse Feature Interactions in LLMs
- 会议与年份：NeurIPS 2025（Spotlight Poster）
- URL：https://arxiv.org/abs/2505.17495 ；https://neurips.cc/virtual/2025/poster/118659
- 核实状态：[核实] arXiv abs 页（摘要，v2，2025-10-23）；arXiv HTML 正文与附录 A–C 前 100000 字符；NeurIPS 2025 虚拟会议页（会议、展示类型）。
- 估计对象：交互（稀疏 Fourier 系数）；并有"找出移除后使输出变化最大的 r 个特征"的实验。
- 方法：均匀抽取掩码，用梯度提升树（GBT）拟合掩码输入上的模型输出，再从树里提取 Fourier 系数并截断到 top-k（约 200 个系数即可，图 5）。依据是"层级性"：重要的高阶交互通常伴随其低阶子集（图 3，top-k 系数的 Direct Subset Rate 高于 80%）。
- 代价：训练掩码数 α·n·log2(n)，faithfulness 实验 α∈{2,4,6,8}（§4.1），特征识别实验用 8·n·log2(n)（§4.2）。摘要称在相同 faithfulness 下比 SPEX 少 10 倍推理。
- 相对精确真值的精度证据：R²（式 2）在每个样本 1,000 个留出测试掩码上平均；相对 LASSO 平均高约 15%–25%（§1），摘要写 20%；各数据集的 R² 数值只在图 6，**文本未读到**。特征识别（§4.2，式 4，图 7）：S* 是使 |f̂([n]) − f̂(S)| 最大的、大小为 n−r 的子集；对 ProxySPEX/SPEX，把稀疏 Fourier 形式转成 Möbius 形式后解**整数线性规划**（附录 A.3，乘积项线性化）；LASSO 按系数大小选。结论为"比 LASSO 找到影响更大的特征"，**无数值，也没有穷举最优作对照**。**Shapley 近似实验的"真值"是用 10,000 个掩码跑的 KernelSHAP，本身是近似**（§4.3、图 8）；在该实验里 α 变大后 KernelSHAP 反超 ProxySPEX。
- 前提假设：二值掩码；稀疏加层级；确定性评估。
- 对应到我们哪个估计量：多 swap 的 H_w 搜索（"拟合带交互的代理 → 在代理上精确求约束 argmax（ILP）→ 真模型验证"是本流里最完整的流程模板）；训练标签。不匹配见 G1（均匀掩码）。可借鉴的一点：GBT 不要求掩码来自特定码，可以改在"合法 swap 组合"上抽样拟合，这一改动原论文没有做，效果未知 [推断]。偏差方向见 G4。
- 相关度：A
- 原文引用：未摘录。

### S3-05 Most Influential Subset Selection
- 作者：Yuzheng Hu, Pingbang Hu, Han Zhao, Jiaqi W. Ma
- 题目：Most Influential Subset Selection: Challenges, Promises, and Beyond
- 会议与年份：NeurIPS 2024（据 arXiv comments 字段）
- URL：https://arxiv.org/abs/2409.18153
- 核实状态：[核实] arXiv abs 页（摘要与 comments）；arXiv HTML v2 正文前 100000 字符（§1–§6；附录 C 的合成实验与多种子结果未读到）。出版方页面未打开。
- 估计对象：最大值（大小不超过 k 的训练子集中，移除后对目标量影响最大的那个）。
- 方法：分析"按个体影响分数排序取 top-k"这类加性贪心启发式（ZAMinfluence、用精确个体效应的 LAGS）为何失败，并提出自适应贪心（每移除一个点就重拟合、重打分）。
- 代价：一次性贪心只需一轮打分；自适应贪心需 k 轮重拟合。穷举为组合数级（§2.1）。
- 相对精确真值的精度证据：以定理形式给出失败的存在性：定理 3.1（线性回归里影响函数低估高杠杆点，1MISS 失败）；定理 3.5（"放大"效应下，即使个体效应精确，LAGS 也在 cMISS 上失败）；定理 3.6（"抵消"效应下 2MISS 失败）；定理 4.2（特定抵消条件下自适应贪心解出 2MISS）。实验（图 4）用"平均实际效应"和"胜率"比较一次性贪心与自适应贪心，**正文可见部分没有数值，也未见与穷举最优的对比**。MNIST 上的"实际效应"用模型集成近似，属近似真值。
- 前提假设：定理在线性回归下成立；失败原因是非加性（交叉杠杆项），与噪声无关。
- 对应到我们哪个估计量：H_w、L_d，尤其是多 swap（r≥2）。它直接说明：个体效应即便精确，"单项之和最大"也不等于"联合最大"，所以 r=2 时用"两个最佳单 swap 相加"当联合最优没有保证；自适应贪心（先做最佳单 swap，再在新输入上重扫一遍单 swap）是一个代价为 r·K(N_w−K) 量级的替代，得到的仍是下界（G4）。§6 还质疑 LDS 这类加性度量：LDS 高不代表能找到最有影响的子集，这与 G6 一致。不匹配：对象是训练点移除而不是输入 swap，定理不能直接搬用，只能当作反例性质的依据。
- 相关度：A
- 原文引用：未摘录。

### S3-06 Rethinking Data Shapley for Data Selection
- 作者：Jiachen T. Wang, Tianji Yang, James Zou, Yongchan Kwon, Ruoxi Jia
- 题目：Rethinking Data Shapley for Data Selection Tasks: Misleads and Merits
- 会议与年份：ICML 2024（据 arXiv comments 字段）
- URL：https://arxiv.org/abs/2405.03875
- 核实状态：[核实] 仅 arXiv abs 页（摘要）。正文未打开，定理的具体条件为 [记忆] 以外的未知项。
- 估计对象：排序与子集选择（用 Shapley 值选数据是否最优）。
- 方法：用假设检验框架论证：对效用函数不加限制时，按 Data Shapley 选数据可以不比随机好；并给出一类效用（单调变换后的模函数，即加性函数的单调变换）使 Data Shapley 选择最优。
- 代价：未找到（未读正文）。
- 相对精确真值的精度证据：未找到（未读正文）。
- 前提假设：见上；"加性效用的单调变换"是能保证最优的充分条件类。
- 对应到我们哪个估计量：H_w（用归因分数取 argmax 的合理性边界）。对我们的含义 [推断]：只有当 D_w 在动作上近似"加性的单调变换"时，归因排序取顶才有依据；Top-1 模态切换（G6）正是破坏这一结构的来源。
- 相关度：B
- 原文引用：未摘录。

### S3-07 KernelSHAP
- 作者：Scott Lundberg, Su-In Lee
- 题目：A Unified Approach to Interpreting Model Predictions
- 会议与年份：NIPS 2017（据 arXiv comments 字段 "To appear in NIPS 2017"）
- URL：https://arxiv.org/abs/1705.07874
- 核实状态：[核实] arXiv abs 页（摘要与 comments）；ar5iv 全文（§2、§4.1、§5.1）。出版方页面未打开。
- 估计对象：归因（Shapley 值）。
- 方法：在二值简化输入 z' 上，用 Shapley 核加权的线性回归恢复 Shapley 值；|z'|=0 与 |z'|=M 两点权重无穷大，用消元处理。
- 代价：精确回归为 O(2^M + M^3)；抽样版的评估次数由用户定。图 3 以模型评估次数为横轴比较 Kernel SHAP、Shapley sampling 和 LIME。
- 相对精确真值的精度证据：图 3 的两个设置是 10 特征决策树和"100 个特征中只用 3 个"的决策树；**论文没有说明参照的 Shapley 值是怎么算的**（10 特征时精确可行，但未确认）。文本无数值。
- 前提假设：加性特征归因模型（定义 1）；缺失特征用条件期望处理，实际按特征独立近似。
- 对应到我们哪个估计量：背景。Shapley 值是随机上下文上的平均边际贡献，不是任何一个动作的收益，不能直接读出 max/min。不匹配见 G1、G3。
- 相关度：C
- 原文引用："more accurate estimates with fewer evaluations of the original model"

### S3-08 Improving KernelSHAP
- 作者：Ian Covert, Su-In Lee
- 题目：Improving KernelSHAP: Practical Shapley Value Estimation via Linear Regression
- 会议与年份：AISTATS 2021（据 arXiv comments 字段 "AISTATS 2021 Camera Ready"）
- URL：https://arxiv.org/abs/2012.01536
- 核实状态：[核实] arXiv abs 页；ar5iv 全文（§3–§6、附录 E、F）。出版方页面未打开。
- 估计对象：归因（Shapley 值）及其不确定性。
- 方法：分析原版 KernelSHAP 与一个无偏变体；给出收敛检测（最大标准差 ≤ t ×（最大与最小估计值之差），示例 t=0.01）和所需样本数预测；配对抽样（每个子集配其补集）降方差。
- 代价：表 1 只给相对样本数（以"原版 + 配对"为 1.00）：Census 上无偏 380.63、无偏+配对 128.60、原版 12.74；German 上 17437.44、422.17、13.74。绝对样本数未报告。
- 相对精确真值的精度证据：附录 F 表 2（n=256 个样本、100 个例子）的偏差/方差：Census 原版 0.0000/0.0007，无偏 0.0002/0.0208；German 原版 0.0000/0.0002，无偏 0.0026/0.2561。**"真值"是近似**：脚注 3 说明真 SHAP 值是"用足够多样本保证收敛"得到的，精确计算被称为实际不可行。
- 前提假设：估计误差以 O(1/n) 方差为主（经验支持，未证明）；随机性来自子集抽样，函数本身可确定。
- 对应到我们哪个估计量：方法学借鉴，用于 R_swap 之类"随机动作上的均值"的抽样估计：配对/对偶抽样与在线方差估计可以给出带区间的均值估计 [推断]。对 max/min 无直接作用。它也是"真值即跑到收敛的估计器"的典型，主报告引用这类论文的精度时要写明。
- 相关度：B
- 原文引用："true SHAP values use a sufficient number of samples to ensure convergence"

### S3-09 Leverage SHAP
- 作者：Christopher Musco, R. Teal Witter
- 题目：Provably Accurate Shapley Value Estimation via Leverage Score Sampling
- 会议与年份：ICLR 2025（据 arXiv comments 字段 "Accepted to ICLR 2025"）
- URL：https://arxiv.org/abs/2410.01917
- 核实状态：[核实] arXiv abs 页（摘要与 comments；当前为 v3，页面显示日期 2026-10-08）；arXiv HTML v3 正文前 100000 字符（§1、§3–§5、表 1；附录 D、E 未读到）。OpenReview 页面未打开。
- 估计对象：归因（Shapley 值）。
- 方法：对 KernelSHAP 的回归问题按杠杆分数抽样（等价于先均匀选子集大小、再均匀选该大小的子集），配对抽样，不放回。
- 代价：定理 1.1：期望 m = O(n log(n/δ) + n/(εδ)) 次模型评估，摘要概括为 O(n log n)。实验取 m = 5n 到 160n。
- 相对精确真值的精度证据：表 1（m=10n，相对平方 ℓ2 误差的均值）：California 上 Kernel SHAP 0.03、Optimized Kernel SHAP 0.00301、Leverage SHAP 0.000249；Adult 上 0.0596、0.0104、0.00416；Communities 上 0.118、0.0231、0.0139。摘要称相对 Optimized Kernel SHAP 误差约减半。**真值是精确的**：XGBoost（100 棵树、深度 4）上用 TreeSHAP 求精确值；小 n 数据集的真值算法页面未说明。保证的形式是回归目标值的 (1+ε) 近似（式 5），换成 Shapley 值的 ℓ2 误差要乘 γ（推论 4.1）；附录 C 指出乘性误差估计是 NP 难的。
- 前提假设：二值掩码上的集合函数；无光滑性或加性假设；随机性来自抽样。
- 对应到我们哪个估计量：方法学借鉴。"按子集大小分层抽样"的思路在我们这里对应"按 o 和按 i 分层抽 swap 表的格子"[推断]。误差保证是 ℓ2 平均意义，不是对 argmax 的保证（G6）。不匹配见 G1。
- 相关度：B
- 原文引用："provides provably accurate Shapley value estimates with just"（摘要，后接 O(n log n) 次评估）

### S3-10 Sampling Permutations for Shapley Value Estimation
- 作者：Rory Mitchell, Joshua Cooper, Eibe Frank, Geoffrey Holmes
- 题目：Sampling Permutations for Shapley Value Estimation
- 会议与年份：JMLR 23(43):1–46, 2022
- URL：https://arxiv.org/abs/2104.12199 ；https://www.jmlr.org/papers/v23/21-0439.html
- 核实状态：[核实] arXiv abs 页；ar5iv 全文前 100000 字符（§2–§5、表 2、4、5）；JMLR 页（书目）。
- 估计对象：归因（Shapley 值），置换抽样估计器。
- 方法：基线是均匀抽置换的 Monte Carlo 及对偶（置换配其逆序）抽样；提出核 herding、序贯贝叶斯求积、正交球面码、球面 Sobol 四种置换抽样方案。
- 代价：每个置换 d+1 次模型评估（前缀值复用）。图像实验：100 个置换 × 256 个特征 ≈ 25,700 次评估（表 5）。
- 相对精确真值的精度证据：RMSE/MSE 曲线在图中，**文本无 RMSE 数值**。表 4 给的是差异度（discrepancy）不是 RMSE，例如 d=10、n=100 时 Herding 0.059、MC-antithetic 0.084、Orthogonal 0.070、Sobol 0.069。**真值**：GBDT 实验用 TreeSHAP 精确值（特征数 8–107）；MLP 与 ResNet50 实验**没有精确值**，参照是 25 次试验估计的逐元素均值。
- 前提假设：无加性假设；确定性函数，随机性来自置换。
- 对应到我们哪个估计量：背景。置换抽样里"逐步加入特征"的路径会经过任意大小的子集，与固定 K 槽位不匹配（G1）。
- 相关度：C
- 原文引用："providing a factor of two improvement over the naive approach"

### S3-11 Data Shapley
- 作者：Amirata Ghorbani, James Zou
- 题目：Data Shapley: Equitable Valuation of Data for Machine Learning
- 会议与年份：ICML 2019，PMLR 97:2242–2251
- URL：https://arxiv.org/abs/1904.02868 ；https://proceedings.mlr.press/v97/ghorbani19c.html
- 核实状态：[核实] arXiv abs 页；ar5iv 全文（§3、附录 A–E）；PMLR 页（书目）。
- 估计对象：归因（训练点的 Shapley 值），并用于点移除/添加排序。
- 方法：TMC-Shapley：抽置换并逐点计算边际贡献，当当前性能与全集性能之差小于容差时截断；G-Shapley：每个置换只做一遍梯度更新来近似。
- 代价：论文未给出置换数、容差值或总训练次数（只说"直到经验收敛"）。
- 相对精确真值的精度证据：只在很小的合成集（4–14 个点，逻辑回归）上算了精确 Shapley 值，与 TMC 的 Pearson 相关为 98.4%–99.5%（补充图 4）。25% 截断时与不截断值的秩相关约 0.8（补充图 5）。真实数据上无精确真值；G-Shapley 与 TMC 的相关在 0.57–0.97 之间（附录 E），这是两个近似之间的比较。
- 前提假设：效用有测试集噪声，用 bootstrap 方差定截断容差；无加性假设。
- 对应到我们哪个估计量：背景与方法借鉴。"截断"思想 [推断]：若某些 swap 的收益能被便宜地判定为接近 0（例如 i 距 ego 很远），可跳过，但这会把穷举变成非穷举，名称受协议 §5.1 约束。不匹配见 G1、G5。
- 相关度：B
- 原文引用："manages to capture the ordering perfectly"（转述页给出的片段，未逐字对照 PDF）

### S3-12 Beta Shapley
- 作者：Yongchan Kwon, James Zou
- 题目：Beta Shapley: a Unified and Noise-reduced Data Valuation Framework for Machine Learning
- 会议与年份：AISTATS 2022，PMLR 151:8780–8802
- URL：https://arxiv.org/abs/2110.14049 ；https://proceedings.mlr.press/v151/kwon22a.html
- 核实状态：[核实] arXiv abs 页；ar5iv 全文前 100000 字符（§3–§5、表 1、2、附录 A）；PMLR 页（书目）。
- 估计对象：归因（半值，按子集基数加权的边际贡献）。
- 方法：放弃效率公理，用 Beta(α,β) 分布对不同基数的边际贡献加权；α≥β=1 时强调小基数。
- 代价：Monte Carlo 抽样到 Gelman-Rubin 统计量 < 1.0005（10 条链）；未报告固定样本数。
- 相对精确真值的精度证据：**没有与精确值比较**；评测全是下游任务：错标检测 F1 的 15 个数据集平均（表 1）Beta(16,1) 0.458、Data Shapley 0.411、LOO-Last 0.178；子抽样准确率平均（表 2）Beta(16,1) 0.757、Data Shapley 0.749、随机 0.722。定理 1：大基数处边际贡献的方差约为 j²ζ1/n，信噪比随基数下降。
- 前提假设：效用有噪声；无加性假设。
- 对应到我们哪个估计量：背景。我们的评估无噪声（G5），"降噪"这一卖点不适用；但"在哪个上下文基数上求边际贡献会改变结论"这一点与我们相关：我们的参照点固定为 S0（基数 K），不是随机基数的平均。
- 相关度：C
- 原文引用：未摘录。

### S3-13 Data Banzhaf
- 作者：Jiachen T. Wang, Ruoxi Jia
- 题目：Data Banzhaf: A Robust Data Valuation Framework for Machine Learning
- 会议与年份：AISTATS 2023（Oral），PMLR 206:6388–6421
- URL：https://arxiv.org/abs/2205.15466 ；https://proceedings.mlr.press/v206/wang23e.html
- 核实状态：[核实] arXiv abs 页（v7）；ar5iv 全文前 100000 字符（§4、§5、表 1、2）；PMLR 页（书目）。
- 估计对象：归因（Banzhaf 值）与排序的稳健性。
- 方法：MSR（Maximum Sample Reuse）估计器：均匀抽 m 个子集，对每个点 i，用"含 i 的子集的平均效用 − 不含 i 的子集的平均效用"作估计，每次评估对全部 n 个点复用。
- 代价：定理 4.9：ℓ∞ 误差下 O((1/ε²)·log(n/δ)) 次效用评估，ℓ2 误差下 O((n/ε²)·log(n/δ))；简单 Monte Carlo 多一个 n 因子（定理 4.8）。下界 Ω(1/ε)（定理 4.10）。
- 相对精确真值的精度证据：精确真值只在 n=10 的合成数据上（§5.1，图 4a，无数值）。图 1（CIFAR10，20 张图）跨训练种子的平均 Spearman 相关：LOO≈0.001、Shapley≈0.038、Banzhaf≈0.856。稳健性实验的"真值"是 50 次重复效用评估的平均（§5.2），属近似。
- 前提假设：效用取值 [0,1]；噪声是任意有界扰动（最坏情形）；τ-可区分性。
- 对应到我们哪个估计量：方法借鉴（MSR 的"样本复用"）。在 swap 表上的对应物 [推断]：每评估一个 swap (o,i)，同时更新 o 的行均值和 i 的列均值，这就是 G3 里二因素加性拟合的矩估计版本，可用于估计 R_swap、行均值（接近"随机补入"下的删除侧平均）和列均值。排序稳健性的结论针对效用噪声，我们用不上（G5）。不匹配见 G1。
- 相关度：B
- 原文引用："achieves the largest safety margin among all semivalues"

### S3-14 Kernel Banzhaf
- 作者：Yurong Liu, R. Teal Witter, Flip Korn, Tarfah Alrashed, Dimitris Paparas, Christopher Musco, Juliana Freire
- 题目：Kernel Banzhaf: A Fast and Robust Estimator for Banzhaf Values
- 会议与年份：arXiv 预印本（v2，2025-02-18）；发表会议未能确认（见 S3_unverified.md）
- URL：https://arxiv.org/abs/2410.08336
- 核实状态：[核实] arXiv HTML v2 正文前 100000 字符（§3、§4、表 1）。abs 页未单独打开，书目信息取自 HTML 页眉与搜索结果。
- 估计对象：归因（Banzhaf 值）。
- 方法：把 Banzhaf 值写成一个 2^n 行最小二乘问题的精确解（设计矩阵元素 ±1/2），均匀抽行加配对抽样求解。
- 代价：定理 3.2：m = O(n log(n/δ) + n/(δε)) 次评估。实验取 m = 20n。
- 相对精确真值的精度证据：表 1（m=20n，50 次运行的中位相对平方 ℓ2 误差）：Diabetes（n=8）Kernel Banzhaf 0.0006、MC 0.0173、MSR 0.0368；Adult（n=14）0.0006、0.0116、0.0482；TUANDROMD（n=241）0.0012、0.0155、0.0553。**真值精确**：XGBoost 上用 Karczmarz et al. (2022) 的树算法；神经网络实验在可枚举 2^n 的小数据集上。推论 3.3 的误差界含 γ，论文报告可计算的数据集上 γ 的中位数约为 100。
- 前提假设：对 v 无假设；噪声实验加零均值高斯噪声。
- 对应到我们哪个估计量：方法借鉴，同 S3-13。回归式估计相对 MSR 的误差低约一个量级，提示 G3 的二因素加性模型应使用最小二乘拟合而不是简单行列均值 [推断]。不匹配见 G1。
- 相关度：B
- 原文引用：未摘录。

### S3-15 FastSHAP
- 作者：Neil Jethani, Mukund Sudarshan, Ian Covert, Su-In Lee, Rajesh Ranganath
- 题目：FastSHAP: Real-Time Shapley Value Estimation
- 会议与年份：ICLR 2022（据 arXiv comments 字段 "ICLR 2022 Camera Ready"）
- URL：https://arxiv.org/abs/2107.07436
- 核实状态：[核实] arXiv abs 页；ar5iv 全文（§3、§5、§6、表 1–3）。OpenReview 页面打开时遇到浏览器验证页，未绕过，出版方页面未核实。
- 估计对象：归因（Shapley 值），摊销。
- 方法：训练一个解释器网络，单次前向输出全部特征的 Shapley 估计；训练目标是 Shapley 核加权最小二乘损失，不需要真值标签。
- 代价：训练：表格数据每个输入抽 32–64 个子集；训练时长 693.57 分钟（CIFAR-10）、146.49 分钟（Imagenette）（表 2）。推理：一次前向；解释 1,000 张图 0.04 分钟，对比 KernelSHAP 453.69 / 1089.50 分钟。
- 相对精确真值的精度证据：表 3：到真值的距离，Census ℓ2 = 0.0229、ℓ1 = 0.0863；Bankruptcy ℓ2 = 0.0295、ℓ1 = 0.2436。**表格实验的"真值"是跑到收敛的 KernelSHAP，是近似**（§5）。图像实验无真值，用 inclusion/exclusion AUC（表 1：CIFAR-10 exclusion FastSHAP 0.42、KernelSHAP 0.64）。
- 前提假设：二值掩码；缺失特征用代理模型处理；需要足够多的训练输入来摊销。
- 对应到我们哪个估计量：训练标签与选择器。FastSHAP 的结构与我们的 G_direct 选择器同型：都是"读输入 → 一次前向输出所有动作的分数"。区别在于我们有（或将有）穷举的逐动作精确标签，FastSHAP 是在没有标签时用随机子集损失训练。它提示的设计点 [推断]：选择器的训练可以用"每窗只抽部分 swap 的精确标签"来做，见 S3-16。
- 相关度：B
- 原文引用："running KernelSHAP to convergence"

### S3-16 Stochastic Amortization
- 作者：Ian Covert, Chanwoo Kim, Su-In Lee, James Zou, Tatsunori Hashimoto
- 题目：Stochastic Amortization: A Unified Approach to Accelerate Feature and Data Attribution
- 会议与年份：NeurIPS 2024（Poster）
- URL：https://arxiv.org/abs/2401.15866 ；https://neurips.cc/virtual/2024/poster/94625
- 核实状态：[核实] arXiv abs 页；arXiv HTML v2 正文前 100000 字符（§2–§5；附录 C–H 大部分未读）；NeurIPS 2024 虚拟会议页（会议）。
- 估计对象：归因与数据估值的摊销预测（训练标签问题）。
- 方法：用**带噪但无偏**的廉价估计当标签训练摊销模型。式 4 与定理 1：标签方差只减慢收敛，不改变学到的函数；标签有偏则留下不可消除的误差下限。
- 代价：最噪的标签用 512 个 KernelSHAP 样本/点；数据估值用 50 个 TMC 样本/点。摘要称常有约一个数量级的加速。
- 相对精确真值的精度证据：ImageNette、ViT-B、196 个 patch：用 512 样本标签训练的摊销预测，误差与跑 1–4 万样本的 KernelSHAP 相当（§5）。MiniBooNE 数据估值：每点 50 样本时摊销预测与真值相关 > 0.9。CIFAR-10 分布式估值：摊销 0.81 对 Monte Carlo 0.58。**"真值"是近似**：特征归因用 100 万样本的 KernelSHAP，数据估值用 1 万样本的 TMC。
- 前提假设：标签无偏；数据点足够多（数据估值约 >1K 才划算）。
- 对应到我们哪个估计量：训练标签（G_direct、SR-error）。这是本流里对"训练标签"最直接可用的一条：若选择器回归的是每个动作的收益 D_w(a)，那么每窗只随机抽一部分动作做精确前向，得到的标签对被抽中的动作是精确的（无噪、无偏），随机缺失不引入偏差；若回归目标是聚合量（例如按 o 的行均值），则抽样均值是无偏带噪标签，定理 1 的结论适用 [推断]。**但 max 型标签（"该窗最优动作"）的抽样版本是有偏的（偏低，G4），按该文结论有偏标签会学到错误函数**，所以选择器不宜用"子集里的最优"当分类标签。会改变的设计点：把"选择器训练是否需要全表标签"单独登记，与"评估用的 H_w 是否穷举"分开。
- 相关度：B（对训练标签一项接近 A）
- 原文引用：未摘录。

### S3-17 Explaining by Removing
- 作者：Ian Covert, Scott Lundberg, Su-In Lee
- 题目：Explaining by Removing: A Unified Framework for Model Explanation
- 会议与年份：JMLR 22(209):1–90, 2021
- URL：https://arxiv.org/abs/2011.14878 ；https://jmlr.org/papers/v22/20-1316.html
- 核实状态：[核实] arXiv abs 页；ar5iv 全文前 100000 字符（§3–§7；§10 实验未读到）；JMLR 页（书目）。
- 估计对象：框架。三个维度：怎样移除特征、解释模型的哪种行为、怎样汇总。
- 方法：把 26 种方法统一为"子集函数 F(x_S) + 汇总方式"。汇总方式分两族：归因类（逐个移除、逐个加入、加性模型、Shapley、Banzhaf 等）和**子集选择类**（低值子集如 Meaningful Perturbations；高值子集如 MIR、L2X、INVASE 等）。
- 代价：§6.2：精确的子集优化一般要看全部 2^d 个子集，限定大小 k 时为 C(d,k) 个。
- 相对精确真值的精度证据：未找到（实验节未读到）。
- 前提假设：子集函数对被排除的特征不变（定义 2）；"移除"可以是置零、默认值、从分布采样或边缘化。
- 对应到我们哪个估计量：定位用。按这个框架，H_w 和 L_d 属于"子集选择类汇总"（在大小约束下对集合函数取极值），R_swap 和删除分量属于"归因类汇总"。这解释了为什么 Shapley 类估计器不直接回答 H_w。**匹配性**：框架的"移除 = 把特征换成别的值"可以覆盖"把 o 的槽位内容换成 i"，但它要求替换值不携带信息（基线或分布采样），我们的替换值 i 是一个有信息的真实对象，所以 swap 更像"对一个 K×(N_w−K) 的二因素表做干预"，不是该框架意义上的"移除"[推断]。删除动作（K−1 输入、尾部补空）则与框架的"置为默认值"一致，只多了压缩重排（G2）。
- 相关度：B
- 原文引用：未摘录。

### S3-18 Shapley-Taylor Interaction Index
- 作者：Mukund Sundararajan, Kedar Dhamdhere, Ashish Agarwal（PMLR 页顺序；arXiv 页顺序为 Dhamdhere, Agarwal, Sundararajan）
- 题目：The Shapley Taylor Interaction Index
- 会议与年份：ICML 2020，PMLR 119:9259–9268
- URL：https://arxiv.org/abs/1902.05622 ；https://proceedings.mlr.press/v119/sundararajan20a.html
- 核实状态：[核实] arXiv abs 页；ar5iv 全文（§1–§5）；PMLR 页（书目）。
- 估计对象：交互（到 k 阶）。
- 方法：低于 k 阶的项取在空集处的离散导数 δ_S F(∅)；恰为 k 阶的项取"置换中排在 S 全体成员之前的特征集合"处的离散导数对置换的期望。k=2 时成对项为 F(T∪ij) − F(T∪i) − F(T∪j) + F(T) 的平均。
- 代价：闭式要 O(2^n)；论文建议抽置换近似，**没有给出样本数或误差界**。应用里先用别的归因方法挑少量特征再对它们用闭式。
- 相对精确真值的精度证据：只有解析的玩具例子（三变量乘积项：Shapley-Taylor 的成对项各为 c/3，Shapley interaction index 各为 c/2）。**没有与精确值比较的实证，也没有抽样误差结果。**
- 前提假设：二值集合函数；缺失用基线替换（零嵌入、训练均值）。
- 对应到我们哪个估计量：多 swap 的"联合收益 − 单项之和"（G7）。它的低阶项"在参照点处求差分"的做法与我们"以 S0 为参照点的单 swap 收益"同构（只是参照点是空集而不是 S0）；二阶的顶阶项则在随机上下文上平均，不等于我们要的 D(a1,a2) − D(a1) − D(a2)。它不提供估计代价的界。
- 相关度：B
- 原文引用：未摘录。

### S3-19 Faith-Shap
- 作者：Che-Ping Tsai, Chih-Kuan Yeh, Pradeep Ravikumar
- 题目：Faith-Shap: The Faithful Shapley Interaction Index
- 会议与年份：JMLR 24(94):1–42, 2023
- URL：https://arxiv.org/abs/2203.00870 ；https://jmlr.org/papers/v24/22-0202.html
- 核实状态：[核实] arXiv abs 页；ar5iv 全文前 100000 字符（§6–§8、表 4）；JMLR 页（书目）。
- 估计对象：交互（ℓ 阶多项式对集合函数的加权最小二乘最优拟合的系数）。
- 方法：按 Shapley 型权重抽取联盟，解带约束的（ℓ1 正则）回归；ℓ=1 时退化为 Shapley 值。
- 代价：精确要约 2^d 次评估。表 4：把平均平方距离降到 10^-3 以下所需的模型评估次数：简化 IMDB（d=15）上 Faith-Shap 887.4、Shapley Taylor 2781.2、Shapley Interaction 3960.4；银行营销（d=17）上 893.7、7368.3、10421.7。抽样方法的近似保证被留作后续工作。
- 相对精确真值的精度证据：**真值是穷举**：枚举全部 2^d 个联盟（d=15 与 d=17），在 50 个输入、20 个种子上平均；指标是平均平方距离和 precision@10（图 4，数值未读到）。
- 前提假设：二值集合函数；低阶多项式可近似。
- 对应到我们哪个估计量：多 swap（G7）与"用穷举真值评测廉价估计器"的方法学先例：它在 d≤17 时用穷举当真值比较估计器，规模（2^15=32,768、2^17=131,072 次评估）与我们单窗单 swap 表（几百格）相比大得多，说明我们的单 swap 穷举在这一文献的标准里属于"小到可以直接穷举"的情形 [推断]。若要对 r=2 建模，可把每个合法 swap 当作一个"原子"，在"选哪些 swap"的指示量上拟合二阶多项式；但同一 o 或同一 i 不能出现在两个 swap 里，这个互斥约束不在 Faith-Shap 的假设内（G1）。
- 相关度：B
- 原文引用："We sampled all 2^d different coalitions to compute the ground truth of each index."（14 个词；转述页给出，未逐字对照 PDF）

### S3-20 SHAP-IQ
- 作者：Fabian Fumagalli, Maximilian Muschalik, Patrick Kolpaczki, Eyke Hüllermeier, Barbara Hammer
- 题目：SHAP-IQ: Unified Approximation of any-order Shapley Interactions
- 会议与年份：NeurIPS 2023（Advances in Neural Information Processing Systems 36，Main Conference Track）
- URL：https://arxiv.org/abs/2303.01179 ；https://proceedings.neurips.cc/paper_files/paper/2023/hash/264f2e10479c9370972847e96107db7f-Abstract-Conference.html
- 核实状态：[核实] arXiv abs 页（v3）；arXiv HTML v3 正文前 100000 字符（§4–§6）；NeurIPS proceedings 页（书目）。
- 估计对象：交互（任意满足线性、对称、哑元公理的基数交互指数：SII、STI，以及 FSI 的顶阶）。
- 方法：抽样估计器，每次模型评估同时更新所有交互分数；无偏、相合，并有 Chebyshev 型界 P(|误差|>ε) ≤ σ²(S)/(Kε²)（定理 4.3），可给方差估计。对 Shapley 值退化为 Unbiased KernelSHAP（定理 4.5）。
- 代价：预算最多 2^14 次评估（§5）。
- 相对精确真值的精度证据：**真值精确**：语言模型和图像模型取 d=14 个特征，按定理 4.1 的表示精确计算；合成的 SOUM 游戏（d=30）解析计算。指标 MSE、Precision@10，结果在图 2–4，**文本无数值**。定性结论：SII 与 STI 上优于置换基线；FSI 在语言模型上回归式基线更好；作者结论是没有一种近似方法处处最好。（页面里有一处写 16 个词的实例，与 d=14 不一致，见 S3_unverified.md。）
- 前提假设：二值集合函数；无加性假设；确定性评估下随机性来自抽样。
- 对应到我们哪个估计量：多 swap（G7）。它是本流里少数"无偏 + 给方差估计"的交互估计器，但估计的是随机上下文平均的指数，不是以 S0 为参照的联合收益差；Chebyshev 界是逐个交互的，不是对"最大交互"的同时界。不匹配见 G1。
- 相关度：B
- 原文引用：未摘录。

### S3-21 Archipelago
- 作者：Michael Tsang, Sirisha Rambhatla, Yan Liu
- 题目：How does This Interaction Affect Me? Interpretable Attribution for Feature Interactions
- 会议与年份：NeurIPS 2020（Advances in Neural Information Processing Systems 33）
- URL：https://arxiv.org/abs/2006.10965 ；https://proceedings.neurips.cc/paper/2020/hash/443dec3062d0286986e21dc0631734c9-Abstract.html
- 核实状态：[核实] arXiv abs 页；ar5iv 全文前 100000 字符（§3–§5、表 1、2）；NeurIPS proceedings 页（书目）。
- 估计对象：交互检测（ArchDetect）与组归因（ArchAttribute）。
- 方法：ArchAttribute：φ(I) = f(x*_I + x'_{\I}) − f(x')，即只保留 I 的目标值、其余置基线。ArchDetect：对每对 (i,j) 求四角混合差分的平方，只在两个上下文（目标点 x* 与基线点 x'）上平均；再把重叠的成对交互并成不相交的组。
- 代价：ArchDetect 为 O(p²) 次模型调用，调用可跨对复用；论文未给常数。
- 相对精确真值的精度证据：表 1（已知交互的四个合成函数上的交互检测 AUC）：ArchDetect 四个全为 1.0；Shapley Interaction Index 在 F1 为 1.0、F2–F4 约 0.50–0.51；Shapley Taylor 在 F1 为 1.0、F2–F4 约 0.50–0.53。表 2：BERT/SST 上词相关 0.809、短语相关 0.836；ResNet152/ImageNet 上 segment AUC 0.919。这里的"真值"是合成函数的已知结构和人工标注，不是穷举搜索。
- 前提假设：每个特征只取目标值或基线值；假设 5：更高阶的目标/基线混合上下文不产生新交互。
- 对应到我们哪个估计量：多 swap（G7），是本流里与我们需要的量最接近的定义：在**固定参照点**上的混合差分。以 S0 为"基线点"、把两个 swap 都做了的输入为"目标点"，则 D(a1,a2) − D(a1) − D(a2) 就是它在基线上下文的那一项（不取平方）。代价上没有捷径：要对所有 swap 对求这个差，就要做所有成对联合前向；O(p²) 里的 p 在我们这里是单 swap 数 K(N_w−K)，所以是 r=2 穷举本身 [推断]。能省的只有"先用单 swap 结果筛出候选，再只对候选对求差"，筛选的漏检率本流没有文献给出保证。
- 相关度：B
- 原文引用：未摘录。

---

### 小结（供主代理合并用）

1. **"代理 argmax 对精确穷举最优"的对比数字：本次检索范围内未找到。** ContextCite（top-k drop、LDS）、Datamodels（图 8 的 ρ=0.98/0.94）、SPEX 与 ProxySPEX（Rem(r) / 特征识别）评测的都是"代理选出的集合在真模型上的效应"或"对随机集合的预测相关"，没有一篇以穷举最优为分母。Datamodels 明确说穷举不可行；ProxySPEX 明确说穷举交互指数在其规模下不可行。MISS 一文从反面给出定理：加性贪心在线性回归里就会选错最有影响的子集。
2. **真值是近似的论文**（引用其精度时必须注明）：FastSHAP（跑到收敛的 KernelSHAP）、Improving KernelSHAP（"足够多样本"）、Stochastic Amortization（100 万样本 KernelSHAP、1 万样本 TMC）、ProxySPEX 的 Shapley 实验（1 万掩码 KernelSHAP）、Datamodels（100 个模型平均）、Data Banzhaf 稳健性实验（50 次重复）、Mitchell 等的 MLP/ResNet 实验（25 次试验均值）、MISS 的 MNIST 实验（集成近似）。**真值精确的**：Leverage SHAP 与 Mitchell 等的树模型实验（TreeSHAP）、Kernel Banzhaf（树算法或 2^n 枚举）、Faith-Shap（d=15、17 的 2^d 枚举）、SHAP-IQ（d=14 精确、SOUM 解析）、Data Shapley（4–14 个点）、Data Banzhaf（n=10）。
3. **设定匹配**：全部方法假设"任意子集的二值掩码"，与"固定 K 槽位的 swap"不匹配（G1–G3）；可借用的是思想（样本复用、回归式估计、配对抽样、带交互的代理加 ILP 求约束 argmax、无偏带噪标签训练摊销模型），不是定理。


---

## S4 卡片：一阶与机制可解释性近似（检索日 2026-11-10）

通用说明
- 所有 [核实] 均指本次用 WebFetch 亲自打开了所列页面；WebFetch 返回的是页面内容经小模型抽取后的文本，**数字未与 PDF 逐字比对**，主代理复核时请以原表为准。凡抽取时被提示"表格列对齐错乱"的数字已单独注明。
- "原文引用"为 WebFetch 抽取返回的引号内文字，未逐字比对 PDF。
- 本流程中未发现页面内含指向代理的指令。
- 记号：J = ego Top-1 ADE（前 3 秒）；D_w(a) = J_w(S0) − J_w(a)；一阶估计 = (x_i − x_o)·∇J。

---

### S4-01 Attribution Patching: Activation Patching At Industrial Scale
- 作者：Neel Nanda（致谢 Chris Olah 等）
- 出处：个人博客，页面显示日期 "Feb 4"（年份页面未显示；[记忆] 为 2023）
- URL：https://www.neelnanda.io/mechanistic-interpretability/attribution-patching
- 核实状态：[核实] 博客正文（两段读完，共约 11.4 万字符；图像内容未读）
- 估计对象：归因 / 排序（每个内部激活被 patch 后指标变化）
- 方法：对 patch 效应做一阶 Taylor：(clean_act − corrupted_act)·∂metric/∂act，梯度取在被 patch 的那次运行上。
- 代价：2 次前向 + 1 次反向，得到全部组件的估计；精确 patching 为每个组件 1 次前向。
- 相对精确真值的精度证据：只有定性结论与散点图，正文未给相关系数。结论："对小激活近似尚可，对大激活（残差流、MLP0）很差"；对注意力头输出/Q/K/V/pattern 能恢复 IOI 回路的大体轮廓（"Big activations""Zooming in on Heads"节）。
- 失效模式（正文明确写出）：①LayerNorm 使沿残差方向的大 patch 被梯度看成无效；②激活从饱和区进入非饱和区时线性近似报告"无变化"而精确 patching 报告大变化；③注意力 softmax 在固定其他变量时成为 sigmoid，权重从接近 0 翻到接近 1 时失效；④线性近似不能反映多特征联合依赖；⑤概率指标因指数形状"高度误导"，建议用 logit difference / log prob。
- 前提假设：指标对激活可微且局部近线性；patch 幅度小。
- 对应我们的估计量：H_w、L_d 的候选筛选；训练标签的廉价代理。影响：整条 agent 历史替换属于"大 patch"，且输入嵌入层（博客称 MLP0/embedding "更离散"）正是其报告近似差的位置 [推断]。
- 未找到：对 rank / accuracy / argmax 型离散指标的讨论（博客只提出"只取排序 top-K 再精确验证"的用法）。
- 相关度：B
- 原文引用："false positives are much better than false negatives"

### S4-02 AtP*: An efficient and scalable method for localizing LLM behaviour to components
- 作者：János Kramár, Tom Lieberum, Rohin Shah, Neel Nanda（Google DeepMind）
- 出处：arXiv 预印本 2024-03-01（abs 页未列会议）
- URL：https://arxiv.org/abs/2403.00745 ；全文 https://arxiv.org/html/2403.00745
- 核实状态：[核实] abs 页摘要 + HTML 正文与附录 A–D（两段读完）
- 估计对象：排序 / top-K 召回（节点对指标的因果效应幅度）；附带"漏报上界"
- 方法：AtP = 一阶近似。AtP* 加两处修正：①QK fix——对 query/key 节点在 patch 后**重算注意力 softmax**，再对注意力权重用梯度（§3.1.1，附录 A.2.1）；②GradDrop——逐层把该层残差贡献的梯度置零后求 AtP，再对各层绝对值取平均，缓解直接效应与间接效应相消（§3.1.2，式 11）。
- 代价：AtP 为 2 前向 + 1 反向；GradDrop 额外约 L 次反向；QK fix 不超过一次前向中注意力计算的代价。
- 相对精确真值的精度证据：真值 = 对每个节点逐一做精确 activation patching（noising/resample）。评价指标是"verified recall 的代价"：按估计排序逐个精确验证，直到真 top-K 全部被验证所需前向次数，汇总为逆秩加权几何平均、相对 oracle 的倍数（§4.2–4.3，图 1、2、7–9；Pythia 至 12B，CITY-PP、IOI-PP 等）。正文结论：AtP 明显优于其他廉价方法（subsampling、blocks、hierarchical），AtP* 进一步改进。**正文文字未给单一汇总数字（如相关系数或假阴性率），数值只在图中**；未读图。附录 B.4：换成 denoising 时 AtP* 在 IOI 上"明显变差"，作者称无满意解释。
- 失效模式：①注意力饱和——clean 处于 softmax 平坦区而 noise 不在，梯度近零，产生大假阴性（§3.1.1，图 3、4）；②相消——直接与间接效应几乎抵消时，间接项的小乘性误差使总估计小若干数量级（§3.1.2）。
- 漏报诊断（§3.2–3.3，算法 1，附录 A.3）：对 AtP* top-K 之外的节点做随机子集采样（每节点以概率 p 纳入），用含/不含该节点两组的均值差估计效应，再用单侧 Welch t 检验反推"遗漏的最大效应"置信上界（图 6 给 90%/99%/99.9%）。附录 A.1.1：无交互时无偏；有成对交互时偏差 ∝ p × 交互项之和。
- 前提假设：指标可微（用的是目标 token 的负 log 概率；脚注称 logit diff 对 logits 线性、可能偏向 AtP）；子采样诊断需近似可加。
- 对应我们的估计量：H_w（"一阶排序 → 精确验证 top-k"得到 H_w 的**下界**，漏报诊断给遗漏量的置信上界）；L_d 同理。会改变的设计：若走路线 A，可把"verified-recall 代价"登记为评测指标；QK fix 的思想对应"重算离散/饱和环节而不是线性化它"，在我们这里即重算 Top-1 模态选择 [推断]。
- 未找到：对不可微或经 argmax 的指标的讨论（抽取结果明确称正文未涉及）。
- 相关度：A
- 原文引用："two classes of failure modes"

### S4-03 Attribution Patching Outperforms Automated Circuit Discovery
- 作者：Aaquib Syed, Can Rager, Arthur Conmy
- 出处：NeurIPS 2023 ATTRIB Workshop（arXiv 注释；v2 2023-11-20）
- URL：https://arxiv.org/abs/2310.10348 ；全文 https://arxiv.org/html/2310.10348
- 核实状态：[核实] abs 页摘要 + HTML 正文
- 估计对象：排序（计算图每条边的重要性），取 top-k 边
- 方法：EAP：|Δ_e L| = |(e_corr − e_clean)ᵀ ∂L/∂e_clean| 作为精确边 patching 的替身，按分数排序保留 top-k（§3.2–3.3，式 2–3）。
- 代价：2 前向 + 1 反向得到全部边分数；精确 patching 每条边 1 次前向。
- 相对精确真值的精度证据：
  - 与**精确 activation patching 分数**的直接比较（§5.1）：相关性"较弱"，R² = 0.27，拟合斜率 0.531（EAP 倾向高估效应）；图 4b 给出一条"凹"边的高估例子。
  - 与 ACDC/SP/HISP 的比较（§4.1，图 2）：以先前论文找到的回路为"真值"（该真值本身不是精确 oracle，§5.2 承认人工回路不完美），EAP 在 IOI、Greater-Than 上 AUC 最高，Docstring 上 ACDC(KL) 更好；正文未给 AUC 数值。
  - §5.2/图 5：先 EAP 剪枝再跑 ACDC（精确）优于单用 EAP。
- 失效模式：指标梯度为零向量时方法失效；KL 散度在 clean 处取全局最小，梯度恒为零（§3.3）。
- 前提假设：指标可微且在基点梯度非零。
- 对应我们的估计量：H_w / L_d 的筛选；"一阶筛选 + 精确复核"两阶段。影响：R² = 0.27 提示逐动作数值不可直接当标签用，只宜用于排序/候选集 [推断]。
- 相关度：A
- 原文引用："it will not work when the gradient of the metric is the zero vector"

### S4-04 Have Faith in Faithfulness: Going Beyond Circuit Overlap When Finding Model Mechanisms
- 作者：Michael Hanna, Sandro Pezzelle, Yonatan Belinkov
- 出处：COLM 2024（arXiv 注释）
- URL：https://arxiv.org/abs/2403.17806 ；全文 https://arxiv.org/html/2403.17806
- 核实状态：[核实] abs 页摘要 + HTML 正文（含附录 A、C、G 的抽取）
- 估计对象：排序（边重要性）；以回路 faithfulness 评价
- 方法：EAP-IG：(z′_u − z_u) × (1/m) Σ_k ∂L(z′ + (k/m)(z − z′))/∂z_v，即沿 corrupted→clean 直线路径对梯度取平均（§3，式 3）。
- 代价：m = 5（附录 C 称 m = 3 大概已够）；约为 EAP 的 5 倍，即 5 次前向 + 反向。
- 相对精确真值的精度证据：
  - 与精确 activation patching 分数的相关（§4.4，图 4 左）：EAP-IG > 0.8，且一致高于 EAP；top-n 边重合只在 n ≤ 50 时 EAP-IG 更高。
  - faithfulness（§4.3，图 3）：IOI 上精确 patching 很快超过 0.8，EAP 与 EAP-IG 停在约 0.6（仅在 logit diff 指标下出现，KL 下不出现）；Capital-Country 上 EAP-IG 领先 EAP ≥ 0.2；Greater-Than 小 n 时约 0.1。
  - 附录 G：包含 ≥ 90% 人工回路节点的最小 IOI EAP 回路 faithfulness 为 0%（Greater-Than 为 51%）——重合度高不等于忠实。
- 失效模式：零梯度问题——clean 处梯度为零的激活即使 clean/corrupted 差很大也得零分（§3，图 1）；KL 作损失时 EAP 在 clean 处梯度为零。
- 前提假设：指标沿插值路径可微；路径上的插值点对模型有意义。
- 对应我们的估计量：H_w、L_d 的候选排序；训练标签代理。影响：swap 是有限差，沿 x_o→x_i 的 m 点路径积分在形式上正好给出有限差的分解（completeness）；但 J 在路径上若跨过 Top-1 切换点，J 不连续，路径积分不再等于端点差 [推断]。m 次前向+反向可同时服务一个窗口内**共享同一基点**的所有动作只在 m=1（纯一阶）时成立；IG 的路径随 (o,i) 而变，代价是每动作 m 次，**高于**精确的每动作 1 次前向 [推断]——即 EAP-IG 式做法对"输入层离散替换"并不省算力。
- 相关度：A（作为"为什么不采用"的直接依据）
- 原文引用："faithfulness, not overlap, should be the measured criterion"（抽取为转述，未确认逐字）

### S4-05 Pruning Convolutional Neural Networks for Resource Efficient Inference
- 作者：Pavlo Molchanov, Stephen Tyree, Tero Karras, Timo Aila, Jan Kautz
- 出处：ICLR 2017（arXiv 注释）
- URL：https://arxiv.org/abs/1611.06440 ；全文（ar5iv）https://ar5iv.labs.arxiv.org/html/1611.06440
- 核实状态：[核实] abs 页摘要 + ar5iv 正文与附录 A.3（表 1 列对齐在抽取中部分错乱，见下）
- 估计对象：排序（每个 feature map 被移除后的损失变化）
- 方法：Taylor 准则 Θ_TE = |(1/M) Σ_m (∂C/∂z_m)·z_m|，即"激活 × 梯度"的绝对值（§2.2，式 8）。
- 代价：一次反向得到全部 feature map 的分数；oracle 为每个 feature map 一次前向（在训练集上）。
- 相对精确真值的精度证据：真值 = **逐个移除的穷举 oracle**（oracle-abs，§2.1、§3.1、附录 A.3）。Spearman 秩相关（表 1，§3.2）：
  - 逐层平均：AlexNet/Flowers-102 Taylor 0.77（OBD 0.64，权重范数 0.17）；VGG-16/Birds-200 Taylor 0.73（OBD 0.59，权重 0.27）；AlexNet/Birds-200 Taylor 0.81（OBD 0.54）。
  - **【主代理更正，见 VERIFY_LOG】** 表 1 共五组，另两组的 Taylor 列为：VGG-16/Flowers-102 逐层 0.60、跨层 0.02、归一化 0.70；AlexNet/ImageNet 逐层 0.58、跨层 0.11、归一化 0.55。五组合计：逐层 0.58–0.81，跨层未归一化 0.02–0.37，加逐层 ℓ2 归一化 0.55–0.78。下文“同层 0.73–0.81、跨层未归一化 0.14–0.37”的写法只覆盖了三组。
  - 跨全部层、不做归一化：AlexNet/Flowers Taylor 0.37、VGG-16/Birds Taylor **0.14**（OBD 0.68 / 0.65 更高）。
  - 跨全部层、加逐层 ℓ2 归一化：Taylor 0.75 / 0.73 / 0.78。
  - 随机排序约 0.00。
  - **注意**：抽取工具提示表 1 列对齐错乱，AlexNet/ImageNet 行未能可靠读取；上列数字需主代理对 PDF 复核。
- 失效模式：跨层分数尺度不可比（需归一化）；训练收敛后梯度趋零，故取绝对值；中间层（5–10）相关最低。论文未单独分析一阶近似失效的位置。
- 前提假设：参数独立；ReLU 下二阶项小。
- 对应我们的估计量：这是"用穷举 oracle 的秩相关评测廉价准则"的直接模板，对应路线 A 的评测设计（指标 = 与精确 D_w(a) 的 Spearman、top-k 召回）。影响：数字水平（同层 0.73–0.81，跨层未归一化 0.14–0.37）给出一阶准则的现实预期；"跨层不可比"对应我们"跨窗口不可比"，秩相关应**窗内**计算后再汇总 [推断]。
- 相关度：A
- 原文引用：未摘录（抽取结果无可靠逐字句）

### S4-06 Importance Estimation for Neural Network Pruning
- 作者：Pavlo Molchanov, Arun Mallya, Stephen Tyree, Iuri Frosio, Jan Kautz
- 出处：arXiv 2019-06-25；[记忆] CVPR 2019（CVF open access 页返回 403，会议信息本次未核实）
- URL：https://arxiv.org/abs/1906.10771 ；全文（ar5iv）https://ar5iv.labs.arxiv.org/html/1906.10771
- 核实状态：[核实] abs 页摘要 + ar5iv 正文；会议 [记忆]
- 估计对象：排序（滤波器/神经元移除后损失变化的**平方**）
- 方法：I_m = (g_m·w_m)²（一阶，式 5）；二阶版加 Hessian 项（式 4）；对 gate（BN 之后）等价于 (∂E/∂z_m)²。
- 代价：训练时已有的梯度，几乎零额外代价；oracle 为每个滤波器一次推理。
- 相对精确真值的精度证据：真值 = 逐个滤波器置零后推理得到的损失变化（ImageNet，§4.2.1；训练集计算，§6.3 称测试集 oracle 与之一致度 95.67%）。表 2"全部层" Spearman：ResNet-101 0.965、VGG11-BN 0.999、DenseNet-201 0.932（gate 在 BN 之后，一阶）；摘要的 ">93%" 即出于此。基线：权重幅值 0.587；**ICLR 2017 的 Taylor-output 准则 0.287**。表 1（CIFAR-10 ResNet-18，对 greedy oracle）：gate 在 BN2 之后一阶 0.955，二阶 0.968；**gate 放在 BN2 之前跌到 0.275**。抽取工具提示表 1 列头有歧义，需复核。
- 失效模式：同一个一阶公式，仅因线性化的位置不同（BN 前/后），相关从 0.955 变到 0.275——一阶近似的质量强依赖于在哪一层变量上展开。
- 前提假设：被移除单元的贡献近似线性进入后续计算。
- 对应我们的估计量：H_w / L_d 的筛选准则；路线 A 的评测模板。影响：提示"在原始输入坐标上线性化"与"在 agent 嵌入（编码器输出）上线性化"可能给出差别很大的秩相关，二者可作为两个候选估计器登记 [推断]。
- 相关度：B
- 原文引用：未摘录

### S4-07 Understanding Black-box Predictions via Influence Functions
- 作者：Pang Wei Koh, Percy Liang
- 出处：ICML 2017，PMLR 70:1885–1894
- URL：https://arxiv.org/abs/1703.04730 ；https://proceedings.mlr.press/v70/koh17a.html ；全文（ar5iv）https://ar5iv.labs.arxiv.org/html/1703.04730
- 核实状态：[核实] abs 页摘要 + PMLR 页（书目）+ ar5iv 正文 §4.1–4.3
- 估计对象：训练点移除对测试损失的影响（归因/排序）
- 方法：影响函数，−∇L(z_test)ᵀ H⁻¹ ∇L(z)；只需梯度与 Hessian-向量积。
- 代价：每个测试点一次 H⁻¹v 求解；对照的精确做法是每个训练点重训一次。
- 相对精确真值的精度证据（**初版待核实点的核实结果**）：
  - §4.1，图 2 左/中：MNIST 10 类 logistic 回归（n = 55,000），对一个误分类测试点取 |影响| 最大的 **500** 个训练点，逐个移除并重训；论文称预测值与实际变化"matched closely"，**该图未给相关系数**。
  - §4.2，图 2 右：非凸 CNN（未收敛，Hessian 加阻尼 λ = 0.01），最有影响的 100 个点上 Pearson R = 0.86。
  - §4.3，图 3：hinge 损失不可微，直接把导数置零使估计不准并高估；换成 SmoothHinge 后 t = 0.001 时 R = 0.95，t = 0.1 时 R = 0.91。
  - 因此准确表述是：**只在选出的高影响点子集上、对单个测试点**与 leave-one-out 重训做了对比；不是全体训练点的对比。
- 前提假设：损失二阶可微、严格凸；非凸/不可微时理论不成立，靠阻尼与平滑近似。
- 对应我们的估计量：背景；§4.3 是本流找到的最接近"不可微指标需先平滑再求导"的证据，可类比 Top-1 选择的软化 [推断]。
- 相关度：C（§4.3 的平滑做法为 B）
- 原文引用："matched closely"

### S4-08 Influence Functions in Deep Learning Are Fragile
- 作者：Samyadeep Basu, Philip Pope, Soheil Feizi
- 出处：ICLR 2021（arXiv 注释）
- URL：https://arxiv.org/abs/2006.14651 ；全文（ar5iv）https://ar5iv.labs.arxiv.org/html/2006.14651
- 核实状态：[核实] abs 页摘要 + ar5iv 正文与附录（§5.1–5.4、§6、§9.11–9.12）
- 估计对象：影响函数估计与重训真值的相关（排序）
- 方法：大规模实证：改变结构、深度、宽度、权重衰减、测试点，比较影响估计与 leave-one-out 重训。
- 代价：真值为从最优参数出发的部分重训（约原训练步数 6%）；每个测试点只对 top 40–100 个点做。
- 相对精确真值的精度证据（表 1，§5.3，Pearson/Spearman；A = 损失最高测试点，有权重衰减）：MNIST 小 CNN 0.95/0.87；LeNet 0.83/0.51；ResNet18 0.49/0.26；ResNet50 0.24/0.22。CIFAR-10 ResNet50 0.46/0.36。无权重衰减时 MNIST 小 CNN 降到 0.41/0.35。ImageNet ResNet-50（§5.4）两项均 < 0.15。Iris：有衰减 Spearman 0.97，无衰减 0.508；宽度 8→50 时 0.82→0.56。**真值本身是近似**（warm-start 部分重训，§6 称与从头重训接近）。
- 失效模式：深、宽、无正则时相关显著下降；不同测试点之间差异大。
- 前提假设：凸性/正定 Hessian 在深网中不成立。
- 对应我们的估计量：背景警示——一阶/二阶近似相对"真移除"的相关随模型规模下降，且逐样本差异大；支持"在我们自己的模型上用穷举真值直接测"而不是引用别处数字 [推断]。
- 相关度：C
- 原文引用："influence functions in deep learning are fragile in general"

### S4-09 If Influence Functions are the Answer, Then What is the Question?
- 作者：Juhan Bae, Nathan Ng, Alston Lo, Marzyeh Ghassemi, Roger Grosse
- 出处：arXiv 2022-09-12；NeurIPS 2022（来自 WebSearch 返回的 NeurIPS 论文集条目，**论文集页面本次未亲自打开**，故会议信息标 [记忆/检索摘要]）
- URL：https://arxiv.org/abs/2209.05364 ；全文（ar5iv）https://ar5iv.labs.arxiv.org/html/2209.05364
- 核实状态：[核实] abs 页摘要 + ar5iv 正文前 10 万字符（§4、表 2）；附录 C 表 5 未读
- 估计对象：影响函数估计到底逼近什么量
- 方法：把影响估计与 LOO 重训的差距分解为五项：warm-start gap、proximity gap、non-convergence gap、linearization error、solver error（§4.1–4.5）；指出实际估计逼近的是 proximal Bregman response function（PBRF）。
- 相对精确真值的精度证据（表 2，MNIST，Pearson/Spearman）：与 cold-start 重训：MLP −0.55/0.01，ResNet-20 0.09/−0.06；与 warm-start 重训：MLP 0.22/0.35，VGG13 −0.28/−0.51；与 PBRF：MLP 0.98/0.99，LeNet 0.93/0.52，ResNet-20 0.81/0.76。
- 失效模式：近似估计的"目标量"与人们以为的真值（LOO）不是同一个量。
- 对应我们的估计量：方法论启示——评测廉价估计器之前先写清"真值是哪个量"；我们的真值是确定性的精确前向 D_w(a)，没有重训随机性，这一点比影响函数情形干净 [推断]。
- 相关度：C
- 原文引用："proximal Bregman response function"

### S4-10 Estimating Training Data Influence by Tracing Gradient Descent
- 作者：Garima Pruthi, Frederick Liu, Mukund Sundararajan, Satyen Kale
- 出处：NeurIPS 2020（arXiv 注释；v3 2020-11-14）
- URL：https://arxiv.org/abs/2002.08484 ；全文（ar5iv）https://ar5iv.labs.arxiv.org/html/2002.08484
- 核实状态：[核实] abs 页摘要 + ar5iv 正文 §3.1–3.3、§4.2–4.3
- 估计对象：训练样本对测试损失的影响（归因）
- 方法（**初版待核实点的核实结果**）：
  - TracInIdeal(z, z′) = Σ_{t: z_t = z} [ℓ(w_t, z′) − ℓ(w_{t+1}, z′)]（§3.1）；
  - 一阶近似：Σ_{t: z_t = z} η_t ∇ℓ(w_t, z′)·∇ℓ(w_t, z)（§3.2）；
  - **TracInCP(z, z′) = Σ_{i=1..k} η_i ∇ℓ(w_{t_i}, z)·∇ℓ(w_{t_i}, z′)**（§3.3，式 1）——即在 k 个 checkpoint 上、以学习率加权的训练点与测试点损失梯度内积之和。初版"checkpoint 上梯度内积之和"的说法成立，需补上学习率权重 η_i（§4.2 称等权结果相近）。
- 代价：k 个 checkpoint × 每点一次梯度。
- 相对精确真值的精度证据：§4.3、图 7：一阶影响与实际逐步损失变化的 Pearson 相关 0.978（MNIST、100 个测试点、单一模型）。TracInIdeal 本身从未直接算出；与 LOO 重训无对比。
- 前提假设：步长小（忽略 O(η²)）；按普通 SGD 推导；minibatch 时 1/b 均分是启发式。
- 对应我们的估计量：无直接对应（它归因的是训练数据，不是输入干预）；仅作"一阶近似在小步长下准确"的对照——我们的 swap 不是小步长 [推断]。
- 相关度：C
- 原文引用：未摘录

### S4-11 Towards better understanding of gradient-based attribution methods for Deep Neural Networks
- 作者：Marco Ancona, Enea Ceolini, Cengiz Öztireli, Markus Gross
- 出处：ICLR 2018（来自 WebSearch 返回的 iclr.cc / mlanthology 条目；ar5iv 页面本身不显示会议）
- URL：https://arxiv.org/abs/1711.06104 ；全文（ar5iv）https://ar5iv.labs.arxiv.org/html/1711.06104
- 核实状态：[核实] ar5iv 正文 §2–4 与附录 A.3；abs 页未单独打开；会议信息来自检索结果
- 估计对象：输入特征归因与**精确逐特征遮挡（Occlusion-1）**及子集移除的一致性
- 方法：统一分析 Gradient*Input、Integrated Gradients、ε-LRP、DeepLIFT；提出 Sensitivity-n：任取 n 个特征，归因之和应等于移除它们后的输出变化；用 Pearson 相关度量（每个 n 采 100 个随机子集，§4.1，图 4）。
- 相对精确真值的精度证据：**正文文字未给具体相关数值（只有图 4 曲线）**。定性结论：线性模型下各方法与 Occlusion-1 完全等价（都给 a_i·x_i，附录 A.3）；命题 4：只有模型（在该任务上）线性时，这些方法才对所有 n 满足 Sensitivity-n；Occlusion-1 按构造满足 n = 1，n 增大时相关下降；MNIST-MLP(Tanh) 上 Gradient*Input 比其他梯度法更接近 Occlusion-1；Occlusion-1 更擅长找出**最重要的少数几个**特征，IG 在移除约 20 个像素之后才更好（图 3c）。
- 失效模式：非线性；Gradient*Input 是输入点处的局部导数，而 Occlusion-1 相当于从零到输入路径上偏导的平均（§3.2）。抽取结果称论文未专门讨论饱和或不连续。
- 前提假设：遮挡基线为零。
- 对应我们的估计量：H_w（"最重要的少数几个"正是 max 所关心的，文中结论是精确遮挡在这一端优于梯度法）；多 swap（Sensitivity-n 随 n 下降 = 单动作分数相加不能预测联合移除，对应 r = 2、3 的可加性假设风险）[推断]。
- 相关度：B
- 原文引用："all methods of Table 1 are equivalent"

### S4-12 Axiomatic Attribution for Deep Networks（Integrated Gradients）
- 作者：Mukund Sundararajan, Ankur Taly, Qiqi Yan（[记忆]；ar5iv 抽取未返回作者与会议）
- 出处：[记忆] ICML 2017
- URL：https://arxiv.org/abs/1703.01365（abs 页本次未打开）；全文（ar5iv）https://ar5iv.labs.arxiv.org/html/1703.01365
- 核实状态：[核实] ar5iv 正文 §2.1、命题 1、步数讨论；作者/会议 [记忆]
- 估计对象：归因
- 方法：沿基线→输入直线路径对梯度积分；满足 completeness（归因之和 = F(x) − F(baseline)）。
- 代价：论文称 20–300 步可使积分近似误差在 5% 以内，并建议检查归因之和是否等于端点差。
- 相对精确真值的精度证据：**无**——论文明确未与精确遮挡/消融对比，理由是扰动后的输入不自然，故采用公理化路线。
- 失效模式（纯梯度）：饱和。例 f(x) = 1 − ReLU(1 − x)，基线 0、输入 2，输出由 0 变 1，但输入点处梯度为 0，梯度法给 0 归因（§2.1）。
- 前提假设：F 沿路径几乎处处可微且连续；completeness 的证明不覆盖带跳变的函数 [推断]。
- 对应我们的估计量：解释"为什么纯一阶在饱和处给假阴性"；20–300 步的代价说明对输入层离散替换，IG 比直接做一次精确前向贵 [推断]。
- 相关度：C
- 原文引用："somewhere between 20 and 300 steps are enough to approximate the integral"

### S4-13 Universal and Transferable Adversarial Attacks on Aligned Language Models（GCG）
- 作者：Andy Zou, Zifan Wang, Nicholas Carlini, Milad Nasr, J. Zico Kolter, Matt Fredrikson
- 出处：arXiv 2307.15043（2023；abs 页本次未打开，会议未核实）
- URL：https://arxiv.org/abs/2307.15043 ；全文 https://arxiv.org/html/2307.15043
- 核实状态：[核实] arXiv HTML 正文前 10 万字符（§2.2、算法 1、§3、表 1、§4）
- 估计对象：最小值（在离散 token 替换集合上找使损失最小的替换）
- 方法：对 one-hot 输入求梯度，得到"把某位置换成任一词表 token"的线性化损失变化；每个位置取梯度 top-k 作为候选，再从候选池随机抽 B 个做**精确前向**，取精确损失最低者（算法 1）。
- 代价：每步 1 次反向 + B 次前向；实验中 k = 256、B = 512。
- 相对精确真值的精度证据：无"一阶估计 vs 穷举真值"的直接度量。间接证据（表 1）：只靠梯度/连续松弛的 GBDA、PEZ 在 harmful-string 上 ASR 为 0%；带精确复核的 AutoPrompt 为 25%（Vicuna-7B）/3%（LLaMA-2），GCG 为 88% / 57%。
- 失效模式：论文明言 one-hot 处的梯度未必反映"整 token 替换后"的函数值（§4）。
- 前提假设：无；梯度只用来出候选。
- 对应我们的估计量：H_w、L_d——与我们的 swap 同构（把一个离散槽位整体换成另一个对象）。会改变的设计：若采用一阶方法，角色应限定为"候选生成"，最终取值必须来自精确前向；这样得到的是 H_w 的下界（未穷举，按协议不得称 exact oracle）[推断]。
- 相关度：A
- 原文引用："gradients at the one-hot level may not accurately reflect the function after switching an entire token"（超过 15 词，报告中引用时需截短）

### S4-14 On Adversarial Robustness of Trajectory Prediction for Autonomous Vehicles
- 作者：Qingzhao Zhang, Shengtuo Hu, Jiachen Sun, Qi Alfred Chen, Z. Morley Mao
- 出处：CVPR 2022（arXiv 注释 "accepted by CVPR 2022"；CVF open access 页返回 403，未打开）
- URL：https://arxiv.org/abs/2201.05057 ；全文（ar5iv）https://ar5iv.labs.arxiv.org/html/2201.05057
- 核实状态：[核实] abs 页摘要 + ar5iv 正文（§3.3、§4、§6.1–6.2、附录 A.3）
- 估计对象：最大值（在有界连续扰动集合上使预测误差最大）
- 方法（**初版待核实点的核实结果**）：**白盒用 PGD**（配 Adam，学习率 0.01，最多 100 次迭代）；**黑盒用 PSO**（10 个粒子，最多 100 次迭代，只需推理接口）。两者都有。摘要本身不提 PGD/PSO/白盒/黑盒，这些在正文 §4、§6.1、附录 A.3。
- 目标函数：六种误差之一的平均值（ADE、FDE、左/右/前/后向偏移）；扰动对象是**另一辆车的历史轨迹**，每点偏移 ≤ 1 m（默认），并受速度/加速度等 μ ± 3σ 物理约束。
- 代价：白盒 ≤ 100 次前向+反向；黑盒 ≤ 约 1000 次前向（10 × 100，该乘积为 [推断]，论文未报总查询数）。
- 相对精确真值的精度证据：无穷举真值。白盒使 ADE/FDE 平均上升约 167%/150%（表 3）；黑盒与白盒"表现很接近"（图 3，Apolloscape），正文无黑盒数值。
- 关于经 argmax 的指标：抽取结果称论文**未明确说明**攻击目标针对最佳模态还是最可能模态；只提到 Trajectron++ 取概率最高的轨迹作为最终预测（§6.1）。未见对模态切换导致梯度失效的讨论。
- 前提假设：扰动小而连续（≤ 1 m），梯度迭代多步而非单步线性化。
- 对应我们的估计量：L_d（最坏可达损失）的邻近工作，但动作空间不同：它是连续小扰动上的多步梯度上升，我们是有限离散集合上的单步整体替换；PGD 的可用性不能外推到单步一阶估计 [推断]。
- 相关度：B
- 原文引用：未摘录

### S4-15 Towards Best Practices of Activation Patching in Language Models: Metrics and Methods
- 作者：Fred Zhang, Neel Nanda
- 出处：arXiv 2309.16042v2（2024-01-17）；[记忆] ICLR 2024（页面未显示会议）
- URL：https://arxiv.org/abs/2309.16042 ；全文 https://arxiv.org/html/2309.16042v2
- 核实状态：[核实] arXiv HTML 正文前 10 万字符（§2–4、§6、附录 C、H.3 的抽取）
- 估计对象：精确 patching 结果对指标与破坏方式的敏感性
- 方法：系统比较概率、logit difference、KL 三种指标，以及高斯噪声（GN）与对称 token 替换（STR）两种破坏方式。
- 相对精确真值的精度证据（均为**精确** patching 之间的差异）：§4.1：末位主语 token 与中间 token 的效应比，概率指标 4.33×，logit diff 1.22×（STR）。§4.2：概率指标下 Negative Name Mover 11.10 的效应 −0.022，落在 2 SD 之内（SD 0.015），检测不到；logit diff 能检测到。§3.2：GN 把模型推到分布外，S-Inhibition 头恢复 logit diff 为 0.49（STR 为 1.04）。
- 关于离散指标：抽取结果称论文**不评测** accuracy / rank / argmax 型指标。
- 对应我们的估计量：全部（指标选择）。影响：即使是精确干预，指标的非线性形状（概率 vs logit）也会改变"谁最重要"的结论；我们的 Top-1 ADE 比概率更不连续，次要指标（minADE@6、Top-1 FDE）下的排序一致性值得报告 [推断]。
- 相关度：B
- 原文引用："generally recommend avoiding using probability as the metric"

### S4-16 EAP-GP: Mitigating Saturation Effect in Gradient-based Automated Circuit Identification
- 作者：Lin Zhang, Wenshuo Dong, Zhuoran Zhang, Shu Yang, Lijie Hu, Ninghao Liu, Pan Zhou, Di Wang
- 出处：arXiv 2502.06852（2025-02-07；abs 页未列会议）
- URL：https://arxiv.org/abs/2502.06852 ；全文 https://arxiv.org/html/2502.06852
- 核实状态：[核实] abs 页摘要 + HTML 正文（定义 4.1、表 1/4、运行时间）
- 估计对象：排序（边重要性），以 faithfulness 评价
- 方法：把 EAP-IG 的直线路径换成由 corrupted/clean 梯度差引导的自适应路径，绕开饱和段。
- 代价：k = 5 步；IOI 上运行时间 EAP 12.6 s、EAP-IG 49.7 s、EAP-GP 232.5 s。
- 相对精确真值的精度证据：无精确 patching 真值对比；用回路 faithfulness（GPT-2 Small，97.5% 稀疏，EAP / EAP-IG / EAP-GP，%）：IOI 56.94 / 62.47 / 80.08；Hypernymy 45.58 / 55.62 / 67.24；Country-Capital 60.52 / 91.62 / 93.67。抽取工具指出表 1 与表 4 的 Greater-Than 数字不一致，论文未说明。
- 失效模式：饱和段定义为积分路径上 ∂L/∂x 接近零的区段；作者观察到 EAP-IG 直线路径在插值系数 [0, 0.2] 与 [0.8, 1] 两端梯度近零。
- 对应我们的估计量：背景——饱和问题在 IG 路径两端仍然存在，纯一阶（只看端点）受影响最大 [推断]。
- 相关度：C
- 原文引用："remains close to zero"

---

### 专项一：经过 argmax / 离散选择的指标上用梯度近似——文献检索结果
- **未找到**直接讨论"指标含 argmax 模态选择（Top-1 ADE 之类）时一阶归因/patching 的精度"的文献。执行过的定向查询见检索日志 Q13、Q16、Q19；轨迹预测方向只返回 Shapley 类工作（如 "You Mostly Walk Alone"，属 S6，未在本流打开）。
- 最接近的间接证据（均 [核实]，但都不是 argmax 情形）：
  1. 梯度在基点为零则一阶估计恒为零：Syed et al. §3.3（KL 在 clean 处）、Hanna et al. §3（zero-gradient problem）。
  2. 饱和导致假阴性：Nanda 博客；AtP* §3.1.1；Sundararajan et al. §2.1 的 ReLU 例。
  3. 不可微损失需先平滑：Koh & Liang §4.3（hinge → SmoothHinge，R = 0.95）。
  4. AtP* 的修法不是改进线性化，而是对饱和环节（注意力 softmax）**直接重算**。
  5. AtP*（HTML 抽取）、Zhang & Nanda（HTML 抽取）均被明确报告为未讨论 accuracy / rank / argmax 型指标。
- 另有一篇题目直接相关但未能读到全文：见 `S4_unverified.md` U-01（"When Attribution Patching Lies"）。

### 专项二：一阶近似 (x_i − x_o)·∇J 对我们 swap 的适用性判断（全部为 [推断]）
1. **模态切换处原则上失效。** 在 Top-1 模态保持为 m0 的输入区域内，J 等于模态 m0 轨迹的 ADE，对输入可微；∇J 只经由 m0 的轨迹头回传，**模态置信度头的梯度贡献为零**（argmax 分段常数）。因此一阶估计对"swap 是否触发 m0→m1"完全不敏感。若大 |D_w(a)| 主要来自模态切换，那么一阶估计的假阴性会集中在决定 H_w 与 L_d 的那几个动作上。切换占比是可以从穷举真值直接统计的经验量，目前没有数据。[推断]
2. **swap 不是小扰动。** x_i − x_o 是两条不同 agent 历史之差（位置可相差数十米），远在线性化有效半径之外；与 Nanda 所说"大激活/嵌入层近似差"、GCG 所说 one-hot 梯度不反映整 token 替换是同类情形。[推断]
3. **按第 1 节语义，swap 改动的不止一个槽位。** 删除 o 后其后的对象整体前移，i 放到最后一个被占用的槽位，所以输入差向量涉及 o 之后的所有槽位，不是单槽位的 x_i − x_o。只有模型对槽位顺序置换不变时二者才等价；AutoBot / Wayformer 的 UniTraj 实现是否置换不变，本流未核实（属 S5）。一阶估计应按真实的整输入差 ΔX(o,i) 计算：score = ⟨ΔX(o,i), ∇_X J(S0)⟩，仍只需每窗 1 次反向。[推断]
4. **有效掩码是离散量。** 若 swap 改变某槽位的 valid mask 或时间步缺失模式，掩码不可微，线性化不覆盖这部分变化。[推断]
5. **代价与可得的保证。** 每窗 1 次前向 + 1 次反向可给出全部 K×(N_w−K) 个动作的分数（N_w = 40、K = 14 时对应 364 次精确前向）。但它不提供误差界；按 GCG / AtP* 的用法，只能用作候选排序，再对 top-k 做精确前向，得到 H_w 的**下界**（L_d 同理为单侧界），按协议不得称 exact oracle。[推断]
6. **IG 式路径积分不省算力。** 路径随 (o,i) 而变，每个动作需 m 次前向+反向（Hanna et al. m = 5），高于精确的每动作 1 次前向。[推断]
7. **可登记为探索性分析的候选估计器（供主代理取舍，不替用户选）：**
   - E1：纯一阶 ⟨ΔX, ∇J⟩，在原始输入坐标上；
   - E2：在 agent 编码之后的嵌入上线性化（Molchanov 2019 显示线性化位置使 Spearman 从 0.275 变到 0.955）；
   - E3：分模态线性化 + 重算选择——对每个模态 m 线性化 ADE_m 与置信度 logit，用线性化后的 logit 重新取 argmax，再读对应的线性化 ADE（类比 AtP* 的 QK fix；代价约 M 个模态各 1 次反向，或一次 Jacobian）。此估计器是本流的构想，检索范围内未见先例。
   - 评测指标参照 Molchanov 2017 与 AtP*：窗内 Spearman、top-1/top-k 召回、verified-recall 代价，并**按"是否发生 Top-1 切换"分层报告**。
8. **文献数字给出的现实预期。** 一阶准则对穷举 oracle 的秩相关：Molchanov 2017 同层 0.73–0.81、跨层未归一化 0.14–0.37；Syed et al. 与精确 patching 的 R² = 0.27；Hanna et al. EAP-IG 相关 > 0.8。这些都来自**可微指标**与**内部激活**，不能直接外推到"输入层整体替换 + 含 argmax 的指标"。[推断]


---

## S5 保持精确的加速 —— 卡片、源码判断、确定性分析

日期：2026-11-10。执行：S5 子代理。
读取方式说明：网页均通过 WebFetch 打开；该工具返回的是小模型对页面的摘要式回答，不是逐字原文。凡标 [核实] 的条目，表示"本次打开过该 URL 并据返回内容填写"；表内数字未逐字对照原 PDF 表格的，单独注明"数字待主代理复核"。源码条目标 [核实·源码] 的，是本次用 Read 逐行读过，给出路径与行号。
提示注入检查：本次打开的网页与本地文件中，未见指向代理的指令。

---

### 第一部分 文献卡片

#### S5-01
- 作者：Supun Nakandala, Arun Kumar, Yannis Papakonstantinou
- 题目：Incremental and Approximate Inference for Faster Occlusion-based Deep CNN Explanations（系统名 Krypton）
- 会议/年份：SIGMOD 2019，pp. 1589–1606。期刊扩展版：Nakandala, Nagrecha, Kumar, Papakonstantinou, "Incremental and Approximate Computations for Accelerating Deep CNN Inference", ACM TODS 45(4), 2020。
- URL：https://doi.org/10.1145/3299869.3319874 ；扩展版 https://doi.org/10.1145/3397461 （摘要页 https://par.nsf.gov/biblio/10279997 ）；作者博客 https://adalabucsd.github.io/research-blog/research/2019/06/07/krypton.html
- 核实状态：[核实] 书目（Crossref 元数据）、TODS 版摘要（NSF PAR 摘要页）、作者博客正文。SIGMOD 全文 PDF 两个来源均只取回二进制流，**正文与实验表未读到**。
- 估计对象：归因（遮挡热图）；每个遮挡位置一次前向，即单点干预的逐项精确值。
- 方法：把遮挡分析看作多查询问题，物化原图各层输出，每个遮挡只重算受影响的局部单元（增量视图维护）。另有两个近似优化（projective field thresholding、adaptive drill-down）。
- 代价：仍是每个遮挡位置一次（局部）推理；摘要称精确模式运行时间最多降 5×，近似模式最多降 35×。
- 相对精确真值的精度证据：摘要称增量推理"精确"；博客原话见下。是否逐位相同、浮点差多大，摘要与博客未说明。[推断] 增量重算改变了运算组织方式，一般只能保证实数意义上相同。近似模式的质量数字在正文，未读到。
- 前提假设：卷积的局部性（改动只影响有限的投影域）。Transformer 的全局注意力不满足这一点。
- 对应我们的估计量：全部单 swap 的逐动作精确值（H_w、L_d、R_swap、F 的原料）。对设计的影响：说明"保持精确的复用"在遮挡分析里有先例，但其收益来自局部性；AutoBot/Wayformer 无此结构，只能复用与 agent 无关的子计算（见第二部分）。
- 相关度：B
- 原文引用（博客）："incremental CNN inference, which is exact"

#### S5-02
- 作者：Mathias Parger, Chengcheng Tang, Christopher D. Twigg, Cem Keskin, Robert Wang, Markus Steinberger
- 题目：DeltaCNN: End-to-End CNN Inference of Sparse Frame Differences in Videos
- 会议/年份：CVPR 2022
- URL：https://arxiv.org/abs/2203.03996 ；https://openaccess.thecvf.com/content/CVPR2022/papers/Parger_DeltaCNN_End-to-End_CNN_Inference_of_Sparse_Frame_Differences_in_Videos_CVPR_2022_paper.pdf （后者未打开）
- 核实状态：[核实] arXiv 摘要页（仅摘要）。
- 估计对象：无（推理加速）；输入只有局部变化时的前向输出。
- 方法：只传播帧间差分的稀疏更新，贯穿整个 CNN；无需重训。
- 代价：摘要称相对 cuDNN 稠密基线最多 7× 加速。
- 精度证据：摘要称精度差异"only marginal"，即**不保持精确**（带截断阈值）。具体数字在正文，未读。
- 前提假设：帧间变化稀疏；卷积局部性。
- 对应：无直接对应。作用是划界：差分传播类方法一旦加阈值就是近似，不能用于"exact oracle"。
- 相关度：C
- 原文引用：无（未逐字取到）。

#### S5-03
- 作者：Or Sharir, Anima Anandkumar
- 题目：Incrementally-Computable Neural Networks: Efficient Inference for Dynamic Inputs
- 会议/年份：arXiv 2307.14988（2023）。arXiv 页未列会议；搜索结果里出现 ICML 2023 的 virtual 页面，未打开，性质（主会/研讨会）不明，见 S5_unverified。
- URL：https://arxiv.org/abs/2307.14988
- 核实状态：[核实] arXiv 摘要页（仅摘要）。
- 估计对象：无（推理加速）；输入做原子编辑（替换/插入/删除单个 token）后的前向输出。
- 方法：用向量量化把中间激活离散化，使小的输入改动不向全网传播，从而复用旧值；需要把模型改造成 VQ 版本（摘要用词为 "adapt" OPT-125M）。
- 代价：摘要称处理原子编辑序列时运算量中位数少 12.1×（运算次数口径，非墙钟）。
- 精度证据：摘要称分类精度"comparable"。它对**改造后的模型**是精确的增量算法，对原始冻结模型不是同一个函数。
- 前提假设：可重训/改造模型。
- 对应：不适用——我们的预测器是冻结的，不能改结构。作用是说明：普通 Transformer 改一个 token 后，一层全局注意力之后所有 token 都变，原样复用做不到。
- 相关度：C
- 原文引用："12.1X (median) fewer operations for processing sequences of atomic edits"

#### S5-04
- 作者：Matthew Dutson, Yin Li, Mohit Gupta
- 题目：Eventful Transformers: Leveraging Temporal Redundancy in Vision Transformers
- 会议/年份：ICCV 2023
- URL：https://arxiv.org/abs/2308.13494
- 核实状态：[核实] arXiv 摘要页（仅摘要）。
- 估计对象：无（推理加速）。
- 方法：只重算随时间变化显著的 token，带门控以控制更新 token 数。
- 代价：摘要称计算量降约 2–4×。
- 精度证据：摘要称精度"only minor"下降，即**近似**。
- 前提假设：相邻输入高度冗余；容许误差。
- 对应：无直接对应；与 S5-02 同为"token 级复用必然近似"的反例。
- 相关度：C
- 原文引用：无。

#### S5-05
- 作者：In Gim, Guojun Chen, Seung-seob Lee, Nikhil Sarda, Anurag Khandelwal, Lin Zhong
- 题目：Prompt Cache: Modular Attention Reuse for Low-Latency Inference
- 会议/年份：MLSys 2024（arXiv 页评论："To appear at MLSys 2024"）
- URL：https://arxiv.org/abs/2311.04934
- 核实状态：[核实] arXiv 摘要页（仅摘要）。
- 估计对象：无（推理加速）。
- 方法：把常复用的提示片段的注意力状态预先算好并缓存，跨请求复用；不改模型参数。
- 代价：摘要称首 token 延迟 GPU 约 8×、CPU 约 60× 改善。
- 精度证据：摘要称"maintaining output accuracy"；未说输出逐位相同。[推断] 模块化片段独立编码时，与整段编码并非同一计算。
- 前提假设：因果（自回归）注意力，前缀状态不依赖后文。
- 对应：KV/前缀缓存只在**因果**模型里成立。AutoBot 的社交注意力与 Wayformer 的编码器都是双向/全局的，没有"前缀"；能复用的只有不依赖 agent 的键/值投影（第二部分）。
- 相关度：B
- 原文引用："while maintaining output accuracy"

#### S5-06
- 作者：Fengyuan Liu, Nikhil Kandpal, Colin Raffel
- 题目：AttriBoT: A Bag of Tricks for Efficiently Approximating Leave-One-Out Context Attribution
- 会议/年份：arXiv 2411.15102（v3，2025-03）。正式发表处未在页面上看到，见 S5_unverified。
- URL：https://arxiv.org/abs/2411.15102 ；HTML https://arxiv.org/html/2411.15102
- 核实状态：[核实] arXiv HTML 正文前 100,000 字符（含 §3.1、§3.5、§4.2、图 1 说明）；末尾约 8,000 字符未读。数字待主代理复核。
- 估计对象：归因（逐来源 leave-one-out 的对数似然变化）及其排序。
- 方法：一组技巧。①KV 缓存：算全上下文时缓存各层 key/value，每次 LOO 复用被删来源之前的共享前缀——理论上无损。②小代理模型、③层级归因、④代理模型剪枝——近似。
- 代价：KV 缓存理论上省约一半 FLOPs（§3.1），实测约 1.6×（§4.2.2）。全部技巧合用称 >300×（§4.2.3，HotpotQA 上相对人工标注的 mAP 约降 10%）。
- 相对精确真值的精度证据：**真值是目标模型（Llama 3.1 70B）的精确 LOO**。图 1：8B 代理与 70B 的 LOO 分数 Pearson 0.94，1B 代理 0.88；段落级 LOO 与句级 LOO 之和 R=0.97；8B 取前 10 段时找回 70B 离群来源的 85%（§4.2.1）。KV 缓存"应当无损"，但论文承认实际有小的数值差异。
- 前提假设：因果 Transformer（前缀可复用）；LOO 分数在大小模型间相关。
- 对应：①"精确加速"一支对应我们的缓存设想，且给出一个可引用的事实：即使理论上无损的缓存，实测也有浮点差。②"用精确 LOO 作真值评测廉价估计器"的做法，与路线 A（穷举单 swap 作真值、评测 2–3 个廉价估计器）同构，是直接的先例/竞争对象。它评的是排序与离群点找回，不是 max 的 headroom，也不涉及 argmax 切换的损失。
- 相关度：A
- 原文引用："Approximately half of the FLOPs needed to naïvely compute LOO attributions are redundant."

#### S5-07
- **已并入 S3-01**（同一篇：ContextCite）。S5 流补充的一条实现事实：各次消融前向可以完全并行（附录 C.3），没有做缓存复用。会议已核实为 NeurIPS 2024。

#### S5-08
- 作者：Jiayi Yuan, Hao Li, 等（共 10 人；Rice、UMN、Adobe）
- 题目：Understanding and Mitigating Numerical Sources of Nondeterminism in LLM Inference
- 会议/年份：arXiv 2506.09501（v2，2025-10）。搜索结果中有 neurips.cc 2025 poster/oral 页面，未打开，见 S5_unverified。
- URL：https://arxiv.org/abs/2506.09501 ；HTML https://arxiv.org/html/2506.09501v2
- 核实状态：[核实] arXiv HTML 正文前 100,000 字符（§3、表 3、9、13–16、19–20）。数字待主代理复核；摘要工具指出正文"2.2%"与表 9"5.80%"两处说法不一致，未能判定。
- 估计对象：无；研究的是同一冻结模型在不同批大小、GPU 数、GPU 型号下输出的差异。
- 方法：贪心解码下改变系统配置，量化输出分歧；提出 LayerCast（权重 16 位存储、计算用 FP32）。
- 代价：不适用。
- 精度证据：BF16 下某推理模型准确率波动最多 9%（摘要）。FP32 下跨 12 种配置仍有 0%–30% 的样本输出分歧（表 9，随模型与基准而变）。未报告 FP64。归因于浮点加法不满足结合律、不同核/分块导致求和顺序不同；批大小的具体机理是作者的假设。
- 前提假设：自回归生成会放大早期的 argmax 翻转；我们的模型是单次前向，没有这种放大，分歧率应低得多 [推断]。
- 对应：直接支持"批大小改变 → 浮点结果不同 → 离散 argmax 可翻转"这一链条；影响 Top-1 模态选择与"exact"名称的界定（第三部分）。
- 相关度：B
- 原文引用："smaller batch sizes counter-intuitively produce higher variance in token probabilities"

#### S5-09
- 作者：Roger Girgis, Florian Golemo, Felipe Codevilla, Martin Weiss, Jim Aldon D'Souza, Samira Ebrahimi Kahou, Felix Heide, Christopher Pal
- 题目：Latent Variable Sequential Set Transformers For Joint Multi-Agent Motion Prediction（AutoBots）
- 会议/年份：arXiv 2104.00563（v3，2022-02）；"ICLR 2022" 为 [记忆]（arXiv 页未列）。
- URL：https://arxiv.org/abs/2104.00563
- 核实状态：[核实] arXiv 摘要页（仅摘要）。结构细节以本机 UniTraj 源码为准（第二部分）。
- 估计对象：无（预测器结构）。
- 方法：编码器交替堆叠时间与社交多头自注意力；解码器用可学习种子参数。
- 代价/精度证据：不适用。
- 对应：决定哪些子计算随 agent 变化。
- 相关度：C
- 原文引用：无。

#### S5-10
- 作者：Nigamaa Nayakanti, Rami Al-Rfou, Aurick Zhou, Kratarth Goel, Khaled S. Refaat, Benjamin Sapp
- 题目：Wayformer: Motion Forecasting via Simple & Efficient Attention Networks
- 会议/年份：arXiv 2207.05844（2022-07）；"ICRA 2023" 为 [记忆]（arXiv 页未列）。
- URL：https://arxiv.org/abs/2207.05844
- 核实状态：[核实] arXiv 摘要页（仅摘要）。
- 方法：比较 early / late / hierarchical 融合；摘要称 early fusion 简单且与模态无关；另研究 factorized attention 与 latent query attention。
- 对应：UniTraj 实现采用 early fusion + latent query（Perceiver 式），见第二部分。
- 相关度：C
- 原文引用：无。

#### S5-11
- 作者：Lan Feng, Mohammadhossein Bahari, Kaouther Messaoud Ben Amor, Éloi Zablocki, Matthieu Cord, Alexandre Alahi
- 题目：UniTraj: A Unified Framework for Scalable Vehicle Trajectory Prediction
- 会议/年份：ECCV 2024（arXiv 页评论："Accepted in ECCV 2024"）
- URL：https://arxiv.org/abs/2403.15098
- 核实状态：[核实] arXiv 摘要页（仅摘要）。
- 对应：我们用的代码框架；摘要未列具体模型名，模型细节以源码为准。
- 相关度：C
- 原文引用：无。

**小结（限于本次检索范围）**：保持精确的复用有两类先例——卷积局部性（S5-01）与因果前缀（S5-05、S5-06）。这两个前提 AutoBot 和 Wayformer 都不具备。本次检索范围内未见针对双向/集合式 Transformer 做精确单 token 替换增量推理的工作；见到的 token 级复用（S5-02、03、04）都是近似或需要改模型。

---

### 第二部分 源码判断（UniTraj AutoBot / Wayformer）

读的源码（只读，未改动）：
- AutoBot：`D:\Codex\2026-10-23\task-5\readonly_consumer_binding_20261026\originals\project\unitraj\models\autobot\autobot.py`（全文 517 行）
- Wayformer：`D:\Codex\2026-10-23\task-5\readonly_consumer_binding_20261026\originals\project\unitraj\models\wayformer\wayformer.py`（全文）
- Perceiver 组件：`D:\Codex\2026-10-23\task-5\readonly_selected_model_imports_20261026\originals\unitraj\models\wayformer\wayformer_utils.py`（全文）
- 预处理：`...\readonly_consumer_binding_20261026\originals\project\unitraj\datasets\base_dataset.py`（第 404–460、537–650 行）
- 配置：同目录 `configs\method\autobot.yaml`、`configs\method\wayformer.yaml`、`configs\config.yaml` 第 15–16 行（past_len 21、future_len 60）
注意：这是本机留存的一份源码副本。它是否与服务器上实际训练/评估所用版本逐字一致，本次没有核对。nuPlan 重训时若改过配置（agent 数、道路数、past_len），下面的 token 数要相应调整。

#### 2.1 AutoBotEgo 前向分解 [核实·源码]
配置：hidden 128、编码器 2 层、解码器 2 层、ffn 384、16 头、6 模态（autobot.yaml 3–8 行）；max_num_agents 15、max_num_roads 256、每条 20 点（26–29 行）。

| 子计算 | 行号 | 输入 | 单 agent 槽位替换后 |
|---|---|---|---|
| 取 ego、拼 mask、只取 xy 两维 | 355–369 | obj_trajs[..., :2]、mask、map_polylines[..., :2] | 轻量，重做 |
| ego 再拼到 agent 前面（共 1+15=16 个 token，ego 出现两次） | 308–309 | ego、agents | 重做 |
| agent 线性嵌入 `agents_dynamic_encoder` | 190、311 | 逐 agent 逐时刻 | 逐 token 独立；未变 agent 的值不变 |
| 时间注意力第 1 层 `temporal_attn_fn` | 265–278、314 | 每个 agent 自己的 21 步 | **逐 agent 独立**（位置编码只沿时间，第 223、276 行）；未变 agent 的输出在实数意义上不变 |
| 社交注意力第 1 层 `social_attn_fn` | 280–290、315 | 同一时刻的全部 16 个 agent | 必须重算；此后所有 agent 的表示都变 |
| 时间/社交第 2 层 | 313–315 | 上一层全部输出 | 必须重算 |
| 取 ego 的编码 `ego_soctemp_emb` | 316 | — | 变 |
| 地图编码器 `MapEncoderPts.forward` | 79–102、318 | roads **和** `agents_emb[-1]`（ego 最后一步的编码，作 query，第 94–96 行） | **输出依赖 agent**，不能整体缓存。其中只有 `road_pts_lin(roads)`（91 行）、两个 mask（73–77 行）以及 MHA 内部对 key/value 的线性投影不依赖 agent |
| 解码器：对地图的注意力 + `tx_decoder` | 327–334 | Q（常量）、map_features、context（ego 编码） | 必须重算 |
| 输出头 `output_model` | 150–160、334 | 解码器状态 | 必须重算 |
| 模态概率头 | 337–342 | P（常量）、ego 编码、地图特征 | 必须重算 |

结论：**AutoBot 的地图编码器输出不是只依赖 roads 与 ego 的原始输入**——它用 ego 的社交-时间编码作 query，而该编码经过社交注意力，依赖全部 agent。可缓存的只有：道路点线性嵌入、道路 mask、道路点的 key/value 投影，以及未变 agent 的第 1 层时间注意力。

可缓存比例【估计】：按乘加次数粗算（d=128，16×21 个 agent token，256×20 个道路点，解码 60×6 个 query），编码器约 2.3 亿、地图编码器约 1.9 亿（其中道路点 K/V 投影约 1.7 亿）、解码器约 3.3 亿，合计约 7.5 亿。可缓存 ≈ 道路 K/V 投影 1.7 亿（约 23%）+ 未变 agent 的第 1 层时间注意力约 0.5 亿（约 7%）≈ **约 30%**。这是手算的乘加次数，不是实测；GPU 墙钟比例会不同。即便全部兑现，上限也只是约 1.4× 加速。

代价：要缓存道路 K/V 投影，必须把 `nn.MultiheadAttention`（65、95 行）拆开重写，运算组织方式就与原生 forward 不同，结果只能保证实数意义上相等，不再与原生前向逐位一致 [推断]。

附带发现 [推断，依据源码]：AutoBot 的社交注意力没有槽位位置编码（287–288 行直接送入编码层），所以 ego 的输出在实数意义上与其他 agent 的槽位顺序无关。"把 i 放到最后一个被占用槽位"与放到任何槽位，在 AutoBot 上数学等价（浮点上不保证逐位相同）。Wayformer 不是这样，见下。

#### 2.2 Wayformer 前向分解 [核实·源码]
配置：hidden 256、6 模态、编码器 latent 192、解码器 query 64（wayformer.yaml 7–20 行）；max_num_agents 32、max_num_roads 384、每条 30 点（34–37 行）。`PerceiverEncoder` 构造时只传了通道数（wayformer.py 52–56 行），因此用默认值：1 层交叉注意力、2 个自注意力块、每块 1 层（wayformer_utils.py 555、561–562 行）；yaml 里的 `num_encoder_layers` 没有传进去。解码器 8 层（wayformer_utils.py 699 行默认值）。

| 子计算 | 行号（wayformer.py，除非注明） | 输入 | 单 agent 槽位替换后 |
|---|---|---|---|
| agent 线性嵌入 + SELU | 51、129 | 逐 token，39 维特征 | 逐 token 独立 |
| 加槽位位置嵌入与时间位置嵌入 | 64–72、130–131 | **按槽位** | 删除 o 后，o 之后的 agent 全部前移一格，它们的 token 都变 |
| 道路点线性嵌入 + SELU | 49、132–133 | 只有 roads | **不变，可缓存** |
| 拼接 agent token 与道路 token（early fusion） | 134–136 | — | — |
| 编码器交叉注意力 `cross_attn_1` | utils 674–676 | query 是**可学习 latent（与输入无关）**；key/value 是全部输入 token | 道路 token 的 LayerNorm（utils 321）、k_proj/v_proj（utils 209–210）、与 latent 的点积 logits（utils 246）都不依赖 agent，**可缓存**；softmax（utils 255）跨全部 token 归一化，必须重算 |
| 编码器自注意力 2 块 | utils 677、682–685 | latent | 必须重算 |
| 解码器 8 层（交叉 + 自注意力） | 143；utils 758–768 | latent | 必须重算 |
| 轨迹头、模态概率头 | 145、149、184 | 解码输出 | 必须重算 |

结论：early fusion 使**第一次交叉注意力之后的一切**都依赖 agent token。但第一次交叉注意力的 query 是常量 latent，所以道路 token 的逐 token 计算（嵌入、归一化、K/V 投影、logits）与 agent 完全无关，而道路 token 占输入的绝大多数：384×30 = 11,520 个，对比 agent 的 33×21 = 693 个，约 94%。

可缓存比例【估计】：按乘加次数粗算（d=256），输入 K/V 投影约 16 亿、道路嵌入约 0.85 亿、logits 与加权求和各约 6 亿、latent 侧（MLP + 2 个自注意力块）约 4.4 亿、解码器约 10 亿，合计约 44 亿。
- 只缓存道路 token 的嵌入、K/V 投影和 logits（softmax 与加权求和重算）：约 **49%**。
- 若再把道路部分的未归一化加权和也缓存（代数上可行，等于改写 softmax 的求和方式）：约 **60%**。
- 必须重算的 latent 自注意力、解码器与输出头约占 30%。
同样是手算，不是实测。兑现它要重写 `MultiHeadAttention.forward`，结果与原生前向不逐位一致 [推断]。

#### 2.3 预处理：swap 在哪一步做 [推断，依据源码]
- 所有对象先整体变换到以预测目标（ego）为中心的坐标系，并算好每个对象自己的特征（类型 one-hot、时间嵌入、航向 sin/cos、速度、加速度）：base_dataset.py 544–582 行。这些特征逐对象独立，不依赖其他对象。
- **之后**才按最后一步到中心的距离排序并截取前 `max_num_agents` 个：620–634 行；不足的补零：637–645 行。预测目标的索引被置 0：635 行。
- 地图只依赖中心对象与地图信息：`get_map_data(center_objects, map_infos)`，415–416 行。
- 因此截断外的对象 i，其特征在同一坐标系下已经算出，只是被 Top-K 丢掉。swap 不改变坐标系，也不改变地图张量；不需要为每个动作重跑坐标变换。需要的是在截断前把全部合格对象的 `obj_trajs_data` / `obj_trajs_mask` 留下来（原生代码不保留），然后在张量上做"删除 o、压缩、末位放 i"。每个窗口预处理一次即可。
- 需要留意的两处：①601–606 行先滤掉过去全程无效的对象，N_w 的"合格"口径要与之一致；②配置里 `remove_outliers` 为真时，441–448 行会按"离最近车道 ≥5 m"把 agent 的 mask 清零，而且是在截断**之后**对已选中的槽位做的——若该选项开启，swap 进来的 i 也应过同一规则，否则与原生管线不一致。本次没有核对该选项在我们配置中的取值。
- AutoBot 只用 xy 两维加 mask（autobot.py 363 行）；Wayformer 用全部 39 维（wayformer.py 171 行）。其中第 4 个 one-hot 位标记"是否预测目标"、第 5 位标记 SDC（base_dataset.py 555–556 行），对被换入的 i 这两位按其自身身份取值即可，不需要改写。

#### 2.4 本机找到的实测吞吐
在 `D:\Codex\2026-10-23\task-5` 下用 Grep 搜了 "it/s|s/it|samples/s|throughput|吞吐" 等。找到的都是**训练**吞吐，**没有找到前向推理（eval / 反事实前向）的实测吞吐**。

| 数值 | 含义 | 路径与行号 |
|---|---|---|
| 848.7 样本/秒（去掉前 3 步，含等数据） | AutoBot **训练**步（前向+反向），241 服务器 RTX 5090，torch 2.11.0+cu128 | `D:\Codex\2026-10-23\task-5\cl121_trainspeed_241\REPORT_CL121.md` 第 88、100 行 |
| 计算 0.1218 秒/批（中位数 0.1209），等数据 0.0291 秒/批，等数据占比 0.1926，峰值显存 8,489.5 MiB，124 步 | 同上 | 同文件第 88、95–102 行 |
| 5.86 it/s（123 批/epoch，0:00:22） | AutoBot 训练进度条 | `...\cl117_port_entry\sandbox_log\0011_10.4.42.241\stdout.txt` 第 63 行；`...\0018_10.4.42.241\stdout.txt` 第 28 行 |
| 4.28 it/s（123 批，0:00:30） | 同上，另一次 | `...\cl117_port_entry\sandbox_log\0026_10.4.42.241\stdout.txt` 第 64 行 |
| 对照：seed 1 在 243 上等数据约 0.594 秒/批、计算约 0.381 秒/批 | PROMPT 转述，未重测 | REPORT_CL121.md 第 112 行 |

说明：
- 批大小 128 是推断：15,772 样本 / 123 批 ≈ 128，autobot.yaml 第 21 行 `train_batch_size: 128` [推断]。
- 该测速数据路径含 `unitraj_av2_v1` 与 `train-s02-batch-0001-autobot-full`；是哪个数据集、与评估窗口的 agent/道路规模是否一致，本次没有核对。
- 【估计】只算计算时间：128 / 0.1218 ≈ 1,051 样本/秒（训练步）。纯前向不含反向与优化器，通常更快；把训练吞吐当作前向吞吐的保守下限，则 N_w=40、K=14 的一个窗口 364 次前向约 0.35–0.43 秒；development 上限 146×20 = 2,920 窗 × 364 ≈ 106 万次前向，约 17–21 分钟 GPU 时间。这只在"每窗 N_w 都是 40"的假设下成立，真实 N_w 分布未登记。Wayformer 无实测，不外推。

#### 2.5 对"要不要做缓存"的判断 [推断]
- AutoBot：可缓存约 30%【估计】，上限约 1.4×，且要重写注意力、失去与原生前向的逐位一致。按 2.4 的量级，单 swap 穷举本身只需几十分钟量级的 GPU 时间【估计】，缓存不值得做。
- Wayformer：可缓存约 49%–60%【估计】，上限约 2–2.5×；同样要重写注意力。是否值得取决于 Wayformer 的实测前向吞吐（目前没有）与多 swap 的规模。若做，应登记为"与原生批量前向在容差内一致"的工程优化，并用原生前向在随机子集上复核，而不是把缓存版本直接当 oracle。
- 两个模型都能用、且不改变计算图的省法是**批量前向**：同一窗口的地图张量在批内重复，不需要改模型代码。

---

### 第三部分 批大小与逐位确定性

#### 3.1 来源
| 来源 | 核实 | 内容 |
|---|---|---|
| PyTorch 文档 Numerical accuracy，https://docs.pytorch.org/docs/stable/notes/numerical_accuracy.html （重定向到 /docs/2.15/） | [核实] 正文 | "Batched computations or slice computations" 一节：批量计算不保证与逐元素计算逐位相同。TF32 一节：TF32 只读输入尾数的前 10 位；默认矩阵乘法关闭 TF32、卷积开启。 |
| PyTorch 文档 Reproducibility，https://docs.pytorch.org/docs/stable/notes/randomness.html | [核实] 正文 | 不保证跨版本、跨提交、跨平台完全可复现；CPU 与 GPU 之间也不保证。`torch.use_deterministic_algorithms`、`cudnn.benchmark`、`cudnn.deterministic` 的说明。该页没有谈批大小。 |
| NVIDIA cuBLAS 文档 §2.1.4 Results Reproducibility，https://docs.nvidia.com/cuda/cublas/index.html | [核实] 正文前 100,000 字符 | 同一 toolkit 版本、同架构同 SM 数的 GPU 上，每次运行逐位相同；多 CUDA stream 共用 handle 时例外，可用 `CUBLAS_WORKSPACE_CONFIG=:16:8` 或 `:4096:8` 规避；跨 toolkit 版本不保证。未谈不同问题规模。 |
| PyTorch 论坛，albanD 的回答，https://discuss.pytorch.org/t/why-is-the-output-of-a-linear-layer-different-when-the-batch-size-is-1/93515 | [核实] 帖子正文 | 批大小为 1 会走不同的内部路径，累加顺序不同；这是浮点标准的限制而非 bug，无法关闭。帖中差异量级：逐元素约 1e-7 至 2e-7（float32，768 维线性层）。 |
| PyTorch 论坛，ptrblck 的回答，https://discuss.pytorch.org/t/varying-batch-size-for-pre-trained-model-changes-inference-result-even-in-evaluation-mode/223688 | [核实] 帖子正文 | 批大小变化引起的小数值误差是预期行为；开启确定性模式后，**相同设置（含输入形状）**可得到逐位相同的结果。 |
| PyTorch 论坛，tom 的回答，https://discuss.pytorch.org/t/resnet50-gives-different-outputs-with-respect-to-batch-size/111796 | [核实] 帖子正文 | 批大小会改变计算的组织方式；求和顺序不保证。发帖人报告的绝对差：第 85–99 百分位约 1.55e-6 至 3.81e-6（ResNet50，float32）。 |
| Yuan et al.（S5-08） | [核实] 正文 | 见卡片。 |

原文引用（PyTorch 文档）："is not guaranteed to be bitwise identical"；（albanD）："since floating point accumulation is not associative, you see these kinds of artifacts"。

#### 3.2 回答
1. **把 364 个反事实拼成一个 batch 前向，与逐个前向，结果是否逐位相同？** 不保证，一般应预期不同。依据：PyTorch 文档明确不保证批量与逐元素逐位一致；开发者说明批大小会改变内部算法与累加顺序。同一批大小、同一批内顺序、同一硬件与软件版本、开启确定性设置时，重复运行才可望逐位相同（ptrblck；cuBLAS 文档）。
2. **差异量级**：上述帖子里 float32 的逐元素差在 1e-7 到 4e-6 之间（输出量级约为 1 的情形）。我们的模型没有实测；经过多层注意力后，相对差落在 1e-6 到 1e-5 量级是合理预期【估计】。另有一处会把差异放大几个数量级：`unitraj\train.py` 第 4 行有 `torch.set_float32_matmul_precision('medium')`（路径 `D:\Codex\2026-10-23\task-5\readonly_consumer_binding_20261026\originals\project\unitraj\train.py`）。'medium'/'high' 会在支持的 GPU 上对矩阵乘法启用 TF32 [记忆]；TF32 只用 10 位尾数（文档 [核实]），单次乘法的相对误差约 1e-3 量级 [推断]。评估脚本是否也带这一设置，本次没有核对。
3. **对 Top-1 模态 argmax 的影响** [推断]：J 取概率最高模态的轨迹算 ADE。浮点扰动对轨迹坐标只是 1e-5 米以下的变化，可以忽略；但当最高与次高模态概率之差小于扰动量级时，argmax 可能随批组成翻转，J 随之从 m0 的 ADE 跳到 m1 的 ADE，变化可达米级。这种近平局的窗口-动作对占比多少，没有数据，需要实测。H_w 是逐窗 max，对单个动作的翻转敏感：一个翻转就可能改变 max_a D_w(a)。R_swap 是均值，受影响小。
4. **对"精确 oracle"名称的影响** [推断]：协议里"exact"的含义是穷举了全部合法动作（相对抽样或搜索而言），这一点不受浮点影响。但"每个动作的损失值"只在一个登记了的数值配置下才是确定的。建议在名称的定义里写明："在登记的数值配置（精度、批大小、批内顺序、硬件与库版本、确定性开关）下，对全部合法动作逐一前向"。不建议声称与逐个前向逐位相同。

#### 3.3 可登记的处理办法（建议，[推断]）
1. **固定批形状与批内顺序**：每个窗口的动作按规范顺序（o 升序、再 i 升序）排列；固定块大小 B（例如 128 或 256）；最后一块不足时用 S0 基线样本补满，使每次前向的张量形状相同。S0 基线也在同一协议下前向（放在每窗第一块的第 0 位），D_w(a) 的两项来自同一数值配置。
2. **固定数值配置并登记**：float32、不用 AMP；`torch.set_float32_matmul_precision('highest')`（即关闭 TF32）并登记是否与训练期验证时的设置不同；`torch.use_deterministic_algorithms(True)`、`cudnn.benchmark=False`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`；`model.eval()`（AutoBot 的地图注意力有 dropout 0.3，autobot.py 第 209 行）；登记 GPU 型号、驱动、torch 与 CUDA 版本。源码里 `set_random_seed` 已设 `cudnn.deterministic=True`、`benchmark=False`（`datasets\common_utils.py` 第 250–255 行），但没有调用 `use_deterministic_algorithms`。
3. **重复运行自检**：对一个固定的窗口子集，同一配置跑两遍，核对输出逐位相同；不同则先查原因再用。
4. **近平局标记与容差**：对每个（窗口，动作）记录最高与次高模态概率之差 Δp。登记一个阈值 τ（例如 1e-4，取值应在看 oracle 标签前定下），Δp < τ 的记为"近平局"。报告近平局占比，并报告 H_w 在"近平局动作取 m0 / 取 m1 两种结果的上下界"下的敏感性区间。
5. **float64 复核**：对近平局的动作、以及每窗取到 max 的那个动作，用 float64 重算一次（把模型与输入转成 double；规模小，可在 CPU 上做）。float64 与 float32 的 argmax 不一致的，单列报告。float64 也不是"真值"，只是把扰动量级压到 1e-15 附近。
6. **逐个前向对照（一次性）**：随机抽若干窗口，把批量结果与批大小 1 的结果比较，报告轨迹坐标最大绝对差、模态概率最大绝对差、argmax 不一致的比例。这给出"批量 vs 逐个"差异的实测量级，供写进方法部分。
7. **若启用第二部分的缓存**：缓存版本只作加速，用上面第 6 条同样的办法与原生批量前向对照；登记允许的最大差与 argmax 不一致时的处理（以原生前向为准）。


---

## S6 卡片：轨迹预测与自动驾驶中的 agent 重要性、反事实移除、邻居选择与对抗搜索——搜索代价与精确真值对照

检索日期：2026-11-10。执行：S6 子代理。

**核实方式说明（适用于本文件全部 [核实]）**：本次通过 WebFetch 打开页面，由工具内的小模型按提问抽取内容；本代理没有逐字目视原页面。arXiv PDF 直链返回二进制无法解析，2023 年前的论文改读 ar5iv.labs.arxiv.org（arXiv Labs 的 HTML 渲染）。因此每张卡写明"看的是哪一页、哪一部分"；数字建议主代理在 VERIFY 阶段复核。没打开的信息标 [记忆]，推出来的标 [推断]。

---

### 0. 已有卡片引用表（`..\cl112_lit_review\PAPER_CARDS.md`，不重复做卡）

只列与"高效估计 / 搜索代价 / 穷举对照"有关的条目；一句话均转述自原卡片，本次未重新打开原文（除注明"见补充卡"者）。

| 原编号 | 题目 | 与高效估计/搜索代价相关的一句话（据原卡） |
|---|---|---|
| #1 | Agent Prioritization for Autonomous Navigation | 标签来自规划器活跃约束，按排名分配昂贵处理（K=1…40）；空集插入式黑盒定义只提出、未实证。 |
| #2 | Identifying Driver Interactions via Conditional Behavior Prediction | 用历史可得的互信息近似依赖未来真值的 ΔLL/ΔwADE，是"廉价分数对真值量"的早期对照，非穷举动作真值。 |
| #4 | You Mostly Walk Alone | Shapley 归因（删邻居、随机替换）；计算方式见补充卡 S6-S3。 |
| #5 | Importance is in your attention | nuPlan、LaneGCN：注意力排名第 1 对象与"单删后输出变化"Pearson .477，与"真值误差变化".228（Table 1）；只删排名前 3 及全删，非全部单删。 |
| #6 | CausalAgents | 人工标注因果 agent 后做成组删除；无逐动作搜索，代价是标注而非前向。 |
| #10 | Object Importance Estimation using Counterfactual Reasoning | 逐对象删除 LiDAR 点 + 运动反事实，度量为两次预测之差，未与真值误差穷举对照。 |
| #14 | Scene-Aware Explainable Multimodal Trajectory Prediction | 近似 Shapley，原卡记"未给具体子集采样数"。 |
| #17 | ProxySPEX | 代理模型上做固定基数删除的整数规划；Best-of-5000 随机子集是搜索基线而非穷举（非驾驶领域）。 |
| #18 | Selective Social-Interaction via Individual Importance | §5/Table 2：逐人屏蔽、按真值挑最优（穷举单删 oracle，ADE .376→.314）；学习删除器未兑现（.377）。代价 = 每场景人数次前向。 |
| #19 | RDAR | Attribution 基线做 N+1 次前向（逐个省略 agent 的 JS 散度）；RDAR 一次前向出全部相关度。 |
| #20 | Dynamic Model Selection ... | 三专家 oracle 与 ORR，报告 5 runs 的 95% CI（对象是选专家，不是输入 agent）。 |
| #22 | Super Agents and Confounders | ApproShapley 采样排列；只在 ≤24 agent 场景做；见补充卡 S6-S2。 |
| #34 | PlanT | PlanCNN 逐对象遮蔽量输出 L1 变化（穷举单删，度量为输出敏感性）。 |
| #35 | Self-Supervised Relevance Modelling ... | 逐对象加入空场景得规划 ADE 标签，再蒸馏成 LightGBM（RMSE .5 m、R² .79、.9 ms/对象）——"昂贵干预标签→廉价回归器"的先例。 |
| #46 | PSN Game | 学习剔除博弈参与者以降低求解规模，无随机单删净优势对照。 |
| #47 | Model-aware neighbor selection ... leave-one-agent-out sensitivity distillation | 原卡未读全文；本次打开 Zenodo 记录页，见补充卡 S6-S1。 |
| #54(B) | World Models as Adversaries | 原卡记：tbsim 扩散 100 步、16 rollouts 挑最对抗（候选集 16）。 |
| #82 | AdvDO | 白盒 PGD 30 步，读未来真值；数值优化，非全局穷举最坏。 |
| #84 | Robust Trajectory Prediction against Adversarial Attacks | 20 步 PGD、L∞ .5/1 m；近似最坏搜索。 |
| #85 | Are socially-aware ... really socially-aware? | 每个 agent 轮流作候选、各做 100 步优化；随机高斯扰动对照。 |
| #98(B) | Rethinking Trajectory Forecasting Evaluation | 与 S6-11 同作者同思路（规划代价梯度作敏感度）；原卡仅摘要级。 |

---

### 1. 新卡片

#### S6-01 Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting（项目页与代码库题名为 Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting）

- **作者**：Geonyeong Park; Byounghun Park; Nayoung Kim; Kyungmin Kim; Soonmin Hwang（Hanyang University）。
- **会议/年份**：NeurIPS 2026（poster；项目页写 Evaluations and Datasets Track）。
- **URL**：NeurIPS 页 https://neurips.cc/virtual/2026/poster/139732 ；项目页 https://beyond-accuracy.github.io ；代码 https://github.com/beyond-accuracy/beyond-accuracy ；数据卡 https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores ；OpenReview https://openreview.net/forum?id=7axaNwvSMD （本次被浏览器验证页拦截，未读到）。arXiv：未找到。
- **核实状态**：[核实] NeurIPS 摘要页、项目页、GitHub README、HuggingFace 数据卡。**论文正文与附录未读到**（OpenReview forum 与 pdf 两次均返回验证页）。两处题名不一致，已记入 `S6_unverified.md`。
- **估计对象**：归因/排序（逐 agent 的单删误差变化 Δ_i 及其排名）；另有成组删除检查。
- **方法**：对冻结的 5 个预测器（UniTraj 实现的 AutoBot、Wayformer、MTR，及移植进 UniTraj 的 DeMo、ForecastMAE），逐个屏蔽周围 agent，记 Δ_i = minADE6(删 i) − minADE6(全场景)，均对录制的未来真值计算；再比较跨模型排名、与 CausalAgents 人工标签、与注意力排名的一致性。
- **代价**：每个周围 agent 一次重跑（线性）；数据卡称 agent 进入 UniTraj 的 32 槽输入、按到焦点 agent 的距离排序，每场景至多 31 个周围 agent。AV2 验证 22,979 场景、WOMD v1.1 验证 44,058 场景；数据卡行数 AV2 2,685,450、Waymo 5,573,080（agent×模型行）。README：每模型每数据集 LOO 约 1.4–6.5 小时，单张 RTX A6000。精确前向次数页面未写。
- **相对精确真值的精度证据**：这里精确单删 LOO 本身充当参照。（a）注意力排名对 LOO 排名：4 个可取注意力的模型内 Spearman ρ 为 0.003–0.033（项目页）；（b）按距离或注意力排名与 LOO 的一致度约 0.20、接近随机（项目页，指标名页面未明示）；（c）LOO top-1 与 Monte Carlo Shapley top-1 一致率 AV2 49.4%、Waymo 48.9%，随机水平约 4%，在 2,000 场景子集上做（项目页；Shapley 的排列数未找到——此处 Shapley 自身是近似）；（d）跨模型 LOO 排名平均两两 Spearman ρ：AV2 0.026、Waymo 0.021（数据卡）；（e）稳定性：AV2 上加噪/dropout/注入哑 agent 后与原排名的 ρ 为 0.47/0.57/0.55（项目页）。置信区间或 bootstrap：页面未见。未找到梯度类代理的对照。
- **前提假设**：单窗内确定性前向；单删不含交互项（成组删除仅 top-5/random-5/bottom-5 三种）。
- **对应我们的估计量**：直接对应**删除分量**（同为 UniTraj AutoBot/Wayformer、同按距离截断的槽位、同对真值误差计差），差别是其指标为 minADE6 而非 ego Top-1 ADE(3 s)、数据为 AV2/WOMD 而非 nuPlan、屏蔽而非"压缩补空"。页面未见 swap（截断外补入）、未见逐窗 max 的 H_w、未见 F / F excess。对设计的影响：（i）"注意力/距离不是单删效应的可靠廉价代理"已有同模型证据，路线 A 中若把 attention 当廉价估计器，预期命中率低，应同时登记梯度类与学习类估计器；（ii）其公开的逐场景 LOO 分数可作外部对照；（iii）"用精确 LOO 评测廉价代理"这一做法在删除上已有先例，我们的差异只能落在 swap 动作集、Top-1 指标、H_w 与区间上。
- **相关度**：A（直接竞争/直接可比，限删除分量）。
- **原文引用**："linear-cost intervention"（NeurIPS 摘要页对 LOO 的描述，经工具抽取，未逐字目视）。

#### S6-02 CADET: Physics-Grounded Causal Auditing and Training-Free Deconfounding of End-to-End Driving Planners

- **作者**：Zikun Guo; Yuanyuan Li; Minglan Chen; Jinyou Zhai; Rongjin Zou。
- **会议/年份**：arXiv 预印本，2026-06（未见正式 venue）。检索结果里 PDF 题名为 Physics-Grounded Causal Auditing of End-to-End Driving Planners，HTML v2 题名如上（版本间题名变化，已记入 unverified）。
- **URL**：https://arxiv.org/abs/2606.14438 ；HTML https://arxiv.org/html/2606.14438v2 。
- **核实状态**：[核实] arXiv HTML v2 正文前约 10 万字符（末尾约 9 千字符未读）。
- **估计对象**：归因（逐 agent query 的移除效应）。
- **方法**：对冻结的 SparseDrive 规划器，把一个 agent query 换成基线（均值 query 或空 token），记规划输出的 L2 变化 r_i，并按场景内最大值归一化；再结合物理相关性标出"虚假依赖"的 agent，测试时屏蔽。
- **代价**：骨干、检测、地图输出只算一次并缓存，每个 agent 消融只重跑规划头一次；nuScenes-mini 验证 81 帧共 4016 个 query（约 50 次消融/帧）；只审计检测置信度前 50 且 >0.25 的 agent。
- **相对精确真值的精度证据**：本身就是（被审计集合内的）精确单删；没有把廉价估计器与之对比（文中称 SparseDrive 的融合注意力取不出 softmax 图）。度量是规划输出变化，不是相对未来真值的误差。nuScenes 结果无离散度；合成基准 SpurGen 为 5 个种子均值。未与全部 query 的穷举对比。
- **前提假设**：query 级移除可与上游解耦（缓存的前提）；单删。
- **对应我们的估计量**：删除分量的**精确加速**思路（与 S5 流相关）：不受单个 agent 替换影响的子计算可缓存。对 AutoBot/Wayformer 是否成立取决于地图编码是否与 agent 槽独立 [推断，需 S5 核对源码]。不涉及 H_w 的统计估计。
- **相关度**：B。
- **原文引用**："Per-frame runtime is dominated by the agent ablations (one planning-head pass each)."

#### S6-03 AdvSim: Generating Safety-Critical Scenarios for Self-Driving Vehicles

- **作者**：Jingkang Wang; Ava Pun; James Tu; Sivabalan Manivasagam; Abbas Sadat; Sergio Casas; Mengye Ren; Raquel Urtasun。
- **会议/年份**：CVPR 2021（arXiv 摘要页 comments）。
- **URL**：https://arxiv.org/abs/2101.06549 ；CVF PDF（本次 403，未读）https://openaccess.thecvf.com/content/CVPR2021/papers/Wang_AdvSim_Generating_Safety-Critical_Scenarios_for_Self-Driving_Vehicles_CVPR_2021_paper.pdf 。
- **核实状态**：[核实] arXiv 摘要页；ar5iv HTML 正文与附录 A.2/A.3（Table 2/5/6）。
- **估计对象**：最大值（最坏情况场景；对抗代价的近似最大化）。
- **方法**：把最坏场景生成当作黑盒攻击：对选定 actor 的轨迹（自行车模型的初始状态偏移 + 逐步加速度/曲率变化率）做扰动并重仿真 LiDAR，查询整个自动驾驶栈。
- **代价**：以"查询次数"计。Table 6（P3 规划器）：GA 1600、NES 400、Bandit-TD 100、随机搜索 100、贝叶斯优化 75（其中前 20 次用于初始化 GP）；对应 GPU 小时 1.33/0.33/0.08/0.08/0.06。候选轨迹为每 actor 采样的有限集合（附录 A.2 称 2e5 条）。被扰动 actor 用启发式选"最近的可达 actor"，主实验只扰动 1 辆；Table 5 把扰动数 m 从 1 增到 5，5 s 碰撞率 32.0/33.5/30.6/28.4/26.9%。
- **相对精确真值的精度证据**：**未与穷举真值对比**。只有搜索算法之间的相对比较（Table 6，5 s 碰撞率：原始 8.5%，GA 23.3%，NES 19.1%，Bandit-TD 14.6%，RS 14.7%，BO 28.5%）。引言明说对全部场景穷举不可行。注意：BO 在 Table 6 为 28.5%，在 Table 2/5/7 的同设定为 32.0%，原文内部不一致（见 unverified）。
- **前提假设**：低维扰动空间、代价不光滑（作者据此解释 BO 最有效）；每次查询确定性或近似确定性。
- **对应我们的估计量**：L_d（描述性最坏可达损失）与 H_w 的"预算内搜索"路线 B。可借鉴：按固定查询预算比较 BO/GA/RS，并把预算写进表里；但它不提供与穷举的差距，因此不能给 L_d 的偏差大小，只知道任何未穷举搜索对 max 是**下偏**（低估最坏）[推断]。另一点：它先用启发式把"选哪个 agent"缩到最近者，再在连续空间搜索；我们的问题恰是它跳过的离散选择。
- **相关度**：B。
- **原文引用**："The total query budget for BayesOpt attack is set as 75."

#### S6-04 KING: Generating Safety-Critical Driving Scenarios for Robust Imitation via Kinematics Gradients

- **作者**：Niklas Hanselmann; Katrin Renz; Kashyap Chitta; Apratim Bhattacharyya; Andreas Geiger。
- **会议/年份**：arXiv 2022-04；正式会议 ECCV 2022 [记忆]（摘要页未见 venue 字段）。
- **URL**：https://arxiv.org/abs/2204.13683 。
- **核实状态**：[核实] arXiv 摘要页；ar5iv HTML 正文 §3、§4.2、Table 2。
- **估计对象**：最大值（使被测策略碰撞的对抗场景）。
- **方法**：用可微的运动学自行车模型作 CARLA 动力学的代理，沿"直接路径"反传梯度来扰动背景车的动作序列。
- **代价**：以墙钟预算计——每条路线 180 秒、单 GPU，所有方法同预算（80 条路线约 4 GPU 小时）；KING 每次迭代 1.90 s，随机搜索 1.38 s，CMA-ES 1.40 s。梯度步数未明写。
- **相对精确真值的精度证据**：**未与穷举真值对比**。只有方法间比较（Table 2，1/2/4 个对抗 agent 合计）：碰撞率 KING 82.50%，CMA-ES 68.33%，随机搜索 66.67%，贝叶斯优化 65.00%，SimBA 64.17%，Bandit-TD 29.58%；达到 50% 碰撞率的用时 t50% 为 7.78 / 8.17 / 9.66 / 14.34 / 15.84（Bandit-TD 未达到）。1 个 agent 时 KING 的 t50%（9.98）略差于 CMA-ES（9.34）与随机搜索（9.25）。
- **前提假设**：代价对连续动作可微；代理动力学足够接近。
- **对应我们的估计量**：L_d / H_w 的搜索路线。启示有两条：（i）在同一预算下随机搜索是很强的基线（66.67% 对 82.50%，单 agent 时还略快），所以我们评测任何"聪明搜索"时应登记均匀随机抽样同预算基线；（ii）梯度法依赖连续可微参数化，而 swap 是离散身份替换、Top-1 模态切换处不光滑，不能直接套用 [推断]。
- **相关度**：B。
- **原文引用**："more reliable and requires less optimization time than"（句子后半为黑盒优化方法的引用占位符）。

#### S6-05 Generating Useful Accident-Prone Driving Scenarios via a Learned Traffic Prior（STRIVE）

- **作者**：Davis Rempe; Jonah Philion; Leonidas J. Guibas; Sanja Fidler; Or Litany。
- **会议/年份**：CVPR 2022（arXiv 摘要页标 camera-ready）。
- **URL**：https://arxiv.org/abs/2112.05077 。
- **核实状态**：[核实] arXiv 摘要页；ar5iv HTML 正文与附录 A.2–A.6 的前约 10 万字符（末尾约 3.4 万字符未读）。
- **估计对象**：最大值（诱发规划器碰撞的场景）。
- **方法**：在学到的图式条件 VAE 交通模型的潜空间里，对全部非 ego agent 的潜变量做梯度优化；不预先指定攻击者，由 softmin 权重在优化中浮现"最接近规划器"的 agent 与时刻。
- **代价**：ADAM（lr 0.05）；对抗优化 200 步，初始化优化 175 步，求解优化 200 步（附录 A.2–A.4）；10 个 agent 的场景、规则规划器约 6–7 分钟/场景。先用启发式可行性检查把约 1200 段 8 秒序列筛到不足 500 个再优化（§5/A.5）。对闭环规划器，Bicycle 基线需有限差分梯度，文中称约慢 40 倍。
- **相对精确真值的精度证据**：**未与穷举真值对比**。碰撞率：Replay 规划器 43.7%，规则规划器 27.4%（常规场景 1.2%）（Table 1）；与 Bicycle 基线只在二者都碰撞的场景上比解率 83.5% 对 73.4%（Table 2）。无随机搜索基线（在已读部分）。
- **前提假设**：潜空间光滑、先验把搜索限制在"像真的"轨迹上；可微规划器或可微代理。
- **对应我们的估计量**：L_d 的搜索路线；"预筛选 + 优化"的两段式代价控制可借鉴为"廉价代理预筛 + 精确评估"，但它不报告预筛漏掉了多少真正的最坏情形。
- **相关度**：B。
- **原文引用**："STRIVE does not choose specific adversaries ahead of time"

#### S6-06 On Adversarial Robustness of Trajectory Prediction for Autonomous Vehicles
- **已并入 S4-14**（同一篇：Zhang et al., CVPR 2022）。S6 流补充：PSO 的惯性权重 1.0、加速系数 0.5/0.3；每个数据集随机取 100 个场景；黑盒查询上限约 10×100 = 1000 次为 [推断]。

#### S6-07 CAT: Closed-loop Adversarial Training for Safe End-to-End Driving

- **作者**：Linrui Zhang; Zhenghao Peng; Quanyi Li; Bolei Zhou。
- **会议/年份**：CoRL 2023（PMLR v229，据检索结果；PMLR 页本次未打开）。
- **URL**：https://arxiv.org/abs/2310.12432 ；HTML https://arxiv.org/html/2310.12432 ；PMLR https://proceedings.mlr.press/v229/zhang23g.html 。
- **核实状态**：[核实] arXiv HTML v1 正文 §3.2–3.3、§4.1–4.2、Table 1/3、附录 F。
- **估计对象**：最大值（最可能与 ego 碰撞的对手轨迹），在**有限候选集上取 argmax**。
- **方法**：对手固定为 WOMD 标注的 Object of Interest（每场景 1 个）；用预训练 DenseTNT 生成 M=32 条对手候选轨迹及概率，结合 ego 最近 N=5 次 rollout，用包围盒碰撞检查算后验分数，取最大者；不跑仿真 rollout、不做数值优化。
- **代价**：每场景 0.66±0.09 s（N=1）或 3.34±0.41 s（N=5）；STRIVE 153.10±47.33 s；M2I(adv) 0.41±0.03 s（Table 1，100 个测试场景）。
- **相对精确真值的精度证据**：**未与穷举真值对比**（也未与连续空间最优对比）。攻击成功率（Replay / IDM / 预训练 agent）：CAT(N=5) 91/86/69%，CAT(N=1) 91/71/62%，STRIVE 85/82/66%，M2I(adv) 47/41/19%，原始数据 0/34/14%。在其 32 条候选集内部是穷举的，但候选集本身由生成模型决定。
- **前提假设**：生成模型的 top-M 候选覆盖了有害行为；打分函数可分解。
- **对应我们的估计量**：L_d / H_w 的"候选集 + 廉价打分 + 取最大"路线。它与我们的结构最像：有限离散候选、廉价代理分数、取 argmax；它省掉的是精确评估，因此得到的是代理最优而非真值最优。对我们：若用廉价估计器选 top-m 个 swap 再精确评估，得到的 max 是 H_w 的**下界**（单侧）[推断]，报告时不得用 exact oracle 名称（与协议 §5.1 一致）。
- **相关度**：B。
- **原文引用**："yields a significantly less computational cost in the iterative learning pipeline"

#### S6-08 SEAL: Towards Safe Autonomous Driving via Skill-Enabled Adversary Learning for Closed-Loop Scenario Generation

- **作者**：Benjamin Stoler; Ingrid Navarro; Jonathan Francis; Jean Oh。
- **会议/年份**：arXiv 2409.10320 v3（2025-07）；页面显示稿件 2025-06-28 录用，期刊名页面未写（未核）。
- **URL**：https://arxiv.org/abs/2409.10320 ；HTML https://arxiv.org/html/2409.10320v3 。
- **核实状态**：[核实] arXiv HTML v3 正文 §IV、§VI。
- **估计对象**：最大值（有限候选集上的 argmax，分数由学习网络给出）。
- **方法**：DenseTNT 生成 32 条对手候选；学习的打分网络预测"碰撞接近度"和"ego 行为偏离"，对最近 K=5 次 ego rollout 取平均后选最高者，取代 CAT 的启发式打分。
- **代价**：32 条候选各一次打分网络前向；文中称显著降低运行开销，但未给数字。
- **相对精确真值的精度证据**：**未与穷举真值对比**；无 oracle 上界。只与 CAT、GOOSE 及内部消融比较。
- **前提假设**：打分网络泛化到新场景。
- **对应我们的估计量**：训练标签 → 摊销选择器（与 G_direct 同构：用离线标签训练一个给候选动作打分的网络）。它没有报告"打分器选出的候选在真值下排第几"，这正是我们路线 A 能补的评测 [推断]。
- **相关度**：C。
- **原文引用**："Our full SEAL approach performs best across all settings"

#### S6-09 A First Physical-World Trajectory Prediction Attack via LiDAR-induced Deceptions in Autonomous Driving

- **作者**：Yang Lou; Yi Zhu; Qun Song; Rui Tan; Chunming Qiao; Wei-Bin Lee; Jianping Wang。
- **会议/年份**：USENIX Security 2024（arXiv 摘要页 comments）。
- **URL**：https://arxiv.org/abs/2406.11707 ；HTML https://arxiv.org/html/2406.11707 。
- **核实状态**：[核实] arXiv 摘要页；arXiv HTML v1 正文 §5–§6 的前约 10 万字符（末尾约 3 万字符未读）。
- **估计对象**：最大值（在查询预算内找使预测出错的物体摆放位置）。
- **方法**：两阶段：先用 PGD 在预测模型输入状态上找扰动，再用匈牙利算法把目标扰动匹配到采样的物体位置并局部细化。
- **代价**：以对受害者整栈（检测、跟踪、预测、规划）的查询次数计；默认上限 100 次；扫描到 2000 次。每场景均匀采样 500 个候选位置用于分布研究。
- **相对精确真值的精度证据**：**未与穷举真值对比**；对照是"同查询数的暴力采样"。文中称：400 次查询时碰撞率已超过暴力采样 2000 次（约 5 倍开销差）；100 次查询下危险行为比例高约 12 个百分点；2000 次查询时碰撞率 63%（§6.2；中间值只在 Fig. 5）。100 个 nuScenes 场景。
- **前提假设**：阶段 1 的模型内扰动能被物理摆放近似实现。
- **对应我们的估计量**：L_d 的报告方式——把结果写成"查询数—成功率"曲线并与同预算随机采样对照，可直接用于路线 B 的报告模板。
- **相关度**：C。
- **原文引用**："restricted to a total of 100 queries across all interactions"

#### S6-10 Learning to Evaluate Perception Models Using Planner-Centric Metrics（PKL）

- **作者**：Jonah Philion; Amlan Kar; Sanja Fidler。
- **会议/年份**：CVPR 2020（据 CVF 开放获取 URL，出自检索结果；CVF 页本次未打开）。
- **URL**：https://arxiv.org/abs/2004.08745 ；CVF https://openaccess.thecvf.com/content_CVPR_2020/papers/Philion_Learning_to_Evaluate_Perception_Models_Using_Planner-Centric_Metrics_CVPR_2020_paper.pdf 。
- **核实状态**：[核实] ar5iv HTML 正文 §4.4、§5、Fig. 7、Fig. 12。
- **估计对象**：归因（逐对象重要性 = 删除该对象后规划分布的 KL 变化）。
- **方法**：训练一个规划器，把"完美感知下的规划分布"与"有噪感知下的规划分布"的 KL 作为指标；逐个删除场景中的真值检测框算 PKL 得到每个对象的重要性；另在位置网格上逐点放置假阳性。
- **代价**：每对象一次规划器前向（另加基线一次）[推断：原文未给前向次数]；假阳性为网格点数 × 时间步。
- **相对精确真值的精度证据**：本身是精确单删/单插；没有廉价近似，也没有近似对精确的对照。度量是规划输出分布的变化，不是相对未来真值的误差。
- **前提假设**：单个对象的删除/插入；规划器冻结。
- **对应我们的估计量**：删除分量与"补入"（空位置插入）的早期精确先例，属于背景；不涉及 swap、H_w 或区间。
- **相关度**：B（偏背景）。
- **原文引用**："We remove each ground truth detection from a scene and evaluate the PKL."

#### S6-11 Injecting Planning-Awareness into Prediction and Detection Evaluation

- **作者**：Boris Ivanovic; Marco Pavone。
- **会议/年份**：IEEE Intelligent Vehicles Symposium (IV) 2022（据 NVIDIA 出版页，出自检索结果，本次未打开该页）；arXiv 2021-10。
- **URL**：https://arxiv.org/abs/2110.03270 。
- **核实状态**：[核实] ar5iv HTML 正文 §IV-B、§V-A、§V-B（Fig. 3–9）。
- **估计对象**：归因（ego 规划对每个 agent 预测的一阶敏感度）。
- **方法**：用连续逆最优控制从人类驾驶数据学一个线性规划代价；敏感度 = 该代价对某 agent 预测位置的梯度幅值（自动微分），用它给该 agent 的 ADE/FDE 加权。
- **代价**：一次反向传播得到全部 agent 的梯度 [推断：原文未报告前向/反向次数]。
- **相对精确真值的精度证据**：**未与精确反事实对比**——没有"删除某 agent 后重新规划"的验证。仅有：代价函数重规划与人类轨迹的平均最大 x/y 误差 0.627/0.696 m（仅检测项）与 0.585/0.661 m（含预测项）（§V-B，Fig. 4）；仿真里两条 ADE 0.075/FDE 0.15 相同的预测，梯度幅值分别为 0.90 与 0.21（§V-A，Fig. 3）。
- **前提假设**：代价对预测可微且局部线性近似有意义。
- **对应我们的估计量**：一阶（梯度）廉价估计器的驾驶领域先例，对应路线 A 的候选估计器之一；它没有任何相对精确移除的命中率证据，因此不能作为"梯度近似在本领域够用"的依据。对我们的 Top-1 ADE：模态 argmax 切换处梯度不反映跳变 [推断，需 S4 流的证据支持]。
- **相关度**：B。
- **原文引用**："The gradient magnitudes are a measure of how sensitive the ego-vehicle's plan is"

#### S6-12 Scalable End-to-End Autonomous Vehicle Testing via Rare-event Simulation

- **作者**：Matthew O'Kelly; Aman Sinha; Hongseok Namkoong; John Duchi; Russ Tedrake。
- **会议/年份**：NeurIPS 2018 [记忆]（页面只提到 "NeurIPS supplement"）。
- **URL**：https://arxiv.org/abs/1811.00145 。
- **核实状态**：[核实] ar5iv HTML 正文 §2、§4、Table 1/2。
- **估计对象**：均值型（罕见危险事件概率 p_γ = P0(f(X) ≤ γ)，f 为 rollout 内最小碰撞时间）。
- **方法**：交叉熵法自适应重要性抽样：迭代学习提议分布，再用似然比重加权得到估计。
- **代价**：非视觉策略 K=100 轮 × 每轮 5000 样本（至多 50 万次训练 rollout），估计用 1e5 个样本；视觉策略 20 轮 × 1000；朴素 Monte Carlo 对照 1.3e6 个样本。
- **相对精确真值的精度证据**：与朴素 Monte Carlo 对比（朴素估计是基线，不是独立核实的真值）：Table 1（非视觉，γ=0.14）交叉熵 (19.8±8.88)e-6，朴素 (12.4±3.1)e-6；Table 2（视觉，γ=0.25）(4.52±1.35)e-4 对 (6.75±1.13)e-4；±为标准误，未给正式置信区间。§4 称危险场景数多 3–10 倍、方差降 2–16 倍；摘要称相对朴素 MC 加速 2–20 倍。
- **前提假设**：有可采样的基准分布 P0 及其密度（似然比可算）；事件为阈值型。
- **对应我们的估计量**：R_swap 与总体均值类量（重要性抽样/方差缩减）；对"逐窗极值再取均值"的 H_w 不直接适用。它是驾驶领域里"统计估计 + 标准误"的代表，可能属于 Jerry 所说"统计问题"的一类 [推断]；但其估计对象是概率，不是 oracle headroom。
- **相关度**：B。
- **原文引用**："accelerating system evaluation by 2-20 times over naive Monte Carlo sampling methods"

#### S6-13 Importance Filtering with Risk Models for Complex Driving Situations

- **作者**：Tim Puphal; Raphael Wenzel; Benedict Flade; Malte Probst; Julian Eggert（Honda Research Institute Europe）。
- **会议/年份**：arXiv 2303.06935（2023）；正式 venue 页面未写（未核）。
- **URL**：https://arxiv.org/abs/2303.06935 。
- **核实状态**：[核实] ar5iv HTML 正文。
- **估计对象**：排序/筛选（按碰撞风险阈值过滤 agent）。
- **方法**：比较多种风险模型（当前距离、路径距离、最近相遇、轨迹距离、2D 高斯、生存分析）做 agent 过滤，按阈值而非固定 K。
- **代价**：只给理论复杂度（当前距离 O(1)、最近相遇 O(n)、生存分析 O(k·n²) 等）；无实测运行时间。
- **相对精确真值的精度证据**：**没有真值**——以表现最好的生存分析模型（阈值 1e-25）的过滤结果充当"重要"的参照，ROC 是相对这个代理的一致度；约 500 个合成路口场景（30–100 个 agent）。未与反事实移除或穷举对比。
- **前提假设**：重要性 = 碰撞概率。
- **对应我们的估计量**：无直接对应；作为"用更贵的模型当参照来评测便宜的过滤器"的例子，同时也是反面提醒：参照若本身是代理，结论只是一致度。
- **相关度**：C。
- **原文引用**："the novel trajectory distance balances performance, robustness and efficiency well."

#### S6-14 Surprise Potential as a Measure of Interactivity in Driving Scenarios

- **作者**：Wenhao Ding; Sushant Veer; Karen Leung; Yulong Cao; Marco Pavone。
- **会议/年份**：arXiv 2502.05677 v1（2025-02），未见 venue。
- **URL**：https://arxiv.org/abs/2502.05677 ；HTML https://arxiv.org/html/2502.05677v1 。
- **核实状态**：[核实] arXiv HTML v1 正文。
- **估计对象**：场景级交互性分数（预测分布在反事实扰动前后的距离）。
- **方法**：S(ξ) = D(F(ξ), F∘G(ξ))：F 为预测模型，G 为反事实场景生成器（删除目标 agent 历史 Hist-rmv、用运动基元替换历史 Hist-prim、及若干未来扰动变体），D 为 L2/KL/Wasserstein-2。
- **代价**：未报告模型评估次数；是否对每个 agent 轮流扰动、如何聚合，页面未写清。
- **相对精确真值的精度证据**：未找到近似对精确的对照；度量是预测分布变化，不是相对真值的误差。
- **前提假设**：反事实生成器合理。
- **对应我们的估计量**：与"删除"和"替换历史"的描述性对照相邻；它的 Hist-prim（用数据集里的运动基元替换）与我们的 swap（换入同场景截断外的真实 agent）来源不同。背景。
- **相关度**：C。
- **原文引用**："The surprise potential of a scenario can be likened to potential energy."

---

### 2. 补充卡（已有卡片中原未记录的、与搜索代价/穷举对照有关的事实）

#### S6-S1 补充 #47：Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation

- **作者**：Yang Peisen（Tongji University）——原卡"作者未核"，本次由 Zenodo 记录页读到。
- **类型/年份**：Zenodo **软件**记录，v1，2026-10-09；文件**禁运**至 2027-10-09（记录页称待稿件录用）。不是已核实发表的论文。
- **URL**：https://zenodo.org/records/23266552 （记录页显示 DOI 为 10.5281/zenodo.23266553；原卡用 10.5281/zenodo.23266552——差异见 unverified）。
- **核实状态**：[核实] 仅 Zenodo 记录页的描述文字；全文、代码、数值表均未读（禁运）。以下全部是记录描述的自述，未经独立核对。
- **估计对象**：排序（top-K 邻居选择）与训练标签（LOO 教师 → 学生打分器）。
- **方法（据描述）**：相关度定义为冻结预测器在删除一个 agent 后输出的变化（LOO）；离线 LOO 教师蒸馏成一个 16,832 参数的打分器，用冻结嵌入和成对运动学特征一次前向给候选排序；NGSIM US-101。
- **代价（据描述）**：学生一次前向；LOO 教师代价描述中未写。
- **相对精确真值的精度证据（据描述）**：描述称"对每个种子的 946 个场景做了**穷举子集分析**"，并称建立了"精确 LOO top-K 代理最小化"与排序稳定性，区分学生的排序损失与非加性近似误差；具体数字不可得。结果：相对"末帧车道感知选择"，ADE 改善 0.079 m（max-pool）与 0.401 m（attention pool）；相对"初始帧邻近"，max-pool 学生在验证选出的 K=2 上改善 1.844 m，**95% CI [−1.884, −1.803] m**。自述的局限：saliency 给出相近的 max-pool ADE；用 ADE 训练的打分器可超过学生；inD、rounD 上教师与学生的收益可忽略。
- **前提假设**：LOO 的加性代理（描述自己提到非加性误差）。
- **对应我们的估计量**：训练标签（SR-error / G_direct 的同类：用逐动作 LOO 标签蒸馏选择器）、删除分量、以及"用穷举子集真值检验廉价代理"这一评测思路。这是本次范围内与路线 A **最接近的风险项**：若其穷举子集分析包含替换动作并报告了代理与真值的差距，则与我们的新意②直接重叠。目前只能确认它的置信区间针对的是"学生对邻近基线的 ADE 差"，不是 oracle headroom；数据是 NGSIM 而非 nuPlan；度量是输出变化式的 LOO。
- **相关度**：A（直接竞争的风险项；证据等级低，仅记录描述）。
- **原文引用**：不引用（描述为第三方工具转述，无法保证逐字）。

#### S6-S2 补充 #22：Super Agents and Confounders

- **URL**：https://arxiv.org/html/2604.03463v2 。**核实状态**：[核实] arXiv HTML v2 正文 §III–§V（本次重新打开，只查代价与对照）。
- **新增事实**：（i）§III-A 写明精确 Shapley 需 2^n 次评估；ApproShapley 随机采样一部分特征排列，**采样排列数与每场景模型评估数未报告**；（ii）Table III 注明只分析至多 24 个 agent 的场景，理由是算力；（iii）**没有把 ApproShapley 与精确 Shapley 或 leave-one-out 做数值对比**；（iv）没有用注意力/梯度等廉价归因对 Shapley 的实验对照，只在相关工作里引述；随机基线出现在图中、无数值；（v）只有种子间均值±标准差，无置信区间；（vi）分析的场景数未写明。
- **对我们**：这篇是"事后有益子集"最接近的先例，但它的真值本身是未量化误差的近似；"近似归因相对精确真值的误差"在其中是空白。
- **原文引用**："Computing exact Shapley values is expensive, scaling exponentially with the number of features"

#### S6-S3 补充 #4：You Mostly Walk Alone

- **URL**：https://ar5iv.labs.arxiv.org/html/2110.05304 。**核实状态**：[核实] ar5iv HTML 正文 §2.3、§3.1、§4.1、Appendix B（本次重新打开，只查计算方式）。
- **新增事实**：（i）正文用标准 Shapley 公式（对全部子集求和，Eq. 2），**未说明是精确枚举还是采样**，也未报告模型评估次数；（ii）未见对邻居数量的计算上限说明；（iii）没有近似对精确的对照——Appendix B 比的是两种定义（切边式删除 对 跨场景随机替换的 marginal Shapley），称二者结论一致；（iv）Appendix B 称其做法计算上高效，因为不必对许多替换样本做边缘化。
- **对我们**：不能把该文当作"穷举子集真值"的证据来引用，除非主代理在原 PDF 中另行确认枚举方式。
- **原文引用**："computationally efficient since we do not need to marginalize over many samples"

---

### 3. 对三个问题的回答（只限本次检索范围）

**(1) 是否有工作对"替换输入 agent 集合"做过穷举 oracle？**
本次检索范围内未见对**替换（swap：删一个原生 Top-K 内 agent、换入截断外 agent）**的穷举 oracle。相邻的有三项：#18 逐人**单删**穷举并按真值择优（已有卡）；S6-01 对 5 个模型做了全量**单删** LOO（对真值误差），但页面未见它取逐场景 max 作 oracle headroom；S6-S1（#47，禁运软件记录）自述有"每种子 946 个场景的穷举子集分析"，内容不可读，无法判断是否含替换。对抗/最坏场景类工作（S6-03 至 S6-09、#82/#84/#85）搜索的是连续轨迹扰动或有限候选轨迹，被扰动 agent 多由启发式或数据标注预先指定，没有在离散"选哪个 agent"上穷举。

**(2) 是否有工作用穷举真值评测过廉价的 agent 重要性估计器？**
在**单删**上有，在 swap 上本次范围内未见。S6-01 以精确 LOO 为参照评测注意力与距离排名（模型内 Spearman ρ 0.003–0.033；一致度约 0.20），并报告 LOO top-1 与 Monte Carlo Shapley top-1 的一致率约 49%（Shapley 侧为近似）。#5 报告注意力与单删效应的 Pearson（.477 输出变化、.228 真值误差变化），只删排名前 3。S6-S1 自述区分了学生排序损失与非加性误差，数字不可得。梯度类估计器（S6-11）没有任何对精确移除的验证。对抗搜索类工作只做搜索算法之间的相对比较（如 S6-03 Table 6、S6-04 Table 2）或与同预算随机/暴力采样比较（S6-09），无一与穷举得到的真实最坏值对比。

**(3) 是否有工作对 oracle headroom 给过置信区间？**
本次检索范围内未见。出现过的不确定性表述针对的都是别的量：S6-S1 的 95% CI 是学生对邻近基线的 ADE 差；#20 的 95% CI 是选专家的 ORR（5 次运行）；S6-12 是罕见事件概率的标准误；#22 是种子间标准差。

**附：这些工作控制搜索代价的手段归纳**（均见上列卡片）：固定查询预算并比较黑盒算法（S6-03：75–1600 次）；固定墙钟预算（S6-04：180 s/路线）；固定梯度步数（S6-05：200 步；S6-06：≤100 步；#82：30 步；#84：20 步；#85：100 步）；把搜索限制在生成模型给出的小候选集上并用廉价分数取 argmax（S6-07、S6-08：32 条；#54：16 条）；启发式预先指定被扰动 agent（S6-03 最近者；S6-07 数据集标注）；预筛选场景（S6-05）；缓存不受干预影响的子计算（S6-02）；只在小场景上算（#22：≤24 agent）；蒸馏成一次前向的打分器（#19、#35、S6-08、S6-S1）。


---

## S7 卡片：滚雪球（主代理）

检索日期：2026-11-10。执行：主代理。
做法：对 S1–S6 的 21 篇带 arXiv 号的 A 级文献，用 Semantic Scholar Graph API 公开端点取后向引用（references）与前向引用（citations，每篇至多 1,000 条），按题目关键词筛选后人工挑选，再用 Python `urllib` 直接打开 arXiv 摘要页（部分另开 arXiv HTML 正文做字面匹配）。共两轮；第 2 轮没有新增 A 级文献，按 PROMPT 第 3 节停止。查询明细见 `search_logs\S7.md`。
核实方式：本流的 [核实] 指主代理用脚本取回页面原文并亲自读了摘要（或对正文做了正则字面匹配），不是经小模型转述。"对应到我们"一栏全部是 [推断]。
没有 arXiv 号的两篇 A 级文献（S6-01、S6-S1）无法用同一接口滚雪球，记入 `UNVERIFIED.md`。

---

### S7-01
- 作者：Jenny Y. Huang, David R. Burt, Yunyi Shen, Tin D. Nguyen, Tamara Broderick
- 题目：Approximations to worst-case data dropping: unmasking failure modes
- 出处：arXiv 2408.09008（v1 2024-08-16，现行版 2025-05-30 修订）；正式发表处摘要页未列，未找到
- URL：https://arxiv.org/abs/2408.09008 ；https://arxiv.org/html/2408.09008v3
- 核实状态：[核实] 摘要页全文；HTML v3 的目录与正则匹配（§3 分为 additive / greedy / lower bound 三类近似，§4 列四种失效情形）。正文数值表未读。
- 来源：S3-05（MISS）的后向引用。
- 估计对象：最大值（丢掉一小部分数据点后，分析结论变化最大的那个子集）。
- 方法：在 OLS 线性回归上，系统比较多种"找最坏子集"的近似（加性近似如 AMIP、贪心类、下界类）。
- 代价：未读正文，未找到。
- 相对精确真值的精度证据：摘要结论：在 OLS 这样简单的设定下，许多近似也会检测不到真实存在的非稳健性；在其合成与真实数据的测试里，只有一个简单的递归贪心算法没有在任何测试中失败。数值：未找到（未读表）。真值如何得到（构造性例子还是小规模穷举）未核实。
- 前提假设：OLS；失效来自非加性（离群点、Simpson 悖论、病态设计），与噪声无关。
- 对应到我们：H_w、L_d 在多 swap（r≥2）上的搜索。与 S3-05 一致：按单项效应排序取 top-r 的加性近似没有保证；"做一步、重算、再做一步"的递归贪心是文献里表现最稳的廉价方法，但仍只给下界。会改变的设计点：路线 B 的搜索器首选递归贪心（每层重扫全部单 swap），并在随机校准子集上用穷举量它的缺口。
- 相关度：A
- 原文引用："a simple recursive greedy algorithm is the sole algorithm that does not fail"（摘要）

### S7-02
- 作者：Skyler Wu, Yash Nair, Emmanuel J. Candès
- 题目：Efficient Evaluation of LLM Performance with Statistical Guarantees
- 出处：arXiv 2601.20251（v1 2026-01-28，现行版 2026-10-29 修订）；发表处未找到
- URL：https://arxiv.org/abs/2601.20251 ；https://arxiv.org/html/2601.20251
- 核实状态：[核实] 摘要页全文；HTML 正则匹配（"finite-population" 6 处）。正文未通读。
- 来源：S1-04（Active Statistical Inference）的前向引用。
- 估计对象：均值（有限题库上各模型的准确率），带置信区间。
- 方法：把评测写成**有限总体推断**；用历史数据的贝叶斯因子模型做代理，自适应选题；用 Pro-Active Inference（active inference 的有限总体扩展）保持渐近覆盖率。
- 代价：固定查询预算。
- 相对精确真值的精度证据：摘要：相对强基线，有效样本量最多提高 5 倍，即用至多 1/5 的查询达到均匀抽样的区间宽度。真值为题库全量评测。
- 前提假设：渐近频率覆盖；有历史数据可拟合因子模型。
- 对应到我们：R_swap、F excess 的行期望、以及"在随机窗口子集上精确计算、其余用代理"的总体均值（见报告路线 B）。它是本次检索范围内与"固定有限动作集 + 代理 + 自适应抽精确子集 + 有效区间"最同构的工作。会改变的设计点：若采用非均匀或自适应抽样，估计量与区间应按有限总体版本登记。
- 相关度：A
- 原文引用："We cast benchmarking as finite-population inference"（摘要）

### S7-03
- 作者：Adam Fisch, Daniel Deutsch, Joshua Maynez, Alekh Agarwal, Jonathan Berant, William Cohen, Amir Globerson, Jacob Eisenstein
- 题目：CollabEval: Statistically Efficient Collaborative Model Evaluation via Matrix Completion
- 出处：arXiv 2607.05046（2026-07-06）；发表处未找到
- URL：https://arxiv.org/abs/2607.05046 ；https://arxiv.org/html/2607.05046
- 核实状态：[核实] 摘要页全文；HTML 正则匹配（"control variate" 14 处、"low-rank" 6 处；"up to 30%" 一句）。
- 来源：S1-01、S1-02 的前向引用。
- 估计对象：均值（M×N 的模型×题目分数矩阵里，目标模型的平均分），带置信区间。
- 方法：只观测矩阵的一部分格子；用交叉拟合的低秩矩阵补全给出未观测格子的预测，把预测当控制变量，套用 cross-PPI 得到无偏估计与有效区间。
- 代价：目标模型只标注比例 p 的题目。
- 相对精确真值的精度证据：正文引言：相对经典推断，区间宽度最多缩小 30%。论文称即使矩阵没有低秩结构、补全很差，覆盖率仍然有效（有效性来自控制变量框架，不来自低秩假设）。
- 前提假设：抽样设计已知；区间为渐近。
- 对应到我们：单窗 swap 表 D_w(o,i) 是一张 K×L_w 的矩阵。S2 流留下的缺口（"把 D_w(o,i) 当低秩/可加矩阵，用少量格子恢复"）在这里有了带区间的做法：随机抽格子做精确前向 → 低秩或二因素可加补全 → 作控制变量估计行均值、列均值、R_swap。**它保证的是均值，不是最大格子**；补全后的 argmax 仍只能当候选，精确验证后得到 H_w 的下界。
- 相关度：A
- 原文引用："use the reconstructed values as control variates"（摘要）

### S7-04
- 作者：Luyang Zhang, Jialu Wang
- 题目：When Attribution Patching Lies: Diagnosis and a Second-Order Correction
- 出处：arXiv 2606.09899（v1 2026-06-05，v2 2026-11-05）。S4 流的 `S4_unverified.md` U-01 记它为 "NeurIPS 2026"且只读到摘要；arXiv 摘要页的 comments 只写页数与图数，**会议未在该页核实**。
- URL：https://arxiv.org/abs/2606.09899 ；https://arxiv.org/html/2606.09899
- 核实状态：[核实] 摘要页全文；HTML 正则匹配（"reliability score" 22 处；"2–66×"与 "r = 0.04" 一句）。
- 来源：S4-02、S4-03 的前向引用。
- 估计对象：归因的误差（一阶 patching 估计与精确 activation patching 之差）。
- 方法：把一阶误差的主导项归到下游网络的非线性，而不是被 patch 组件处的局部曲率；给出可靠性分数、误差界，以及只多一次反向的 Hessian-向量积校正。
- 代价：校正版多一次反向。
- 相对精确真值的精度证据：正文：网络级 Hessian 比局部曲率大 2–66 倍，二者相关接近零（r = 0.04）；用局部二阶导做校正会产生超过 750% 的误差。真值是精确 activation patching。
- 前提假设：指标对激活二阶可微。对含 argmax 的指标是否适用，摘要与匹配到的段落未涉及。
- 对应到我们：若把一阶估计器登记为路线 A 的评测对象，可靠性分数是"哪些动作的一阶估计不可信"的现成诊断；但 Top-1 模态切换使 J 不可微，校正的前提不成立 [推断]。
- 相关度：B
- 原文引用：无

### S7-05
- 作者：Sankaran Vaidyanathan, David Arbour, Aaron Mueller, Scott Niekum, David Jensen
- 题目：The Curse of Multiple Mediators: Hidden Interaction Effects in Activation Patching
- 出处：arXiv 2606.27510（2026-06-25）；发表处未找到
- URL：https://arxiv.org/abs/2606.27510
- 核实状态：[核实] 仅摘要页。
- 来源：S4-03、S4-04 的前向引用。
- 估计对象：归因（单组件 patching 效应）及其中混入的交互项。
- 方法：从因果中介分析重新推导 activation patching 的估计对象，指出它含有"该组件的效应依赖其他组件状态"的交互项。
- 相对精确真值的精度证据：摘要称作者给出了证明：交互项随 clean 与 patched 激活之间的距离增大；在 GPT-2 IOI 回路上，条件性重要的组件要么不可见、要么被夸大。数字未找到。
- 对应到我们：多 swap。单 swap 的收益是在"其余槽位取 S0"这一上下文下量的；swap 幅度大（整条历史被替换）时，把单 swap 收益相加来预测联合收益的误差会更大 [推断]。
- 相关度：B
- 原文引用：无

### S7-06
- 作者：Joakim Edin, Casper L. Christensen, Róbert Csordás, Tuukka Ruotsalo, Zhengxuan Wu, Maria Maistro, Jing Huang, Lars Maaløe
- 题目：Correcting Gradient-Based Circuit Localization via Interaction-Aware Backpropagation
- 出处：arXiv 2505.17630（v1 2025-05-23，现行版 2026-06-01 修订）；发表处未找到
- URL：https://arxiv.org/abs/2505.17630
- 核实状态：[核实] 仅摘要页。
- 估计对象：排序（组件重要性）。
- 方法：指出注意力的"自修复"：softmax 重新分配使有影响的注意力分数的梯度消失；在反向传播里显式处理这类交互（GIM）。
- 相对精确真值的精度证据：摘要只有定性表述（在一个机制可解释性基准的回路定位赛道上领先）。数字未找到。
- 对应到我们：一阶估计器的失效模式之一（softmax 饱和/重分配）有了第三处独立来源（另见 S4-02、S4-16）。
- 相关度：C
- 原文引用：无

### S7-07
- 作者：Riccardo Fogliato, Pratik Patil, Mathew Monfort, Pietro Perona
- 题目：A Framework for Efficient Model Evaluation through Stratification, Sampling, and Estimation
- 出处：ECCV 2024（arXiv comments："To appear at ECCV 2024"）；arXiv 2406.07320
- URL：https://arxiv.org/abs/2406.07320
- 核实状态：[核实] 仅摘要页。
- 估计对象：均值（模型准确率）。
- 方法：分层（按"模型表现的预测值"做 k-means）、抽样设计、模型辅助估计量三个部件的组合框架。
- 相对精确真值的精度证据：摘要：相对简单随机抽样，效率增益可达 10 倍。
- 对应到我们：R_swap 等均值量的"分层 + 模型辅助"在计算机视觉评测里的先例；与 S1-05、S1-10 同类。
- 相关度：B
- 原文引用：无

### S7-08
- 作者：Elad Tolochinsky, Yaniv Tenzer, Yaniv Romano
- 题目：Valid Best-Model Identification for LLM Evaluation via Low-Rank Factorization
- 出处：arXiv 2605.10405（2026-05-11）；发表处未找到
- URL：https://arxiv.org/abs/2605.10405
- 核实状态：[核实] 仅摘要页。
- 来源：第 2 轮，S7-02 的前向引用。
- 估计对象：最优臂识别（在固定基准上找平均分最高的模型）。
- 方法：多臂老虎机 + 低秩预测分数；用双稳健估计量把预测当降方差工具，在"自适应选臂 + 题目无放回抽样"下给出有限样本有效的置信区间。
- 相对精确真值的精度证据：摘要未给数字。
- 前提假设：每个臂的值是**对题目取平均**的量，随机性来自抽哪些题。
- 对应到我们：这是"代理 + 最优识别 + 有效区间"三者齐备的工作，但它的臂值是均值。对应到我们的不是单窗内的 H_w，而是"在窗口总体上，哪一条固定规则/策略的平均收益最高"这类跨窗比较 [推断]。说明 best-arm 理论可用的位置在跨窗，不在窗内（与 S2 流的推断一致）。
- 相关度：B
- 原文引用：无

### S7-09
- 作者：Lucas D. Konrad, Nikolas Kuschnig
- 题目：Testing Most Influential Sets
- 出处：ICLR 2026（arXiv comments）；arXiv 2510.20372
- URL：https://arxiv.org/abs/2510.20372
- 核实状态：[核实] 仅摘要页。
- 来源：第 2 轮，S7-01 的前向引用。
- 估计对象：最大值的分布（最有影响子集的影响量在随机抽样下的极值分布）。
- 方法：在线性最小二乘上给出精确影响公式，并推出最大影响的极值分布（Fréchet 或 Gumbel），据此做假设检验。
- 对应到我们："最大值有多大才算异常"的统计问法；仅限线性最小二乘。对我们是背景：它说明对 max 做推断需要参数化的极值理论，没有无假设的做法。
- 相关度：C
- 原文引用：无

### S7-10
- 作者：Lucas D. Konrad, Nikolas Kuschnig
- 题目：Finding Most Influential Sets
- 出处：ICML 2026（arXiv comments）；arXiv 2606.05919
- URL：https://arxiv.org/abs/2606.05919
- 核实状态：[核实] 仅摘要页。
- 估计对象：最大值（大小为 k 的最有影响子集），精确求解。
- 方法：当"去掉一个集合的效应"是线性分式形式时，把 C(n,k) 的搜索化为一串 top-k 问题（Dinkelbach 法），每次迭代 O(n)，可得到全局最优集合。
- 对应到我们：一个"利用结构、不穷举也得到精确最大值"的例子；其结构（线性分式）来自线性估计量，神经网络预测器不具备 [推断]。支持"无结构则只能穷举或给下界"的判断。
- 相关度：C
- 原文引用：无

### S7-11
- 作者：Tamara Broderick, Ryan Giordano, Rachael Meager
- 题目：An Automatic Finite-Sample Robustness Metric: When Can Dropping a Little Data Make a Big Difference?
- 出处：arXiv 2011.14999（v1 2020-11-30，现行版 2023-07-19 修订）；发表处未找到
- URL：https://arxiv.org/abs/2011.14999
- 核实状态：[核实] 仅摘要页。
- 估计对象：最大值（去掉一小部分样本后结论的最大变化），用影响函数的加性近似（AMIP）。
- 相对精确真值的精度证据：摘要称给出了近似性能的有限样本误差界；数字未找到。S7-01 的摘要指出这类加性近似在 OLS 上也会失效。
- 对应到我们："一阶加性近似找最坏子集"的源头工作；与多 swap 的加性搜索同型。背景。
- 相关度：C
- 原文引用：无

### S7-12
- 作者：Max Hamilton, Jinlin Lai, Wenlong Zhao, Subhransu Maji, Daniel Sheldon
- 题目：Active Measurement: Efficient Estimation at Scale
- 出处：NeurIPS 2025（arXiv comments）；arXiv 2507.01372
- URL：https://arxiv.org/abs/2507.01372
- 核实状态：[核实] 仅摘要页。
- 估计对象：总量/均值，带置信区间。
- 方法：模型给每个单元预测值，按重要性抽样选单元做人工标注，得到无偏的蒙特卡洛总量估计；随标注增加迭代改进模型。
- 相对精确真值的精度证据：摘要只有定性表述。
- 对应到我们：与 S1-04、S7-02 同类（重要性抽样 + 代理 + 区间）。背景。
- 相关度：C
- 原文引用：无

### S7-13
- 作者：Abdallah Khemais
- 题目：Cost Accounting for Reactive Computational Graphs: Exhaustive Sweeps, Sequential Mutation, and the Backward-Locality Gap
- 出处：arXiv 2607.18323（v1 2026-07-18，现行版 2026-08-08 修订）；单作者预印本，发表处未找到
- URL：https://arxiv.org/abs/2607.18323
- 核实状态：[核实] 仅摘要页。
- 估计对象：无（穷举式逐点干预的重算代价）。
- 方法：在"只重算被改节点下游锥"的反应式计算图上，推导穷举扫描相对逐次全量重算的总加速比。
- 相对精确真值的精度证据：摘要：加速比不是普适常数；各层代价随深度均匀时为 2，墙钟上限约 1.79。
- 对应到我们：这是对**内部节点**逐点干预的结论。我们的 swap 改的是输入层，下游锥是整个网络，所以这种"只重算下游"的复用对输入层替换没有收益 [推断]；与 S5 流"AutoBot 可缓存约 30%【估计】"的量级相容。
- 相关度：C
- 原文引用：无

---

### 本流小结
- 第 1 轮新增 A 级 3 篇（S7-01、S7-02、S7-03）；第 2 轮（从这 3 篇出发）没有新增 A 级，停止。
- 前向引用里**没有**出现"轨迹预测 / 运动预测 / 驾驶"方向引用 PPI 系列、AtP*、EAP、ContextCite、Datamodels、SPEX、MISS、AttriBoT 来做 agent 替换或 oracle headroom 估计的条目。命中"motion / driving / trajectory"的只有：RDAR（引 AttriBoT，已在 cl112 #19）、CausalManifoldNet（引 ProxySPEX，Pattern Recognition 2026，仅题目，未打开）。这是"本次检索范围内未见"的一条旁证，范围限于 Semantic Scholar 返回的条目（GCG 的引用超过 1,000 条，只取到前 1,000）。
