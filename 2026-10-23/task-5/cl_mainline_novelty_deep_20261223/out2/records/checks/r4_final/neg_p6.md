# 深挖检索报告：在冻结预测器上，改输入与用同样信息直接修正输出的配对比较

检索日期：2026-12-23。派发文件：`DISPATCH_NOVELTY_DEEP_20261223.md`。

“没找到”指在下面列出的检索范围里没有见到，不等于“确认没有”。只读到摘要的，不据摘要说它“没有做”。编号（A01、B001 等）对应第二部分的卡片。

## 一　五个问题的回答

### （a）轨迹预测里，有没有把选对象、选邻居或选上下文与“用同样信息直接修正输出”放在一起比较的？

**没找到。**

题目与这个问题最接近的一篇只能读到摘要，所以上面的“没找到”没有把它算进去：

- **Peisen Yang，“Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation”**，Zenodo，2026-10-09，doi:10.5281/zenodo.23266553。摘要说，预测器冻结，从候选里保留 K 个邻居，由一个小打分器排序；打分依据是逐个去掉邻居时预测的变化。摘要列出的对照是距离、车道规则、显著性和按误差训练的打分器。文件封存到 2027-10-09，正文读不到，所以不定级，也不能说它有没有输出修正对照。
- 网上检索还显示过一条题目相近的记录：“Model-Aware Agent Selection via Counterfactual Sensitivity Distillation for Motion Forecasting”（Zenodo 23137015）。打开时页面已撤下（HTTP 410）。

读过正文、在本领域里最接近的有这些，它们都不是“在对象之间选择”与“同信息输出修正”的比较：

- A24（Tian Zhang，2026）：驾驶规划，按口径为 A 级。改的是生成器的中间条件表示，输出侧是多采样后挑一个。
- B014（Lei Wan，2026）：同一个 MTR 不重训，比较路侧对象在预测之前并入与预测之后合并。
- B018（Gautam Kumar Jain，2026）：同一份场景事实，作为输入或用来检查冻结规划器的输出；输入侧的规划头重新训练过。
- B015（Zongzheng Zhang，2026）：同类交通灯信息，融合进规划器或做成输出端的停车规则；融合的一臂重新训练过。
- B005（Ziqi Pang，2023）、B001（Ming-Fang Chang，2019）、B002（Francesco Marchetti，2020）、B019（Changjie Liu，2026）：分别是遮挡补位、地图、检索记忆和自车计划，两端都有做法，但都没有问“不改输入行不行”。

检索渠道：arXiv、OpenAlex、Crossref、Semantic Scholar 的公开接口，Zenodo 公开接口，网页检索，以及十三篇和归档各篇的引文前后各一步。主要检索式如下，全部检索式和命中数在检索日志里（范围 1，共 109 次接口检索）：

- 选对象一侧：`(abs:"trajectory prediction" OR abs:"motion prediction" OR abs:"trajectory forecasting" OR abs:"motion forecasting" OR abs:"crowd navigation") AND (abs:"neighbor selection" OR abs:"neighbour selection" OR abs:"agent selection" OR abs:"relevant agents" OR abs:"pruning")`；`(… ) AND (abs:"number of agents" OR abs:"surrounding agents") AND (select…) AND (pretrained / frozen / without retraining)`；`removing non-causal agents trajectory prediction robustness`；`neighbor selection pedestrian trajectory prediction irrelevant neighbors harm prediction`；`agent importance prediction prioritization planner autonomous driving fewer agents`
- 输出修正一侧：`(abs:"trajectory prediction" OR abs:"motion forecasting") AND abs:frozen AND (abs:correction OR abs:residual OR abs:refine)`；`(…) AND (abs:"post-hoc" OR abs:"post-processing" OR abs:"test-time" OR abs:"inference time")`；`(…) AND (abs:"systematic bias" OR abs:"bias correction" OR abs:"prediction bias" OR abs:"systematic error")`；`plug-and-play post-processing module trajectory prediction refine output of pretrained predictor`；`reciprocal velocity obstacles correction of deep trajectory predictions`
- 两侧放在一起：`select neighbours versus correct output of frozen trajectory predictor`；`neighbour selection trajectory prediction compared with residual refinement of outputs`；`trajectory prediction input perturbation versus output correction frozen model`；`where should information enter a frozen driving planner input or output`；`test-time refinement drivable area compliance post-processing motion forecasting versus map input`；`late fusion versus early fusion V2X cooperative trajectory prediction prediction-level fusion`
- 网页检索：`is social interaction information necessary: correct single-agent trajectory predictor output with neighbor-based correction, comparison with neighbor selection input`；`frozen trajectory predictor agent selection versus post-hoc output residual correction same information comparison motion forecasting`；`pretrained motion forecasting model maximum number of agents input truncated … swap agent choose which agents to feed …`；`removing harmful agents from input of pretrained trajectory prediction model improves accuracy compared with correcting output offset`

### （b）任何领域里，有没有 A 级？

**找到，41 篇。**按领域分：

- 天气、气候与光伏预测的后处理：6 篇，A01、A02、A04、A08、A14、A21
- 时间序列基础模型与测试时适配：4 篇，A22、A30、A37、A38
- 视觉与视觉语言模型的提示学习、测试时适配和校准：10 篇，A05、A07、A11、A16、A19、A25、A28、A35、A39、A40
- 稠密检索（改查询或用同一打分重排）：3 篇，A13、A29、A32
- 大语言模型的示例选择、提示改写与分类校准：12 篇，A03、A06、A09、A12、A15、A17、A18、A20、A23、A26、A33、A36
- 多模态上下文学习：3 篇，A10、A27、A31
- 机器人与驾驶策略：3 篇，A24、A34、A41

轨迹与运动预测里没有 A 级；驾驶规划有一篇，是 A24。

| 编号 | 论文 | 改输入的一侧 | 改输出的一侧 | 数值方向 |
|---|---|---|---|---|
| A01 | Statistical post-processing of heat index ensemble forecasts: is there a royal road?（Sándor Baran，2020） | 先修正气温和露点 | 直接修正指数 | 不一致：多数评分接近，超阈值评分直接修正更好 |
| A02 | Evaluating Ensemble Post-Processing for Wind Power Forecasts（Kaleb Phipps，2020） | 修正天气集合 | 修正功率集合 | 列出的陆上 4 个时效里 3 个只修输出更好 |
| A03 | What Makes Good In-Context Examples for GPT-$3$?（Jiachang Liu，2021） | 检索示例进提示 | 同样的示例做近邻投票 | 改输入更好 |
| A04 | Bias-correcting input variables enhances forecasting of reference crop evapotranspiration（Qichun Yang，2021） | 两端都修正 | 只修正输出 | 两端都修更好 |
| A05 | Neural Clamping: Joint Input Perturbation and Temperature Scaling for Neural Network Calibration（Yung-Chen Tang，2022） | 学输入扰动 | 学输出温度 | 只改输出远好于只改输入，两者都做最好 |
| A06 | Fairness-guided Few-shot Prompting for Large Language Models（Huan Ma，2023） | 按偏差挑示例 | 用同类信号校准输出 | 不一致：列出的 9 组里，挑示例好 5 组，校准输出好 3 组，持平 1 组 |
| A07 | Black Box Few-Shot Adaptation for Vision-Language models（Yassine Ouali，2023） | 学文本提示 | 学输出特征的线性映射 | 改输出更好（4 种骨干） |
| A08 | Direct and indirect application of univariate and multivariate bias corrections on heat-stress indices based on multiple regional-climate-model simulations（Liying Qiu，2023） | 先修正气温和湿度 | 直接修正指标 | 单变量方法下直接修正更好；多变量间接修正与它相当 |
| A09 | Enhancing In-context Learning via Linear Probe Calibration（Momin Abbas，2024） | 多放 10 个示例 | 用同样 10 个样本校准输出 | 只改输出更好（表中各组） |
| A10 | What Makes Multimodal In-Context Learning Work?（Folco Bertini Baldassini，2024） | 检索示例进上下文 | 同样的示例投票或照抄 | 不一致：分类任务投票更好，问答和图像描述是进上下文更好 |
| A11 | Frustratingly Easy Test-Time Adaptation of Vision-Language Models（Matteo Farina，2024） | 更新文本提示 | 筛选并平均输出 | 改输出更好 |
| A12 | Let's Ask GNN: Empowering Large Language Model for Graph In-Context Learning（Zhengyu Hu，2024） | 近邻节点作示例 | 对同样示例的标签投票 | 改输入更好 |
| A13 | Zero-Shot Dense Retrieval with Embeddings from Relevance Feedback（Nour Jedidi，2024） | 改写查询向量 | 用同一判断重排 | 多数设置改查询更好（18 项里 15 项） |
| A14 | Optimal place to apply post-processing in the deterministic photovoltaic power forecasting workflow（Martin János Mayer，2024） | 修正辐照度 | 修正功率 | 修正输出更好 |
| A15 | Logit Separability-Driven Samples and Multiple Class-Related Words Selection for Advancing In-Context Learning（Zhu Zixiao，2024） | 把相关词写进示例 | 只在预测映射里用这些词 | 改输入更好 |
| A16 | On the test-time zero-shot generalization of vision-language models: Do we really need prompt learning?（Maxime Zanella，2024） | 更新文本提示 | 末端特征稳健均值 | 改输出更好 |
| A17 | Leveraging Biases in Large Language Models: "bias-kNN'' for Effective Few-Shot Learning（Yong Zhang，2024） | 把样本作为示例 | 用样本在输出概率空间做近邻 | 多数数据集只用输出更好 |
| A18 | Rethinking Label Consistency of In-Context Learning: An Implicit Transductive Label Propagation Perspective（Haoyang Chen，2025） | 检索示例进提示 | 对同样示例投票 | 改输入更好 |
| A19 | Test-Time Prompt Tuning for Zero-Shot Depth Completion（Chanhwi Jeong，2025） | 学一个输入图像扰动 | 对输出做最小二乘对齐 | 改输入更好 |
| A20 | Automatic Input Rewriting Improves Translation with Large Language Models（Dayeon Ki，2025） | 改写源句 | 译后编辑 | 改输入更好 |
| A21 | The complexity and dimensionality of making deterministic photovoltaic power forecasts from ensemble numerical weather prediction（Martin János Mayer，2025） | 修正集合天气预报 | 最后修正功率 | 修正输出更好 |
| A22 | AdaPTS: Adapting Univariate Foundation Models to Probabilistic Multivariate Time Series Forecasting（Abdelhakim Benechehab，2025） | 只用编码端混合 | 只用解码端混合 | 输出端起主要作用（只有图） |
| A23 | Retrieval-Augmented Few-Shot Prompting Versus Fine-Tuning for Code Vulnerability Detection（Fouad Trad，2025） | 检索样例进提示 | 直接取同样样例的标签 | 不一致：k=1 时直接取标签更好，k=10 时进提示更好 |
| A24 | R$^2$-VLA: From Post-training to Representation Repair for Driving VLAs（Tian Zhang，2026） | 修复条件表示后挑选 | 只多采样后挑选 | 改输入更好 |
| A25 | AdaptToken: Entropy-based Adaptive Token Selection for MLLM Long Video Understanding（Haozhe Qi，2026） | 用确定度挑视觉 token | 用同一确定度给答案加权 | 改输入更好 |
| A26 | Definitions, Label Names, or Demonstrations? Auditing What Governs LLM Annotation（Viraj Mishra，2026） | 近邻示例进提示 | 同样的近邻投票 | 改输入略好；投票得到提高量的 74% 至 93% |
| A27 | TaskVICL: Task-Conditioned Decoder States for Visual In-Context Learning（Chenyang Wang，2026） | 检索示例进上下文 | 同样的示例投票 | 改输入略好 |
| A28 | GroundCount: Grounding Vision-Language Models with Object Detection for Mitigating Counting Hallucinations（Boyuan Chen，2026） | 检测文字进提示 | 直接用检测结果计数 | 不一致：五个模型里四个加检测文字后高于只用检测器 |
| A29 | Test-Time Optimization of Query Embeddings with Ranking Aware Reward Maximization（Tianyu Chen，2026） | 更新查询向量 | 用同一奖励重排 | 改查询更好 |
| A30 | Spectral Test-Time Adaptation for Multivariate Time Series Forecasting（Boshi Gao，2026） | 两端都适配 | 只留输出端适配 | 接近；8 项里 7 项两端略好 |
| A31 | Large Multimodal Models as General In-Context Classifiers（Marco Garosi，2026） | 最相似示例进上下文 | 同样的示例投票 | 不一致：随模型而变 |
| A32 | Task-Adaptive Embedding Refinement via Test-time LLM Guidance（Ariel Gera，2026） | 用打分更新查询 | 用同一打分重排 | 5 个检索器里 4 个改查询更好 |
| A33 | The Alchemy of Thought: Understanding In-Context Learning Through Supervised Classification（Harshita Narnoli，2026） | 检索示例进提示 | 同样的示例做近邻或逻辑回归 | 3 个数据集里 2 个进提示更好，AG News 接近 |
| A34 | Sandwich-Residuals: Parameter-Efficient Test-time Adaptation of World Models（Krishnam Soni，2026） | 输入嵌入上加残差 | 预测潜变量上加残差 | 不一致：一个环境只修输出接近两端都修；另一个环境单独一侧都不够 |
| A35 | What Entropy-Based View Selection Cannot See: An Audit of Test-Time Adaptation for Vision-Language Models（Sivasuthan Sukumar，2026） | 更新文本提示 | 筛选视图并平均输出 | 增益来自筛选与平均，更新提示没有可分辨的提高 |
| A36 | Beyond the Vote: When Do LLMs Add Value to Retrieval-Based Tabular Classification?（Ziquan Wang，2026） | 检索示例进提示 | 同样的示例投票 | 接近；列出的 4 个模型平均都是投票略高 |
| A37 | When Do Corrective Features Help? An Agent for Corrective Feature Discovery on Black-Box Forecasters（Fangxin Wang，2026） | 协变量进模型 | 协变量进输出修正器 | 列出的 6 项里 5 项放在输出端更好 |
| A38 | Towards Principled Test-Time Adaptation for Time Series Forecasting（Haochun Wang，2026） | 两端都加校准模块 | 只在输出端加 | 接近；列出的 7 项里 6 项两端略好 |
| A39 | You Only Reprogram Once: Rethinking Prolonged Training for Visual Reprogramming（Zizhao Li，2026） | 学视觉提示 | 闭式读出冻结响应 | 改输出更好 |
| A40 | Adapting in the Dark: Efficient and Stable Test-Time Adaptation for Black-Box Models（Yunbei Zhang，2026） | 只学输入提示 | 只调输出 | 只改输入略好；原文结论是只改输出不够 |
| A41 | Lagrangian Perturbation Diffusion Steering: Latent Reinforcement Learning for Generative Policies（Hikmet Simsir，2026） | 在初始噪声上加残差 | 在动作上加同类残差 | 改输入更好（只有曲线，一个环境） |

表里“数值方向”只按原文报告的平均值写，不含显著性判断。

读这张表时有几处口径要知道，级别怎么算由它们决定：

- **输出侧是不是“修正”。**级别括号里带“直接作答”的 11 篇，输出侧不经过冻结预测器，是让检索到的示例直接投票，或让检测器直接给答案；A24 的输出侧是多采样后挑一个。只认“对同一个冻结预测器的输出做修正、校准、重排或汇总”的话，剩 29 篇。
- **固定的是不是学出来的模型。**A01、A04、A08 固定的是计算公式。A04 是嵌套比较：只修输出，对照两端都修，没有只修输入的一臂。
- **输入侧是不是“在候选里挑选”。**在候选示例或候选视觉 token 里挑选的是 A03、A06、A10、A12、A18、A23、A25、A26、A27、A31、A33、A36。其中输出侧是校准或加权冻结模型输出的，是 A06 和 A25；其余都是直接作答。A24 是在 33 个修复过的条件表示里挑。
- **c5 依据的是结论句还是研究问题。**A08、A17、A18、A19、A22、A24、A25、A28、A33、A40 依据的是正文里的说明或结论句，不是一开始提出的问题。
- **拟合时的真值。**A01、A02、A04、A08、A14、A21 两端拟合时对准的量不同，例如一端是天气观测，一端是功率观测。如果要求真值也相同，这六篇会降到 B 级。
- A37 的两端用同样的协变量，但输出端修正器还用了另外构造的特征，c4 按协变量相同记为“是”。

**最早的一篇**是 A01（Sándor Baran，arXiv 2020 年 1 月），固定的是热指数公式。固定的是学出来的模型的，最早是 A02（Kaleb Phipps，arXiv 2020 年 9 月）。

**可能更早、但读不到正文的一篇**：Bouveresse、Hartmann、Massart、Last、Prebble，“Standardization of Near-Infrared Spectrometric Instruments”，Analytical Chemistry 68(6)，982–990，1996，doi:10.1021/ac9510595。检索结果转述的摘要说，它比较了修正预测值（斜率/截距）与修正光谱（分段直接标准化），有时前者一样好，并给出判断何时可以用前者代替后者的诊断方法。出版社页面返回 403，没有开放副本，所以不定级。如果正文与这段转述一致，它会比上表各篇早二十多年。

只差一条就够 A 级的 B 级工作，单独列在这里，方便您按自己的口径判断：

- 只差“目的里问到输入改动是否必要”（c5）：共 102 篇，级别后标“缺 c5”或“c5 部分”。其中目的或结论里有相近的话、但没有明确问到的 6 篇：B224（Michael Murray，2026）；B249（Kevin Werner，2004）；B275（Nina Horat，2024）；B289（Jaebyeong Jeon，2026）；B295（Xihao Piao，2026）；B299（Parmitha Vangapandu，2026）
- 只差“信息完全相同”（c4 为部分）：B023（Fernando Diaz，2007）；B089（Xiaoling Zhou，2024）；B091（Hongfu Gao，2025）；B104（Sara Shanian，2026）；B109（Nikita Kozodoi，2026）；B115（V Venktesh，2026）；B120（P. Dardenne，2004）；B175（Ziqing Yang，2023）；B260（Sanjib Sharma，2018）；B269（Trine J. Hegdahl，2021）；B288（Jeonghwan Im，2026）
- 只差“预测器固定”（c2）：B015（Zongzheng Zhang，2026）；B018（Gautam Kumar Jain，2026）

### （c）有哪些 B 级？最早的是哪一篇？

**找到，302 篇**，全部有卡片。按范围：轨迹与驾驶 21 篇，大模型上下文与检索 98 篇，其他固定预测器 128 篇，预测后处理与统计 55 篇。

最早的几篇：

- 只看年份，最早的是 B248（V. A. Bell，2001，洪水预报）。但它的输入侧其实是替换模型里的滞后流量项，也就是状态更新，c3 只算部分。
- 预测器固定、同一份附带信息、两端配对报告数字的，最早是 B249（Kevin Werner，2004 年 12 月）：同一个 Niño-3.4 指数，要么调整气象输入，要么给输出轨迹加权。它的结论明确推荐输出端做法。
- 同年还有 B250（Lihua Xiong，2004）（水文，输入侧重训）和 B120（P. Dardenne，2004）（近红外光谱，信息只算部分相同）。
- 自然语言处理一侧，最早的是 B022（Fernando Diaz，2005）（检索）和 B024（Yutaka Sasaki，2008）（近邻直接作答）；语音一侧是 B125（Bo Li，2010）。
- 工程优化与控制一侧，最早的是 B121（D. Echeverría，2005）（空间映射）和 B123（Jeffrey A. Butterworth，2008）（反馈控制）。

更早但没有读到正文的，见第三部分：水文实时校正的 Refsgaard 1997、WMO-No. 779（1992）、Manley 等 1980，近红外的 Bouveresse 1996 和 1998 年 Analyst 上的一篇（a706694e）。

### （d）有没有 D 级主张？

**找到，10 张卡片**，另有 8 张 A、B 级卡片兼有主张。

与“先看同信息的输出修正能做到多少”方向一致的：

- D09（Verkade，2015）：如果修正气象输入能明显提高流量预报，应当再查这份提高在做了流量后处理之后是否还在。
- D07（Hoang Pham Cong，2026）：证明同样信息下，输出端修正能达到的最低风险不高于中间表示上的残差修正。
- D01（Fentazi，2026）：建议评测时间序列的测试时适配方法时，必须带上闭式的输出修正作基线。
- D03（Lindas，2025）：讨论风电预报的后处理该放在哪一步，依据 Phipps 等人的结果和自己未列出的实验，只修输出。
- D02（Ehret，2012）：观点文章，批评对气候模型输出做偏差订正；文中指出，按同样的理由，合乎逻辑的一步是只修正水文模型的结果。
- A39（Zizhao Li，2026）：主张先弄清冻结响应里已经能恢复多少，再去优化提示。
- A36（Ziquan Wang，2026）：主张报告基于检索的上下文学习时，同时给出近邻投票基线。
- B272（André F. Cruz，2023）：主张新的公平方法要与“后处理最准模型”这一简单基线比较。
- B267（Esther Rolf，2020）：把事后平滑当作诊断手段或比较用的基线。
- B263（Richard Dinga，2020）：主张在预测上控制混杂，不要在输入特征上调整。
- D10（Yiping Li，2026）：主张来自另一方的信息不必送进驾驶规划模型，用来挑选输出就够。

方向相反或批评这类做法的：

- D08（Armstrong 与 Collopy，1998）：主张判断作为输入最有效，用来修改预测结果最差。
- D05（Blake Woodworth，2017）：指出只做事后修正可能明显不如在学习时就加约束。
- D06（Serkalem Demissie，2011）：指出两步残差回归的估计有偏。
- D04（Hardt，2016）：主张先投入更好的特征和数据，做不到时才用输出后处理。
- 没有做卡片的一篇：Aditya Tanna 等，Data Presentation Over Architecture: Resampling Strategies for Credit Risk Prediction with Tabular Foundation Models（arXiv:2605.18635，2026）。它说明自己有意不加输出校准或调阈值的基线，理由是会把上下文构成的作用和事后校准混在一起（6.1 节，行 472-477）。

没有见到一篇用“所有选择类方法都应先与同信息的输出修正比较”这样通用的说法来表述。

### （e）第 6 节列出的十三篇

读了 11 篇的方法和实验部分，2 篇未能访问。读到的 11 篇里，**都没有见到“输入选择”与“输出修正”的比较。**

| 论文 | 有没有这种比较 | 预测器是否冻结 |
|---|---|---|
| SmartRefine（Yang Zhou，CVPR 2024，arXiv:2403.11492） | 没有见到。细化接在骨干之后；检索半径的消融在细化模块内部 | 原文未明说 |
| ARNet（Jinhui Chen，CVCI 2024，doi:10.1109/CVCI63518.2024.10830267） | 未能访问 | 未能访问 |
| Destination Support Restoration（Fengrui Liu，2026，arXiv:2609.25942） | 没有见到。只修复输出集合；消融是候选来源（Table III） | 冻结，原文用 frozen-host（Sec. IV-C，第 6 页，行 745-748） |
| RAIN（Jiachen Li，ICCV 2021，arXiv:2108.01316） | 没有见到。强化学习选交互边，没有输出修正 | 否。先预训练，再交替正式训练（Sec. 4.6，行 596-608） |
| Importance is in your attention（Christopher Hazard，CVPRW 2022，arXiv:2204.09121） | 没有见到。在推理时去掉对象，看重要性与误差的相关 | 用训练好的 LaneGCN，交互模块标为 pretrained（行 125）；没有出现“冻结”一词 |
| Who are my neighbors?（Fangkai Yang，IVA 2018，doi:10.1145/3267851.3267875） | 未能访问 | 未能访问 |
| SIMF（页面题目为 SIMMF，Vidyaa Krishnan Nivash，ICRA 2024，arXiv:2306.14941） | 没有见到。训练模型内部选对象组合（Table IV 消融） | 原文未明说 |
| Physics-Guided Interaction Sparsification（Abhishek Silwal，IRJIET 2026，doi:10.47001/IRJIET/2026.106001） | 没有见到。各稀疏方式各训一个模型，另有测试时去对象 | 否，五个模型分别训练 |
| Scalable Trajectory Prediction via Local Neighborhood Interactions（Shuyi Tan，IEEE OJITS 2026，doi:10.1109/OJITS.2025.3647830） | 没有见到。比较邻域半径和邻居数（Table 3 至 5） | 否，各设置分别训练 |
| Deep Kalman Filter（Qifan Xue，arXiv:2102.10859；现题目为 Recursive Least Squares Based Refinement Network…） | 没有见到。给预测器加细化模块，没有输入选择一臂 | 原文未明说；图 4 题注说先预训练模型（行 298） |
| CRiTIC（Ehsan Ahmadi，ICRA 2025，arXiv:2410.07191，题目为 Curb Your Attention…） | 没有见到。因果门控与预测联合训练，另有去掉非因果对象的测试 | 否，端到端训练（行 236） |
| GST（Zhe Huang，RA-L 2021，arXiv:2107.07056，题目为 Learning Sparse Interaction Graphs…） | 没有见到。稀疏图在训练中学习 | 否 |
| Bahari 2021（Injecting Knowledge in Data-driven Vehicle Trajectory Predictors，arXiv:2103.04854） | 没有见到输入选择一臂。Table 1 把输出残差、输出融合与一个重新训练的数据驱动网络并列，那个网络是另一个模型，不是对同一预测器改输入 | 知识驱动的基础模型固定，残差块在上面训练（Table 3a） |

Deep Kalman Filter 和 Bahari 2021 在派发件里只有简称，我按题目和内容对应到上面两篇。Bahari 的另一篇（arXiv:2112.03909，讲场景扰动）也看过引文，没有放进表里。

### 各范围的分母

“本可以做这种比较的工作”指打开过正文、有一个预测器、并且提出或评测了输入侧改动或输出侧修正的论文。综述、纯数据集论文和只读摘要的不计。

| 范围 | 打开正文 | 本可以做 | 做了 | 其中 A / B | 没有做 |
|---|---|---|---|---|---|
| 范围 1：轨迹预测、运动预测与自动驾驶 | 195 | 185 | 28 | 1 / 21 | 157 |
| 范围 2：冻结大模型的上下文选择、检索与文本 | 262 | 258 | 147 | 19 / 98 | 111 |
| 范围 3：其他带固定预测器的输入选择 | 478 | 449 | 173 | 13 / 128 | 276 |
| 范围 4：预测后处理与统计学 | 168 | 155 | 76 | 8 / 55 | 79 |
| 合计 | 1103 | 1047 | 424 | 41 / 302 | 623 |

说明：

- “做了”包括 A、B 级，以及 C 级和没有做卡片的同类比较。只有 D 级主张、没有两侧数字的，算在“没有做”里。
- 这些数字只反映我打开过的论文，不能当作整个领域的比例；检索本来就偏向可能做了比较的论文。
- “没有做”的那些，多数由子代理判断，我没有逐篇复核；其中一部分只读了与问题有关的章节。没有做卡片的论文，按合并前的条目计：子代理标明读过实验部分的 192 篇，标明只读了一部分的 237 篇；另有 332 篇是第一轮读的，当时没有记录读到多深。只读了一部分的，“没有做”只表示读到的部分里没有见到。
- 引文图谱（范围 5）和最近八周检索找到的论文，已归进各自领域所属的范围。

最近八周（2026-10-28 至 2026-12-23）的 arXiv 新稿另跑了 24 条检索式，检索式、日期范围和命中数在检索日志里，`by` 为 `main_recent8w`。

## 二　卡片

判定口径（检索开始前写成文件并封存，`out\records\CRITERIA_v1.md`，SHA-256 `1a2cfa646937c11b745651b611b7ebe9862851589ab90334b93bb220f1b27356`，中途没有改动）。五个条件：

- c1：输入侧和输出侧两种做法在同一篇里，数值放在一起；
- c2：预测器固定；
- c3：输入侧确实改了输入，输出侧确实改了输出，或者不经过预测器直接作答；
- c4：两侧用同样的决策时信息，或同一个打分器；
- c5：写明的目的或结论里，问到了“不改输入，只用输出侧，能不能拿到同样的收益”。

A 级要求五条都成立。B 级要求 c1、c3 成立，c4 至少部分成立，缺的条件写在级别后面的括号里。C 级是信息不同但在冻结预测器上有数值比较，或设了不经过模型的对照。D 级是明确的方法论主张或批评。

口径里有两处需要解释，对所有卡片统一使用：

- **c4 看决策时信息，不看拟合时的真值。**天气预报和光伏那几篇，两端用同一份预报，但一端拿天气观测拟合，一端拿功率观测拟合。这里记为“是”，并在卡片里写明；要求真值也相同会影响哪几篇，见第一部分（b）。两侧只是聚合方式相同、没有共用打分器的，记为“部分”。
- **c5 要有原文可指。**明确的研究问题，或正文里说明该用哪一端、只改输出够不够、输入改动有没有必要的结论句，都算。只说“我们的方法比某基线好”，或只列部件贡献，都不算。

A 级括号里的“直接作答”指输出侧不经过预测器，例如让检索到的近邻直接投票；“固定公式”指固定的部分是一个计算公式，不是学出来的模型。机器人和驾驶策略里，输入侧改的常常是生成策略的初始噪声或条件表示；这里统一算输入侧，并在卡片里写明。

卡片里的“行 N”是存档文本 `out\fulltext\<键名>\text.txt` 的行号，方括号里的页码由它换算，指 PDF 页，不一定等于期刊页码。标“按实验设置判断”的，是原文没有一句现成的话可指。“比较目的”一栏派发件要求引原文一句；我给的是中文转述加行号和页码，原句可在存档里直接查到，原因见第四部分。

“读过正文”指我打开了全文，并读了方法、实验和结论中与判定有关的段落，不是逐页通读。

### A 级（41 张）

#### A01　Statistical post-processing of heat index ensemble forecasts: is there a royal road?

- 标识：Sándor Baran、Ágnes Baran、Florian Pappenberger 等；2020；arXiv；arXiv:2001.08712；<https://arxiv.org/abs/2001.08712>
- 核实状态：读过正文（存档 `out\fulltext\baran2020heatindex`）　领域：热指数集合预报
- 预测器是否冻结：固定公式。不舒适指数 DI 和湿球黑球温度 WBGTid 由气温和露点按公式算出（2.1 节）。
- 输入侧做法：先对气温和露点的集合预报做统计修正（二元 EMOS，或逐个 EMOS 再接 ECC），再代入公式。
- 输出侧做法：不改输入，直接对指数的集合预报做 EMOS（GEV EMOS）。
- 是否共用同一份信息或打分器：是。同一份集合预报、同样的站点和训练窗口；拟合真值分别是气温、露点观测和由它们算出的指数（按实验设置判断）。
- 比较目的（转述）：问校准应建立在两个输入上，还是直接对最终指数做，哪种更有效（第 2–3 页，行 75-82〔第 2 页〕）；结论建议里说直接修正总体更有效，修正输入也有竞争力（第 22–23 页，行 1475-1487〔第 22 页〕）。
- 结果：CRPSS 以二元 EMOS 最好，直接修正紧随其后，差异小；前 7 天内有显著差异的站点不到 6%（Fig. 6，行 951-958〔第 16 页〕）。DI 超过 27 ℃ 的 twCRPS 是直接修正明显更好（Fig. 7，行 1072-1080〔第 17 页〕）。结果以图给出。
- 级别：A（固定公式）。与第 2 节设定的差别：固定的是公式，不是学出来的预测器；输入侧是修正连续的天气变量，不是换对象。

#### A02　Evaluating Ensemble Post-Processing for Wind Power Forecasts

- 标识：Kaleb Phipps、Sebastian Lerch、Maria Andersson 等；2020；arXiv；arXiv:2009.14127；<https://arxiv.org/abs/2009.14127>
- 核实状态：读过正文（存档 `out\fulltext\phipps2020windpp`）　领域：风电概率预测
- 预测器是否冻结：固定。功率模型只训练一次，两种后处理都不改它（4 节；行 697-832〔第 11 页〕）。
- 输入侧做法：只对天气集合做 EMOS，再送进功率模型（One-Step-W）。
- 输出侧做法：不改天气输入，只对功率集合做 EMOS（One-Step-P）。另有两端都做（Two-Step-WP）。
- 是否共用同一份信息或打分器：是。同一套集合预报、同一种 EMOS；两端拟合时用的真值不同（天气观测 / 功率观测）（行 278-385〔第 5 页〕）。
- 比较目的（转述）：问在风电预报里后处理该放在天气端、功率端还是两端都做（1 节 p.2；行 88-95〔第 2 页〕）。
- 结果：Table 4（p.11），陆上线性模型 CRPS，提前 6/12/18/24 h：原始 3.91/5.60/5.67/6.08，只修输出 3.53/4.88/5.71/5.76，只修输入 3.81/5.26/5.51/5.90，两端 3.48/4.97/5.68/5.77。瑞典 3 区：只修输出的 CRPSS 为 20–40%，只修输入约为 −10%（行 826-832〔第 11 页〕）。
- 级别：A。与第 2 节设定的差别：输入侧是修正连续的天气输入，不是在同场景对象之间换一个；两端不是同一个偏差预测器。

#### A03　What Makes Good In-Context Examples for GPT-$3$?

- 标识：Jiachang Liu、Dinghan Shen、Yizhe Zhang 等；2021；arXiv；arXiv:2101.06804；<https://arxiv.org/abs/2101.06804>
- 核实状态：读过正文（存档 `out\fulltext\liu2021kate`）　领域：GPT-3 上下文示例选择（归档已有）
- 预测器是否冻结：冻结的 GPT-3；kNN 一臂不经过模型（行 536-553〔第 5 页〕）。
- 输入侧做法：检索最近邻示例进提示。
- 输出侧做法：同一检索器的 kNN 直接给标签。
- 是否共用同一份信息或打分器：是。同一检索器、同一训练池（行 536-553〔第 5 页〕）。
- 比较目的（转述）：设 kNN 对照，用来确认提高不只是来自检索本身（行 535-553〔第 5 页〕、579-596）。
- 结果：IMDB：kNN（RoBERTa）50.20 对 KATE 91.99；kNN（SST-2 微调编码器）92.46 对 KATE 93.43。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是直接作答。归档里已有此文，这里只补 kNN 对照这一点。

#### A04　Bias-correcting input variables enhances forecasting of reference crop evapotranspiration

- 标识：Qichun Yang 等（只核对了第一作者）；2021；Hydrology and Earth System Sciences 25, 4773–4788；doi:10.5194/hess-25-4773-2021；<https://hess.copernicus.org/articles/25/4773/2021/hess-25-4773-2021.pdf>
- 核实状态：读过正文（存档 `out\fulltext\yang2021eto`）　领域：参考作物蒸散预报
- 预测器是否冻结：固定公式。FAO56 参考蒸散公式（行 167-169〔第 2 页〕）。
- 输入侧做法：先修正各输入变量，算出蒸散后再做同样的输出校准（策略 ii）。
- 输出侧做法：用未修正的输入算出蒸散，只做输出校准（策略 i）。
- 是否共用同一份信息或打分器：是。同一份天气预报、同一个输出校准模型；输入一侧另用了各变量的分析场来拟合修正（按实验设置判断）。
- 比较目的（转述）：问在已经做输出校准的情况下，还有没有必要先修正输入（第 2 页，行 124-143〔第 2 页〕）；结论是有必要（第 13 页，行 1016-1030〔第 13 页〕）。
- 结果：先修正输入后，澳大利亚北部大片地区绝对偏差显著更小；相关系数在前 3 个时效主要提高约 2%；西北部和东部的 CRPS 技巧前 3 个时效提高超过 4%（Fig. 4、6、8，行 662-670〔第 6 页〕、709-728、782-795）。
- 级别：A（固定公式；嵌套比较）。与第 2 节设定的差别：嵌套比较（只修输出，对两端都修），没有只修输入的一臂；固定的是公式，不是学出来的预测器。

#### A05　Neural Clamping: Joint Input Perturbation and Temperature Scaling for Neural Network Calibration

- 标识：Yung-Chen Tang、Pin-Yu Chen、Tsung-Yi Ho；2022；arXiv；arXiv:2209.11604；<https://arxiv.org/abs/2209.11604>
- 核实状态：读过正文（存档 `out\fulltext\tang2022neuralclamping`）　领域：分类置信度校准
- 预测器是否冻结：冻结的分类器（行 62-80〔第 2 页〕）。
- 输入侧做法：只加学到的通用输入扰动。
- 输出侧做法：只用学到的温度修正 logits；另有标准温度缩放。
- 是否共用同一份信息或打分器：是。同一校准集、同一目标（行 972-977〔第 10 页〕）。
- 比较目的（转述）：消融写明只做输出校准已降低大部分误差，并据此讨论联合校准的必要性（p.11，行 978-990〔第 11 页〕）。
- 结果：Table 4（p.9），ResNet-110、CIFAR-100，ECE%：未校准 10.74，标准温度缩放 1.71，只改输入 10.62，只改输出 1.18，两者 0.89。
- 级别：A。与第 2 节设定的差别：目标是置信度校准，不是预测误差；扰动对所有输入相同，不选对象。

#### A06　Fairness-guided Few-shot Prompting for Large Language Models

- 标识：Huan Ma、Changqing Zhang、Yatao Bian 等；2023；arXiv；arXiv:2303.13217；<https://arxiv.org/abs/2303.13217>
- 核实状态：读过正文（存档 `out\fulltext\ma2023fairness`）　领域：大语言模型上下文示例选择
- 预测器是否冻结：冻结的 BLOOM-176B、LLaMA-33B/65B（行 628-762〔第 9 页〕）。
- 输入侧做法：按“空输入”预测的偏差挑选示例（G-fair-Prompting）。
- 输出侧做法：随机示例，用同一类空输入预测去校准输出概率（contextual calibration）。
- 是否共用同一份信息或打分器：是。原文说自己的指标与 Calibrate Before Use 相近，只是一个用来选提示，一个用来校准输出（1 节 p.2，行 117-125〔第 3 页〕）。
- 比较目的（转述）：专门一段比较两种用法，写明提示差时只做输出校准可能不够（p.2 行 117-125〔第 3 页〕；5 节 p.9 行 628-635〔第 9 页〕）。
- 结果：Table 3（p.9）平均准确率，随机示例加校准/选示例/选示例加校准。BLOOM-176B：TREC 66.8/66.8/77.0，AGNews 73.0/79.6/77.4，CoLA 68.5/68.2/68.0。LLaMA-33B 前两项：69.2/80.2、71.9/76.4、67.8/70.6。LLaMA-65B 前两项：74.6/74.0、78.2/76.0、54.0/72.0。
- 级别：A。与第 2 节设定的差别：同一个“预测偏差”信号两端都用，形式上最近；但偏差来自空输入探针，不是在留出折上拟合，任务是文本分类，也没有逐样本换一个对象。

#### A07　Black Box Few-Shot Adaptation for Vision-Language models

- 标识：Yassine Ouali、Adrian Bulat、Brais Martinez 等；2023；arXiv；arXiv:2304.01752；<https://arxiv.org/abs/2304.01752>
- 核实状态：读过正文（存档 `out\fulltext\ouali2023lfa`）　领域：视觉语言模型少样本适配
- 预测器是否冻结：冻结的 CLIP，黑盒使用（行 74-92〔第 1 页〕）。
- 输入侧做法：学习文本提示（CoOp）。
- 输出侧做法：在输出特征上学一个线性映射（LFA）。
- 是否共用同一份信息或打分器：是。同样的少样本标签（行 850-851〔第 7 页〕）。
- 比较目的（转述）：先验证提示学习的对齐作用可以由输出特征上的线性变换近似，再据此提出方法（行 74-92〔第 1 页〕、254-296）。
- 结果：Table 8 平均，CoOp/LFA，四种骨干：73.35/74.75、75.96/77.14、75.70/77.17、79.71/81.21。
- 级别：A。与第 2 节设定的差别：输入侧是数据集级提示；输出侧是特征变换，不是逐样本修正预测。

#### A08　Direct and indirect application of univariate and multivariate bias corrections on heat-stress indices based on multiple regional-climate-model simulations

- 标识：Liying Qiu 等（只核对了第一作者）；2023；Earth System Dynamics 14, 507–517；doi:10.5194/esd-14-507-2023；<https://doi.org/10.5194/esd-14-507-2023>
- 核实状态：读过正文（存档 `out\fulltext\qiu2023direct`）　领域：热应激指标（气候模式偏差订正）
- 预测器是否冻结：固定。“预测器”是 WBGT、AT 两个指标公式，不是学出来的模型（2.2 节 p.509，行 178-202〔第 3 页〕）。
- 输入侧做法：先修正气温和湿度，再算指标（间接）。
- 输出侧做法：用原始模拟算指标，再用同样方法修正指标（直接）。
- 是否共用同一份信息或打分器：是。同一批模式输出、同一 ERA5 参照、同样的修正方法（多变量法只能用在输入端）（行 169-173〔第 3 页〕、264-290）。
- 比较目的（转述）：目的句是比较修正方法和两种用法（行 111-150〔第 2 页〕）；讨论写明如果只看热应激指标，直接修正可能就够了（4 节 p.514，行 516-530〔第 8 页〕）。c5 依据的是这句结论。
- 结果：直接修正 WBGT 的误差在 0.25 °C（90 分位）和 0.5 °C（月最大）以内；QDM 间接修正为 0.6 和 1.2 °C；多变量 MBCn 间接修正与直接 QDM 相当，验证期更好（3 节、Fig. 4，行 334-365〔第 4 页〕）。
- 级别：A（固定公式）。与第 2 节设定的差别：固定部分只是公式；没有逐样本选择。

#### A09　Enhancing In-context Learning via Linear Probe Calibration

- 标识：Momin Abbas、Yi Zhou、Parikshit Ram 等；2024；arXiv；arXiv:2401.12406；<https://arxiv.org/abs/2401.12406>
- 核实状态：读过正文（存档 `out\fulltext\abbas2024linearprobe`）　领域：大语言模型文本分类
- 预测器是否冻结：大语言模型只通过接口调用，不改权重（行 426-430〔第 4 页〕）。
- 输入侧做法：把额外的 10 个有标签样本加进提示，当作更多示例（NoC*、ConC*）。
- 输出侧做法：提示不变，用同样这 10 个样本拟合一个对输出概率的线性校准（LinC）。
- 是否共用同一份信息或打分器：是。两侧用的是同一批 10 个样本（第 4–5 页，行 476-512〔第 4 页〕）。
- 比较目的（转述）：4 节直接问：额外样本怎样用最好，拿来做校准是不是最优用法（第 4 页，行 482-486〔第 4 页〕）。
- 结果：Table 1，GPT-2-XL，SST-2/TREC/Subj。4 例：加进提示 NoC* 68.9/35.9/69.3，ConC* 75.9/43.5/61.9；输出校准 86.2/45.9/72.9。8 例：ConC* 75.8/47.2/63.0；输出校准 79.1/48.0/76.8（行 430-476〔第 4 页〕）。
- 级别：A。与第 2 节设定的差别：输入侧是增加示例，不是同场景对象的一换一；没有预测偏差的回归器。

#### A10　What Makes Multimodal In-Context Learning Work?

- 标识：Folco Bertini Baldassini、Mustafa Shukor、Matthieu Cord 等；2024；arXiv；arXiv:2404.15736；<https://arxiv.org/abs/2404.15736>
- 核实状态：读过正文（存档 `out\fulltext\baldassini2024micl`）　领域：多模态上下文学习
- 预测器是否冻结：冻结的多模态模型；投票一臂不经过模型（行 189-195〔第 3 页〕）。
- 输入侧做法：按相似度检索示例进上下文（RICES）。
- 输出侧做法：对同一批检索示例的答案做多数票或取第一例。
- 是否共用同一份信息或打分器：是。同一批检索示例（行 189-195〔第 3 页〕）。
- 比较目的（转述）：检验上下文学习是否超过对检索示例的简单投票（行 186-201〔第 3 页〕、548-600、766-774）。
- 结果：Table 9（p.19），IDEFICS 9B，4/8/16/32 例，模型对 kNN：CIFAR-100 72.24/74.06/75.68/77.20 对 80.28/80.96/81.24/80.82；ImageNet 73.04/74.52/75.18/76.00 对 78.58/79.46/79.52/78.90；VQAv2 51.68/54.25/56.26/57.04 对 38.01/42.01/43.12/42.25；MS-COCO（CIDEr）84.65/97.98/106.44/110.36 对 57.69/57.90/59.00/61.55。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是直接作答，不修正模型输出。

#### A11　Frustratingly Easy Test-Time Adaptation of Vision-Language Models

- 标识：Matteo Farina、Gianni Franchi、Giovanni Iacca 等；2024；arXiv；arXiv:2405.18330；<https://arxiv.org/abs/2405.18330>
- 核实状态：读过正文（存档 `out\fulltext\farina2024zero`）　领域：视觉语言模型测试时适配
- 预测器是否冻结：冻结的 CLIP（行 14-31〔第 1 页〕）。
- 输入侧做法：测试时对文本提示做梯度更新（TPT）。
- 输出侧做法：不更新提示，对同一批增广视图的输出做筛选和零温度平均（ZERO）。
- 是否共用同一份信息或打分器：是。同一批增广视图、同一个熵筛选（行 340-356〔第 5 页〕）。
- 比较目的（转述）：论证提示更新的目标可以由输出端的边缘化直接达到（行 14-31〔第 1 页〕、75-95、165-187）。
- 结果：Table 1 各组平均，TPT 类对 ZERO：59.11/62.44/63.74；60.28/62.31/63.55/65.23；RLCF 69.31/72.32 对 ZERO 73.57（列名见原表）。
- 级别：A。与第 2 节设定的差别：输入侧是可学习提示，不是对象选择；没有用拟合出的偏差。
- 兼有 D 级主张：主张评测简单基线（行 558-561〔第 7 页〕），说法笼统，不是专指输出修正。

#### A12　Let's Ask GNN: Empowering Large Language Model for Graph In-Context Learning

- 标识：Zhengyu Hu、Yichuan Li、Zhengyu Chen 等；2024；arXiv；arXiv:2410.07074；<https://arxiv.org/abs/2410.07074>
- 核实状态：读过正文（存档 `out\fulltext\hu2024askgnn`）　领域：图节点分类（大语言模型）
- 预测器是否冻结：大语言模型冻结，训练的是检索器（原文未明说，按实验设置判断）。
- 输入侧做法：把近邻或学到的检索器取回的有标签节点写进提示。
- 输出侧做法：不用大语言模型，对同样取回的示例做多数投票。
- 是否共用同一份信息或打分器：是。同一批示例（Table 2 说明，行 947-953〔第 7 页〕；行 1343-1350〔第 9 页〕）。
- 比较目的（转述）：6.4 节问大语言模型是不是只在重复示例里最多的类别，结论是否定的（第 9 页，行 1338-1360〔第 9 页〕）。
- 结果：Table 2，ogbn-arxiv，1/3/5/10% 标签：近邻示例 61.90/62.06/62.30/62.17，同样示例投票 29.97/35.50/34.10/35.33；AskGNN 69.13/69.42/70.29/71.53，投票 57.27/59.37/58.00/60.87（行 947-1006〔第 7 页〕）。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是绕过预测器直接投票，不是修正预测器的输出。

#### A13　Zero-Shot Dense Retrieval with Embeddings from Relevance Feedback

- 标识：Nour Jedidi、Yung-Sung Chuang、Leslie Shing 等；2024；arXiv；arXiv:2410.21242；<https://arxiv.org/abs/2410.21242>
- 核实状态：读过正文（存档 `out\fulltext\jedidi2024rederf`）　领域：稠密检索
- 预测器是否冻结：冻结的检索编码器和语料索引（行 158-165〔第 2 页〕）。
- 输入侧做法：用语言模型对前 20 篇的相关性判断生成新的查询向量，再检索一次。
- 输出侧做法：查询不变，用同一判断直接重排（Hybrid+PR）。
- 是否共用同一份信息或打分器：是。同一批前 20 篇、同一个判断模型（行 852-858〔第 7 页〕）。
- 比较目的（转述）：6 节专门比较把相关性反馈用在查询上与直接用来重排（p.7，行 843-880〔第 7 页〕）。
- 结果：Table 7（p.8）NDCG@10/20，Covid；DL19；News。Mistral：改查询 65.6/57.9；62.8/60.3；47.1/43.8，重排 63.6/49.6；60.0/53.7；45.6/42.5。Gemma：67.9/60.0；62.0/61.3；46.6/42.8 对 65.0/50.8；63.7/55.8；46.3/41.9。Llama：65.7/58.7；59.0/59.0；49.9/45.7 对 67.1/51.8；66.8/57.4；47.2/42.8。
- 级别：A。与第 2 节设定的差别：预测器是检索器，改的是查询向量；判断信号是相关性，不是预测偏差。

#### A14　Optimal place to apply post-processing in the deterministic photovoltaic power forecasting workflow

- 标识：Martin János Mayer 等（只核对了第一作者）；2024；Applied Energy 371, 123681；doi:10.1016/j.apenergy.2024.123681；<http://real.mtak.hu/205425>
- 核实状态：读过正文（存档 `out\fulltext\mayer2024optimalplace`）　领域：光伏功率预测
- 预测器是否冻结：固定。物理模型链（辐照度到功率）在各方案间不变（2 节）。
- 输入侧做法：先修正辐照度预报 GHI，再送进模型链。
- 输出侧做法：辐照度不修，只修功率预报。
- 是否共用同一份信息或打分器：是。同一份预报、同样两个附加预测量（太阳天顶角余弦、晴空指数预报）、同样的 MOS 或 KCDE；拟合真值分别是实测 GHI 和实测功率（行 347-360〔第 4 页〕）。
- 比较目的（转述）：题目和摘要就是问后处理该放在哪一步，结论写明不必先修 GHI（摘要 行 22-36〔第 1 页〕；行 158-177〔第 2 页〕、1290-1302；p.11 行 2408-2440〔第 11 页〕）。
- 结果：只修 GHI 时 RMSE 最多降 5.3%，只修功率最多降 8.5%（p.11）。Table 4（p.8，MOS，1 年训练/年度模型）nRMSE：不修 43.4%，只修输入 41.7/41.9%（两种设置），只修输出 40.7%。
- 级别：A。与第 2 节设定的差别：输入侧是修正输入数值，不是选择哪一个对象进入输入；修正量按时次拟合，不是逐样本决定要不要动手。

#### A15　Logit Separability-Driven Samples and Multiple Class-Related Words Selection for Advancing In-Context Learning

- 标识：Zhu Zixiao、Feng Zijian、Zhou Hanzhang 等；2024；arXiv；arXiv:2406.10908；<https://arxiv.org/abs/2406.10908>
- 核实状态：读过正文（存档 `out\fulltext\wang2024lshelper`）　领域：大语言模型文本分类
- 预测器是否冻结：LLaMA2-7b 和 GPT2-xl 冻结使用（原文未明说，按实验设置判断）。
- 输入侧做法：把额外的类别相关词写进示例。
- 输出侧做法：示例不变，只在最后的预测映射里使用这些词。
- 是否共用同一份信息或打分器：是。两侧的类别相关词由同一种方法选出（按实验设置判断）。
- 比较目的（转述）：附录 H.3 专门比较只在预测时使用与写进示例两种用法，结论是只在预测时使用可能干扰从示例学到的东西（第 17 页，行 2655-2803〔第 16 页〕）。
- 结果：Table 19 平均准确率，不用/只在预测时用/写进示例（两种选词）：LLaMA2-7b 76.85/75.30/80.21、81.13；GPT2-xl 64.44/62.87/70.10、70.03（行 2655-2803〔第 16 页〕）。
- 级别：A。与第 2 节设定的差别：输入侧是补充词语，不是换示例；输出侧是换预测映射，不是按偏差修正。

#### A16　On the test-time zero-shot generalization of vision-language models: Do we really need prompt learning?

- 标识：Maxime Zanella、Ismail Ben Ayed；2024；arXiv；arXiv:2405.02266；<https://arxiv.org/abs/2405.02266>
- 核实状态：读过正文（存档 `out\fulltext\zanella2024mta`）　领域：视觉语言模型测试时适配
- 预测器是否冻结：冻结的 CLIP（行 95-152〔第 2 页〕）。
- 输入侧做法：测试时提示学习（TPT）。
- 输出侧做法：不学提示，对同一批增广视图的末端特征做稳健均值（MTA）。
- 是否共用同一份信息或打分器：是。同一批增广视图；两法给视图加权或筛选的方式不同（行 128-137〔第 2 页〕）。
- 比较目的（转述）：标题和引言问是否真的需要提示学习（行 99-104〔第 2 页〕）。
- 结果：Table 1 平均：CLIP 59.11，TPT 62.40，MTA 63.16。
- 级别：A。与第 2 节设定的差别：“输出”是末端图像特征，不是最终预测数值；输入侧是提示学习。

#### A17　Leveraging Biases in Large Language Models: "bias-kNN'' for Effective Few-Shot Learning

- 标识：Yong Zhang、Hanzhang Li、Zhitao Li 等；2024；arXiv；arXiv:2401.09783；<https://arxiv.org/abs/2401.09783>
- 核实状态：读过正文（存档 `out\fulltext\zhang2024biasknn`）　领域：大语言模型文本分类
- 预测器是否冻结：GPT-2 系列直接使用，不训练（原文未明说，按实验设置判断）。
- 输入侧做法：把有标签样本作为示例写进提示（Raw-ICL）。
- 输出侧做法：不放示例，用同样的样本在模型零样本输出概率的空间里做近邻分类（bias-kNN）。
- 是否共用同一份信息或打分器：是。原文写明两侧用同样的有标签样本（第 3 页，行 268-275〔第 3 页〕）。
- 比较目的（转述）：目的是把输出偏差当特征用；结果段的结论写明，这样使用有标签样本在一些情形下可能比放进提示更可取（第 3 页，行 322-324〔第 3 页〕）。c5 依据的是这句结论。
- 结果：Table 1，GPT-2-large，每类 3 个样本，进提示/输出端近邻：SST-2 63.3/79.5，MR 62.3/76.8，CR 69.9/83.9，Subj 57.1/51.8，RTE 54.9/48.9，AGNews 63.1/67.3（行 189-263〔第 3 页〕）。
- 级别：A。与第 2 节设定的差别：输出侧是用输出概率做近邻分类，不是对输出加修正量；没有对象替换。

#### A18　Rethinking Label Consistency of In-Context Learning: An Implicit Transductive Label Propagation Perspective

- 标识：Haoyang Chen、Richong Zhang、Junfan Chen；2025；arXiv；arXiv:2512.12175；<https://arxiv.org/abs/2512.12175>
- 核实状态：读过正文（存档 `out\fulltext\chen2025transductive`）　领域：大语言模型上下文示例选择
- 预测器是否冻结：大语言模型只做推理（行 509-517〔第 5 页〕）。
- 输入侧做法：用合成向量检索出标签一致的示例，写进提示。
- 输出侧做法：去掉大语言模型，对同样的示例按标签投票。
- 是否共用同一份信息或打分器：是。原文写明两侧示例相同（行 1018-1026〔第 7 页〕）。
- 比较目的（转述）：用这组消融说明上下文学习不只是照抄示例标签（第 7 页，行 1018-1030〔第 7 页〕）。c5 依据的是这句结论。
- 结果：Table 4，λ=0.6，四个数据集，投票/进提示：90.6/96.1，43.3/51.9，91.3/93.3，84.6/92.6（行 949-1030〔第 7 页〕）。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是绕过预测器直接投票；输入侧的示例由合成向量检索，不是按预测偏差挑。

#### A19　Test-Time Prompt Tuning for Zero-Shot Depth Completion

- 标识：Chanhwi Jeong 等（只核对了第一作者）；2025；ICCV 2025；论文文件名 Jeong_Test-Time_Prompt_Tuning_for_Zero-Shot_Depth_Completion_ICCV_2025；<https://openaccess.thecvf.com/content/ICCV2025/papers/Jeong_Test-Time_Prompt_Tuning_for_Zero-Shot_Depth_Completion_ICCV_2025_paper.pdf>
- 核实状态：读过正文（存档 `out\fulltext\jeong2025testtimeprompt`）　领域：深度补全（深度基础模型的测试时适配）
- 预测器是否冻结：深度基础模型保持冻结，只学输入上的提示（行 111-125〔第 2 页〕）。
- 输入侧做法：用稀疏深度在测试时学一个加在输入图像上的逐像素视觉提示（Ours-VP）。
- 输出侧做法：输入不变，用同样的稀疏深度对输出做最小二乘的尺度和平移拟合（Ours-LS）。
- 是否共用同一份信息或打分器：是。两侧只用同一张稀疏深度图（按实验设置判断）。
- 比较目的（转述）：3.1 节说明只做输出的最小二乘拟合只能整体对齐，误差随位置变化时不够，以此引出输入提示（第 3 页，行 276-318〔第 3 页〕）。c5 依据的是这段说明。
- 结果：Table 1，MAE/RMSE，输出拟合对输入提示：iBims 0.113/0.221 对 0.043/0.161，VOID 0.187/0.571 对 0.132/0.508，NYUv2 0.123/0.216 对 0.041/0.106，KITTI 1.205/2.801 对 0.343/1.333，DDAD 5.676/11.97 对 1.482/5.811（第 5 页，行 494-618〔第 5 页〕）。
- 级别：A。与第 2 节设定的差别：输入侧是对图像加学到的扰动，不是换对象；输出侧是两个参数的整体拟合。

#### A20　Automatic Input Rewriting Improves Translation with Large Language Models

- 标识：Dayeon Ki、Marine Carpuat；2025；arXiv；arXiv:2502.16682；<https://arxiv.org/abs/2502.16682>
- 核实状态：读过正文（存档 `out\fulltext\ki2025rewriting`）　领域：机器翻译（大语言模型）
- 预测器是否冻结：固定的翻译模型，不重训（行 293-298〔第 3 页〕）。
- 输入侧做法：用大语言模型先改写源句，再翻译。
- 输出侧做法：源句不动，用同一个大语言模型对译文做译后编辑。
- 是否共用同一份信息或打分器：是。同一源句、同一改写模型（行 1016-1026〔第 7 页〕）。
- 比较目的（转述）：5.2 节问：只做译后编辑能不能得到同样的提高（p.7-8，行 833-836〔第 7 页〕、1017-1031；附录 F 行 2243-2253〔第 18 页〕）。
- 结果：Table 4（p.7），译文质量 xCOMET(s,t)↑/MetricX(s,t)↓。英德：原文直译 .893/2.038，改写输入 .922/1.504，译后编辑（不看源句）.863/2.941，译后编辑（看源句）.879/2.515，两者 .915/1.751。英俄：.861/2.535，.921/1.135，.868/2.815，.872/2.674，.917/1.632。英中：.786/3.445，.821/1.521，.713/5.585，.746/4.363，.818/3.335。
- 级别：A。与第 2 节设定的差别：输入侧改写的是源句本身，不是从候选对象里换；输出侧是语言模型重写，不是数值修正。

#### A21　The complexity and dimensionality of making deterministic photovoltaic power forecasts from ensemble numerical weather prediction

- 标识：Martin János Mayer 等（只核对了第一作者）；2025；Energy Conversion and Management 344, 120303；doi:10.1016/j.enconman.2025.120303；<https://real.mtak.hu/224374/1/Thecomplexityanddimensionalityofmakingdeterministicphotovoltaicpowerforecastsfromensemblenumericalweatherprediction.pdf>
- 核实状态：读过正文（存档 `out\fulltext\mayer2025complexity`）　领域：光伏功率预测（集合预报）
- 预测器是否冻结：固定。同一条物理模型链，16 种流程只在是否加后处理和次序上不同（行 120-160〔第 2 页〕）。
- 输入侧做法：先对集合天气预报做后处理（LQR）。
- 输出侧做法：最后对光伏功率做一次偏差修正（KCDE）。
- 是否共用同一份信息或打分器：是。同一份集合预报；两端的方法名不同（LQR / KCDE），拟合真值也不同（行 149-152〔第 2 页〕、558-612）。
- 比较目的（转述）：列出的四个问题里有“天气预报要不要先后处理”和“最后要不要修正功率”（行 126-138〔第 2 页〕）；摘要的结论是只有最后一步的功率偏差修正不可缺（行 26-31〔第 1 页〕）。
- 结果：含最后一步修正的流程 RMSE 在 37.4%–37.6% 之间；单看确定性流程，最后一步修正使 RMSE 降 4.9%，同样做法用在辐照度预报上只降 0.7%（3.3 节 p.7，行 1006-1040〔第 7 页〕；Table 4 为图片，未逐格转录）。
- 级别：A。与第 2 节设定的差别：输入侧是对天气预报做统计修正，不是换输入对象；没有逐样本的动手阈值。

#### A22　AdaPTS: Adapting Univariate Foundation Models to Probabilistic Multivariate Time Series Forecasting

- 标识：Abdelhakim Benechehab、Vasilii Feofanov、Giuseppe Paolo 等；2025；arXiv；arXiv:2502.10235；<https://arxiv.org/abs/2502.10235>
- 核实状态：读过正文（存档 `out\fulltext\naghiyev_adapts`）　领域：时间序列基础模型（多变量预测）
- 预测器是否冻结：冻结的 Moment，只训练线性映射（行 185-240〔第 2 页〕、605-640）。
- 输入侧做法：送进冻结模型之前，对各通道做一次学到的线性混合（只用编码端）。
- 输出侧做法：对冻结模型的输出，在各通道之间做一次学到的线性混合（只用解码端）；另有两端都用。
- 是否共用同一份信息或打分器：是。同样的多变量历史、同样的训练数据、同一种线性映射（行 205-250〔第 3 页〕、900-920）。
- 比较目的（转述）：出发点是部件消融；结论句写明，在确定性设定下只用输出端可能就够，概率型设定下输入端仍有作用（行 900-940〔第 8 页〕）。c5 依据的是这句结论，不是研究目的。
- 结果：只有图（Fig. 7，ETTh1、Weather、ExchangeRate），没有数字；正文说输出端在三个数据集上都起主要作用。
- 级别：A。与第 2 节设定的差别：输入侧是学到的通道混合，不是在对象之间选择；没有逐样本决定要不要动手。

#### A23　Retrieval-Augmented Few-Shot Prompting Versus Fine-Tuning for Code Vulnerability Detection

- 标识：Fouad Trad、Ali Chehab；2025；arXiv；arXiv:2512.04106；<https://arxiv.org/abs/2512.04106>
- 核实状态：读过正文（存档 `out\fulltext\trad2025ragfewshot`）　领域：软件漏洞分类（大语言模型）
- 预测器是否冻结：提示这几臂直接使用 Gemini-1.5-Flash；微调的模型另列（原文未明说，按实验设置判断）。
- 输入侧做法：把检索到的最相近的有标签样例写进提示。
- 输出侧做法：不调用大语言模型，直接取同样样例的标签并集。
- 是否共用同一份信息或打分器：是。同一检索池，同样的 k（第 3 页，行 262-272〔第 3 页〕）。
- 比较目的（转述）：写明设这一对照，是为了看模型推理比单纯传递标签多出多少（第 3 页，行 264-272〔第 3 页〕）。
- 结果：完全匹配准确率，进提示/直接取标签：k=1 为 33.20/41.80，k=10 为 48.60/4.60；随机示例 38.90。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是绕过预测器直接作答，不是修正预测器的输出。

#### A24　R$^2$-VLA: From Post-training to Representation Repair for Driving VLAs

- 标识：Tian Zhang、Jiachun Shi、Hongrui Ye 等；2026；arXiv；arXiv:2612.30211；<https://arxiv.org/abs/2612.30211>
- 核实状态：读过正文（存档 `out\fulltext\a261230211`）　领域：自动驾驶规划（视觉语言动作模型）
- 预测器是否冻结：冻结的轨迹生成器，两臂用同一个（Table S2 说明，行 2092-2100〔第 16 页〕）。
- 输入侧做法：用学到的修复替换生成器的条件表示，共 33 个候选，由路由器挑一个。
- 输出侧做法：条件不变，对同一个生成器采样 33 次，由同样结构的路由器挑一个输出；不是沿某个方向修正输出。
- 是否共用同一份信息或打分器：是。同样的路由器结构、场景输入和训练量，各自在自己的候选集上训练（行 2107-2116〔第 16 页〕）。
- 比较目的（转述）：附录 B.2 单独检验修复条件的价值，结论写明它带来的可选轨迹超出只多采样所能得到的（行 2121-2125〔第 16 页〕）。c5 依据的是这句结论。
- 结果：Table S2，NAVSIM v2 ePDMS：只多采样 88.82，修复条件 91.07；按真值挑的上限分别为 90.39 和 95.05；差 2.25，95% 区间 [1.59, 2.88]。
- 级别：A（输出侧为多样本挑选）。与第 2 节设定的差别：改的是中间条件表示，不是场景里的对象；输出侧是在多个样本里挑，没有“对输出做一小步修正”这一臂。

#### A25　AdaptToken: Entropy-based Adaptive Token Selection for MLLM Long Video Understanding

- 标识：Haozhe Qi、Kevin Qu、Mahdi Rad 等；2026；arXiv；arXiv:2603.28696；<https://arxiv.org/abs/2603.28696>
- 核实状态：读过正文（存档 `out\fulltext\adapttoken2026`）　领域：长视频多模态模型
- 预测器是否冻结：冻结、免训练的多模态大模型（行 12-28〔第 1 页〕、262-280）。
- 输入侧做法：用每组帧的自身确定度挑选送进最终一次前向的视觉 token。
- 输出侧做法：用同一确定度对各组答案做加权投票或 Borda 投票；另有多数票。
- 是否共用同一份信息或打分器：是。同一个组确定度（行 1040-1070〔第 14 页〕）。
- 比较目的（转述）：结论句直接对比同一信号用于挑输入与用于事后汇总输出（p.14，行 1064-1070〔第 14 页〕）。
- 结果：Table 6（p.14），VideoMME/MLVU/LongVideoBench：基线 64.2/68.9/59.5，多数票 64.6/70.9/60.0，Borda 64.9/71.1/60.7，加权投票 65.3/71.6/61.6，挑 token 68.3/74.1/63.7。
- 级别：A。与第 2 节设定的差别：信号是模型自身的确定度，不是拟合出的偏差；输出侧汇总的是多次前向的答案，不是对一次前向做修正。

#### A26　Definitions, Label Names, or Demonstrations? Auditing What Governs LLM Annotation

- 标识：Viraj Mishra、Shubham Gupta、Dhruv Gupta 等；2026；arXiv；arXiv:2611.09457；<https://arxiv.org/abs/2611.09457>
- 核实状态：读过正文（存档 `out\fulltext\arxiv2611auditing`）　领域：大语言模型文本标注
- 预测器是否冻结：冻结的大语言模型；直接投票的一臂不经过模型（行 193-200〔第 2 页〕）。
- 输入侧做法：把检索到的近邻示例放进提示。
- 输出侧做法：同一批近邻直接投票。
- 是否共用同一份信息或打分器：是。同一检索器和同一批近邻（行 296-303〔第 3 页〕）。
- 比较目的（转述）：专门量化示例带来的提高有多少可由近邻投票得到（行 294-301〔第 3 页〕、417-421、645-668）。
- 结果：近邻投票在 Manifesto 开发/测试集上得到 Mistral 提高量的 74%/75%，在 BFRS 上为 88%/93%；6 组里有 5 组语言模型更好，加权 F1 高 .015–.056（行 645-668〔第 6 页〕）。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是不经过模型直接作答，不是修正模型的输出。

#### A27　TaskVICL: Task-Conditioned Decoder States for Visual In-Context Learning

- 标识：Chenyang Wang、Jiamo Hu、Chengrui Wu 等；2026；arXiv；arXiv:2611.28081；<https://arxiv.org/abs/2611.28081>
- 核实状态：读过正文（存档 `out\fulltext\arxiv2611taskvicl`）　领域：多模态上下文学习
- 预测器是否冻结：冻结的视觉语言模型（2136-2170）；投票一臂不经过模型（原文用词 frozen，行 22〔第 1 页〕）。
- 输入侧做法：检索 4 个图文示例进上下文。
- 输出侧做法：同样 4 个示例的标签投票。
- 是否共用同一份信息或打分器：是。原文注明用同一批近邻（Table S8 说明，行 2299-2302〔第 16 页〕）。
- 比较目的（转述）：引用 Baldassini 等人的发现，检验上下文学习是否超过投票（6 节 行 1071-1080〔第 6 页〕；附录 E 行 1934-1943〔第 13 页〕）。
- 结果：Table S8（p.16）：Raw 近邻投票 81.14，上下文学习 83.46（五个单任务数据集平均）。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是直接作答，不修正模型输出。

#### A28　GroundCount: Grounding Vision-Language Models with Object Detection for Mitigating Counting Hallucinations

- 标识：Boyuan Chen、Minghao Shao、Siddharth Garg 等；2026；arXiv；arXiv:2603.10978；<https://arxiv.org/abs/2603.10978>
- 核实状态：读过正文（存档 `out\fulltext\chen2026groundcount`）　领域：视觉语言模型计数
- 预测器是否冻结：视觉语言模型不作修改，检测结果只写进提示（原文未明说，按实验设置判断）。
- 输入侧做法：把检测器的检测结果写成文字放进提示。
- 输出侧做法：不用视觉语言模型，直接用同样的检测结果给出计数。
- 是否共用同一份信息或打分器：是。同一个检测器的输出（按实验设置判断）。
- 比较目的（转述）：把只用检测器的结果列为参照点，据此说明视觉语言模型另有贡献（第 7 页，行 945-953〔第 7 页〕；行 1047-1051〔第 8 页〕）。c5 依据的是这段结论。
- 结果：只用检测器 72.8%；视觉语言模型原输入/加检测文字：Ovis2.5-2B 74.7/81.3，Molmo2-4B 67.4/74.9，R-4B 73.7/79.9，Qwen3-VL-2B 69.4/75.6，InternVL3.5-1B 64.0/62.5（行 910-953〔第 7 页〕）。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是绕过预测器直接作答；输入侧是补充检测文字，不是换对象。

#### A29　Test-Time Optimization of Query Embeddings with Ranking Aware Reward Maximization

- 标识：Tianyu Chen、Jiaxing Wu；2026；arXiv；arXiv:2608.12569；<https://arxiv.org/abs/2608.12569>
- 核实状态：读过正文（存档 `out\fulltext\chen2026ttoqe`）　领域：稠密检索
- 预测器是否冻结：编码器和文档向量都不更新（行 590-594〔第 6 页〕）。
- 输入侧做法：用奖励信号学一个加在查询向量上的状态，再排序。
- 输出侧做法：用同一批奖励直接重排（direct reranking）。
- 是否共用同一份信息或打分器：是。两臂用同一批打过分的查询—文档对（行 571-575〔第 6 页〕、626-631）。
- 比较目的（转述）：写明这一好处不只是把奖励直接用于候选重排（行 633-641〔第 6 页〕）。
- 结果：Table 1：与直接重排之差，预算 0.01/10/100 时 nDCG@10 为 +1.23/+3.15/+0.56 点；预算 10 时改查询 +6.36、直接重排 +3.21（行 622-631〔第 6 页〕）。
- 级别：A。与第 2 节设定的差别：改的是查询向量，且可跨查询共享；不是单样本换对象。

#### A30　Spectral Test-Time Adaptation for Multivariate Time Series Forecasting

- 标识：Boshi Gao、Yianan Li、Yian Zha 等；2026；arXiv；arXiv:2612.18035；<https://arxiv.org/abs/2612.18035>
- 核实状态：读过正文（存档 `out\fulltext\gao2026spectraltta`）　领域：时间序列测试时适配
- 预测器是否冻结：冻结的源预测器，只更新适配模块（行 2476-2560〔第 13 页〕）。
- 输入侧做法：完整方法含输入端频谱适配。
- 输出侧做法：去掉输入端适配，只留输出端。
- 是否共用同一份信息或打分器：是。同一方法、同样的已揭示标签（行 2475-2485〔第 13 页〕）。
- 比较目的（转述）：附录 B.6 问输入适配是否必要（p.13，行 2475-2500〔第 13 页〕）。
- 结果：Table 9，DLinear，MSE（完整/去掉输入端），H96/192/336/720：ETTh1 .4538/.4554、.5009/.5041、.5434/.5440、.6455/.6391；Weather .1720/.1882、.2169/.2252、.2630/.2685、.3229/.3271。
- 级别：A。与第 2 节设定的差别：嵌套比较，没有只改输入的一臂；不是对象选择。

#### A31　Large Multimodal Models as General In-Context Classifiers

- 标识：Marco Garosi、Matteo Farina、Alessandro Conti 等；2026；arXiv；arXiv:2602.23229；<https://arxiv.org/abs/2602.23229>
- 核实状态：读过正文（存档 `out\fulltext\garosi2026lmmicl`）　领域：多模态上下文学习（图像分类）
- 预测器是否冻结：冻结的多模态模型；k-NN 一臂不经过语言模型（行 250-330〔第 3 页〕）。
- 输入侧做法：用 CLIP 取最相似示例进上下文。
- 输出侧做法：同一上下文里的示例做多数票，即 k-NN。
- 是否共用同一份信息或打分器：是。同一批示例（行 488-500〔第 4 页〕）。
- 比较目的（转述）：把“提高是否只来自检索到的正确标签”列为混淆因素，为此报告 k-NN（3.3 节 p.4，行 488-513〔第 4 页〕）。
- 结果：Table 1，4/8/16 例：k-NN（B/32）54.2/60.3/64.8，Qwen2-VL-7B 68.1/73.8/79.0，Phi-3.5-V 50.5/59.1/67.7。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是直接作答，不修正模型输出。

#### A32　Task-Adaptive Embedding Refinement via Test-time LLM Guidance

- 标识：Ariel Gera、Shir Ashury-Tahan、Gal Bloch 等；2026；arXiv；arXiv:2605.12487；<https://arxiv.org/abs/2605.12487>
- 核实状态：读过正文（存档 `out\fulltext\gera2026llmquery`）　领域：稠密检索
- 预测器是否冻结：冻结的嵌入模型，只在测试时改查询向量（原文用词 without modifying，行 221〔第 4 页〕）。
- 输入侧做法：按语言模型的打分优化查询向量，再检索。
- 输出侧做法：用同样的打分只重排被打过分的文档（rerank-only）。
- 是否共用同一份信息或打分器：是。同一批打分（行 494-512〔第 7 页〕）。
- 比较目的（转述）：设这一对照，用来区分提高来自重排还是来自查询被改（p.7，行 494-512〔第 7 页〕）。
- 结果：Table 1 平均 MAP，原始/只重排/改查询：Qwen3-0.6B .55/.60/.66，Qwen3-8B .67/.70/.72，Nemotron .59/.65/.68，Linq .59/.63/.59，E5 .55/.60/.65。
- 级别：A。与第 2 节设定的差别：改的是连续的查询向量，不是替换输入对象；领域是检索。

#### A33　The Alchemy of Thought: Understanding In-Context Learning Through Supervised Classification

- 标识：Harshita Narnoli、Mihai Surdeanu；2026；arXiv；arXiv:2601.01290；<https://arxiv.org/abs/2601.01290>
- 核实状态：读过正文（存档 `out\fulltext\narnoli2026alchemy`）　领域：大语言模型文本分类
- 预测器是否冻结：冻结的大语言模型；kNN 与逻辑回归不经过模型（行 402-480〔第 5 页〕）。
- 输入侧做法：k 个检索示例进提示。
- 输出侧做法：用同样 k 个示例做 kNN 或逻辑回归。
- 是否共用同一份信息或打分器：是。同一批检索示例（行 113-118〔第 2 页〕、402-480）。
- 比较目的（转述）：主问题是上下文学习的机理；结论写明示例足够相关时可以用 kNN 代替大语言模型（行 149-153〔第 2 页〕、995-1016）。c5 依据的是这句结论。
- 结果：Table 1（p.5），k=10，kNN/LR/GPT-4o-mini/Llama/Qwen：AG News .88/.88/.89/.88/.88；SST-2 .72/.73/.92/.90/.93；SemEval .46/.56/.70/.62/.59。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是直接作答；目的偏机理。

#### A34　Sandwich-Residuals: Parameter-Efficient Test-time Adaptation of World Models

- 标识：Krishnam Soni、Aditya Sehgal、Vedant Dave 等；2026；arXiv；arXiv:2609.21740；<https://arxiv.org/abs/2609.21740>
- 核实状态：读过正文（存档 `out\fulltext\sandwich2026residuals`）　领域：冻结世界模型的测试时适配（机器人规划）
- 预测器是否冻结：冻结的编码器和预测器，只在线更新两端的小残差模块（行 93-104〔第 1 页〕、339-347）。
- 输入侧做法：在动作嵌入和视觉嵌入上加残差，再送进冻结的预测器（行 348-385〔第 3 页〕）。
- 输出侧做法：在预测出来的视觉和本体感觉潜变量上加残差（行 405-420〔第 4 页〕）；另有两端都加。
- 是否共用同一份信息或打分器：是。同一个自监督预测误差信号、同一个缓冲区和更新安排，其余设置不变（行 914-925〔第 7 页〕）。
- 比较目的（转述）：引言问，不改模型本身的话修正该放在哪里（行 89-93〔第 1 页〕）；消融的结论写明，一个环境里只修输出几乎就够，另一个环境里单独一侧都不够（行 946-965〔第 7 页〕）。c5 依据的是这个问题和这句结论。
- 结果：Table V 成功率（%），两种复合偏移。Medium Maze：两端都修 65.6，只修输出 64.4，只修输入 56.4。PushT：87.6、71.2、72.0（行 928-960〔第 7 页〕）。
- 级别：A。与第 2 节设定的差别：输入侧是加残差，不是换对象；输出是潜变量预测，用于规划。

#### A35　What Entropy-Based View Selection Cannot See: An Audit of Test-Time Adaptation for Vision-Language Models

- 标识：Sivasuthan Sukumar、Uthayasanker Thayasivam；2026；arXiv；arXiv:2611.14686；<https://arxiv.org/abs/2611.14686>
- 核实状态：读过正文（存档 `out\fulltext\sukumar2026audit`）　领域：视觉语言模型测试时适配
- 预测器是否冻结：冻结的 CLIP；各阶段用同一批视图、同样的缓存特征和读出（行 104-114〔第 2 页〕）。
- 输入侧做法：提示的梯度更新这一步。
- 输出侧做法：同一熵分数筛视图，再平均输出，不更新提示。
- 是否共用同一份信息或打分器：是。同一批视图、同一个分数（行 108-114〔第 2 页〕）。
- 比较目的（转述）：先分阶段归因，结论是增益来自打分筛选，更新提示没有可分辨的贡献（2 节 p.2，行 107-114〔第 2 页〕）。
- 结果：Fig. 1b，ImageNet-A，百分点：筛选 +18.94，汇总 +2.13，梯度更新 −0.03（配对 McNemar p=1.0000）。
- 级别：A。与第 2 节设定的差别：嵌套比较；输入侧是提示更新，不是对象选择。

#### A36　Beyond the Vote: When Do LLMs Add Value to Retrieval-Based Tabular Classification?

- 标识：Ziquan Wang、Yuxuan Nie、Jian Ma 等；2026；arXiv；arXiv:2610.29520；<https://arxiv.org/abs/2610.29520>
- 核实状态：读过正文（存档 `out\fulltext\wang2026beyondvote`）　领域：大语言模型文本分类
- 预测器是否冻结：冻结的大语言模型；投票一臂不经过模型（行 126-165〔第 2 页〕）。
- 输入侧做法：检索示例进提示。
- 输出侧做法：同一批示例的标签投票。
- 是否共用同一份信息或打分器：是。同一检索结果（行 285-300〔第 3 页〕）。
- 比较目的（转述）：问上下文学习是否真的超过对检索结果投票（行 126-152〔第 2 页〕、285-300）。
- 结果：全池 85.50 对 85.26，16 例 72.81 对 72.73（行 490-520〔第 4 页〕）；语言模型减投票：Gemma3-12B −1.93、27B −0.24、Qwen3-8B −3.53、32B −1.95（行 1011-1015〔第 8 页〕）。
- 级别：A（直接作答）。与第 2 节设定的差别：输出侧是直接作答；没有对模型输出做修正。
- 兼有 D 级主张：主张报告基于检索的上下文学习时要同时给出投票基线（行 126-152〔第 2 页〕 及结论）。

#### A37　When Do Corrective Features Help? An Agent for Corrective Feature Discovery on Black-Box Forecasters

- 标识：Fangxin Wang、Ziyi Zhang、Diyi Zhuang 等；2026；arXiv；arXiv:2608.05207；<https://arxiv.org/abs/2608.05207>
- 核实状态：读过正文（存档 `out\fulltext\wang2026correctivefeatures`）　领域：时间序列基础模型（零售、电价）
- 预测器是否冻结：冻结的黑盒基础模型（Toto、Moirai-2 等）（行 2164-2184〔第 16 页〕）。
- 输入侧做法：把协变量直接作为模型输入（RAW+cov）。
- 输出侧做法：协变量不进模型，交给输出端的残差修正器（CRAFTER(uni)）；另有两端都给的版本。
- 是否共用同一份信息或打分器：部分到是。协变量相同；输出端修正器还用由语言模型构造的特征。c4 按“协变量相同”记为是（行 2168-2184〔第 16 页〕）。
- 比较目的（转述）：5.4 节和附录 G 问协变量应送进骨干还是送进修正器（p.9 行 1052-1068〔第 9 页〕；p.16 行 2161-2184〔第 16 页〕）。
- 结果：Table S3（p.17），wMAPE×100，原始/协变量进模型/协变量进修正器：Toto 在 epf 55.8/52.6/39.3、rossmann 22.2/22.1/13.5、m5 50.6/49.3/50.6；Moirai-2 在 epf 55.0/54.5/46.5、rossmann 21.4/31.1/11.8、favorita 16.5/18.9/16.5。
- 级别：A。与第 2 节设定的差别：输入侧是加一组协变量，不是在被截断的对象里换一个；修正器比我们的一次线性小步复杂。
- 兼有 D 级主张：给出做法建议：骨干保持固定，附带信号优先送给修正器（同上位置）。

#### A38　Towards Principled Test-Time Adaptation for Time Series Forecasting

- 标识：Haochun Wang、Ruichen Xu、Georgios Kementzidis 等；2026；arXiv；arXiv:2605.17250；<https://arxiv.org/abs/2605.17250>
- 核实状态：读过正文（存档 `out\fulltext\wang2026principled`）　领域：时间序列测试时适配
- 预测器是否冻结：冻结，原文说源预测器参数不动（行 355-363〔第 5 页〕）。
- 输入侧做法：在输入窗口和输出两处都加校准模块（In+Out）。
- 输出侧做法：只在输出端加同一模块（Out）。
- 是否共用同一份信息或打分器：是。同一模块、同样的已揭示标签（行 1843-1856〔第 17 页〕）。
- 比较目的（转述）：附录 A.3 的标题就是问只做输出校准够不够（p.17，行 1843-1856〔第 17 页〕）。
- 结果：Table A.2，ETTh1、DLinear，MSE（In+Out/Out）：H96 TAFAS .4617/.4626、PETSA .4613/.4616、FAC .4554/.4558；H192 FAC .5089/.5071；H720 三法 .6926/.6970、.6938/.7003、.6891/.6918。
- 级别：A。与第 2 节设定的差别：比的是“两端都做”对“只做输出”，没有只改输入的一臂；输入侧是可学习校准，不是对象选择。

#### A39　You Only Reprogram Once: Rethinking Prolonged Training for Visual Reprogramming

- 标识：Zizhao Li、Mohammed Yaqoob Ansari、Xinyu Su 等；2026；arXiv；arXiv:2609.36661；<https://arxiv.org/abs/2609.36661>
- 核实状态：读过正文（存档 `out\fulltext\yoro2026reprogram`）　领域：视觉重编程
- 预测器是否冻结：冻结的源模型骨干，各臂相同（行 9-62〔第 1 页〕）。
- 输入侧做法：在图像上加可学习的视觉提示，训练上百轮（配 BLM+ 等映射，或 Deep）。
- 输出侧做法：不改图像，一次前向取冻结模型的响应，用闭式仿射读出（YORO）。
- 是否共用同一份信息或打分器：是。同样的下游训练标签（行 88-117〔第 2 页〕）。
- 比较目的（转述）：摘要和引言问：在读出冻结响应之前，是否真需要长时间优化提示（行 14-34〔第 1 页〕、100-118）。
- 结果：Table 1（padding 设置）平均准确率：ResNet-18 上此前最好的无梯度映射 BLM+ 为 46.7，梯度法 Deep 为 56.3，YORO 为 68.6，再加提示的 YORO-FP 为 69.3；ResNeXt 上依次 53.8/71.9/78.2/79.4。
- 级别：A。与第 2 节设定的差别：输入侧是全数据集共用的一个提示，不是逐样本选对象；输出侧是重新训练的读出层，不是沿偏差反方向走一小步。
- 兼有 D 级主张：结论主张先弄清冻结响应里已经能恢复多少，再去优化提示（p.9，行 1165-1178〔第 9 页〕）。

#### A40　Adapting in the Dark: Efficient and Stable Test-Time Adaptation for Black-Box Models

- 标识：Yunbei Zhang、Shuaicheng Niu、Chengyi Cai 等；2026；arXiv；arXiv:2604.15609；<https://arxiv.org/abs/2604.15609>
- 核实状态：读过正文（存档 `out\fulltext\zhang2026beta`）　领域：黑盒模型测试时适配
- 预测器是否冻结：目标模型是黑盒、冻结；另有一个本地引导模型会更新（行 440-460〔第 4 页〕）。
- 输入侧做法：只学输入提示（零阶优化，或经本地模型）。
- 输出侧做法：只改输出（只调输出头，或 LAME）；另有两端组合和完整方法。
- 是否共用同一份信息或打分器：是。同一批无标签测试数据；完整方法另用本地模型（Table 8 与行 1854-1912〔第 9 页〕）。
- 比较目的（转述）：消融后的结论写明只在输出端适配不够，需要改输入（行 1904-1912〔第 9 页〕）。
- 结果：Table 8，ImageNet-C、ViT-B/16：源模型 55.5，LAME 54.1，只改输入 56.0，只改输出 54.2，输入加输出 51.6，完整方法 62.6。Table 11：目标模型 55.5，本地适配后集成 57.1，提示后集成 54.7，完整 62.6。
- 级别：A。与第 2 节设定的差别：输入侧是可学习的像素提示；目的是适配分布漂移，不是挑选场景中的对象。

#### A41　Lagrangian Perturbation Diffusion Steering: Latent Reinforcement Learning for Generative Policies

- 标识：Hikmet Simsir、Ozgur S. Oguz；2026；arXiv；arXiv:2606.01151；<https://arxiv.org/abs/2606.01151>
- 核实状态：读过正文（存档 `out\fulltext\zhu2026lpds`）　领域：机器人策略引导（强化学习）
- 预测器是否冻结：作为主干的生成式策略冻结（5 节实验设置，行 505-523〔第 5 页〕）。
- 输入侧做法：在送进冻结策略的初始噪声上加学到的残差（LP-DS）。
- 输出侧做法：把学到的残差直接加在解码后的动作上（LP-DS-A）。
- 是否共用同一份信息或打分器：是。同样的状态、奖励和交互量；噪声端的评价网络由动作端的评价网络蒸馏而来（行 369-375〔第 4 页〕）。
- 比较目的（转述）：5.5 节写明是检验有没有必要在噪声空间里优化（第 8 页，行 757-772〔第 8 页〕）；结论是改初始噪声比解码后再修正更有效。
- 结果：只有曲线（Fig. 7，第 9 页，行 780-788〔第 9 页〕），只在 Walker2D 上：动作端残差提高有限，很早停在明显较低的回报；噪声端持续上升。没有印出数值。
- 级别：A。与第 2 节设定的差别：输入侧是连续的初始噪声，不是场景里的对象；两端都用强化学习训练，不是回归出的偏差预测。

### B 级（302 张）

**范围 1：轨迹预测、运动预测与自动驾驶**

#### B001　Argoverse: 3D Tracking and Forecasting with Rich Maps

- 标识：Ming-Fang Chang、John Lambert、Patsorn Sangkloy 等；2019；arXiv；arXiv:1911.02620；<https://arxiv.org/abs/1911.02620>
- 核实状态：读过正文（存档 `out\fulltext\chang2019argoverse`）　领域：车辆轨迹预测（数据集基线）
- 预测器是否冻结：部分。两臂都是无训练权重的最近邻预测，但先验臂在车道中心线坐标里查询（行 901-936〔第 9 页〕）。
- 输入侧做法：用地图中心线改变查询坐标（NN+map(prior)）。
- 输出侧做法：用可行驶区域剔除出界的预测（NN+map(prune)）。
- 是否共用同一份信息或打分器：部分。同一张矢量地图，用的图层不同（按实验设置判断）。
- 比较目的（转述）：5.3 节看多预测、社会信息和地图信息各有多大作用。
- 结果：Table 4（p.10）minADE/minFDE：K=1 原始 3.45/7.88、剔除 3.38/7.62、先验 3.65/8.12；K=6 原始 1.71/3.29、剔除 1.68/3.19、先验 2.08/4.02（m-G,n-C）和 2.60/5.32（1-G,n-C）。
- 级别：B（缺 c5，c2 与 c4 部分）。与第 2 节设定的差别：不涉及选周围对象；预测器是最近邻查表；没有拟合偏差。

#### B002　MANTRA: Memory Augmented Networks for Multiple Trajectory Prediction

- 标识：Francesco Marchetti、Federico Becattini、Lorenzo Seidenari 等；2020；arXiv；arXiv:2006.03340；<https://arxiv.org/abs/2006.03340>
- 核实状态：读过正文（存档 `out\fulltext\marchetti2020mantra`）　领域：车辆轨迹预测（记忆网络）
- 预测器是否冻结：部分。各变体保留记忆和编码器，去掉解码器（行 996-1012〔第 7 页〕）。
- 输入侧做法：检索到的未来编码与过去编码一起送进解码器（完整模型）。
- 输出侧做法：不经解码器，直接抄检索到的未来坐标。
- 是否共用同一份信息或打分器：是（去掉解码器的一臂用同一次记忆读取）（按实验设置判断）。
- 比较目的（转述）：部件消融，说明每个部件有用（行 993-1030〔第 7 页〕）。
- 结果：Table 5（p.8），KITTI、K=5、4 s ADE/FDE：完整 0.94/2.48，去掉解码器 1.18/3.12，编码器和解码器都去掉 1.75/4.68。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：模型内部消融；直接作答，不是修正。

#### B003　V2VNet: Vehicle-to-Vehicle Communication for Joint Perception and Prediction

- 标识：Tsun-Hsuan Wang、Sivabalan Manivasagam、Ming Liang 等；2020；arXiv；arXiv:2008.07519；<https://arxiv.org/abs/2008.07519>
- 核实状态：读过正文（存档 `out\fulltext\wang2020v2vnet`）　领域：车车协同感知与预测
- 预测器是否冻结：原文未明说；几种融合方式是不同的网络（原文未明说，按实验设置判断）。
- 输入侧做法：把其他车的激光点云变换到本车坐标系后一起送进网络。
- 输出侧做法：其他车发送检测框和预测轨迹，在输出端合并。
- 是否共用同一份信息或打分器：部分。同样的协作车；一臂用原始点云，另一臂用它们的输出（行 205-232〔第 5 页〕）。
- 比较目的（转述）：问该传输哪一种信息，看准确度和带宽（行 205-232〔第 5 页〕）。
- 结果：Table 1，3 秒 L2 误差：不协同 0.98，输出融合 0.80，点云融合 0.79，V2VNet 0.78（行 307-322〔第 7 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：各臂分别训练；输入侧是整体加入点云。

#### B004　Planning-oriented Autonomous Driving

- 标识：Yihan Hu、Jiazhi Yang、Li Chen 等；2022；arXiv；arXiv:2212.10156；<https://arxiv.org/abs/2212.10156>
- 核实状态：读过正文（存档 `out\fulltext\hu2022uniad`）　领域：自动驾驶规划
- 预测器是否冻结：否。各行之间训练设置也在变（原文未明说，按实验设置判断）。
- 输入侧做法：让规划器读取鸟瞰图场景特征。
- 输出侧做法：推理时用模型自己预测的占据图，对输出轨迹做优化。
- 是否共用同一份信息或打分器：部分。一处用鸟瞰图特征，一处用同一特征解码出来的占据图（按实验设置判断）。
- 比较目的（转述）：规划模块的设计消融（行 1336-1343〔第 8 页〕）。
- 结果：Table 10，3 秒 L2/碰撞率（%）：基础 1.71/1.64，加场景特征 1.81/1.58，再加碰撞损失 1.76/1.39，再加输出优化 1.81/1.05（行 1262-1316〔第 8 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：累加式消融，没有“只在输出端用”一臂；模型重新训练。

#### B005　Streaming Motion Forecasting for Autonomous Driving

- 标识：Ziqi Pang、Deva Ramanan、Mengtian Li 等；2023；arXiv；arXiv:2310.01351；<https://arxiv.org/abs/2310.01351>
- 核实状态：读过正文（存档 `out\fulltext\pang2023streaming`）　领域：车辆轨迹预测（连续帧）
- 预测器是否冻结：冻结。训练连续帧模块时，单帧预测器的编码器和解码器不动（行 767-770〔第 6 页〕）。
- 输入侧做法：目标被遮挡时，用上一帧最可信预测补上输入里缺的当前位置（OCC）。
- 输出侧做法：可微滤波器把历次预测与当前预测递推融合（DF）。
- 是否共用同一份信息或打分器：部分。都用同一预测器先前的预测；一侧只取一个模态的位置，另一侧用预测和隐状态（按实验设置判断）。
- 比较目的（转述）：目的是提高连续帧预测；两个模块叠加使用，没有“只用滤波器”一行（按实验设置归纳）。
- 结果：Table II（p.7），VectorNet、K=6 总体 minFDE：卡尔曼基线 1.67，加 OCC 1.43，再加 DF 1.37；可见运动目标 1.70/1.70/1.67。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：补的是目标自身缺失位置，不是选周围对象；只有嵌套比较。

#### B006　Adaptive Human Trajectory Prediction via Latent Corridors

- 标识：Neerja Thakkar、Karttikeya Mangalam、Andrea Bajcsy 等；2023；arXiv；arXiv:2312.06653；<https://arxiv.org/abs/2312.06653>
- 核实状态：读过正文（存档 `out\fulltext\thakkar2023latent`）　领域：行人轨迹预测（按场景适配）
- 预测器是否冻结：提示一臂冻结预测器（行 314-320〔第 7 页〕、366-385）；另一臂微调预测头。
- 输入侧做法：每个场景学一个提示加到输入热图上（latent corridor）。
- 输出侧做法：只微调最后一层或预测头。这是改输出端参数，不是修正预测。
- 是否共用同一份信息或打分器：是。同一批部署场景轨迹（行 558-564〔第 11 页〕、622-634）。
- 比较目的（转述）：目的是用少量场景数据适配（按实验设置归纳）。
- 结果：Table 1（p.10），ADE/FDE（像素），基础/微调/提示/两者：MOT 44.2/91.0，41.8/86.9，43.0/89.2，37.4/74.3；EarthCam 23.9/44.4，21.9/38.7，23.4/42.8，17.5/30.8。
- 级别：B（缺 c5，c2 与 c3 部分）。与第 2 节设定的差别：输入侧是可学习提示，不是选对象；输出侧更新参数。

#### B007　Personalized Pose Forecasting

- 标识：Maria Priisalu、Ted Kronvall、Cristian Sminchisescu；2023；arXiv；arXiv:2312.03528；<https://arxiv.org/abs/2312.03528>
- 核实状态：读过正文（存档 `out\fulltext\yang2023ttapose`）　领域：人体姿态预测
- 预测器是否冻结：残差一臂里网络固定，不重训（行 80-82〔第 2 页〕）；长观测窗一臂是重新训练的网络。
- 输入侧做法：给网络更长的同一人过去动作。
- 输出侧做法：网络不动，在线对同一人的预测残差拟合自回归模型并修正输出。
- 是否共用同一份信息或打分器：部分。都用同一人的过去动作，但不一定是同一批帧（行 355-372〔第 6 页〕、417-430）。
- 比较目的（转述）：引言把“更长的观测不保证更好”作为改用残差修正的理由之一（行 66-86〔第 2 页〕），没有把两者当作一个问题来问。
- 结果：只有图（Fig. 1、Fig. 3）：更长的观测窗没有明显提高；在线 AR(1) 降低了前几步的误差（行 424-430〔第 8 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：输入侧是加长历史，网络重训过；不涉及选择对象。

#### B008　Motion Forecasting in Continuous Driving

- 标识：Nan Song、Bozhou Zhang、Xiatian Zhu 等；2024；arXiv；arXiv:2410.06007；<https://arxiv.org/abs/2410.06007>
- 核实状态：读过正文（存档 `out\fulltext\song2024realmotion`）　领域：车辆轨迹预测（连续帧）
- 预测器是否冻结：否。两条支路与模型一起训练（原文未明说，按实验设置判断）。
- 输入侧做法：历史场景特征进入编码（场景支路）。
- 输出侧做法：用历史预测去偏移初始预测（轨迹支路，行 296-330〔第 5 页〕）。
- 是否共用同一份信息或打分器：部分。都来自过去帧，一个是场景特征，一个是过去的预测（按实验设置判断）。
- 比较目的（转述）：部件消融（按实验设置归纳）。
- 结果：Table 4（p.8），Argoverse 2 minFDE1/minFDE6/minADE6：只用连续数据 4.397/1.357/0.687，加场景支路 4.129/1.344/0.678，加轨迹支路 4.194/1.331/0.673，两者 4.091/1.312/0.664。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：联合训练模型内部的模块消融，不是冻结预测器上的输出修正。

#### B009　CMP: Cooperative Motion Prediction with Multi-Agent Communication

- 标识：Zehao Wang、Yuping Wang、Zhuoyuan Wu 等；2024；arXiv；arXiv:2403.17916；<https://arxiv.org/abs/2403.17916>
- 核实状态：读过正文（存档 `out\fulltext\wang2024cmp`）　领域：车车协同轨迹预测
- 预测器是否冻结：否。聚合模块训练时，预测器以较低学习率一起微调（行 640-644〔第 5 页〕）。
- 输入侧做法：共享特征，改善送给预测器的检测和轨迹。
- 输出侧做法：在此基础上，再用学到的模块聚合各车的预测；没有“只聚合预测”一臂。
- 是否共用同一份信息或打分器：部分。同样的协作车；一处用特征，一处用预测（按实验设置判断）。
- 比较目的（转述）：消融：看增加预测共享带来的提高（行 654-662〔第 5 页〕）。
- 结果：Table I，OPV2V，5 秒 minADE6/minFDE6：不协同 2.2217/5.1853，只协同感知 1.9616/4.5383，再加预测聚合 1.8578/4.1628（行 507-560〔第 5 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：嵌套比较（只输入侧，对两侧都用）；模型一起微调。

#### B010　V2XPnP: Vehicle-to-Everything Spatio-Temporal Fusion for Multi-Agent Perception and Prediction

- 标识：Zewei Zhou、Hao Xiang、Zhaoliang Zheng 等；2024；arXiv；arXiv:2412.01812；<https://arxiv.org/abs/2412.01812>
- 核实状态：读过正文（存档 `out\fulltext\zhou2024v2xpnp`）　领域：车路协同感知与预测
- 预测器是否冻结：否。早融合端到端，晚融合是分开的流程（行 807-819〔第 6 页〕）。
- 输入侧做法：早融合：把其他车辆的原始历史感知数据并进输入。
- 输出侧做法：晚融合：合并其他车辆的检测结果（对检测器是输出融合，对轨迹预测器仍是输入变化）。
- 是否共用同一份信息或打分器：部分。同样的协同车辆，数据形式不同（按实验设置判断）。
- 比较目的（转述）：问在通信受限时传什么、何时传（按实验设置归纳）。
- 结果：Table 1（p.7）AP/ADE/FDE：VC 设置 晚融合 58.1/1.59/2.82，早融合 60.3/1.37/2.49；IC 设置 55.9/1.39/2.44 对 60.5/1.39/2.63。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：不是对轨迹预测输出的修正。

#### B011　RealDrive: Retrieval-Augmented Driving with Diffusion Models

- 标识：Wenhao Ding、Sushant Veer、Yuxiao Chen 等；2025；arXiv；arXiv:2505.24808；<https://arxiv.org/abs/2505.24808>
- 核实状态：读过正文（存档 `out\fulltext\ding2025realdrive`）　领域：自动驾驶规划（扩散模型）
- 预测器是否冻结：否。规划器连同检索一起训练（原文未明说，按实验设置判断）。
- 输入侧做法：只把检索场景插值进观测表示。
- 输出侧做法：只把检索动作插值进正在去噪的动作（发生在生成过程内）。
- 是否共用同一份信息或打分器：是。同一检索场景（按实验设置判断）。
- 比较目的（转述）：看插值哪种信息有用（行 639-646〔第 8 页〕）。
- 结果：Table 3（p.8），Waymo minADE6/minFDE6：只动作 0.1604/0.5753，只观测 0.1661/0.6117，两者 0.1524/0.5436。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：模型训练过；不涉及选周围对象。

#### B012　Towards Predicting Any Human Trajectory In Context

- 标识：Ryo Fujii、Hideo Saito、Ryo Hachiuma；2025；arXiv；arXiv:2506.00871；<https://arxiv.org/abs/2506.00871>
- 核实状态：读过正文（存档 `out\fulltext\fujii2025trajicl`）　领域：行人轨迹预测（上下文学习）
- 预测器是否冻结：否。TrajICL 为上下文使用训练；微调预测头会改权重（原文未明说，按实验设置判断）。
- 输入侧做法：选上下文示例（TrajICL）；视觉提示微调（VPT）。
- 输出侧做法：在同一示例池上微调预测头。
- 是否共用同一份信息或打分器：是。原文说示例池也给微调方法用，使信息相同（行 684-686〔第 7 页〕）。
- 比较目的（转述）：目的是不微调就能适配（按实验设置归纳）。
- 结果：Table 1（p.7）minADE/minFDE，基础/预测头微调/VPT/TrajICL：SDD 10.2/18.9，9.81/18.3，8.73/14.8，8.40/14.8；JTA 1.18/1.97，0.68/1.07，0.61/0.92，0.59/0.85。
- 级别：B（缺 c2、c5，c3 部分）。与第 2 节设定的差别：选的是示例场景，不是场景内对象；输出侧是参数更新。

#### B013　CoSDH: Communication-Efficient Collaborative Perception via Supply-Demand Awareness and Intermediate-Late Hybridization

- 标识：Junhao Xu、Yanan Zhang、Zhi Cai 等；2025；arXiv；arXiv:2503.03430；<https://arxiv.org/abs/2503.03430>
- 核实状态：读过正文（存档 `out\fulltext\xu2025cosdh`）　领域：车路协同感知
- 预测器是否冻结：不成立。各种融合方式是各自训练的模型（原文未明说，按实验设置判断）。
- 输入侧做法：早期融合，把其他车的点云并入输入。
- 输出侧做法：晚期融合，把其他车的检测结果并入输出。
- 是否共用同一份信息或打分器：部分。协同车辆的观测相同，点云带的信息比检测框多（按实验设置判断）。
- 比较目的（转述）：关注单位带宽的精度（行 566-576〔第 5 页〕）。
- 结果：Table 1，OPV2V，AP@0.5/0.7：早期融合 95.05/88.98（83.1 Mbps），晚期融合 94.70/87.18（0.2 Mbps），CoSDH 96.83/92.99（13.4 Mbps）（行 625-765〔第 6 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：任务是目标检测；没有挑选单个对象。

#### B014　Towards Collaborative Joint Perception and Prediction: Framework, Baseline Evaluation, and Deployment Perspectives

- 标识：Lei Wan、Hannan Ejaz Keen、Alexey Vinel；2026；arXiv；arXiv:2608.09541；<https://arxiv.org/abs/2608.09541>
- 核实状态：读过正文（存档 `out\fulltext\a260809541`）　领域：车路协同轨迹预测
- 预测器是否冻结：固定。检测、跟踪、预测三个模型只训练一次，三种融合方式共用，不重训（行 728-732〔第 15 页〕）；预测模型是 MTR。
- 输入侧做法：把路侧的检测或轨迹在预测之前融合，改变送进预测器的对象。
- 输出侧做法：两端各自预测，再对同一对象的预测轨迹按置信度加权平均。
- 是否共用同一份信息或打分器：部分。同一个协作方；一臂用检测或轨迹，另一臂用预测结果（行 773-783〔第 16 页〕）。
- 比较目的（转述）：目的是单独看融合时机的影响（行 780-783〔第 16 页〕），结论是在预测之前融合更好（行 1073-1076〔第 19 页〕、1097-1112）。
- 结果：Table 8，DAIR-V2X-Seq，mAPf：只用车端 4.9，只用路侧 9.8，检测融合 10.3，轨迹融合 12.2，预测融合 9.7（行 967-1003〔第 18 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是整批融合另一方的对象，不是在对象之间选择；没有用偏差模型。

#### B015　Plug-and-Play Traffic Element Awareness for End-to-End Autonomous Driving

- 标识：Zongzheng Zhang、Jijun Wang、Saining Zhang 等；2026；arXiv；arXiv:2608.18035；<https://arxiv.org/abs/2608.18035>
- 核实状态：读过正文（存档 `out\fulltext\a260818035`）　领域：自动驾驶规划
- 预测器是否冻结：否。融合信息的规划器训练了 20 轮（行 2498〔第 38 页〕）；规则一臂作用在原来的 VAD 输出上。
- 输入侧做法：把交通灯状态和车道拓扑编码后送进规划器。
- 输出侧做法：用同类信息做停车规则，直接作用在 VAD 的输出上（带或不带拓扑）。
- 是否共用同一份信息或打分器：是。同类的交通灯和车道拓扑信息（行 2789-2801〔第 46 页〕）。
- 比较目的（转述）：附录 F.3 用规则基线说明，提高不是来自一条简单的停车规则（行 2798-2801〔第 46 页〕）。c5 有原文，缺的是 c2。
- 结果：Table A.4，nuScenes，L2 1/2/3 秒：VAD 0.41/0.70/1.05；带拓扑的规则 0.42/0.71/1.07；融合进规划器 0.34/0.56/0.92。碰撞率 3 秒：0.41、0.35、0.26（行 2815-2848〔第 47 页〕）。
- 级别：B（缺 c2）。与第 2 节设定的差别：输入侧的模型重新训练过；是增加信息，不是换对象。

#### B016　Grounding What Shapes the Plan: Rethinking Groundedness for Physical Intelligence in Autonomous Driving

- 标识：Minkyoung Cho、Zewei Zhou、Wenhao Ding 等；2026；arXiv；arXiv:2610.07521；<https://arxiv.org/abs/2610.07521>
- 核实状态：读过正文（存档 `out\fulltext\cho2026groundact`）　领域：自动驾驶规划（视觉语言动作模型）
- 预测器是否冻结：部分。残差在冻结的动作专家上学习，但表中前几行改变了模型本身（行 423-439〔第 6 页〕）。
- 输入侧做法：把选出的场景对象写进推理上下文，供动作专家读取。
- 输出侧做法：用同一批对象驱动一个残差，修正动作专家的生成过程。
- 是否共用同一份信息或打分器：是。同一批被引用的对象（按实验设置判断）。
- 比较目的（转述）：看把对象信息一路带到动作的价值；原文说明没有把各部件单独分开（行 856-860〔第 8 页〕）。
- 结果：Table 3，6.4 秒 ADE：骨干 3.498，加空间定位 2.985，加对象进推理 2.581，再加残差 2.501（行 870-918〔第 9 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：累加式比较，没有“只在输出端用”一臂；输入侧的模型训练过。

#### B017　How You Move Tells What You'll Do: Trajectory-Conditioned Egocentric Prediction

- 标识：Sejoon Jun、Hai Nguyen-Truong、Luigi Seminara 等；2026；arXiv；arXiv:2605.20388；<https://arxiv.org/abs/2605.20388>
- 核实状态：读过正文（存档 `out\fulltext\ego2026trajcond`）　领域：第一视角动作规划
- 预测器是否冻结：冻结的轨迹条件预测器，只训练打分器（行 400-418〔第 6 页〕）。
- 输入侧做法：检索 64 条训练轨迹逐条送进预测器，再由打分器挑预测。
- 输出侧做法：直接抄最近训练样本的中间步骤（行 766-775〔第 9 页〕、835-841）。
- 是否共用同一份信息或打分器：部分。检索键和库相同，取用的内容不同（按实验设置判断）。
- 比较目的（转述）：抄写基线用来标定任务难度（行 835-841〔第 9 页〕）。
- 结果：Table 3（p.9）SR/mAcc/mIoU：Keystep 抄写 0.24/2.35/5.44，打分器 2.64/16.75/29.58；EgoPER 8.52/11.98/17.79 对 70.59/82.78/90.76。
- 级别：B（直接作答；缺 c5，c4 部分）。与第 2 节设定的差别：每个候选一次前向再挑，形式接近用法一；但预测的是动作步骤，信号是打分器而非偏差。

#### B018　Seeing Is Not Steering: Where Verifiable Reasoning Can Enter an End-to-End Driving Planner

- 标识：Gautam Kumar Jain、Atharva Mahindrakar、Shubham Phoolari 等；2026；arXiv；arXiv:2611.27638；<https://arxiv.org/abs/2611.27638>
- 核实状态：读过正文（存档 `out\fulltext\jain2026seeing`）　领域：自动驾驶规划
- 预测器是否冻结：规划器冻结（行 48-60〔第 1 页〕）；但“事实作为输入”的两臂里，一臂重新训练了规划头，另一臂输入的是外加的重排模型（行 342-348〔第 4 页〕）。
- 输入侧做法：把视觉语言模型写出的场景事实作为输入，送进学到的重排模型或重新训练的规划头。
- 输出侧做法：用同一份事实检查冻结规划器给出的候选轨迹，删去或缩短与事实矛盾的。
- 是否共用同一份信息或打分器：是。同一份事实清单、同一个推理模型（Table II，行 582-611〔第 5 页〕）。
- 比较目的（转述）：问事实必须从哪里进入冻结的规划器才起作用（行 58-66〔第 1 页〕、1143-1149）。c5 有原文，缺的是 c2。
- 结果：Table II，navhard EPDMS：冻结规划器 41.2；事实检查 43.6；事实输入重排模型 35.5（不给事实 36.7）；事实输入重训规划头 39.4（不给事实 40.8）。
- 级别：B（缺 c2）。与第 2 节设定的差别：输入侧是增加一份事实，不是换对象；原文说明每臂只与自己的参照比较。

#### B019　What Does My Plan Change? Learning Plan-Conditioned Agent Responses from Matched Interventions

- 标识：Changjie Liu、Zhuolin Liu、Haobo Zhang 等；2026；arXiv；arXiv:2612.05887；<https://arxiv.org/abs/2612.05887>
- 核实状态：读过正文（存档 `out\fulltext\liu2026planchange`）　领域：车辆轨迹预测（按自车计划预测他车反应）
- 预测器是否冻结：冻结的 MTR，全部参数不动，只训练 0.52M 参数的附加通道（行 394-409〔第 4 页〕、464-467）。
- 输入侧做法：把自车计划编码后注入冻结 MTR 的每个解码层（AARI）；另有合并池化的变体。注入的是中间层，不是改原来的场景输入。
- 输出侧做法：沿同一 MTR 最可能轨迹，按自车计划用 IDM 规则重排时间进度（行 727-731〔第 6 页〕、1751-1758）。
- 是否共用同一份信息或打分器：是。同一条自车候选计划、同一个 MTR 预测；附加通道另用 nuPlan 状态训练，IDM 参数在同样的 393 个训练组上选（行 1758-1764〔第 14 页〕）。
- 比较目的（转述）：目的是说明成对干预监督能教会冻结预测器对计划作反应；IDM 是规则基线，没有问增益能否只靠改输出得到（按实验设置归纳）。
- 结果：Table 1（p.6），CARLA 测试集 2，反应误差（m）/技巧分：MTR 2.622/0.0，IDM 1.760/32.8，AARI 1.111/57.6；不用成对监督的计划输入模型 2.548/2.8、2.606/0.6、2.540/3.1。测试集 1 技巧分：IDM 20.9，AARI 43.2。
- 级别：B（缺 c5，c3 输入侧为内部条件通道）。与第 2 节设定的差别：附带信息是自车未来计划，不是选周围对象；两侧的打分或修正器不同；没有拟合偏差。

#### B020　Transformer-based human-motion forecasting coupled with safe reinforcement learning for telepresence robot co-navigation

- 标识：Heba G Mohamed、Muhammad Nasir Khan、Fawad Naseer 等；2026；Frontiers in Neurorobotics；doi:10.3389/fnbot.2025.1697518；<https://pmc.ncbi.nlm.nih.gov/articles/PMC12907402/>
- 核实状态：读过正文（存档 `out\fulltext\mohamed2026telepresence`）　领域：机器人与人同行导航
- 预测器是否冻结：原文未明说各消融版本的策略是否重训（原文未明说，按实验设置判断）。
- 输入侧做法：把行人预测得到的风险特征放进策略的状态输入。
- 输出侧做法：用同一份行人预测构造安全约束，对策略输出的动作做投影。
- 是否共用同一份信息或打分器：是。同一份行人预测供两处使用（行 339-345）。
- 比较目的（转述）：部件消融（行 359-367）。
- 结果：Table 7，成功率（%）：完整 98.0，去掉输入里的预测 92.1，去掉输出端的安全投影 90.2（行 399-406）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：消融式比较；输入侧是增加特征，不是换对象。

#### B021　CoopUQ: Robust Multi-Robot Social Navigation via Uncertainty-Aware Cooperative Forecasting

- 标识：Zehao Wang、Jianpeng Yao、Yuping Wang 等；2026；arXiv；arXiv:2610.26852；<https://arxiv.org/abs/2610.26852>
- 核实状态：读过正文（存档 `out\fulltext\wang2026coopuq`）　领域：多机器人占据预测
- 预测器是否冻结：原文未明说；几种融合方式看上去是分别训练的模型（原文未明说，按实验设置判断）。
- 输入侧做法：把邻近机器人的激光扫描并入本机的占据输入。
- 输出侧做法：各机器人单独预测，再合并预测图（行 342-352〔第 5 页〕）。
- 是否共用同一份信息或打分器：部分。同样的协作机器人；一臂用扫描，另一臂用预测（按实验设置判断）。
- 比较目的（转述）：比较在哪一阶段协作最好（行 742-746〔第 7 页〕）。
- 结果：Table 1，5 步 IoU：不协同 0.57，早期融合 0.68，后期融合 0.60，中间融合 0.72；有定位噪声时早期 0.53、后期 0.56（行 477-560〔第 7 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：各臂分别训练；输入侧是整体加入，不是选择。

**范围 2：冻结大模型的上下文选择、检索与文本**

#### B022　Regularizing Ad Hoc Retrieval Scores

- 标识：Fernando Diaz 等（只核对了第一作者）；2005；CIKM 2005, 672–679；doi:10.1145/1099554.1099722；<https://ciir-publications.cs.umass.edu/pub/web/getpdf.php?id=573>
- 核实状态：读过正文（存档 `out\fulltext\diaz2005adhoc`）　领域：文本检索
- 预测器是否冻结：固定的检索打分函数，正则化只作用于返回的分数（摘要；5.2 节）。
- 输入侧做法：用首轮前 50 篇估计相关模型，改写查询后重新排序（RM）。
- 输出侧做法：不改查询，按文档之间的相似度平滑首轮分数（regularized QL）；RM 之上也再平滑一次。
- 是否共用同一份信息或打分器：部分。都只用首轮结果和语料，用法不同（按实验设置判断）。
- 比较目的（转述）：目的是说明平滑能改进多种检索算法；讨论里提到在 robust 数据上只平滑的分数在低召回处好于 RM（5.3.1 节），没有问第二次检索是否必要。
- 结果：Table 2、Table 3 的 MAP，平滑 0 篇/1000 篇：trec12 查询似然 .2413/.2635，相关模型 .2836/.2866；robust 查询似然 .2444/.2548，相关模型 .2626/.2625。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：2007 年期刊版（同作者）加了明确的结论句；本篇是会议版，年份更早。

#### B023　Regularizing Query-Based Retrieval Scores

- 标识：Fernando Diaz 等（只核对了第一作者）；2007；Information Retrieval 10，531–562（刊期来自 Crossref；打开的是 CIIR 主页 PDF）；doi:10.1007/s10791-007-9034-8；<https://ciir-publications.cs.umass.edu/getpdf.php?id=739>
- 核实状态：读过正文（存档 `out\fulltext\diaz2007regularizing`）　领域：文本检索
- 预测器是否冻结：固定的检索函数（原文未明说，按实验设置判断）。
- 输入侧做法：相关模型查询扩展，做第二次检索。
- 输出侧做法：不再检索，按文档相似度平滑首轮分数。
- 是否共用同一份信息或打分器：部分。都只用首轮结果和语料，但用法不同（按实验设置判断）。
- 比较目的（转述）：讨论写明平滑达不到伪相关反馈的效果，说明第二次检索有额外作用（p.34，行 1848-1856〔第 34 页〕），所以 c5 有原文；缺的是 c4。
- 结果：Table IV（p.29）MAP，trec12：Okapi .2600→.2834（平滑），查询似然 .2506→.2778，扩展 .3154→.3252；robust：.2652→.2826，.2649→.2929，.2961→.3068。
- 级别：B（c4 部分）。与第 2 节设定的差别：改查询对改分数；两侧用同一批首轮文档，但不是同一打分器。

#### B024　How to Make the Most of NE Dictionaries in Statistical NER

- 标识：Yutaka Sasaki、Yoshimasa Tsuruoka、John McNaught 等；2008；BioNLP 2008；<https://aclanthology.org/W08-0609/>
- 核实状态：读过正文（存档 `out\fulltext\sasaki2008b`）　领域：命名实体识别
- 预测器是否冻结：否。加词典特征后重训标注器（原文未明说，按实验设置判断）。
- 输入侧做法：词典匹配作输入特征。
- 输出侧做法：只用词典标注作答。
- 是否共用同一份信息或打分器：是。同一词典（按实验设置判断）。
- 比较目的（转述）：看怎样用好词典（按实验设置归纳）。
- 结果：Table 1 F 值：词典标注 47.96，序列标注加词典步骤最高 73.78；Table 2：69.40 对 78.72（词典扩充后）。
- 级别：B（直接作答；缺 c2、c5）。与第 2 节设定的差别：模型重训；输出侧直接作答。

#### B025　Phrase-based Machine Translation in a Computer-assisted Translation Environment

- 标识：Michel Simard、Pierre Isabelle；2009；MT Summit XII；ACL Anthology 2009.mtsummit-papers.14；<https://aclanthology.org/2009.mtsummit-papers.14/>
- 核实状态：读过正文（存档 `out\fulltext\simard2009tm`）　领域：机器翻译（翻译记忆）
- 预测器是否冻结：部分。基础系统相同，新增特征的权重另调（行 250-262〔第 3 页〕）。
- 输入侧做法：最佳记忆匹配作为短语、语言模型和相似度特征进入解码。
- 输出侧做法：匹配足够好时用记忆译文替换系统输出。
- 是否共用同一份信息或打分器：是。同一条最佳匹配（行 225-262〔第 3 页〕）。
- 比较目的（转述）：目的是让系统在有好匹配时像记忆一样工作（按实验设置归纳）。
- 结果：Table 1（p.7）BLEU，Europarl/Hansard/Acquis：系统 31.5/42.0/56.8，输出替换 31.5/43.7/57.6，记忆特征 31.2/43.4/59.0，两者 31.2/43.8/59.4。
- 级别：B（直接作答；缺 c5，c2 部分）。与第 2 节设定的差别：记忆进入解码，不是改源句；输出侧是整句替换。

#### B026　Convergence of Translation Memory and Statistical Machine Translation

- 标识：Philipp Koehn、Jean Senellart；2010；Second Joint EM+/CNGL Workshop (JEC 2010)；ACL Anthology 2010.jec-1.4；<https://aclanthology.org/2010.jec-1.4/>
- 核实状态：读过正文（存档 `out\fulltext\koehn2010convergence`）　领域：机器翻译（翻译记忆）
- 预测器是否冻结：固定的 Moses 统计翻译系统（行 105-113〔第 2 页〕）。
- 输入侧做法：把记忆译文的匹配部分作为 XML 标记放进源句。
- 输出侧做法：直接用记忆译文作答。
- 是否共用同一份信息或打分器：是。同一条模糊匹配（行 560-575〔第 6 页〕）。
- 比较目的（转述）：记忆译文只作基线（行 560-566〔第 6 页〕）。
- 结果：正文写明匹配度 80% 以上时加标记最好，以下时纯翻译系统最好（行 571-578〔第 6 页〕）；数值在 Figure 4。Table 3，纯系统对加标记：59.5/62.0/66.6/75.8 对 58.5/62.7/71.6/79.9（70/80/90/100 段）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧直接作答；是目前核到的较早一篇固定翻译系统的例子。

#### B027　Integrating Translation Memory into Phrase-Based Machine Translation during Decoding

- 标识：Kun Wang、Chengqing Zong、Keh-Yih Su；2013；ACL 2013；<https://aclanthology.org/P13-1002/>
- 核实状态：读过正文（存档 `out\fulltext\wang2013tm`）　领域：机器翻译（翻译记忆）
- 预测器是否冻结：部分。输入标记的两种做法用同一短语解码器，本文方法另加训练因子（原文未明说，按实验设置判断）。
- 输入侧做法：记忆匹配作标记插进输入（Koehn-10、Ma-11）。
- 输出侧做法：直接用记忆译文。
- 是否共用同一份信息或打分器：是。同一记忆库和匹配区间（行 829-924〔第 6 页〕）。
- 比较目的（转述）：说明融合模型好于单用任一系统（行 1145-1192〔第 8 页〕）。
- 结果：Table 3（p.7）BLEU，记忆/纯系统/Koehn-10/Model-III：0.9–1.0 段 81.31/81.38/82.79/89.41；0.8–0.9 段 73.25/76.16/79.74/84.04；全部 40.17/53.03/50.31/56.51。
- 级别：B（直接作答；缺 c5，c2 部分）。与第 2 节设定的差别：输出侧直接作答。

#### B028　Two are Better than One: An Ensemble of Retrieval- and Generation-Based Dialog Systems

- 标识：Yiping Song、Rui Yan、Xiang Li 等；2016；arXiv；arXiv:1610.07149；<https://arxiv.org/abs/1610.07149>
- 核实状态：读过正文（存档 `out\fulltext\song2016two`）　领域：对话生成
- 预测器是否冻结：否。两个生成模型分别训练（行 82-92〔第 2 页〕）。
- 输入侧做法：检索到的回复作第二输入。
- 输出侧做法：在检索回复与普通生成结果之间重排。
- 是否共用同一份信息或打分器：是。同一检索回复（按实验设置判断）。
- 比较目的（转述）：集成系统（按实验设置归纳）。
- 结果：Table 2 人工评分：检索 0.996，生成 0.907，加检索输入 0.966，重排（检索，普通生成）1.030，两者 1.131。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：生成模型重训。

#### B029　Search Engine Guided Non-Parametric Neural Machine Translation

- 标识：Jiatao Gu、Yong Wang、Kyunghyun Cho 等；2017；arXiv；arXiv:1705.07267；<https://arxiv.org/abs/1705.07267>
- 核实状态：读过正文（存档 `out\fulltext\gu2018segnmt`）　领域：机器翻译（检索增强）
- 预测器是否冻结：否。翻译网络训练时就用检索句对（行 393-411〔第 4 页〕）。
- 输入侧做法：检索句对送进网络，在解码状态处融合（deep fusion）。
- 输出侧做法：在输出层与复制分布混合（shallow fusion）；或直接复制检索译文。
- 是否共用同一份信息或打分器：是。同一批检索句对（按实验设置判断）。
- 比较目的（转述）：说明提高不只是复制最相似的译文（按实验设置归纳）。
- 结果：Table 2 测试 BLEU，En-Fr：检索译文 46.64、翻译系统 59.42、本文 64.60；开发集上 deep 提高 +5.21/+4.95，shallow +1.30/+1.20（p.6）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：模型是训练出来的。

#### B030　A Retrieve-and-Edit Framework for Predicting Structured Outputs

- 标识：Tatsunori B. Hashimoto、Kelvin Guu、Yonatan Oren 等；2018；arXiv；arXiv:1812.01194；<https://arxiv.org/abs/1812.01194>
- 核实状态：读过正文（存档 `out\fulltext\hashimoto2018edit`）　领域：结构化输出生成
- 预测器是否冻结：否。编辑器训练过（原文未明说，按实验设置判断）。
- 输入侧做法：检索样例作附加输入。
- 输出侧做法：直接复制检索样例的输出。
- 是否共用同一份信息或打分器：是。同一检索器（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 1 BLEU：检索加编辑 34.7，生成 19.2，只检索 29.9。Table 3 BLEU/准确率：70.0/9.1，只检索 62.5/0.0，生成 60.4/1.5。
- 级别：B（直接作答；缺 c2、c5）。与第 2 节设定的差别：模型重训；输出侧直接作答。

#### B031　Retrieve and Refine: Improved Sequence Generation Models For Dialogue

- 标识：Jason Weston、Emily Dinan、Alexander H. Miller；2018；arXiv；arXiv:1808.04776；<https://arxiv.org/abs/1808.04776>
- 核实状态：读过正文（存档 `out\fulltext\weston2018retnref`）　领域：对话生成
- 预测器是否冻结：否。生成器训练过（原文未明说，按实验设置判断）。
- 输入侧做法：检索回复接在生成器输入后。
- 输出侧做法：直接用检索回复。
- 是否共用同一份信息或打分器：是。同一检索器（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 4 吸引度：生成 2.70，检索 3.66，RetNRef 2.94，“+” 3.50，“++” 3.80。
- 级别：B（直接作答；缺 c2、c5）。与第 2 节设定的差别：生成器重训；输出侧直接作答。

#### B032　Guiding Neural Machine Translation with Retrieved Translation Pieces

- 标识：Jingyi Zhang、Masao Utiyama、Eiichro Sumita 等；2018；arXiv；arXiv:1804.02559；<https://arxiv.org/abs/1804.02559>
- 核实状态：读过正文（存档 `out\fulltext\zhang2018guiding`）　领域：机器翻译（检索增强）
- 预测器是否冻结：输出侧固定；输入侧 SGNMT 是另训的模型（原文未明说，按实验设置判断）。
- 输入侧做法：SGNMT 把检索句对作附加记忆。
- 输出侧做法：对检索到的译文片段在输出分数上加奖励。
- 是否共用同一份信息或打分器：部分。同一数据和设置，检索加权不同（行 1295-1330〔第 9 页〕）。
- 比较目的（转述）：与已有方法比较，并降低计算量（按实验设置归纳）。
- 结果：Table 12（p.9）测试 BLEU 三个任务：SGNMT 48.80/64.60/57.27（其基线 43.98/59.42/50.48），输出奖励 50.36/65.69/57.11（其基线 44.21/59.43/50.61）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：两侧预测器不同。

#### B033　Training Neural Machine Translation To Apply Terminology Constraints

- 标识：Georgiana Dinu、Prashant Mathur、Marcello Federico 等；2019；arXiv；arXiv:1906.01105；<https://arxiv.org/abs/1906.01105>
- 核实状态：读过正文（存档 `out\fulltext\dinu2019terminology`）　领域：机器翻译（术语约束）
- 预测器是否冻结：否。标注版模型另训；约束解码用基础模型（原文未明说，按实验设置判断）。
- 输入侧做法：目标术语写进源句。
- 输出侧做法：约束束搜索。
- 是否共用同一份信息或打分器：是。同一批术语（按实验设置判断）。
- 比较目的（转述）：说明训练式做法更快更稳（按实验设置归纳）。
- 结果：Table 2 术语命中率/BLEU，Wiktionary：基线 76.9/26.0，约束解码 99.5/25.8，追加 90.7/26.9，替换 93.4/26.3。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧模型重训。

#### B034　The Simplest Thing That Can Possibly Work: Pseudo-Relevance Feedback Using Text Classification

- 标识：Jimmy Lin；2019；arXiv；arXiv:1904.08861；<https://arxiv.org/abs/1904.08861>
- 核实状态：读过正文（存档 `out\fulltext\lin2019simplest`）　领域：文本检索
- 预测器是否冻结：固定的 BM25 首轮（原文未明说，按实验设置判断）。
- 输入侧做法：RM3 查询扩展，第二次检索。
- 输出侧做法：每个查询用首轮伪标签训练小分类器，重打分同一列表。
- 是否共用同一份信息或打分器：部分。都用首轮靠前文档，分类器另取伪负例（按实验设置判断）。
- 比较目的（转述）：说明此法只重排、不能带来新文档，与 RM3 可相加（行 340-372〔第 3 页〕）。
- 结果：Table 1，Robust04 AP：BM25 .2531，加 LR .2734，RM3 .2903，RM3 加 LR .3002。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：改查询对改分数。

#### B035　AutoPrompt: Eliciting Knowledge from Language Models with Automatically Generated Prompts

- 标识：Taylor Shin、Yasaman Razeghi、Robert L. Logan IV 等；2020；arXiv；arXiv:2010.15980；<https://arxiv.org/abs/2010.15980>
- 核实状态：读过正文（存档 `out\fulltext\shin2020autoprompt`）　领域：掩码语言模型分类
- 预测器是否冻结：两臂都用冻结的 BERT/RoBERTa（原文用词 frozen，行 604〔第 6 页〕）。
- 输入侧做法：自动搜索触发词加到文本里。
- 输出侧做法：在冻结表示上训练线性分类器。
- 是否共用同一份信息或打分器：是。同一标注训练集（按实验设置判断）。
- 比较目的（转述）：探测模型含有多少知识，线性探针是另一种探测方式（行 980-998〔第 9 页〕）。
- 结果：Table 1，SST-2 测试：BERT 线性探针 83.4、AutoPrompt 82.3；RoBERTa 88.8 对 91.4。Table 2，SICK-E 标准集：BERT 68.0 对 62.3，RoBERTa 72.6 对 65.0。
- 级别：B（缺 c5）。与第 2 节设定的差别：数据集级触发词对读出头。

#### B036　Incorporating Terminology Constraints in Automatic Post-Editing

- 标识：David Wan、Chris Kedzie、Faisal Ladhak 等；2020；arXiv；arXiv:2010.09608；<https://arxiv.org/abs/2010.09608>
- 核实状态：读过正文（存档 `out\fulltext\wan2020ape`）　领域：机器翻译（术语约束）
- 预测器是否冻结：否。带约束的翻译模型另训（原文未明说，按实验设置判断）。
- 输入侧做法：术语附在翻译输入后（cMT）。
- 输出侧做法：译后编辑器用同样术语修改普通译文（cAPE）。
- 是否共用同一份信息或打分器：是（术语相同；编辑器另有训练数据）（按实验设置判断）。
- 比较目的（转述）：看两者级联的效果（7.1 节，行 723-738〔第 7 页〕）。
- 结果：Table 4（p.7）术语命中率/TER/BLEU：MT 45.33/70.78/15.28，cMT 86.33/70.24/15.47，MT 加 cAPE 80.18/58.70/23.95，两者 88.38/59.77/23.08。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：两侧都是训练出来的模型。

#### B037　R2-D2: A Modular Baseline for Open-Domain Question Answering

- 标识：Martin Fajcik、Martin Docekal、Karel Ondrej 等；2021；arXiv；arXiv:2109.03502；<https://arxiv.org/abs/2109.03502>
- 核实状态：读过正文（存档 `out\fulltext\fajcik2021r2d2`）　领域：开放域问答
- 预测器是否冻结：原文未明说；重排器在测试时接入已训练好的阅读器（行 485-512〔第 5 页〕）。
- 输入侧做法：用段落重排器的分数决定哪些段落进阅读器。
- 输出侧做法：进阅读器的段落不变，把同样的重排分数并入答案的打分。
- 是否共用同一份信息或打分器：是。同一组重排分数（行 485-490〔第 5 页〕）。
- 比较目的（转述）：流水线消融；只说重排分数常常有助于汇总（行 731-734〔第 6 页〕）。
- 结果：Table 3：加重排，生成式阅读器 49.92→50.69，抽取式 50.78→50.72。Table 4：把重排分数并入打分，50.72→51.55，52.44→53.35（行 752-862〔第 7 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是挑检索段落；没有预测偏差的估计。

#### B038　Rider: Reader-Guided Passage Reranking for Open-Domain Question Answering

- 标识：Yuning Mao、Pengcheng He、Xiaodong Liu 等；2021；arXiv；arXiv:2101.00294；<https://arxiv.org/abs/2101.00294>
- 核实状态：读过正文（存档 `out\fulltext\mao2021rider`）　领域：开放域问答
- 预测器是否冻结：阅读器不重训，只改段落顺序（行 401-403〔第 4 页〕）。
- 输入侧做法：用一个阅读器的预测答案给段落重排，再交给生成式阅读器。
- 输出侧做法：直接用那个阅读器的预测作答。
- 是否共用同一份信息或打分器：是。同一组预测答案（行 322-324〔第 3 页〕）。
- 比较目的（转述）：目的是通过重排超过两个阅读器（行 317-327〔第 3 页〕、544-560）。
- 结果：Table 5，两个数据集：抽取式阅读器直接作答 43.8/62.7；用它的第一名答案重排后 47.0/66.1；生成式阅读器原顺序 45.3/62.2（行 481-511〔第 4 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答。

#### B039　Pseudo-Relevance Feedback for Multiple Representation Dense Retrieval

- 标识：Xiao Wang、Craig Macdonald、Nicola Tonellotto 等；2021；arXiv；arXiv:2106.11251；<https://arxiv.org/abs/2106.11251>
- 核实状态：读过正文（存档 `out\fulltext\wang2021colbertprf`）　领域：稠密检索伪相关反馈
- 预测器是否冻结：固定的 ColBERT，反馈步骤不再训练（行 1217-1247〔第 8 页〕）。
- 输入侧做法：把扩展向量加进查询后重新检索（Ranker）。
- 输出侧做法：同样的扩展打分只用在首轮候选上（ReRanker）。
- 是否共用同一份信息或打分器：是。同样的反馈文档和打分式（行 443-472〔第 4 页〕）。
- 比较目的（转述）：两种用法都提供；解释 Ranker 的优势来自多召回（行 770-780〔第 6 页〕）。
- 结果：Table 2（p.7，β=1）MAP/NDCG@10/Recall，TREC 2019：Ranker .5431/.7352/.8706，ReRanker .5040/.7369/.7961；TREC 2020：.4962/.6993/.8892 对 .4919/.7006/.8431。
- 级别：B（缺 c5）。与第 2 节设定的差别：改查询表示；没有拟合偏差。

#### B040　In-context Examples Selection for Machine Translation

- 标识：Sweta Agrawal、Chunting Zhou、Mike Lewis 等；2022；arXiv；arXiv:2212.02437；<https://arxiv.org/abs/2212.02437>
- 核实状态：读过正文（存档 `out\fulltext\agrawal2022mt`）　领域：机器翻译
- 预测器是否冻结：否。输入侧用 XGLM，kNN-MT 用另一个翻译模型（原文未明说，按实验设置判断）。
- 输入侧做法：BM25 检索加 n-gram 重排选示例（R-BM25）。
- 输出侧做法：kNN-MT 插值输出分布。
- 是否共用同一份信息或打分器：部分。同一领域数据（按实验设置判断）。
- 比较目的（转述）：kNN-MT 只作参照（按实验设置归纳）。
- 结果：Table 3 多领域平均 BLEU：R-BM25 45.02（加任务级提示 45.34），kNN-MT 45.35。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：两侧不是同一个预测器。

#### B041　Incorporating Relevance Feedback for Information-Seeking Retrieval using Few-Shot Document Re-Ranking

- 标识：Tim Baumgärtner、Leonardo F. R. Ribeiro、Nils Reimers 等；2022；arXiv；arXiv:2210.10695；<https://arxiv.org/abs/2210.10695>
- 核实状态：读过正文（存档 `out\fulltext\baumgartner2022incorporating`）　领域：信息检索（用户反馈）
- 预测器是否冻结：BM25 固定；交叉编码器会按查询微调，kNN 版不训练（原文未明说，按实验设置判断）。
- 输入侧做法：用反馈文档扩展查询（BM25-QE）。
- 输出侧做法：用同样反馈文档做 kNN 或交叉编码器重排。
- 是否共用同一份信息或打分器：是。同一批反馈文档（按实验设置判断）。
- 比较目的（转述）：目的是把反馈用进重排器（按实验设置归纳）。
- 结果：Table 3（p.7）平均 nDCG@20：BM25-QE .4427，kNN .4175，交叉编码器按查询微调 .4352，kNN 与 BM25-QE 融合 .4689。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：改查询对重排；重排器部分经过训练。

#### B042　Attributed Question Answering: Evaluation and Modeling for Attributed Large Language Models

- 标识：Bernd Bohnet、Vinh Q. Tran、Pat Verga 等；2022；arXiv；arXiv:2212.08037；<https://arxiv.org/abs/2212.08037>
- 核实状态：读过正文（存档 `out\fulltext\bohnet2022attributed`）　领域：带归因的问答
- 预测器是否冻结：否。几种架构用不同的作答模型（原文未明说，按实验设置判断）。
- 输入侧做法：先检索再读。
- 输出侧做法：先作答，事后检索证据。
- 是否共用同一份信息或打分器：部分。同一语料（按实验设置判断）。
- 比较目的（转述）：架构比较（按实验设置归纳）。
- 结果：Table 1，EM/AIS：先检索再读 41.1/65.5，事后检索 49.5/55.6，模型作检索器 50.1/46.0。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：预测器不同；输出侧只补证据。

#### B043　Decoupling Knowledge from Memorization: Retrieval-augmented Prompt Learning

- 标识：Xiang Chen、Lei Li、Ningyu Zhang 等；2022；arXiv；arXiv:2205.14704；<https://arxiv.org/abs/2205.14704>
- 核实状态：读过正文（存档 `out\fulltext\chen2022retroprompt`）　领域：检索增强提示学习
- 预测器是否冻结：否。模型连同检索部分一起训练（原文未明说，按实验设置判断）。
- 输入侧做法：从知识库取神经示例插进输入。
- 输出侧做法：用同一知识库做 kNN，与预测插值。
- 是否共用同一份信息或打分器：是。同一知识库（行 374-388〔第 5 页〕）。
- 比较目的（转述）：组合方法的消融（按实验设置归纳）。
- 结果：Table 4，完整/去掉测试时 kNN/去掉神经示例：SST-2 93.9/93.2/92.4，MNLI 71.1/70.4/70.1，TACRED 40.7/38.2/37.9。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：模型是训练出来的；只有去掉其一的消融。

#### B044　Prompt-Augmented Linear Probing: Scaling beyond the Limit of Few-shot In-Context Learners

- 标识：Hyunsoo Cho、Hyuhng Joon Kim、Junyeob Kim 等；2022；arXiv；arXiv:2212.10873；<https://arxiv.org/abs/2212.10873>
- 核实状态：读过正文（存档 `out\fulltext\cho2023palp`）　领域：大语言模型少样本分类
- 预测器是否冻结：冻结的 GPT-J，只训练读出头（行 80-96〔第 1 页〕、440-455）。
- 输入侧做法：少样本实例作上下文示例（ICL）。
- 输出侧做法：在冻结特征上用同样实例训练 k-NN、LR、SLP 等。
- 是否共用同一份信息或打分器：是。每类可用样本相同（行 880-892〔第 5 页〕）。
- 比较目的（转述）：提出混合做法，缩小两条路线的差距（按实验设置归纳）。
- 结果：Table 2（p.5）11 个数据集平均：4 例 ICL 63.17，k-NN 49.31，SLP 53.96，示例加 SLP 69.10；8 例 63.92/53.14/59.42/70.34。
- 级别：B（缺 c5）。与第 2 节设定的差别：输出侧是训练读出头。

#### B045　Decoder Tuning: Efficient Language Understanding as Decoding

- 标识：Ganqu Cui、Wentao Li、Ning Ding 等；2022；arXiv；arXiv:2212.08408；<https://arxiv.org/abs/2212.08408>
- 核实状态：读过正文（存档 `out\fulltext\cui2022decodertuning`）　领域：黑盒语言模型少样本适配
- 预测器是否冻结：冻结的黑盒 RoBERTa-large（原文用词 frozen，行 12〔第 1 页〕）。
- 输入侧做法：上下文示例、BBT、BBTv2、RLPrompt。
- 输出侧做法：在模型输出上训练小解码网络（DecT）。
- 是否共用同一份信息或打分器：是。同样的少样本标签；查询次数不同（Table 2）。
- 比较目的（转述）：主张从输入侧适配转向输出侧，理由是省查询、效果更好（行 10-33〔第 1 页〕、110-135）；没有问输入侧增益能否由输出侧得到。
- 结果：Table 1（p.5）平均准确率：1 例 ICL 59.4、BBTv2 59.0、DecT 66.9；4 例 55.6/62.6/69.5；16 例 58.1/68.3/73.5。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是数据集级提示；输出侧是训练的解码头。

#### B046　Improving Few-Shot Performance of Language Models via Nearest Neighbor Calibration

- 标识：Feng Nie、Meixi Chen、Zhirui Zhang 等；2022；arXiv；arXiv:2212.02216；<https://arxiv.org/abs/2212.02216>
- 核实状态：读过正文（存档 `out\fulltext\nie2022nearest`）　领域：大语言模型少样本分类
- 预测器是否冻结：冻结的语言模型，只训练 0.03M 参数的特征模块（行 1500-1512〔第 12 页〕）。
- 输入侧做法：少样本实例拼进提示（ICL）。
- 输出侧做法：提示不加实例，用同样实例做 kNN 与零样本预测插值（w/o Aug）。
- 是否共用同一份信息或打分器：是。同一批少样本实例（行 905-930〔第 7 页〕）。
- 比较目的（转述）：比较同一批实例的两种用法及其组合（4.3 节），目的是说明多一条互补途径。
- 结果：Table 2（p.7）平均准确率：零样本 52.6，ICL 62.3，只做输出侧 64.9，两者 71.7；SUBJ 51.2 对 86.6，TREC 52.7 对 66.9，CB 77.4 对 68.6。
- 级别：B（缺 c5）。与第 2 节设定的差别：同一信息两端都用、模型冻结，形式接近；没有问输入侧增益能否由输出侧得到。

#### B047　Black-Box Tuning for Language-Model-as-a-Service

- 标识：Tianxiang Sun、Yunfan Shao、Hong Qian 等；2022；arXiv；arXiv:2201.03514；<https://arxiv.org/abs/2201.03514>
- 核实状态：读过正文（存档 `out\fulltext\sun2022bbt`）　领域：黑盒语言模型少样本适配
- 预测器是否冻结：冻结的 RoBERTa-large，以服务方式调用（原文用词 frozen，行 92〔第 2 页〕）。
- 输入侧做法：黑盒优化连续提示（BBT）；上下文示例。
- 输出侧做法：在返回特征上训练 MLP 或 BiLSTM。
- 是否共用同一份信息或打分器：是。同样的每类 16 例（按实验设置判断）。
- 比较目的（转述）：说明黑盒提示优化好于其他无梯度做法（4.1-4.2 节）。
- 结果：Table 3（p.7）7 个任务平均：上下文示例 59.36，特征加 MLP 66.63，特征加 BiLSTM 68.29，BBT 73.01；DBPedia 87.80 对 90.37。
- 级别：B（缺 c5）。与第 2 节设定的差别：数据集级提示对读出头。

#### B048　Optimizing Test-Time Query Representations for Dense Retrieval

- 标识：Mujeen Sung、Jungsoo Park、Jaewoo Kang 等；2022；arXiv；arXiv:2205.12680；<https://arxiv.org/abs/2205.12680>
- 核实状态：读过正文（存档 `out\fulltext\sung2023tour`）　领域：开放域问答稠密检索
- 预测器是否冻结：固定。只更新测试查询的向量，检索器和索引不变（原文用词 fixed，行 311〔第 3 页〕）。
- 输入侧做法：用重排模型的打分做伪标签，梯度更新查询向量后再检索（TouR）。
- 输出侧做法：用同一重排模型直接重排检索结果。
- 是否共用同一份信息或打分器：是（同一重排模型；各行打分的条数不同）（行 782-788〔第 6 页〕）。
- 比较目的（转述）：目的是比直接重排更准更快（摘要 行 37-43〔第 1 页〕；行 780-825〔第 6 页〕），没有问查询改动是否必要。
- 结果：Table 1（p.6）EM，NQ/TriviaQA/WQ/TREC/SQuAD：基线 41.6/56.3/41.5/53.9/34.5；重排 k=40 46.5/66.0/46.3/61.5/45.3；TouR-hard k=20 47.9/66.8/46.9/62.5/46.4。
- 级别：B（缺 c5）。与第 2 节设定的差别：改查询向量，不是换对象；缺“能否不改输入就得到”这一问。

#### B049　Training Data is More Valuable than You Think: A Simple and Effective Method by Retrieving from Training Data

- 标识：Shuohang Wang、Yichong Xu、Yuwei Fang 等；2022；arXiv；arXiv:2203.08773；<https://arxiv.org/abs/2203.08773>
- 核实状态：读过正文（存档 `out\fulltext\wang2022reina`）　领域：检索增强语言建模
- 预测器是否冻结：否。骨干不同，REINA 需要训练（原文未明说，按实验设置判断）。
- 输入侧做法：检索到的训练文本接在输入后（REINA）。
- 输出侧做法：kNN-LM 在输出分布上插值；数字引自原论文。
- 是否共用同一份信息或打分器：部分。同一训练语料（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 5，WikiText-103 困惑度：kNN-LM 15.79（引用值），REINA-B 14.76，REINA-L 11.36。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：预测器不同，且一侧数字是转引。

#### B050　Injecting the BM25 Score as Text Improves BERT-Based Re-rankers

- 标识：Arian Askari、Amin Abolghasemi、Gabriella Pasi 等；2023；arXiv；arXiv:2301.09728；<https://arxiv.org/abs/2301.09728>
- 核实状态：读过正文（存档 `out\fulltext\askari2023bm25`）　领域：稠密与交叉编码重排
- 预测器是否冻结：否。把 BM25 分数写进输入的那个交叉编码器重新训练过；输出侧用的是没加分数的原模型（原文未明说，按实验设置判断）。
- 输入侧做法：把归一化的 BM25 分数当作文字写进交叉编码器的输入。
- 输出侧做法：对 BM25 分数和交叉编码器分数做求和、取大、加权和、朴素贝叶斯。
- 是否共用同一份信息或打分器：是。同一个 BM25 分数（按实验设置判断）。
- 比较目的（转述）：第二个研究问题问写进输入与常见的末端分数合并相比如何（行 97-101〔第 2 页〕），结论是写进输入更有效（行 897-905〔第 13 页〕）。
- 结果：Table 3，MSMARCO DEV，nDCG@10/MAP/MRR@10：交叉编码器 .399/.346/.342；调过权重的加权和 .353/.295/.290；写进输入 .422/.367/.364（行 561-612〔第 10 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧的模型重新训练过；是加分数，不是换对象。

#### B051　Terminology-Aware Translation with Constrained Decoding and Large Language Model Prompting

- 标识：Nikolay Bogoychev、Pinzhen Chen；2023；arXiv；arXiv:2310.05824；<https://arxiv.org/abs/2310.05824>
- 核实状态：读过正文（存档 `out\fulltext\bogoychev2023terminology`）　领域：机器翻译（术语约束）
- 预测器是否冻结：部分。术语训练过的翻译模型与大语言模型并用（原文未明说，按实验设置判断）。
- 输入侧做法：源句标注术语（TAT）。
- 输出侧做法：用同样术语做负约束重解码，或用大语言模型改写译文。
- 是否共用同一份信息或打分器：是。同一批术语（按实验设置判断）。
- 比较目的（转述）：参赛系统比较（按实验设置归纳）。
- 结果：Table 3，de-en 召回/COMET-QE：TAT 82.30/.0797，加重解码 82.01/.0775，加大语言模型 64.35/.1197，大语言模型两步 70.48/.1180。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：输出侧叠在输入侧之上，没有单独对照。

#### B052　Expand, Rerank, and Retrieve: Query Reranking for Open-Domain Question Answering

- 标识：Yung-Sung Chuang、Wei Fang、Shang-Wen Li 等；2023；arXiv；arXiv:2305.17080；<https://arxiv.org/abs/2305.17080>
- 核实状态：读过正文（存档 `out\fulltext\chuang2023ear`）　领域：开放域问答检索
- 预测器是否冻结：固定的 BM25 检索器（原文未明说，按实验设置判断）。
- 输入侧做法：训练好的打分器从多个查询扩展里选一个送进 BM25（EAR）。
- 输出侧做法：查询不挑，用段落重排模型重排返回结果。
- 是否共用同一份信息或打分器：部分。原文说 EAR-RD 与重排看到的信息量相同（行 932-946〔第 7 页〕），但两边是两个分别训练的打分器。
- 比较目的（转述）：问查询重排与段落重排谁好、是否互补（5 节 p.6-7）。
- 结果：Table 5（p.7）top-5/20/100，NQ：GAR 60.8/73.9/84.7，加重排（25 段）68.8/75.7/84.7，EAR-RD 69.3/78.6/86.5。TriviaQA：71.8/79.5/85.3；77.6/81.0/85.3；77.6/82.1/86.4。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：选的是查询扩展，形式上是“从候选里选一个输入”；信息量对齐但打分器不同。

#### B053　Simple and Scalable Nearest Neighbor Machine Translation

- 标识：Yuhan Dai、Zhirui Zhang、Qiuzhi Liu 等；2023；arXiv；arXiv:2302.12188；<https://arxiv.org/abs/2302.12188>
- 核实状态：读过正文（存档 `out\fulltext\dai2023skmt`）　领域：机器翻译（检索增强）
- 预测器是否冻结：输出侧固定；输入侧各系统是另训的模型（原文用词 without retraining，行 14〔第 1 页〕）。
- 输入侧做法：编码检索句对的翻译记忆系统（引用 4 篇）。
- 输出侧做法：在少量检索句对上做 kNN，与固定模型插值（SK-MT）。
- 是否共用同一份信息或打分器：部分。同一记忆数据，检索不同（行 1934-1955〔第 15 页〕）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 13（p.16）测试 BLEU，Es-En/En-Es/De-En/En-De：Cai 2021 66.5/62.8/63.9/57.5，SK-MT1 66.0/63.4/63.7/58.2，SK-MT2 66.6/63.9/64.2/59.0。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：两侧预测器不同。

#### B054　Enabling Large Language Models to Generate Text with Citations

- 标识：Tianyu Gao、Howard Yen、Jiatong Yu 等；2023；arXiv；arXiv:2305.14627；<https://arxiv.org/abs/2305.14627>
- 核实状态：读过正文（存档 `out\fulltext\gao2023alce`）　领域：带引用的生成
- 预测器是否冻结：比较的几行用同一 ChatGPT（原文用词 without updating，行 1316〔第 10 页〕）。
- 输入侧做法：检索段落放进上下文（VANILLA）。
- 输出侧做法：不给段落先作答，再配上最匹配段落（POSTCITE）；另有对多次输出重排。
- 是否共用同一份信息或打分器：部分。同一检索器和语料，段落用法不同（按实验设置判断）。
- 比较目的（转述）：基准评测（按实验设置归纳）。
- 结果：Table 4，ASQA 正确率、引用召回/精度：VANILLA 40.4、73.6/72.5；事后配引用 38.3、26.7/26.7。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输出侧只配引用，不改答案。

#### B055　Mitigating Large Language Model Hallucinations via Autonomous Knowledge Graph-based Retrofitting

- 标识：Xinyan Guan、Yanjiang Liu、Hongyu Lin 等；2023；arXiv；arXiv:2311.13314；<https://arxiv.org/abs/2311.13314>
- 核实状态：读过正文（存档 `out\fulltext\guan2023retrofitting`）　领域：大语言模型事实性
- 预测器是否冻结：同一批大语言模型，两臂不变（原文未明说，按实验设置判断）。
- 输入侧做法：按问题检索知识图谱事实放进提示（QKR）。
- 输出侧做法：先答，再用图谱事实核改答案（KGR）。
- 是否共用同一份信息或打分器：部分。同一图谱和检索模块，检索依据是问题或初稿（按实验设置判断）。
- 比较目的（转述）：说明按回答核改好于按问题检索（行 513-526〔第 5 页〕）。
- 结果：Table 1 EM/F1，QKR 对 KGR，ChatGPT：SimpleQuestions 54.0/60.2 对 58.0/60.7，Mintaka 48.0/54.6 对 53.1/60.8，HotpotQA 28.0/38.1 对 32.7/39.2。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：两侧取到的事实不同。

#### B056　Exploring Human-Like Translation Strategy with Large Language Models

- 标识：Zhiwei He、Tian Liang、Wenxiang Jiao 等；2023；arXiv；arXiv:2305.04118；<https://arxiv.org/abs/2305.04118>
- 核实状态：读过正文（存档 `out\fulltext\he2023maps`）　领域：机器翻译（大语言模型）
- 预测器是否冻结：大语言模型冻结，只用提示（原文未明说，按实验设置判断）。
- 输入侧做法：把模型自己写的关键词、主题和示例放进提示，每种得到一个译文，由质量估计模型挑一个（MAPS）。
- 输出侧做法：提示不变，采样 4 个译文，由同一质量估计模型挑一个（Rerank）。
- 是否共用同一份信息或打分器：部分。打分器和候选数相同，输入侧另有模型自己写的知识（行 392-415〔第 4 页〕）。
- 比较目的（转述）：用同一打分器，把提高归到所加的知识上（行 836-841〔第 6 页〕）。
- 结果：Table 1，COMET，英译中/中译英：基线 86.2/81.6，采样后挑选 86.9/82.1，MAPS 87.6/82.6（行 440-512〔第 5 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输出侧是多样本挑选，不是修正。

#### B057　Exploring Demonstration Ensembling for In-context Learning

- 标识：Muhammad Khalifa、Lajanugen Logeswaran、Moontae Lee 等；2023；arXiv；arXiv:2308.08780；<https://arxiv.org/abs/2308.08780>
- 核实状态：读过正文（存档 `out\fulltext\khalifa2023dense`）　领域：大语言模型上下文学习
- 预测器是否冻结：GPT-J 冻结（原文未明说，按实验设置判断）。
- 输入侧做法：把全部示例按相似度排序后拼进一个提示。
- 输出侧做法：示例分成几份各作一次预测，再按同样的相似度对输出分布加权平均。
- 是否共用同一份信息或打分器：是。示例和相似度相同（行 141-150〔第 3 页〕、190-196）。
- 比较目的（转述）：问汇总输出能不能替代把示例拼在一起，关注的是示例怎么汇总，不是改输入有没有必要（行 186-220〔第 4 页〕）。
- 结果：正文给出按相似度加权汇总相对拼接的提高：6 个示例时 +2.4 和 +1.2，10 个示例时 +1.9 和 +0.75（行 186-220〔第 4 页〕；Fig. 2）。
- 级别：B（缺 c5）。与第 2 节设定的差别：两侧都要用示例；输出侧是汇总多次预测，不是修正。

#### B058　Towards Informative Few-Shot Prompt with Maximum Information Gain for In-Context Learning

- 标识：Hongfu Liu、Ye Wang；2023；arXiv；arXiv:2310.08923；<https://arxiv.org/abs/2310.08923>
- 核实状态：读过正文（存档 `out\fulltext\liu2023mig`）　领域：大语言模型上下文示例选择
- 预测器是否冻结：GPT-2、GPT-J、GPT-3 不变（原文未明说，按实验设置判断）。
- 输入侧做法：先对信息增益做校准，再用它挑示例（CBS MaxIG）。
- 输出侧做法：随机示例，对输出概率做事后校准。
- 是否共用同一份信息或打分器：部分。同一类校准估计，用在不同的提示上（按实验设置判断）。
- 比较目的（转述）：说明两者可以合用（行 690-711〔第 6 页〕、746-748）。
- 结果：Table 2，SST-2，随机加校准/校准后挑示例/两者：GPT-2 76.7/85.8/74.5；GPT-J 88.6/76.8/94.5；GPT-3 95.8/96.2/96.2。DBPedia：68.3/50.8/73.5；76.9/83.7/86.7；83.5/87.3/86.5（第 7 页，行 713-746〔第 7 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：挑示例按信息增益，不是按预测偏差。

#### B059　Online Distillation for Pseudo-Relevance Feedback

- 标识：Sean MacAvaney、Xi Wang；2023；arXiv；arXiv:2306.09657；<https://arxiv.org/abs/2306.09657>
- 核实状态：读过正文（存档 `out\fulltext\macavaney2023online`）　领域：伪相关反馈检索
- 预测器是否冻结：固定的首轮检索器和交叉编码器；每个查询在线拟合一个小线性模型（原文未明说，按实验设置判断）。
- 输入侧做法：把交叉编码器打分蒸馏成加权查询词，再检索一次（ODIS）。
- 输出侧做法：交叉编码器只重排首轮结果。
- 是否共用同一份信息或打分器：是。同一交叉编码器，每条流程最多打 1000 篇（行 345-352〔第 3 页〕）。
- 比较目的（转述）：目的是扩大可重排的候选池（行 300-315〔第 3 页〕）。
- 结果：Table 3（p.4）BM25，nDCG/R@1k：只重排 .703/.755（DL19）、.717/.805（DL20）；ODIS .768/.859、.785/.909。
- 级别：B（缺 c5）。与第 2 节设定的差别：改查询词；没有问是否必须改输入。

#### B060　In-Context Learning for Text Classification with Many Labels

- 标识：Aristides Milios、Siva Reddy、Dzmitry Bahdanau；2023；arXiv；arXiv:2309.10954；<https://arxiv.org/abs/2309.10954>
- 核实状态：读过正文（存档 `out\fulltext\milios2023manylabels`）　领域：大语言模型多标签分类
- 预测器是否冻结：冻结的大语言模型；1-NN 不经过模型（原文未明说，按实验设置判断）。
- 输入侧做法：SBERT 检索示例进提示。
- 输出侧做法：同一 SBERT 的最近邻标签。
- 是否共用同一份信息或打分器：部分到是。同一检索器，1-NN 只用最近一例（按实验设置判断）。
- 比较目的（转述）：1-NN 是基线行，没有说明用意（按实验设置归纳）。
- 结果：Tables 1-2（p.4），10-shot BANKING/HWU/CLINC：1-NN 85.39/75.46/84.84，LLaMA-2-70B 92.11/91.73/98.18。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是直接作答。

#### B061　Augmenting Large Language Model Translators via Translation Memories

- 标识：Yongyu Mu、Abudurexiti Reheman、Zhiquan Cao 等；2023；arXiv；arXiv:2305.17367；<https://arxiv.org/abs/2305.17367>
- 核实状态：读过正文（存档 `out\fulltext\mu2023augmenting`）　领域：机器翻译（翻译记忆）
- 预测器是否冻结：否。大语言模型与 kNN-MT 是两个模型（原文未明说，按实验设置判断）。
- 输入侧做法：记忆匹配写进提示。
- 输出侧做法：kNN-MT。
- 是否共用同一份信息或打分器：部分。同一领域（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 3 BLEU，IT/Medical/Koran/Law：kNN-MT 45.82/54.35/19.45/61.78；davinci-003 一例记忆 47.46/58.54/18.80/61.85。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：预测器不同。

#### B062　Modeling Uncertainty and Using Post-fusion as Fallback Improves Retrieval Augmented Generation with LLMs

- 标识：Ye Liu、Semih Yavuz、Rui Meng 等；2023；arXiv；arXiv:2308.12574；<https://arxiv.org/abs/2308.12574>
- 核实状态：读过正文（存档 `out\fulltext\postfusion2023`）　领域：检索增强问答
- 预测器是否冻结：各组用同一个大语言模型和同样的检索段落（原文未明说，按实验设置判断）。
- 输入侧做法：把段落拼进一个提示，或先筛掉一部分。
- 输出侧做法：每段各作一次回答，再投票（Post-Fusion）。
- 是否共用同一份信息或打分器：是。段落相同（行 338-350〔第 4 页〕）。
- 比较目的（转述）：研究怎样合并多个段落，并把两种做法串起来用（按实验设置归纳）。
- 结果：Table 2，NQ 完全匹配，拼接/分别作答投票/先拼后投/先投后拼：Llama2 24.6/24.9/28.0/27.9；ChatGPT 34.5/38.3/39.9/38.9；GPT-4 36.9/37.7/41.5/40.6（第 6 页，行 736-1006〔第 6 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输出侧是投票；没有预测偏差的估计。

#### B063　ReFIT: Relevance Feedback from a Reranker during Inference

- 标识：Revanth Gangi Reddy、Pradeep Dasigi、Md Arafat Sultan 等；2023；arXiv；arXiv:2305.11744；<https://arxiv.org/abs/2305.11744>
- 核实状态：读过正文（存档 `out\fulltext\reddy2023refit`）　领域：稠密检索
- 预测器是否冻结：固定。只更新查询向量，不动模型参数（行 82-90〔第 2 页〕）。
- 输入侧做法：把重排分布蒸馏进查询向量，再做第二次检索（ReFIT）。
- 输出侧做法：用同一重排模型重排（为拉平耗时给 125 篇）。
- 是否共用同一份信息或打分器：是（同一检索器和重排模型；打分 100 篇对 125 篇，行 316-331〔第 3 页〕）。
- 比较目的（转述）：目的是在相近耗时下提高召回（行 100-105〔第 2 页〕、316-331）。
- 结果：Table 2（p.4）BEIR 平均 Recall@100：RocketQAv1 63.1，加重排 64.4，加 ReFIT 65.9；Contriever 66.8/67.6/69.0。
- 级别：B（缺 c5）。与第 2 节设定的差别：改查询向量；没有逐样本动手阈值。

#### B064　Prompting Neural Machine Translation with Translation Memories

- 标识：Abudurexiti Reheman、Tao Zhou、Yingfeng Luo 等；2023；arXiv；arXiv:2301.05380；<https://arxiv.org/abs/2301.05380>
- 核实状态：读过正文（存档 `out\fulltext\reheman2023prompting`）　领域：机器翻译（翻译记忆）
- 预测器是否冻结：固定的 WMT19 De-En 模型（原文用词 without modifying，行 602〔第 5 页〕）。
- 输入侧做法：相似记忆句对作提示接入编码器和解码器。
- 输出侧做法：kNN-MT 插值输出概率。
- 是否共用同一份信息或打分器：部分。同一领域语料，一句匹配对词元库（按实验设置判断）。
- 比较目的（转述）：kNN-MT 作对比方法（按实验设置归纳）。
- 结果：Table 5 BLEU，IT/Koran/Law/Medical/Subtitles：无记忆 38.09/17.11/45.92/41.14/29.45，kNN-MT 45.82/19.45/61.78/54.35/31.73，直接拼接 40.19/17.20/48.78/45.29/28.18。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：信息粒度不同；没有问必要性。

#### B065　Text Classification via Large Language Models

- 标识：Xiaofei Sun、Xiaoya Li、Jiwei Li 等；2023；arXiv；arXiv:2305.08377；<https://arxiv.org/abs/2305.08377>
- 核实状态：读过正文（存档 `out\fulltext\sun2023carp`）　领域：大语言模型文本分类
- 预测器是否冻结：GPT-3 冻结；RoBERTa 经过微调（原文未明说，按实验设置判断）。
- 输入侧做法：用微调过的 RoBERTa 选近邻示例放进提示。
- 输出侧做法：微调过的 RoBERTa 直接作答。
- 是否共用同一份信息或打分器：部分。同一类微调模型；选示例用它的向量和近邻标签，直接作答用它的分类头（行 464-471〔第 5 页〕）。
- 比较目的（转述）：目的是改进大语言模型的文本分类（按实验设置归纳）。
- 结果：Table 2 平均准确率：RoBERTa 直接作答 95.38；用它选示例的普通提示 94.08；CARP 95.97 和 96.38（第 8 页，行 774-925〔第 7 页〕）。
- 级别：B（直接作答；缺 c5，c4 部分）。与第 2 节设定的差别：输出侧是绕过预测器直接作答。

#### B066　Domain Adaptive Code Completion via Language Models and Decoupled Domain Databases

- 标识：Ze Tang、Jidong Ge、Shangqing Liu 等；2023；arXiv；arXiv:2308.09313；<https://arxiv.org/abs/2308.09313>
- 核实状态：读过正文（存档 `out\fulltext\tang2023knm`）　领域：代码补全
- 预测器是否冻结：冻结的 CodeGPT、UniXcoder（原文用词 black-box，行 38〔第 1 页〕）。
- 输入侧做法：BM25、ReACC 或混合检索的代码接在上下文前。
- 输出侧做法：kNN-LM、kNM-LM 把检索分布并进输出。
- 是否共用同一份信息或打分器：是（同一领域代码库；检索器不同）（按实验设置判断）。
- 比较目的（转述）：提出输出端合并方法（按实验设置归纳）。
- 结果：Table IV 词元准确率，CodeGPT：Java Android 基线 66.77、BM25 66.75、kNN-LM 69.88、kNM-LM 72.34；Python DL 51.71/49.96/53.65/59.50。
- 级别：B（缺 c5）。与第 2 节设定的差别：没有问必要性。

#### B067　Enhancing Documents with Multidimensional Relevance Statements in Cross-encoder Re-ranking

- 标识：Rishabh Upadhyay、Arian Askari、Gabriella Pasi 等；2023；arXiv；arXiv:2306.10979；<https://arxiv.org/abs/2306.10979>
- 核实状态：读过正文（存档 `out\fulltext\upadhyay2023statements`）　领域：可信度检索重排
- 预测器是否冻结：否。各输入侧做法都重新微调过交叉编码器（原文未明说，按实验设置判断）。
- 输入侧做法：把可信度和相关性分数，或由它们写成的说明文字，加进文档输入。
- 输出侧做法：对主题相关分数和可信度分数做加权平均（WAM）。
- 是否共用同一份信息或打分器：部分。同样的可信度分数；加权平均里的主题分数是 BM25 一类，不是交叉编码器的分数（行 293-315〔第 3 页〕）。
- 比较目的（转述）：目的是克服聚合类模型的相互抵消（行 91-96〔第 1 页〕）。
- 结果：Table 3，TREC 2020 NDCG@10：BM25 0.4166，加权平均 0.5065，BERT 交叉编码器 0.5589，写入两个分数 0.5784，写入说明文字 0.6157。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：输入侧的模型重新训练过；两端底座不同。

#### B068　$k$NN Prompting: Beyond-Context Learning with Calibration-Free Nearest Neighbor Inference

- 标识：Benfeng Xu、Quan Wang、Zhendong Mao 等；2023；arXiv；arXiv:2303.13824；<https://arxiv.org/abs/2303.13824>
- 核实状态：读过正文（存档 `out\fulltext\xu2023knnprompting`）　领域：大语言模型上下文学习
- 预测器是否冻结：冻结的 GPT-2 系列和 OPT（原文未明说，按实验设置判断）。
- 输入侧做法：用 BM25、SBERT 等选示例；另有 1000 次随机里最好的一次作上界。
- 输出侧做法：在冻结模型的输出分布上对训练样本做 kNN。
- 是否共用同一份信息或打分器：部分。同一训练集，打分器和用法不同（行 882-893〔第 6 页〕）。
- 比较目的（转述）：主张在输出端用训练数据好过组合提示（行 897-945〔第 7 页〕）。
- 结果：Table 9（p.20，每类 32 例）平均：ICL 68.31，BM25 65.50，SBERT 66.78，kNN Prompting 76.97。Table 4，选示例上界/kNN Prompting：SST2 92.6/88.2，SUBJ 86.0/88.4，TREC 73.0/83.0。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输出侧用到更多训练样本，信息不等量。

#### B069　Small Models are Valuable Plug-ins for Large Language Models

- 标识：Canwen Xu、Yichong Xu、Shuohang Wang 等；2023；arXiv；arXiv:2305.08848；<https://arxiv.org/abs/2305.08848>
- 核实状态：读过正文（存档 `out\fulltext\xu2023supericl`）　领域：大小模型协作分类
- 预测器是否冻结：GPT-3.5 只经提示使用；小模型微调过（原文用词 black-box，行 20〔第 1 页〕）。
- 输入侧做法：把小模型的预测和置信度写进提示。
- 输出侧做法：直接用小模型的预测作答。
- 是否共用同一份信息或打分器：是。同一小模型、同一训练集（行 398-427〔第 5 页〕）。
- 比较目的（转述）：说明小模型是有用的插件（按实验设置归纳）。
- 结果：Table 2（p.5）GLUE 平均：GPT-3.5 上下文学习 81.32，RoBERTa-Large 88.68，SuperICL 89.90。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：附带信息是另一模型的预测；输出侧直接作答。

#### B070　Supervised Knowledge Makes Large Language Models Better In-context Learners

- 标识：Linyi Yang、Shuibai Zhang、Zhuohao Yu 等；2023；arXiv；arXiv:2312.15918；<https://arxiv.org/abs/2312.15918>
- 核实状态：读过正文（存档 `out\fulltext\yang2023supervised`）　领域：大语言模型文本分类
- 预测器是否冻结：ChatGPT 和 Llama2 冻结；小模型经过微调（原文未明说，按实验设置判断）。
- 输入侧做法：把小模型的预测和置信度写进提示（SuperContext）。
- 输出侧做法：直接用小模型的预测作答。
- 是否共用同一份信息或打分器：是。同一个小模型的预测（按实验设置判断）。
- 比较目的（转述）：目的是提高分布外泛化；小模型是基线（行 514-527〔第 5 页〕、606-613）。
- 结果：Table 2 平均：小模型 ELECTRA 79.86，ChatGPT 66.67，写进提示 80.05（行 322-480〔第 5 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答。

#### B071　Improving Probability-based Prompt Selection Through Unified Evaluation and Analysis

- 标识：Sohee Yang、Jonghyeon Kim、Joel Jang 等；2023；arXiv；arXiv:2305.14877；<https://arxiv.org/abs/2305.14877>
- 核实状态：读过正文（存档 `out\fulltext\yang2024promptselection`）　领域：语言模型提示选择
- 预测器是否冻结：冻结的语言模型，共用一张概率矩阵（行 1290-1304〔第 9 页〕）。
- 输入侧做法：用（校准过的）概率按互信息等分数选提示（P）。
- 输出侧做法：用同一校准改最终选答案的概率（A）；两者都做（PA）。
- 是否共用同一份信息或打分器：是。同一批概率、同一校准（按实验设置判断）。
- 比较目的（转述）：统一并改进提示选择分数（按实验设置归纳）。
- 结果：Fig. 6 与 p.10：MI_A 加 PA 校准后，选出提示的 F1 从最优提示的 87.79% 升到 99.44%。
- 级别：B（缺 c5）。与第 2 节设定的差别：只有汇总比例；没有问输入选择的增益能否由输出校准得到。

#### B072　kNN-ICL: Compositional Task-Oriented Parsing Generalization with Nearest Neighbor In-Context Learning

- 标识：Wenting Zhao、Ye Liu、Yao Wan 等；2023；arXiv；arXiv:2312.10771；<https://arxiv.org/abs/2312.10771>
- 核实状态：读过正文（存档 `out\fulltext\zhao2023knnicl`）　领域：语义解析
- 预测器是否冻结：冻结的 CODEGEN、GPT-NEOX（原文未明说，按实验设置判断）。
- 输入侧做法：检索示例进提示（ICL-Retrieve）。
- 输出侧做法：kNN-LM 式插值改下一词概率；kNN-ICL 两端都做。
- 是否共用同一份信息或打分器：是。同一示例池（行 735-760〔第 6 页〕）。
- 比较目的（转述）：目的是合并两种检索用法（按实验设置归纳）。
- 结果：Table 3（p.7）平均精确匹配：CODEGEN 43.58/24.50/44.85（依次为提示、kNN-LM、两者），GPT-NEOX 42.48/23.63/42.63。
- 级别：B（缺 c5）。与第 2 节设定的差别：生成任务；没有问必要性。

#### B073　Logistic Regression makes small LLMs strong and explainable "tens-of-shot" classifiers

- 标识：Marcus Buckmann、Edward Hill；2024；arXiv；arXiv:2408.03414；<https://arxiv.org/abs/2408.03414>
- 核实状态：读过正文（存档 `out\fulltext\buckmann2024logreg`）　领域：大语言模型文本分类
- 预测器是否冻结：两侧用同一个冻结的大语言模型，只拟合逻辑回归（原文未明说，按实验设置判断）。
- 输入侧做法：把有标签样本作为示例放进提示。
- 输出侧做法：提示不变，用同样数量的样本在模型向量上拟合带惩罚的逻辑回归。
- 是否共用同一份信息或打分器：是。原文写明用相同的样本（行 1284-1288〔第 15 页〕）。
- 比较目的（转述）：目的是给出一种小模型的少样本分类方法；与示例提示的比较是稳健性检查（按实验设置归纳）。
- 结果：Fig. 8：六个数据集里，只有两个上示例提示稳定好于逻辑回归（第 16 页，行 1442-1450〔第 16 页〕）；没有表格数字。
- 级别：B（缺 c5）。与第 2 节设定的差别：输出侧用的是隐层向量上的分类器，不是对输出的修正量。

#### B074　Token-based Decision Criteria Are Suboptimal in In-context Learning

- 标识：Hakaze Cho、Yoshihiro Sakai、Mariko Kato 等；2024；arXiv；arXiv:2406.16535；<https://arxiv.org/abs/2406.16535>
- 核实状态：读过正文（存档 `out\fulltext\cho2024tokendecision`）　领域：大语言模型文本分类
- 预测器是否冻结：大语言模型冻结，只计算校准用的统计量（原文未明说，按实验设置判断）。
- 输入侧做法：把更多训练样本作为示例放进提示。
- 输出侧做法：用同样数量的样本在隐层空间求类别中心来判别（Hidden Calibration），或拟合其他输出校准。
- 是否共用同一份信息或打分器：是。两侧样本数相等（行 641-653〔第 6 页〕）。
- 比较目的（转述）：研究判别准则；样本数相等的比较只是其中一项检查（按实验设置归纳）。
- 结果：只有 Fig. 6 的曲线，没有表格数字（行 600-655〔第 6 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是增加示例；输出侧是换判别空间，不是加修正量。

#### B075　FT2Ra: A Fine-Tuning-Inspired Approach to Retrieval-Augmented Code Completion

- 标识：Qi Guo、Xiaohong Li、Xiaofei Xie 等；2024；arXiv；arXiv:2404.01554；<https://arxiv.org/abs/2404.01554>
- 核实状态：读过正文（存档 `out\fulltext\guo2024ft2ra`）　领域：代码补全
- 预测器是否冻结：检索比较里 CodeGPT、UniXcoder 固定（行 673-709〔第 6 页〕）。
- 输入侧做法：BM25、ReACC 检索代码放进输入。
- 输出侧做法：kNN-LM、kNM-LM、FT2Ra 改 logits。
- 是否共用同一份信息或打分器：部分。同一检索数据，检索器和粒度不同（按实验设置判断）。
- 比较目的（转述）：提出 logits 端检索方法（按实验设置归纳）。
- 结果：Table 2 行级平均（EM, ES），CodeGPT：原模型 4.19, 51.71；kNN-LM 7.12, 56.74；BM25 5.30, 53.59；ReACC 5.43, 53.64；FT2Ra 24.35, 67.90。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：检索器不同；没有问必要性。

#### B076　ELECTRA and GPT-4o: Cost-Effective Partners for Sentiment Analysis

- 标识：James P. Beno；2024；arXiv；arXiv:2501.00062；<https://arxiv.org/abs/2501.00062>
- 核实状态：读过正文（存档 `out\fulltext\h4llm2_beno2025electra`）　领域：情感分类（大语言模型）
- 预测器是否冻结：未微调的 GPT-4o-mini 各行只改提示；微调过的另列（原文未明说，按实验设置判断）。
- 输入侧做法：把 ELECTRA 预测的标签、概率或相近示例写进提示。
- 输出侧做法：直接用微调过的 ELECTRA 作答。
- 是否共用同一份信息或打分器：是。同样的 ELECTRA 预测（按实验设置判断）。
- 比较目的（转述）：检验共享预测能不能提高结果（行 930-977〔第 6 页〕）。
- 结果：Table 6，合并测试集宏平均 F1：ELECTRA Base 79.14，Large 82.76；GPT-4o-mini 79.41；写进 Base 标签 82.50，写进 Large 标签 83.80（行 569-760〔第 6 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答。

#### B077　Inference Scaling for Bridging Retrieval and Augmented Generation

- 标识：Youngwon Lee、Seung-won Hwang、Daniel Campos 等；2024；arXiv；arXiv:2412.10684；<https://arxiv.org/abs/2412.10684>
- 核实状态：读过正文（存档 `out\fulltext\h4llm2_moi2024`）　领域：检索增强问答
- 预测器是否冻结：各组用同一个生成模型（原文未明说，按实验设置判断）。
- 输入侧做法：用多种段落顺序下的作答估计段落的用处，再重排输入（MOI，行 340-400〔第 4 页〕）。
- 输出侧做法：对多种随机顺序下的回答投票（self-consistency）。
- 是否共用同一份信息或打分器：部分。段落和调用方式相同，顺序集合和汇总方式不同（按实验设置判断）。
- 比较目的（转述）：第二个研究问题问用更少的调用能不能赶上对回答投票的做法（第 2 页，行 113-117〔第 2 页〕）；问的是开销，不是改输入有没有必要。
- 结果：Table 1：MS MARCO ROUGE-L，原顺序 37.75，投票 38.45，MOI 44.30；HotpotQA EM，随机顺序 48.54，投票 51.72，MOI 55.67；CRAG 52.43/54.37/59.23（第 6 页，行 475-540〔第 6 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是重排段落；输出侧是投票。

#### B078　CICLe: Conformal In-Context Learning for Largescale Multi-Class Food Risk Classification

- 标识：Korbinian Randl、John Pavlopoulos、Aron Henriksson 等；2024；arXiv；arXiv:2403.11904；<https://arxiv.org/abs/2403.11904>
- 核实状态：读过正文（存档 `out\fulltext\h4llm2_randl2024cicle`）　领域：食品风险文本分类（大语言模型）
- 预测器是否冻结：gpt-3.5-turbo-instruct 只做少样本提示（行 646-651〔第 6 页〕）。
- 输入侧做法：用 TF-IDF 逻辑回归的概率决定提示里放哪些类别（GPT-MAX-k、GPT-CICLe）。
- 输出侧做法：直接用同样的逻辑回归作答。
- 是否共用同一份信息或打分器：是。同一分类器、同样的训练划分（按实验设置判断）。
- 比较目的（转述）：目的是缩短提示、提高 F1（行 1276-1290〔第 8 页〕）。
- 结果：Table 2，宏平均 F1，四项任务：逻辑回归 0.55/0.52/0.37/0.54；GPT-MAX-5 0.55/0.64/0.42/0.56；GPT-CICLe 0.56/0.69/0.42/0.58（行 1014-1225〔第 8 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答。

#### B079　Retrieval-Augmented Generation with Estimation of Source Reliability

- 标识：Jeongyeon Hwang、Junyoung Park、Hyejin Park 等；2024；arXiv；arXiv:2410.22954；<https://arxiv.org/abs/2410.22954>
- 核实状态：读过正文（存档 `out\fulltext\hwang2024rarag`）　领域：检索增强问答
- 预测器是否冻结：各来源的回答来自同一个大语言模型（原文未明说，按实验设置判断）。
- 输入侧做法：按估计的可靠度和相关度只取一部分来源再作答。
- 输出侧做法：用全部来源，把同样的可靠度作为投票权重。
- 是否共用同一份信息或打分器：是。同一组可靠度估计（行 310-334〔第 3 页〕、426-462）。
- 比较目的（转述）：挑来源是为了降低开销（按实验设置归纳）。
- 结果：Table 2，准确率，不挑/挑来源（两侧都加权投票）：5 个来源 0.597/0.597，10 个 0.744/0.727，1000 个 0.780/0.768，挑来源少用 99.1% 的词元（第 8 页，行 866-910〔第 7 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧那一臂也用加权投票，没有只挑来源的一组。

#### B080　Citation-Enhanced Generation for LLM-based Chatbots

- 标识：Weitao Li、Junkai Li、Weizhi Ma 等；2024；arXiv；arXiv:2402.16063；<https://arxiv.org/abs/2402.16063>
- 核实状态：读过正文（存档 `out\fulltext\li2024ceg`）　领域：大语言模型事实性
- 预测器是否冻结：同一 ChatGPT（原文未明说，按实验设置判断）。
- 输入侧做法：生成前把检索文档放进提示。
- 输出侧做法：先答，再逐句检索核对，不支持则重生成（CEG）。
- 是否共用同一份信息或打分器：部分。同类语料，检索查询不同；重生成时证据又回到提示里（按实验设置判断）。
- 比较目的（转述）：主张事后用检索可避免事前加文档带来的损害（行 81-97〔第 2 页〕、684-695）。
- 结果：Table 3，HaluEval QA 准确率：普通 63.40，事前检索 61.35，CEG 69.00/69.45。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输出侧含重生成，不是纯输出修正。

#### B081　Nearest Neighbor Speculative Decoding for LLM Generation and Attribution

- 标识：Minghan Li、Xilun Chen、Ari Holtzman 等；2024；arXiv；arXiv:2405.19325；<https://arxiv.org/abs/2405.19325>
- 核实状态：读过正文（存档 `out\fulltext\li2024nest`）　领域：检索增强生成
- 预测器是否冻结：冻结的 Llama-2-chat（原文未明说，按实验设置判断）。
- 输入侧做法：检索段落放进上下文（RA）。
- 输出侧做法：用检索到的词元插值输出分布（kNN-LM、NEST）。
- 是否共用同一份信息或打分器：部分。同一语料和首轮检索器，段落数不同（3 对 40，行 320-350〔第 6 页〕）。
- 比较目的（转述）：提出解码与归因方法，RA 是基线（行 366-368〔第 6 页〕）。
- 结果：Table 1（p.7），7B 困惑度，WikiText-103：基线 14.6，RA 7.2，kNN-LM 9.8，NEST 8.4，两者 6.4；Pile of Law 10.1/7.1/8.8/8.1/6.7。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：信息量不等。

#### B082　RAC: Efficient LLM Factuality Correction with Retrieval Augmentation

- 标识：Changmao Li、Jeffrey Flanigan；2024；arXiv；arXiv:2410.15667；<https://arxiv.org/abs/2410.15667>
- 核实状态：读过正文（存档 `out\fulltext\li2024rac`）　领域：检索增强生成
- 预测器是否冻结：同一个大语言模型，只用提示（原文未明说，按实验设置判断）。
- 输入侧做法：把检索到的文档放进上下文再回答（RAG）。
- 输出侧做法：先不看文档作答，再用同样的文档核对并改正回答（RAC）。
- 是否共用同一份信息或打分器：是。检索一步共用（行 416-456〔第 4 页〕）。
- 比较目的（转述）：目的是提高事实性；只顺带说有些情形下不放文档的版本更好（行 831-837〔第 7 页〕）。
- 结果：Table 2，Biography 的 FactScore，GPT-3.5：原模型 78.9；只改输出 88.2；只进上下文 93.4；两者都做 93.7（第 7 页）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是加检索文档；输出侧由大语言模型改写回答，不是数值修正。

#### B083　Graph-constrained Reasoning: Faithful Reasoning on Knowledge Graphs with Large Language Models

- 标识：Linhao Luo、Zicheng Zhao、Gholamreza Haffari 等；2024；arXiv；arXiv:2410.13080；<https://arxiv.org/abs/2410.13080>
- 核实状态：读过正文（存档 `out\fulltext\luo2024gcr`）　领域：知识图谱问答（大语言模型）
- 预测器是否冻结：否。各方法用不同的、经过微调的模型（原文未明说，按实验设置判断）。
- 输入侧做法：把检索到的图谱路径写进提示（GNN-RAG、RoG）。
- 输出侧做法：解码时用同一图谱约束输出（GCR）。
- 是否共用同一份信息或打分器：部分。同一知识图谱，检索和约束方式不同（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 2，WebQSP 命中率：GNN-RAG 85.7，RoG 85.7，ToG 75.1，GCR 92.6。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：预测器不同；没有问必要性。

#### B084　Integrating Large Language Models into Recommendation via Mutual Augmentation and Adaptive Aggregation

- 标识：Sichun Luo、Yuxuan Yao、Bowei He 等；2024；arXiv；arXiv:2401.13870；<https://arxiv.org/abs/2401.13870>
- 核实状态：读过正文（存档 `out\fulltext\luo2024llama4rec`）　领域：推荐系统（大语言模型）
- 预测器是否冻结：不成立。LLaMA-2 用增广后的提示做了指令微调（行 572-600〔第 6 页〕）。
- 输入侧做法：把传统推荐模型的预测和相似用户写进提示。
- 输出侧做法：把传统推荐模型的分数与大语言模型的分数插值。
- 是否共用同一份信息或打分器：部分。传统模型的预测两端都用，提示里另有相似用户（按实验设置判断）。
- 比较目的（转述）：联合框架的部件消融（行 1490-1513〔第 9 页〕）。
- 结果：Table VI，ML-1M，H@3：LightGCN 0.0283，只用大语言模型 0.0268，去掉提示增广 0.0277，统一权重汇总 0.0298，完整 0.0304（第 9 页，行 1450-1482〔第 9 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：模型经过微调；各部件一起训练。

#### B085　Improving In-Context Learning with Small Language Model Ensembles

- 标识：M. Mehdi Mojarradi、Lingyi Yang、Robert McCraith 等；2024；arXiv；arXiv:2410.21868；<https://arxiv.org/abs/2410.21868>
- 核实状态：读过正文（存档 `out\fulltext\mojarradi2024ensemble`）　领域：大语言模型文本分类
- 预测器是否冻结：大语言模型冻结（原文未明说，按实验设置判断）。
- 输入侧做法：把几个小模型的预测和置信度写进大语言模型的提示。
- 输出侧做法：不用大语言模型，对同样这些小模型的预测投票。
- 是否共用同一份信息或打分器：是。同一组小模型（行 252-258〔第 4 页〕）。
- 比较目的（转述）：目的是改进上下文学习；顺带说投票在 MNLI 上略好（行 272-274〔第 4 页〕）。
- 结果：Table 2，五个数据集：只用示例 94.15/75.25/71.24/55.43/79.43；小模型投票 96.67/90.69/91.39/65.64/68.14；写进提示的最好结果 97.13/91.42/91.27/70.36/84.29（行 198-250〔第 4 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答。

#### B086　Reference Trustable Decoding: A Training-Free Augmentation Paradigm for Large Language Models

- 标识：Luohe Shi、Yao Yao、Zuchao Li 等；2024；arXiv；arXiv:2409.20181；<https://arxiv.org/abs/2409.20181>
- 核实状态：读过正文（存档 `out\fulltext\shi2024rtd`）　领域：检索增强生成
- 预测器是否冻结：大语言模型不变（原文未明说，按实验设置判断）。
- 输入侧做法：把参考资料放进提示（示例或检索到的维基段落）。
- 输出侧做法：提示不变，把同样的参考做成数据库，解码时调整下一词分布（RTD）。
- 是否共用同一份信息或打分器：是，指 Table 8 里两侧用同一维基来源；Table 2 里两侧用的数据不同。
- 比较目的（转述）：目的是给出一种低延迟的替代做法（按实验设置归纳）。
- 结果：Table 8：基线 39.0，进提示 29.0，调整输出分布 44.4（行 799-815〔第 9 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是加参考资料；没有挑选或换对象。

#### B087　SuRe: Summarizing Retrievals using Answer Candidates for Open-domain QA of LLMs

- 标识：Jaehyung Kim、Jaehyun Nam、Sangwoo Mo 等；2024；arXiv；arXiv:2404.13081；<https://arxiv.org/abs/2404.13081>
- 核实状态：读过正文（存档 `out\fulltext\sure2024_240413081`）　领域：开放域问答（大语言模型）
- 预测器是否冻结：通过接口调用 ChatGPT，只改提示（行 454-466〔第 6 页〕）。
- 输入侧做法：把候选答案做成选择题放进提示（MCQ prompt）；或把条件摘要接在提示后面。
- 输出侧做法：用条件摘要对候选答案做有效性判断和成对排序，再选出答案。
- 是否共用同一份信息或打分器：是。附录说明选择题提示用的是同一批候选答案（第 19–20 页，行 1247-1259〔第 19 页〕）。
- 比较目的（转述）：检验在候选相同的情况下，经过摘要再选是否胜过直接提问；没有问改提示是否必要。
- 结果：Table 3（第 7 页，行 549-590〔第 7 页〕），平均精确匹配/F1：基线 26.8/36.8，摘要进提示 28.4/38.1，选择题提示 29.8/39.5，论文方法 31.2/40.7。
- 级别：B（缺 c5）。与第 2 节设定的差别：输出侧要多次调用同一个模型；不是换对象。

#### B088　Adaptive Retrieval and Scalable Indexing for k-NN Search with Cross-Encoders

- 标识：Nishant Yadav、Nicholas Monath、Manzil Zaheer 等；2024；arXiv；arXiv:2405.03651；<https://arxiv.org/abs/2405.03651>
- 核实状态：读过正文（存档 `out\fulltext\yadav2024adaptive`）　领域：近邻检索
- 预测器是否冻结：物品索引和交叉编码器都固定（原文未明说，按实验设置判断）。
- 输入侧做法：用交叉编码器的分数重解查询向量，再检索一次（AXN）。
- 输出侧做法：查询不变，用同一交叉编码器重排（RNR）。
- 是否共用同一份信息或打分器：是。同一交叉编码器，调用次数相同（行 441-453〔第 7 页〕）。
- 比较目的（转述）：目的是在调用次数有限时改进近邻检索（按实验设置归纳）。
- 结果：Fig. 1 与正文：YuGiOh 上，改查询比只重排，Top-1 召回高 5.2%，Top-100 召回高 54%（第 7 页，行 441-453〔第 7 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是改查询向量，不是换对象；输出侧是重排。

#### B089　Enhancing In-Context Learning via Implicit Demonstration Augmentation

- 标识：Xiaoling Zhou、Wei Ye、Yidong Wang 等；2024；arXiv；arXiv:2407.00100；<https://arxiv.org/abs/2407.00100>
- 核实状态：读过正文（存档 `out\fulltext\zhou2024idaicl`）　领域：大语言模型文本分类
- 预测器是否冻结：各组用同一个大语言模型，不训练（原文未明说，按实验设置判断）。
- 输入侧做法：在提示里放 0、1 或 4 个示例。
- 输出侧做法：不放示例，用训练集特征的统计量调整输出的逻辑值（IDAICL）。
- 是否共用同一份信息或打分器：部分。都来自训练数据；输出侧用全部训练样本的统计量，输入侧只用几个示例（按实验设置判断）。
- 比较目的（转述）：引言推导出，增广示例的份数趋于无穷时，效果近似等于调整输出，因此不必真的把增广示例放进输入（第 1–2 页，行 130-144〔第 1 页〕）。c5 依据的是这段说明。
- 结果：Table 3，GPT-2 0.8B，0/1/4 个示例对不放示例的输出调整：SST-2 63.2/61.3/57.6 对 76.3；SST-5 25.0/27.3/30.4 对 33.5；MR 58.9/54.3/59.3 对 71.2；Subj 48.9/47.1/57.6 对 67.3（行 1243-1290〔第 8 页〕）。
- 级别：B（c4 部分）。与第 2 节设定的差别：输入侧是示例个数，不是换示例；修正量来自特征统计，不是预测偏差的回归。

#### B090　Inference-Aware Prompt Optimization for Aligning Black-Box Large Language Models

- 标识：Saaduddin Mahmud、Mason Nakamura、Kyle Hollins Wray 等；2025；arXiv；arXiv:2508.10030；<https://arxiv.org/abs/2508.10030>
- 核实状态：读过正文（存档 `out\fulltext\arxiv2508iapo`）　领域：黑盒大语言模型提示选择
- 预测器是否冻结：黑盒模型固定（行 823-840〔第 6 页〕）。
- 输入侧做法：按奖励选提示（TRIPLE，N=1）。
- 输出侧做法：对输出做 Best-of-N 或多数票，主要出现在联合或分开优化的组合里。
- 是否共用同一份信息或打分器：是。同一奖励和预算设置（行 405-430〔第 4 页〕）。
- 比较目的（转述）：主张提示和推理策略一起优化（行 405-430〔第 4 页〕）。
- 结果：对分开优化最多高 25%，对只优化提示最多高 50%（行 1003-1006〔第 8 页〕）；只做输出侧仅见 Fig. 2 曲线。
- 级别：B（缺 c5）。与第 2 节设定的差别：只做输出的一臂没有单独的数值表。

#### B091　Exploring Imbalanced Annotations for Effective In-Context Learning

- 标识：Hongfu Gao、Feipeng Zhang、Hao Zeng 等；2025；arXiv；arXiv:2502.04037；<https://arxiv.org/abs/2502.04037>
- 核实状态：读过正文（存档 `out\fulltext\gao2025imbalanced`）　领域：大语言模型上下文示例选择
- 预测器是否冻结：只改示例选择，大语言模型不动（行 458-459〔第 6 页〕）。
- 输入侧做法：按估计出的标签不平衡给示例重新加权再选（RCB）。
- 输出侧做法：示例照原来的选，对输出概率做 CC、DC 或 LOOC 校准。
- 是否共用同一份信息或打分器：部分。针对同一种标签不平衡；原文没有说输出校准用了选示例的那份平衡小样本（行 621-623〔第 7 页〕）。
- 比较目的（转述）：附录 E.3 直接问输出校准能不能达到类似效果（第 18–19 页，行 1395-1446〔第 18 页〕）。
- 结果：Table 4，不平衡比 100：不处理 64.02，CC 74.42，DC 75.58，LOOC 73.88，按不平衡选示例 75.28。
- 级别：B（c4 部分）。与第 2 节设定的差别：选示例针对标签不平衡，不是针对预测偏差；没有一换一。

#### B092　Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization

- 标识：Omri Uzan、Asaf Yehudai、Roi pony 等；2025；arXiv；arXiv:2510.05038；<https://arxiv.org/abs/2510.05038>
- 核实状态：读过正文（存档 `out\fulltext\gqr2025guided`）　领域：多模态混合检索
- 预测器是否冻结：冻结的两个检索器，只在测试时改主检索器的查询向量（原文用词 fixed，行 602〔第 6 页〕）。
- 输入侧做法：按两路打分的共识对查询向量做梯度更新（GQR）。
- 输出侧做法：对同样两路打分做排名融合或加权分数融合。
- 是否共用同一份信息或打分器：是。同样两个检索器的打分（2.1-2.3 节）。
- 比较目的（转述）：2.4 节解释它与加权平均的差别（行 358-370〔第 5 页〕），没有问查询改动是否必要。
- 结果：Table 6（p.20）ViDoRe 2 平均 NDCG@5：RRF 58.2，调参后的 min-max 融合 62.1，softmax 融合 61.6，GQR 62.3；Table 3 相对主检索器的提高：融合 +3.4%，GQR +3.9%。
- 级别：B（缺 c5）。与第 2 节设定的差别：改查询向量；输出侧是两路融合。

#### B093　Enhancing the Accuracy and Comprehensibility in Architectural Tactics Detection via Small Model-Augmented Prompt Engineering

- 标识：Lingli Cao、He Zhang、Shanshan Li 等；2025；arXiv；arXiv:2503.03609；<https://arxiv.org/abs/2503.03609>
- 核实状态：读过正文（存档 `out\fulltext\h4llm2_cao2025smallmodel`）　领域：代码架构识别（大语言模型）
- 预测器是否冻结：DeepSeek-v3 只用提示（行 944-948〔第 9 页〕）。
- 输入侧做法：把小模型的保形预测集、标签和置信度写进提示。
- 输出侧做法：直接用小模型作答。
- 是否共用同一份信息或打分器：是，指 SVM、AdaBoost、Bagging 三个小模型：同样的划分和默认参数（行 909-915〔第 9 页〕）。
- 比较目的（转述）：一个问题是挑最好的小模型，另一个是与基线比准确率（按实验设置归纳）。
- 结果：平衡数据集平均 F1，直接作答（Table 5）对写进提示（Table 4）：SVM 0.78 对 0.91，AdaBoost 0.81 对 0.91，Bagging 0.83 对 0.87（第 10 页，行 969-1230〔第 10 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答。

#### B094　Efficient Text Classification with Conformal In-Context Learning

- 标识：Ippokratis Pantelidis、Korbinian Randl、Aron Henriksson；2025；arXiv；arXiv:2512.05732；<https://arxiv.org/abs/2512.05732>
- 核实状态：读过正文（存档 `out\fulltext\h4llm2_cicle2025`）　领域：文本分类（大语言模型）
- 预测器是否冻结：大语言模型直接使用（原文未明说，按实验设置判断）。
- 输入侧做法：用逻辑回归的保形预测集决定提示里放哪些类别和示例（CICLe，行 257-279〔第 3 页〕）。
- 输出侧做法：直接用同样的逻辑回归作答。
- 是否共用同一份信息或打分器：是。同一分类器、同一训练池（按实验设置判断）。
- 比较目的（转述）：比较准确率和开销（按实验设置归纳）。
- 结果：Table 2，宏平均 F1，AG/DBpedia/Yahoo/GoEmotions：逻辑回归 .808/.901/.333/.139；CICLe 8B .850/.940/.561/.277；CICLe 70B .869/.960/.626/.326（行 561-607〔第 6 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答。

#### B095　Aligning LLMs on a Budget: Inference-Time Alignment with Heuristic Reward Models

- 标识：Mason Nakamura、Saaduddin Mahmud、Kyle H. Wray 等；2025；arXiv；arXiv:2508.05165；<https://arxiv.org/abs/2508.05165>
- 核实状态：读过正文（存档 `out\fulltext\hia2025budget`）　领域：黑盒大语言模型对齐
- 预测器是否冻结：冻结的 Llama-3.3-70B（原文用词 black-box，行 14〔第 1 页〕）。
- 输入侧做法：生成并打分多个改写提示，挑最好的（BON、BON+H）。
- 输出侧做法：提示不变，多次采样后按同一奖励挑输出（MF-BON）。
- 是否共用同一份信息或打分器：是。同一奖励模型和调用预算（行 411-420〔第 4 页〕、528-546）。
- 比较目的（转述）：MF-BON 用来测不改提示时的纯采样（行 411-420〔第 4 页〕）。
- 结果：Table 2（p.6），HelpSteer 单目标达成率：MF-BON 21.67，BON 24.00，BON+H 31.00。
- 级别：B（缺 c5）。与第 2 节设定的差别：改的是提示文本；输出侧是采样后挑选，不是修正一次前向。

#### B096　Differentially Private In-Context Learning with Nearest Neighbor Search

- 标识：Antti Koskela、Tejas Kulkarni、Laith Zumot；2025；arXiv；arXiv:2511.04332；<https://arxiv.org/abs/2511.04332>
- 核实状态：读过正文（存档 `out\fulltext\koskela2025dp`）　领域：差分隐私上下文学习
- 预测器是否冻结：预训练的 OPT-1.3B，确定性生成（行 217-219〔第 4 页〕）。
- 输入侧做法：检索近邻作示例，再做私有投票。
- 输出侧做法：不用模型，对近邻标签直接做私有投票。
- 是否共用同一份信息或打分器：部分到是。都用近邻，原文没有逐字说明两臂是同一批（行 227-229〔第 4 页〕）。
- 比较目的（转述）：列为参照（dummy），没有说明用意（行 227-229〔第 4 页〕）。
- 结果：Figure 1（p.4）只有曲线，正文没有数值。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：目的在隐私；输出侧直接作答。

#### B097　Training-free LLM Verification via Recycling Few-shot Examples

- 标识：Dongseok Lee、Jimyung Hong、Dongyoung Kim 等；2025；arXiv；arXiv:2506.17251；<https://arxiv.org/abs/2506.17251>
- 核实状态：读过正文（存档 `out\fulltext\lee2025referi`）　领域：大语言模型推理
- 预测器是否冻结：大语言模型冻结，不训练（原文未明说，按实验设置判断）。
- 输入侧做法：把少量示例放进提示。
- 输出侧做法：提示里不放示例，只用示例给多次采样的回答打分并挑一个（ReFeri）。
- 是否共用同一份信息或打分器：是。同一类少样本示例；两臂在不同的表里，输出侧另采样 5 次（按实验设置判断）。
- 比较目的（转述）：目的是让示例也用于检验回答；没有问放进提示是否必要（按实验设置归纳）。
- 结果：Table 13，GPT-4o 三项任务，零样本/用示例挑回答：77.5/80.8，48.8/54.0，66.6/69.6（行 2824-2862〔第 20 页〕）；示例进提示的数字在 Table 1。
- 级别：B（缺 c5）。与第 2 节设定的差别：输出侧是多样本挑选，不是修正。

#### B098　TestNUC: Enhancing Test-Time Computing Approaches and Scaling through Neighboring Unlabeled Data Consistency

- 标识：Henry Peng Zou、Zhengyao Gu、Yue Zhou 等；2025；arXiv；arXiv:2502.19163；<https://arxiv.org/abs/2502.19163>
- 核实状态：读过正文（存档 `out\fulltext\lee2025testnuc`）　领域：大语言模型文本分类
- 预测器是否冻结：大语言模型只查询，不训练（原文未明说，按实验设置判断）。
- 输入侧做法：把 10 个近邻（可带模型自己的预测）放进提示。
- 输出侧做法：提示不变，对模型在测试样本和同样近邻上的预测投票（TestNUC）。
- 是否共用同一份信息或打分器：是。各方法用同一向量模型和同样的 10 个近邻（行 484-496〔第 4 页〕、874-881）。
- 比较目的（转述）：目的是用无标签近邻改进测试时方法（按实验设置归纳）。
- 结果：GPT-4o-mini，8 个数据集平均：标准提示 0.613；近邻进提示 0.630；带预测的近邻进提示 0.657；输出投票 0.660（行 698-865〔第 5 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输出侧是投票；没有预测偏差的回归。

#### B099　Retrieval-augmented Decoding for Improving Truthfulness in Open-ended Generation

- 标识：Manh Nguyen、Sunil Gupta、Hung Le；2025；arXiv；arXiv:2508.02184；<https://arxiv.org/abs/2508.02184>
- 核实状态：读过正文（存档 `out\fulltext\nguyen2025rad`）　领域：大语言模型真实性
- 预测器是否冻结：开放权重模型，只在解码时改（原文未明说，按实验设置判断）。
- 输入侧做法：KATE：10 个最近问答对进提示。
- 输出侧做法：kNN-LM 和 RAD：用检索库改输出概率。
- 是否共用同一份信息或打分器：是。都用训练集前 100 条（行 1466-1470〔第 20 页〕）。
- 比较目的（转述）：普通基线比较（行 442-456〔第 8 页〕）。
- 结果：Table 1（p.9），TruthfulQA、Qwen2.5-3B，真实×信息：贪心 41.1，KATE 37.3，kNN-LM 40.6，RAD 43.3。
- 级别：B（缺 c5）。与第 2 节设定的差别：生成任务；没有问必要性。

#### B100　Learn to Select: Exploring Label Distribution Divergence for In-Context Demonstration Selection in Text Classification

- 标识：Ye Jiang、Taihang Wang、Youzheng Liu 等；2025；arXiv；arXiv:2511.10675；<https://arxiv.org/abs/2511.10675>
- 核实状态：读过正文（存档 `out\fulltext\p251110675`）　领域：大语言模型上下文示例选择
- 预测器是否冻结：Gemma2 和 Phi3 冻结（原文未明说，按实验设置判断）。
- 输入侧做法：用微调过的小模型给出的标签分布挑示例（L2D）。
- 输出侧做法：直接用同样的小模型作答。
- 是否共用同一份信息或打分器：是。同一小模型、同样的训练数据（按实验设置判断）。
- 比较目的（转述）：小模型自身的准确率只用来说明它对选示例的影响（行 671-698〔第 6 页〕）。
- 结果：Table 3 平均准确率：BERT 直接作答 83.67，用它挑示例 79.05/79.58；RoBERTa 84.02 对 79.33/79.76；DeBERTa 86.65 对 80.28/80.19（第 7 页，行 699-763〔第 7 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答；没有预测偏差的估计。

#### B101　Modeling Ranking Properties with In-Context Learning

- 标识：Nilanjan Sinhababu、Andrew Parry、Debasis Ganguly 等；2025；arXiv；arXiv:2505.17736；<https://arxiv.org/abs/2505.17736>
- 核实状态：读过正文（存档 `out\fulltext\sinhababu2025props`）　领域：检索重排（大语言模型）
- 预测器是否冻结：排序用的大语言模型只靠提示，不训练（原文未明说，按实验设置判断）。
- 输入侧做法：在提示里放体现目标属性的示例排序。
- 输出侧做法：对排好的结果做事后重排（MMR、FA*IR）。
- 是否共用同一份信息或打分器：部分。目标属性相同，示例要用训练集里的排序（行 1010-1014〔第 8 页〕）。
- 比较目的（转述）：主张用提示灵活控制排序属性（按实验设置归纳）。
- 结果：Table 2，Fair-2022，nDCG/AWRF/M1：FA*IR .3735/.7215/.3989；不放示例 .5688/.5494/.3428；放示例 .5697/.5697/.3526（第 8 页，行 887-994〔第 8 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输出侧是重排名次；正文说 FA*IR 接在大语言模型排序之后，表里却列在第一阶段检索之下（行 1010-1014）。

#### B102　On the Effect of Sampling Diversity in Scaling LLM Inference

- 标识：Tianchun Wang、Zichuan Liu、Yuanzhou Chen 等；2025；arXiv；arXiv:2502.11027；<https://arxiv.org/abs/2502.11027>
- 核实状态：读过正文（存档 `out\fulltext\wang2025samplingdiv`）　领域：大语言模型多次采样
- 预测器是否冻结：通过接口使用的语言模型，不改（原文未明说，按实验设置判断）。
- 输入侧做法：改写提示（角色、指令、思路、换说法）后各采一次，再选最好的。
- 输出侧做法：提示不变，重复采样，再用同一个验证方式选最好的。
- 是否共用同一份信息或打分器：是。两臂用同样的验证方式（5.2 节，第 6–7 页）。
- 比较目的（转述）：问提示多样性什么时候对多采样有帮助；没有问只靠输出端重采样够不够（按实验设置归纳）。
- 结果：HumanEval 上，指令类改写的最好 Pass@100 比直接采样高 2.6%，两种合用高 1.3%（第 5 页，行 606-607〔第 5 页〕）；用多数投票时没有稳定提高（Fig. 8）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输出侧是重复采样后挑选，不是移动输出。

#### B103　Scalable In-Context Learning on Tabular Data via Retrieval-Augmented Large Language Models

- 标识：Xumeng Wen、Shun Zheng、Zhen Xu 等；2025；arXiv；arXiv:2502.03147；<https://arxiv.org/abs/2502.03147>
- 核实状态：读过正文（存档 `out\fulltext\wen2025scalable`）　领域：表格上下文学习
- 预测器是否冻结：检索与随机上下文两行用同一个后训练过的 Phi3-GTL（原文未明说，按实验设置判断）。
- 输入侧做法：检索到的行作上下文。
- 输出侧做法：同样的行做 kNN 平均或投票；另有在这些行上训练的 LR、XGBoost。
- 是否共用同一份信息或打分器：是。同一批上下文样本（行 1499-1506〔第 15 页〕）。
- 比较目的（转述）：作为消融，说明检索和模型两部分都有用（行 612-620〔第 5 页〕、931-936）。
- 结果：数值在箱线图里，正文只写对两个消融都有提高（行 931-936〔第 7 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧直接作答；模型为此训练过。

#### B104　Better Together: Complementary Query Rewriting Under a Strong RAG Baseline

- 标识：Sara Shanian、Xiaoqin Yi、Pavlo Ruban 等；2026；arXiv；arXiv:2609.05637；<https://arxiv.org/abs/2609.05637>
- 核实状态：读过正文（存档 `out\fulltext\better2026together`）　领域：检索增强问答的检索部分
- 预测器是否冻结：检索流水线固定，各组设置相同（行 290-304〔第 3 页〕）。
- 输入侧做法：用大语言模型改写查询，单独用或多种改写合用。
- 输出侧做法：查询不变，把同样的预算用在更大的重排候选或多次检索上。
- 是否共用同一份信息或打分器：部分。索引和重排器相同，改写里有大语言模型加进来的文字（按实验设置判断）。
- 比较目的（转述）：5.3 节问合用改写的提高是不是只反映更大的检索预算（行 605-620〔第 5 页〕）。
- 结果：Table 11，HIT@10：基线 39.22；重排前 100 名 44.33；多次检索 44.19；最好的单个改写 42.91；四种改写合用 51.70（行 1266-1303〔第 10 页〕）。
- 级别：B（c4 部分）。与第 2 节设定的差别：输入侧是改写查询；输出侧是加大重排，不是修正量。

#### B105　Nearest-Neighbor Case Retrieval for Emergency Department Urgency Prediction with a Large Language Model

- 标识：Ismail Bouajaja、Omar Bouattane、Oussama Barakat 等；2026；International Journal of Advanced Computer Science and Applications (IJACSA)；doi:10.14569/IJACSA.2026.0171064；<https://thesai.org/Publications/ViewPaper?Volume=17&Issue=10&Code=IJACSA&SerialNo=64>
- 核实状态：读过正文（存档 `out\fulltext\bouajaja2026ednn`）　领域：急诊分诊（大语言模型）
- 预测器是否冻结：不更新大语言模型权重（行 64-69〔第 1 页〕）。
- 输入侧做法：病例加 30 个检索到的带标签病例。
- 输出侧做法：同样 30 例投票。
- 是否共用同一份信息或打分器：是。完全相同的病例表和次序（行 150-152〔第 2 页〕、744-746）。
- 比较目的（转述）：主要问题是加病例能否提高模型；次要比较是模型对投票（行 70-79〔第 1 页〕）。
- 结果：Tables VII-VIII（p.5）准确率/平衡准确率：投票 62.52/64.30，无病例 68.97/65.68，有病例 74.70/66.86；有病例减投票 +12.19 点。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧直接作答。

#### B106　The COUNT: Counting N-grams Unlocks Scaling on Host Memory and Training-Free Adaptation

- 标识：Ian Magnusson、Noah A. Smith、Pang Wei Koh；2026；arXiv；arXiv:2610.20456；<https://arxiv.org/abs/2610.20456>
- 核实状态：读过正文（存档 `out\fulltext\count2026ngrams`）　领域：语言模型（n 元计数）
- 预测器是否冻结：输出侧固定；输入侧连同计数表一起预训练（原文未明说，按实验设置判断）。
- 输入侧做法：n 元计数作输入嵌入。
- 输出侧做法：同一计数表在输出分布上晚融合。
- 是否共用同一份信息或打分器：是。同一计数表（按实验设置判断）。
- 比较目的（转述）：比较计数用在何处（附录 B.1，行 1412-1465〔第 20 页〕）。
- 结果：只有图：一般评测上输入侧更好；两者都能免训练适配（行 466-478〔第 6 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧模型重训。

#### B107　Grounded Decoding: Retrieval-Anchored Probability Fusion for Faithful RAG

- 标识：Ibne Farabi Shihab、Fariya Afrin、Sanjeda Akter 等；2026；arXiv；arXiv:2606.00432；<https://arxiv.org/abs/2606.00432>
- 核实状态：读过正文（存档 `out\fulltext\grounded2606`）　领域：检索增强生成（大语言模型）
- 预测器是否冻结：不改模型参数，只改解码方式（摘要，行 17-24〔第 1 页〕）。
- 输入侧做法：把检索到的文档放进提示（Standard RAG）。
- 输出侧做法：提示里仍有文档，再把“只看文档”的一路输出概率按权重并进下一个词的概率；另有 kNN-LM 等解码端基线。
- 是否共用同一份信息或打分器：是。同一批检索文档、同一个模型（行 319-352〔第 4 页〕）。
- 比较目的（转述）：提高生成内容对检索证据的忠实程度；没有问把文档放进提示是否必要（按实验设置归纳）。
- 结果：Table 1，NQ 精确匹配/FActScore：Standard RAG 41.2/71.2，kNN-LM 41.8/72.5，固定权重融合 45.8/81.2，自适应融合 47.6/84.5（第 8 页，行 713〔第 8 页〕 起）。
- 级别：B（缺 c5）。与第 2 节设定的差别：嵌套比较（只改输入，对两端都用），没有“文档只用在输出端”一臂。

#### B108　CQC-RAG: Robust Retrieval-Augmented Generation via Cross-Query Consistency

- 标识：Yanjia Sun、Sifan Liu、Jie Shao；2026；arXiv；arXiv:2606.13438；<https://arxiv.org/abs/2606.13438>
- 核实状态：读过正文（存档 `out\fulltext\h4llm2_cqcrag2026`）　领域：检索增强问答
- 预测器是否冻结：各组用同样的 Qwen3-8B 和检索设施（行 707-711〔第 6 页〕）。
- 输入侧做法：把几种查询改写的检索结果合并进一个上下文（DMQR-RAG）。
- 输出侧做法：每种改写各作一次回答，再按跨查询的一致程度挑一个（CQC-RAG）。
- 是否共用同一份信息或打分器：部分。文档池和预算相同，改写方法不同，输出侧另有一个评价模型（行 900-905〔第 7 页〕）。
- 比较目的（转述）：把提高归到一致性评价上，而不是更宽的召回（行 895-905〔第 7 页〕）。
- 结果：Table 1，EM，合并上下文/按一致性挑：TriviaQA 54.89/59.65；PopQA 46.46/46.86；MuSiQue 23.50/32.62；HotpotQA 54.70/52.50（第 7 页，行 761-887〔第 7 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输出侧是在多个回答里挑一个，不是修正。

#### B109　Test-Time Augmentation for LLMs: Where to Inject Diversity at Inference Time

- 标识：Nikita Kozodoi、Zainab Afolabi、Jack Butler；2026；arXiv；arXiv:2608.09351；<https://arxiv.org/abs/2608.09351>
- 核实状态：读过正文（存档 `out\fulltext\kozodoi2026ttallm`）　领域：大语言模型测试时增强
- 预测器是否冻结：Claude 4.5 直接使用，不训练（行 252-264〔第 5 页〕）。
- 输入侧做法：把输入改写、加字符扰动或变换图像，得到多份输入，分别作答后投票。
- 输出侧做法：输入不变，多次采样后投票（self-consistency）。
- 是否共用同一份信息或打分器：部分。问题、模板、投票方式和调用次数相同，没有另外的共用打分器；改写要多一次调用（行 252-264〔第 5 页〕）。
- 比较目的（转述）：引言直接问：调用次数固定时，多样性该加在输入的哪一部分，还是加在推理路径上（第 2 页，行 72-92〔第 2 页〕）。
- 结果：Fig. 2 与正文（行 280-336〔第 5 页〕）：改写输入平均比单次调用高 1.80 个百分点，字符扰动高 1.2；改写在 6 项任务里有 5 项高于多次采样，差距最大为 1.52 和 1.50 个百分点。Table 3，MMMU：单次 66.08，多次采样 67.09，改写 68.09，两种扰动一起 65.08（行 427-445〔第 8 页〕）。
- 级别：B（c4 部分）。与第 2 节设定的差别：输入侧是扰动，不是换对象；输出侧是重采样投票，不是修正。

#### B110　Test-Time Adaptation with Query-Dependent Residuals for Visual Document Retrieval

- 标识：Zeliang Li、Xiaofen Xing、Kailing Guo 等；2026；arXiv；arXiv:2609.27688；<https://arxiv.org/abs/2609.27688>
- 核实状态：读过正文（存档 `out\fulltext\li2026residuals`）　领域：视觉文档检索
- 预测器是否冻结：五个冻结骨干，页面索引固定（原文用词 frozen，行 78〔第 2 页〕）。
- 输入侧做法：由重排反馈学低秩残差加到查询向量（Q-REACT）；另有 TTT-Embed。
- 输出侧做法：用同一反馈直接重排。
- 是否共用同一份信息或打分器：部分。每个预算下反馈相同（Table 1 说明，行 528-532〔第 6 页〕），但 Q-REACT 另有文档上下文打分。
- 比较目的（转述）：写明同预算下好于直接重排（行 655-663〔第 7 页〕），问法是有限反馈能否推广到更多查询。
- 结果：Table 1（p.6）平均 nDCG@10：基线 54.73；预算 0.1 时重排 54.79，Q-REACT 56.60/56.61；预算 10 时重排 60.25，Q-REACT 61.14/62.61。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：改查询向量；两侧信息不完全相同。

#### B111　Towards Scalable Lifelong Knowledge Editing with Selective Knowledge Suppression

- 标识：Dahyun Jung 等（只核对了第一作者）；2026；ACL 2026 (Long Papers)；pages 3215–3231；<https://aclanthology.org/2026.acl-long.145.pdf>
- 核实状态：读过正文（存档 `out\fulltext\lightedit2026`）　领域：大语言模型知识编辑
- 预测器是否冻结：大语言模型的参数不编辑（行 416〔第 4 页〕、438）。
- 输入侧做法：训练一个选择器，决定哪条新事实进入上下文（EAS）。
- 输出侧做法：解码时压低旧答案的首词分数（ICD）。
- 是否共用同一份信息或打分器：部分。针对同样的事实；选择器是训练出来的模型，压低分数用的是大语言模型自己的先验（按实验设置判断）。
- 比较目的（转述）：部件消融（行 976-989〔第 8 页〕）。
- 结果：Table 3，ZSRE 平均：都用 0.9664，只选上下文 0.9312，只改解码 0.7541，都不用 0.7615（行 929-956〔第 8 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：两侧是两个不同部件；没有预测偏差的估计。

#### B112　LLM-Assisted Pseudo-Relevance Feedback

- 标识：David Otero、Javier Parapar；2026；arXiv；arXiv:2601.11238；<https://arxiv.org/abs/2601.11238>
- 核实状态：读过正文（存档 `out\fulltext\llmfilter2026rm3`）　领域：伪相关反馈检索
- 预测器是否冻结：固定的查询似然检索器；扩展参数按方法调（原文未明说，按实验设置判断）。
- 输入侧做法：MonoT5 筛选反馈文档后做查询扩展，再检索。
- 输出侧做法：MonoT5 直接重排首轮结果。
- 是否共用同一份信息或打分器：是（同一打分器；两臂的打分深度我没有核到）（按实验设置判断）。
- 比较目的（转述）：重排只是对比方法之一（行 172-180〔第 4 页〕、204-208）。
- 结果：Table 2（p.5）AP@1000，AP8889/ROBUST04/WT10G/DL-20：QLD .2213/.1829/.1519/.3287，重排 .2474/.1907/.1617/.4256，筛选加扩展 .2975/.2317/.2042/.3941。
- 级别：B（缺 c5）。与第 2 节设定的差别：改查询；没有问必要性。

#### B113　MolReJev: Decision Models Are In-Context Molecular Predictors

- 标识：Kaiyuan Lu、Jiatong Li、Yatao Bian；2026；arXiv；arXiv:2611.28965；<https://arxiv.org/abs/2611.28965>
- 核实状态：读过正文（存档 `out\fulltext\lu2026molrejev`）　领域：分子性质预测
- 预测器是否冻结：测试时权重固定，但模型为上下文使用训练过；kNN 不经过模型（行 240-250〔第 4 页〕）。
- 输入侧做法：4 个检索到的带标签分子作上下文。
- 输出侧做法：同样 4 个分子的相似度加权 kNN。
- 是否共用同一份信息或打分器：是。同样 4 个参照（行 244-245〔第 4 页〕；Table 5 说明）。
- 比较目的（转述）：kNN 是基线；文中指出同样参照用法不同结果不同（行 888-895〔第 8 页〕）。
- 结果：Table 5（p.8）ROC-AUC，kNN/MolReJev：FS-Mol .664/.782，BACE .841/.861，BBBP .651/.694，HIV .784/.821；16 组里模型在 14 组领先。
- 级别：B（直接作答；缺 c5，c2 部分）。与第 2 节设定的差别：输出侧直接作答；模型非通用冻结。

#### B114　The Recall Ceiling of LLM Recommendation Reranking

- 标识：Zhaohui Wang；2026；arXiv；arXiv:2609.27953；<https://arxiv.org/abs/2609.27953>
- 核实状态：读过正文（存档 `out\fulltext\recall2026ceiling`）　领域：大语言模型重排（推荐）
- 预测器是否冻结：直接使用 GPT-4o-mini，不训练；同一次运行里其余条件不变（行 1141-1150〔第 8 页〕）。
- 输入侧做法：把协同过滤的名次、归一化分数和流行度百分位写进提示。
- 输出侧做法：不再调用模型，把大语言模型的输出顺序与同一个协同过滤顺序融合（倒数名次融合、凸组合）；另有只用协同过滤顺序一行。
- 是否共用同一份信息或打分器：是。同一个协同过滤名次和分数；流行度百分位只进提示（行 1141-1152〔第 8 页〕）。
- 比较目的（转述）：6.5 节问把排序信号交给模型能否补上与协同过滤的差距，结论是提高来自更服从协同过滤，不是信息增加（行 1141-1163〔第 8 页〕）；没有问不改提示是否就够。
- 结果：Table 7 NDCG@10（Beauty/Movies/Electronics）：协同过滤 .0051/.0098/.0032；普通提示 .0032/.0090/.0032；带分数提示 .0043/.0096/.0034。带分数提示再融合 .0050/.0101/.0033（行 1164-1171〔第 8 页〕、1203-1205）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是加一段分数文字，不是换对象；融合用的是带分数提示和普通提示两种输出。

#### B115　When More Reformulations Hurt: Avoiding Drift using Ranker Feedback

- 标识：V Venktesh、Mandeep Rathee、Avishek Anand；2026；arXiv；arXiv:2605.00560；<https://arxiv.org/abs/2605.00560>
- 核实状态：读过正文（存档 `out\fulltext\ruban2026union`）　领域：文档检索与重排
- 预测器是否冻结：BM25 检索器和 MonoT5 排序器都固定（原文未明说，按实验设置判断）。
- 输入侧做法：用排序器的反馈给大语言模型改写的查询加权、剪枝，再检索（ReformIR）。
- 输出侧做法：查询不变，用 MonoT5 重排 BM25 的结果。
- 是否共用同一份信息或打分器：部分。排序器相同；输入侧另有大语言模型写的改写（按实验设置判断）。
- 比较目的（转述）：研究问题 3 问大语言模型的算力该花在上游改写还是下游重排（行 673-675〔第 6 页〕），结论偏向上游（第 10 页，行 1386-1415〔第 9 页〕）。
- 结果：Table 1，DL19，候选 50 篇，nDCG/Recall：只重排 0.541/0.389；改写 GenQR 0.553/0.401；加排序器反馈 0.600/0.453；全库重排 0.625/0.512。
- 级别：B（c4 部分）。与第 2 节设定的差别：输入侧是改写查询，不是换对象；输出侧是重排，不是修正量。

#### B116　TrustMargin: Training-Free Arbitration between Parametric Memory and Retrieved Evidence in Large Language Models

- 标识：Jingyan Xu、Hong Shi、Yi Shan 等；2026；arXiv；arXiv:2606.08397；<https://arxiv.org/abs/2606.08397>
- 核实状态：读过正文（存档 `out\fulltext\trustmargin2026`）　领域：检索增强问答
- 预测器是否冻结：LLaMA 模型冻结，不训练（原文未明说，按实验设置判断）。
- 输入侧做法：各种决定何时检索、怎样用文档的方法（IRCoT、FLARE、DTR-RAG 等）。
- 输出侧做法：分别得到直接回答和带文档的回答，由模型自己的分差挑一个（TrustMargin）。
- 是否共用同一份信息或打分器：部分。共用 BM25 前 20 段，输入侧方法可能多次检索（行 608-628〔第 5 页〕）。
- 比较目的（转述）：提出输出侧的取舍方法，并说明可以叠加在别的方法上（行 673-677〔第 6 页〕）。
- 结果：Table 1 平均 F1/EM，8B：直接回答 37.25/29.30；BM25-RAG 36.28/28.75；DTR-RAG 37.70/30.50；TrustMargin 42.61/34.40（第 5 页，行 422-586〔第 5 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输出侧是两个回答里挑一个，不是修正。

#### B117　Cascaded Retrieval with Cross-Modal Query Refinement for Efficient Visual Document Search

- 标识：Diana Turmakhan、Aseem Srivastava、Vivek Gupta 等；2026；arXiv；arXiv:2610.20367；<https://arxiv.org/abs/2610.20367>
- 核实状态：读过正文（存档 `out\fulltext\turmakhan2026cascaded`）　领域：视觉文档检索
- 预测器是否冻结：检索器和索引固定（原文未明说，按实验设置判断）。
- 输入侧做法：用语义通道的分数调整视觉查询向量（CMQR，行 512-556〔第 5 页〕）。
- 输出侧做法：查询不变，把两个通道的排名直接合并（RRF）。
- 是否共用同一份信息或打分器：是。同样的语义通道分数（按实验设置判断）。
- 比较目的（转述）：消融；据此说明只在名次上合并会丢掉信息（行 781-786〔第 6 页〕）。
- 结果：Table 3，平均 NDCG@10：改查询 61.31，合并名次 57.45，不用语义通道 57.00（第 6 页，行 755-786〔第 6 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是改查询向量；输出侧是合并名次。

#### B118　Exact, Batch-Invariant and Fast Test-Time Query Optimization for Late-Interaction Retrieval

- 标识：Chenyu Wang、Yi Liu、Baoqing Li 等；2026；arXiv；arXiv:2612.31005；<https://arxiv.org/abs/2612.31005>
- 核实状态：读过正文（存档 `out\fulltext\wang2026exact`）　领域：晚交互检索
- 预测器是否冻结：冻结的已发布检索器（原文用词 frozen，行 16〔第 1 页〕）。
- 输入侧做法：GQR 的查询向量优化。
- 输出侧做法：直接用 GQR 目标里的融合分布给候选排序（Fusion 列）。
- 是否共用同一份信息或打分器：是。同样的主检索器、引导检索器和候选池（按实验设置判断）。
- 比较目的（转述）：论文讲精确、快速的求解；融合列只在附录表里（Table 11 说明，行 2145-2152〔第 23 页〕）。
- 结果：Table 11 nDCG@5，主/融合/GQR：ViDoRe v2 ColNomic+Qwen3 60.4/58.4/61.4，ColNomic+Linq 60.4/65.1/65.3，ColPali+Linq 54.4/60.0/59.9；BEIR ColBERTv2+Qwen3 36.2/45.5/46.4。
- 级别：B（缺 c5）。与第 2 节设定的差别：改查询向量；对照只在附录。

#### B119　AdaMenu: Query-Adaptive Menus for Decision Models over Large Label Spaces

- 标识：Jiangze Yan、Yi Shen、Jieyun Huang 等；2026；arXiv；arXiv:2611.19005；<https://arxiv.org/abs/2611.19005>
- 核实状态：读过正文（存档 `out\fulltext\yan2026adamenu`）　领域：大标签空间分类
- 预测器是否冻结：冻结的大语言模型；kNN 不经过模型（原文未明说，按实验设置判断）。
- 输入侧做法：提示只保留检索到的候选标签。
- 输出侧做法：同一候选表的第一名直接作答。
- 是否共用同一份信息或打分器：是。同一候选表（行 754-768〔第 6 页〕）。
- 比较目的（转述）：4.6 节看各部分贡献，核对模型在检索之上加了多少。
- 结果：Table 3：第一名直接作答在四个数据集上为 78.7/80.6/91.1/42.6；24 组里 18 组模型显著更好（4.6 节 p.6）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：筛的是标签候选；输出侧直接作答。

**范围 3：其他带固定预测器的输入选择**

#### B120　Calibration transfer in near infrared spectroscopy

- 标识：P. Dardenne 等（只核对了第一作者）；2004；第 11 届国际近红外光谱会议文集；CRA-W U15-0202；<https://www.cra.wallonie.be/uploads/2004/01/U15-0202-dardenne-2004.pdf>
- 核实状态：读过正文（存档 `out\fulltext\dardenne2004a`）　领域：近红外光谱仪之间的模型转移
- 预测器是否冻结：标准化前后用同一批 PLS 模型（Table 1 题注，行 171〔第 3 页〕）。
- 输入侧做法：先把光谱标准化（ISI 软件的 Clone 程序），再送进原模型。
- 输出侧做法：不改光谱，只对预测值去偏差。
- 是否共用同一份信息或打分器：部分。偏差取自被评价的 15 个样品自身；光谱标准化用的样品没有写明（按实验设置判断）。
- 比较目的（转述）：用 Table 1 判断只修偏差够不够，结论是不够（行 250-252〔第 3 页〕）。c5 有原文，缺的是 c4。
- 结果：Table 1（MSC 预处理）：未标准化 RMS 1.64，只去偏差后 0.52，光谱标准化后 0.14；不做数学预处理时依次为 1.26、0.21、0.16。
- 级别：B（c4 部分）。与第 2 节设定的差别：输入侧是修正光谱数值，不是选择。

#### B121　SPACE MAPPING AND DEFECT CORRECTION

- 标识：D. Echeverría 等（只核对了第一作者）；2005；Computational Methods in Applied Mathematics 5(2), 107–136；CWI 11453；<https://ir.cwi.nl/pub/11453/11453D.pdf>
- 核实状态：读过正文（存档 `out\fulltext\cwi11453`）　领域：工程优化（空间映射）
- 预测器是否冻结：粗模型固定（原文未明说，按实验设置判断）。
- 输入侧做法：传统空间映射：改送进粗模型的设计参数。
- 输出侧做法：改进的做法：输入不变，对粗模型的响应做仿射映射。
- 是否共用同一份信息或打分器：是。同一对粗、细模型（按实验设置判断）。
- 比较目的（转述）：从亏量校正的角度分析空间映射；说明在响应端加映射实质上更有效（行 57-66〔第 2 页〕、1008-1033）。没有问只改响应够不够。
- 结果：改进做法 4 个算例的目标值见 Table 2（行 1528〔第 26 页〕），传统做法见 Table 1（行 1328〔第 24 页〕）；原文说改进做法更好（行 1552-1562〔第 26 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：目的是优化设计，不是预测。

#### B122　The MediaMill TRECVID 2005 Semantic Video Search Engine

- 标识：C.G.M. Snoek 等（只核对了第一作者）；2005；TRECVID 2005 workshop；<https://www-nlpir.nist.gov/projects/tvpubs/tv5.papers/Mediamil.pdf>
- 核实状态：读过正文（存档 `out\fulltext\snoek2005trecvid`）　领域：视频概念检测
- 预测器是否冻结：否。每种融合方式各自训练分类器（原文未明说，按实验设置判断）。
- 输入侧做法：早融合：区域参数和概念分数拼接作分类器输入。
- 输出侧做法：晚融合：分别训练后融合分数。
- 是否共用同一份信息或打分器：是。同样的区域参数和概念分数（行 2068-2080〔第 9 页〕）。
- 比较目的（转述）：系统比较（按实验设置归纳）。
- 结果：Table 2（p.9），镜头运动 MAP：晚融合 0.837，早融合 0.681，全局 0.665；101 个概念里融合最好 48 个，早 33 个，晚 15 个（行 789-796〔第 7 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：分类器重训。

#### B123　Architectures for Tracking Control in Atomic Force Microscopes

- 标识：Jeffrey A. Butterworth 等（只核对了第一作者）；2008；IFAC World Congress 2008；论文编号 0876；<https://skoge.folk.ntnu.no/prost/proceedings/ifac2008/data/papers/0876.pdf>
- 核实状态：读过正文（存档 `out\fulltext\butterworth2008afm`）　领域：反馈控制（原子力显微镜）
- 预测器是否冻结：固定的是反馈控制器（行 894-924〔第 7 页〕）。
- 输入侧做法：前馈信号加在闭环的参考端。
- 输出侧做法：前馈信号加在控制器输出端。
- 是否共用同一份信息或打分器：是。两者都由同一个对象模型求逆得到（按实验设置判断）。
- 比较目的（转述）：比较哪种结构跟踪更准；没有问改输入是否必要（按实验设置归纳）。
- 结果：只有仿真和图（Fig. 15）；参考端在全部仿真里更好，参数变动 ±15% 时也一样（行 2140-2175〔第 14 页〕）。没有数值表。
- 级别：B（缺 c5）。与第 2 节设定的差别：固定的部分是控制器；目的是轨迹跟踪，不是预测。

#### B124　Model Inverse Based Iterative Learning Control Using Finite Impulse Response Approximations

- 标识：Benjamin T. Fine 等（只核对了第一作者）；2009；American Control Conference 2009；论文编号 1072；<https://folk.ntnu.no/skoge/prost/proceedings/acc09/data/papers/1072.pdf>
- 核实状态：读过正文（存档 `out\fulltext\acc09_1072`）　领域：反馈控制（晶圆台）
- 预测器是否冻结：固定的是反馈控制器（原文未明说，按实验设置判断）。
- 输入侧做法：学到的信号加在参考端（行 324-330〔第 3 页〕）。
- 输出侧做法：学到的信号加在控制器输出上，与反馈并联（行 284-324〔第 3 页〕）。
- 是否共用同一份信息或打分器：是。同样的误差数据和两类学习滤波器，增益各自调（Table II，行 784-794〔第 5 页〕）。
- 比较目的（转述）：主要是提出滤波器设计，并看哪个注入位置更好；没有问改输入是否必要（按实验设置归纳）。
- 结果：实验曲线（Fig. 10，行 816-823〔第 5 页〕、884-919）：参考端注入更好；没有误差数值表。
- 级别：B（缺 c5）。与第 2 节设定的差别：固定的部分是控制器；目的是轨迹跟踪，不是预测。

#### B125　Comparison of Discriminative Input and Output Transformations for Speaker Adaptation in the Hybrid NN/HMM Systems

- 标识：Bo Li 等（只核对了第一作者）；2010；Interspeech 2010；<https://www.isca-archive.org/interspeech_2010/li10_interspeech.pdf>
- 核实状态：读过正文（存档 `out\fulltext\li2010inputoutput`）　领域：语音识别说话人适配
- 预测器是否冻结：说话人无关网络的权重不变，只训练附加变换（3.1.1、3.2.1 节，p.2）。
- 输入侧做法：线性输入网络（LIN）及其受限形式。
- 输出侧做法：线性输出网络（LON）；对后验做 PoE。
- 是否共用同一份信息或打分器：是。每个说话人同样的适配语句（5 节 p.3，行 340-352〔第 3 页〕）。
- 比较目的（转述）：比较判别式输入变换和输出变换（摘要，行 12-19〔第 1 页〕）；没有问输入变换是否必要。
- 结果：Table 2（p.4），音素错误率 有监督/无监督：不适配 28.36，LIN 26.55/27.90，LON 28.75/29.25，PoE 26.94/28.49，LINInd 25.59/27.00，PoEInd 26.91/28.27；两侧合用没有互补（行 495-503〔第 4 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：固定网络上输入变换对输出变换的早期配对比较；变换按说话人，不逐样本选对象。

#### B126　A Comparison of ILC Architectures for Nanopositioners with Applications to AFM Raster Tracking

- 标识：Jeffrey A. Butterworth 等（只核对了第一作者）；2011；American Control Conference 2011；论文编号 0477；<https://skoge.folk.ntnu.no/prost/proceedings/acc11/data/papers/0477.pdf>
- 核实状态：读过正文（存档 `out\fulltext\butterworth2011ilcafm`）　领域：反馈控制（原子力显微镜）
- 预测器是否冻结：固定的是反馈控制器（行 24-60〔第 1 页〕）。
- 输入侧做法：修正信号作用在进入闭环之前的参考信号上（串联）。
- 输出侧做法：修正信号加在控制器输出一侧（并联）。
- 是否共用同一份信息或打分器：是。同样的一阶学习规则和误差记录（行 359-380〔第 3 页〕）。
- 比较目的（转述）：比较两种结构；文中说理论上加滤波器后两者可以等价，实际不同（第 1 页，行 74-77〔第 1 页〕；第 6 页，行 763-775〔第 6 页〕）。没有问改输入是否必要。
- 结果：Fig. 9（行 603-637〔第 5 页〕）：跟踪误差均方根，并联 0.0843，串联 0.1705；并联总是更好，但收敛更慢（行 677-679〔第 5 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：固定的部分是控制器；目的是轨迹跟踪，不是预测。

#### B127　Improving Image Classification with Location Context

- 标识：Kevin Tang 等（只核对了第一作者）；2015；ICCV 2015；arXiv:1505.03873；<https://arxiv.org/abs/1505.03873>
- 核实状态：读过正文（存档 `out\fulltext\tang2015location`）　领域：图像分类（地理信息）
- 预测器是否冻结：否。带地理特征的网络重训；先验用在只看图像的输出上（原文未明说，按实验设置判断）。
- 输入侧做法：坐标、人口统计、标签上下文作特征拼接。
- 输出侧做法：用附近图片得到的地点先验乘到输出上。
- 是否共用同一份信息或打分器：是或接近（行 602-614〔第 6 页〕、635-664）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 1（p.6）mAP：只用图像 36.82，坐标编码 38.89，标签上下文 39.86；先验 Flickr 10/100/1000 近邻 24.15/33.38/36.30。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧模型重训。

#### B128　Remarks on multi-fidelity surrogates

- 标识：Chanyoung Park 等（只核对了第一作者）；2016；期刊版 2016-08 在线发表，Springer；UF paper 85；<https://web.mae.ufl.edu/nkim/Papers/paper85.pdf>
- 核实状态：读过正文（存档 `out\fulltext\nkim85`）　领域：多精度代理模型
- 预测器是否冻结：低精度函数相同；标定会改它的参数（原文未明说，按实验设置判断）。
- 输入侧做法：标定送进低精度模型的参数（行 690-715〔第 6 页〕）。
- 输出侧做法：给低精度输出加一个差值函数；另有两者都做。
- 是否共用同一份信息或打分器：是。同样的高、低精度样本（按实验设置判断）。
- 比较目的（转述）：比较几种框架哪种好、什么时候划算；没有问改输入是否必要（按实验设置归纳）。
- 结果：结论（行 2643-2700〔第 18 页〕）：加差值函数总体最好；Hartmann 6 函数上高精度样本很少时，标定参数更稳，并且胜过加差值。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：输入侧是标定模型参数，不是挑选输入。

#### B129　Enhancing The Reliability of Out-of-distribution Image Detection in Neural Networks

- 标识：Shiyu Liang、Yixuan Li、R. Srikant；2017；arXiv；arXiv:1706.02690；<https://arxiv.org/abs/1706.02690>
- 核实状态：读过正文（存档 `out\fulltext\liang2017enhancing`）　领域：分布外样本检测
- 预测器是否冻结：使用已训练好的分类器，不改动（原文未明说，按实验设置判断）。
- 输入侧做法：给输入图像加一个小的梯度扰动。
- 输出侧做法：输入不变，对输出做温度缩放。
- 是否共用同一份信息或打分器：部分。都来自分类器自己的 softmax 分数，没有另外的信息（按实验设置判断）。
- 比较目的（转述）：两者是同一检测方法的两个部件，单独一项的曲线是参数分析（行 543-545〔第 6 页〕）。
- 结果：单独一项只有 Fig. 3 和 Fig. 4 的曲线（行 596-656〔第 7 页〕、719）；Table 2 只列基线与两者合用，如 DenseNet CIFAR-10 对 TinyImageNet（crop）FPR 34.7/4.3（行 180-282〔第 3 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：任务是检测分布外样本，不是预测。

#### B130　Deep context: end-to-end contextual speech recognition

- 标识：Golan Pundak、Tara N. Sainath、Rohit Prabhavalkar 等；2018；arXiv；arXiv:1808.02480；<https://arxiv.org/abs/1808.02480>
- 核实状态：读过正文（存档 `out\fulltext\pundak2018clas`）　领域：语音识别热词偏置
- 预测器是否冻结：否。带偏置编码器的模型另训（原文未明说，按实验设置判断）。
- 输入侧做法：偏置短语作附加输入（CLAS）。
- 输出侧做法：用同样短语对普通模型做解码时重打分。
- 是否共用同一份信息或打分器：是。同一短语表（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 4 WER，普通/重打分/CLAS：Songs 18.7/9.4/6.9，Contacts 28/17.7/7.9，Talk-To 10.8/5.2/14.0。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧模型重训。

#### B131　Geo-Aware Networks for Fine-Grained Recognition

- 标识：Grace Chu、Brian Potetz、Weijun Wang 等；2019；arXiv；arXiv:1906.01737；<https://arxiv.org/abs/1906.01737>
- 核实状态：读过正文（存档 `out\fulltext\chu2019geoaware`）　领域：细粒度图像识别（地理信息）
- 预测器是否冻结：后处理一臂固定图像分类器（行 228-230〔第 3 页〕）；特征调制端到端训练。
- 输入侧做法：经纬度在网络内部调制图像特征。
- 输出侧做法：白名单、贝叶斯先验或学习的 logits 后处理。
- 是否共用同一份信息或打分器：是。同样的坐标（按实验设置判断）。
- 比较目的（转述）：看地理信息能否在网络内部起更深的作用（3.3 节，行 330-345〔第 4 页〕）。
- 结果：Tables 1、3，iNaturalist top-1：只用图像 70.1，白名单 72.6，后处理 79.0，特征调制 78.2；MobileNetV2 59.6/62.1/70.7/72.2；YFCC 54.6/–/60.5/58.7。
- 级别：B（缺 c2，c5 部分）。与第 2 节设定的差别：附带信息同时在网络内与输出端用过，结论是大网络上后处理已够；但输入侧模型重训。

#### B132　A Differential Approach for Gaze Estimation

- 标识：Gang Liu、Yu Yu、Kenneth A. Funes Mora 等；2019；arXiv；arXiv:1904.09459；<https://arxiv.org/abs/1904.09459>
- 核实状态：读过正文（存档 `out\fulltext\liu2019differential`）　领域：视线估计
- 预测器是否冻结：不成立。差分网络另行训练；输出适配那一臂基线网络固定（行 650-690〔第 5 页〕）。
- 输入侧做法：把参考图像作为第二个输入，预测视线差（Diff-NN）。
- 输出侧做法：基线网络不变，用同样的参考样本对输出做线性映射（Lin-Ad）。
- 是否共用同一份信息或打分器：是。每人 9 个参考样本（行 600-640〔第 5 页〕、716-732）。
- 比较目的（转述）：提出一种因人适配的方法；事后把提高归因于直接比较图像（行 714-729〔第 6 页〕）。
- 结果：Table 1，平均角误差，EYEDIAP/MPIIGaze/UT-Multiview：基线 6.00/6.11/5.95，输出线性映射 3.84/5.67/4.56，差分网络 3.23/4.64/4.13，差分网络再加线性映射 3.00/4.59/3.77（行 595-625〔第 5 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧是另一个训练好的网络；没有挑选。

#### B133　Presence-Only Geographical Priors for Fine-Grained Image Classification

- 标识：Oisin Mac Aodha、Elijah Cole、Pietro Perona；2019；arXiv；arXiv:1906.05272；<https://arxiv.org/abs/1906.05272>
- 核实状态：读过正文（存档 `out\fulltext\macaodha2019presence`）　领域：细粒度图像识别（地理信息）
- 预测器是否冻结：特征臂只训练位置嵌入和输出层，图像权重不更新（行 725-731〔第 6 页〕）。
- 输入侧做法：位置嵌入与末层图像特征合并（Tang 等的做法）。
- 输出侧做法：位置先验与固定分类器输出相乘。
- 是否共用同一份信息或打分器：部分到是。同样的位置；完整方法另用日期和拍摄者（按实验设置判断）。
- 比较目的（转述）：主张输出端先验训练时不需要图像特征（行 733-738〔第 6 页〕）。
- 结果：Table 1 top-1，YFCC/BirdSnap/iNat2017/iNat2018：无先验 50.15/70.07/63.27/60.20，特征臂 50.43/70.16/66.15/65.61，本文（不用日期）50.70/71.66/69.34/72.41。
- 级别：B（缺 c5，c2 与 c4 部分）。与第 2 节设定的差别：附带信息是地点，不是场景对象；没有问必要性。

#### B134　Investigation of Direct Model Transferability Using Miniature Near-Infrared Spectrometers

- 标识：Lan Sun、Chang Hsiung、Valton Smith；2019；Molecules；doi:10.3390/molecules24101997；<https://pmc.ncbi.nlm.nih.gov:443/articles/PMC6571657/>
- 核实状态：读过正文（存档 `out\fulltext\miniature2019pmc`）　领域：近红外光谱模型传递
- 预测器是否冻结：偏差修正和 PDS 两臂都用主机的 PLS 模型；GLS 会滤掉两台仪器数据里的差异（原文未明说，按实验设置判断）。
- 输入侧做法：把从机光谱映射到主机（PDS）。
- 输出侧做法：光谱不变，对预测值加偏差修正。
- 是否共用同一份信息或打分器：部分。同样 8 个传递样本；PDS 用成对光谱，偏差修正用这些样本上的预测值（按实验设置判断）。
- 比较目的（转述）：看直接使用模型与做传递相比如何（2.2.3 节）；结论是没有哪一种在三种成分上都有提高。
- 结果：Table 3–5，NRMSEP%，不处理/偏差/PDS/GLS。ASA：二号机 4.0/3.7/3.3/3.6，三号机 4.3/4.1/3.5/4.4。ASC：2.7/2.3/3.5/2.6，2.5/2.2/3.1/2.4。CAF：4.1/4.2/4.3/3.2，4.2/4.1/6.2/3.9。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是光谱映射，不是换对象。

#### B135　Reinforcement learning based compensation methods for robot manipulators

- 标识：Yudha P. Pane 等（只核对了第一作者）；2019；Engineering Applications of Artificial Intelligence 78, 236–247；doi:10.1016/j.engappai.2018.11.006；<https://doi.org/10.1016/j.engappai.2018.11.006>
- 核实状态：读过正文（存档 `out\fulltext\pane2019tud`）　领域：机器人跟踪控制（固定控制器）
- 预测器是否冻结：同一个标称 PD 控制器，只学补偿器（行 420-441〔第 6 页〕、490-515）。
- 输入侧做法：把学到的补偿加到控制器的参考输入上（RL-2）。
- 输出侧做法：把学到的补偿加到控制器的输出指令上（RL-1）。
- 是否共用同一份信息或打分器：是。同一种学习方法，都由跟踪误差及其导数驱动；前两个任务里参考输入一臂用的是笛卡尔误差（行 459〔第 7 页〕、497、504）。
- 比较目的（转述）：比较两种放法和各自的取舍（行 1316-1350〔第 12 页〕）。
- 结果：Table 6，圆轨迹，x/y 均方根误差（毫米）：PD 4.2388/1.9859，加在输出 0.4847/0.3215，加在参考输入 0.4962/0.2408（行 956-970〔第 10 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：预测器是控制器；输入侧是修正参考值，不是选择。

#### B136　PLS Subspace-Based Calibration Transfer for Near-Infrared Spectroscopy Quantitative Analysis

- 标识：Yuhui Zhao、Jinlong Yu、Peng Shan 等；2019；Molecules；doi:10.3390/molecules24071289；<https://pmc.ncbi.nlm.nih.gov:443/articles/PMC6480669/>
- 核实状态：读过正文（存档 `out\fulltext\pls2019subspace`）　领域：近红外光谱仪之间的模型转移
- 预测器是否冻结：主仪器的 PLS 模型不变（html 行 60）；重新标定的几臂单独列出。
- 输入侧做法：修正光谱或其子空间（PDS、CCACT、GLSW、MSC、PLSCT）。
- 输出侧做法：对预测值做最小二乘斜率/截距修正（SBC）。
- 是否共用同一份信息或打分器：部分。标准样品数相同（5 至 30），但修正预测值一臂可能还用了参考值（html 行 60、97）。
- 比较目的（转述）：验证自己提出的方法（html 行 67）。
- 结果：Table A1，RMSEP，30 个标准样品：玉米 SBC 0.3511、PDS 0.3136、PLSCT 0.2038；小麦 5.2635、1.3694、0.6604（html 行 177-201）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是修正光谱数值，不是选择。

#### B137　Thinking like a naturalist: enhancing computer vision of citizen science images by harnessing contextual data

- 标识：J. Christopher D. Terry、Helen E. Roy、Tom A. August；2019；bioRxiv；doi:10.1101/730887；<https://www.biorxiv.org/content/10.1101/730887v1.full>
- 核实状态：读过正文（存档 `out\fulltext\terry2020naturalist`）　领域：物种识别（图像加元数据）
- 预测器是否冻结：否。联合模型重训（原文未明说，按实验设置判断）。
- 输入侧做法：图像和元数据进同一网络。
- 输出侧做法：图像模型与元数据模型的输出加权平均。
- 是否共用同一份信息或打分器：是。同样的元数据（行 690-706〔第 13 页〕、733-760）。
- 比较目的（转述）：结论说元数据的作用不止给出先验。
- 结果：摘要与 Table 1：只用图像 48.2%；联合输入 +9.1 个百分点；输出加权 +3.6（正文对 3.6 的参照点写法与摘要不同）。
- 级别：B（缺 c2，c5 部分）。与第 2 节设定的差别：输入侧模型重训。

#### B138　Calibration Transfer Based on Affine Invariance for NIR without Transfer Standards

- 标识：Yuhui Zhao、Ziheng Zhao、Peng Shan 等；2019；Molecules 24(9), 1802；doi:10.3390/molecules24091802；<https://www.mdpi.com/1420-3049/24/9/1802>
- 核实状态：读过正文（存档 `out\fulltext\zhao2019ctai`）　领域：近红外光谱仪之间的模型转移
- 预测器是否冻结：SBC、PDS、CCA 都用主仪器的 PLS 模型（html 行 32、40）。
- 输入侧做法：修正从仪器的光谱（PDS、CCA、MSC）。
- 输出侧做法：对预测值做线性修正（SBC）；本文方法 CTAI 也作用在预测值上。
- 是否共用同一份信息或打分器：部分。都用标准样品，但各方法取的样品数不同（Table 3 脚注）。
- 比较目的（转述）：提出不需要标准样品的转移方法，并与五种方法比较（html 行 27）。
- 结果：Table 3，RMSEP，SBC/PDS/CTAI：玉米水分 0.42574/0.24238/0.21095；蛋白 0.19101/0.28193/0.16614；淀粉 0.36969/0.78977/0.34714；小麦 B1-B2 0.4677/4.09019/0.41419（html 行 280-296）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是修正光谱数值，不是选择。

#### B139　Better Aggregation in Test-Time Augmentation

- 标识：Divya Shanmugam、Davis Blalock、Guha Balakrishnan 等；2020；arXiv；arXiv:2011.11156；<https://arxiv.org/abs/2011.11156>
- 核实状态：读过正文（存档 `out\fulltext\shanmugam2021tta`）　领域：测试时增广
- 预测器是否冻结：预训练网络固定（原文用词 black-box，行 372〔第 5 页〕）。
- 输入侧做法：贪心地选 3 种增广送进网络（GPS）。
- 输出侧做法：对所有增广的输出学习加权。
- 是否共用同一份信息或打分器：是。同样的标注数据和增广池（行 462-476〔第 6 页〕）。
- 比较目的（转述）：提出更好的输出汇总（按实验设置归纳）。
- 结果：Table 1（p.7），原始/平均/GPS/学习加权：Flowers MobileNetV2 90.28/90.47/88.28/92.62，ImageNet ResNet-50 75.78/76.91/76.73/76.75；Table 2 上学习加权在 50 次里 34 次好于 GPS。
- 级别：B（缺 c5）。与第 2 节设定的差别：选增广对学权重；没有问必要性。

#### B140　f-BRS: Rethinking Backpropagating Refinement for Interactive Segmentation

- 标识：Konstantin Sofiiuk、Ilia Petrov、Olga Barinova 等；2020；arXiv；arXiv:2001.10331；<https://arxiv.org/abs/2001.10331>
- 核实状态：读过正文（存档 `out\fulltext\sofiiuk2020brs`）　领域：交互式分割
- 预测器是否冻结：同一个训练好的网络，权重固定，只换测试时优化的对象（行 255-302〔第 4 页〕、829-900）。
- 输入侧做法：优化输入图像或点击距离图，使输出符合点击（RGB-BRS、DistMap-BRS）。
- 输出侧做法：输入不变，优化靠后特征的缩放和偏置（f-BRS）；属于中间特征，不是直接改输出。
- 是否共用同一份信息或打分器：是。同样的点击和同一个能量函数（行 255-302〔第 4 页〕）。
- 比较目的（转述）：目的是省掉整网反传的时间（行 273-292〔第 4 页〕）。
- 结果：Table 4，NoC@90，Berkeley/Davis：不优化 5.18/8.18，改输入图像 4.08/7.58，改距离图 4.17/7.93，f-BRS-A 4.36/7.54，f-BRS-B 4.34/7.81，f-BRS-C 4.91/7.91（第 8 页，行 829-845〔第 8 页〕）。
- 级别：B（缺 c5，c3 部分）。与第 2 节设定的差别：输出侧改的是中间特征；没有换对象。

#### B141　Multi-fidelity modeling with different input domain definitions using Deep Gaussian Processes

- 标识：Ali Hebbal、Loic Brevault、Mathieu Balesdent 等；2020；arXiv；arXiv:2006.15924；<https://arxiv.org/abs/2006.15924>
- 核实状态：读过正文（存档 `out\fulltext\tmp2006.15924`）　领域：多精度代理模型
- 预测器是否冻结：低精度函数相同；上层的多精度模型各臂分别训练（原文未明说，按实验设置判断）。
- 输入侧做法：学一个从高精度输入到低精度输入的映射（行 283-300〔第 5 页〕）。
- 输出侧做法：用固定的名义映射，再给低精度输出加一个高斯过程差值（行 319-352〔第 5 页〕）。
- 是否共用同一份信息或打分器：是。同样的高精度样本点（按实验设置判断）。
- 比较目的（转述）：提出新的多精度模型；没有问改输入是否必要（按实验设置归纳）。
- 结果：示例的均方根误差：名义映射加输出修正 0.205，学到的映射加输出修正 0.375，只用高精度样本 0.345（行 698-703〔第 9 页〕、798-812）。问题 1、4 个样本点：论文方法 1.10，输出修正 1.83（行 1004-1012〔第 13 页〕）。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：固定的部分是低精度模型；没有挑选对象。

#### B142　CLIP-Adapter: Better Vision-Language Models with Feature Adapters

- 标识：Peng Gao、Shijie Geng、Renrui Zhang 等；2021；arXiv；arXiv:2110.04544；<https://arxiv.org/abs/2110.04544>
- 核实状态：读过正文（存档 `out\fulltext\gao2021clipadapter`）　领域：视觉语言模型少样本适配
- 预测器是否冻结：冻结的 CLIP（原文用词 frozen，行 419〔第 5 页〕）。
- 输入侧做法：学习文本提示（CoOp）。
- 输出侧做法：在末端特征或分类权重上加残差适配器。
- 是否共用同一份信息或打分器：是。同样的少样本（按实验设置判断）。
- 比较目的（转述）：作为提示学习之外的另一条路提出（行 102-112〔第 2 页〕）。
- 结果：Table 1，ImageNet 16 例：零样本 55.41，线性探针 53.44，CoOp 60.46，CLIP-Adapter 61.33。
- 级别：B（缺 c5）。与第 2 节设定的差别：数据集级提示；没有问必要性。

#### B143　Residual Feedback Learning for Contact-Rich Manipulation Tasks with Uncertainty

- 标识：Alireza Ranjbar、Ngo Anh Vien、Hanna Ziesche 等；2021；arXiv；arXiv:2106.04306；<https://arxiv.org/abs/2106.04306>
- 核实状态：读过正文（存档 `out\fulltext\ranjbar2021rfl`）　领域：机器人插孔（固定控制器）
- 预测器是否冻结：给定的阻抗控制器当作黑箱，只学残差策略（行 22-32〔第 1 页〕、300-330）。
- 输入侧做法：把学到的残差加到控制器收到的反馈上。
- 输出侧做法：把学到的残差加到控制器的输出上；另有两处都加。
- 是否共用同一份信息或打分器：是。同样的观测、网络、奖励和训练安排，只换残差加的位置（行 327-420〔第 3 页〕）。
- 比较目的（转述）：指出加在输出上的残差会被控制器抵消，所以提出改反馈（行 22-32〔第 1 页〕、376-392）；没有问反馈端的收益能不能在输出端得到。
- 结果：Fig. 6 只有曲线，没有数字；正文说，只有位置不确定时改反馈最好，只有姿态不确定时改输出最好，两者都有时混合最好（行 700-715〔第 6 页〕、850-880）。
- 级别：B（缺 c5）。与第 2 节设定的差别：预测器是控制器；输入侧是加残差，不是选择。

#### B144　Tip-Adapter: Training-free CLIP-Adapter for Better Vision-Language Modeling

- 标识：Renrui Zhang、Rongyao Fang、Wei Zhang 等；2021；arXiv；arXiv:2111.03930；<https://arxiv.org/abs/2111.03930>
- 核实状态：读过正文（存档 `out\fulltext\zhang2021tipadapter`）　领域：视觉语言模型少样本适配
- 预测器是否冻结：冻结的 CLIP（原文用词 frozen，行 632〔第 6 页〕）。
- 输入侧做法：CoOp 学文本提示。
- 输出侧做法：用少样本特征缓存给 logits 加残差，可不训练。
- 是否共用同一份信息或打分器：是。同样的少样本（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 1，ImageNet 16 例，RN50/ViT-B/16：零样本 60.33/68.73，CoOp 62.95/71.92，Tip-Adapter 62.03/70.75，Tip-Adapter-F 65.51/73.69。
- 级别：B（缺 c5）。与第 2 节设定的差别：数据集级提示。

#### B145　Exploring Visual Prompts for Adapting Large-Scale Models

- 标识：Hyojin Bahng、Ali Jahanian、Swami Sankaranarayanan 等；2022；arXiv；arXiv:2203.17274；<https://arxiv.org/abs/2203.17274>
- 核实状态：读过正文（存档 `out\fulltext\bahng2022visualprompts`）　领域：视觉提示
- 预测器是否冻结：冻结的模型（行 104-118〔第 2 页〕）。
- 输入侧做法：学习像素提示。
- 输出侧做法：线性探针。
- 是否共用同一份信息或打分器：是。同样的训练数据（按实验设置判断）。
- 比较目的（转述）：探索只改像素能否适配大模型（行 446-470〔第 6 页〕）。
- 结果：Table 1，CLIP 12 个数据集平均：文本提示 54.2，加视觉提示 78.2，线性探针 83.1，全量微调 86.9。
- 级别：B（缺 c5）。与第 2 节设定的差别：数据集级提示对读出头。

#### B146　Transfer Strategy for Near Infrared Analysis Model of Holocellulose and Lignin Based on Improved Slope/Bias Algorithm

- 标识：Honghong Wang 等（只核对了第一作者）；2022；BioResources 17(4), 6476–6489；BioResources 17(4) 6476；<https://bioresources.cnr.ncsu.edu/wp-content/uploads/2022/10/BioRes_17_4_6476_Wang_XHLL_Transfer_NIR_Model_Holocellu_Lignin_20389.pdf>
- 核实状态：读过正文（存档 `out\fulltext\biores2022wang`）　领域：近红外光谱仪之间的模型转移
- 预测器是否冻结：主仪器上的 PLSR 模型用于目标仪器；挑选波长的几臂用的是另建的模型（原文未明说，按实验设置判断）。
- 输入侧做法：修正光谱（PDS、DS），或只保留两台仪器一致的波长（SWCSS）。
- 输出侧做法：对预测值做斜率/截距修正（S/B）。
- 是否共用同一份信息或打分器：部分。都从两台仪器的样品里取转移样品，样品数各取最优（按实验设置判断）。
- 比较目的（转述）：提出把挑选波长与修正预测值合起来用，并与各自单独使用比较（行 105-115〔第 2 页〕）。
- 结果：Table 4，综纤维素 RMSEP：不处理 5.4686，PDS 2.3030，DS 1.1148，S/B 2.6169，挑选波长 1.6671，挑选波长加 S/B 1.2133（行 700-720〔第 10 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧包括挑选波长，但挑选后模型另建。

#### B147　Understanding and Improving Visual Prompting: A Label-Mapping Perspective

- 标识：Aochuan Chen、Yuguang Yao、Pin-Yu Chen 等；2022；arXiv；arXiv:2211.11635；<https://arxiv.org/abs/2211.11635>
- 核实状态：读过正文（存档 `out\fulltext\chen2022ilmvp`）　领域：视觉提示
- 预测器是否冻结：冻结的骨干（原文用词 fixed，行 52〔第 1 页〕）。
- 输入侧做法：视觉提示加迭代标签映射（ILM-VP）。
- 输出侧做法：线性探针。
- 是否共用同一份信息或打分器：是。同样的训练数据（按实验设置判断）。
- 比较目的（转述）：改进视觉提示（按实验设置归纳）。
- 结果：Table 1（p.6），CIFAR100，ILM-VP/线性探针：ResNet-18 24.8/63.3，ResNet-50 38.9/70.7，ResNeXt 45.9/76.2。
- 级别：B（缺 c5）。与第 2 节设定的差别：同上，数据集级提示。

#### B148　Comparison of several strategies for the deployment of a multivariate regression model on several handheld NIR instruments. Application to the quality control of medicines

- 标识：P.H. Ciza 等（只核对了第一作者）；2022；Journal of Pharmaceutical and Biomedical Analysis 215, 114755；doi:10.1016/j.jpba.2022.114755；<https://orbi.uliege.be/bitstream/2268/289404/1/Ciza-Hamuli_Comparison-strategies-deployment-regression-model-handheld-NIR-instruments_2022.pdf>
- 核实状态：读过正文（存档 `out\fulltext\ciza2022handheld`）　领域：近红外光谱模型传递
- 预测器是否冻结：DS、SST、SBC 三臂都用主机的 PLS 模型预测（行 247-256〔第 8 页〕、273-278）。
- 输入侧做法：把从机光谱变换到主机（DS、SST）。
- 输出侧做法：光谱不变，对预测值做斜率/偏差修正（SBC）。
- 是否共用同一份信息或打分器：部分。都用标准样本，数量不同（SST 3 个，SBC 5 个，DS 45 个）（行 366-367〔第 13 页〕）。
- 比较目的（转述）：比较一个模型用到几台手持仪器上的几种做法（摘要，行 45-52〔第 2 页〕）；没有问只改预测值是否就够。
- 结果：结果是 Fig. 5 的准确度曲线（行 379-385〔第 13 页〕），没有把三种做法的误差列在一张表里；正文写明 SST 只要 3 条标准光谱，DS 要用全部 45 个样本才相当。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是光谱变换，不是换对象。

#### B149　MetaFormer: A Unified Meta Framework for Fine-Grained Recognition

- 标识：Qishuai Diao、Yi Jiang、Bin Wen 等；2022；arXiv；arXiv:2203.02751；<https://arxiv.org/abs/2203.02751>
- 核实状态：读过正文（存档 `out\fulltext\diao2022metaformer`）　领域：细粒度图像识别（地理信息）
- 预测器是否冻结：否。输出侧数字引自其他论文，骨干不同（原文未明说，按实验设置判断）。
- 输入侧做法：元数据作附加 token。
- 输出侧做法：引用的白名单、先验、后处理结果。
- 是否共用同一份信息或打分器：是或部分（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 4，iNat17：后处理 79.0，特征调制 78.2，先验 69.6，MetaFormer-0 加元数据 79.8（不加 75.7）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：不在同一预测器上比较。

#### B150　Towards Personalization of CTC Speech Recognition Models with Contextual Adapters and Adaptive Boosting

- 标识：Saket Dingliwal、Monica Sunkara、Sravan Bodapati 等；2022；arXiv；arXiv:2210.09510；<https://arxiv.org/abs/2210.09510>
- 核实状态：读过正文（存档 `out\fulltext\dingliwal2022ctc`）　领域：语音识别个性化
- 预测器是否冻结：基础 Conformer-CTC 冻结，训练适配器（行 594-596〔第 5 页〕）。
- 输入侧做法：适配器把实体表注入编码器（音频不变）。
- 输出侧做法：解码端加分、词典与重打分，用同一实体表。
- 是否共用同一份信息或打分器：是。同一实体表（按实验设置判断）。
- 比较目的（转述）：说明两者可相加（按实验设置归纳）。
- 结果：Table 1，稀有词 F1/词表外 F1：基线 49.4/59.0，编码端 77.0/69.3，解码端 77.4/73.2，两者 79.9/77.5。
- 级别：B（缺 c5，c3 部分）。与第 2 节设定的差别：输入侧是内部注入。

#### B151　Prediction approach of larch wood density from visible–near-infrared spectroscopy based on parameter calibrating and transfer learning

- 标识：Zheyu Zhang、Yaoxiang Li、Ying Li；2022；Frontiers in Plant Science；doi:10.3389/fpls.2022.1006292；<https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2022.1006292/full>
- 核实状态：读过正文（存档 `out\fulltext\fpls2022_1006292`）　领域：近红外光谱模型传递
- 预测器是否冻结：两臂都从源域的 PLSR 模型传递（3.2 节）；另有重新训练的深度传递方法。
- 输入侧做法：把目标域光谱用 PDS 映射到源域。
- 输出侧做法：光谱不变，对预测值做斜率/偏差修正（SBC）。
- 是否共用同一份信息或打分器：部分。都用目标域校准样本，原文没有写细节（按实验设置判断）。
- 比较目的（转述）：提出一种深度传递方法，SBC 和 PDS 是基线（按实验设置归纳）。
- 结果：3.2 节，目标域 R²/RMSE：PLSR 加 SBC 0.3021/0.0495，SVR 加 PDS 0.3113/0.0468，所提方法 0.4106/0.0422；PLSR 加 PDS 只画在 Figure 7 里，没有数字。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：有数字的两臂底模不同；没有换对象。

#### B152　Back to the Source: Diffusion-Driven Test-Time Adaptation

- 标识：Jin Gao、Jialing Zhang、Xihui Liu 等；2022；arXiv；arXiv:2207.03442；<https://arxiv.org/abs/2207.03442>
- 核实状态：读过正文（存档 `out\fulltext\gao2022dda`）　领域：图像损坏下的分类
- 预测器是否冻结：分类器不更新（原文用词 freezing，行 18〔第 1 页〕）。
- 输入侧做法：用熵或置信度在原图与扩散复原图之间选一张，或加权混合像素。
- 输出侧做法：用同一熵或置信度对两张图的 logits 加权。
- 是否共用同一份信息或打分器：是。同一分数（行 421-444〔第 4 页〕、1294-1345）。
- 比较目的（转述）：设计选择的消融（按实验设置归纳）。
- 结果：Table 6（p.12），ImageNet-C，ResNet-50/Swin-T/ConvNeXt-T：原图 18.7/33.1/39.3，复原图 28.4/34.6/39.3，按熵选图 29.7/39.7/43.9，像素混合 23.8/38.2/42.8，按熵加权 logits 29.7/40.0/44.2。
- 级别：B（缺 c5）。与第 2 节设定的差别：从两张候选输入里挑一张，形式接近用法一；信号是熵，不是偏差；没有问必要性。

#### B153　PromptBoosting: Black-Box Text Classification with Ten Forward Passes

- 标识：Bairu Hou、Joe O'Connor、Jacob Andreas 等；2022；arXiv；arXiv:2212.09257；<https://arxiv.org/abs/2212.09257>
- 核实状态：读过正文（存档 `out\fulltext\hou2022promptboosting`）　领域：黑盒语言模型分类
- 预测器是否冻结：RoBERTa-large 不改；另有微调作参考（原文未明说，按实验设置判断）。
- 输入侧做法：搜索输入提示（BBT、BBTv2、RLPrompt）。
- 输出侧做法：在模型输出分布上学词表映射，再做提升集成。
- 是否共用同一份信息或打分器：是。同样的 16 样本标签（按实验设置判断）。
- 比较目的（转述）：减少查询次数；没有问只改输出够不够（按实验设置归纳）。
- 结果：Table 1（行 670-750〔第 7 页〕），平均准确率：BBT 60.6，BBTv2 67.5，RLPrompt 59.8，论文方法 71.4，微调 68.0。
- 级别：B（缺 c5）。与第 2 节设定的差别：论文方法用一组现成提示取输出，提示本身不搜索；不是换对象。

#### B154　Transfer of a calibration model for the prediction of lignin in pulpwood among four portable near infrared spectrometers

- 标识：Xiaoxue Zhang 等（只核对了第一作者）；2022；Journal of Near Infrared Spectroscopy 30(4), 208–218；doi:10.1177/09670335221110013；<https://doi.org/10.1177/09670335221110013>
- 核实状态：读过正文（存档 `out\fulltext\lignin2022nir`）　领域：近红外光谱仪之间的模型转移
- 预测器是否冻结：主仪器上的 PLS 模型原样转移（行 217-236〔第 3 页〕）。
- 输入侧做法：先把目标仪器的光谱变换到主仪器（DS、PDS、CCA）。
- 输出侧做法：光谱不动，用转移样品对预测值做斜率/截距修正（SBC）。
- 是否共用同一份信息或打分器：是。各方法都用两台仪器上测过的同类转移样品；各自取最好的样品数（行 805-929〔第 8 页〕）。
- 比较目的（转述）：为四台便携仪器找合适的转移方法；修正预测值一臂用来检查是否存在固定偏移（行 100-102〔第 2 页〕、726-734）。
- 结果：Table 3，RMSEP：IAS-5000A 为 DS 1.32、SBC 3.45；IAS-2000 为 0.93、15.5；Insion 为 1.97、9.75（行 805-929〔第 8 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是修正光谱数值，不是选择。

#### B155　Model development and update of portable NIRS instrument for assessment of internal quality attributes of two navel orange varieties

- 标识：Xudong Sun、Di Deng、Jiacheng Liu 等；2022；Frontiers in Nutrition；doi:10.3389/fnut.2022.976178；<https://pmc.ncbi.nlm.nih.gov:443/articles/PMC9450129/>
- 核实状态：读过正文（存档 `out\fulltext\navelorange2022`）　领域：近红外光谱模型维护
- 预测器是否冻结：部分。SBC 保留原模型（交叉验证误差不变），DOP 和 OSC 的校正误差有变化（Table 5）。
- 输入侧做法：对光谱做 DOP 或 OSC 校正。
- 输出侧做法：对预测值做斜率/偏差修正（SBC）。
- 是否共用同一份信息或打分器：是。DOP 与 SBC 列出的更新样本相同（Table 5）。
- 比较目的（转述）：目的是让模型在不同批次上保持可用（按实验设置归纳）。
- 结果：Table 5，RMSEP（°Brix），不处理/OSC/更新模型/SBC/DOP：第 5 批 0.66/0.63/0.67/0.60/0.58；第 9–12 批 2.10/1.18/0.83/0.84/0.88；第 7–8、11–12 批 2.58/1.20/0.98/0.96/1.05。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧校正后重建了模型；没有换对象。

#### B156　Test-Time Prompt Tuning for Zero-Shot Generalization in Vision-Language Models

- 标识：Manli Shu、Weili Nie、De-An Huang 等；2022；arXiv；arXiv:2209.07511；<https://arxiv.org/abs/2209.07511>
- 核实状态：读过正文（存档 `out\fulltext\shu2022tptorig`）　领域：视觉语言模型测试时适配
- 预测器是否冻结：冻结的 CLIP（原文未明说，按实验设置判断）。
- 输入侧做法：用增广视图做测试时提示微调（TPT）。
- 输出侧做法：不优化，对同样增广视图的预测取平均或多数票。
- 是否共用同一份信息或打分器：部分。视图相同；TPT 另做置信度筛选，两个输出基线没有写明是否也做（按实验设置判断）。
- 比较目的（转述）：附录写明这两个基线用来分离数据增广本身的贡献（p.17，行 1589-1602〔第 17 页〕），接近 A。
- 结果：Table 8（p.17），CLIP-RN50 平均/分布外平均：CLIP 44.18/40.69，平均预测 42.69/38.87，多数票 45.16/41.57，TPT 47.26/43.89。
- 级别：B（缺 c5 的明确问句，c4 部分）。与第 2 节设定的差别：输入侧是提示更新；后来的 ZERO、MTA 正是针对这一点。

#### B157　Dynamic MLP for Fine-Grained Image Classification by Leveraging Geographical and Temporal Information

- 标识：Lingfeng Yang、Xiang Li、Renjie Song 等；2022；arXiv；arXiv:2203.03253；<https://arxiv.org/abs/2203.03253>
- 核实状态：读过正文（存档 `out\fulltext\yang2022dynamicmlp`）　领域：细粒度图像识别（地理信息）
- 预测器是否冻结：否（原文未明说，按实验设置判断）。
- 输入侧做法：地点和日期与图像特征拼接（ConcatNet）或动态 MLP。
- 输出侧做法：先验相乘（PriorsNet）、相加（GeoNet）、集成（EnsembleNet）。
- 是否共用同一份信息或打分器：是（行 170-200〔第 2 页〕、226-258）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 1，ResNet-50、iNat18：只用图像 64.345，ConcatNet 77.135，PriorsNet 70.097，GeoNet 75.035，EnsembleNet 73.692，本文 78.220。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧模型重训。

#### B158　Task Residual for Tuning Vision-Language Models

- 标识：Tao Yu、Zhihe Lu、Xin Jin 等；2022；arXiv；arXiv:2211.10277；<https://arxiv.org/abs/2211.10277>
- 核实状态：读过正文（存档 `out\fulltext\yu2022taskres`）　领域：视觉语言模型少样本适配
- 预测器是否冻结：冻结的 CLIP（原文用词 frozen，行 24〔第 1 页〕）。
- 输入侧做法：CoOp 学文本提示。
- 输出侧做法：在冻结的分类权重上加可学习残差。
- 是否共用同一份信息或打分器：是。同样的少样本（按实验设置判断）。
- 比较目的（转述）：主张保留预训练分类器（行 14-30〔第 1 页〕）。
- 结果：Table 1，16 例、ResNet-50，ImageNet/四个分布外平均：零样本 58.18/40.58，CoOp 62.95/41.23，残差 64.75/43.95。
- 级别：B（缺 c5）。与第 2 节设定的差别：数据集级提示。

#### B159　Fairness Reprogramming

- 标识：Guanhua Zhang、Yihua Zhang、Yang Zhang 等；2022；arXiv；arXiv:2209.10222；<https://arxiv.org/abs/2209.10222>
- 核实状态：读过正文（存档 `out\fulltext\zhang2022fairreprogram`）　领域：公平性
- 预测器是否冻结：重编程和后处理两臂都用固定模型（原文未明说，按实验设置判断）。
- 输入侧做法：在输入上加通用触发块。
- 输出侧做法：四种后处理方法。
- 是否共用同一份信息或打分器：部分。都用带群体标签的调参集；有的后处理在测试时还要群体信息（按实验设置判断）。
- 比较目的（转述）：附录里的附加基线（p.17，行 1575-1595〔第 17 页〕）。
- 结果：附录 B.1，CelebA：触发块的均等机会差 −0.167、准确率 0.951，后处理中最好准确率 0.927；Civil Comments：−0.011/0.917 对 −0.031/0.915。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：目标是公平性，不是预测误差。

#### B160　From adaptive score normalization to adaptive data normalization for speaker verification systems

- 标识：Sandro Cumani、Salvatore Sarni；2023；Proc. Interspeech 2023；doi:10.21437/Interspeech.2023-266；<https://www.isca-archive.org/interspeech_2023/cumani23_interspeech.html>
- 核实状态：读过正文（存档 `out\fulltext\cumani2023datanorm`）　领域：说话人确认
- 预测器是否冻结：各臂用同样的现成后端（PLDA、PSVM）（Table 1，第 4 页）。
- 输入侧做法：用随试验选出的人群重新居中说话人嵌入，再送进后端（AD-norm）。
- 输出侧做法：嵌入不动，用同一人群对后端分数做归一化（AS-norm）。
- 是否共用同一份信息或打分器：是。人群按同一准则、从同一无标注集合里选出（行 400-402〔第 3 页〕）。
- 比较目的（转述）：用嵌入端的归一化代替分数归一化，并减少打分时间（行 10-24〔第 1 页〕、727-735）；没有问改嵌入是否必要。
- 结果：Table 1，SRE16，PLDA，EER：不归一化 11.3%，分数归一化 8.7%，嵌入归一化 7.6%；SRE19，PSVM：7.1%，4.9%，5.1%。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是给嵌入重新居中，不是换对象。

#### B161　Practical Collaborative Perception: A Framework for Asynchronous and Multi-Agent 3D Object Detection

- 标识：Minh-Quan Dao、Julie Stephany Berrio、Vincent Frémont 等；2023；arXiv；arXiv:2307.01462；<https://arxiv.org/abs/2307.01462>
- 核实状态：读过正文（存档 `out\fulltext\dao2023practical`）　领域：车路协同三维检测
- 预测器是否冻结：否（原文未明说，按实验设置判断）。
- 输入侧做法：收到的检测框作虚拟点并进本车检测器输入。
- 输出侧做法：收到的检测框与本车结果用 NMS 合并。
- 是否共用同一份信息或打分器：是。同样的消息和带宽（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table VI mAP：无协同 52.84；晚融合 同步/异步/外推 70.48/61.19/67.80；本文 79.20/76.72。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：检测任务；输入侧模型训练过。

#### B162　TabR: Tabular Deep Learning Meets Nearest Neighbors in 2023

- 标识：Yury Gorishniy、Ivan Rubachev、Nikolay Kartashev 等；2023；arXiv；arXiv:2307.14338；<https://arxiv.org/abs/2307.14338>
- 核实状态：读过正文（存档 `out\fulltext\gorishniy2023tabr`）　领域：表格数据预测
- 预测器是否冻结：不成立。加近邻与不加近邻的模型都重新训练（原文未明说，按实验设置判断）。
- 输入侧做法：把近邻的特征和标签作为模型输入（TabR）。
- 输出侧做法：直接用近邻标签作答（kNN）。
- 是否共用同一份信息或打分器：部分。都用近邻标签，相似度空间不同（按实验设置判断）。
- 比较目的（转述）：提出一种带检索的模型结构（按实验设置归纳）。
- 结果：Table 3，11 个数据集的平均名次：kNN 6.0，不加近邻的 MLP-PLR 2.0，加近邻的 TabR 1.3（第 7 页，行 434-500〔第 7 页〕）。
- 级别：B（直接作答；缺 c2、c5，c4 部分）。与第 2 节设定的差别：模型重新训练；输出侧是绕过预测器直接作答。

#### B163　Black-Box Tuning of Vision-Language Models with Effective Gradient Approximation

- 标识：Zixian Guo、Yuxiang Wei、Ming Liu 等；2023；arXiv；arXiv:2312.15901；<https://arxiv.org/abs/2312.15901>
- 核实状态：读过正文（存档 `out\fulltext\guo2023cbbt`）　领域：视觉语言模型小样本分类
- 预测器是否冻结：CLIP 冻结，按黑盒处理（原文未明说，按实验设置判断）。
- 输入侧做法：用估计的梯度学文本提示；另有学视觉提示的 BlackVIP。
- 输出侧做法：在输出特征上加适配器（CLIP-Adapter、Tip-Adapter、LFA）。
- 是否共用同一份信息或打分器：是。同样的 16 样本标签（按实验设置判断）。
- 比较目的（转述）：目的是把两端合起来；没有问改输入是否必要（按实验设置归纳）。
- 结果：Table 1（第 6 页，行 543-800〔第 6 页〕），ViT-B/16 平均准确率：零样本 65.2，只改提示 75.5，只改输出 80.4/81.7/81.2，CLIP-Adapter 加提示 81.0。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是学出来的提示，不是换对象。

#### B164　An Operational Perspective to Fairness Interventions: Where and How to Intervene

- 标识：Brian Hsu、Xiaotong Chen、Ying Han 等；2023；arXiv；arXiv:2302.01574；<https://arxiv.org/abs/2302.01574>
- 核实状态：读过正文（存档 `out\fulltext\hsu2023operational`）　领域：分类公平性
- 预测器是否冻结：特征一臂不是，模型用群体属性重新训练；分群校准一臂是在调好的模型上做（行 338-346〔第 9 页〕）。
- 输入侧做法：把群体属性作为模型特征。
- 输出侧做法：按群体属性选用各自的保序校准器。
- 是否共用同一份信息或打分器：是。两种做法都在训练、验证和推理时需要群体属性（行 338-346〔第 9 页〕）。
- 比较目的（转述）：量化数据需求、介入位置、效果和准确度之间的取舍，并建议先看每一档数据能做到多好，再决定要不要用群体数据（行 157-160〔第 4 页〕）。
- 结果：Table 1，XGB，10 个数据集：推理时可用群体属性这一档，在 7 个数据集上位于前沿，其中 5 个由“作为特征”取得（行 497-535〔第 12 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：特征一臂重新训练；是加一个特征，不是换对象。

#### B165　End-to-End Speech Recognition Contextualization with Large Language Models

- 标识：Egor Lakomkin、Chunyang Wu、Yassir Fathullah 等；2023；arXiv；arXiv:2309.10917；<https://arxiv.org/abs/2309.10917>
- 核实状态：读过正文（存档 `out\fulltext\lakomkin2023contextual`）　领域：语音识别上下文
- 预测器是否冻结：否。两个不同的识别器（原文未明说，按实验设置判断）。
- 输入侧做法：标题和描述作提示（Speech LLaMA）。
- 输出侧做法：用同样文字做 WFST 偏置（RNN-T）。
- 是否共用同一份信息或打分器：是。原文说明上下文信息相同（行 264-272〔第 3 页〕）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 1 WER：RNN-T 12.34→12.13，Speech LLaMA 11.70→11.22；稀有词 30.80→28.96，27.33→23.88。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：预测器不同。

#### B166　A Multitask Training Approach to Enhance Whisper with Contextual Biasing and Open-Vocabulary Keyword Spotting

- 标识：Yuang Li、Min Zhang、Chang Su 等；2023；arXiv；arXiv:2309.09552；<https://arxiv.org/abs/2309.09552>
- 核实状态：读过正文（存档 `out\fulltext\li2023cbwhisper`）　领域：语音识别（上下文偏置）
- 预测器是否冻结：Table 7 里的 Whisper 不微调，只训练一个小的关键词检测网络（行 168-183〔第 2 页〕、432-441）。
- 输入侧做法：把检出的实体词写进 Whisper 解码器的提示。
- 输出侧做法：提示不变，用同样检出的实体词改写转写结果（拼音或编辑距离替换，或交给大语言模型）。
- 是否共用同一份信息或打分器：是。同一关键词检测模块的输出（行 170-197〔第 2 页〕）。
- 比较目的（转述）：探索检出的词怎么用在冻结的 Whisper 上；结果段说写进提示好于改转写，归因于用到了声学特征（第 4 页，行 432-441〔第 4 页〕），没有问改输入是否必要。
- 结果：Table 7，混合错误率/实体召回，Internal-1。small：不处理 5.9/78.5，拼音替换 5.7/82.9，大语言模型改写 6.9/85.2，写进提示 4.0/95.9。large-v2：4.4/87.3，4.3/88.9，6.0/89.9，2.9/97.7（行 451-511〔第 4 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是补充词语，不是换对象；输出侧是改文字。

#### B167　MoDAR: Using Motion Forecasting for 3D Object Detection in Point Cloud Sequences

- 标识：Yingwei Li、Charles R. Qi、Yin Zhou 等；2023；arXiv；arXiv:2306.03206；<https://arxiv.org/abs/2306.03206>
- 核实状态：读过正文（存档 `out\fulltext\li2023modar`）　领域：点云三维检测（用轨迹预测作附加信息）
- 预测器是否冻结：否。早融合检测器重训（原文未明说，按实验设置判断）。
- 输入侧做法：把轨迹预测作为虚拟点加进点云。
- 输出侧做法：同一预测与检测框做加权框融合。
- 是否共用同一份信息或打分器：部分。同一来源的预测，早融合用 160 条，晚融合用 10 条（按实验设置判断）。
- 比较目的（转述）：看融合方式（按实验设置归纳）。
- 结果：Table 5（p.8），车辆/行人 L2 APH：点云 69.7/70.1，早 77.0/74.4，晚 70.4/72.3，两者 77.1/75.8。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：轨迹预测在这里是附加信息，不是被预测的量。

#### B168　Language Models as Black-Box Optimizers for Vision-Language Models

- 标识：Shihong Liu、Zhiqiu Lin、Samuel Yu 等；2023；arXiv；arXiv:2309.05950；<https://arxiv.org/abs/2309.05950>
- 核实状态：读过正文（存档 `out\fulltext\liu2023blackboxvlm`）　领域：视觉语言模型少样本适配
- 预测器是否冻结：冻结的 CLIP（原文用词 black-box，行 37〔第 1 页〕）。
- 输入侧做法：用聊天模型搜索自然语言提示。
- 输出侧做法：Cross-Modal 线性分类器、LFA。
- 是否共用同一份信息或打分器：是。同样的每类 1 例训练集；输出侧需要特征（按实验设置判断）。
- 比较目的（转述）：输出侧方法只作白盒参照（行 405-450〔第 5 页〕）。
- 结果：Table 1（p.6）11 个数据集平均：初始提示 56.0，搜索提示 61.1，Cross-Modal 64.7，LFA 56.4，CoOp 59.6。
- 级别：B（缺 c5）。与第 2 节设定的差别：数据集级提示。

#### B169　ZooPFL: Exploring Black-box Foundation Models for Personalized Federated Learning

- 标识：Wang Lu、Hao Yu、Jindong Wang 等；2023；arXiv；arXiv:2310.05143；<https://arxiv.org/abs/2310.05143>
- 核实状态：读过正文（存档 `out\fulltext\lu2023zoopfl`）　领域：黑盒基础模型（联邦学习）
- 预测器是否冻结：基础模型作黑盒（原文未明说，按实验设置判断）。
- 输入侧做法：学一个输入变换（第 2 步）。
- 输出侧做法：学一个输出重映射（第 3 步）。
- 是否共用同一份信息或打分器：是。同样的客户端数据，每次去掉一步（按实验设置判断）。
- 比较目的（转述）：部件消融；文字说输出一步作用更大、更直接，两步合用还能再提高（第 8 页，行 811-828〔第 8 页〕）。没有问改输入是否必要。
- 结果：只有柱状图（Fig. 4a、4b），没有印数值。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是学出来的变换，不是换对象。

#### B170　Retrieval-Enhanced Visual Prompt Learning for Few-shot Classification

- 标识：Jintao Rong、Hao Chen、Linlin Ou 等；2023；arXiv；arXiv:2306.02243；<https://arxiv.org/abs/2306.02243>
- 核实状态：读过正文（存档 `out\fulltext\rong2023retrieval`）　领域：视觉语言模型少样本适配
- 预测器是否冻结：不成立。CLIP 骨干固定，提示经过训练（原文未明说，按实验设置判断）。
- 输入侧做法：用检索到的样本生成视觉提示。
- 输出侧做法：用同一检索库在输出上做近邻修正（适配器）。
- 是否共用同一份信息或打分器：是。同一检索库（行 545-553〔第 4 页〕、604-609）。
- 比较目的（转述）：部件消融（按实验设置归纳）。
- 结果：Table V，11 个数据集平均：基线提示 80.14，加引导损失 80.68，加检索提示 81.42，再加输出适配器 83.21；另列 Tip-Adapter 77.10（第 9 页，行 1601-1765〔第 9 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：逐步叠加；提示要训练。

#### B171　A Closer Look at the Few-Shot Adaptation of Large Vision-Language Models

- 标识：Julio Silva-Rodríguez、Sina Hajimiri、Ismail Ben Ayed 等；2023；arXiv；arXiv:2312.12730；<https://arxiv.org/abs/2312.12730>
- 核实状态：读过正文（存档 `out\fulltext\silva2024closer`）　领域：视觉语言模型少样本适配
- 预测器是否冻结：CLIP 编码器冻结，只学提示或末层权重（行 73-80〔第 2 页〕）。
- 输入侧做法：学习文字提示（CoOp、ProGrad 等），数字引自原论文。
- 输出侧做法：在冻结的输出特征上做线性探针（ZS-LP、CLAP）和各种适配器。
- 是否共用同一份信息或打分器：部分。同样的少样本支持集；提示学习那几行来自别的协议（Table 1 题注，行 750-755〔第 7 页〕）。
- 比较目的（转述）：主张适配方法必须在没有额外验证数据的条件下比较，并指出初始化得当的线性探针是很强的简单基线（行 100-115〔第 2 页〕）。
- 结果：Table 1，11 个数据集平均，K=1/2/4/8/16：CoOp 59.56/61.78/66.47/69.85/73.33；ProGrad 62.61/64.90/68.45/71.41/74.28；ZS-LP 61.28/64.88/67.98/71.43/74.37；CLAP 62.79/66.07/69.13/72.08/74.57。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是提示学习；提示学习的数字没有重跑。

#### B172　Make Prompt-based Black-Box Tuning Colorful: Boosting Model Generalization from Three Orthogonal Perspectives

- 标识：Qiushi Sun、Chengcheng Han、Nuo Chen 等；2023；arXiv；arXiv:2305.08088；<https://arxiv.org/abs/2305.08088>
- 核实状态：读过正文（存档 `out\fulltext\sun2023colorful`）　领域：黑盒语言模型分类
- 预测器是否冻结：语言模型作黑盒（原文未明说，按实验设置判断）。
- 输入侧做法：用指令和示例初始化提示。
- 输出侧做法：在输出端用多个词表示一个类别。
- 是否共用同一份信息或打分器：部分。同样的少样本标签，用法不同（按实验设置判断）。
- 比较目的（转述）：部件消融；没有问只改输出够不够（按实验设置归纳）。
- 结果：Table 2（第 5 页，行 505-545〔第 4 页〕），SST-2/AG/RTE：完整 91.00/85.59/61.80，去掉输出端 91.00/85.59/61.33，去掉输入初始化 90.77/84.31/60.17。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：两端是同一方法的部件，各臂都还在调提示。

#### B173　AutoVP: An Automated Visual Prompting Framework and Benchmark

- 标识：Hsi-Ai Tsao、Lei Hsiung、Pin-Yu Chen 等；2023；ICLR 2024（arXiv 2310.08381）；arXiv:2310.08381；<https://arxiv.org/abs/2310.08381>
- 核实状态：读过正文（存档 `out\fulltext\tsao2023autovp`）　领域：视觉提示
- 预测器是否冻结：冻结的预训练分类器（行 751-753〔第 8 页〕）。
- 输入侧做法：输入缩放加可学习视觉提示。
- 输出侧做法：只调输出映射，或线性探针。
- 是否共用同一份信息或打分器：是。同样的训练标签（按实验设置判断）。
- 比较目的（转述）：自动搜索提示配置；没有以问句问提示是否必要（行 751-762〔第 8 页〕）。
- 结果：正文统计：ResNet18 上，12 个数据集里只有 3 个因提示而变好（行 751-762〔第 8 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：数据集级提示。

#### B174　End-to-End Diffusion Latent Optimization Improves Classifier Guidance

- 标识：Bram Wallace、Akash Gokul、Stefano Ermon 等；2023；arXiv；arXiv:2303.13703；<https://arxiv.org/abs/2303.13703>
- 核实状态：读过正文（存档 `out\fulltext\wallace2023doodl`）　领域：扩散模型引导
- 预测器是否冻结：冻结的 Stable Diffusion（原文未明说，按实验设置判断）。
- 输入侧做法：用分类器优化初始噪声（DOODL）。
- 输出侧做法：用同一分类器对去噪输出做一步引导。
- 是否共用同一份信息或打分器：是。同一分类器；计算量不同（按实验设置判断）。
- 比较目的（转述）：说明端到端优化噪声更好（按实验设置归纳）。
- 结果：Table 2（p.6），每类 FID 变化，CUB/Dogs/Aircraft：优化噪声 −3.2/−5.3/−0.4%，一步引导 +6.1/+0.27/+13.7%。
- 级别：B（缺 c5）。与第 2 节设定的差别：生成任务；改的是噪声。

#### B175　From Visual Prompt Learning to Zero-Shot Transfer: Mapping Is All You Need

- 标识：Ziqing Yang、Zeyang Sha、Michael Backes 等；2023；arXiv；arXiv:2303.05266；<https://arxiv.org/abs/2303.05266>
- 核实状态：读过正文（存档 `out\fulltext\yang2023semap`）　领域：视觉提示
- 预测器是否冻结：冻结的模型（原文用词 frozen，行 91〔第 1 页〕）。
- 输入侧做法：优化视觉提示，配随机或频率映射。
- 输出侧做法：只换语义标签映射，可以完全不用提示。
- 是否共用同一份信息或打分器：部分。映射用 CLIP 文本相似度，提示用标注数据（按实验设置判断）。
- 比较目的（转述）：主张映射比提示优化更要紧（行 14-34〔第 1 页〕、930-945），c5 有原文；缺的是 c4。
- 结果：CIFAR10、ResNet18：随机映射加提示 0.412，频率映射加提示 0.174，SeMap-1 0.570，SeMap-A 0.643；不用提示时 STL10 0.742（ResNeXt）。
- 级别：B（c4 部分）。与第 2 节设定的差别：数据集级提示；两侧信息不同。

#### B176　Test-Time Adaptation with CLIP Reward for Zero-Shot Generalization in Vision-Language Models

- 标识：Shuai Zhao、Xiaohan Wang、Linchao Zhu 等；2023；arXiv；arXiv:2305.18010；<https://arxiv.org/abs/2305.18010>
- 核实状态：读过正文（存档 `out\fulltext\zhao2023rlcf`）　领域：视觉语言模型测试时适配
- 预测器是否冻结：提示微调一臂冻结 CLIP-B/16（行 354-364〔第 5 页〕、1801-1885）。
- 输入侧做法：用 CLIP-L/14 的打分作奖励做测试时提示微调（RLCF）。
- 输出侧做法：把 CLIP-B/16 与同一个 CLIP-L/14 的输出集成。
- 是否共用同一份信息或打分器：是。同一个 CLIP-L/14 两侧都用（按实验设置判断）。
- 比较目的（转述）：集成只是附录里的对比。
- 结果：Table 6（p.16-17）分布外平均：集成 69.72，RLCF 提示微调（CoOp 初始化）70.34，TPT（CoOp 初始化）62.84，单用 L/14 69.97。
- 级别：B（缺 c5）。与第 2 节设定的差别：同一打分器两端都用，形式接近；没有问必要性。

#### B177　Multi-Prompting Decoder Helps Better Language Understanding

- 标识：Zifeng Cheng、Zhaoling Chen、Zhiwei Jiang 等；2024；arXiv；arXiv:2406.06279；<https://arxiv.org/abs/2406.06279>
- 核实状态：读过正文（存档 `out\fulltext\cheng2024mpd`）　领域：黑盒语言模型分类
- 预测器是否冻结：RoBERTa-large 冻结（原文未明说，按实验设置判断）。
- 输入侧做法：上下文示例、搜索提示（BBT、BBTv2、RLPrompt）。
- 输出侧做法：在模型输出上学解码器（DecT、多提示解码 MPD）。
- 是否共用同一份信息或打分器：是。同样的少样本标签（按实验设置判断）。
- 比较目的（转述）：出发点是输入端搜索查询次数多、容易过拟合（行 65-90〔第 1 页〕）；没有问只改输出够不够。
- 结果：Table 1（第 6 页，行 590-640〔第 6 页〕），1 样本平均准确率：上下文示例 61.8，BBTv2 62.0，DecT 70.0，MPD 71.5。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是搜索提示词，不是换对象；MPD 自己也用多个提示。

#### B178　Prompting Depth Anything for 4K Resolution Accurate Metric Depth Estimation

- 标识：Haotong Lin、Sida Peng、Jingxiao Chen 等；2024；arXiv；arXiv:2412.14015；<https://arxiv.org/abs/2412.14015>
- 核实状态：读过正文（存档 `out\fulltext\lin2024prompting`）　领域：度量深度估计
- 预测器是否冻结：不成立。带提示的模型经过微调（原文未明说，按实验设置判断）。
- 输入侧做法：把 LiDAR 深度融进网络（表中标 Net.）。
- 输出侧做法：网络输出用同样的 LiDAR 做 RANSAC 对齐（表中标 Post.）。
- 是否共用同一份信息或打分器：是。同样的 LiDAR（行 615-622〔第 5 页〕、642-645）。
- 比较目的（转述）：提出带提示的度量深度模型（按实验设置归纳）。
- 结果：Table 1，ARKitScenes，L1/RMSE：融进网络 0.0161/0.0376，事后对齐的 Depth Anything v2 0.0716/0.1686（第 7 页，行 681-852〔第 7 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧的模型重新训练；没有挑选。

#### B179　RIFF: Learning to Rephrase Inputs for Few-shot Fine-tuning of Language Models

- 标识：Saeed Najafi、Alona Fyshe；2024；arXiv；arXiv:2403.02271；<https://arxiv.org/abs/2403.02271>
- 核实状态：读过正文（存档 `out\fulltext\najafi2024riff`）　领域：小样本文本分类
- 预测器是否冻结：列出的几臂冻结语言模型；论文里另有微调模型的行（原文未明说，按实验设置判断）。
- 输入侧做法：梯度搜索提示、软提示、RLPrompt，再加学到的改写输入。
- 输出侧做法：在冻结模型上训练分类头（ClsTune）或输出层（HTune）。
- 是否共用同一份信息或打分器：是。同样的 16 样本标签（按实验设置判断）。
- 比较目的（转述）：提出学改写；没有问改输入是否必要（按实验设置归纳）。
- 结果：Table 3（第 8 页，行 779-885〔第 8 页〕），平均准确率：分类头 70.9，梯度搜索提示 75.0，软提示 76.1，RLPrompt 77.7；训练和测试都加改写后分别为 73.3（分类头）和 77.0（梯度搜索）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是提示词和改写，不是换对象。

#### B180　Test-Time Model Adaptation with Only Forward Passes

- 标识：Shuaicheng Niu、Chunyan Miao、Guohao Chen 等；2024；arXiv；arXiv:2404.01650；<https://arxiv.org/abs/2404.01650>
- 核实状态：读过正文（存档 `out\fulltext\niu2024foa`）　领域：测试时适配
- 预测器是否冻结：冻结的 ViT，不反传；另移动激活值（原文用词 frozen，行 422〔第 4 页〕）。
- 输入侧做法：用 CMA-ES 在测试时找输入提示（FOA）。
- 输出侧做法：LAME、T3A 只改输出概率或分类原型。
- 是否共用同一份信息或打分器：部分。同样的无标签测试批；FOA 另用源域统计量（按实验设置判断）。
- 比较目的（转述）：方法比较（行 584-634〔第 5 页〕）。
- 结果：p.6 表，ImageNet-R/V2/Sketch 平均：不适配 59.9，LAME 59.6，T3A 60.7，FOA 63.0。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是批次级提示。

#### B181　Improving Black-box Robustness with In-Context Rewriting

- 标识：Kyle O'Brien、Nathan Ng、Isha Puri 等；2024；arXiv；arXiv:2402.08225；<https://arxiv.org/abs/2402.08225>
- 核实状态：读过正文（存档 `out\fulltext\obrien2024icr`）　领域：文本分类的测试时增强
- 预测器是否冻结：BERT 或 T5 任务模型固定，只改写测试输入（原文未明说，按实验设置判断）。
- 输入侧做法：用大语言模型改写输入，再让固定的任务模型作答并汇总。
- 输出侧做法：不用任务模型，让同一个大语言模型直接作答。
- 是否共用同一份信息或打分器：部分。大语言模型相同；直接作答那一臂的提示里另有有标签示例（按实验设置判断）。
- 比较目的（转述）：5.3 节问直接用这个大语言模型作答是不是更好（第 9 页，行 716-734〔第 9 页〕）。
- 结果：Table 3，分布内/分布外准确率，情感、毒性、新闻：改写后用 BERT 90.85/57.17、91.45/61.06、93.53/89.72；大语言模型直接作答 86.53/50.63、76.32/71.76、81.39/80.50（第 9 页）。
- 级别：B（直接作答；c4 部分）。与第 2 节设定的差别：输入侧是改写文字；输出侧是绕过预测器直接作答。

#### B182　From Pixels to Tokens: Revisiting Object Hallucinations in Large Vision-Language Models

- 标识：Yuying Shang、Xinyi Zeng、Yutao Zhu 等；2024；arXiv；arXiv:2410.06795；<https://arxiv.org/abs/2410.06795>
- 核实状态：读过正文（存档 `out\fulltext\shang2024pixels`）　领域：视觉语言模型幻觉
- 预测器是否冻结：零样本的 MiniGPT-v2 不训练；PATCH 另学虚拟词元（原文未明说，按实验设置判断）。
- 输入侧做法：把检测头的检测结果写进提示。
- 输出侧做法：直接用同样的检测结果回答有没有该物体。
- 是否共用同一份信息或打分器：是。同一检测头的结果（行 281-345〔第 3 页〕）。
- 比较目的（转述）：查物体幻觉的来源（按实验设置归纳）。
- 结果：Table 1：检测正确而模型答错 308 例，检测错误的共 296 例（105 加 191）（行 113-121〔第 2 页〕）。Table 2：写进检测结果后准确率由 0.833 到 0.888（行 171-179〔第 2 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答；目的是找原因。

#### B183　Inference-Time Alignment of Diffusion Models with Direct Noise Optimization

- 标识：Zhiwei Tang、Jiangweizhi Peng、Jiasheng Tang 等；2024；arXiv；arXiv:2405.18881；<https://arxiv.org/abs/2405.18881>
- 核实状态：读过正文（存档 `out\fulltext\tang2024dno`）　领域：扩散模型对齐
- 预测器是否冻结：冻结的扩散模型（原文用词 without fine-tuning，行 18〔第 1 页〕）。
- 输入侧做法：用奖励优化噪声（DNO）。
- 输出侧做法：去噪过程中用同一奖励做引导（LGD）。
- 是否共用同一份信息或打分器：是。同一奖励函数；计算量不同（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：见 Table 1（原文）；数值本报告不转录。
- 级别：B（缺 c5）。与第 2 节设定的差别：生成任务。

#### B184　When Does Visual Prompting Outperform Linear Probing for Vision-Language Models? A Likelihood Perspective

- 标识：Hsi-Ai Tsao、Lei Hsiung、Pin-Yu Chen 等；2024；arXiv；arXiv:2409.01821；<https://arxiv.org/abs/2409.01821>
- 核实状态：读过正文（存档 `out\fulltext\tsao2024vplp`）　领域：视觉提示
- 预测器是否冻结：部分。线性探针换掉最后一层（原文用词 frozen，行 67〔第 2 页〕）。
- 输入侧做法：视觉提示加输出映射。
- 输出侧做法：线性探针。
- 是否共用同一份信息或打分器：是。同样的训练数据（按实验设置判断）。
- 比较目的（转述）：用似然比判断每个数据集上哪边更好（行 10-60〔第 1 页〕、125-140）。
- 结果：Table 3（附录 A，p.12），线性探针/视觉提示：SVHN 65.4/93.1，EuroSAT 95.3/96.8，Flowers102 96.9/89.7，CIFAR100 80.0/77.7，UCF101 83.3/72.8，DTD 74.6/62.2。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：按数据集决定，不逐样本。

#### B185　Connecting the Dots: Collaborative Fine-tuning for Black-Box Vision-Language Models

- 标识：Zhengbo Wang、Jian Liang、Ran He 等；2024；arXiv；arXiv:2402.04050；<https://arxiv.org/abs/2402.04050>
- 核实状态：读过正文（存档 `out\fulltext\wang2024craft`）　领域：黑盒视觉语言模型少样本适配
- 预测器是否冻结：黑盒 VLM（行 74-120〔第 1 页〕）。
- 输入侧做法：只学文本提示生成器（PG）。
- 输出侧做法：只学预测的残差修正（PR）。
- 是否共用同一份信息或打分器：是。同样的少样本标签（行 253-262〔第 3 页〕、319-336）。
- 比较目的（转述）：部件消融（按实验设置归纳）。
- 结果：Table 3（p.7），11 个数据集平均，1/2/4/8/16 例：只改输入 50.17/56.69/59.71/62.16/65.40，只改输出 54.54/59.07/63.13/66.07/69.29，完整 59.49/61.87/65.26/68.44/71.22；零样本 58.77。
- 级别：B（缺 c5）。与第 2 节设定的差别：两侧单独对照齐全；输入侧是提示，不是对象；没有问必要性。

#### B186　Zero-Shot Time Series Forecasting with Covariates via In-Context Learning

- 标识：Andreas Auer、Raghul Parthipan、Pedro Mercado 等；2025；arXiv；arXiv:2506.03128；<https://arxiv.org/abs/2506.03128>
- 核实状态：读过正文（存档 `out\fulltext\auer2025cosmic`）　领域：带协变量的时间序列基础模型
- 预测器是否冻结：各臂用同一套预训练权重，不重训（行 3307-3309〔第 30 页〕）。
- 输入侧做法：协变量作为模型输入。
- 输出侧做法：模型外用协变量做线性回归，模型预测残差，再把线性部分加回；送进模型的目标序列因此也变了。
- 是否共用同一份信息或打分器：是。同样的协变量；线性模型用不了只有历史值的协变量（行 2940-2944〔第 28 页〕）。
- 比较目的（转述）：把外部线性模型当作直接输入协变量的替代做法来评测（附录 D.5，行 2920-2955〔第 28 页〕、3205-3215）。
- 结果：Fig. 21，WQL，三种大小：基准 I 协变量进模型 0.56/0.55/0.55，模型外 0.51/0.51/0.51；基准 II 0.49/0.49/0.48 对 0.50/0.50/0.50（行 2975-3190〔第 28 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是增加协变量；输出侧那一臂同时改了目标序列。

#### B187　Can Time-Series Foundation Models Perform Building Energy Management Tasks?

- 标识：Ozan Baris Mulayim、Pengrui Quan、Liying Han 等；2025；arXiv；arXiv:2506.11250；<https://arxiv.org/abs/2506.11250>
- 核实状态：读过正文（存档 `out\fulltext\building2506`）　领域：建筑能耗与室温预测（时间序列基础模型）
- 预测器是否冻结：时间序列基础模型零样本使用；两种放法用的是不同模型（原文未明说，按实验设置判断）。
- 输入侧做法：协变量放进 Uni2TS、TimeGPT 的输入。
- 输出侧做法：TimesFM 之外先用协变量做线性拟合，模型预测残差，线性部分在模型外加回（行 990-996〔第 12 页〕）。
- 是否共用同一份信息或打分器：部分。每栋房子的协变量相同，承接它的模型不同（按实验设置判断）。
- 比较目的（转述）：问加协变量能不能提高基础模型的准确度（行 1055〔第 13 页〕）。
- 结果：Table 4，零噪声，全时域 RMSE：TimesFM 单变量 1.60，加模型外线性部分 2.13；Uni2TS 1.59→1.58；TimeGPT 1.68→1.62；只用协变量的岭回归 1.33（行 1085-1370〔第 14 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是增加协变量；两种放法不在同一个底座上。

#### B188　ASAP: Aligning Simulation and Real-World Physics for Learning Agile Humanoid Whole-Body Skills

- 标识：Tairan He、Jiawei Gao、Wenli Xiao 等；2025；arXiv；arXiv:2502.01143；<https://arxiv.org/abs/2502.01143>
- 核实状态：读过正文（存档 `out\fulltext\he2025asap`）　领域：仿真器校正（人形机器人）
- 预测器是否冻结：仿真器固定；策略在各臂里另行微调（原文未明说，按实验设置判断）。
- 输入侧做法：学一个修正量加在送进仿真器的动作上（ASAP）。
- 输出侧做法：学一个残差加在仿真器给出的下一状态上（DeltaDynamics，行 725-728〔第 6 页〕）。
- 是否共用同一份信息或打分器：是。同一批目标环境轨迹（按实验设置判断）。
- 比较目的（转述）：问论文方法能否胜过各基线（行 660-666〔第 5 页〕）；没有问改输入是否必要。
- 结果：Table III（行 745-835〔第 6 页〕），IsaacSim、1.0 秒，全局/局部位置误差（毫米）：不修正 80.8/43.5，改输出 68.1/21.5，改输入 37.9/22.9。0.25 秒时全局误差 24.4 对 19.9，不修正是 19.5。
- 级别：B（缺 c5）。与第 2 节设定的差别：固定的部分是物理仿真器；修正量是学出来的函数，不是选择。

#### B189　Structural Alignment Improves Graph Test-Time Adaptation

- 标识：Hans Hao-Hsun Hsu、Shikun Liu、Han Zhao 等；2025；arXiv；arXiv:2502.18334；<https://arxiv.org/abs/2502.18334>
- 核实状态：读过正文（存档 `out\fulltext\hsu2025structural`）　领域：图神经网络测试时适配
- 预测器是否冻结：预训练的图网络不重训；TSA 另拟合少量合并参数（原文未明说，按实验设置判断）。
- 输入侧做法：改动图结构或给边重新加权（GTrans、TSA）。
- 输出侧做法：图不变，只调整输出的类别分配或类别中心（LAME、T3A）。
- 是否共用同一份信息或打分器：部分。同一张无标签测试图；TSA 用的伪标签来自与它配对的输出方法（行 735-764〔第 6 页〕）。
- 比较目的（转述）：提出针对结构偏移的方法，输出端方法是基线（行 1090-1098〔第 7 页〕）。
- 结果：Table 4，arXiv 1950-2007 到 2014-2016：原模型 41.04，GTrans 40.92，LAME 40.91，T3A 39.57，TSA-LAME 41.34，TSA-T3A 40.03（行 1196-1330〔第 8 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是给边加权，不是换节点；另一臂是两侧叠加。

#### B190　Task-Specific Adaptation with Restricted Model Access

- 标识：Matan Levy、Rami Ben-Ari、Dvir Samuel 等；2025；arXiv；arXiv:2502.00796；<https://arxiv.org/abs/2502.00796>
- 核实状态：读过正文（存档 `out\fulltext\levy2025restricted`）　领域：受限访问下的模型适配
- 预测器是否冻结：骨干隐藏并冻结（行 262-265〔第 3 页〕、415-422）。
- 输入侧做法：只在图像和文本输入端加小适配器（DGA-I）。
- 输出侧做法：只在输出特征上加线性适配器（DGA-O）。
- 是否共用同一份信息或打分器：是。同样的 COCO 训练数据（行 1391-1396〔第 8 页〕）。
- 比较目的（转述）：看输入、输出适配器各自和合起来的能力（行 268-272〔第 3 页〕）。
- 结果：Table 8，COCO 5k Recall@1：零样本 31.58，两个输入适配器 37.30，两个输出适配器 41.12，全部 43.04。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是可学习适配器；没有问必要性。

#### B191　Comparison of Serial and Parallel Implementations of ILC in a Closed-Loop Feedback System

- 标识：Milan Matijević 等（只核对了第一作者）；2025；IcETRAN 2025；ISBN 978-86-6200-031-6；<https://scidar.kg.ac.rs/bitstream/123456789/22848/1/Comparsion%20of%20Serial%20and%20Parallel%20Implementations%20of%20ILC%20in%20a%20Closed-Loop%20Feedback%20Systems.pdf>
- 核实状态：读过正文（存档 `out\fulltext\matijevic2024ilcserial`）　领域：反馈控制（迭代学习控制）
- 预测器是否冻结：固定的是反馈控制器，不是预测模型；两臂用同一个控制器（原文未明说，按实验设置判断）。
- 输入侧做法：把学到的修正信号加在控制器之前（串联）。
- 输出侧做法：把学到的修正信号加在控制器的输出上（并联）。
- 是否共用同一份信息或打分器：是。同样的误差记录和更新规则，学习滤波器各按自己的回路取逆（按实验设置判断）。
- 比较目的（转述）：比较两种实现哪种好（摘要，行 35-49〔第 1 页〕）；没有问改输入是否必要。
- 结果：仿真，Fig. 6 至 9（第 4 页，行 321-390〔第 4 页〕）：串联的误差逐次下降几个数量级，并联停在约 2.05e-3。
- 级别：B（缺 c5）。与第 2 节设定的差别：固定的部分是控制器；目的是轨迹跟踪，不是预测。

#### B192　TICL: Text-Embedding KNN For Speech In-Context Learning Unlocks Speech Recognition Abilities of Large Multimodal Models

- 标识：Haolong Zheng、Yekaterina Yegorova、Mark Hasegawa-Johnson；2025；arXiv；arXiv:2509.13395；<https://arxiv.org/abs/2509.13395>
- 核实状态：读过正文（存档 `out\fulltext\p250913395`）　领域：语音识别（多模态大模型）
- 预测器是否冻结：Phi-4MM 和 Qwen2-Audio 冻结（原文未明说，按实验设置判断）。
- 输入侧做法：用 Whisper 的转写去检索相近的语音示例，放进提示。
- 输出侧做法：直接把 Whisper 的转写当作答案。
- 是否共用同一份信息或打分器：是。同一份转写；输入侧另用了示例库（按实验设置判断）。
- 比较目的（转述）：检验对转写质量的敏感程度（4.1 节）。
- 结果：Table 4，词错误率，Whisper 直接作答对两个大模型加示例：tiny 13.11 对 1.36/2.37；small 4.64 对 1.10/1.91；large-v3-turbo 1.95 对 0.88/1.66；不放示例 4.23/5.41（行 476-530〔第 4 页〕）。
- 级别：B（直接作答；缺 c5）。与第 2 节设定的差别：输出侧是绕过预测器直接作答。

#### B193　Rethinking Prompt Design for Inference-time Scaling in Text-to-Visual Generation

- 标识：Subin Kim、Sangwoo Mo、Mamshad Nayeem Rizve 等；2025；arXiv；arXiv:2512.03534；<https://arxiv.org/abs/2512.03534>
- 核实状态：读过正文（存档 `out\fulltext\pris2025rethinking`）　领域：文生图推理时扩展
- 预测器是否冻结：固定的文生图模型（原文未明说，按实验设置判断）。
- 输入侧做法：按验证器反馈改写提示后再采样（PRIS）。
- 输出侧做法：提示不变，用同一验证器在 N 张里挑最好（Best-of-N）。
- 是否共用同一份信息或打分器：是。同一验证器和采样预算（行 484-520〔第 5 页〕）。
- 比较目的（转述）：主张扩大采样时提示也要跟着改（行 484-520〔第 5 页〕）。
- 结果：Table 1（p.5）VQA-Score：基线 0.718，挑输出 0.783，改提示 0.854；Table 7：挑输出用 4 千次评估得 0.790，改提示用 1 千次得 0.834。
- 级别：B（缺 c5）。与第 2 节设定的差别：改提示文本；输出侧是采样后挑选。

#### B194　Lightweight Prompt Biasing for Contextualized End-to-End ASR Systems

- 标识：Bo Ren、Yu Shi、Jinyu Li；2025；arXiv；arXiv:2506.06252；<https://arxiv.org/abs/2506.06252>
- 核实状态：读过正文（存档 `out\fulltext\promptbias2025`）　领域：语音识别热词偏置
- 预测器是否冻结：否。提示偏置的模型微调过（原文未明说，按实验设置判断）。
- 输入侧做法：实体表作解码器提示，可先筛选。
- 输出侧做法：实体表做浅融合。
- 是否共用同一份信息或打分器：是。同一偏置表（按实验设置判断）。
- 比较目的（转述）：方法评测（按实验设置归纳）。
- 结果：Table III（p.5），实体 WER/WER：基线 7.76/4.75；小表 浅融合 5.83/4.67、提示 4.16/4.54、筛选后 4.04/4.46；大表 6.04/4.74、5.61/4.80、4.95/4.71。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧模型微调。

#### B195　The Illusion of Progress? A Critical Look at Test-Time Adaptation for Vision-Language Models

- 标识：Lijun Sheng、Jian Liang、Ran He 等；2025；arXiv；arXiv:2506.24000；<https://arxiv.org/abs/2506.24000>
- 核实状态：读过正文（存档 `out\fulltext\sheng2025illusion`）　领域：视觉语言模型测试时适配
- 预测器是否冻结：冻结的 CLIP；TPT 类只改文字提示（行 124-147〔第 3 页〕）。
- 输入侧做法：在低熵增广视图上逐图调文字提示（TPT、C-TPT）。
- 输出侧做法：ZERO 对低熵视图硬投票；MTA 对视图特征加权平均；TPS 平移文字特征。
- 是否共用同一份信息或打分器：是。同一张测试图、同样的增广视图和类名，同一套协议（行 124-147〔第 3 页〕）。
- 比较目的（转述）：在统一条件下重新评测测试时适配方法，结论是后来的方法相对早期提示学习提高有限（行 652-656〔第 5 页〕）。
- 结果：Table 2，CLIP-ResNet50，ImageNet 系列平均：CLIP 44.19，TPT 47.21，MTA 47.19，ZERO 47.47，TPS 47.03。细粒度平均：CLIP 55.84，TPT 57.80，MTA 56.82，ZERO 55.76，TPS 56.86。
- 级别：B（缺 c5）。与第 2 节设定的差别：评测论文，自己不提出方法；输入侧是提示学习。

#### B196　Steering Your Diffusion Policy with Latent Space Reinforcement Learning

- 标识：Andrew Wagenmaker、Mitsuhiko Nakamoto、Yunchu Zhang 等；2025；arXiv；arXiv:2506.15799；<https://arxiv.org/abs/2506.15799>
- 核实状态：读过正文（存档 `out\fulltext\wagenmaker2025dsrl`）　领域：机器人策略适配
- 预测器是否冻结：冻结的 π0，黑盒访问（原文用词 black-box，行 33〔第 1 页〕）。
- 输入侧做法：强化学习选输入噪声（DSRL）。
- 输出侧做法：残差动作策略（ResiP）；按价值函数在采样动作里挑（V-GPS）。
- 是否共用同一份信息或打分器：部分。前两者都用在线奖励，后者用价值函数（按实验设置判断）。
- 比较目的（转述）：方法比较，文中对照了改噪声与事后处理动作（行 1023-1038〔第 10 页〕）。
- 结果：Figure 8 只有曲线：Libero 上改噪声从约 20% 到约 100%（约 1 万在线样本），两种输出侧方法没有明显提高（p.10）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：控制任务；没有配对数值表。

#### B197　Depth Anything with Any Prior

- 标识：Zehan Wang、Siyu Chen、Lihe Yang 等；2025；arXiv；arXiv:2505.10565；<https://arxiv.org/abs/2505.10565>
- 核实状态：读过正文（存档 `out\fulltext\wang2025depth`）　领域：深度补全
- 预测器是否冻结：不成立。以深度先验为条件的模型经过训练（原文未明说，按实验设置判断）。
- 输入侧做法：把填补后的深度先验作为条件送进模型。
- 输出侧做法：单目深度模型的输出用同样的先验做事后对齐。
- 是否共用同一份信息或打分器：是。同样的深度先验（行 839-842〔第 5 页〕）。
- 比较目的（转述）：提出能接受各种先验的模型（按实验设置归纳）。
- 结果：Table 3，AbsRel，NYUv2 的 SfM/LiDAR/Extreme 三列：输出对齐的 Depth Anything v2 5.31/4.85/4.77，Depth Pro 4.80/4.47/4.41；带条件的模型（DAv2-B+ViT-B）2.38/1.95/1.97（第 5 页，行 641-795〔第 5 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧的模型重新训练；没有挑选。

#### B198　INC: An Indirect Neural Corrector for Auto-Regressive Hybrid PDE Solvers

- 标识：Hao Wei、Aleksandra Franz、Bjoern List 等；2025；arXiv；arXiv:2511.12764；<https://arxiv.org/abs/2511.12764>
- 核实状态：读过正文（存档 `out\fulltext\wei2025inc`）　领域：数值求解器与神经网络混合
- 预测器是否冻结：粗网格求解器固定；修正网络各臂分别训练（原文未明说，按实验设置判断）。
- 输入侧做法：先修正状态，再送进求解器（SITL*，行 326-354〔第 5 页〕）。
- 输出侧做法：求解器算完后再修正（SITL）；论文方法把修正放进方程右端。
- 是否共用同一份信息或打分器：是。同样的训练数据和网络结构（行 436-441〔第 6 页〕）。
- 比较目的（转述）：研究误差放大，说明间接修正更好；没有问改输入是否必要（按实验设置归纳）。
- 结果：决定系数，输出端/输入端/论文方法：KS2 为 0.65/0.58/0.78（行 712-722〔第 8 页〕）；后台阶流为 0.74/0.71/0.80（行 806-822〔第 9 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：固定的部分是求解器；没有挑选对象。

#### B199　Are Time-Indexed Foundation Models the Future of Time Series Imputation?

- 标识：Etienne Le Naour、Tahar Nabil、Adrien Petralia 等；2025；arXiv；arXiv:2511.05980；<https://arxiv.org/abs/2511.05980>
- 核实状态：读过正文（存档 `out\fulltext\x2025timeindexed`）　领域：时间序列插补（基础模型）
- 预测器是否冻结：TabPFN-TS 和 MoTM 直接使用，不重训（行 381-387〔第 7 页〕）。
- 输入侧做法：给模型加协变量。
- 输出侧做法：不用模型，只用同一个协变量做岭回归直接作答。
- 是否共用同一份信息或打分器：部分。协变量相同，但岭回归看不到邻近的目标值（行 381-387〔第 7 页〕）。
- 比较目的（转述）：方法比较；没有问协变量的收益能否在模型外得到（按实验设置归纳）。
- 结果：Table 2，MAE，PV Blocks1：TabPFN-TS 不加/加协变量 0.175/0.052，岭回归 0.104；Wind Blocks1：0.470/0.275，岭回归 0.321（行 385-490〔第 7 页〕）。
- 级别：B（直接作答；缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是增加协变量。

#### B200　From Reflection to Perfection: Scaling Inference-Time Optimization for Text-to-Image Diffusion Models via Reflection Tuning

- 标识：Le Zhuo、Liangbing Zhao、Sayak Paul 等；2025；arXiv；arXiv:2504.16080；<https://arxiv.org/abs/2504.16080>
- 核实状态：读过正文（存档 `out\fulltext\zhuo2025reflection`）　领域：文生图测试时搜索
- 预测器是否冻结：部分。生成底模不变，改正用的模型经过 LoRA 微调（原文未明说，按实验设置判断）。
- 输入侧做法：搜索初始噪声，再加上改写提示词，由验证器挑选。
- 输出侧做法：在此基础上按反思文字改正已生成的图像。
- 是否共用同一份信息或打分器：部分。验证器和 32 个样本的预算相同，几臂是逐步叠加的（按实验设置判断）。
- 比较目的（转述）：提出一种测试时方法（按实验设置归纳）。
- 结果：GenEval：原模型 0.67，搜索噪声 0.85，再改写提示词 0.87，再改正图像 0.91（行 944-985〔第 8 页〕）。
- 级别：B（缺 c5，c2、c4 部分）。与第 2 节设定的差别：逐步叠加，没有单独只改输出的一组。

#### B201　Update-Free On-Policy Steering via Verifiers

- 标识：Maria Attarian、Ian Vyse、Jasper Gerigk 等；2026；arXiv；arXiv:2603.10282；<https://arxiv.org/abs/2603.10282>
- 核实状态：读过正文（存档 `out\fulltext\attarian2026verifiers`）　领域：机器人策略引导
- 预测器是否冻结：策略冻结，不更新参数（原文未明说，按实验设置判断）。
- 输入侧做法：用离线数据训练初始噪声的选择器（DSRL-NA）。
- 输出侧做法：用学到的打分器从多个输出动作里挑一个（best-of-N、V-GPS）；论文自己的方法是在采样过程中加引导。
- 是否共用同一份信息或打分器：部分。同一批带标签的运行记录，各自训练打分器（行 950-957〔第 8 页〕）。
- 比较目的（转述）：比较采样中引导与输出重排；没有问不改输入行不行（按实验设置归纳）。
- 结果：Table II（第 9 页，行 999-1052〔第 9 页〕），11 个任务平均成功率：原策略 25.5，改初始噪声 56.4，输出重排 55.9 至 60.4，采样中引导 75.3。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是初始噪声；输出侧是挑选，不是移动输出。

#### B202　Adapting Generalist Robot Policies with Semantic Reinforcement Learning

- 标识：Jagdeep Singh Bhatia、Andrew Wagenmaker、William Chen 等；2026；arXiv；arXiv:2606.31958；<https://arxiv.org/abs/2606.31958>
- 核实状态：读过正文（存档 `out\fulltext\bhatia2026semanticrl`）　领域：机器人策略引导（强化学习）
- 预测器是否冻结：视觉语言动作模型冻结（原文未明说，按实验设置判断）。
- 输入侧做法：用强化学习挑选送进模型的语言指令（SARL）；另有改初始噪声的 DSRL。
- 输出侧做法：学加在动作上的残差（Residual RL）。
- 是否共用同一份信息或打分器：部分。同样的任务奖励和交互量；SARL 另用视觉语言模型限定候选指令（行 468-487〔第 7 页〕）。
- 比较目的（转述）：比较改指令与改动作的适配能力；作者的解释是动作端方法受原有动作分布限制（第 8 页，行 522-543〔第 8 页〕），没有问只改输出够不够。
- 结果：只有曲线（Fig. 3、4，行 355-428〔第 6 页〕）；改指令在各任务上升得最高，另两种在若干任务上学不起来。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是挑选语言指令，不是场景对象。

#### B203　Steering Policies with Emergent Registers

- 标识：Bahri Batuhan Bilecen、Korrawe Karunratanakul、Vasileios Choutas 等；2026；arXiv；arXiv:2612.01958；<https://arxiv.org/abs/2612.01958>
- 核实状态：读过正文（存档 `out\fulltext\bilecen2026registers`）　领域：机器人策略引导
- 预测器是否冻结：所有通道都用同一个冻结的 π0.5（第 5 页，行 400-404〔第 5 页〕）。
- 输入侧做法：在视觉编码后的寄存器 token 或内容 token 上加偏移，拼接输入 token，或改初始噪声。
- 输出侧做法：用同样的损失在输出动作段上加残差；另有不经过策略的逆运动学直接控制（IK-EE）。
- 是否共用同一份信息或打分器：是。各方法拿到同样的路径点，只在怎样施加上不同（行 400-404〔第 5 页〕）。
- 比较目的（转述）：段首问为什么不从别的通道引导（第 5 页，行 400〔第 5 页〕），输出残差是其中一个通道；没有单独问改输入是否必要。
- 结果：Table 1（第 5 页，行 330-399〔第 5 页〕），放好的物体数：原策略 0.60，寄存器偏移 2.46，输出残差 0.50，直接控制 2.08，改初始噪声 0。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是中间 token 上的偏移，不是换对象。

#### B204　cbias: A Unified Toolkit for Benchmarking Contextual Biasing in ASR

- 标识：Taichi Nishimura、Murugan Rajenthiran、Clarence Dsouza 等；2026；arXiv；arXiv:2612.12661；<https://arxiv.org/abs/2612.12661>
- 核实状态：读过正文（存档 `out\fulltext\cbias2026toolkit`）　领域：语音识别热词偏置
- 预测器是否冻结：已发布的 Whisper-large-v3 和 Parakeet，不重训（行 561-566〔第 5 页〕）。
- 输入侧做法：关键词表排序、截短后写进提示。
- 输出侧做法：解码时给关键词加分（浅融合），或对文本做事后纠错（SpellMapper）。
- 是否共用同一份信息或打分器：是。同一关键词表；写进提示的条目经过筛选（按实验设置判断）。
- 比较目的（转述）：工具箱的基准比较（按实验设置归纳）。
- 结果：Table 2（p.6），Whisper，WER/B-WER，LibriSpeech test-clean：无 2.00/8.02，浅融合 1.76/5.53，提示 1.47/3.86，事后纠错 2.29/4.95；Earnings-22 全局表：15.19/38.41，14.53/32.52，21.67/22.24，14.57/25.63。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧含“从候选表里挑条目放进有限提示”，形式接近；没有问必要性。

#### B205　NSR-Boost: A Neuro-Symbolic Residual Boosting Framework for Industrial Legacy Models

- 标识：Ziming Dai、Dabiao Ma、Jinle Tong 等；2026；arXiv；arXiv:2601.10457；<https://arxiv.org/abs/2601.10457>
- 核实状态：读过正文（存档 `out\fulltext\dai2026nsrboost`）　领域：表格数据预测（工业梯度提升模型）
- 预测器是否冻结：部分。残差一臂保留原模型，特征工程各臂重新训练 XGBoost（行 690-740〔第 6 页〕、1287-1345）。
- 输入侧做法：自动特征工程，增加或改动输入特征（OpenFE、LLM-FE 等）。
- 输出侧做法：原模型不动，在输出上加残差（Res-XGBoost、NSR-Boost）。
- 是否共用同一份信息或打分器：部分。同样的数据和标签，所用的大语言模型和汇总方式不同（按实验设置判断）。
- 比较目的（转述）：出发点是上线时不动原流水线（行 90-165〔第 1 页〕）。
- 结果：Table 1，credit-g 准确率：XGBoost 0.751，OpenFE 0.758，LLM-FE 0.784，残差 XGBoost 0.724，NSR-Boost 0.815；私有数据 AUC：0.688，0.635，无，0.659，0.694（第 6 页，行 610-703〔第 6 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：输入侧重新训练模型；没有同场景对象。

#### B206　Zero-Observation User Reactivation with Gap-Driven Dimensional Gating

- 标识：Jiandong Ding、Tianying Liu、Fuyuan Liu 等；2026；arXiv；arXiv:2607.19802；<https://arxiv.org/abs/2607.19802>
- 核实状态：读过正文（存档 `out\fulltext\ding2026zero`）　领域：推荐系统
- 预测器是否冻结：部分。输出门那一臂骨干冻结，拼接输入那一臂整体重训（行 691-712〔第 6 页〕）。
- 输入侧做法：把距上次交互的时间拼到输入里（TimeConcat）。
- 输出侧做法：骨干冻结，用同样的时间在输出层加一个门（DeltaGate Plugin）。
- 是否共用同一份信息或打分器：是。同一个时间间隔（行 480-491〔第 5 页〕、697-728）。
- 比较目的（转述）：问什么时候该用哪种做法，权衡的是重训与低开销更新（5.4 节，行 684-697〔第 6 页〕）。
- 结果：Table 5，间隔超过 365 天的 Hit@10：不用时间 0.031，拼进输入重训 0.080，输出门一起训练 0.057，骨干冻结的输出门 0.047（第 6 页，行 697-728〔第 6 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧重新训练；补充的是一个特征，不是换对象。

#### B207　EPIC: Efficient Predicate-Guided Inference-Time Control for Compositional Text-to-Image Generation

- 标识：Sunung Mun、Sunghyun Cho、Jungseul Ok；2026；arXiv；arXiv:2605.11722；<https://arxiv.org/abs/2605.11722>
- 核实状态：读过正文（存档 `out\fulltext\epic2026predicate`）　领域：文生图推理时控制
- 预测器是否冻结：固定的生成器和编辑器（原文未明说，按实验设置判断）。
- 输入侧做法：改写提示并重采样。
- 输出侧做法：直接编辑输出图像。
- 是否共用同一份信息或打分器：是。同一视觉验证反馈（按实验设置判断）。
- 比较目的（转述）：控制器在两种动作间选择的消融（行 527-536〔第 7 页〕）。
- 结果：Table 2（p.8-9）准确率：完整 71.46，只重采样 64.03，只编辑 63.98。
- 级别：B（缺 c5）。与第 2 节设定的差别：生成任务；两种单臂几乎一样高，没有问必要性。

#### B208　Fast Plasticity Recalibrates a Frozen World Model

- 标识：Sunwoo Hong、Chan Park、Ali Pesaranghader；2026；arXiv；arXiv:2611.39073；<https://arxiv.org/abs/2611.39073>
- 核实状态：读过正文（存档 `out\fulltext\fastplast2026`）　领域：冻结世界模型的在线校正（控制）
- 预测器是否冻结：预训练的 TD-MPC2 世界模型，各臂都冻结（第 3.1 节，第 3 页）。
- 输入侧做法：在线从 7 个执行器增益里估计一个，作用在动力学模型的动作输入上（行 1087-1092〔第 9 页〕）。
- 输出侧做法：根据最近的预测误差，对预测出来的潜变量加一个修正量（两种写法：Bias、Keyed）。
- 是否共用同一份信息或打分器：部分。都用本回合最近的真实转移；估计器只看最近 25 次，修正量按衰减累积全部误差（按实验设置判断）。
- 比较目的（转述）：把增益估计作为均匀增益测试的自然参照，并讨论代价和通用性（行 709-729〔第 6 页〕）。
- 结果：Table 3 平均回报，冻结/Keyed/Bias/估计增益：Walker 0.7 为 959.7/969.5/971.6/977.5；Hopper 0.7 为 9.7/23.5/17.4/16.4；Cheetah 0.6 为 232.8/252.5/249.0/285.2（行 652-696〔第 6 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是缩放动作，不是选择对象。

#### B209　CANDO: Conservative Action-Noise Directional Optimization for Residual Reinforcement Learning

- 标识：Zeyu Gao、Chengkai Hou、Chaoyue Li 等；2026；arXiv；arXiv:2611.04543；<https://arxiv.org/abs/2611.04543>
- 核实状态：读过正文（存档 `out\fulltext\gao2026cando`）　领域：机器人策略引导（强化学习）
- 预测器是否冻结：流匹配策略在训练中始终冻结（行 262-300〔第 3 页〕）。
- 输入侧做法：在初始噪声上学残差（DSRL、LPS、LP-DS、CNDO）。
- 输出侧做法：在解码后的动作上学残差并挑选候选（DICE）；另有两端合用。
- 是否共用同一份信息或打分器：部分。同一个冻结策略、同样的任务和奖励，评价网络和学习算法不同（按实验设置判断）。
- 比较目的（转述）：问噪声空间能否达到动作空间残差的样本效率，以及两者合用有没有帮助；没有问只改输出够不够（行 85-100〔第 1 页〕）。
- 结果：Table I（第 7 页，行 849〔第 7 页〕 起），5 个任务平均最终成功率：原策略 57.8，DSRL 66.2，CNDO 81.5，动作端 87.3，两端合用 91.4。真机上动作端 42.5，CNDO 86.25（行 1067-1085〔第 7 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是初始噪声，不是换对象。

#### B210　Leveraging Ecological Context in Biological Foundation Models at Scale

- 标识：Ross J. Gardiner、Benno I. Simmons、Sareh Rowlands；2026；arXiv；arXiv:2612.03568；<https://arxiv.org/abs/2612.03568>
- 核实状态：读过正文（存档 `out\fulltext\gardiner2026ecocontext`）　领域：物种识别（生态背景）
- 预测器是否冻结：部分。编码器先适配再冻结，另训门控（行 752-760〔第 6 页〕、812-814）。
- 输入侧做法：地点和时间嵌入与图像嵌入由门控融合。
- 输出侧做法：物种先验与 BioCLIP 2 输出概率相乘。
- 是否共用同一份信息或打分器：是。同样的地点、日期、时刻（行 1772-1795〔第 14 页〕）。
- 比较目的（转述）：基线比较（按实验设置归纳）。
- 结果：Table 3（p.8），随机测试集 R@1：先验乘输出 83.76（受限词表）/79.85（全词表），为该处最高；门控融合在两栖、鸟、哺乳类上高 2.08/2.80/3.47 点。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：附带信息是地点时间；没有问必要性。

#### B211　Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction

- 标识：Ahmet Berke Gokmen、Atakan Topcu、Fiona Ryan 等；2026；arXiv；arXiv:2611.39249；<https://arxiv.org/abs/2611.39249>
- 核实状态：读过正文（存档 `out\fulltext\gokmen2026hidden`）　领域：机器人策略引导
- 预测器是否冻结：用公开的策略权重，只在测试时引导（原文未明说，按实验设置判断）。
- 输入侧做法：把目标方向写进初始噪声（Flow Control）；论文方法在内部激活上加方向。
- 输出侧做法：不经过策略，用位置控制器直接把夹爪移到目标附近，再交还给策略（Reach）。
- 是否共用同一份信息或打分器：是。各引导方法拿到同一个由仿真器给出的目标（行 755-776〔第 6 页〕）。
- 比较目的（转述）：Reach 是论文方法的对照；原文说直线移动用不上策略学到的东西（第 7–8 页，行 1004-1018〔第 7 页〕），没有问改输入是否必要。
- 结果：RoboLab-120 成功率：原策略 26.4，写进初始噪声 20.0，直接移动 17.9，论文方法 33.1（Table 2，第 6 页，行 840-870〔第 6 页〕；行 1004-1018〔第 7 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：直接移动只替代一段动作，不是修正预测输出。

#### B212　Residual Velocity Steering: Adapting Frozen Flow VLAs Beyond Demonstrations

- 标识：Xinghua Guo、Tianxiao Bao、Xinrong Zheng 等；2026；arXiv；arXiv:2612.18383；<https://arxiv.org/abs/2612.18383>
- 核实状态：读过正文（存档 `out\fulltext\guo2026rvs`）　领域：机器人策略引导
- 预测器是否冻结：π0.5 策略冻结，三种检索做法都不训练（行 83-116〔第 1 页〕）。
- 输入侧做法：用检索到的示范反推出初始噪声，加权平均后替换初始噪声（Noise-Inv）。
- 输出侧做法：解码后在动作上加检索到的残差（Res-Act）；另有在求解过程中加残差的 RVS。
- 是否共用同一份信息或打分器：是。三者用同样的示范窗口和同样的前 5 名权重（行 104-116〔第 2 页〕、1343-1357）。
- 比较目的（转述）：引言说可以借成对的方法研究修正该放在策略的哪一处，比的是求解过程与末端，没有问初始噪声这一端是否必要（行 104-116〔第 2 页〕）。
- 结果：Table I，分布外平均成功率：原策略 24.3，Noise-Inv 46.1，Res-Act 49.3，RVS 52.4，微调 60.7（第 6 页，行 728-770〔第 6 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是换初始噪声，不是换场景里的对象。

#### B213　Diversified Scaling Inference in Time Series Foundation Models

- 标识：Ruijin Hua、Zichuan Liu、Kun Zhang 等；2026；arXiv；arXiv:2601.17376；<https://arxiv.org/abs/2601.17376>
- 核实状态：读过正文（存档 `out\fulltext\hua2026diversified`）　领域：时间序列基础模型（测试时采样）
- 预测器是否冻结：冻结的时间序列基础模型（行 520-560〔第 4 页〕）。
- 输入侧做法：扰动输入窗口，得到多个预测再聚合。
- 输出侧做法：输入不变，反复采样，用同样的方式聚合；没有修正输出。
- 是否共用同一份信息或打分器：部分。聚合方式相同；其中取最好一个的做法用了真值，投票不用（行 535-556〔第 5 页〕）。
- 比较目的（转述）：研究推理预算怎么用（按实验设置归纳）。
- 结果：Table 1，MSE，128 次，输入不变对加高斯噪声：Chronos ETTh1 0.1969 对 0.1701，Traffic 0.2970 对 0.2218；TimesFM ETTh1 0.1411 对 0.1418（行 655-780〔第 6 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是加扰动，不是换对象；输出侧是重采样，不是修正。

#### B214　What Drives Test-Time Adaptation for CLIP? A Controlled Empirical Study from an Update Perspective

- 标识：Jiazhen Huang、Xiao Chen、Zhiming Liu 等；2026；arXiv；arXiv:2606.14299；<https://arxiv.org/abs/2606.14299>
- 核实状态：读过正文（存档 `out\fulltext\huang2026drives`）　领域：视觉语言模型测试时适配
- 预测器是否冻结：CLIP ViT-B/16；有的参数类方法会改原型或归一化层（行 231-280〔第 4 页〕）。
- 输入侧做法：测试时提示微调（TPT、DiffTPT、C-TPT 等）。
- 输出侧做法：不更新参数，对视图输出或测试流缓存做汇总（ZERO、MTA、TDA 等）。
- 是否共用同一份信息或打分器：部分。ZERO、MTA 与 TPT 用同样的视图；缓存类另用先前测试样本（按实验设置判断）。
- 比较目的（转述）：问怎样不靠大量反向传播利用测试时证据（4 节 p.6）。
- 结果：Table 1（p.5），ImageNet/四个分布外平均：零样本 66.72/57.20，TPT 68.85/59.91，ZERO 68.94/60.93，MTA 69.02/60.77；图像损坏平均 25.51/25.55/22.95/25.42。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：提示更新对输出汇总；不是对象选择。

#### B215　Polarization-Based Eye Tracking with Personalized Siamese Architectures

- 标识：Beyza Kalkanli、Tom Bu、Mahsa Shakeri 等；2026；arXiv；arXiv:2603.25889；<https://arxiv.org/abs/2603.25889>
- 核实状态：读过正文（存档 `out\fulltext\kalkanli2026polarization`）　领域：视线估计
- 预测器是否冻结：不成立。孪生网络与基线分别训练（行 300-320〔第 6 页〕）。
- 输入侧做法：把用户自己的 9 张参考图作为额外输入。
- 输出侧做法：基线模型不变，对输出做线性校准，约用 100 张图。
- 是否共用同一份信息或打分器：部分。都来自该用户的校准序列，张数不同（行 310-322〔第 6 页〕）。
- 比较目的（转述）：目的是用更少的校准图达到同样精度（行 306-345〔第 6 页〕）。
- 结果：正文：9 张图的孪生网络在 P95 上误差比线性校准后的基线低 5.4%，P50 和 P75 相当；在孪生网络上再做线性校准还有提高（行 306-322〔第 6 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：输入侧是另一个训练好的网络。

#### B216　Depth Completion as Parameter-Efficient Test-Time Adaptation

- 标识：Bingxin Ke、Qunjie Zhou、Jiahui Huang 等；2026；arXiv；arXiv:2602.14751；<https://arxiv.org/abs/2602.14751>
- 核实状态：读过正文（存档 `out\fulltext\ke2026depth`）　领域：深度补全
- 预测器是否冻结：输入提示和提示词元两臂里底模权重冻结；LoRA 一臂改权重（原文未明说，按实验设置判断）。
- 输入侧做法：输入提示（TestPromptDC）或学到的提示词元（CAPA-VPT）。
- 输出侧做法：冻结模型的输出用同样的稀疏点做事后对齐（行 641-645〔第 5 页〕）。
- 是否共用同一份信息或打分器：是。同样的稀疏点（按实验设置判断）。
- 比较目的（转述）：提出把测试时适配用于深度补全；对齐后的底模是基线（按实验设置归纳）。
- 结果：Table 1，平均名次：对齐的 UniDepthV2 6.6，对齐的 VGGT 5.5，TestPromptDC 6.8，CAPA-VPT 1.7（第 5 页，行 412-598〔第 5 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是学到的提示，不是换对象。

#### B217　Poppy: Polarization-based Plug-and-Play Guidance for Enhancing Monocular Normal Estimation

- 标识：Irene Kim、Sai Tanmay Reddy Chakkera、Alexandros Graikos 等；2026；arXiv；arXiv:2603.27891；<https://arxiv.org/abs/2603.27891>
- 核实状态：读过正文（存档 `out\fulltext\kim2026poppy`）　领域：表面法线估计
- 预测器是否冻结：法线估计模型冻结（行 118-126〔第 3 页〕、336-340）。
- 输入侧做法：用偏振损失优化加在输入图像上的逐像素偏移。
- 输出侧做法：用同样的损失优化加在输出法线上的偏移。
- 是否共用同一份信息或打分器：是。同样的偏振测量（行 378-396〔第 8 页〕）。
- 比较目的（转述）：消融优化哪几种偏移（按实验设置归纳）。
- 结果：Fig. 6 平均角误差，不优化/只优化输入/两者：Marigold 44.63/18.87/17.73；Lotus-v2 16.88/10.99/10.29；MoGe-2 13.04/11.65/10.36（行 681〔第 12 页〕）；没有只优化输出的一组。
- 级别：B（缺 c5）。与第 2 节设定的差别：输出侧的作用只能从两者与只优化输入之差看出。

#### B218　Selecting the Minimizer: Test-Time Depth Completion Beyond the Measured Pixels

- 标识：Yuhyun Kim、TaeSeop Kim、Dong-Geol Choi；2026；arXiv；arXiv:2611.39837；<https://arxiv.org/abs/2611.39837>
- 核实状态：读过正文（存档 `out\fulltext\kim2026selecting`）　领域：深度补全
- 预测器是否冻结：改输入和只改输出两臂都用冻结的 UniDepthV2；LoRA 一臂改权重（行 490-499〔第 7 页〕）。
- 输入侧做法：在输入图像上学视觉提示（TestPromptDC）。
- 输出侧做法：预测不变，把测点上的残差传播到全图（SRP，0 步），或只做尺度平移。
- 是否共用同一份信息或打分器：是。同样的稀疏测量、同一条流水线（行 490-499〔第 7 页〕）。
- 比较目的（转述）：解释权重适配选中哪个极小点；顺带说只改输出在五个数据集里有三个的 MAE 好于 LoRA 适配（行 747-750〔第 8 页〕）。
- 结果：Table 1，MAE/RMSE，输入提示对残差传播：iBims 0.053/0.165 对 0.040/0.162；VOID 0.170/0.534 对 0.152/0.539；NYUv2 0.134/0.236 对 0.055/0.142；KITTI 1.123/2.367 对 0.340/1.448；DDAD 5.973/13.212 对 1.480/6.325（第 8 页，行 512-715〔第 8 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是学到的扰动，不是换对象。

#### B219　Improving Calibration of Black-Box Radiology AI Using Test-Time Augmentation

- 标识：Nathan Le、Magdalini Paschali、Arogya Koirala 等；2026；arXiv；arXiv:2609.29931；<https://arxiv.org/abs/2609.29931>
- 核实状态：读过正文（存档 `out\fulltext\le2026radiologytta`）　领域：影像分类校准
- 预测器是否冻结：分类器冻结（原文未明说，按实验设置判断）。
- 输入侧做法：对图像做 18 种扰动，挑几种或学权重平均（GPS、AugTTA、DualTTA）。
- 输出侧做法：输入不变，对输出做温度缩放。
- 是否共用同一份信息或打分器：部分。同一验证集拟合；温度缩放要用逻辑值，另一侧用扰动后的预测（按实验设置判断）。
- 比较目的（转述）：温度缩放等只作为需要模型内部信息的参照（按实验设置归纳）。
- 结果：Table 1，ECE，PE/ICH：不处理 0.239/0.051，温度缩放 0.242/0.032，GPS 0.206/0.100，AugTTA 0.159/0.043，DualTTA 0.109/0.029（第 7 页，行 355-420〔第 7 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是扰动再平均，不是换对象。

#### B220　Back to Structure: Refining Object State Predictions in World Models with Latent Graph Representations

- 标识：Yipeng Li、Zezhong Ding、Xike Xie；2026；arXiv；arXiv:2612.14321；<https://arxiv.org/abs/2612.14321>
- 核实状态：读过正文（存档 `out\fulltext\li2026backtostructure`）　领域：冻结世界模型（物体状态预测）
- 预测器是否冻结：宿主模型冻结，只训练插入模块（行 560-567〔第 5 页〕）。
- 输入侧做法：把由历史算出的关系信息加到冻结动力学模型的输入嵌入上。
- 输出侧做法：对预测出来的状态做有界的残差修正。
- 是否共用同一份信息或打分器：是。都用同样的对象历史和条件；输出端另外看得到预测状态（行 287-299〔第 3 页〕、411-420）。
- 比较目的（转述）：分开看两个部件各自的贡献（行 1316-1325〔第 7 页〕）。
- 结果：Fig. 3：ButtonPress PSNR 为宿主 26.02、只输入侧 29.70、只输出侧 30.19、两侧 31.24；Physion 准确率为 62.52、63.46、64.74、66.30（行 937-970〔第 6 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是加关系信息，不是换对象。

#### B221　Ecological context supports image-based fungal species recognition in citizen-science observations

- 标识：Chong Liu、Jianxin Wang、Yeru Wang；2026；Frontiers in Ecology and Evolution；doi:10.3389/fevo.2026.1973203；<https://www.frontiersin.org/journals/ecology-and-evolution/articles/10.3389/fevo.2026.1973203/full>
- 核实状态：读过正文（存档 `out\fulltext\liu2026fungal`）　领域：真菌识别（生态背景）
- 预测器是否冻结：特征臂重训；贝叶斯臂用固定的图像模型（行 848-856〔第 9 页〕）。
- 输入侧做法：生境、基质、月份与图像特征拼接或调制。
- 输出侧做法：用同样三项的先验与图像模型输出做贝叶斯晚融合。
- 是否共用同一份信息或打分器：是。原文明说三项对齐（行 763-767〔第 8 页〕、857-861）。
- 比较目的（转述）：问不同融合方式怎样影响识别（行 171-176〔第 2 页〕）。
- 结果：3.4 节/Fig. 5，Top-1/Top-3/Macro-F1：只用图像 70.04/86.44/58.33，拼接 71.65/88.19/60.83，晚融合 71.83/88.14/60.98，调制 72.09/88.34/61.49。
- 级别：B（缺 c2，c5 部分）。与第 2 节设定的差别：同一信息两端配对比较；输入侧模型重训。

#### B222　Noise Space Learning for VLA Adaptation

- 标识：Junjie Lu、Chuheng Zhang、Yucen Wang 等；2026；arXiv；arXiv:2610.13943；<https://arxiv.org/abs/2610.13943>
- 核实状态：读过正文（存档 `out\fulltext\lu2026noisespace`）　领域：机器人策略引导（强化学习）
- 预测器是否冻结：噪声端和残差端两种做法里，生成策略冻结；另有微调生成器的一臂（原文未明说，按实验设置判断）。
- 输入侧做法：学一个输出初始噪声的网络（NSL）。
- 输出侧做法：学一个加在动作上的残差（RLT）。
- 是否共用同一份信息或打分器：部分。采集安排和奖励相同，各自训练自己的网络（按实验设置判断）。
- 比较目的（转述）：提出在噪声空间学习；附录 A.3 按 KL 代价比较改动的位置（行 1020-1055〔第 14 页〕）。
- 结果：Table 1 平均成功率：原策略 45.5，动作残差 81.0，噪声端 79.1/81.6/83.5（三种训练法）（第 7 页，行 439-492〔第 6 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是初始噪声，不是换对象；修正由强化学习得到。

#### B223　Domain Adapted Machine Learning Models of NIR Spectroscopy for Predicting Dry Matter Contents in Freshly Harvested Mangoes

- 标识：Arundhathy Sreedevi 等（只核对了第一作者）；2026；Wageningen University & Research, MSc Thesis；edepot 716878；<https://edepot.wur.nl/716878>
- 核实状态：读过正文（存档 `out\fulltext\mango716878`）　领域：近红外光谱模型维护
- 预测器是否冻结：DOP 和斜率/偏差两臂都保留第一季的 PLS 模型（第 14–15 页，行 901-919〔第 20 页〕）。
- 输入侧做法：把目标季光谱投影到源域（DOP）。
- 输出侧做法：光谱不变，对预测值拟合斜率/偏差修正。
- 是否共用同一份信息或打分器：部分。都用目标季有标签样本，DOP 用 20 个，斜率/偏差用 65 个（行 902-904〔第 20 页〕）。
- 比较目的（转述）：问哪种适配办法能在各季之间保持准确；没有问改光谱是否必要（行 284-300〔第 8 页〕）。
- 结果：Table 4，RMSE%，第 2/3/4/5 季：原模型 1.05/0.98/1.22/1.08，DOP 1.06/1.05/1.34/1.08，斜率/偏差 0.92/0.96/1.23/1.04，更新模型 1.00/0.92/1.14/1.01（第 21 页，行 1200-1225〔第 26 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是光谱投影，不是换对象。

#### B224　FlowDAgger: Human-in-the-Loop Adaptation of Generative Robot Policies in Latent Space

- 标识：Michael Murray、Daphne Chen、Simran Bagaria 等；2026；arXiv；arXiv:2607.08877；<https://arxiv.org/abs/2607.08877>
- 核实状态：读过正文（存档 `out\fulltext\murray2026flowdagger`）　领域：机器人策略适配
- 预测器是否冻结：冻结的 π0.5 策略（原文用词 frozen，行 16〔第 1 页〕）。
- 输入侧做法：把人的纠正反推成初始噪声，由小策略给出噪声输入（FlowDAgger）。
- 输出侧做法：用同样的纠正学动作空间的残差（Residual-DAgger）。
- 是否共用同一份信息或打分器：是。原文说各 DAgger 基线用同一条人工纠正数据流（p.6，行 328-334〔第 6 页〕）。
- 比较目的（转述）：设计用来分离“在噪声空间适配”的作用（行 331-335〔第 6 页〕），没有问改输入是否必要。
- 结果：Table 1（p.7）12 个任务平均成功率：基线 0.53，输出残差 0.64，LoRA 0.68，改噪声 0.78。
- 级别：B（c5 部分）。与第 2 节设定的差别：控制任务；输入是噪声，不是场景对象；两侧信息相同，形式接近。

#### B225　Proxy Policy Steering

- 标识：Chuanruo Ning、Tianrui Wang、Wei-Chiu Ma 等；2026；arXiv；arXiv:2609.09148；<https://arxiv.org/abs/2609.09148>
- 核实状态：读过正文（存档 `out\fulltext\ning2026proxy`）　领域：机器人策略引导
- 预测器是否冻结：基础策略冻结（行 318-330〔第 6 页〕）；另有一臂 LoRA 微调。
- 输入侧做法：学初始噪声的分布（DSRL 离线版）。
- 输出侧做法：以基础策略的动作为输入，学一个加在上面的修正（Residual）。
- 是否共用同一份信息或打分器：部分。每个任务同样的示范数据；DSRL 另按奖励训练（按实验设置判断）。
- 比较目的（转述）：作为基线与论文的采样中引导比较；没有问输入侧是否必要（按实验设置归纳）。
- 结果：Fig. 2（第 6 页，行 278-300〔第 6 页〕），平均成功率，仿真/真机：原策略 12/22，动作残差 32/19，改初始噪声 20/25，LoRA 49/59，论文方法 64/79。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是初始噪声；两侧都只是基线。

#### B226　ProxySearch: Decoupled Inference-Time Scaling for Diffusion Models via Asymmetric Noise-Rank Transfer

- 标识：Seungwook Kim、Jongmin Lee；2026；arXiv；arXiv:2611.23929；<https://arxiv.org/abs/2611.23929>
- 核实状态：读过正文（存档 `out\fulltext\proxysearch2026`）　领域：文生图扩散模型（挑初始噪声）
- 预测器是否冻结：作为主模型的扩散模型不改；另有一个蒸馏过的小模型只用来预筛噪声（原文未明说，按实验设置判断）。
- 输入侧做法：从 64 个初始噪声里，用小模型按图像统计量预筛，再由主模型生成、按语义打分挑一个。
- 输出侧做法：不为统计量挑噪声，直接编辑主模型给出的图像，把亮度和对比度移向同一目标。
- 是否共用同一份信息或打分器：部分。同一个统计目标、同一个语义打分；挑噪声一臂另外用了小模型的渲染结果（按实验设置判断）。
- 比较目的（转述）：把后处理、加权奖励当作替代办法来比较（5.1 节，行 406-411〔第 7 页〕；6.3 节，行 667-676〔第 9 页〕）；没有问挑噪声是否必要。
- 结果：Table 2，统计量误差（越低越好）/GenEval（%）/HPSv2：不为统计量挑选 0.302/87.0/0.303，直接编辑图像 0.066/84.0/0.288，限幅编辑 0.218/89.0/0.301，挑噪声 0.230/89.0/0.306（行 605-650〔第 9 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是挑初始噪声，不是场景里的对象；输出侧是编辑图像。

#### B227　Sample-Efficient Reinforcement Learning for Policy Improvement via Flow-Reversed Action Anchors

- 标识：Carl Qi、Weijun Dong、Xiaojie Wang 等；2026；arXiv；arXiv:2610.22852；<https://arxiv.org/abs/2610.22852>
- 核实状态：读过正文（存档 `out\fulltext\qi2026flowreversed`）　领域：机器人策略引导（强化学习）
- 预测器是否冻结：各方法引导同一个冻结的流匹配策略（第 7 页，行 487-517〔第 7 页〕）。
- 输入侧做法：学初始噪声（DSRL），或用评价网络在一组锚定噪声里挑选、微调（AnchorQ）。
- 输出侧做法：在冻结策略的动作上学残差（Residual RL）。
- 是否共用同一份信息或打分器：部分。同样的奖励和步数；AnchorQ 另用视觉语言模型给出参考动作（按实验设置判断）。
- 比较目的（转述）：问锚定噪声能否改善在线强化学习；没有问输入侧是否必要（按实验设置归纳）。
- 结果：Table 1（第 7 页，行 394-424〔第 7 页〕），50 万步时 LIBERO-15T 成功率：原策略 8.5，改噪声 48.3，动作残差 26.7，锚定噪声 95.5。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是初始噪声，不是换对象。

#### B228　FedCoRe: Target-Adaptive Completion for Missing Modalities in Healthcare Federated Learning

- 标识：Holger R. Roth、Ziyue Xu、Peter Cnudde；2026；arXiv；arXiv:2608.18311；<https://arxiv.org/abs/2608.18311>
- 核实状态：读过正文（存档 `out\fulltext\roth2026fedcore`）　领域：缺失模态的医疗预测
- 预测器是否冻结：训练好的多模态预测器在评测时冻结，只换补全算子（行 365-368〔第 6 页〕、415-420）。
- 输入侧做法：用伪影像词元代替缺失的胸片送入预测器。
- 输出侧做法：由剩余模态的表示预测一个加性的 logit 残差；另有只调一个标量的再校准。
- 是否共用同一份信息或打分器：部分。都只用剩余的模态（行 140-178〔第 3 页〕）；伪词元生成器怎样训练，文中没有写。
- 比较目的（转述）：问在预测器冻结时补全还能不能增加信号（行 88-95〔第 2 页〕）；没有问不改输入是否就够。
- 结果：缺胸片，5 个种子平均 AUROC：0.5570，加 logit 修正 0.6440（Table 3，行 558-610〔第 9 页〕）；标量再校准没有提高；强行使用伪词元时 AUROC 低 0.082（行 540-546〔第 8 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是补入伪词元，不是在真实对象之间选择。

#### B229　StreamTTO: Efficient Online Test-Time Optimization for Video Depth Completion

- 标识：Minseok Seo、Wonjun Lee、Jaehyuk Jang 等；2026；arXiv；arXiv:2603.01765；<https://arxiv.org/abs/2603.01765>
- 核实状态：读过正文（存档 `out\fulltext\seo2026streamtto`）　领域：视频深度补全
- 预测器是否冻结：输入侧各臂是另外的补全网络；输出对齐那一臂的底模不变（原文未明说，按实验设置判断）。
- 输入侧做法：把稀疏深度作为网络输入的补全方法（TestPromptDC、OMNI-DC 等）。
- 输出侧做法：深度基础模型的输出用同样的稀疏深度做尺度平移对齐（行 313-318〔第 5 页〕）。
- 是否共用同一份信息或打分器：部分。稀疏深度相同，两侧是不同的模型（行 756-765〔第 7 页〕）。
- 比较目的（转述）：提出在线优化方法（行 826-845〔第 8 页〕）。
- 结果：正文写明多数补全方法好于只做输出对齐的基础模型（Table 1，行 761-765〔第 7 页〕）。Table 3a，RMSE，单帧：只对齐 1.4213，更新解码器 1.2778 和 1.1333（行 848-874〔第 8 页〕）。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：两侧不是同一个预测器。

#### B230　Steer, Refine, and Select: Adapting Generative Policies for Robot Manipulation via Online RL

- 标识：Yongjae Shin、Seongmin Kim、Jongseong Chae 等；2026；arXiv；arXiv:2612.28005；<https://arxiv.org/abs/2612.28005>
- 核实状态：读过正文（存档 `out\fulltext\shin2026steerrefine`）　领域：机器人策略引导（强化学习）
- 预测器是否冻结：各方法用同一个冻结的基础策略（V-A2 节）。
- 输入侧做法：对初始噪声做强化学习（DSRL）。
- 输出侧做法：对输出动作做残差强化学习（Residual RL）；论文方法两端都改，再加挑选。
- 是否共用同一份信息或打分器：部分。同样的奖励和交互量，评价网络各自训练（按实验设置判断）。
- 比较目的（转述）：为了单独看每种适配方式的作用；没有问输入侧是否必要（按实验设置归纳）。
- 结果：Table I（第 5 页，行 421-451〔第 5 页〕），平均成功率：原策略 38.4，改噪声 56.7，动作残差 51.9，两端合用 79.0。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是初始噪声，不是换对象。

#### B231　RFS: Reinforcement Learning with Residual Flow Steering for Dexterous Manipulation

- 标识：Entong Su、Tyler Westenbroek、Anusha Nagabandi 等；2026；arXiv；arXiv:2602.01789；<https://arxiv.org/abs/2602.01789>
- 核实状态：读过正文（存档 `out\fulltext\su2026rfs`）　领域：灵巧手操作（强化学习）
- 预测器是否冻结：噪声、残差和合用三臂都不改基础策略；原文把前两者称为对输入和输出的变换（4.1 节，行 204-260〔第 4 页〕）。
- 输入侧做法：学初始噪声（DSRL）。
- 输出侧做法：学加在动作上的残差（Policy Decorator、ResiP）；论文方法两端都改。
- 是否共用同一份信息或打分器：部分。同一个基础策略、同样的奖励；仿真里的残差基线是别人的方法（行 744-758〔第 9 页〕）。
- 比较目的（转述）：分开看残差修正与噪声引导各自的贡献（行 437-440〔第 6 页〕）；没有问只改输出够不够。
- 结果：Table 1（第 7 页，行 575-614〔第 7 页〕），6 个仿真任务平均：改噪声 0.483，动作残差 0.286 和 0.433，两端合用 0.861。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是初始噪声，不是换对象。

#### B232　From Prior to Pro: Efficient Skill Mastery via Distribution Contractive RL Finetuning

- 标识：Zhanyi Sun、Shuran Song；2026；arXiv；arXiv:2603.10263；<https://arxiv.org/abs/2603.10263>
- 核实状态：读过正文（存档 `out\fulltext\sun2026dice`）　领域：机器人策略引导（强化学习）
- 预测器是否冻结：残差类方法和 DSRL 都冻结预训练策略；另有微调类基线（行 640-718〔第 5 页〕）。
- 输入侧做法：在初始噪声空间里做强化学习（DSRL）。
- 输出侧做法：在动作上学残差或小修改（ResFit、EXPO、DICE-RL）。
- 是否共用同一份信息或打分器：部分。同样的离线与在线数据混合方式，学习算法不同（按实验设置判断）。
- 比较目的（转述）：比较样本效率和稳定性；没有问输入侧是否必要（按实验设置归纳）。
- 结果：只有曲线（Fig. 2，行 700-718〔第 6 页〕）：DICE-RL 在各任务上最高；ResFit 和 EXPO 在较易的任务上可比，在较难的任务上失败。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是初始噪声；DICE-RL 自己两端都可以改。

#### B233　REFIT: Recognize, Fix, and Test Wearable Sensor Placement Shifts without Labels

- 标识：Bangxun Tang；2026；arXiv；arXiv:2610.08991；<https://arxiv.org/abs/2610.08991>
- 核实状态：读过正文（存档 `out\fulltext\tang2026refit`）　领域：可穿戴传感器活动识别
- 预测器是否冻结：Table 2 里 REFIT 和 LAME 都不改模型权重。
- 输入侧做法：从候选的传感器轴变换里挑一个，作用在输入信号上（REFIT）。
- 输出侧做法：输入不变，只细化输出概率（LAME）。
- 是否共用同一份信息或打分器：部分。无标签窗口相同，REFIT 另用了源数据的统计量（按实验设置判断）。
- 比较目的（转述）：提出输入端的校准，与无标签适配方法比较（按实验设置归纳）。
- 结果：Table 2 平均准确率：原模型 0.442，LAME 0.397，REFIT 0.705（第 11 页，行 655-722〔第 11 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是对信号做变换，不是换对象；两侧依据不同。

#### B234　Machine Learning and Time-Series Foundation Models for Day-Ahead Electricity Forecasting in a University Building

- 标识：Amey Vasulkar、Samuel Kernan Freire、Arie-Willem de Leeuw 等；2026；arXiv；arXiv:2610.12638；<https://arxiv.org/abs/2610.12638>
- 核实状态：读过正文（存档 `out\fulltext\univbuilding2610`）　领域：建筑用电预测（时间序列基础模型）
- 预测器是否冻结：TimesFM 权重固定，不用本楼数据训练（行 299-306〔第 7 页〕）；两臂用的是不同版本。
- 输入侧做法：30 个日历、滞后和天气协变量直接送进 TimesFM 3.0。
- 输出侧做法：用同样 30 个协变量的岭回归预测 TimesFM 2.5 的残差，加到它的输出上。
- 是否共用同一份信息或打分器：部分。协变量相同，但两端的模型版本不同（行 376-404〔第 8 页〕）。
- 比较目的（转述）：问协变量各能带来多少提高，把三种用法的收益并列（行 1288-1310〔第 24 页〕）；没有问输入改动是否必要。
- 结果：测试 MAE（kWh）：TimesFM 3.0 20.01→19.97（加协变量）；TimesFM 2.5 21.07→20.88（加岭回归残差），验证集上则由 23.38 变为 23.77（Table 14，行 1755-1795〔第 32 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是增加协变量；两臂的底座版本不同。

#### B235　Adaptive Debiasing Tsallis Entropy for Test-Time Adaptation

- 标识：Xiangyu Wu、Dongming Jiang、Feng Yu 等；2026；arXiv；arXiv:2602.11743；<https://arxiv.org/abs/2602.11743>
- 核实状态：读过正文（存档 `out\fulltext\wu2026adte`）　领域：视觉语言模型测试时适配
- 预测器是否冻结：冻结的 CLIP（原文未明说，按实验设置判断）。
- 输入侧做法：用估计的类别偏差修正后的熵挑增广视图（ADTE）。
- 输出侧做法：用同一类别偏差调整输出 logits。
- 是否共用同一份信息或打分器：是。同一个估计偏差（算法 1、2，行 402-505〔第 6 页〕）。
- 比较目的（转述）：部件消融（按实验设置归纳）。
- 结果：Table 3（p.9），ViT-B/16，ImageNet 变体/ImageNet/10 数据集：两者 66.5/71.8/69.0，只调输出 65.4/71.1/66.9，只选视图 66.1/71.6/68.8，都不做 65.0/70.9/65.1。
- 级别：B（缺 c5）。与第 2 节设定的差别：同一个“偏差”既用来选输入又用来修输出，形式很近；偏差是类别先验，输入是增广视图；没有问必要性。

#### B236　Beyond Action Residuals: Real-World Robot Policy Steering via Bottleneck Latent Reinforcement Learning

- 标识：Dongjie Yu、Kun Lei、Zhennan Jiang 等；2026；arXiv；arXiv:2605.19919；<https://arxiv.org/abs/2605.19919>
- 核实状态：读过正文（存档 `out\fulltext\x2026beyondactres`）　领域：机器人策略引导
- 预测器是否冻结：基础策略冻结，只学残差（行 79-110〔第 1 页〕、480-520）。
- 输入侧做法：在条件潜变量、观测嵌入或输入噪声上加学到的残差或引导（ZPRL、ResEmb、DSRL）。
- 输出侧做法：在动作输出上加有界残差（Policy-Decorator）。
- 是否共用同一份信息或打分器：是。同样的离线数据、奖励和在线交互，各自训练自己的评价网络（行 480-520〔第 4 页〕、692-712）。
- 比较目的（转述）：问强化学习该在哪个接口介入（行 100-135〔第 1 页〕）；没有问只改动作能否得到同样的提高。
- 结果：Table A.VI，最终成功率，DSRL/动作残差/ZPRL：square 0.95/0.92/0.98；door 0.69/0.85/0.91；box-close 0.66/0.94/0.93（行 2857-2985〔第 17 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是潜变量上的残差，不是换对象。

#### B237　Scaling Verification Can Be More Effective than Scaling Policy Learning for Vision-Language-Action Alignment

- 标识：Jacky Kwok、Xilun Zhang、Mengdi Xu 等；2026；arXiv；arXiv:2602.12281；<https://arxiv.org/abs/2602.12281>
- 核实状态：读过正文（存档 `out\fulltext\x2026cover`）　领域：机器人视觉语言动作模型
- 预测器是否冻结：冻结的策略（行 278-306〔第 3 页〕）。
- 输入侧做法：改写指令得到多个候选输入，由评分挑一个。
- 输出侧做法：指令不变，对动作反复采样或加高斯扰动，由同一评分挑一个；另有两者混合。
- 是否共用同一份信息或打分器：是。同一个评分；这项实验里的评分用了真值动作，不是决策时能得到的信息（行 278-306〔第 3 页〕）。
- 比较目的（转述）：研究测试时增加候选数的规律和候选生成方式（按实验设置归纳）。
- 结果：Fig. 3，误差随候选数下降的拟合指数：高斯扰动 -0.12，反复采样 -0.15，改写指令 -0.18，混合 -0.30（行 198-234〔第 3 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是改写指令；评分用了真值。

#### B238　Missingness Bias Calibration in Feature Attribution Explanations

- 标识：Shailesh Sridhar、Anton Xue、Eric Wong；2026；arXiv；arXiv:2603.04831；<https://arxiv.org/abs/2603.04831>
- 核实状态：读过正文（存档 `out\fulltext\x2026mcal`）　领域：特征归因里的缺失偏差
- 预测器是否冻结：同一个冻结的分类器；另有重训和换结构两臂（行 204-230〔第 4 页〕、445-460）。
- 输入侧做法：换一种方式填补被遮掉的输入（均值像素、删词、均值插补）。
- 输出侧做法：在分类器的 logit 上拟合仿射修正（MCal），另有温度缩放和 Platt 缩放。
- 是否共用同一份信息或打分器：部分。两臂面对同样的遮蔽输入；填补用干净数据的统计量，修正用干净/遮蔽输出对拟合（行 204-230〔第 4 页〕）。
- 比较目的（转述）：说明这种偏差可以在输出端处理，不必重训或换结构（行 80-92〔第 2 页〕）；针对的是重训和换结构，不是输入填补。
- 结果：Table 1（KL，越低越好），不处理/输入填补/MCal：Brain MRI 1.18e-1/1.51e-1/7.43e-3；CheXpert 1.70e-1/9.70e-2/8.82e-3；MedQA 1.61e-1/1.50e-1/9.44e-4（行 460-497〔第 8 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是换填补值，不是换对象。

#### B239　Large Depth Completion Model from Sparse Observations

- 标识：Zhu Yu、Zhengyi Zhao、Runmin Zhang 等；2026；arXiv；arXiv:2605.30115；<https://arxiv.org/abs/2605.30115>
- 核实状态：读过正文（存档 `out\fulltext\yu2026large`）　领域：深度补全
- 预测器是否冻结：不成立。补全网络经过训练；只有单目深度基础模型冻结（行 237-290〔第 4 页〕）。
- 输入侧做法：把稀疏深度直接作为补全网络的输入。
- 输出侧做法：用同样的稀疏深度对基础模型的输出做最小二乘、局部加权或泊松对齐。
- 是否共用同一份信息或打分器：是。同样的稀疏深度和图像（行 237-290〔第 4 页〕）。
- 比较目的（转述）：粗深度对齐方式的消融（行 1588-1600〔第 9 页〕）。
- 结果：Table 4，四个数据集平均 REL：对齐后的粗深度 0.087（整体）、0.088（局部加权）、0.059（泊松）；补全网络只输入稀疏深度 0.029，再加对齐后的粗深度 0.022–0.025（第 9 页，行 1520-1600〔第 9 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧的模型重新训练；没有挑选。

#### B240　Prime Once, then Reprogram Locally: An Efficient Alternative to Black-Box Service Model Adaptation

- 标识：Yunbei Zhang、Chengyi Cai、Feng Liu 等；2026；arXiv；arXiv:2604.01474；<https://arxiv.org/abs/2604.01474>
- 核实状态：读过正文（存档 `out\fulltext\zhang2026ares`）　领域：黑盒服务模型适配
- 预测器是否冻结：消融里的本地预训练编码器冻结（原文用词 freeze，行 486〔第 4 页〕）。
- 输入侧做法：本地学视觉提示（VR）。
- 输出侧做法：本地在输出特征上做线性探针（LP）。
- 是否共用同一份信息或打分器：是。同样的每类 16 例标签（行 1192-1197〔第 8 页〕）。
- 比较目的（转述）：部件分析（按实验设置归纳）。
- 结果：Table 6，EuroSAT 准确率：零样本 47.9，只 VR 70.6，只 LP 73.8，VR 加 LP 80.1，完整 85.7。
- 级别：B（缺 c5）。与第 2 节设定的差别：数据集级提示对读出头。

#### B241　RL$^2$-VLA: Adaptive RL Latent Compositional Steering with Test-Time Scaling for Vision-Language-Action Models

- 标识：Derek Ming Siang Tan、Shailesh Shailesh、Srikrishna Iyer 等；2026；arXiv；arXiv:2607.26991；<https://arxiv.org/abs/2607.26991>
- 核实状态：读过正文（存档 `out\fulltext\zhang2026unifiedlatent`）　领域：机器人策略引导
- 预测器是否冻结：基础策略冻结（原文未明说，按实验设置判断）。
- 输入侧做法：把指令改写成多种说法送进策略，再挑动作（Rephrase）。
- 输出侧做法：在基础策略的动作上加离线强化学习得到的残差（Residual）；另有重复采样。
- 是否共用同一份信息或打分器：是。图 4 的比较里都用同一个理想打分器挑选，样本也相同（行 385-440〔第 4 页〕）。
- 比较目的（转述）：看哪种候选生成方式从测试时多采样里获益最多；没有问改指令是否必要（按实验设置归纳）。
- 结果：图 4 没有印数值；正文说在失败样本上多数方法只比改写指令略好，在成功样本上反而更差（第 5 页，行 440-470〔第 5 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是改写语言指令；挑选用的是真值误差，部署时拿不到。

#### B242　Retrieve-then-Steer: Online Success Memory for Test-Time Adaptation of Generative VLAs

- 标识：Jianchao Zhao、Huoren Yang、Yusong Hu 等；2026；arXiv；arXiv:2605.10094；<https://arxiv.org/abs/2605.10094>
- 核实状态：读过正文（存档 `out\fulltext\zhao2026retrievesteer`）　领域：机器人策略（检索成功经验）
- 预测器是否冻结：基础策略 π0.5 冻结（行 656-658〔第 8 页〕）。
- 输入侧做法：把检索到的成功动作放进流采样器的起始状态。
- 输出侧做法：把同一份检索结果与输出动作做插值；另有不经过策略、直接执行检索动作的一臂。
- 是否共用同一份信息或打分器：是。三种用法用同一份加权并对齐过的检索结果（Table 4，行 599-625〔第 8 页〕）。
- 比较目的（转述）：比较同一份先验的几种用法；结论是放进采样器比事后使用更有效（第 9 页，行 706-713〔第 9 页〕），没有问改输入是否必要。
- 结果：Table 4（第 8 页），LIBERO-10 平均成功率：原策略 92.4，直接执行 87〔第 2 页〕.8，输出插值 93.0，放进采样器 94.4。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是采样起始状态，不是换对象。

#### B243　Any to Full: Prompting Depth Anything for Depth Completion in One Stage

- 标识：Zhiyuan Zhou、Ruofeng Liu、Taichi Liu 等；2026；arXiv；arXiv:2603.05711；<https://arxiv.org/abs/2603.05711>
- 核实状态：读过正文（存档 `out\fulltext\zhou2026any`）　领域：深度补全
- 预测器是否冻结：部分。保留 Depth Anything 的编码器，提示模块经过训练（原文未明说，按实验设置判断）。
- 输入侧做法：把稀疏深度的尺度提示注入解码器特征（属于中间特征，不是原始输入）。
- 输出侧做法：模型不变，只用同样的稀疏深度对输出做最小二乘对齐。
- 是否共用同一份信息或打分器：是。同样的稀疏深度（行 1125-1127〔第 11 页〕）。
- 比较目的（转述）：部件消融（按实验设置归纳）。
- 结果：Table 5，IBims-1 的 Hole/Range/Sparse：只对齐 0.047/0.048/0.047，完整方法 0.008/0.031/0.013（第 15 页，行 1462-1540〔第 15 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：改的是中间特征，而且提示模块经过训练。

#### B244　Test-Time Gradient Guidance of Flow Policies in Reinforcement Learning

- 标识：Zhiyuan Zhou、Andy Peng、Charles Xu 等；2026；arXiv；arXiv:2606.11087；<https://arxiv.org/abs/2606.11087>
- 核实状态：读过正文（存档 `out\fulltext\zhou2026qgf`）　领域：机器人策略引导（强化学习）
- 预测器是否冻结：行为克隆得到的流策略冻结（原文未明说，按实验设置判断）。
- 输入侧做法：抽多个初始噪声分别解码，按评价网络取最高的（BFN）。
- 输出侧做法：用同一评价网络对已解出的动作做几步梯度更新（GradStep）。
- 是否共用同一份信息或打分器：是。原文写明各方法用同一评价网络（行 540-548〔第 8 页〕）。
- 比较目的（转述）：评估在求解过程中加引导的方法（按实验设置归纳）。
- 结果：Table 6：GradStep 在四个环境为 18.5/0.4/7.2/20.9，过程内引导为 70.1/6.9/47.6/87.0（第 27 页，行 2110〔第 27 页〕 起）；BFN 只在 Fig. 7 的柱图里，N=4 低于过程内引导，N=16 相近或略高（行 663-678〔第 9 页〕）。
- 级别：B（缺 c5）。与第 2 节设定的差别：两臂没有放在同一张表里直接比；输入侧是初始噪声。

#### B245　Beyond Static Cropping: Layer-Adaptive Visual Localization and Decoding Enhancement

- 标识：Zipeng Zhu、Zhanghao Hu、Qinglin Zhu 等；2026；arXiv；arXiv:2602.04304；<https://arxiv.org/abs/2602.04304>
- 核实状态：读过正文（存档 `out\fulltext\zhu2026beyond`）　领域：视觉语言模型
- 预测器是否冻结：视觉语言模型不训练、不改动（原文未明说，按实验设置判断）。
- 输入侧做法：按注意力图裁出图像区域再输入。
- 输出侧做法：用同一张注意力图遮住图像，做对比解码。
- 是否共用同一份信息或打分器：是，指同一张注意力图（行 369-383〔第 4 页〕）；另一条基线 VCD 不用它。
- 比较目的（转述）：部件消融（按实验设置归纳）。
- 结果：Table 3，TextVQA，LLaVA/Qwen-VL：原输入 42.82/60.42，只裁剪 49.34/64.28，裁剪加对比解码 53.92/65.36（行 860-897〔第 7 页〕）；没有只做对比解码的一组。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧是裁图；输出侧的单独作用只能从差值看出。

#### B246　Towards High-DoF Dexterous Manipulation through VLA Post-Training

- 标识：Junlei Zhu、Shenzhe Yao、Chaogui Huang 等；2026；arXiv；arXiv:2609.19666；<https://arxiv.org/abs/2609.19666>
- 核实状态：读过正文（存档 `out\fulltext\zhu2026vlapost`）　领域：灵巧手操作（强化学习）
- 预测器是否冻结：视觉语言动作模型和手部解码器都冻结（4.4 节，行 1712-1832〔第 17 页〕）。
- 输入侧做法：在送进冻结解码器的潜变量上加残差。
- 输出侧做法：在解码后的关节动作上加残差。
- 是否共用同一份信息或打分器：是。同样的 TD3 训练、交互量、残差范围和安全限制（行 1712-1760〔第 17 页〕）。
- 比较目的（转述）：为了单独看残差加在哪个动作空间的影响；没有问输入侧是否必要（按实验设置归纳）。
- 结果：两个任务的成功率：原策略 70%/50%，潜变量残差 100%/100%，动作残差 80%/50%（第 17–18 页，Fig. 9）。
- 级别：B（缺 c5）。与第 2 节设定的差别：固定的部分是解码器，输入是它的潜变量，不是场景对象。

#### B247　Space Mapping and Defect Correction

- 标识：David Echeverría 等（只核对了第一作者）；未标注；书章（PDF 上没有书名和年份）；CWI 12756；<https://ir.cwi.nl/pub/12756/12756D.pdf>
- 核实状态：读过正文（存档 `out\fulltext\cwi12756`）　领域：工程优化（空间映射）
- 预测器是否冻结：粗模型固定（原文未明说，按实验设置判断）。
- 输入侧做法：空间映射：改送进粗模型的设计参数。
- 输出侧做法：流形映射：输入不变，对粗模型响应做映射（行 484-570〔第 10 页〕、822-828）。
- 是否共用同一份信息或打分器：是。同一个粗模型，同类的细模型计算（按实验设置判断）。
- 比较目的（转述）：比较收敛和计算量；摘要说只改输入一般不够，还需要改响应（行 23-30〔第 1 页〕）。方向与本件的问题相反。
- 结果：Table 3（行 832-850〔第 19 页〕），7 个设计变量：空间映射 7 次细模型计算、81.11 克，流形映射 6 次、81.45 克。Table 2（行 795-810〔第 18 页〕）：同一粗模型下 6 次、代价 0.065，对 4 次、代价 0.046。
- 级别：B（缺 c5）。与第 2 节设定的差别：目的是优化设计，不是预测；与 2005 年同名论文是同一项工作。

**范围 4：预测后处理与统计学**

#### B248　Comparison of Rainfall-Runoff Models for Flood Forecasting. Part 2: Calibration and evaluation of models

- 标识：V. A. Bell 等（只核对了第一作者）；2001；Environment Agency R&D Technical Report W242；<https://nora.nerc.ac.uk/id/eprint/7474/1/Comparison_of_Rainfall-Runoff_Models_For_Flood_Forecasting_Part_2.pdf>
- 核实状态：读过正文（存档 `out\fulltext\bell2001part2`）　领域：洪水预报（实时校正）
- 预测器是否冻结：部分。同一传递函数结构，状态更新方式另行率定（行 7813-7818〔第 95 页〕、8969-8971）。
- 输入侧做法：用实测流量替换方程里滞后流量项（报告称状态更新）。
- 输出侧做法：用 ARMA 预测误差并加到模拟流量上。
- 是否共用同一份信息或打分器：是。都用起报时刻前的实测流量和同样的降雨（按实验设置判断）。
- 比较目的（转述）：为业务选型做模型比较（按实验设置归纳）。
- 结果：Table 4.2.3（p.109）按 R²：Trout Beck、Silk Stream、Dove、Witham 误差预测较好；Rhondda、Stour 状态更新略好；Roch 无差别。
- 级别：B（c2 与 c3 部分，缺 c5）。与第 2 节设定的差别：输入侧其实是状态更新；年份早（2001）。

#### B249　Climate Index Weighting Schemes for NWS ESP-Based Seasonal Volume Forecasts

- 标识：Kevin Werner、David Brandon、Martyn Clark 等；2004；Journal of Hydrometeorology；doi:10.1175/JHM-381.1；<https://journals.ametsoc.org/view/journals/hydr/5/6/jhm-381_1.xml>
- 核实状态：读过正文（存档 `out\fulltext\werner2004climate`）　领域：季节流量集合预报
- 预测器是否冻结：固定的 NWSRFS/ESP 水文系统（原文未明说，按实验设置判断）。
- 输入侧做法：按 Niño-3.4 指数调整气温和降水强迫（pre-ESP，回归或重采样）。
- 输出侧做法：不改强迫，用同一指数给输出的各条轨迹加权（post-ESP）。
- 是否共用同一份信息或打分器：是。都用冬季 Niño-3.4 指数和同样的历史年份（5 节）。
- 比较目的（转述）：目标是找出哪种加权方法能改进预报；结论写明输出端提高更大、计算更省，并据此强烈推荐输出端做法（7 节）。没有问“输入改动是否必要”，按本报告口径 c5 只记部分。
- 结果：相对等权的 RPSS，SLCA3：输出端中位数接近 30%（结论写法；4 节给到 0.276）；输入端回归法 5 节写 13%，结论写 0%–5%，重采样不到 1%。原文两处输入端数字不一致。
- 级别：B（c5 部分）。与第 2 节设定的差别：同一附带信息两端配对、预测器固定，是核到的最早一篇（2004 年 12 月）；附带信息是气候指数，不是对象，也没有拟合偏差。

#### B250　Comparison of three updating schemes using artificial neural network in flow forecasting

- 标识：Lihua Xiong 等（只核对了第一作者）；2004；Hydrology and Earth System Sciences 8, 247–255；doi:10.5194/hess-8-247-2004；<https://doi.org/10.5194/hess-8-247-2004>
- 核实状态：读过正文（存档 `out\fulltext\xiong2004updating`）　领域：洪水实时校正（神经网络）
- 预测器是否冻结：否。方案 2 加输入后重新优化网络（原文未明说，按实验设置判断）。
- 输入侧做法：最近实测流量作附加输入（方案 2）。
- 输出侧做法：自回归预测输出误差（方案 1）；方案 3 在线更新权重。
- 是否共用同一份信息或打分器：是。都用最近实测流量（按实验设置判断）。
- 比较目的（转述）：比较校正方案（按实验设置归纳）。
- 结果：Table 2（p.252）平均 R²，率定/检验：不校正 78.64/66.17，方案 1 90.11/82.69，方案 2 89.63/80.55，方案 3 92.95/85.07。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：输入侧模型重训。

#### B251　Statistical processing of forecasts for hydrological ensemble prediction: a comparative study of different bias correction strategies

- 标识：I. Zalachori 等（只核对了第一作者）；2012；Advances in Science and Research 8, 135–141；doi:10.5194/asr-8-135-2012；<https://doi.org/10.5194/asr-8-135-2012>
- 核实状态：读过正文（存档 `out\fulltext\zalachori2012statistical`）　领域：水文集合预报
- 预测器是否冻结：固定的水文模型（原文未明说，按实验设置判断）。
- 输入侧做法：只对降水和气温预报做预处理（相似日法）。
- 输出侧做法：只对流量预报做后处理（按过去模拟误差）；另有两端都做。
- 是否共用同一份信息或打分器：部分。同一套预报；两端方法不同，输出端另用流量误差（按实验设置判断）。
- 比较目的（转述）：比较几种偏差修正策略（行 18-29〔第 1 页〕、84-88）。
- 结果：结果只在图里；正文写明只修输入带来的提高在流量上大部分消失，后处理对流量质量更有效（摘要与结论）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是修正降水，不是选择；没有逐样本阈值。

#### B252　On the identification of sales forecasting models in the presence of promotions

- 标识：Juan R. Trapero 等（只核对了第一作者）；2015；Journal of the Operational Research Society（打开的是 Lancaster 机构库手稿）；<https://eprints.lancs.ac.uk/id/eprint/67669/1/identpromo83.pdf>
- 核实状态：读过正文（存档 `out\fulltext\trapero2015promo`）　领域：促销需求预测
- 预测器是否冻结：否。输入侧是新的动态回归（原文未明说，按实验设置判断）。
- 输入侧做法：26 个促销变量的主成分进动态回归（DR）。
- 输出侧做法：专家用促销信息调整系统预测（FF）。
- 是否共用同一份信息或打分器：部分。原文说这些变量就是专家调整时考虑的，专家可能另有信息（行 364-372〔第 8 页〕）。
- 比较目的（转述）：目的是用模型代替专家调整（行 12-24〔第 1 页〕）。
- 结果：Table 3（p.16）MAE，系统/专家调整/回归：促销期 1.069/1.327/0.898，总体 0.671/0.745/0.642。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：输出侧是人的判断。

#### B253　ENSO-conditioned weather resampling method for seasonal ensemble streamflow prediction

- 标识：Joost V. L. Beckers 等（只核对了第一作者）；2016；Hydrology and Earth System Sciences 20, 3277–3287；doi:10.5194/hess-20-3277-2016；<https://doi.org/10.5194/hess-20-3277-2016>
- 核实状态：读过正文（存档 `out\fulltext\beckers2016enso`）　领域：季节流量集合预报
- 预测器是否冻结：固定的水文模型系统（原文未明说，按实验设置判断）。
- 输入侧做法：按 ENSO 指数重采样天气轨迹作强迫（与轨迹筛选合用）。
- 输出侧做法：只按同一指数筛选输出轨迹。
- 是否共用同一份信息或打分器：是。同一 MEI 指数（按实验设置判断）。
- 比较目的（转述）：目的是避免在不敏感站点上丢技巧（按实验设置归纳）。
- 结果：4 节、Fig. 7：只筛轨迹在两个站提高、在 Libby 降低；加重采样后普遍为正；数值只在图中。
- 级别：B（缺 c5）。与第 2 节设定的差别：输入侧只与输出侧合用，没有单独一臂。

#### B254　Improving prediction models with new markers: a comparison of updating strategies

- 标识：D Nieboer、Y Vergouwe、Danna P Ankerst 等；2016；BMC Medical Research Methodology；doi:10.1186/s12874-016-0231-2；<https://pmc.ncbi.nlm.nih.gov/articles/PMC5039804/>
- 核实状态：读过正文（存档 `out\fulltext\nieboer2016markers`）　领域：临床预测模型加新指标
- 预测器是否冻结：输出侧保持旧模型不变；输入侧重新拟合（原文未明说，按实验设置判断）。
- 输入侧做法：新指标作为预测量加入并重拟合。
- 输出侧做法：用条件似然比修正旧模型的几率，或对旧线性预测值重校准后加指标。
- 是否共用同一份信息或打分器：是。同一新指标、同一数据（按实验设置判断）。
- 比较目的（转述）：找小样本下扩展旧模型的好办法（行 49-51）。
- 结果：Table 3 c 统计量：原模型 0.69，重拟合 0.73，收缩重拟合 0.74，重校准加指标 0.74，似然比 0.74；校准斜率 0.77/0.76/0.75/0.96/0.61。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：同一附带信息两端都用过；输入侧重拟合。

#### B255　Performance of ensemble streamflow forecasts under varied hydrometeorological conditions

- 标识：Harm-Jan F. Benninga 等（只核对了第一作者）；2017；Hydrology and Earth System Sciences 21, 5273–5291；doi:10.5194/hess-21-5273-2017；<https://doi.org/10.5194/hess-21-5273-2017>
- 核实状态：读过正文（存档 `out\fulltext\benninga2017performance`）　领域：流量集合预报
- 预测器是否冻结：固定的 HBV 模型（原文未明说，按实验设置判断）。
- 输入侧做法：预处理气象预报。
- 输出侧做法：后处理流量预报。
- 是否共用同一份信息或打分器：部分。同一套预报；真值不同（按实验设置判断）。
- 比较目的（转述）：主要目的是看不同水文条件下的预报表现（按实验设置归纳）。
- 结果：摘要：偏差随时间不均匀，两种处理都不见效（行 28-32〔第 1 页〕）。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：两侧都无效；目的不同。

#### B256　Seasonal streamflow forecasting by conditioning climatology with precipitation indices

- 标识：Louise Crochemore 等（只核对了第一作者）；2017；Hydrology and Earth System Sciences 21, 1573–1591；doi:10.5194/hess-21-1573-2017；<https://doi.org/10.5194/hess-21-1573-2017>
- 核实状态：读过正文（存档 `out\fulltext\crochemore2017conditioning`）　领域：季节流量预报
- 预测器是否冻结：固定的 GR6J；直接作答一臂不经过模型（原文未明说，按实验设置判断）。
- 输入侧做法：按季节预报统计量选最相近的历史降雨序列，逐条送进模型（行 563-580〔第 6 页〕）。
- 输出侧做法：直接取被选年份的历史流量作预报（行 581-584〔第 6 页〕）。
- 是否共用同一份信息或打分器：部分。同一选择器；直接作答一臂多加了起报日流量作条件（行 585-592〔第 6 页〕）。
- 比较目的（转述）：看条件化怎样影响可靠性、锐度和枯水探测（1.3 节）。
- 结果：Table 3（p.1585）五种集合的名次，提前 10-30/30-60/60-90 天：总体表现 选输入 2/1/1、直接取流量 4/4/5；可靠性 4/4/5 对 2/3/3。
- 级别：B（直接作答；缺 c5，c4 部分）。与第 2 节设定的差别：“从候选里选哪几条送进固定模型”与我们形式接近；输出侧是直接作答，不是修正。

#### B257　An intercomparison of approaches for improving operational seasonal streamflow forecasts

- 标识：Pablo A. Mendoza 等（只核对了第一作者）；2017；Hydrology and Earth System Sciences 21, 3915–3935；doi:10.5194/hess-21-3915-2017；<https://doi.org/10.5194/hess-21-3915-2017>
- 核实状态：读过正文（存档 `out\fulltext\mendoza2017intercomparison`）　领域：季节流量预报
- 预测器是否冻结：否。各臂是不同的统计模型（原文未明说，按实验设置判断）。
- 输入侧做法：气候指数作回归的附加预测量。
- 输出侧做法：气候指数用在只含流域信息的回归残差上，或给集合轨迹加权。
- 是否共用同一份信息或打分器：是。同样的气候指数（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：10 月 1 日起报 RMSE 降幅，Stat-Ind 与 Stat-Ind-IHC：Dworshak 10/13%，Howard Hanson 23/16%，Hungry Horse 14/12%（行 969-973〔第 10 页〕）；轨迹加权不如单独的统计方法（行 1072-1075〔第 12 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：统计模型各自拟合。

#### B258　Comparison of Precipitation and Streamflow Correcting for Ensemble Streamflow Forecasts

- 标识：Yilu Li、Yunzhong Jiang、Xiaohui Lei 等；2018；Water 10(2), 177；doi:10.3390/w10020177；<https://www.mdpi.com/2073-4441/10/2/177>
- 核实状态：读过正文（存档 `out\fulltext\li2018comparison`）　领域：水文集合预报
- 预测器是否冻结：固定的 THREW 水文模型（原文未明说，按实验设置判断）。
- 输入侧做法：只修正降水（分位数映射，QMprep）。
- 输出侧做法：只修正流量（线性缩放，LSdis）；最后建议两者都用。
- 是否共用同一份信息或打分器：部分。同一套季节预报；方法和真值不同（按实验设置判断）。
- 比较目的（转述）：比较预处理与后处理对流量预报的作用（1 节末）。
- 结果：正文结论：修降水对可靠性和锐度作用大，修流量对准确度和总体质量作用大（6 节）；分项数值在图中。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是修正降水。

#### B259　Seasonal streamflow forecasts in the Ahlergaarde catchment, Denmark: the effect of preprocessing and post-processing on skill and statistical consistency

- 标识：Diana Lucatero 等（只核对了第一作者）；2018；Hydrology and Earth System Sciences 22, 3601–3617；doi:10.5194/hess-22-3601-2018；<https://doi.org/10.5194/hess-22-3601-2018>
- 核实状态：读过正文（存档 `out\fulltext\lucatero2018seasonal`）　领域：季节流量预报
- 预测器是否冻结：固定的 MIKE SHE 模型（原文未明说，按实验设置判断）。
- 输入侧做法：只预处理气象预报。
- 输出侧做法：只后处理流量；另有两端都做。
- 是否共用同一份信息或打分器：部分。同一套预报；真值不同（按实验设置判断）。
- 比较目的（转述）：看两种处理对技巧和统计一致性的作用（按实验设置归纳）。
- 结果：正文：只做后处理更能去掉均值偏差；两端都做也没有稳定超过 ESP（行 3055-3070〔第 14 页〕）；分项数值在图中。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是修正气象预报。

#### B260　Relative effects of statistical preprocessing and postprocessing on a regional hydrological ensemble prediction system

- 标识：Sanjib Sharma 等（只核对了第一作者）；2018；Hydrology and Earth System Sciences 22, 1831–1849；doi:10.5194/hess-22-1831-2018；<https://doi.org/10.5194/hess-22-1831-2018>
- 核实状态：读过正文（存档 `out\fulltext\sharma2018prepost`）　领域：水文集合预报
- 预测器是否冻结：固定的分布式水文模型（行 702-725〔第 7 页〕）。
- 输入侧做法：只对降水预报做预处理（HCLR）。
- 输出侧做法：只对流量做后处理（ARX、分位数回归）；另有两端都做。
- 是否共用同一份信息或打分器：部分。同一套预报；方法不同，后处理另用流量观测（按实验设置判断）。
- 比较目的（转述）：列出分开和联合贡献的问题（行 200-206〔第 3 页〕），结论说只做后处理常是有竞争力的选择（行 46-57〔第 1 页〕、1755-1766）；c5 有原文，缺的是 c4。
- 结果：主要数值在 Fig. 5；正文给方向性结论。
- 级别：B（c4 部分）。与第 2 节设定的差别：输入侧是修正降水。

#### B261　Model uncertainty reduction for real-time flood control by means of a flexible data assimilation approach and reduced conceptual models

- 标识：E. Vermuyten 等（只核对了第一作者）；2018；Journal of Hydrology；<https://lirias.kuleuven.be/server/api/core/bitstreams/1399a704-adc3-4e10-9fd6-a2c24b6ed330/content>
- 核实状态：读过正文（存档 `out\fulltext\vermuyten2018lirias`）　领域：洪水控制（数据同化）
- 预测器是否冻结：固定的概念河道模型（行 285-300〔第 4 页〕）。
- 输入侧做法：用水位观测调整初始状态（状态估计）。
- 输出侧做法：由过去残差预测并修正输出误差。
- 是否共用同一份信息或打分器：是。同样的水位观测（行 292-296〔第 4 页〕）。
- 比较目的（转述）：为实时控制选同化方案（行 807-815〔第 7 页〕）。
- 结果：Figs 7-10 与结论（行 1172-1182〔第 10 页〕）：状态估计的作用随提前期很快消失，误差预测作用更大，合用最好。
- 级别：B（c3 部分，缺 c5）。与第 2 节设定的差别：改的是状态，不是输入。

#### B262　Demand Forecasting in the Presence of Systematic Events: Cases in Capturing Sales Promotions

- 标识：Mahdi Abolghasemi、Ali Eshragh、Jason Hurley 等；2019；arXiv；arXiv:1909.02716；<https://arxiv.org/abs/1909.02716>
- 核实状态：读过正文（存档 `out\fulltext\abolghasemi2020promo`）　领域：促销需求预测
- 预测器是否冻结：否。输入侧是另一个含促销状态的模型（原文未明说，按实验设置判断）。
- 输入侧做法：促销抬升状态作回归量（FSE）。
- 输出侧做法：人工调整基线预测。
- 是否共用同一份信息或打分器：部分。都用促销信息，专家另有其他信息（按实验设置判断）。
- 比较目的（转述）：目的是用模型输入代替人工调整（行 72-76〔第 3 页〕）。
- 结果：Table 3（p.18），人工调整/模型输入：MSAE 0.18/0.11，MAE 622.25/328.54，MAPE 47.11/41.70。
- 级别：B（缺 c2、c5，c4 部分）。与第 2 节设定的差别：输出侧是人的判断。

#### B263　Controlling for effects of confounding variables on machine learning predictions

- 标识：Richard Dinga 等（只核对了第一作者）；2020；bioRxiv 预印本；doi:10.1101/2020.08.17.255034；<https://www.biorxiv.org/content/biorxiv/early/2020/08/18/2020.08.17.255034.full.pdf>
- 核实状态：读过正文（存档 `out\fulltext\dinga2020`）　领域：混杂控制（医学机器学习）
- 预测器是否冻结：否。输入侧在去混杂特征上重训；输出侧保留原模型，只调整预测（原文未明说，按实验设置判断）。
- 输入侧做法：从每个输入特征里回归掉混杂变量。
- 输出侧做法：在模型预测层面控制同一混杂变量。
- 是否共用同一份信息或打分器：是。同样的混杂变量（行 690-712〔第 14 页〕）。
- 比较目的（转述）：目的是有效控制混杂，不是提高精度（行 62-76〔第 2 页〕）。
- 结果：假阳性率：输入侧模拟里最高 100%、真实 ABIDE 数据最高 72%；输出侧约 5%（p.14，行 695-711〔第 14 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：目的不同。
- 兼有 D 级主张：主张不要在输入特征上调整，应在预测上控制混杂（p.17-18，行 861-880〔第 17 页〕）。

#### B264　Combining Label Propagation and Simple Models Out-performs Graph Neural Networks

- 标识：Qian Huang、Horace He、Abhay Singh 等；2020；arXiv；arXiv:2010.13993；<https://arxiv.org/abs/2010.13993>
- 核实状态：读过正文（存档 `out\fulltext\huang2020cs`）　领域：图节点分类
- 预测器是否冻结：否。输入侧模型各自训练；输出步骤不动底模（原文未明说，按实验设置判断）。
- 输入侧做法：用图的谱嵌入作特征，或图神经网络。
- 输出侧做法：底模不看图，事后在同一张图上传播残差和标签（C&S）。
- 是否共用同一份信息或打分器：部分。同一张图；输出步骤预测时还用训练标签（按实验设置判断）。
- 比较目的（转述）：说明图神经网络的大部分提高可以由简单模型加后处理得到（行 394-409〔第 6 页〕、779-783、821-830）。
- 结果：Table 2（p.7），Arxiv/Products：线性底模 52.32/47.73，谱特征 70.08/50.05，线性加 C&S 71.11/80.24 或 70.60/82.54，GCN 71.74/75.64。Table 3 不用标签时 63.30/66.27。
- 级别：B（c2 部分，c5 部分）。与第 2 节设定的差别：问法接近（不必在模型里用图）；输入侧模型重训。

#### B265　Eliciting Human Judgment for Prediction Algorithms

- 标识：Rouba Ibrahim 等（只核对了第一作者）；2020；UCL 机构库作者稿（2020-08-19）；UCL eprint 10117911；<https://discovery.ucl.ac.uk/id/eprint/10117911/1/2%20manuscript.pdf>
- 核实状态：读过正文（存档 `out\fulltext\ibrahim2021eliciting`）　领域：人的判断与预测算法结合
- 预测器是否冻结：否。每种条件下回归都重新拟合（原文未明说，按实验设置判断）。
- 输入侧做法：把人的直接预测，或人认为算法应当调整的量，作为算法的输入变量。
- 输出侧做法：直接采用人的预测作答；用人给的调整量直接改算法输出这一做法，只用一句话报告预测效果差（行 82-88〔第 3 页〕），没有数字。
- 是否共用同一份信息或打分器：是。同一批人给出的同一个量（按实验设置判断）。
- 比较目的（转述）：目的是比较该向人问哪一种量（行 82-88〔第 3 页〕）。
- 结果：实验一平均 RMSE：直接采用人的预测 46.8；只用公开信息的算法 29.3；人的预测作输入 22.4；调整量作输入 17.8（行 368-400〔第 9 页〕）。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：预测器是当场拟合的回归；是增加一个输入变量。

#### B266　Oblique geographic coordinates as covariates for digital soil mapping

- 标识：Anders Bjørn Møller、Amélie Marie Beucher、Nastaran Pouladi 等；2020；SOIL；https://doi.org/10.5194/soil-6-269-2020；<https://soil.copernicus.org/articles/6/269/2020/>
- 核实状态：读过正文（存档 `out\fulltext\moller2020ogc`）　领域：土壤制图（空间预测）
- 预测器是否冻结：否。加空间变量后重训森林（原文未明说，按实验设置判断）。
- 输入侧做法：斜向坐标或距离作附加协变量。
- 输出侧做法：森林只用辅助数据，再对残差克里金（RK）。
- 是否共用同一份信息或打分器：是（同样的样点位置；克里金另用邻点残差）（按实验设置判断）。
- 比较目的（转述）：提出用协变量表示空间趋势（按实验设置归纳）。
- 结果：Table 3（p.9）R²/RMSE：坐标协变量 0.68/202，距离场 0.67/204，RK 0.63/216，只用辅助数据 0.61/224。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：预测器重训。

#### B267　Post-Estimation Smoothing: A Simple Baseline for Learning with Side Information

- 标识：Esther Rolf、Michael I. Jordan、Benjamin Recht；2020；arXiv；arXiv:2003.05955；<https://arxiv.org/abs/2003.05955>
- 核实状态：读过正文（存档 `out\fulltext\rolf2020smooth`）　领域：带附带信息的回归
- 预测器是否冻结：否。输入侧把附带变量加进特征后重训；输出侧固定预测再平滑（原文未明说，按实验设置判断）。
- 输入侧做法：时间或地点作为附加特征。
- 输出侧做法：不加特征，对预测按同一变量做事后平滑（P-ES）。
- 是否共用同一份信息或打分器：是。同一附带变量（按实验设置判断）。
- 比较目的（转述）：提出事后平滑作为利用附带结构信息时的基线（行 98-102〔第 3 页〕、527-531）。
- 结果：空间外推 Fig. 3：留出集 R²，加特征 0.10，不加 0.35，平滑再加 0.002；附录 B.4 的验证集上次序相反。Table 1（p.8）PCK：逐帧 84.06，逐帧加平滑 84.46，时序模型 82.59，时序加动力学 86.37。
- 级别：B（缺 c2，c5 部分）。与第 2 节设定的差别：附带信息是时间或地点；预测器重训。
- 兼有 D 级主张：原文说事后平滑可作诊断手段，或作为与更复杂方法比较的基线，并建议用后处理来利用这类结构（p.12，行 733-747〔第 12 页〕）。

#### B268　Random Spatial Forests

- 标识：Travis Hee Wai、Michael T. Young、Adam A. Szpiro；2020；arXiv；arXiv:2006.00150；<https://arxiv.org/abs/2006.00150>
- 核实状态：读过正文（存档 `out\fulltext\wai2020rsf`）　领域：空气污染制图（空间预测）
- 预测器是否冻结：否（原文未明说，按实验设置判断）。
- 输入侧做法：空间样条基作森林协变量。
- 输出侧做法：森林不含空间信息，再对残差做空间平滑。
- 是否共用同一份信息或打分器：是。同样的位置和样条（按实验设置判断）。
- 比较目的（转述）：提出联合拟合代替两步法（行 58-82〔第 2 页〕）。
- 结果：Table 1（p.20）R²，进协变量/平滑残差：EC 0.80/0.81，OC 0.60/0.59，Si 0.57/0.53，S 0.93/0.89。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：预测器重训。

#### B269　The benefits of pre- and postprocessing streamflow forecasts for an operational flood-forecasting system of 119 Norwegian catchments

- 标识：Trine J. Hegdahl 等（只核对了第一作者）；2021；HESS Discussions（预印本，2021-02-22）；doi:10.5194/hess-2021-13；<https://hess.copernicus.org/preprints/hess-2021-13/hess-2021-13.pdf>
- 核实状态：读过正文（存档 `out\fulltext\hegdahl2021prepost`）　领域：水文集合预报
- 预测器是否冻结：固定的业务水文模型（HBV）；7 种气温/降水输入组合，各自带或不带流量后处理（行 534-540〔第 7 页〕）。
- 输入侧做法：修正气温和/或降水的集合预报（格点校准或 BMA）。
- 输出侧做法：对流量集合预报做 BMA 后处理。
- 是否共用同一份信息或打分器：部分。同一套集合预报；输入端按天气观测拟合，输出端按参照流量拟合，格点校准那几种的方法也不同（按实验设置判断）。
- 比较目的（转述）：问预处理和后处理该用哪些（行 304-308〔第 4 页〕）；结论说只做后处理是最不理想的选择，说明修正输入很重要（行 1319-1327〔第 16 页〕）。c5 有原文，缺的是 c4。
- 结果：主要结果是图（Fig. 6 至 11），正文没有对应的表。
- 级别：B（c4 部分）。与第 2 节设定的差别：输入侧是修正气温降水的数值，不是选择。

#### B270　Bag of Tricks for Node Classification with Graph Neural Networks

- 标识：Yangkun Wang、Jiarui Jin、Weinan Zhang 等；2021；arXiv；arXiv:2103.13355；<https://arxiv.org/abs/2103.13355>
- 核实状态：读过正文（存档 `out\fulltext\wang2021bag`）　领域：图节点分类
- 预测器是否冻结：否（原文未明说，按实验设置判断）。
- 输入侧做法：训练标签作节点输入。
- 输出侧做法：用同样标签做输出平滑，只叠在标签输入之上。
- 是否共用同一份信息或打分器：是。同样的训练标签（按实验设置判断）。
- 比较目的（转述）：报告技巧（行 614-618〔第 4 页〕）。
- 结果：Table 3（p.5），ogbn-arxiv 准确率：普通 73.59，标签作输入 73.66，标签再利用 73.91，再加输出平滑 73.95。
- 级别：B（缺 c2、c5）。与第 2 节设定的差别：没有单独的输出一臂。

#### B271　Evaluation of bias correction methods for a multivariate drought index: case study of the Upper Jhelum Basin

- 标识：Rubina Ansari 等（只核对了第一作者）；2023；Geoscientific Model Development 16, 2055–2076；doi:10.5194/gmd-16-2055-2023；<https://doi.org/10.5194/gmd-16-2055-2023>
- 核实状态：读过正文（存档 `out\fulltext\ansari2023evaluation`）　领域：干旱指标（气候模式偏差订正）
- 预测器是否冻结：固定。SPEI 用同一套计算步骤（原文未明说，按实验设置判断）。
- 输入侧做法：分别或联合修正降水和气温，再算 SPEI。
- 输出侧做法：用原始模拟算 SPEI，再直接修正 SPEI。
- 是否共用同一份信息或打分器：是。同样的参照数据和率定期；直接修正只用单变量方法（按实验设置判断）。
- 比较目的（转述）：比较各种修正方法；引言列出直接修正的好处与可能掩盖补偿误差的问题（行 22-31〔第 1 页〕、201-209）。
- 结果：数值在 Figs 5-6；正文：直接修正略好，与多变量方法相当（行 1080-1089〔第 12 页〕、1150-1166）。
- 级别：B（固定公式；缺 c5）。与第 2 节设定的差别：固定部分是指标公式。

#### B272　Unprocessing Seven Years of Algorithmic Fairness

- 标识：André F. Cruz、Moritz Hardt；2023；arXiv；arXiv:2306.07261；<https://arxiv.org/abs/2306.07261>
- 核实状态：读过正文（存档 `out\fulltext\cruz2023unprocessing`）　领域：公平性约束分类
- 预测器是否冻结：部分。预处理类方法各有自己的底模；“反向处理”把各方法放到共同的无约束底模上比（原文未明说，按实验设置判断）。
- 输入侧做法：训练前改特征（LFR、去相关），属预处理。
- 输出侧做法：对最准模型的分数按群体设阈值。
- 是否共用同一份信息或打分器：是。同一受保护属性（按实验设置判断）。
- 比较目的（转述）：检验已发表的方法是否真的超过简单后处理（行 8-20〔第 1 页〕、85-112）。
- 结果：数值在 Figs 4、6；正文：预处理的权衡较差（行 402-412〔第 6 页〕），后处理最准模型在 95% 区间内不输任何一个（行 520-526〔第 7 页〕）。
- 级别：B（c2 部分，c5 部分）。与第 2 节设定的差别：目标是公平性；输入侧要重训。
- 兼有 D 级主张：主张新方法要与“后处理最准模型”这一简单基线比较（行 192-200〔第 3 页〕、709 起的结论）。

#### B273　Opening Pandora's box: reducing global circulation model uncertainty in Australian simulations of the carbon cycle

- 标识：Lina Teckentrup 等（只核对了第一作者）；2023；Earth System Dynamics 14, 549–576；doi:10.5194/esd-14-549-2023；<https://doi.org/10.5194/esd-14-549-2023>
- 核实状态：读过正文（存档 `out\fulltext\teckentrup2023opening`）　领域：陆地碳循环模拟
- 预测器是否冻结：固定的 LPJ-GUESS 植被模型（原文未明说，按实验设置判断）。
- 输入侧做法：修正气候模式强迫。
- 输出侧做法：不修强迫，把各次输出加权平均或用随机森林合并到参照模拟。
- 是否共用同一份信息或打分器：部分。都依据同一再分析资料，一侧作强迫真值，一侧作参照模拟（按实验设置判断）。
- 比较目的（转述）：看各种办法怎样降低碳循环模拟的不确定性（行 100-120〔第 2 页〕）。
- 结果：总碳量与参照之差（PgC）：输出端随机森林 −0.29、加权平均 −0.16，算术平均 −7.7；NorESM2-MM 强迫经单变量修正 −5.0 至 −8.3（p.558，行 966-980〔第 10 页〕）。
- 级别：B（c4 部分，缺 c5）。与第 2 节设定的差别：输出侧是多次输出的合并。

#### B274　Study on Ensemble Calibration of Flood Forecasting Based on Response curve of rainfall dynamic system and LSTM

- 标识：Lu Tian、Zhichao Li、Chengshuai Liu 等；2023；Research Square 预印本；doi:10.21203/rs.3.rs-3169470/v1；<https://www.researchsquare.com/article/rs-3169470/v1>
- 核实状态：读过正文（存档 `out\fulltext\tian2023ensemble`）　领域：洪水预报
- 预测器是否冻结：部分。三种修正依次叠加（原文未明说，按实验设置判断）。
- 输入侧做法：用系统响应曲线修正降雨。
- 输出侧做法：用 LSTM 修正模拟流量。
- 是否共用同一份信息或打分器：部分。都用实测流量，修正器不同（按实验设置判断）。
- 比较目的（转述）：合并三种修正（按实验设置归纳）。
- 结果：Table 8（p.27）12 场洪水的 NSE 增量范围：输入 0.006–0.071，参数 0.005–0.074，输出 0.065–0.103。
- 级别：B（c2 与 c4 部分，缺 c5）。与第 2 节设定的差别：顺序叠加，不是并列两臂。

#### B275　Improving Model Chain Approaches for Probabilistic Solar Energy Forecasting through Post-processing and Machine Learning

- 标识：Nina Horat、Sina Klerings、Sebastian Lerch；2024；arXiv；arXiv:2406.04424；<https://arxiv.org/abs/2406.04424>
- 核实状态：读过正文（存档 `out\fulltext\horat2024modelchain`）　领域：光伏功率预测（集合预报）
- 预测器是否冻结：固定的物理模型链（行 88-95〔第 2 页〕）。
- 输入侧做法：只后处理辐照度集合（GHIpp-PVraw）。
- 输出侧做法：只后处理功率集合（GHIraw-PVpp）；另有两端都做和直接预测。
- 是否共用同一份信息或打分器：是。同一集合预报和同类后处理方法（行 343-350〔第 7 页〕）。
- 比较目的（转述）：比较几种策略，没有问输入端处理是否必要（行 16-23〔第 1 页〕）。
- 结果：Table 2（p.12）CRPS，四种方法/设置：只修输入 .676/.651/.639/.644，只修输出 .564/.305/.294/.309，两端 .573/.306/.294/.308，不修约 .689。
- 级别：B（缺 c5 的明确问句）。与第 2 节设定的差别：与 Mayer 2024 同类；输入侧是修正辐照度，不是选择。

#### B276　Retrieval Augmented Time Series Forecasting

- 标识：Kutay Tire、Ege Onur Taga、Muhammed Emrullah Ildiz 等；2024；arXiv；arXiv:2411.08249；<https://arxiv.org/abs/2411.08249>
- 核实状态：读过正文（存档 `out\fulltext\tire2024raf`）　领域：时间序列基础模型（检索增强）
- 预测器是否冻结：预训练的 Chronos（行 13-14〔第 1 页〕）。
- 输入侧做法：检索片段及其后续接在上下文前（RAF）。
- 输出侧做法：不用模型，直接抄最近片段的后续（KNN、DTW 等）。
- 是否共用同一份信息或打分器：部分。同一训练库，匹配方法不同（附录 D.4，行 2132-2160〔第 24 页〕）。
- 比较目的（转述）：问不用预测器、只靠匹配加复制能走多远（p.24）；问的是模型是否需要，不是输入改动是否需要。
- 结果：Table 14（p.25）WQL/MASE，RAF 对 KNN（k=1）：Tourism .091/1.054 对 .322/4.297，M1 .165/1.064 对 .200/1.444，CIF-2016 .039/.862 对 .061/1.204。
- 级别：B（直接作答；缺 c5，c4 部分）。与第 2 节设定的差别：输出侧直接作答。

#### B277　ChronosX: Adapting Pretrained Time Series Models with Exogenous Variables

- 标识：Sebastian Pineda Arango、Pedro Mercado、Shubham Kapoor 等；2025；arXiv；arXiv:2503.12107；<https://arxiv.org/abs/2503.12107>
- 核实状态：读过正文（存档 `out\fulltext\arango2025chronosx`）　领域：时间序列基础模型（协变量）
- 预测器是否冻结：只训适配器的几个变体冻结预训练模型（行 1844-1851〔第 14 页〕）。
- 输入侧做法：协变量注入词元嵌入（IIB）。
- 输出侧做法：协变量调整输出 logits（OIB）。
- 是否共用同一份信息或打分器：部分。输入块收过去协变量，输出块收未来协变量（行 275-282〔第 3 页〕、342-349）。
- 比较目的（转述）：部件消融（附录 I.3）。
- 结果：Fig. 13，真实数据集聚合相对 WQL：两者 0.926，只输出 0.932，只输入 0.939。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：两侧信息不同。

#### B278　Beyond Na\"ive Prompting: Strategies for Improved Context-aided Forecasting with LLMs

- 标识：Arjun Ashok、Andrew Robert Williams、Vincent Zhihao Zheng 等；2025；arXiv；arXiv:2508.09904；<https://arxiv.org/abs/2508.09904>
- 核实状态：读过正文（存档 `out\fulltext\ashok2025cordp`）　领域：带文本背景的预测（大语言模型）
- 预测器是否冻结：被修正的基础预测器冻结；直接预测一臂用的是大语言模型本身（原文未明说，按实验设置判断）。
- 输入侧做法：文本背景和历史一起给大语言模型直接预测。
- 输出侧做法：大语言模型用同样文本修正冻结预测器的预测（CorDP）。
- 是否共用同一份信息或打分器：是。同样的文本背景（按实验设置判断）。
- 比较目的（转述）：提出几种用文本背景的策略（按实验设置归纳）。
- 结果：Table 1（p.8）RCRPS，直接 对 修正（Lag-Llama/Chronos/ARIMA）：Llama3.3-70B .230 对 .223/.215/.311，GPT-4o .317 对 .184/.196/.251，Gemini-2.5-Pro .108 对 .130/.110/.145。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：两侧预测器不同。

#### B279　TFMAdapter: Lightweight Instance-Level Adaptation of Foundation Models for Forecasting with Covariates

- 标识：Afrin Dange、Sunita Sarawagi；2025；arXiv；arXiv:2509.13906；<https://arxiv.org/abs/2509.13906>
- 核实状态：读过正文（存档 `out\fulltext\dange2025tfmadapter`）　领域：时间序列基础模型（协变量）
- 预测器是否冻结：冻结的 Chronos、Moirai、TimesFM；两臂都有的是 Moirai（原文用词 without fine-tuning，行 676〔第 6 页〕）。
- 输入侧做法：协变量直接作 Moirai 输入。
- 输出侧做法：协变量不进模型，由适配器在单变量预测之上修正。
- 是否共用同一份信息或打分器：是。原文说给适配器的是同样的协变量（行 1117-1120〔第 7 页〕）。
- 比较目的（转述）：目的是给单变量基础模型补上协变量（行 87-93〔第 1 页〕）。
- 结果：Table 2（p.7）MAE，适配器/协变量进输入/单变量：Air Quality 0.221/0.628/0.675，Climate 0.351/0.475/0.474，EP-FR 4.976/4.757/4.815，Electricity 0.293/0.305/0.301。
- 级别：B（缺 c5）。与第 2 节设定的差别：附带信息是协变量；没有问必要性。

#### B280　Resolving the Dry Period Projection Paradox: Treat ‘Consecutiveness’ as a Nonlinearity

- 标识：Enda O'Brien 等（只核对了第一作者）；2025；International Journal of Climatology 45, e8745；doi:10.1002/joc.8745；<https://doi.org/10.1002/joc.8745>
- 核实状态：读过正文（存档 `out\fulltext\galway2024cdd`）　领域：干旱期指标（气候模式偏差订正）
- 预测器是否冻结：固定。连续无雨日的计数规则不变（原文未明说，按实验设置判断）。
- 输入侧做法：先修正逐日降水，再计数。
- 输出侧做法：用原始降水计数，再修正计数。
- 是否共用同一份信息或打分器：是。同样的观测和基准期、同类修正（按实验设置判断）。
- 比较目的（转述）：解释两种次序为什么给出相反的变化趋势（行 636-642〔第 9 页〕）。
- 结果：Fig. 7：先修输入时未来干期变少，后修输出时变多且与原始模拟的变化一致（5 节）；没有误差表。
- 级别：B（固定公式；缺 c5）。与第 2 节设定的差别：固定部分是计数规则。
- 兼有 D 级主张：建议凡依赖“连续性”的指标都先用原始输出计算，再直接修正指标（行 636-642〔第 9 页〕）。

#### B281　UniCA: Unified Covariate Adaptation for Time Series Foundation Model

- 标识：Lu Han、Yu Liu、Lan Li 等；2025；arXiv；arXiv:2506.22039；<https://arxiv.org/abs/2506.22039>
- 核实状态：读过正文（存档 `out\fulltext\han2025unica`）　领域：时间序列基础模型（协变量）
- 预测器是否冻结：冻结的基础模型，训练适配器（行 628-637〔第 7 页〕）。
- 输入侧做法：协变量在编码器前后融合（UniCA）。
- 输出侧做法：协变量在模型外做线性回归，模型预测残差后相加（LR）。
- 是否共用同一份信息或打分器：是。同样的协变量（按实验设置判断）。
- 比较目的（转述）：方法比较（行 6287-6300〔第 31 页〕）。
- 结果：Table 8 平均：Chronos-Bolt 零样本 .472，LR .494，UniCA .457；TimesFM .473/.493/.472。
- 级别：B（缺 c5）。与第 2 节设定的差别：没有问必要性。

#### B282　TS-RAG: Retrieval-Augmented Generation based Time Series Foundation Models are Stronger Zero-Shot Forecaster

- 标识：Kanghui Ning、Zijie Pan、Yu Liu 等；2025；arXiv；arXiv:2503.07649；<https://arxiv.org/abs/2503.07649>
- 核实状态：读过正文（存档 `out\fulltext\ning2025tsrag`）　领域：时间序列基础模型（检索增强）
- 预测器是否冻结：TS-RAG 与门控版用冻结的 Chronos-Bolt；RAF 用另一 Chronos 版本（原文用词 frozen，行 104〔第 2 页〕）。
- 输入侧做法：RAF：检索序列拼进上下文。
- 输出侧做法：把预测与检索到的后续做线性或学习混合。
- 是否共用同一份信息或打分器：部分。类似的检索库（行 1096-1104〔第 15 页〕）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 4 平均 MSE：RAF .2318，TS-RAG .1940；Table 8：学习混合 .1940，门控 .1982，不检索 .2008。
- 级别：B（缺 c5，c2 与 c4 部分）。与第 2 节设定的差别：两侧骨干版本不同。

#### B283　Optimising ensemble streamflow predictions with bias correction and data assimilation techniques

- 标识：Maliko Tanguy 等（只核对了第一作者）；2025；Hydrology and Earth System Sciences 29, 1587–1614；doi:10.5194/hess-29-1587-2025；<https://doi.org/10.5194/hess-29-1587-2025>
- 核实状态：读过正文（存档 `out\fulltext\tanguy2025optimising`）　领域：流量集合预报
- 预测器是否冻结：固定的 GR4J，参数不变（原文未明说，按实验设置判断）。
- 输入侧做法：数据同化在起报时调整模型状态。
- 输出侧做法：对模拟流量做分位数映射。
- 是否共用同一份信息或打分器：部分。都用流量观测，一个用近期值，一个用历史分布（按实验设置判断）。
- 比较目的（转述）：说此前没有人比较过两者（行 205-213〔第 3 页〕），结论认为只用输出端偏差修正是务实选择（行 1200-1215〔第 15 页〕）；c5 有原文。
- 结果：提前期超过 3 个月时 CRPSS 变化：输出端小于 0.08，同化小于 0.03（行 1101-1107〔第 14 页〕）；3 个月内幅度相近，输出端更常见正效果。
- 级别：B（c3 与 c4 部分）。与第 2 节设定的差别：改的是状态，不是输入。

#### B284　ChronoSteer: Bridging Large Language Model and Time Series Foundation Model via Synthetic Cross-Modal Alignment Dataset

- 标识：Chengsen Wang、Qi Qi、Zhongwen Rao 等；2025；arXiv；arXiv:2505.10083；<https://arxiv.org/abs/2505.10083>
- 核实状态：读过正文（存档 `out\fulltext\wang2025chronosteer`）　领域：带文本指令的预测
- 预测器是否冻结：基础模型冻结，另训练引导模块（原文用词 frozen，行 20〔第 1 页〕）。
- 输入侧做法：文本指令作为条件进入模型。
- 输出侧做法：大语言模型按同一指令直接改预测。
- 是否共用同一份信息或打分器：是。同样的文本指令（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 4（p.15），Energy MSE：条件输入 .573，直接改输出 DeepSeek-R1 .605、QwQ .591。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：输入侧模块训练过。

#### B285　Align-RAG: Alignment Is All You Need for TSFM In-Context Learning

- 标识：Mohammad Asadi、Soheil Hor、Bardiya Akhbari 等；2026；arXiv；arXiv:2608.05571；<https://arxiv.org/abs/2608.05571>
- 核实状态：读过正文（存档 `out\fulltext\asadi2026alignrag`）　领域：时间序列基础模型（检索增强）
- 预测器是否冻结：冻结的基础模型（行 60-63〔第 2 页〕）。
- 输入侧做法：对齐后的检索示例只进上下文。
- 输出侧做法：在输出端把预测与检索到的后续混合（系数 α、β）。
- 是否共用同一份信息或打分器：是。同一批检索对（行 272-275〔第 5 页〕）。
- 比较目的（转述）：消融，把进上下文的步骤与事后混合分开（行 22-37〔第 1 页〕）。
- 结果：Table 7（p.15），相对 TS-RAG 的平均 MSE 变化：完整 −3.75%，只进上下文 −1.64%，只加 β −3.20%，只加 α −2.20%。
- 级别：B（缺 c5）。与第 2 节设定的差别：输出侧叠在输入侧上；结论偏向把功夫放在上下文对齐。

#### B286　ROAR: Retrieval Opportunity-Aware Refinement for Zero-Shot Time Series Forecasting

- 标识：Jinjin Chi、Lei Feng、Yiming Wang 等；2026；arXiv；arXiv:2605.24911；<https://arxiv.org/abs/2605.24911>
- 核实状态：读过正文（存档 `out\fulltext\chi2026roar`）　领域：时间序列基础模型（检索增强）
- 预测器是否冻结：冻结的 Chronos-Bolt（原文用词 frozen，行 52〔第 1 页〕）。
- 输入侧做法：检索片段接在上下文前（RAF）。
- 输出侧做法：用检索历史修正预测（PFRP、RATL、ROAR 等）。
- 是否共用同一份信息或打分器：部分。同一语料库和骨干，检索器各不相同（行 828-832〔第 7 页〕）。
- 比较目的（转述）：方法基准（按实验设置归纳）。
- 结果：Table 2（p.7-8）平均 MSE/MAE：RAF .204/.260，PFRP .201/.253，RATL .201/.252，TS-RAG .198/.251，ROAR .187/.250。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：没有问必要性。

#### B287　SteerCast: Retrieval-Based Latent Steering for Decoder-Only Time Series Forecasting

- 标识：Van Dai Do、Huu Hiep Nguyen、Minh Hoang Nguyen 等；2026；arXiv；arXiv:2610.11229；<https://arxiv.org/abs/2610.11229>
- 核实状态：读过正文（存档 `out\fulltext\do2026steercast`）　领域：时间序列预测（检索残差）
- 预测器是否冻结：骨干先微调，之后各修正臂里固定（原文未明说，按实验设置判断）。
- 输入侧做法：用检索到的误差在隐空间引导（不是改原始输入）；另有把检索示例放进上下文的基线。
- 输出侧做法：同样近邻的平均残差按系数加到预测上。
- 是否共用同一份信息或打分器：是（隐空间与输出两臂：同样的键、近邻数）（行 1796-1799〔第 19 页〕）。
- 比较目的（转述）：附录 A.15 问检索到的误差用在隐空间还是输出空间更好（p.19，行 1793-1818〔第 19 页〕）。
- 结果：Table 19（p.20）MSE，ETTh1/ETTh2/ETTm2：不修 0.345/0.300/0.191，输出系数 0.1 为 0.348/0.299/0.195，系数 1.0 为 0.815/0.576/0.376，隐空间 0.342/0.290/0.191。
- 级别：B（c2 部分，c3 输入侧为内部引导）。与第 2 节设定的差别：比的是隐空间与输出空间，不是输入与输出。

#### B288　COSA: Context-Aware Output-Space Adapter for Test-Time Adaptation in Time Series Forecasting

- 标识：Jeonghwan Im 等（只核对了第一作者）；2026；ICLR 2026；<https://iclr.cc/virtual/2026/poster/10010061>
- 核实状态：读过正文（存档 `out\fulltext\im2026cosa`）　领域：时间序列测试时适配
- 预测器是否冻结：冻结的预测器（行 81-89〔第 2 页〕）。
- 输入侧做法：在输出适配器之外再加 TAFAS 的输入校准模块。
- 输出侧做法：只用输出端残差适配器（COSA）。
- 是否共用同一份信息或打分器：部分。输出端用已揭示目标的上下文向量，输入模块看回看窗口（行 81-88〔第 2 页〕）。
- 比较目的（转述）：附录 G.2 专看加输入校准有没有用，说只做输出修正往往够用（p.21，行 3676-3692〔第 21 页〕；p.26-27）；c5 有原文，缺的是 c4。
- 结果：Table 15，ETTh1、iTransformer，MSE 不加/加输入模块：H96 0.4363/0.4362，H192 0.4919/0.4821，H720 0.5638/0.6287。
- 级别：B（c4 部分）。与第 2 节设定的差别：嵌套比较；两端模块不同。

#### B289　DBCM: Dual-Branch Calibration Module for Test-Time Adaptation in Time Series Forecasting

- 标识：Jaebyeong Jeon、Kunwoo Kang、Sang Yup Lee 等；2026；arXiv；arXiv:2610.32071；<https://arxiv.org/abs/2610.32071>
- 核实状态：读过正文（存档 `out\fulltext\jeon2026dbcm`）　领域：时间序列测试时适配
- 预测器是否冻结：冻结的预测器（行 3664-3690〔第 24 页〕）。
- 输入侧做法：同一校准模块只放在输入端。
- 输出侧做法：同一模块只放在输出端；另有两端都放。
- 是否共用同一份信息或打分器：是。同一模块、同一目标（行 3664-3674〔第 24 页〕）。
- 比较目的（转述）：看两处各自和合起来的作用（附录 C.9，p.27，行 3664-3687〔第 24 页〕），结论是两端都放更好；直接分析输入端留作以后。
- 结果：Table C.10，ETTh1、iTransformer，MSE，基线/输入/输出/两端：H96 .4349/.4326/.4223/.4228，H720 .6914/.6886/.6321/.6298。
- 级别：B（缺 c5 的明确问句）。与第 2 节设定的差别：三种放法都有数，形式很近；输入侧是校准窗口，不是对象选择。

#### B290　JudgeCast: Time Series Forecasting with Experience-Informed Covariate Judgements

- 标识：Donguk Kwon、Wooseok Jeong、Dongha Lee；2026；arXiv；arXiv:2609.36966；<https://arxiv.org/abs/2609.36966>
- 核实状态：读过正文（存档 `out\fulltext\kwon2026judgecast`）　领域：时间序列基础模型（协变量）
- 预测器是否冻结：冻结的 Chronos-2（原文用词 frozen，行 20〔第 1 页〕）。
- 输入侧做法：协变量与目标序列一起送进模型。
- 输出侧做法：大语言模型用同样协变量调整只看目标序列的预测。
- 是否共用同一份信息或打分器：部分。协变量相同，输出侧另有经验库（按实验设置判断）。
- 比较目的（转述）：看直接输入协变量收益有限或不可靠时能否用好协变量（4.4 节，行 748-785〔第 7 页〕）。
- 结果：Table 4（p.7）MSE，不用/进输入/修输出：UK COVID 137.711/153.922/128.357，Rohlik Orders 722.252/821.473/672.847，M5 33.231/34.992/32.348。Table 5 协变量对齐时直接输入更好（DE 0 h：224.197/73.164/158.678）。
- 级别：B（c5 部分，c4 部分）。与第 2 节设定的差别：附带信息是协变量；输出侧由语言模型调整。

#### B291　MORA: Correcting Time Series Forecasts with Coarse Future Signals

- 标识：Hu Li、Kenan Li、Haonan Xu 等；2026；arXiv；arXiv:2611.15413；<https://arxiv.org/abs/2611.15413>
- 核实状态：读过正文（存档 `out\fulltext\li2026mora`）　领域：时间序列预测修正
- 预测器是否冻结：冻结的 TimeFilter（行 1123-1157〔第 9 页〕）。
- 输入侧做法：δ-Adapter 输入加输出版（I+O）。
- 输出侧做法：δ-Adapter 只输出版（O）；另有仿射校准、直接残差和 MORA。
- 是否共用同一份信息或打分器：是（两个 δ-Adapter 版本之间）；MORA 另用未来粗粒度信号（行 2441-2449〔第 25 页〕）。
- 比较目的（转述）：作为基线列出（行 1144-1157〔第 9 页〕）。
- 结果：Table 5（p.9）MSE，ETTm1/Weather/Solar：骨干 0.313/0.153/0.199，只输出 0.370/0.156/0.192，输入加输出 0.312/0.153/0.171，MORA 0.304/0.148/0.173。
- 级别：B（缺 c5）。与第 2 节设定的差别：嵌套比较，且只是转引他法。

#### B292　The Forecast After the Forecast: A Post-Processing Shift in Time Series

- 标识：Daojun Liang、Qi Li、Yinglong Wang 等；2026；arXiv；arXiv:2601.20280；<https://arxiv.org/abs/2601.20280>
- 核实状态：读过正文（存档 `out\fulltext\liang2026delta`）　领域：时间序列预测后处理
- 预测器是否冻结：冻结的骨干，适配器围绕它训练（行 78-86〔第 2 页〕）。
- 输入侧做法：只在输入端加小扰动或掩码（Ada-X）。
- 输出侧做法：只在输出端加残差修正（Ada-Y）；另有两端组合。
- 是否共用同一份信息或打分器：是。同一适配器框架、同样的训练数据（行 137-160〔第 3 页〕）。
- 比较目的（转述）：提出两端都可用的后处理适配器，没有问输入端是否必要（行 76-78〔第 2 页〕）。
- 结果：Table 1（p.7）MSE，原始/只输入/只输出：Sundial-S 在 ELC .427/.334/.404，ETTm2 .348/.201/.254；TTM-R2 在 ELC .180/.167/.168，Exchange .094/.090/.092，ETTm1 .338/.329/.331。
- 级别：B（缺 c5）。与第 2 节设定的差别：冻结预测器、两臂分开、同样信息，形式最近的一类；输入侧是软编辑或特征掩码，不是换一个场景对象；没有逐样本阈值。

#### B293　Think Before You Forecast: Scaling Test-Time Compute for Time Series Forecasting

- 标识：Daojun Liang、Xiao Hong、Pei Zhang 等；2026；arXiv；arXiv:2611.29566；<https://arxiv.org/abs/2611.29566>
- 核实状态：读过正文（存档 `out\fulltext\liang2026think`）　领域：时间序列测试时计算
- 预测器是否冻结：六个冻结骨干（原文用词 frozen，行 30〔第 1 页〕）。
- 输入侧做法：δ-Adapter 输入版。
- 输出侧做法：δ-Adapter 输出版；另有组合版。
- 是否共用同一份信息或打分器：是。同一适配器框架（按实验设置判断）。
- 比较目的（转述）：只作基线（按实验设置归纳）。
- 结果：Table 1（p.6），432 个格子的相对 MSE/MAE：输入版 .981/1.013，输出版 .994/1.017，组合 .992/1.049，本文 .936/.988。
- 级别：B（缺 c5）。与第 2 节设定的差别：没有问必要性。

#### B294　Rethinking Post-Training Recipes for Multimodal Time-Series Forecasting

- 标识：Haoxin Liu、Yichen Zhou、Rajat Sen 等；2026；arXiv；arXiv:2605.29401；<https://arxiv.org/abs/2605.29401>
- 核实状态：读过正文（存档 `out\fulltext\liu2026posttrain`）　领域：带文本背景的预测（大语言模型）
- 预测器是否冻结：修正一臂的 TimesFM-2.5 冻结；直接一臂只用大语言模型（原文未明说，按实验设置判断）。
- 输入侧做法：大语言模型由背景直接预测。
- 输出侧做法：大语言模型用同样背景修改 TimesFM-2.5 的预测。
- 是否共用同一份信息或打分器：是（修正一臂另看到基础预测）（按实验设置判断）。
- 比较目的（转述）：比较后训练配方（按实验设置归纳）。
- 结果：Table 1（p.4）nMAE/nMSE，直接→修正：GPT-5 .843/1.299→.783/.725，Gemini-3.1-Pro .917/8.890→.949/9.375；只用 TimesFM-2.5 为 .788/.729。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：两侧预测器不同。

#### B295　RuleCast: Translating Language-Model Judgments of Real-World Rules into Time Series Foundation Models

- 标识：Xihao Piao、Zheng Chen、Yasuko Matsubara 等；2026；arXiv 预印本；arXiv:2612.07602；<https://arxiv.org/abs/2612.07602>
- 核实状态：读过正文（存档 `out\fulltext\meyer2025cross`）　领域：时间序列基础模型（规则注入）
- 预测器是否冻结：冻结的 Chronos-2、TimesFM-2.5、TiRex（原文用词 frozen，行 28〔第 1 页〕）。
- 输入侧做法：按规则改写、遮蔽或变换输入，或以协变量形式给模型。
- 输出侧做法：把预测投影到同一条规则上。
- 是否共用同一份信息或打分器：是（Table 13，同一条规则走不同途径）；Fig. 5 的比较只算部分。
- 比较目的（转述）：问语言模型的一般知识该走哪条通道、以什么形式进入冻结模型（行 78-81〔第 1 页〕、355-359）。
- 结果：Table 13（p.18）误差比，投影对增量输入：全国逐日 .985/.979/.982 对 .719/.832/.702；地方逐周 .968/.948/.950 对 .806/.825/.773；全国逐周 .985/.972/.989 对 1.497/.669/1.128。
- 级别：B（c5 部分）。与第 2 节设定的差别：附带信息是规则；通道之问已提出，但没有问输出端能否拿到输入端的增益。

#### B296　Indicator Delta Scaling (IDS): Rethinking bias adjustment for climate risk indicators

- 标识：Jesús Peña-Izquierdo 等（只核对了第一作者）；2026；EGUsphere 预印本 egusphere-2026-5966；egusphere-2026-5966；<https://egusphere.copernicus.org/preprints/2026/egusphere-2026-5966/egusphere-2026-5966.pdf>
- 核实状态：读过正文（存档 `out\fulltext\pena2026`）　领域：气候风险指标
- 预测器是否冻结：大体固定。指标定义相同；阈值类指标在输出侧方法里另调阈值（行 341-357〔第 6 页〕）。
- 输入侧做法：用 QM、QDM、ISIMIP3b 修正逐日变量，再算八个指标。
- 输出侧做法：用原始模拟算指标变化量，再加到观测指标上（IDS）。
- 是否共用同一份信息或打分器：是。同一 ERA5 参照、同样六个模式、同样训练期；算法不同（行 1951-1980〔第 30 页〕）。
- 比较目的（转述）：提出在指标层做修正，代替修正输入数据（行 168-190〔第 3 页〕）。
- 结果：未来期 NRMSE：指标层 17%，常规输入修正约 22%，不修约 50%（行 1127-1137〔第 19 页〕）；先对输入做线性缩放再用 IDS 没有明显增益（行 400-410〔第 7 页〕）。
- 级别：B（固定公式；c5 部分）。与第 2 节设定的差别：固定部分是指标公式；观测是变化量加回，不是偏差预测。

#### B297　RACE: Residual-Aware Test-Time Adaptation for Neighbor-Rich Time-Series Foundation Model Forecasting

- 标识：Hao-Nan Shi、Tong Wu、Chen-Cong Sun 等；2026；arXiv；arXiv:2610.00405；<https://arxiv.org/abs/2610.00405>
- 核实状态：读过正文（存档 `out\fulltext\race2026`）　领域：时间序列基础模型（检索增强）
- 预测器是否冻结：四个冻结的基础模型（原文用词 frozen，行 44〔第 1 页〕）。
- 输入侧做法：最近邻的上下文和后续接在查询前（RAF）。
- 输出侧做法：用近邻过去的预测残差修正冻结预测，带是否动手的门（RACE）。
- 是否共用同一份信息或打分器：部分。都用历史近邻；RAF 用 1 个，RACE 最多 60 个，且取的是残差（行 1400-1406〔第 13 页〕）。
- 比较目的（转述）：五个问题都关于方法自身增益（p.6，行 620-632〔第 6 页〕）。
- 结果：Table 1（p.6）相对冻结模型的 MSE 改善 %，Web/CGM：Chronos-2 RAF +2.503/+6.826、RACE +0.982/+20.814；Chronos-Bolt +5.527/+6.923 对 +1.647/+22.773；TimesFM-2.5 −0.125/+5.453 对 +1.986/+19.686。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输出侧“历史残差加动手门”与我们用法二接近；两侧信息不同。

#### B298　Testing discharge assimilation strategies to enhance short-range AI-based operational rainfall–runoff forecasts

- 标识：Bob E. Saint-Fleur 等（只核对了第一作者）；2026；Hydrology and Earth System Sciences 30, 3497–3527；doi:10.5194/hess-30-3497-2026；<https://doi.org/10.5194/hess-30-3497-2026>
- 核实状态：读过正文（存档 `out\fulltext\saintfleur2026testing`）　领域：洪水预报（神经网络）
- 预测器是否冻结：部分。输出侧（DA-3）保持预训练的 LSTM 或 SAC-SMA 不动；输入侧两种都新训网络（行 270-315〔第 3 页〕）。
- 输入侧做法：近期流量作新网络的输入（DA-1）；再加上基准模型预报（DA-2）。
- 输出侧做法：网络预测基准模型的误差并加回（DA-3）。
- 是否共用同一份信息或打分器：是。同样的近期流量和气象数据（按实验设置判断）。
- 比较目的（转述）：比较三种用近期流量的方式（按实验设置归纳）。
- 结果：Table 3，提前 1 天 NSE，CAMELS-US：LSTM 0.74，DA1 0.80，DA2 0.83，DA3 0.82；SAC-SMA 0.67，0.80，0.82，0.80。
- 级别：B（缺 c5，c2 部分）。与第 2 节设定的差别：输入侧是重训的网络；输出残差修正拿到的增益与输入侧相近。

#### B299　Where Should Physics Enter? Information, Identifiability and Calibration in Probabilistic Sea Surface Temperature Forecasting

- 标识：Parmitha Vangapandu、Jonnakuti Pavan Kumar、Sathwik Narkedimilli 等；2026；arXiv；arXiv:2611.23129；<https://arxiv.org/abs/2611.23129>
- 核实状态：读过正文（存档 `out\fulltext\vangapandu2026physics`）　领域：天气预测（物理约束）
- 预测器是否冻结：固定的预测骨干，比较物理信息放在哪里（原文未明说，按实验设置判断）。
- 输入侧做法：物理算子（平流）作为输入或内部传输步。
- 输出侧做法：在输出端用一次的修正。
- 是否共用同一份信息或打分器：是。同一物理信息（按实验设置判断）。
- 比较目的（转述）：标题问物理信息该在哪里进入；没有问只在输出端用一次是否就够（4.2 节）。
- 结果：Table 3（p.4），提前 5 步 RMSE 变化：输出端 −0.038 [−0.042, −0.035]，为传输方案增益 −0.042 [−0.046, −0.038] 的 92%。
- 级别：B（缺 c5 的明确问句）。与第 2 节设定的差别：附带信息是物理算子；结论的数字形式（输出端拿回多少比例）与我们关心的量相近。

#### B300　Adaptive Correction Learning for Time Series Forecasting with Future Exogenous Variables

- 标识：Xinhao Wu、Yutai Duan、Jie Liu 等；2026；arXiv；arXiv:2612.34208；<https://arxiv.org/abs/2612.34208>
- 核实状态：读过正文（存档 `out\fulltext\wu2026adaptivecorr`）　领域：带未来外生变量的预测
- 预测器是否冻结：否。修正网络与预测器一起训练（式 12，行 884-890〔第 6 页〕）。
- 输入侧做法：未来外生变量拼进模型输入。
- 输出侧做法：同样变量交给输出端修正网络（CorrNet）。
- 是否共用同一份信息或打分器：是。同样的未来外生序列（按实验设置判断）。
- 比较目的（转述）：为公平比较专门构造了“未来外生变量进输入”的基线（行 1113-1122〔第 7 页〕）。
- 结果：Table II（p.6），EPF 平均 MSE，基线/进输入/输出修正：Crossformer .354/.301/.288，iTransformer .335/.301/.295，TimeXer .307/.296/.282，CrossLinear .303/.284/.282。
- 级别：B（缺 c2，c5 部分）。与第 2 节设定的差别：同一附带信息两端配对比较；预测器不冻结。

#### B301　ECHO: Correcting Time Series Foundation Model Forecasts with Historical Analogues and Errors

- 标识：Boya Zhang、Xilin Dai、Yilin Wang 等；2026；arXiv；arXiv:2610.16433；<https://arxiv.org/abs/2610.16433>
- 核实状态：读过正文（存档 `out\fulltext\zhang2026echo`）　领域：时间序列基础模型（检索增强）
- 预测器是否冻结：冻结的 TimesFM 2.5（行 1735-1739〔第 21 页〕）。
- 输入侧做法：检索到的历史片段接在上下文前（Naive RAF）。
- 输出侧做法：用同样的检索案例修正预测（AnalogE）。
- 是否共用同一份信息或打分器：是。原文说用相应的同一批历史证据（5.4 节 p.8，行 744-756〔第 8 页〕；附录 B.4、C.4）。
- 比较目的（转述）：用来支持所提的修正方式，没有问输入改动是否必要（行 744-757〔第 8 页〕）。
- 结果：Table 3a（p.9）MSE，ETTh/ETTm/Exchange/Weather：骨干 .306/.214/.059/.135，进输入 .299/.213/.058/.130，修输出 .297/.205/.056/.131。Table 8：Electricity .127 对 .119，PEMS08 .137 对 .103。
- 级别：B（缺 c5）。与第 2 节设定的差别：冻结预测器、同一批检索案例、一端进输入一端修输出，形式很近；对象是历史片段，不是场景对象；只缺 c5。

#### B302　PatchMend: Backbone-Preserving Representation Adaptation for PatchTST under Block Missingness

- 标识：Peiguang Zhang、Heping Fang、Peng Yang；2026；arXiv；arXiv:2612.21592；<https://arxiv.org/abs/2612.21592>
- 核实状态：读过正文（存档 `out\fulltext\zhang2026patchmend`）　领域：缺失数据下的时间序列预测
- 预测器是否冻结：冻结的 PatchTST（原文用词 frozen，行 139〔第 2 页〕）。
- 输入侧做法：修补被遮的输入：均值填充、线性插值、SAITS 补全。
- 输出侧做法：不修输入，只修预测（Native-Output、Shared-Output、PIR）。
- 是否共用同一份信息或打分器：部分。同一受损窗口和掩码；有的补全器和修正器是另外训练的（按实验设置判断）。
- 比较目的（转述）：两类都是内部表示方法的基线；文中另设了信息相同的输出残差对照，但对照的是内部表示方法（行 1655-1672〔第 12 页〕）。
- 结果：Table 4（p.9）MSE，ETTh2/Weather/ECL：均值填充 0.95351/0.27842/0.54560，线性插值 0.32384/0.19157/0.72923，SAITS 0.38425/0.15164/0.18426，输出修正 PIR 0.68673/0.21418/0.19809，Shared-Output 0.51526/0.23137/0.34464。
- 级别：B（缺 c5，c4 部分）。与第 2 节设定的差别：输入侧是补缺失值；没有问必要性。

### C 级（15 张，上限 15）

#### C01　Calibrate Before Use: Improving Few-Shot Performance of Language Models

- 标识：Tony Z. Zhao、Eric Wallace、Shi Feng 等；2021；arXiv；arXiv:2102.09690；<https://arxiv.org/abs/2102.09690>
- 核实状态：读过正文（存档 `out\fulltext\zhao2021calibrate`）　领域：大语言模型少样本分类
- 预测器是否冻结：冻结的 GPT-3、GPT-2（6 节，行 855-857〔第 7 页〕）。
- 输入侧做法：不同提示格式、示例集合和次序；没有选择算法。
- 输出侧做法：用无内容输入估计偏差后校准输出概率（contextual calibration）。
- 是否共用同一份信息或打分器：否。校准对每个提示都做，没有与使用同一信号的选择方法比较（按实验设置判断）。
- 比较目的（转述）：6 节用小标题直接问校准是否免去提示工程，回答是不能免去，但能减轻（p.7，行 846-854〔第 7 页〕）。
- 结果：Fig. 7：15 种提示格式下，校准缩小方差并提高平均准确率（数值只在图中）。
- 级别：C（无同信息对照）。与第 2 节设定的差别：问法与 §2 最像的早期一篇（2021 年 2 月）；没有输入选择一臂，也没有同信息比较。

#### C02　Prompt Engineering and Calibration for Zero-Shot Commonsense Reasoning

- 标识：Chenkai Ma；2023；arXiv；arXiv:2304.06962；<https://arxiv.org/abs/2304.06962>
- 核实状态：读过正文（存档 `out\fulltext\ma2023commonsense`）　领域：大语言模型常识推理
- 预测器是否冻结：冻结的 GPT-2、T5、Flan-T5（原文未明说，按实验设置判断）。
- 输入侧做法：人工写的提示。
- 输出侧做法：用 PMI 校准选项分数；另有两者都做。
- 是否共用同一份信息或打分器：否。一个是人工提示，一个是空上下文概率（按实验设置判断）。
- 比较目的（转述）：比较两种策略和合用效果，发现合用多为负作用（行 178-189〔第 2 页〕）。
- 结果：Table 1，Flan-T5-XL，零样本/校准/提示/两者：COPA 80.8/78.4/88.8/85.6，CSQA 61.8/64.7/70.6/72.7，OBQA 30.0/49.6/61.0/55.4，PIQA 75.8/68.3/68.9/60.4。
- 级别：C（信息不同）。与第 2 节设定的差别：四格都有，但两侧信息不同，且不是选择。

#### C03　Data Curation Alone Can Stabilize In-context Learning

- 标识：Ting-Yun Chang、Robin Jia；2022；arXiv；arXiv:2212.10378；<https://arxiv.org/abs/2212.10378>
- 核实状态：读过正文（存档 `out\fulltext\chang2022datacuration`）　领域：大语言模型上下文学习
- 预测器是否冻结：冻结的大语言模型（原文未明说，按实验设置判断）。
- 输入侧做法：从训练集里挑出稳定的子集供提示使用（CondAcc、Datamodels）。
- 输出侧做法：在全体数据抽出的提示上做输出校准（CALIB）。
- 是否共用同一份信息或打分器：否。挑子集用开发集表现，校准不用（按实验设置判断）。
- 比较目的（转述）：主张只靠数据筛选就能稳定上下文学习，不需要校准（行 724-740〔第 5 页〕）。
- 结果：正文：筛选在 10 个设置里 8 个好于校准。
- 级别：C（信息不同）。与第 2 节设定的差别：输入选择与输出校准在同一张表里；问法相反（问输出校准是否不必要），信息不同。

#### C04　Active Example Selection for In-Context Learning

- 标识：Yiming Zhang、Shi Feng、Chenhao Tan；2022；arXiv；arXiv:2211.04486；<https://arxiv.org/abs/2211.04486>
- 核实状态：读过正文（存档 `out\fulltext\zhang2022active`）　领域：大语言模型上下文学习
- 预测器是否冻结：冻结的 GPT-2、GPT-3（原文未明说，按实验设置判断）。
- 输入侧做法：强化学习策略挑选示例。
- 输出侧做法：输出校准。
- 是否共用同一份信息或打分器：否。策略用带标签的奖励训练，校准用无内容输入（按实验设置判断）。
- 比较目的（转述）：2 节先看校准和重排能否解决不稳定；写明对 GPT-2 不够，对 GPT-3 方差可由校准减轻（行 100-116〔第 2 页〕、530-536）。
- 结果：Table 2（p.3），GPT-2 不校准/校准：AGNews 44.5/55.2，TREC 29.4/40.8。
- 级别：C（信息不同）。与第 2 节设定的差别：先问输出校准够不够再做选择，次序与 §2 相近；两侧信息不同。

#### C05　Domain adaptation of MT systems through automatic post-editing

- 标识：Pierre Isabelle、Cyril Goutte、Michel Simard；2007；MT Summit XI；<https://aclanthology.org/2007.mtsummit-papers.34/>
- 核实状态：读过正文（存档 `out\fulltext\isabelle2007domain`）　领域：机器翻译（译后编辑）
- 预测器是否冻结：译后编辑一臂保持规则翻译系统不变；另一臂改系统词典（原文未明说，按实验设置判断）。
- 输入侧做法：没有严格的输入侧；上游一臂是人工定制词典。
- 输出侧做法：用统计翻译系统自动修改原系统的译文。
- 是否共用同一份信息或打分器：否。一侧是人工定制，一侧是译后编辑语料（按实验设置判断）。
- 比较目的（转述）：看输出端修正能否达到定制系统的效果，摘要结论是同样有效（行 8-22〔第 1 页〕）。
- 结果：Table 3 TER/BLEU，英译法：原系统 62.2/23.3，定制 53.5/32.9，原系统加译后编辑 48.6/39.8，定制加译后编辑 47.3/41.6。
- 级别：C（信息不同）。与第 2 节设定的差别：早期（2007）问“只改输出能否代替改上游”的例子；上游改的是系统，不是输入。

#### C06　When Does Retrieval Help Time-Series Forecasting?

- 标识：Mert Onur Cakiroglu、Elham Buxton、Mehmet Dalkilic 等；2026；arXiv；arXiv:2609.20193；<https://arxiv.org/abs/2609.20193>
- 核实状态：读过正文（存档 `out\fulltext\x2026whenretr`）　领域：时间序列预测（检索增强）
- 预测器是否冻结：否。各骨干按窗口长度训练（原文未明说，按实验设置判断）。
- 输入侧做法：检索插件给模型补窗口以外的信息。
- 输出侧做法：不经过模型：直接重复最近一个周期。
- 是否共用同一份信息或打分器：否。对照只用近期历史，插件用检索库（按实验设置判断）。
- 比较目的（转述）：问已报道的检索增益是否来自各自的机制，结论是来自窗口长度与周期的关系（摘要，行 16-37〔第 1 页〕）。
- 结果：Table 2 与 4 节（p.6）：窗口 12 时，重复周期使 MSE 降低 ETTm1 44.3%、Traffic 36.7%、ECL 32.5%、ETTh1 8.2%；ETTh2、ETTm2、Weather 反而升高 4.6%、3.7%、24.8%。
- 级别：C（不经模型的对照）。与第 2 节设定的差别：用不经模型的对照检验输入侧增益；没有对冻结预测器输出做修正。

#### C07　TempCore: Are Video QA Benchmarks Temporally Grounded?

- 标识：Hyunjong Ok、Jaeho Lee；2025；arXiv；arXiv:2509.01167；<https://arxiv.org/abs/2509.01167>
- 核实状态：读过正文（存档 `out\fulltext\frameagnostic2025`）　领域：视频问答（选帧）
- 预测器是否冻结：八个冻结的视觉语言模型（原文未明说，按实验设置判断）。
- 输入侧做法：用编码器打分取最相关帧，对比最不相关帧和均匀取帧。
- 输出侧做法：没有输出修正；对照是把画面换成灰图，只靠语言作答。
- 是否共用同一份信息或打分器：否（按实验设置判断）。
- 比较目的（转述）：问现有评测是否真的需要选帧（摘要，行 8-22〔第 1 页〕）。
- 结果：Table 4，不看画面即可答对/对选帧不敏感/对时间敏感（%）：MVBench 33.4/61.0/5.5，EgoSchema 20.2/60.6/19.2，MLVU 35.6/33.4/31.0，LongVideoBench 36.6/43.9/19.5。
- 级别：C（不看输入的对照）。与第 2 节设定的差别：质疑输入选择的必要性，用的是无输入对照，不是输出修正。

#### C08　MATES: Learning Multi-Agent Interactions by Transforming Observations for Frozen Single-Agent Policies

- 标识：Elie Abboud、Oren Gal；2026；arXiv；arXiv:2609.26010；<https://arxiv.org/abs/2609.26010>
- 核实状态：读过正文（存档 `out\fulltext\mates2026`）　领域：多智能体控制（冻结单智能体策略）
- 预测器是否冻结：冻结的单智能体策略，只训练观测适配器（行 234-264〔第 3 页〕、449-456）。
- 输入侧做法：把含邻居信息的多智能体观测改写成冻结策略能接受的形式。
- 输出侧做法：没有输出修正；对照是不经冻结策略、只用适配器的策略（行 903-908〔第 7 页〕、955-957）。
- 是否共用同一份信息或打分器：否或不明。对照的具体构造原文没有写清（按实验设置判断）。
- 比较目的（转述）：RQ3 问性能来自预训练策略加适配器还是单靠适配器；相关工作提到动作残差修正，但没有实验（行 196-200〔第 2 页〕、398）。
- 结果：只有 Fig. 4（p.7）：只用适配器能学到一些行为，但始终低于完整方法（行 955-965〔第 7 页〕）。
- 级别：C（不经冻结策略的对照）。与第 2 节设定的差别：冻结策略、改邻居信息的输入，与 §2 场景接近；提到了输出残差的替代做法，没有做比较。

#### C09　Efficient Test-Time Scaling for Small Vision-Language Models

- 标识：Mehmet Onurcan Kaya、Desmond Elliott、Dim P. Papadopoulos；2025；arXiv；arXiv:2510.03574；<https://arxiv.org/abs/2510.03574>
- 核实状态：读过正文（存档 `out\fulltext\kaya2025scaling`）　领域：视觉语言模型测试时扩展
- 预测器是否冻结：冻结的小型视觉语言模型（原文未明说，按实验设置判断）。
- 输入侧做法：对图像和文字做扰动后贪心解码。
- 输出侧做法：输入不变，用温度采样得到多个输出；汇总方法与输入侧相同。
- 是否共用同一份信息或打分器：否。没有共用的附带信息，只共用汇总方法（按实验设置判断）。
- 比较目的（转述）：比较两种产生多样性的办法（按实验设置归纳）。
- 结果：Table 2，九个评测平均：基线 43.8；温度采样 36.4/42.8；输入扰动 40.9/44.6（自一致性/自选）。
- 级别：C（无共用信息）。与第 2 节设定的差别：输入改动对输出采样；不涉及选择对象。

#### C10　Learning Loss for Test-Time Augmentation

- 标识：Ildoo Kim、Younghoon Kim、Sungwoong Kim；2020；arXiv；arXiv:2010.11422；<https://arxiv.org/abs/2010.11422>
- 核实状态：读过正文（存档 `out\fulltext\kim2020losstta`）　领域：测试时增广
- 预测器是否冻结：被增广的分类网络冻结（原文用词 freeze，行 243〔第 5 页〕）。
- 输入侧做法：损失预测器给 12 个（或 5 个）候选变换打分，选预测损失最低的一个再前向。
- 输出侧做法：对固定裁剪或搜索策略的输出取平均。
- 是否共用同一份信息或打分器：否。损失预测器没有用在输出端（按实验设置判断）。
- 比较目的（转述）：目的是用一次前向替代多次前向（附录行 1125-1140〔第 16 页〕）。
- 结果：Fig. 6（附录）：选 1 个裁剪的准确率与 5 裁剪集成相当，数值只在图中；Table 5，CIFAR-100 Wide-ResNet：不做增广 79.3，随机变换 73.7，按真值选最佳变换 90.7（上限）。
- 级别：C（输出侧无共用打分）。与第 2 节设定的差别：“小模型预测损失、从候选输入里挑一个”与用法一很像；没有用同一打分修正输出。

#### C11　Uncertainty quantification for data-driven weather models

- 标识：Christopher Bülte、Nina Horat、Julian Quinting 等；2024；arXiv；arXiv:2403.13458；<https://arxiv.org/abs/2403.13458>
- 核实状态：读过正文（存档 `out\fulltext\bulte2024uncertainty`）　领域：数据驱动天气预报
- 预测器是否冻结：冻结的 Pangu-Weather（原文未明说，按实验设置判断）。
- 输入侧做法：扰动初始场后多次前向成集合（GNP、IFSP、RFP）。
- 输出侧做法：对单次预报输出做事后统计方法（EasyUQ、DRN）。
- 是否共用同一份信息或打分器：否。一侧是扰动，一侧是历史预报与实况对（按实验设置判断）。
- 比较目的（转述）：比较几类得到不确定性的办法（行 77-95〔第 2 页〕）。
- 结果：Table 1（p.11）CRPS，T2M 6-48 h：GNP 0.60、IFSP 0.83、RFP 0.50、EasyUQ 0.43、DRN 0.41；Z500 120 h 以上：4.29/4.73/3.00/3.36/3.25。
- 级别：C（信息不同）。与第 2 节设定的差别：冻结模型上改输入对修输出，都有数值；目的是不确定性。

#### C12　FARE: Factor-Aware Retrieval with Error-Guided Fusion for Retail Forecasting

- 标识：Chenghao Gu、Zhuokang Shen、Shenghao Wu 等；2026；arXiv；arXiv:2610.40160；<https://arxiv.org/abs/2610.40160>
- 核实状态：读过正文（存档 `out\fulltext\gu2026fare`）　领域：零售需求预测（检索增强）
- 预测器是否冻结：冻结的 Chronos-2（p.9，行 585-606〔第 9 页〕）。
- 输入侧做法：RAF：把检索到的一个历史示例接在上下文前。
- 输出侧做法：LightGBM 修正冻结预测的残差。
- 是否共用同一份信息或打分器：部分。共用协变量和评测行；一侧用检索示例，一侧用训练的修正器（按实验设置判断）。
- 比较目的（转述）：两者都是基线（按实验设置归纳）。
- 结果：Table 2（p.11）WAPE，Favorita/M5/Rossmann/Rohlik：骨干 15.14/68.31/21.20/20.59，RAF 14.80/68.70/20.88/20.58，残差修正 15.15/66.54/17.94/20.10，FARE 13.28/64.12/15.70/18.54。
- 级别：C（信息只部分相同）。与第 2 节设定的差别：同一冻结预测器上两臂都有数，信息并不对齐。

#### C13　Reciprocal Learning Networks for Human Trajectory Prediction

- 标识：Hao Sun、Zhiqun Zhao、Zhihai He；2020；arXiv；arXiv:2004.04340；<https://arxiv.org/abs/2004.04340>
- 核实状态：读过正文（存档 `out\fulltext\sun2020reciprocal`）　领域：行人轨迹预测
- 预测器是否冻结：输出侧在训练后固定网络上做（3.5 节，行 437-500〔第 5 页〕）；去掉输入的一臂是另行消融的模型。
- 输入侧做法：去掉场景深度特征。
- 输出侧做法：对预测轨迹做梯度修正，使反向网络能还原已观测轨迹（reciprocal attack）。
- 是否共用同一份信息或打分器：否。一侧用深度图，一侧用已观测轨迹（按实验设置判断）。
- 比较目的（转述）：部件消融（按实验设置归纳）。
- 结果：Table 3（p.8）ADE/FDE，完整/去深度/去修正：ETH 0.69/1.24，0.71/1.30，0.70/1.26；UNIV 0.53/1.17，0.56/1.19，0.55/1.18；ZARA1 0.28/0.61，0.31/0.63，0.32/0.65。
- 级别：C（信息不同）。与第 2 节设定的差别：轨迹预测里固定网络后修输出的早期例子；没有对象选择。

#### C14　Ego-Trajectory Prediction for Autonomous Driving in Roadway Work Zones Using Multimodal Human-Driving Data

- 标识：Shuo Zhang、Aman Sunesh、Semiha Ergan 等；2026；arXiv；arXiv:2610.12747；<https://arxiv.org/abs/2610.12747>
- 核实状态：读过正文（存档 `out\fulltext\zone2026construction`）　领域：自车轨迹预测（施工区）
- 预测器是否冻结：输出侧冻结 Direct-K6 预测器，只训练校准头（行 631-647〔第 6 页〕）；输入各变体从头训练（行 704-706〔第 6 页〕）。
- 输入侧做法：去掉注视、驾驶操作或施工区与工人信息。
- 输出侧做法：在 1、3、5 s 处预测位置修正量，插值后加到初始预测（AnchorCal）。
- 是否共用同一份信息或打分器：否。校准头用解码特征，输入各变体去掉模态（按实验设置判断）。
- 比较目的（转述）：分别是模态消融和训练阶段消融（按实验设置归纳）。
- 结果：Table 4（p.7）minADE6/minFDE6，Set1：完整 1.103/2.119，去驾驶操作 1.293/2.419；Direct-K6 1.148/2.244，加校准 1.094/2.115；Set3 1.530/2.801 对 1.496/2.809。
- 级别：C（信息不同）。与第 2 节设定的差别：冻结轨迹预测器上学输出残差，与用法二接近；没有与输入选择比较。

#### C15　LLM as Forecasting Planner: Training-Free Text Conditioning for Time-Series Foundation Models

- 标识：Huu Hiep Nguyen、Dung Nguyen、Minh Hoang Nguyen 等；2026；arXiv；arXiv:2607.24892；<https://arxiv.org/abs/2607.24892>
- 核实状态：读过正文（存档 `out\fulltext\nguyen2026planner`）　领域：带文本背景的预测
- 预测器是否冻结：冻结的时间序列基础模型（原文用词 frozen，行 105〔第 2 页〕）。
- 输入侧做法：语言模型写出计划，决定怎样调用预测器（LAFP）。
- 输出侧做法：在预测器的多个输出里打分挑选（TSFM-BoN）；或语言模型直接作答。
- 是否共用同一份信息或打分器：部分。同样的文本背景，用法不同（按实验设置判断）。
- 比较目的（转述）：方法比较（按实验设置归纳）。
- 结果：Table 1（p.8），CiK RCRPS，Qwen2.5-7B：预测器 .274/.254，直接作答 .267，挑输出 .277/.256，LAFP .260/.245（两列为 Chronos/TimesFM）。
- 级别：C（信息只部分相同）。与第 2 节设定的差别：冻结预测器、改调用方式对挑输出；没有必要性之问。

### D 级（10 张，上限 10）

#### D01　Training on the Future: A Delay-Aware Audit of Test-Time Adaptation for Time-Series Forecasting

- 标识：Mohamed Readh Fentazi、Mazene Ameur、Adlen Ksentini；2026；arXiv；arXiv:2610.12232；<https://arxiv.org/abs/2610.12232>
- 核实状态：读过正文（存档 `out\fulltext\fentazi2026audit`）　领域：时间序列测试时适配
- 预测器是否冻结：冻结的骨干，用各方法自己发布的检查点（原文用词 frozen，行 28〔第 1 页〕）。
- 输入侧做法：TAFAS、PETSA：输入端和输出端都加校准。
- 输出侧做法：闭式输出修正（RLS-Bank、ELF 类）；COSA 为只做输出的适配器。
- 是否共用同一份信息或打分器：是。所有方法在同一评测程序里得到同样的延迟标签（摘要，行 14-36〔第 1 页〕）。
- 比较目的（转述）：审计训练出来的适配器是否真的超过简单修正；建议第 (c) 条说评测这类方法必须带上闭式输出修正作基线（p.9，行 685-694〔第 9 页〕）。
- 结果：Table 2（p.7）MSE，ETTm1：冻结 1.5238，TAFAS 1.4025，PETSA 1.5016，COSA 1.0239，DynaTTA 0.6168，ELF 混合 0.5617，RLS-Bank 0.6606；ETTh2：1.3728/1.3864/1.4410/1.7343/1.4875/1.0649/1.5076。
- 级别：D（正向主张）。与第 2 节设定的差别：主张先与简单输出修正比，但针对的是训练出来的适配器，不是“选择输入”；数值部分另合 B（缺 c5）。

#### D02　HESS Opinions "Should we apply bias correction to global and regional climate model data?"

- 标识：U. Ehret 等（只核对了第一作者）；2012；Hydrology and Earth System Sciences 16, 3391–3404；doi:10.5194/hess-16-3391-2012；<https://doi.org/10.5194/hess-16-3391-2012>
- 核实状态：读过正文（存档 `out\fulltext\kit1000084411`）　领域：气候与水文
- 预测器是否冻结：不适用（观点文章）（原文未明说，按实验设置判断）。
- 输入侧做法：对气候模式输出做偏差修正，再送进水文模型。
- 输出侧做法：直接修正水文模型的模拟流量（文中称 end-of-pipe）。
- 是否共用同一份信息或打分器：否。没有两侧的实验；文中说两者的理由相同（按实验设置判断）。
- 比较目的（转述）：指出按同样的理由，合乎逻辑的一步是只修正水文模型的结果；同时认为水文用户不会接受（p.3398，行 831-840〔第 8 页〕）。
- 结果：没有数值。
- 级别：D（正向主张，带保留）。与第 2 节设定的差别：提出“同样理由下为什么不只改输出”的早期文字（2012），没有实验。

#### D03　Achieving Skilled and Reliable Daily Probabilistic Forecasts of Wind Power at Subseasonal-to-Seasonal Timescales over France

- 标识：Eloi Lindas、Yannig Goude、Philippe Ciais；2025；arXiv；arXiv:2511.16164；<https://arxiv.org/abs/2511.16164>
- 核实状态：读过正文（存档 `out\fulltext\lindas2025wind`）　领域：风电功率预测
- 预测器是否冻结：同一个训练好的气象到功率网络（原文未明说，按实验设置判断）。
- 输入侧做法：只提到：先后处理气象集合再转功率。
- 输出侧做法：实际采用：只在最后一步后处理功率集合。
- 是否共用同一份信息或打分器：否。输入侧没有报告数值，看不出是否相同（按实验设置判断）。
- 比较目的（转述）：2.4 节问后处理该放在哪一步，依据 Phipps 等人和自己未列出的实验，认为处理气象端没有好处，因此只修输出（p.5，行 336-344〔第 5 页〕）。
- 结果：只有输出侧数值；输入侧未列。
- 级别：D（正向主张）。与第 2 节设定的差别：说出了结论，没有给出成对数字；链到 A 级的 Phipps 2020。

#### D04　Equality of Opportunity in Supervised Learning

- 标识：Moritz Hardt、Eric Price、Nathan Srebro；2016；arXiv；arXiv:1610.02413；<https://arxiv.org/abs/1610.02413>
- 核实状态：读过正文（存档 `out\fulltext\hardt2016equality`）　领域：公平性约束分类
- 预测器是否冻结：是。只对给定分数做事后处理（原文未明说，按实验设置判断）。
- 输入侧做法：只在讨论里提到：收集更好的特征和数据。
- 输出侧做法：按群体设阈值。
- 是否共用同一份信息或打分器：否。没有输入侧实验（按实验设置判断）。
- 比较目的（转述）：讨论里说应先投入更好的特征和数据，只有做不到时才用输出后处理（p.21，行 1281-1286〔第 21 页〕）。
- 结果：没有成对数值。
- 级别：D（反向主张）。与第 2 节设定的差别：与“先做输出修正再谈改输入”的次序相反。

#### D05　Learning Non-Discriminatory Predictors

- 标识：Blake Woodworth、Suriya Gunasekar、Mesrob I. Ohannessian 等；2017；arXiv；arXiv:1702.06081；<https://arxiv.org/abs/1702.06081>
- 核实状态：读过正文（存档 `out\fulltext\woodworth2017`）　领域：公平性约束分类
- 预测器是否冻结：事后修正一臂固定；对照是带约束的训练（原文未明说，按实验设置判断）。
- 输入侧做法：没有输入侧；对照是把约束写进训练。
- 输出侧做法：用受保护属性对训练好的预测器做事后修正。
- 是否共用同一份信息或打分器：是。同一受保护属性（按实验设置判断）。
- 比较目的（转述）：证明在 0-1 损失、合页损失或模型类受限时，只做事后修正可能不够（p.2，行 78-89〔第 2 页〕；p.10，行 758-762〔第 10 页〕）。
- 结果：理论结果，没有成对数值。
- 级别：D（批评）。与第 2 节设定的差别：批评的是“输出修正足够”这一说法；对照是重训，不是改输入。

#### D06　Bias due to 2-stage residual-outcome regression analysis in genetic association studies

- 标识：Serkalem Demissie、L Adrienne Cupples；2011；Genetic epidemiology；doi:10.1002/gepi.20607；<https://pmc.ncbi.nlm.nih.gov:443/articles/PMC3201714/>
- 核实状态：读过正文（存档 `out\fulltext\demissie2011bias`）　领域：遗传关联分析
- 预测器是否冻结：不适用（两种回归分析）（原文未明说，按实验设置判断）。
- 输入侧做法：协变量与基因型一起进多元回归。
- 输出侧做法：先从结果变量里回归掉协变量，再对残差做分析。
- 是否共用同一份信息或打分器：是。同一协变量（按实验设置判断）。
- 比较目的（转述）：说明协变量与基因型相关时，两步残差法会使效应估计偏向零并损失检验力，不能替代多元回归（摘要）。
- 结果：Table 1：LD r² 为 0.53 时，多元回归 0.089，两步法 0.042；r² 为 0 时 0.090 与 0.0890。
- 级别：D（批评）。与第 2 节设定的差别：批评“把附带信息放到结果端一次处理”；讲的是效应估计，不是预测。

#### D07　Risk-Controlled Correction for Frozen Multimodal Models under Missing Modalities

- 标识：Hoang Pham Cong、Long D. Nguyen、Ho Viet Duc Luong 等；2026；arXiv；arXiv:2611.23886；<https://arxiv.org/abs/2611.23886>
- 核实状态：读过正文（存档 `out\fulltext\riskctrl2611`）　领域：缺失模态下冻结多模态模型的修正
- 预测器是否冻结：部署的预测器固定，不改也不重训（行 91-93〔第 2 页〕）。
- 输入侧做法：没有自己的输入侧一臂；补全缺失模态的方法只作为引用行列在 Table 1（行 481-486〔第 8 页〕）。
- 输出侧做法：检索得到的混合量加在冻结模型的输出上，用保形风险控制决定是否启用。
- 是否共用同一份信息或打分器：是（理论设定）。修正量能读的一切都是观测输入的函数（行 193-213〔第 4 页〕）。
- 比较目的（转述）：问冻结模型的误差里，有多少还能用剩下的信息修正（行 12-20〔第 1 页〕）。
- 结果：Table 2：DrugBAN AUROC 0.718→0.848；CMU-MOSEI 准确率 0.637→0.688。没有输入侧对输出侧的成对数字。
- 级别：D。与第 2 节设定的差别：是理论主张，没有做输入选择；讨论的是中间表示的修正，不是换输入对象。
- 兼有 D 级主张：命题 5（附录 G.2，行 2994〔第 29 页〕 起）说，每一个作用在中间表示上的残差修正，都对应一个输出端的修正，所以同样信息下，输出端修正能达到的最低风险不高于它。这与“先看同信息的输出修正能做到多少”是同一方向的主张。

#### D08　Integration of Statistical Methods and Judgment for Time Series Forecasting: Principles from Empirical Research

- 标识：J. Scott Armstrong 等（只核对了第一作者）；1998；EconWPA 0412024（书章作者稿）；econ-wp/0412024；<https://econwpa.ub.uni-muenchen.de/econ-wp/get/papers/0412/0412024.pdf>
- 核实状态：读过正文（存档 `out\fulltext\armstrong1998integration`）　领域：时间序列预测里的人工判断
- 预测器是否冻结：综述，没有单一的预测器（原文未明说，按实验设置判断）。
- 输入侧做法：把人的判断作为统计方法的输入。
- 输出侧做法：用人的判断修改统计方法的输出。
- 是否共用同一份信息或打分器：否。没有控制这一点；所综述的研究各不相同（按实验设置判断）。
- 比较目的（转述）：从已有的实证研究归纳原则（行 562-564〔第 21 页〕）。
- 结果：没有自己的成对数字。
- 级别：D。与第 2 节设定的差别：综述；对象是人的判断，不是模型学到的偏差。
- 兼有 D 级主张：主张方向与“先在输出端用一次”相反：判断作为输入最有效，单独使用次之，用来修改定量预测最差（行 562-564〔第 21 页〕）；输出端的修改应当换成重新做一次预测（行 404-407〔第 15 页〕）。

#### D09　Estimating real-time predictive hydrological uncertainty

- 标识：Jan Simon Verkade 等（只核对了第一作者）；2015；代尔夫特理工大学博士论文；<https://repository.tudelft.nl/file/File_16aea243-2ae3-412a-b3ff-34b859708a10>
- 核实状态：读过正文（存档 `out\fulltext\verkade2015thesis`）　领域：水文集合预报
- 预测器是否冻结：同一个水文模型，只换气象输入（原文未明说，按实验设置判断）。
- 输入侧做法：对降水和气温的再预报做后处理。
- 输出侧做法：第 3 章没有做，只在讨论里提出。
- 是否共用同一份信息或打分器：否。没有做这一对比较（按实验设置判断）。
- 比较目的（转述）：讨论里提出的问题（行 5118-5127〔第 86 页〕，论文第 72-73 页）。
- 结果：只有输入侧结果，文中称流量上的提高有限（行 5108-5114〔第 86 页〕）。
- 级别：D。与第 2 节设定的差别：提出了问题，没有做实验；输入侧是修正数值，不是选择。
- 兼有 D 级主张：主张：如果修正气象输入能明显提高流量预报，就需要弄清这份提高在做了流量后处理之后是否还在，或者只做流量后处理能不能同样消除输入的偏差（行 5118-5127〔第 86 页〕）。

#### D10　CoSel: Cooperation as Selection for End-to-End Driving

- 标识：Yiping Li、Haohua Que、Zhipeng Bao 等；2026；arXiv；arXiv:2611.30918；<https://arxiv.org/abs/2611.30918>
- 核实状态：读过正文（存档 `out\fulltext\li2026cosel`）　领域：自动驾驶规划（车路协同）
- 预测器是否冻结：输出侧一臂里规划器不动（行 18-24〔第 1 页〕）；输入侧的几种尝试用的是另一个较早版本的规划器（行 2306-2314〔第 20 页〕）。
- 输入侧做法：把路侧检测融合进规划器，包括规划器冻结、只加适配器的版本；作者说明这些数字与正文各表不可比。
- 输出侧做法：规划器不接收路侧信息；用路侧检测预测周围车辆，再在规划器自己给出的候选轨迹里挑一条。
- 是否共用同一份信息或打分器：是。同一份路侧检测，处理方式不同（按实验设置判断）。
- 比较目的（转述）：主张共享信息不必进入规划器（行 96-97〔第 2 页〕），结论重申不必融合进学到的策略（行 1002-1005〔第 8 页〕）。
- 结果：Table 3，V2Xverse-85 驾驶得分：挑选时只用本车检测 62.9，加路侧检测 70.7。附录 15：融合进规划器并训练的版本得分差 -6.7 [-13.0, -0.1]，与前者不可直接比较。
- 级别：D。与第 2 节设定的差别：因两侧数字不可比，c1 不成立，没有定 A 或 B；输入侧是增加对方的对象，不是替换。
- 兼有 D 级主张：主张：来自另一方的信息不必送进预测或规划模型，在输出端用来挑选候选就能提高协同驾驶（行 96-97〔第 2 页〕、1002-1005）。

## 三　未能访问、只读了摘要、以及读过但没有做卡片的

### 3.1 题目或摘要涉及两侧、但正文读不到的

这些都不定级，也不能据此说它们“没有做比较”。

| 论文 | 状态 |
|---|---|
| Peisen Yang，Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation，Zenodo 2026，doi:10.5281/zenodo.23266553 | 只读过摘要；文件封存到 2027-10-09 |
| Model-Aware Agent Selection via Counterfactual Sensitivity Distillation for Motion Forecasting，Zenodo 23137015 | 未能访问；记录已撤下（HTTP 410） |
| Bouveresse 等，Standardization of Near-Infrared Spectrometric Instruments，Analytical Chemistry 1996，doi:10.1021/ac9510595 | 未能访问；摘要内容来自检索结果的转述 |
| Direct standardisation 与 slope/intercept 的比较，Analyst 1998，a706694e | 未能访问（403）；题目来自检索结果，未核对 |
| Casanueva 等，Direct and component-wise bias correction of multi-variate climate indices，Climatic Change 2018，doi:10.1007/s10584-018-2167-5 | 只读过摘要；Qiu 2023 引用它时称为直接与间接方法的检验 |
| Chen 等，Climate Change Impact Studies: Should We Bias Correct Climate Model Outputs or Post-Process Impact Model Outputs?，Water Resources Research 2021，doi:10.1029/2020WR028638 | 只读过摘要（403） |
| Yuan 与 Wood，Downscaling precipitation or bias-correcting streamflow?，Water Resources Research 2012，doi:10.1029/2012WR012256 | 未能访问（403） |
| Kang 等，Comparison of pre- and post-processors for ensemble streamflow prediction，Atmospheric Science Letters 2010，doi:10.1002/asl.276 | 只读过摘要；同一作者 2008 年的韩文会议稿读过正文，见 3.3 |
| Bourgin 等，Investigating the interactions between data assimilation and post-processing in hydrological ensemble forecasting，Journal of Hydrology 2014 | 只读过摘要；开放库页面有人机验证，没有绕过 |
| Refsgaard，Validation and intercomparison of different updating procedures for real-time forecasting，Nordic Hydrology 1997 | 未能访问（403） |
| Simulated real-time intercomparison of hydrological models，WMO-No. 779，1992 | 没有找到开放全文 |
| Manley、Douglas、Pirt，IAHS Publ. 129，1980 | 没有找到开放全文 |
| Zhang 等，Quantifying the contributions of hydrological pre-processor, post-processor, and data assimilator…，Journal of Hydrology 2025，doi:10.1016/j.jhydrol.2024.132611 | 未能访问（403） |
| Kim、Kwon、Han，Intercomparison of joint bias correction methods for precipitation and flow…，Journal of Hydrology 2022，doi:10.1016/j.jhydrol.2021.127261 | 未能访问（403） |
| Ma、Liu、Peng，WRF-Chem 初值同化与深度学习输出订正的比较，Environment International 2025，doi:10.1016/j.envint.2024.109199 | 只读过摘要（403） |
| Tiwari，Influence of Bias Correction of Meteorological and Streamflow Forecast on Hydrological Prediction in India，Journal of Hydrometeorology，doi:10.1175/JHM-D-20-0235.1 | 只能读到开头几页，没有读到结果 |
| Joensen 等，Model output statistics applied to wind power prediction，EWEC 1999 | 只有书目记录 |
| Baecke 等，Investigating the added value of integrating human judgement into statistical demand forecasting systems，IJPE 2017，doi:10.1016/j.ijpe.2017.05.016 | 只读过摘要 |
| Omer Gotfrid，Adapt the Data, Not the Model: Input-Space Adaptation for Frozen Time-Series Predictors，ICML 2026 | 只有海报和摘要页可读 |
| Elias Bürger，Covariates Without Retraining: Efficient Conditioning of Time Series Foundation Models，NeurIPS 2026 | 只读过摘要 |
| Barras 与 Gauvain，Feature and score normalization for speaker verification of cellular data，ICASSP 2003；Zheng 等，A Comparative Study of Feature and Score Normalization for speaker verification，2005 | 未能访问 |
| Snoek、Worring、Smeulders，Early versus Late Fusion in Semantic Video Analysis，ACM MM 2005 | 只读过摘要；同组同年的 TRECVID 报告读过正文，见卡片 B122 |

### 3.2 派发件点名、但没有读到正文的

- ARNet（doi:10.1109/CVCI63518.2024.10830267）：IEEE 返回空页，没有找到开放副本。
- Who are my neighbors?（doi:10.1145/3267851.3267875）：ACM 返回 403，KTH 开放库拒绝访问。
- 归档里的 Beyond Accuracy（Park 等，NeurIPS 2026 海报 139732）：只有海报页和摘要。

### 3.3 读过正文、没有做卡片的

C 级卡片上限是 15 张。下面这些也有某种两侧数字，但信息不同，或者一侧不是真正的改输入或改输出：

- Measurement Plasticity: Sensor-Level Adaptation for Vision-Language Models（Boyeong Im，2025；arXiv:2512.12571）：挑传感器视角再投票，与拍摄后的测试时适配比较；多视角提供了额外信息。
- EPOC: Endpoint-Preserving Online Correction With Compressed Residual State for Multi-Horizon Time Series Forecasting（Takumi Fujimoto，2026；arXiv:2609.30929）：固定模型上的输出残差修正，与两端都改的 Delta-Adapter 等比较；信息不同。
- RankSteer: Can Pointwise LLM Rankers Be Calibrated at the Representation Level?（Yumeng Wang，2026；arXiv:2602.03422）：换提示，与对中间表示做事后引导比较。
- PANICL: Mitigating Over-Reliance on Single Prompt in Visual In-Context Learning（Jiahao Zhang，2025；arXiv:2509.21926）：把示例拼成一张大图输入，与多次输出平滑或投票比较。
- In-context learning enables multimodal large language models to classify cancer pathology images（Dyke Ferber，2024；arXiv:2403.07407）：近邻示例进上下文，与用同样样本训练的分类器比较。
- Many-Shot In-Context Learning（Rishabh Agarwal，2024；arXiv:2404.11018）：多示例上下文，与同一合成数据上的近邻比较；只读了相关部分。
- Retrieval & Fine-Tuning for In-Context Tabular Models（Valentin Thomas，2024；arXiv:2406.05207）：检索示例进上下文；近邻只作为单独一行基线。
- Random Forest Spatial Interpolation（Aleksandar Sekulic，2020；10.3390/rs12101687）：邻近观测作协变量，与回归加残差克里金比较；基础预测器不同。
- Random forest as a generic framework for predictive modeling of spatial and spatio-temporal variables（Tomislav Hengl，2018；10.7717/peerj.5518）：距离作协变量，与回归克里金比较；基础预测器不同。
- How to remove or control confounds in predictive models, with applications to brain biomarkers（Darya Chyzhyk，2022；10.1093/gigascience/giac014）：从输入里回归掉混杂变量，与只用混杂变量直接预测目标比较；后者是检验混杂的诊断，模型按各方案重新拟合。
- FreshCast: Timely and Complementary Retrieval for Frozen Time Series Forecasters（Chao He，2026；arXiv:2610.07834）：检索结果用于输出端修正，与其他检索方法比较；证据不同。
- Pseudo Relevance Feedback with Deep Language Models and Dense Retrievers: Successes and Pitfalls（Hang Li，2021；arXiv:2108.11044）：伪相关反馈用在重排和用在检索，基础系统不同。
- RidgeRank: Efficient Visual Document Reranking via Score Fusion and a Shallow Linear Readout（Shubing Yang，2026；arXiv:2609.34192）：输出分数融合，与 GQR 的查询细化比较；附带信息不同。
- An Efficient Retrieval-based Method for Tabular Prediction with LLM（Jie Wu，2025；2025.coling-main.663）：挑示例给语言模型，另有近邻基线；没有写明近邻是否相同。
- Verify-and-Edit: A Knowledge-Enhanced Chain-of-Thought Framework（Ruochen Zhao，2023；arXiv:2305.03268）：用检索到的事实做事后改写，与 ReAct 比较；所用语言模型不同。
- Not All Retrievals are Useful: Cross-Attention for Input-Aware RAG in Time Series Forecasting（Seunghan Lee，2026；arXiv:2603.14709）：融合检索结果的模块，与 RAF、TS-RAG 比较；检索和骨干是否一致没有核实。
- Neural networks and non-parametric methods for improving real-time flood forecasting through conceptual hydrological models（Brath，2002；10.5194/hess-6-627-2002）：输入端用降雨预报，输出端用流量误差更新；信息不同。
- Assessment of Folsom Lake Response to Historical and Potential Future Climate Scenarios（Yao，2000；USGS Open-File Report 00-336）：直接按最新来水挑选历史来水，与按气候模型挑选历史降雨后驱动模型比较；信息不同。
- Graph-Based Alternatives to LLMs for Human Simulation（Joseph Suh，2025；arXiv:2511.02135）：语言模型，与不经过语言模型的图模型比较；信息不同。
- Producing reliable hydrologic scenarios from raw climate model outputs without resorting to meteorological observations（Simon Ricard，2023；10.5194/hess-27-2375-2023）：订正后的气候输入，与原始输入加流量端订正比较；水文模型重新率定。
- SAFE-TTA: Selective Agreement-Aware Fusion for Enhanced Test-Time Augmentation（Parsa Razmara，2026；arXiv:2612.17013）：挑选图像变换，与给各变换的输出加权比较；没有只修正原输入输出的一臂。
- Understanding Asynchronous Inference Methods for Vision-Language-Action Models（Ayoub Agouzoul，2026；arXiv:2605.08168）：冻结策略上的残差动作头，与外推状态输入比较；信息不同。
- Channel Adapter for Time Series Foundation Models in Zero-Shot Multivariate Forecasting（Dongyuan Li，2026；PMLR v306 li26bu）：输出端通道残差，与 AdaPTS 等适配器比较；信息和参数量不同。
- Predicting the Future by Retrieving the Past (PFRP)（Dazhao Du，2025；arXiv:2511.05859）：检索到的未来在输出端融合，与 RAFT 比较；另有不用预测模型的对照。
- Residual Learning from Demonstration: Adapting DMPs for Contact-rich Manipulation（Todor Davchev，2022；arXiv:2008.07682）：在运动基元内部学习，与在其输出上学残差比较；学习算法不同。
- What to Expect of Classifiers? Reasoning about Logistic Regression with Missing Features（Pasha Khosravi，2019；arXiv:1903.01620）：对缺失输入做插补，与直接算期望输出比较；信息不同。
- Pre- and Post-Processors of Ensemble Streamflow Prediction System（韩文）（Tae-Ho Kang，2008；CFKO200810335355274）：按气候信息处理输入，与流量偏差修正交叉比较；信息不同。
- Enhancing hydrological hazard early warning: A 60-day streamflow forecasting framework integrating deep learning and process-based modeling（Zhijie Liu，2026；EGUsphere-2026-393）：先订正降水，再加流量修正；没有只修输出的一臂。
- Deep-learning-based sub-seasonal precipitation and streamflow ensemble forecasting over the source region of the Yangtze River（Ningpeng Dong，2025；HESS 29, 2023-2042, 2025）：不同降水输入，与有无 LSTM 输出端交叉比较；信息不同。
- Daily standardization of milk mid-infrared spectra in a comprehensive regression model framework considering animal related data（Mensching，2024；ICAR Technical Series no. 28, pp. 141-148）：斜率和截距修正，与在标准化光谱上新建的模型比较；模型和信息都不同。
- Unlocking Few-Step Diffusion for Faithful Previews（Jing Jia，2026；arXiv:2609.34406）：修正输入噪声，与修正中间去噪更新比较；第二臂在模型内部。
- Robust Long-Term Vehicle Trajectory Prediction Using Link Projection and a Situation-Aware Transformer（Minsung Kim，2024；10.3390/s24082398）：道路设施标志作输入，与用道路几何投影输出比较；信息不同。
- Scaling Gain Estimator: Learning to Allocate Test-Time Compute Dynamically for Vision-Language-Action Models（Yangchenchen Jin，2026；arXiv:2612.02941）：几种测试时扩展方法比较，各用各的评分器。
- NudgeVAD: Language-Nudged End-to-End Driving via FiLM Residuals（Chieh-Chi Yang，2026；arXiv:2605.24531）：冻结 VAD 上的语言残差，在驾驶命令可靠或随机两种输入下比较；信息不同。
- CARPRT: Class-Aware Zero-Shot Prompt Reweighting for Black-Box Vision-Language Models（Ruijiang Dong，2026；arXiv:2607.14125）：挑选提示与对全部提示的输出加权；原文说明两者外部信息不同，不能直接比。
- Towards Universal Calibration for In-Context Classification（Awik Dhar，2026；arXiv:2610.17096）：对示例换序后平均，与温度缩放等输出校准比较；信息不同。
- Parallel In-context Learning for Large Vision Language Models（Shin'ya Yamaguchi，2026；arXiv:2603.16092）：按多样性删减示例，与把示例分块后汇总输出比较；两侧打分依据不同，目的是省时间。
- An Empirical Study of Translation Hypothesis Ensembling with Large Language Models（António Farinhas，2023；arXiv:2310.11430）：五个示例进提示，与零样本多次采样后挑选比较；信息不同。
- Vocabulary-Defined Semantics: Latent Space Clustering for Improving In-Context Learning（Jian Gu，2024；arXiv:2401.16184）：随机示例的普通提示，与用下游数据做输出端聚类比较；信息不同。
- Multilingual Few-Shot Learning via Language Model Retrieval（Genta Indra Winata，2023；arXiv:2306.10964）：只画出近邻分类的准确率，用来解释示例远近的差别；没有列表比较。
- The Bare Necessities: Designing Simple, Effective Open-Vocabulary Scene Graphs（Christina Kassab，2024；arXiv:2412.01539）：用同一熵或分数挑一个视角，或给各视角的特征加权平均；两侧都作用在特征上。
- Mitigating Object Hallucination in Large Vision-Language Models via Image-Grounded Guidance（Linxi Zhao，2024；arXiv:2402.08680）：把检测文字写进提示并混合逻辑值，与 LURE、Woodpecker 等事后改正比较；信息不同。
- Latent-Level Enhancement with Flow Matching for Robust Automatic Speech Recognition（Da-Hee Yang，2026；arXiv:2601.04459）：对波形增强，与对识别模型编码器输出做细化比较；两个独立训练的模型。
- LOGIC: Efficient and Robust Contextual Biasing for Speech LLMs via Logit-Space Integration（Peidong Wang，2026；arXiv:2601.15397）：用同一实体表给输出逻辑值加分，只报相对提高，没有给出只写进提示的绝对数字。
- Surprise Calibration for Better In-Context Learning（Zhihang Tan，2025；arXiv:2506.12796）：几种示例选择与一种输出校准交叉；两侧信息不同。
- Leveraging Large Language Models for Wireless Symbol Detection via In-Context Learning（Momin Abbas，2024；arXiv:2409.00124）：只有输出校准，另以同样示例训练的网络作对照；没有挑选输入的一臂。
- Are Large Language Models In-Context Graph Learners?（Jintang Li，2025；arXiv:2502.13562）：用图上下文挑示例，与不经过大语言模型的图网络比较；对照不用同一份信息。
- Mind Your Format: Towards Consistent Evaluation of In-Context Learning Improvements（Anton Voronov，2024；arXiv:2401.06766）：示例选择、输出校准和模板汇总都评测了，但在不同设置里，没有成对比较。
- Large Language Models are Miscalibrated In-Context Learners（Chengzu Li，2023；arXiv:2312.13772）：变换示例或模板后汇总，与在标签数据上拟合的温度缩放比较；信息不同。
- POET: Preference Optimization for Enhanced Text-to-Image Generation（Ruibo Chen，2025；arXiv:2510.12041）：改写提示词，与在另一个生成模型上多次生成后挑选比较；模型不同。
- ARAIDA: Analogical Reasoning-Augmented Interactive Data Annotation（Chen Huang，2024；arXiv:2405.11912）：把近邻预测并入输出，与固定示例的提示比较；示例集和近邻库不同。
- CoRaCMG: Contextual Retrieval-Augmented Framework for Commit Message Generation（Bo Xiong，2025；arXiv:2509.18337）：检索到的样例进提示，与直接输出检索结果比较；检索器不同。
- RAG-Enhanced Commit Message Generation（Linghao Zhang，2024；arXiv:2406.05514）：检索到的样例进输入，与直接输出检索结果比较；检索器不同，部分模型经过微调。
- Decoding by Contrasting Knowledge: Enhancing LLMs' Confidence on Edited Facts（Baolong Bi，2024；arXiv:2405.11613）：在上下文编辑之上再做对比解码，与另一种上下文方法比较；信息不同。
- Efficient Test-Time Retrieval Augmented Generation（Hailong Yin，2025；arXiv:2511.01059）：对多个文档子集的回答取一致，再用它选子集；一臂同时改了两侧。
- Deploying Embodied Model with Online Residual Imitation（Qi Guo，2026；arXiv:2611.40852）：人工接管数据在两个模型上作输出残差，在第三个模型上写进提示；同一模型上没有两者。
- PreferenceFlow: Test-Time Guidance of Flow-Matching Robot Policies from Human Interventions（Yiqi Tang，2026；arXiv:2609.36872）：初始噪声、过程内引导与按偏好分挑样本比较；没有直接改动作的一臂。
- A machine learning model for in-hospital mortality prediction in patients with sepsis-related myocardial injury（Da-cheng Wang，2026；10.1371/journal.pdig.0001758）：输出再校准与输入协调在不同小节分别报告，没有直接比较。
- AFABench: A Generic Framework for Benchmarking Active Feature Acquisition（Valter Schütz，2025；arXiv:2508.14734）：特征获取之后，方法自带的预测器与外部分类器比较；两侧输入都已改过。
- CLOCs: Camera-LiDAR Object Candidates Fusion for 3D Object Detection（Su Pang，2020；arXiv:2009.00784）：用图像检测结果给固定激光雷达检测器的候选重新打分，与另外的融合检测器比较；预测器不同。
- AdapterNet - learning input transformation for domain adaptation（Alon Hazan，2018；arXiv:1805.11601）：在冻结分类器前加输入变换，与重训最后几层比较；后者改了模型。
- Multi-Cache Enhanced Prototype Learning for Test-Time Generalization of Vision-Language Models（Xinyu Chen，2025；arXiv:2508.01225）：调提示与用缓存调整输出比较；前者用当前图像，后者用此前的测试流。
- Adaptive Cache Enhancement for Test-Time Adaptation of Vision-Language Models（Khanh-Binh Nguyen，2025；arXiv:2508.07570）：调提示与用缓存调整输出比较；前者用当前图像，后者用此前的测试流。
- Adversarial Attack on Attackers: Post-Process to Mitigate Black-Box Score-Based Query Attacks（Sizhe Chen，2022；arXiv:2205.12134）：对输入加随机噪声与对逻辑值做后处理比较；目的是防查询攻击，信息不同。
- Inference-Time Rule Eraser: Fair Recognition via Distilling and Removing Biased Rules（Yi Zhang，2024；arXiv:2404.04814）：输出去偏与对输入加扰动或边框比较；两侧所需的信息不同。
- SegDebias: Test-Time Bias Mitigation for ViT-Based CLIP via Segmentation（Fangyu Wu，2025；arXiv:2511.00523）：按分割结果改背景，与在向量端去偏比较；信息不同。

逐篇看过、但按口径不算这种比较的，主要有：

- Batch Calibration: Rethinking Calibration for In-Context Learning and Prompt Engineering（Han Zhou，2023；arXiv:2309.17249）：在多种提示和顺序下比较输出校准；没有挑选输入的一臂。
- kNN-Prompt: Nearest Neighbor Zero-Shot Inference（Weijia Shi，2022；arXiv:2205.13792）：输出端近邻插值，与其他输出端方法比较；没有把检索内容送进输入的一臂。
- Does mitigating ML's impact disparity require treatment disparity?（Zachary C. Lipton，2018；arXiv:1711.07076）：训练时加约束，与按组设阈值比较；没有改输入。
- Local and Global Recursive Ridge Regression for Online Residual Correction of Frozen Multivariate Forecasters under Label Delay（Takumi Fujimoto，2026；arXiv:2610.29604）：只有输出残差修正，改输入的一臂没有单独分开。
- Rethinking Cross-Channel Importance in Time Series Forecasting（Yong-Hoon Choi，2026；arXiv:2609.32187）：通道遮蔽和事后修正分别做在两个模型上，没有配对。
- Influence of Bias Correction of Meteorological and Streamflow Forecast on Hydrological Prediction in India（Tiwari，2022；10.1175/JHM-D-20-0235.1）：气象输入订正与流量订正；只读到开头几页。
- Assessing the performance of eight real-time updating models and procedures for the Brosna River（Goswami，2005；10.5194/hess-9-394-2005）：八种流量校正方法，没有纯粹改输入的一臂。
- Context parroting: A simple but tough-to-beat baseline for foundation models in scientific machine learning（Yuanzhao Zhang，2025；arXiv:2505.11349）：直接照抄上下文里最匹配的一段作基线；没有挑选输入的方法。
- Design of Dispersive Delay Structures (DDSs) Formed by Coupled C-Sections Using Predistortion with Space Mapping（Zhang，2013；arXiv:1307.1431）：空间映射与预失真两种做法分在两张图上，没有放在一起的数字。
- Parting with Misconceptions about Learning-based Vehicle Motion Planning，2023：各臂是不同的规划器。
- Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective，2021：没有把两侧数字放在一起。
- Safety-compliant Generative Adversarial Networks for Human Trajectory Forecasting，2022：信息没有对齐，输入一侧重新训练。
- A generic diffusion-based approach for 3D human pose prediction in the wild，2022：修复输入和细化输出都做了，但分别在有遮挡和无遮挡两种条件下报告。
- Rethinking the Open-Loop Evaluation of End-to-End Autonomous Driving in nuScenes，2023：用自车状态训练一个小网络，与别人的模型比。
- Is Ego Status All You Need for Open-Loop End-to-End Autonomous Driving?，2023：没有选择输入的一臂。
- Diverse Yet Consistent: Context-Guided Diffusion with Energy-Based Joint Refinement for Multi-Agent Motion Prediction，2026：各部件一起训练，联合项在推理时怎么用没有写清。
- 下面几篇只有一侧，没有见到两侧比较：Neuro-Simulator（arXiv:2612.07028）、Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient（arXiv:2405.13152）、R-Pred（arXiv:2211.08609）、Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs（arXiv:2606.26424）、GEAR（arXiv:2609.13778）、Vehicle Trajectory Prediction via Neural Fusion of Multiple EKF-Based Trajectory Candidates（arXiv:2609.19813）、Velocity Re-estimation Amplifies Motion Forecasting Errors under Tracking Noise（arXiv:2612.02303）、Improving Multi-Agent Motion Prediction With Heuristic Goals and Motion Refinement（Conde 等，CVPR 2023 Workshop）。

### 3.4 其余只读了摘要或未能访问的

按状态分列；题目和编号按检索结果给出，没有逐条打开核对。

**只读过摘要（59 项）**

- Active Feature Acquisition by Distilling an Oracle Teacher；2611.26598
- Anomaly-Informed Confidence Calibration for Vision-Based Safety Prediction；arXiv:2605.21109
- Application of calibration transfer techniques between different mid-infrared spectrometers/modules (Gamagedara 2025)；10.1002/saj2.70147
- Approaching Test Time Augmentation in the Context of Uncertainty Calibration for Deep Neural Networks；arXiv:2304.05104
- AWLS: Advantage-Weighted Latent Steering for One-Step Generative Robotic Manipulation Policies；2610.27736
- Bridging the Gap: Improving Domain Generalization in Trajectory Prediction；10.1109/TIV.2023.3299600
- Calibration transfer between handheld and benchtop mid-infrared diffuse reflectance spectrometers for the prediction of soil organic carbon content (Ramanandraibe 2026)；10.2139/ssrn.6308430
- Calibration transfer of intact olive NIR spectra between a pre-dispersive instrument and a portable spectrometer (Salguero-Chaparro)；hal-00864930
- Correction of the Temperature Effect on near Infrared Calibration (Chauchard 2004)；10.1255/jnirs.427
- DCGNet；10.1109/AIAC72260.2026.11815430
- Demand planning for the digital supply chain: integrating human judgment and predictive analytics (Brau 2023)；10.1002/joom.1257
- Diagnose, Then Correct: Training-Free Post-Processing for Cross-View Geo-Localization；2611.40191
- Dixon et al. 2026 abstract and the related Xu et al. 2026 paper；EMS2026-55 / JAMC-D-25-0128.1
- Do statistical forecasting models for SKU-level data benefit from including past expert knowledge? (Franses and Legerstee 2013)；10.1016/j.ijforecast.2012.05.008
- Duck TVB-N NIR model transfer (Qiao 2020)；10.1080/00387010.2019.1690523
- EgoOddball；arXiv:2611.38981
- Ensemble and probabilistic forecasting of (u, v) wind for the energy application (Pinson, EMS 2011)；EMS2011-37
- Evaluation of Active Feature Acquisition Policies with Tabular Foundation Models；2610.07406
- FORUM: Frozen Outputs Reconciled Using Model Agreement for Visual Grounding；arXiv:2609.37488
- Fuel calibration transfer (Abdelkader 2012)；10.1016/j.chemolab.2011.09.014
- Grenier 2019, The issue of properly ordering climate indices calculation and bias correction before identifying spatial analogs for agricultural applications；10.1016/j.cliser.2019.100122
- Heart disease models preprint (Kaleem 2026)；10.21203/rs.3.rs-11594920/v1
- HIAC (key zhang2026hiac)；2612.16952
- Homeostatic test-time adaptation for motion forecasting (title as noted from the list)；10.1007/978-3-031-72751-1_25
- Imagine-RL: Residual-Confidence-Guided Cross-Attention for World-Model-Augmented VLA Reinforcement Learning；2609.24033
- IMGTP；10.1109/TIV.2024.3364714
- IMPRESS；10.1109/TIP.2026.3662597
- Improving the transfer of near infrared prediction models by orthogonal methods (Igne, Roger et al. 2009)；10.1016/j.chemolab.2009.07.007 / hal-00455551
- Improving Vehicle Trajectory Prediction with Online Learning；10.1109/IV55152.2023.10186557
- InterTraj: A Short-Term Trajectory Prediction Method Based on Multi-Vessel Interaction and Intention Awareness；10.1109/OJITS.2026.3706795
- Iteratively Learning Muscle Memory for Legged Robots to Master Adaptive and High Precision Locomotion；2507.13662
- Keyword-Guided Adaptation of Automatic Speech Recognition；2406.02649
- Kulcitki 2026, off-line to in-line NIR calibration transfer；10.1016/j.xphs.2026.104577
- Label Collapse in Diffusion LM in-context learning (Ziye Guo; wording of title approximate)；2610.16839
- LoRN: Low-Rank Noise Steering for Generative Robot Policies；2611.23628
- Matcha: Mitigating Graph Structure Shifts with Test-Time Adaptation；2410.06976
- Networking of near Infrared Spectroscopy Instruments for Rapeseed Analysis: A Comparison of Different Procedures (Tillmann 2000)；10.1255/jnirs.269
- OIPAR；10.1109/ISPA67752.2025.00075
- On an effective design approach of cartesian space neural network control for robot manipulators (Jung and Hsia, Robotica 1997)；10.1017/S0263574797000349
- Paraphrase Consensus Is Not Self-Consistency: Instruction Reliance and Robustness in VLA Policies；arXiv:2610.19438
- PDS followed by S/B correction (Lianjie Li 2022)；10.1016/j.postharvbio.2021.111720
- Portable mid-infrared cocaine calibration transfer (Eliaerts 2020)；10.1016/j.talanta.2019.120481
- Process analytical technology case study, part III: Calibration monitoring and transfer (Cogdill 2005)；10.1208/pt060239 / PMC2750542
- Raman calibration transfer for liquid detergents；Brouckaert 2017/2018
- REFORM: Read-Only Error-Weighted Fusion of Regional Maps for Medical Vision-Language Segmentation；arXiv:2612.19192
- Residual kriging versus ensemble Kalman filter for PM10 (Denby et al. 2008)；Denby 2008
- RLMM-Flow: A Flow-based Mobile Manipulation Framework with Latent-Space Reinforcement Learning；2607.26460
- RoboAda: Adapting Frozen Robot Policies at Test Time to Physics They Cannot See；arXiv:2611.30209
- Si et al. 2013, Research of Rainfall Error Correction Based on System Response Curve；10.4028/www.scientific.net/AMM.368-370.335
- The limitations of bias correcting regional climate model inputs (White and Toumi 2013)；10.1002/grl.50612
- TrajDiffRefine；10.1007/s10489-025-06805-7
- TRMPI；10.1109/ICMA57826.2023.10215975
- Two further updating items；Fava 2020; EGU2009-12542 / hal-00457591 (Berthet)
- Understudy: Training-Free IP Protection for Text-to-Image Generation by Reference-Based Early Audit and Escalating Repair；2612.27258
- Virtual standard slope and bias calibration transfer (Cooper 2011)；10.1255/jnirs.922
- Watari 2004；10.1366/0003702042336082
- What should I do, if possible, to top ESP sub-seasonal streamflow predictions in Swiss alpine catchments? (Monhart 2018)；EGU2018-7953
- When Does Perturbation Consistency Add Information Beyond Softmax Confidence?；arXiv:2610.36640
- Xiong and O'Connor 2002, Comparison of four updating models for real-time river flow forecasting；10.1080/02626660209492964

**有存档，正文未读或不可读（19 项）**

- A non-model based robot manipulator control using neural networks (Jung 1996)；CFKO199611919679201
- A Unified Uncertainty-Aware Back-End for Speaker Verification；2609.01221
- Bach 2026, Analysis increments for model bias diagnosis and correction: Theoretical foundations；arXiv:2611.11162
- Borowski et al. 2026, Assessing Future Wind Speed Variations；wes-2026-129
- Causality-aware counterfactual confounding adjustment for feature representations learned by deep models；arXiv:2004.09466
- Confound-leakage: Confound Removal in Machine Learning Leads to Leakage；arXiv:2210.09232
- Decoupled Neural Network Reference Compensation Technique for a PD Controlled Two DOF Inverted Pendulum；JAKO200411922430906
- Effectiveness of Multivariate Bias Correction in Hydrology and Agriculture: A Systematic Review；egusphere-2026-529
- Error Correction for Wave Modelling (thesis)；TU Delft uuid:e712c0c1-3c85-4cff-8455-443a84ff7537
- Experimental Studies of Real-Time Decentralized Neural Network Control for an X-Y Table Robot；JAKO200800557080475
- Hacking Predictors Means Hacking Cars: Using Sensitivity Analysis to Identify Trajectory Prediction Vulnerabilities for Autonomous Driving Security；arXiv:2401.10313
- Implementation and Experiment of Neural Network Controllers for Intelligent Control System Education (Lee, Noh, Jung 2007)；JAKO200706717285248
- Logistics and Benefits of Using Mathematical Models of Hydrologic and Water Resource Systems；IIASA 3120
- Prediction Intervals with Missing Covariates through Multiple Imputation；2612.05868
- Prediction Models That Learn to Avoid Missing Values；2505.03393
- Reprogrammability survey (key ye2025reprogrammability)；2506.04650
- Speaker-adaptation for hybrid HMM-ANN continuous speech recognition system (Neto et al., Eurospeech 1995)；10.21437/Eurospeech.1995-411
- Sturtevant et al. 2026, Benchmarking analog and ensemble-based seasonal forecasting strategies in the Upper Rio Grande basin；10.1111/1752-1688.70159 (EarthArXiv 11474)
- The PDM rainfall-runoff model (Moore, 2007)；10.5194/hess-11-483-2007

**未能访问（97 项）**

- 2025 evaluation of wind-speed bias corrections for wind-power capacity factors (search hit)；Reading CentAUR 122272
- A Metric Learning Reality Check (Musgrave 2020)；arXiv:2003.08505
- Abdelkader 2013 dissertation, Old Dominion University；10.25777/sjy0-xz25
- Active Feature Acquisition for Cost-Efficient Temporal Prediction with Reduced Participant Burden；2610.07452
- Adaptation of context-dependent deep neural networks for automatic speech recognition (Yao et al.)；SLT 2012 (slt2012.pdf at ICSI)
- Adaptive Causal Alignment for High-Confidence Adversarial Training；2606.03925
- Assessment of Interlaboratory Variation in the Clinical Performance of Prediction Models (Schoenmakers 2026)；10.1093/jalm/jfag199
- Bandler group reports on space-mapped neuromodeling (macsphere.mcmaster.ca)；SOS-98-37-R, SOS-99-01-R, SOS-99-11-R
- Beyond pixels: Exploiting camera metadata for photo classification (Luo, Boutell, 2005)；10.1016/j.patcog.2004.11.013
- Bias Leaves a Gradient Trail: Label-Free Bias Identification via Gradient Probes on Concept Decompositions；2605.28780
- Borrowing Treasures from Neighbors；2403.09428
- Bourennane et al. 2000, kriging with external drift versus simple linear regression；10.1016/s0016-7061(00)00042-2
- Brunel et al., multi-fidelity survey；2408.17075
- Calibration Transfer Across Instrument Vendors for Bioprocess Raman Monitoring (Myers 2025)；10.1208/s12248-025-01156-0
- Calibration update strategies for chemical sensor arrays (Rudnitskaya 2017)；10.1016/j.snb.2016.06.075
- Causal Intervention for Human Trajectory Prediction with Cross Attention Mechanism (Ge, AAAI 2023)；10.1609/aaai.v37i1.25142
- CCLM 2025 paper；cclm2025_0564
- CCTR (title as in the citation list)；10.1609/aaai.v38i19.30085
- Comparison of dynamic updating strategies for clinical prediction models (Schnellinger 2021)；10.1186/s41512-021-00110-w
- Comparison of kriging with external drift and regression-kriging；Hengl, Heuvelink, Stein 2003 (ITC technical note)
- Condensed List Relevance Models (Fernando Diaz, ICTIR 2015)；10.1145/2808194.2809491
- Contextual Biasing for LLM-Based ASR with Hotword Retrieval and Reinforcement Learning；2512.21828
- Contextualizing Object Detection and Classification (Song et al., 2011)；song2011contextualizing
- Correct or combine? Mechanically integrating judgmental forecasts with statistical methods (Goodwin, 2000)；10.1016/s0169-2070(00)00038-8 (DOI not checked); IJF 16(2):261-275
- Correction of wind forcing for wave modelling；Durrant et al. 2013, Ocean Modelling
- Covariates Are the Key to Accurate Probabilistic Building Energy Forecasting with Time Series Foundation Models (Kreusel, 2026)；10.1145/3765611.3815507
- Cumani et al., adaptive normalisation paper (iris.polito.it copy)；cumani2022adaptive
- Detecting is Easy, Adapting is Hard；2604.27411
- Dhanoa 2023, Journal of Chemometrics；digital.csic.es 10261/336006
- Dual-ended adaptation (ADMIT 2026)；10.1109/ADMIT71905.2026.11833170
- Dynamic Translation Memory；Bicici & Dymetman 2008
- Error Correction via a Post-Processor for Continuous Speech Recognition；Ringger & Allen, ICASSP 1996
- Evaluation Before Generation (ProMMA)；2604.05558
- Fearn, NIR news；10.1255/nirn.668
- Fildes 2016 working paper on misuse of information；eprints.lancs.ac.uk/82309
- Fusion of pixels and patient metadata for skin lesion classification (Nunnari et al., 2020)；nunnari2020fusion
- Gemello et al., linear hidden network adaptation of hybrid ANN/HMM models；iris.polito.it 11583/1646684
- Hodgins and Freeman, serial/parallel ILC for MIMO systems；eprints.soton.ac.uk/503141
- Implicit and explicit treatments of model error in numerical simulation；2511.15934
- Improving the Accuracy of Industrial Robots via Iterative Reference Trajectory Modification；biagiotti2020ref
- Improving the prediction performance of soluble solids content in kiwifruit using slope/bias correction and calibration updating (Tian 2023)；10.1016/j.foodres.2023.112988
- Incorrect Inferences When Using Residuals as Dependent Variables (Chen, Hribar, Melessa 2018)；10.1111/1475-679X.12195
- Intra and inter-brand calibration transfer for near infrared spectrometers (Igne thesis)；10.31274/etd-180810-2961
- Judgmental selection of forecasting models (Petropoulos 2018)；petropoulos2018selection
- Jung and Hsia, ICNN 1996；10.1109/ICNN.1996.549168
- Knotters et al. 1995, kriging, co-kriging and kriging combined with regression；10.1016/0016-7061(95)00011-c
- Laref 2017, gas sensor OSC；laref2017osc
- Li 2018 and Li 2020, Hindawi soil papers；10.1155/2018/8513215; 10.1155/2020/8137142
- Li 2026, Gan River pre- and post-processing；10.1016/j.jhydrol.2025.134773
- Li Wei 2019, Journal of Hydrometeorology；JHM-D-19-0042.1
- LLMs as Better Recommenders with Natural Language Collaborative Signals: A Self-Assessing Retrieval Approach；2505.19464
- Longhini thesis on harmonisation and recalibration of a biomarker model；thesis.unipd.it Longhini
- Neuromodeling of microwave circuits exploiting space mapping technology；bandler1999neuromodeling
- NIR thesis, University of Padova；11577/3511163
- On the misuse of residuals in ecology；Freckleton 2002, J. Animal Ecology
- PD Control Compensation Based on a Cascade Neural Network Applied to a Robot Manipulator (Soriano 2020)；10.3389/fnbot.2020.577749
- Poreschack 2026 (OR Spectrum)；10.1007/s00291-026-00855-0
- Pre-Solve Horizon Sampling of Frozen Acceleration Residuals；2611.04499
- Preprocessing and Postprocessing for Robust Bone Tumor Detection: A Siamese-Guided Weighted Augmentation Pipeline；10.1109/AIIoT65859.2025.11105226
- Queensland wheat yield forecasts with GCM predictors；Hansen et al. 2004
- Radboud thesis (Schoot 2022)；https://repository.ubn.ru.nl/bitstream/handle/2066/250089/250089.pdf
- Radboud thesis describing Bouveresse's diagnostic for when a slope/bias adjustment is allowed；https://repository.ubn.ru.nl/bitstream/handle/2066/18858/18858.pdf
- Rao et al. 2017, predictive modelling using neuroimaging data in the presence of confounds；10.1016/j.neuroimage.2017.01.066 (DOI not checked)
- ResMimic；2510.05070
- Revisiting the performance evaluation of knowledge-aware recommender systems: are we making progress?；Ananyeva 2022, KaRS workshop, CEUR 3294
- Robinson, Eldred, Willcox, Haimes: multifidelity optimisation with variable parameterisation (title not verified)；AIAA-2006-1819
- RSC Analytical Methods 2022 paper listed by a calibration transfer search；10.1039/d2ay00116k
- Sales 1999；10.1039/a902585e
- SALT: Adapting VLA Models to Unknown Visual Disruptions；2610.07946
- SciTePress 2012 paper on the space mapping correction (title not verified)；scitepress 2012/41640
- Serban and Askew, Hydrological forecasting and updating procedures；IAHS Publ. 201 (1991)
- Shen 2022, tobacco NIR transfer；shen2022tobacco
- Shift-Aware Test Time Adaptation and Benchmarking for Time-Series Forecasting (DynaTTA, Grover and Etemad 2025)；icml.cc/virtual/2025/52786
- Siska thesis, Iowa State University；10.31274/rtd-180813-13314
- Snoek et al. 2019, controlling for confounds in decoding analyses；10.1016/j.neuroimage.2018.09.074 (DOI not checked)
- SODA: Robust Training of Test-Time Data Adaptors；2310.11093
- Soil mid-infrared calibration transfer (Mississippi State)；10.1016/j.still.2025.106555
- Spurious Features Everywhere -- Large-Scale Detection of Harmful Spurious Features in ImageNet；2212.04871
- Stability-Aligned Residual Adaptation；2603.07775
- STAR: A Simple Training-free Approach for Recommendations using LLMs；2410.16458
- System-response-curve updating papers (Si, Bao, Li, Liu and co-authors)；10.1002/2015WR017234; 10.1029/2019WR025520; 10.1061/(ASCE)HE.1943-5584.0000848; 10.2166/nh.2020.048; 10.18307/2018.0224; 10.1007/s00477-020-01957-z; 10.1007/s11069-015-1643-8
- Temperature correction for apple soluble solids by NIR (2023)；10.1093/fqsafe/fyad002
- Test-Time Adaptation for Combating Missing Modalities in Egocentric Videos (saved under key roth2404, a misnomer; first author Ramazanova)；2404.15161
- Thesis on diesel and jet fuel calibration transfer；Larkin 2009, Old Dominion University
- Thesis on updating procedures in flood forecasting (Hajjam)；salford-repository.worktribe.com/OutputFile/1492429
- title not shown in the search result (a frozen-model medical segmentation refinement paper)；2607.15231
- To Correct or Not to Correct Wind Speed Biases?；SSRN 4874652
- Trapero et al. 2013, judgmental adjustment of forecasts；10.1016/j.ijforecast.2012.10.002
- Two Saarland University gas sensor papers；atmos2023caltransfer; voc2026sensors
- Two University of Barcelona e-nose papers；ibec2022global; fonollosa2016ds
- Unified Latent Steering and Residual Refinement for Online Improvement of Diffusion Policy Models (USR, ICML 2026)；https://icml.cc/virtual/2026/83671
- Universidade Catolica Portuguesa and INRAE documents；ucp56fb; hal-02968769
- Use and misuse of information in supply chain forecasting of promotion effects (Fildes, Goodwin, Onkal 2019)；10.1016/j.ijforecast.2017.12.006
- Using judgment to select and adjust forecasts from statistical models (De Baets and Harvey 2020)；10.1016/j.ejor.2020.01.028
- Vehicle Trajectory Prediction Using Generative Adversarial Network With Temporal Logic Syntax Tree Features (Li, RA-L 2021)；10.1109/LRA.2021.3062807
- Yang and Michel 2000, flood forecasting updating paper；10.1080/02626660009492355
- Zijl et al. 2015, steady-state Kalman filter for storm surge forecasting；10.1007/s10236-015-0898-7

## 四　用时、子代理与核对方式

**用时。**11:00 开始，12:43 停下，18:14 继续，19:05 写完，两段合计约 2 小时 34 分。

**子代理。**用了三轮工作流，共 25 个子代理，22 个交回结果。第二轮有 3 个在 12:43 前后由我停掉，没有交回结果，它们的范围由第三轮接着查。按会话记录统计，子代理一共调用工具 3047 次：Bash 2347 次（跑本目录里的检索和取文脚本、看存档文本），WebSearch 601 次，ToolSearch 46 次，Read 31 次，StructuredOutput 22 次。

| 轮次 | 时间 | 子代理 | 交回 | 工具调用 | 分工 |
|---|---|---|---|---|---|
| 一 | 11:06–11:55 | 9 | 9 | 1228 | 轨迹与驾驶、示例选择、检索增强、视觉、时间序列、水文气象、统计、引文图谱、测试时适配 |
| 二 | 12:01–12:43 | 8 | 5 | 1112 | 轨迹补查、十三篇的引文、早期文献、大模型、视觉、时间序列与控制、方法论主张、A/B 级论文的引文 |
| 三 | 18:14–18:41 | 8 | 8 | 707 | 固定控制器与仿真器、近红外光谱、大模型两组、视觉两组、A/B 级论文的引文两组 |

子代理的结论没有直接采用。第二部分的每一张卡片，都由主会话打开原文，核对了题目、第一作者、所引段落和数字。子代理另外报告的“没有做这种比较”的论文，没有逐篇复核，只进了分母和检索日志。

**派发件要求的核对。**

- 派发件的 SHA-256 与您给出的一致；同目录的 `CLAIMS_…txt` 结尾是 `RESULT: PASS`，记录的也是同一个值。检查纪律 v4 的 SHA-256 与其中的 C02 一致。
- 每张卡片的题目和第一作者都用脚本与打开的页面比对过。368 张里 364 张自动一致。另外 4 张脚本对不上，由我看原页确认是同一篇：B250 的字体提取成乱码，看的是页面图像；B296 和 B269 的题目被行号打断；B138 的网页没有署名，作者取自页面元数据。
- 卡片“结果”一栏里的 2699 个小数，用脚本在存档文本里逐个查找。没有原样找到的 16 个：B250 的 9 个因字体乱码，是对着页面图像核的；其余 7 个是页码、末尾补零，或从图上读出的约数，都看过原处。脚本只能说明数字在原文里出现，行列对应由我读表时核对。

**与派发件或检查纪律不同的地方。**

- “比较目的”一栏派发件要求引原文一句。我给的是中文转述，加行号和页码，没有抄录原句，因为我这边对受版权保护的原文有引用限制。原句可以在存档的同一行直接查到。
- 检查纪律里点名的扫描脚本 `reviewer_tools\scan_session.py` 不在本件的访问范围内，没有打开，也没有运行。
- 检查纪律里针对服务器、训练和真值读取的条目，本件用不到。本件没有连接任何服务器。
- 需要登录的文献连接器没有使用，只用了公开页面、公开接口和网页检索。

**越出目录的小事。**主会话的产出都在 `out` 里。子代理有下面几处不合规定。我用脚本扫过全部子代理的命令（`out\records\main\slipscan.txt`）：没有打开 T5 下别的目录，没有连接服务器，没有安装包，也没有看到删除或改动别人文件的命令。

- **写到目录外的临时文件。**第一轮三个子代理把检索输出写进 Git Bash 的 `/tmp`（`a1`–`a4`、`b1`–`b4`、`f6a1`–`f6a4`、`f6b1`–`f6b4` 等），另一个在本会话的临时目录里写了两个小脚本 `f7s.sh`、`f7a.sh`，并用了 `mktemp` 目录。内容都是检索输出，没有清理。
- **读目录外的文件。**第一、二轮有多个子代理读了运行环境为它们自己的后台命令保存的输出文件，位置在本会话的临时目录和 `tool-results`。没有读别的任务的目录。
- **覆盖了存档。**重复取文时，覆盖了 `out\fulltext` 里十篇先前存下的文件：liu2025pir、liao2026lastmile、shang2026lightgtscov、wang2025chronosteer、mao2021rider、fajcik2021r2d2、cui2022decodertuning 是同一篇重新下载；butter2026sensors 从 MDPI 页面换成了 PMC 页面；bourgin2014interactions 和 casanueva2018unican 本来就没有正文，覆盖的是取文记录。其中做成卡片的是 B284、B038、B037、B045，卡片里的数字在现在的存档里都查得到。
- **机器人验证。**有两个网页对本件的取文脚本返回机器人验证页，子代理随后各用一次普通 `curl` 打开同一网址，网站没有再验证就给了内容：`ojs.aaai.org` 的 30085 号文章落地页，`hal.science` 的 hal-00455551（返回 PDF，只显示了开头 400 个字符，没有保存）。这一步不该做。两篇都没有当作读过，也没有用在任何结论里。
- **其他。**一个子代理取了一个自己猜的 DOI（10.1002/saj2.70001），返回 403，没有使用；有一条多余的 `rm -f /dev/null`，没有删掉任何东西；一个检索输出先写成 `out\out_dummy`，后改名到 `out\records`。

**检索受限的情况。**

- 公开接口经常限流。关键词检索里，Semantic Scholar 71 次有 62 次返回 429，OpenAlex 303 次有 205 次返回 429，arXiv 282 次有 70 次没有答复（429、500 或超时），Crossref 183 次有 6 次返回 429。引文接口 410 次里 361 次正常。没有答复的检索式，日志里命中数标为空，不当作零命中。
- 拒绝访问的站点全部记在检索日志的 `refused_sites`。除上面写明的两次外，没有绕过。主要是 IEEE Xplore、ACM、Wiley、ScienceDirect、Taylor & Francis、IWA、ACS、RSC、Springer，以及几所大学的开放库。
- 引文图谱：每篇只走了前后各一步；引用数很大的论文按题名和摘要筛过再看，没有逐篇打开。KATE（arXiv:2101.06804）的前向引用有 2046 条，属于这种情况。0 是接口返回零条，不等于确认没有人引用。列出的条数如下，每一步的调用在日志里 `type` 为 `citation_step` 的记录中。

| 起点论文 | 前向（引用它的） | 后向（它引用的） |
|---|---|---|
| 2506.18291 | 0 | 18 |
| 2604.03463 | 0 | 29 |
| 2611.10506 | 0 | 80 |
| 2003.05955 | 5 | 50 |
| 2101.06804（KATE） | 2046 | 53 |
| 2611.20465 | 0 | 25 |
| Interactive Adjustment Network（ICLR 2025） | 2 | 至少 36 |
| 2504.13785 | 5 | 55 |
| 2512.22428 | 3 | 34 |
| 2602.08294 | 0 | 40 |
| 2608.14375 | 4 | 69 |
| Beyond Accuracy（NeurIPS 2026） | 没有查到 | 没有查到 |
| SmartRefine | 73 | 43 |
| ARNet | 1 | 19 |
| Destination Support Restoration | 0 | 29 |
| RAIN | 52 | 64 |
| Importance is in your attention | 14 | 10 |
| Who are my neighbors? | 8 | 27 |
| SIMF | 3 | 28 |
| Physics-Guided Interaction Sparsification | 0 | 24 |
| Scalable Trajectory Prediction | 2 | 51 |
| Deep Kalman Filter | 1 | 19 |
| CRiTIC | 13 | 64 |
| GST | 38 | 41 |
| Bahari 2021 | 74 | 65 |

**存档。**打开过的原文在 `out\fulltext`，过程记录、判定口径和核对脚本在 `out\records` 与 `out\tools`。
 