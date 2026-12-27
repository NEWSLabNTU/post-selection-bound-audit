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

- {{a261230211}}（Tian Zhang，2026）：驾驶规划，按口径为 A 级。改的是生成器的中间条件表示，输出侧是多采样后挑一个。
- {{a260809541}}（Lei Wan，2026）：同一个 MTR 不重训，比较路侧对象在预测之前并入与预测之后合并。
- {{jain2026seeing}}（Gautam Kumar Jain，2026）：同一份场景事实，作为输入或用来检查冻结规划器的输出；输入侧的规划头重新训练过。
- {{a260818035}}（Zongzheng Zhang，2026）：同类交通灯信息，融合进规划器或做成输出端的停车规则；融合的一臂重新训练过。
- {{@pang2023streaming}}、{{@chang2019argoverse}}、{{@marchetti2020mantra}}、{{@liu2026planchange}}：分别是遮挡补位、地图、检索记忆和自车计划，两端都有做法，但都没有问“不改输入行不行”。

检索渠道：arXiv、OpenAlex、Crossref、Semantic Scholar 的公开接口，Zenodo 公开接口，网页检索，以及十三篇和归档各篇的引文前后各一步。主要检索式如下，全部检索式和命中数在检索日志里（范围 1，共 {{Q:1}} 次接口检索）：

{{QLIST}}

### （b）任何领域里，有没有 A 级？

**找到，{{#A}} 篇。**按领域分：

{{ACAT}}

轨迹与运动预测里没有 A 级；驾驶规划有一篇，是 {{a261230211}}。

{{ATABLE}}

表里“数值方向”只按原文报告的平均值写，不含显著性判断。

{{A_NOTE}}

**最早的一篇**是 {{baran2020heatindex}}（Sándor Baran，arXiv 2020 年 1 月），固定的是热指数公式。固定的是学出来的模型的，最早是 {{phipps2020windpp}}（Kaleb Phipps，arXiv 2020 年 9 月）。

**可能更早、但读不到正文的一篇**：Bouveresse、Hartmann、Massart、Last、Prebble，“Standardization of Near-Infrared Spectrometric Instruments”，Analytical Chemistry 68(6)，982–990，1996，doi:10.1021/ac9510595。检索结果转述的摘要说，它比较了修正预测值（斜率/截距）与修正光谱（分段直接标准化），有时前者一样好，并给出判断何时可以用前者代替后者的诊断方法。出版社页面返回 403，没有开放副本，所以不定级。如果正文与这段转述一致，它会比上表各篇早二十多年。

只差一条就够 A 级的 B 级工作，单独列在这里，方便您按自己的口径判断：

- 只差“目的里问到输入改动是否必要”（c5）：{{NEARA}}
- 只差“信息完全相同”（c4 为部分）：{{NEARC4}}
- 只差“预测器固定”（c2）：{{NEARC2}}

### （c）有哪些 B 级？最早的是哪一篇？

**找到，{{#B}} 篇**，全部有卡片。按范围：轨迹与驾驶 {{BN:1}} 篇，大模型上下文与检索 {{BN:2}} 篇，其他固定预测器 {{BN:3}} 篇，预测后处理与统计 {{BN:4}} 篇。

最早的几篇：

- 只看年份，最早的是 {{bell2001part2}}（V. A. Bell，2001，洪水预报）。但它的输入侧其实是替换模型里的滞后流量项，也就是状态更新，c3 只算部分。
- 预测器固定、同一份附带信息、两端配对报告数字的，最早是 {{werner2004climate}}（Kevin Werner，2004 年 12 月）：同一个 Niño-3.4 指数，要么调整气象输入，要么给输出轨迹加权。它的结论明确推荐输出端做法。
- 同年还有 {{@xiong2004updating}}（水文，输入侧重训）和 {{@dardenne2004a}}（近红外光谱，信息只算部分相同）。
- 自然语言处理一侧，最早的是 {{@diaz2005adhoc}}（检索）和 {{@sasaki2008b}}（近邻直接作答）；语音一侧是 {{@li2010inputoutput}}。
- 工程优化与控制一侧，最早的是 {{@cwi11453}}（空间映射）和 {{@butterworth2008afm}}（反馈控制）。

更早但没有读到正文的，见第三部分：水文实时校正的 Refsgaard 1997、WMO-No. 779（1992）、Manley 等 1980，近红外的 Bouveresse 1996 和 1998 年 Analyst 上的一篇（a706694e）。

### （d）有没有 D 级主张？

**找到，{{#D}} 张卡片**，另有 {{DN}} 张 A、B 级卡片兼有主张。

与“先看同信息的输出修正能做到多少”方向一致的：

- {{verkade2015thesis}}（Verkade，2015）：如果修正气象输入能明显提高流量预报，应当再查这份提高在做了流量后处理之后是否还在。
- {{@riskctrl2611}}：证明同样信息下，输出端修正能达到的最低风险不高于中间表示上的残差修正。
- {{fentazi2026audit}}（Fentazi，2026）：建议评测时间序列的测试时适配方法时，必须带上闭式的输出修正作基线。
- {{lindas2025wind}}（Lindas，2025）：讨论风电预报的后处理该放在哪一步，依据 Phipps 等人的结果和自己未列出的实验，只修输出。
- {{kit1000084411}}（Ehret，2012）：观点文章，批评对气候模型输出做偏差订正；文中指出，按同样的理由，合乎逻辑的一步是只修正水文模型的结果。
- {{@yoro2026reprogram}}：主张先弄清冻结响应里已经能恢复多少，再去优化提示。
- {{@wang2026beyondvote}}：主张报告基于检索的上下文学习时，同时给出近邻投票基线。
- {{@cruz2023unprocessing}}：主张新的公平方法要与“后处理最准模型”这一简单基线比较。
- {{@rolf2020smooth}}：把事后平滑当作诊断手段或比较用的基线。
- {{@dinga2020}}：主张在预测上控制混杂，不要在输入特征上调整。
- {{@li2026cosel}}：主张来自另一方的信息不必送进驾驶规划模型，用来挑选输出就够。

方向相反或批评这类做法的：

- {{armstrong1998integration}}（Armstrong 与 Collopy，1998）：主张判断作为输入最有效，用来修改预测结果最差。
- {{@woodworth2017}}：指出只做事后修正可能明显不如在学习时就加约束。
- {{@demissie2011bias}}：指出两步残差回归的估计有偏。
- {{hardt2016equality}}（Hardt，2016）：主张先投入更好的特征和数据，做不到时才用输出后处理。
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

{{DENOM}}

说明：

- “做了”包括 A、B 级，以及 C 级和没有做卡片的同类比较。只有 D 级主张、没有两侧数字的，算在“没有做”里。
- 这些数字只反映我打开过的论文，不能当作整个领域的比例；检索本来就偏向可能做了比较的论文。
- “没有做”的那些，多数由子代理判断，我没有逐篇复核；其中一部分只读了与问题有关的章节。{{DEPTH}}
- 引文图谱（范围 5）和最近八周检索找到的论文，已归进各自领域所属的范围。

最近八周（2026-10-28 至 2026-12-23）的 arXiv 新稿另跑了 {{Q8}} 条检索式，检索式、日期范围和命中数在检索日志里，`by` 为 `main_recent8w`。
