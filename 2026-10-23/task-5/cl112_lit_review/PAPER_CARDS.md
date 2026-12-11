# CL112 文献卡片

**最终交付，保留未核实项；未达到收敛。** A级55项：49篇全文及所提供附录已读，2篇正文已读但补充未取得，4项未取得全文；B级52项：49项直接阅读摘要及实验设定，2项仅出版方公开摘要/设定片段，1项仅摘要所述实验范围、详细设定未取得。两项Zenodo记录仍是书目身份未确认的风险候选，不能称55篇均已核实发表。

按用户最终裁定：A上限60；保留原已读20篇和既有A级；新增A只收轨迹预测的输入agent动作，且有冻结模型/输入oracle或事后最优/随机选择对照之一。#37直接agent删除与随机删除增强，升回A。最后一轮仅从已核实高度重叠的7篇出发；不追查#47/#48/#32，不从新增论文继续滚雪球。C2宽泛范式与C6评估纪律不再主张新颖性。

## A级：51篇有原文阅读卡（其中2篇补充未取得）

### #1 Agent Prioritization for Autonomous Navigation

Khaled S. Refaat; Kai Ding; Natalia Ponomareva; Stéphane Ross；2019（预印本）；arXiv 预印本；[原文](https://arxiv.org/abs/1909.08792)。
阅读：PDF 1–8，全篇，无独立附录。

**任务/数据/模型**：真实驾驶日志回放的规划相关性排序；CNN+GBDT，约5400万训练、1100万测试planning iterations（不同驾驶日志）；非nuPlan预测ADE评估。

**预算/时机/冻结**：§IV/V按排名分配昂贵处理，展示K=1/3/5/10/20/30/40；低优先对象仍用廉价模型处理，不等于彻底从场景删除。排序器独立学习，未定义冻结预测器单动作分析。

**动作/来源**：§III实验标签来自规划器活跃约束改变轨迹的幅度，分三级；另提出黑盒f({ai})与f(空集)差异的逐对象插入定义，但明确留作未来研究。无截断外单换、压紧或尾槽约束。

**Oracle/穷举**：§V用真值相关性排序的IDCG归一化DCG，属于排序理想基准；不是按未来真值误差穷举输入动作所得H。

**部署/留出比较**：§IV用历史、当前属性及上一周期预测和规划（不是未来真值）实时排名；§V在不同日志测试集NDCG@1=.9291，对启发式.4743；没有ADE oracle兑现率。

**删除补入/随机对照**：提出空场景插入影响，未实验比较条件删除/补入F；无随机单删/同场景均匀补入基线。

**统计纪律**：§V不同日志训练/测试，按planning iteration平均；未报告预登记、封存确认、车日聚类或多重比较处理。

**结论**：预算化agent排序、自动离线标签和可部署排序已有早期先例；空场景插入影响定义早于#35，但此文没有该定义的实证。

> Other agents are still being processed using more efficient, and potentially less accurate, models.

定位：§I，PDF p.1

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§III/V优先级和K预算已有，未做固定K单删单换真值上限。|
|C2|部分重叠|§IV/V离线标签训练历史排序、留出比较理想排序；非同动作ADE兑现。|
|C3|部分重叠|§III提出空集与单对象插入之差，未做保留K−1的条件补入或随机超额。|
|C4|相邻|§I低优先对象用廉价模型而非学单删，没有随机单删净收益。|
|C5|相邻|§V排名质量而非日级H/L。|
|C6|相邻|§V独立日志测试，未报告封存车日协议。|

### #2 Identifying Driver Interactions via Conditional Behavior Prediction

Ekaterina Tolstaya; Reza Mahjourian; Carlton Downey; Balakrishnan Varadarajan; Benjamin Sapp; Dragomir Anguelov；2021；ICRA（Semantic Scholar venue 字段）；[原文](https://arxiv.org/abs/2104.09959)。
阅读：1–7，全文含参考文献；无独立附录。

**任务/数据/模型**：车辆行为预测；条件预测与边际预测共用模型。主要为私有真实驾驶数据（训练约 19 million 场景、1.9 billion 车辆样本），另有 Argoverse 评估。主要实验使用 MultiPath 类 GMM 预测器；§V-F 关注 AV 预测。

**预算/时机/冻结**：§III/§V-F：预测最多 20 个最近车辆；重要度实验比较保留 N 个高互信息 agent 与 N 个最近 agent。属于已有预测模型的输入裁剪分析，未为每个裁剪集合重训；不应据此推断整个训练流程等同 CL112 的冻结 AutoBot。

**动作/来源**：§V-F 包括从上下文删除其余 agent，以及仅减少需要输出预测的 agent、仍保留其上下文两种操作。没有从原生距离截断外候选单次换入的定义；没有压紧及尾部槽位约束。

**Oracle/穷举**：§II 定义依赖未来真值的 ΔLL，并以预测分布互信息近似期望交互影响；§V-E 比较历史可得 MI 与未来真值 ΔwADE。不是穷举单次删除/替换的 max(0,max收益) 上限。

**部署/留出比较**：MI 在决策时不使用未来真值。§V-F/Fig.5：N≤4 时按 MI 保留上下文优于最近距离；N 较大时距离更好。第二种仅裁剪输出对象的实验不能当成输入删除收益。未报告在同一合法动作集上的 oracle 兑现率。

**删除补入/随机对照**：有最近距离选择及原预测基线；没有同一被删对象下选入者相对均匀随机截断外候选的精确期望，也没有学习删谁对随机单删。

**统计纪律**：有独立评估数据；Fig.5 为相对原模型误差与 SEM。全文未报告预登记、封存 confirmation、vehicle-day 等权或按日聚类、多重策略选择校正。

**结论**：历史可得交互评分、预算约束下优先选择 agent、评分与真值预测收益的联系均已有直接先例。不能把这些宽泛思想作为首次贡献。

> the interactivity score does not use any future information, while ∆wADE does.

定位：§V-E，PDF p.5

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§V-F 有输入裁剪及误差变化，但没有固定 K 的单删/单换穷举上限。|
|C2|部分重叠|§V-E/F 已用历史可得 MI 做输入优先选择，缺少同动作集 oracle 兑现及封存确认。|
|C3|相邻|§V-F 比较裁剪上下文与仅裁剪输出，未定义删除后补入或 F_excess。|
|C4|部分重叠|§V-F 将重要度裁剪与不裁剪/距离裁剪相比，但不是学习单删对随机单删。|
|C5|部分重叠|§V-E 将 MI 与 ΔwADE 联系起来；没有日级 H—策略排序及 H—L 对照。|
|C6|相邻|§IV/V 有留出评估与 SEM，未报告预登记或 vehicle-day 统计纪律。|

### #3 RAIN: Reinforced Hybrid Attention Inference Network for Motion Forecasting

Jiachen Li; Fan Yang; Hengbo Ma; Srikanth Malla; Masayoshi Tomizuka; Chiho Choi；2021（预印本）；arXiv 预印本；[原文](https://arxiv.org/abs/2108.01316)。
阅读：PDF 1–17，正文及补充§8–11全读。

**任务/数据/模型**：nuScenes车辆/行人联合预测：2s历史→4s，约8k/2k/2k训练/验证/测试，minADE20/minFDE20；另6粒子模拟与Human3.6M骨架。GMP+DDQN硬边选择+LSTM软图注意力生成。

**预算/时机/冻结**：§4.3边数无上下限，可全保留或全删除；预测期间滑窗动态选择。§4.6/附录§8固定GMP，但RL选择器与SGA-MG交替优化；整个预测器并非始终冻结。

**动作/来源**：§4.3逐边保持或翻转，最多10个RL步骤；从全连接图剪边，非单个输入agent身份的压紧/尾槽替换，无外部候选。

**Oracle/穷举**：§6.1粒子模拟true+soft知道真实交互图，作为性能上界；nuScenes无真实图，§11.2明确仅粒子实验用它。没有穷举单动作H，min-of-20是输出轨迹指标。

**部署/留出比较**：§4.3当前历史和节点上下文驱动DDQN；训练奖励用未来真值MSE及改善符号，测试不需真值；nuScenes车辆4s minADE .63(full+soft)→.54(dynamic)，不报告相对输入oracle的兑现率。

**删除补入/随机对照**：比较full+soft、ELBO、static/dynamic、无GMP；无随机agent选择、删除补入分解或随机单删对照。

**统计纪律**：§6.1粒子三独立run均值/SD；nuScenes独立训练/验证/测试。附录参数经验设定；未报告预登记、封存车日或相依校正。

**结论**：学习丢弃冗余agent交互及由预测误差监督已有；局部冻结的交替训练不能等同CL112冻结主模型。粒子真实图上界也不能写成真实驾驶单次输入动作oracle。

> there is no lower/upper bound on the number of selected edges.

定位：§4.3，PDF p.4

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§4.3屏蔽交互边，未固定K且无单换H。|
|C2|部分重叠|§6.1真实图上界仅粒子模拟，§6.2真实驾驶无输入oracle。|
|C3|相邻|§4多边选择无删除补入F或条件随机期望。|
|C4|部分重叠|§4.3/6.2学习边删除对照全连接，预测器交替微调且无随机单删。|
|C5|部分重叠|§6.1全空交互仍可预测均匀运动，未量日级H/L。|
|C6|相邻|§6/11留出和模拟三run，非封存车日纪律。|

### #4 You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction

Osama Makansi; Julius von Kügelgen; Francesco Locatello; Peter Gehler; Dominik Janzing; Thomas Brox; Bernhard Schölkopf；2021 预印本；ICLR 年份待出版方进一步核对；ICLR（Semantic Scholar venue；API year=2021，不据此冒称出版年）；实读 arXiv v1；[原文](https://arxiv.org/abs/2110.05304)。
阅读：1–13，含 Appendix A/B 与参考文献。

**任务/数据/模型**：行人、车辆与篮球运动员轨迹预测；ETH/UCY、SDD、nuScenes、SportVU；Trajectron++/Edge 变体、PECNet、Social-STGCNN。

**预算/时机/冻结**：针对已训练预测器作归因；不是为每个子集重新训练。未设 CL112 的固定 K 输入交换预算；邻居移除通过交互图掩蔽，Edge 变体中的最大数量补齐不等于单次换槽协议。

**动作/来源**：§3.1 删除邻居；§3.3 加入同场景其他时刻或其他场景的随机邻居作为无关特征检验。Appendix B 将被移除邻居替换为另一场篮球比赛的随机 agent，重复多次取平均。

**Oracle/穷举**：Shapley 边际贡献跨联盟平均；包含由预测损失定义的归因。不是按窗口取合法单次动作的最大非负 ADE 收益；没有固定 K 全部单次换入穷举。

**部署/留出比较**：没有预先锁定的可部署输入选择策略及同集 oracle 兑现率；主要解释模型是否使用邻居信息。

**删除补入/随机对照**：Appendix B 明确比较 removal 与 random replacement，是 C3 宽泛删除/替换比较的重要先例；替换来自另一场比赛，非同场景原生截断外候选，且无同一 o 下选择 i 对均匀随机 i 的超额收益。

**统计纪律**：ETH/UCY 五折、标准数据划分和 SportVU 训练/测试；随机置换/替换作归因估计。全文未报告预登记、封存 vehicle-day confirmation 或日等权。

**结论**：常用预测器在部分基准主要依赖目标历史，SportVU 的交互贡献更明显。不能把随机替换邻居、以删除诊断交互贡献称为首次。

> we replace it by a random agent from another game and average over multiple replacements.

定位：Appendix B，PDF p.13

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3/附录 B 已对固定模型删除、替换邻居并量化性能贡献，但无 CL112 单次动作最大值。|
|C2|相邻|§4/5 为解释性分析，没有历史选择器兑现同动作集 oracle。|
|C3|部分重叠|附录 B 直接比较移除与随机替换；跨比赛替换，不是同场景候选 F/F_excess。|
|C4|部分重叠|§3/4 比较有无邻居及归因，未把学习删除作为竞争策略。|
|C5|部分重叠|§3.3/4.4 诊断无关邻居和模型交互敏感性，无日级 H/L。|
|C6|相邻|§4 有标准留出/跨数据评估，未报告预登记或按车日处理相依。|

### #5 Importance is in your attention: agent importance prediction for autonomous driving

Christopher Hazard; Akshay Bhagat; Balarama Raju Buddharaju; Zhongtao Liu; Yunming Shao; Lu Lu; Sammy Omari; Henggang Cui；2022（预印本）；arXiv 预印本；[原文](https://arxiv.org/abs/2204.09121)。
阅读：PDF 1–4，无附录。

**任务/数据/模型**：LaneGCN在nuPlan训练，随机2000验证样本，8s预测；ego预测作为规划代理，非真实规划器。

**预算/时机/冻结**：§3/4使用预训练交互模块，无新增重要度训练标签；未设固定输入K，测试删除后重跑既有模型。

**动作/来源**：§4.2删除注意力排名第1/2/3对象，另全删邻居；无替换或原生截断外来源。重要度是注意力贡献向量L2范数，不只是softmax标量。

**Oracle/穷举**：Table1分别量预测输出之间L2差和对真值预测误差差；无逐窗口全动作最优H，无no-op最大值。

**部署/留出比较**：历史特征产生可部署重要度排序；报告重要度与删除影响Pearson/R²，而非以减少预测误差为目标的策略oracle兑现。

**删除补入/随机对照**：有单删和全删，未有随机删、插入、同o补入超额。

**统计纪律**：随机验证抽样，Table1相关性分析；未报告按车日处理、预登记、封存或多重比较校正。

**结论**：同数据域nuPlan已有单agent移除与真值误差差关联；第1对象注意力与输出变化Pearson .477、与真值误差变化.228，二者不可混同。无固定K单换上限。

> remove each of them, and measure how the predicted ego trajectory will change.

定位：§4.2，PDF p.2

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§4.2真实nuPlan既有模型单删，但无全动作最优H或固定K单换。|
|C2|部分重叠|§3/4历史排序对删除效应关联，不是同动作oracle兑现。|
|C3|相邻|§4.2无插入或随机条件基线。|
|C4|部分重叠|§4.2按注意力选择删除但非学增益且无随机净收益。|
|C5|部分重叠|Table1已区分输出敏感性与真值误差变化，未做日级H/L。|
|C6|相邻|§4.1随机验证2000样本，非封存车日。|

### #6 CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships

Rebecca Roelofs; Liting Sun; Ben Caine; Khaled S. Refaat; Ben Sapp; Scott Ettinger; Wei Chai；2022 预印本；正式年份未以出版方核定；Semantic Scholar venue=ICRA，year=2022；以下以实读 arXiv 版本为准；[原文](https://arxiv.org/abs/2207.03586)。
阅读：1–30，含 Appendix A–L；实读 PDF 标题为 CausalAgents: A Robustness Benchmark for Motion Forecasting，API 另有 using Causal Relationships 后缀。

**任务/数据/模型**：WOMD 的 AV/ego 运动预测；MultiPath++、Wayformer、Scene Transformer 等。五位标注者对 20 秒片段标 causal agent，取保守并集。

**预算/时机/冻结**：既有训练模型上的输入扰动；另训练数据增强变体。无固定 K=14；top-6 指输出预测模式，不是输入邻居预算。

**动作/来源**：§3.3 以 valid mask 移除非因果、等数量随机非因果、静止或因果 agent。通常一次删除多个；没有换入同场景截断外 agent。

**Oracle/穷举**：§3.4 量化扰动前后 minADE 及绝对变化，平均 3/5/8 秒和输出 top-6；改善样本占比不是每窗口 max(0,max_a D(a))。

**部署/留出比较**：DropContext/DropStatic 是训练增强（p 在验证上调节），非决策时部署的学习单删/单换策略。数据增强实验保留一部分标注数据用于测试，但不构成 CL112 封存确认。

**删除补入/随机对照**：RemoveNoncausalEqual 控制数量的随机非因果删除，是数量混杂控制；不能称为均匀随机单删或固定 o 的随机补入期望。

**统计纪律**：标准验证集及增强实验约 70/30 划分；数据量实验重复抽样 3 次；附录涵盖多个结构与指标。20 秒片段包含重叠窗口，文中说明标签复用，未报告 vehicle-day 聚类、预登记或多重比较校正。

**结论**：§4.1 的非因果删除约 43% 样本 minADE 改善，另一些恶化，绝对变化用于避免正负抵消。Appendix L 中 Wayformer 对非因果和因果删除都较不敏感，直接提醒不要把鲁棒性/敏感性当作有效交互选择。

> the perturbed minADE often improves for a large fraction of the examples

定位：§3.4，PDF p.6

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.3/4.1 已在真实数据和公开架构量化删除收益，非固定 K 单删/单换穷举上限。|
|C2|相邻|§4.3 为训练增强，不是锁定历史选择器兑现 oracle。|
|C3|部分重叠|§3.3 有等数量随机删除控制，但无删除后补入及 F_excess。|
|C4|部分重叠|§3.3/4.1 有删除相对不删除结果，没有学习删谁对随机单删。|
|C5|部分重叠|§3.4/附录 L 显式讨论有益/有害变化和因果敏感性，没有日级 H/L。|
|C6|相邻|§3/4/附录有留出与重复抽样，未报告预登记、封存车日确认。|

### #8 SIMMF: Semantics-aware Interactive Multiagent Motion Forecasting for Autonomous Vehicle Driving

Vidyaa Krishnan Nivash; Ahmed H. Qureshi；2023；实读 v2；arXiv 预印本；正式 venue 待 API/出版方核对；[原文](https://arxiv.org/abs/2306.14941)。
阅读：1–7，含全部参考文献，无独立附录。

**任务/数据/模型**：nuScenes 车辆/行人联合预测，按交互 clique 建模，CVAE、全局注意力和时变潜变量；有 closed-loop planning 验证。

**预算/时机/冻结**：§III-A clique 由规则动态裁剪，没有固定邻居 K；K×K 在文中还用作地图尺寸，不能误当 agent 预算。训练整体预测模型，非冻结 AutoBot。

**动作/来源**：§III-A 常速度外推得到最近未来距离，按类型阈值、相对方向、道路隔离线及可能未来车道重叠过滤交互边，构造 clique；没有单次删换的槽位协议或截断外换入。

**Oracle/穷举**：没有输入动作 oracle；多模态最优预测误差是输出样本度量，不是选择上限。训练 posterior 使用未来轨迹不等于运行时使用未来真值。

**部署/留出比较**：§III-A 规则只需历史运动和地图；有去除语义/方向/障碍/重叠等消融，但没有同动作集的 selector-to-oracle 实现比例。

**删除补入/随机对照**：Table IV 比较 w/o S/T/A/B/O/D；无均匀随机删除或随机补入，也没有 F 分解。

**统计纪律**：§IV 按 nuScenes 基准报告误差；未见预登记、封存确认或 vehicle-day 聚类统计。

**结论**：常速度最近接近距离结合语义过滤已有先例。Table II 4 秒 FDE 1.18 对 ScePT 2.14，属于多组件模型比较；Table IV 3.5 秒 w/o D .76 优于 full .93，不能声称每个规则在每个时域均改善。

> These techniques prune the cliques to include only the most relevant agents for decision-making

定位：§III-A，PDF p.3

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§III-A/IV 直接裁剪输入交互并评价误差，缺少固定 K 单删换穷举。|
|C2|部分重叠|§III-A 已用常速度最近距离和语义做历史可得选择，缺少 oracle 兑现与封存。|
|C3|相邻|§IV 规则消融没有删后补入和随机候选精确期望。|
|C4|相邻|§III 为规则剪枝及学习预测器，不是学习删除策略对随机删除。|
|C5|相邻|§IV 组件敏感性不等于 H/L 或日级收益排序。|
|C6|相邻|§IV 常规基准未报告预登记与按日相依处理。|

### #9 Tracing the Influence of Predecessors on Trajectory Prediction

Mengmeng Liu; Hao Cheng; Michael Ying Yang；2023（预印本）；arXiv 预印本；[原文](https://arxiv.org/abs/2308.05634)。
阅读：PDF 1–12，含附录A/B。

**任务/数据/模型**：PnS接GATraj（ETH/UCY留一场景3.2→4.8s）和LAformer（nuScenes2→6s）；min-of20或5/10输出。

**预算/时机/冻结**：§3.3/4.1选top-2前驱编码辅助解码；Fig1明确所有邻居仍参与交互；§3.4联合训练骨干，不冻结。

**动作/来源**：从并发同场景历史邻居选择前驱，替代地图引导模块；附录20m、±90度筛选可回退空前驱；不是删除原生输入或截断外单换。

**Oracle/穷举**：§3.5用目标未来位置与候选历史L2最近做前驱监督标签，非穷举输入动作预测误差oracle；输出best-mode训练/评估也不同于H。

**部署/留出比较**：部署用历史交叉注意力给前驱概率；nuScenes无地图minADE10 1.32→1.19，已有地图.93→.93；无上限兑现率。

**删除补入/随机对照**：对无前驱模块、1/2/3前驱、L1/L2标签、阈值消融；无随机选择、删除/补入分解。

**统计纪律**：§4训练/验证/测试与留一场景；验证超参，无预登记、封存车日、多重校正或依赖处理。

**结论**：同场景历史引导和可学习top-K已有；它增加选择分支、保留全部交互邻居，不能当作固定K输入筛选的同设定先例。

> all the neighboring agents are still considered for interaction modeling in both methods.

定位：Fig.1，PDF p.1

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.3选前驱但Fig1保留所有交互，非固定K单动作H。|
|C2|部分重叠|§3.5真值前驱训练历史选择，无oracle兑现。|
|C3|相邻|附录B可空前驱，无同o补入分解。|
|C4|相邻|§4.3前驱数量消融非学删除净收益。|
|C5|相邻|§4.5候选缺失局限非日级H/L。|
|C6|相邻|§4.1标准留出，无封存车日。|

### #10 Object Importance Estimation using Counterfactual Reasoning for Intelligent Driving

Pranay Gupta; Abhijat Biswas; Henny Admoni; David Held；2023；实读 v2 (2024)；arXiv 预印本；正式 venue 待 API/出版方核对；[原文](https://arxiv.org/abs/2312.02467)。
阅读：1–9，含全部参考文献，无独立附录。

**任务/数据/模型**：CARLA 六条路线中的对象重要度；409 个 13 秒视频，188 名标注者，每视频至少 5 人；642 个重要对象（597 车、45 行人）；以 LAV 预测 ego 路径及人类重要度标签评估。

**预算/时机/冻结**：§IV 使用预训练 LAV；K=20 是预测路点数，并非固定邻居预算。没有保持 K 的输入选择器。

**动作/来源**：§IV-A 删除对象框内 LiDAR 点，比较原预测与删除后预测；§IV-B 还模拟停车、加速、45 度变道及 ego 防御动作。没有同场景截断外候选换入。LAV 忽略车后对象时，以过去 5 步常速度替代。

**Oracle/穷举**：Removal Score 是两次预测路点的距离和，不是预测误差对未来真值的收益，更不是合法单次动作的非负最大值。OTF1 是跨分类阈值最佳 F1，不是输入 oracle。

**部署/留出比较**：移除得分和速度反事实得分可基于观察计算；两者经全数据 min-max 归一化后取最大，行人按距离打分。未部署为输入选择策略或报告 oracle 兑现。

**删除补入/随机对照**：Table II 比较 removal-only、velocity-only 与组合：AP .466/.621/.710。无删除后补入、均匀随机候选精确期望或学习单删对随机单删。

**统计纪律**：§IV/V 人类标注评估与最优阈值 F1；未报告预登记、封存 confirmation、vehicle-day 等权、聚类区间或多重比较校正。全数据归一化及最优阈值不能当作前瞻选择器证据。

**结论**：§V-A Table I AP .710；§V-D 明示预测器错误导致错误重要度。删后预测变化与未来真值误差改善必须分开；其“potential importance”还包含运动反事实危险。

> The Removal Score identifies vehicles that affect the ego vehicle’s trajectory in the current state.

定位：§IV-A，PDF p.4

|主张|等级|依据|
|---|---|---|
|C1|相邻|§IV-A 删除作用由预测差异定义，非未来真值误差收益 oracle。|
|C2|相邻|§IV 给观察可得重要度，但未评估输入选择策略的留出 oracle 兑现。|
|C3|相邻|§IV 有删除和运动扰动，没有删除后同场景补入分解。|
|C4|相邻|§V 重要度评分评估，不是学习删除策略竞争。|
|C5|部分重叠|§IV/V 区分当前影响与潜在危险并诊断预测错误；未比较日级 H/L。|
|C6|相邻|§V 人类标签评估，没有封存确认和按日相依分析。|

### #11 Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient

Shiji Huang; Lei Ye; Min Chen; Wenhai Luo; Dihong Wang; Chenqi Xu; Deyuan Liang；2024 预印本，实读 2025-06-28 v5；IROS（Semantic Scholar venue）；具体出版年不由预印本年份推断；[原文](https://arxiv.org/abs/2405.13152)。
阅读：1–8，全文含参考文献；无附录；PDF p.6 已渲染核对勾选列。

**任务/数据/模型**：单目标车辆/混合交通预测；INTERACTION、highD、CitySim；ASPILin CVAE 类预测器，Lin 预测未来车道，物理 closeness 代替学习注意力。

**预算/时机/冻结**：§III-B/Algorithm 1 选择 SL/FL/FF/ML 四类各至多一个邻居，构成固定 4 个语义槽及目标；每个历史时刻选择。使用半径阈值 D 再按车道类别选择，整体模型训练，不是冻结 AutoBot 的外部选择器。

**动作/来源**：按已观测状态及预测未来车道筛选 agent、物理软加权。可选到比最近四个更远的对象，但没有相对原生 K 的逐一删除/替换槽位定义。

**Oracle/穷举**：Table V 用真实未来车道（Raw Data）作为理想车道输入，与 Lin/LSTM 车道预测比较；这不是穷举 agent 动作最优的 oracle。

**部署/留出比较**：推理用历史与 Lin 预测车道，不使用真实未来车道。Table III 最近四个 vs 四类车道对象（variants 2/3）改善部分指标；Table V 明确对比可部署预测车道与真值条件（如 INTERACTION minADE6 0.069 vs 0.065）。

**删除补入/随机对照**：四类 agent 逐类消融、最近四个、全部邻居和物理系数消融；无随机删除、同一 o 的随机补入期望或 F_excess。

**统计纪律**：INTERACTION train/validation、highD 7:1:2、CitySim 8:2；INTERACTION 测试含额外 OOD 样本，作者指出泛化限制。未报告预登记、封存一次确认或 vehicle-day 聚类。

**结论**：四槽语义选择、接近速度/最近距离物理相关性以及真实未来车道与预测车道的性能差距均已有先例；训练耦合与 oracle 对象不同，是与 CL112 的实质差别。

> refining agent selection through lane usage can improve model performance

定位：§IV-C.1，PDF p.6

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§III-B/IV-C 有固定四类输入预算和真值车道理想比较，非穷举单删/单换。|
|C2|部分重叠|Table III/V 对比可部署启发式与真值条件，缺冻结同动作集 H 及封存确认。|
|C3|相邻|Table IV 为类别消融，不是删除后从同场景外候选补入。|
|C4|相邻|规则选邻居并训练预测器，无学习单删对随机单删。|
|C5|相邻|§IV-C 分析车道预测误差与最终误差，无按日 H/L 关联。|
|C6|相邻|§IV-A 有数据划分及 OOD 测试，未报告预登记和 vehicle-day 推断。|

### #12 Snapshot: Towards Application-centered Models for Pedestrian Trajectory Prediction in Urban Traffic Environments

Nico Uhlemann; Yipeng Zhou; Tobias Simeon Mohr; Markus Lienkamp；2024 预印本／2025 WACVW；WACVW 2025（Semantic Scholar venue 明载 2025；实读 arXiv v2）；[原文](https://arxiv.org/abs/2409.01971)。
阅读：1–11，全文含参考文献；无附录；PDF p.7 已渲染核对 Table 3。

**任务/数据/模型**：Argoverse 2 城市交通行人单目标预测；自行整理逾百万 7 秒窗口，步进 0.5 秒；Snapshot 140k 参数 Transformer/CNN。1 秒历史、6 秒未来；只计最高概率一条输出，而非多模式 best-of-N。

**预算/时机/冻结**：§3.3 为目标加 7 个邻居的固定 8×21 输入。对比最近距离与由相对位置/速度推得 TTCA、DCA、方位变化的碰撞风险选择。论文未清楚证明 Table 3 各选择变体共享同一个冻结 checkpoint。

**动作/来源**：在场景内挑选 7 个 agent，风险选择可覆盖距离排序忽略的远处高速 agent；同时改变多名邻居，不是先从原生 K 删一个再填尾槽的动作。

**Oracle/穷举**：未报告未来真值穷举最优输入集合或单次动作上限。

**部署/留出比较**：§4.3/Table 3：L2 选择 ADE/FDE=0.565/1.246，碰撞风险=0.548/1.196，无邻居=0.583/1.286；在自建 benchmark test split 报告。未报告 oracle 兑现比例。

**删除补入/随机对照**：包括距离选择与无邻居对照，没有均匀随机删除/补入及固定 o 的增量拆解。

**统计纪律**：数据混合重划分为 80/10/10，滑动窗口存在重叠可能；实读文本未清楚说明划分是否按原始场景隔离。未报告按车日相依或封存预登记。

**结论**：固定少量邻居、历史动力学碰撞风险、相对距离选择的精度收益已有实证；不能声称 CV 最近接近距离类输入筛选本身新颖。

> the selection of surrounding agents based on collision risk offers a noticeable advantage.

定位：§4.3，PDF p.7

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.3 固定 7 个邻居并换选场景内对象，缺事后穷举上限和冻结单次动作。|
|C2|部分重叠|§4.3 历史可得风险选择在测试集优于距离，缺同集 oracle 与封存确认。|
|C3|相邻|§4.3 无邻居对照不同于固定 o 的删除—补入增量拆解。|
|C4|相邻|§3/4 是规则选择而非学习单删，没有随机删除优势评估。|
|C5|无关|全文未报告日级 headroom/策略排序或最坏动作损失。|
|C6|相邻|§3/4 有 train/validation/test；重叠窗口的独立划分与车日封存未明确。|

### #13 Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving

Ehsan Ahmadi; Ray Mercurius; Soheil Alizadeh; Kasra Rezaee; Amir Rasouli；2024；实读 v2 (2025)；arXiv 预印本；正式 venue 待 API/出版方核对；[原文](https://arxiv.org/abs/2410.07191)。
阅读：1–8，含全部参考文献，无独立附录。

**任务/数据/模型**：CRiTIC 在 WOMD 做 AV/多目标预测（1.1秒→8秒），INTERACTION 做域泛化（1秒→3秒）；MTR 主干、AgentNet 与因果发现网络 CDN。

**预算/时机/冻结**：§IV 重训整体模型；对 DAE 的 Stop Gradient 仅阻止辅助损失直接改变表示，不是冻结预测器。推理阈值控制因果图边密度，没有固定邻居 K。

**动作/来源**：§IV-C 训练时因果 attention gating 与非因果通道噪声，推理噪声尺度归零、阈值离散化图；§V 按 CausalAgents 标签 RemoveNonCausal 删除所有非因果对象。无单次替换或截断外候选。

**Oracle/穷举**：§V 的 Δ-metric 是每样本原/扰动误差差的绝对值后平均，不是有符号动作净收益；没有穷举 oracle。

**部署/留出比较**：CDN 用历史表征推断关系，推理可调图密度；没有同动作集下与未来真值 oracle 的前瞻兑现对比。

**删除补入/随机对照**：Table IV 去 DAE/CDN 组件；RemoveNonCausal 使用标签，不等于学习单删与随机单删。没有删除—补入分解。

**统计纪律**：WOMD validation/test 和 INTERACTION 域划分；没有预登记、封存一次性确认、vehicle-day 等权/聚类或多重比较校正。

**结论**：§V/Fig.3 明确指出完全忽略社交也能得到 100% 删除鲁棒性，须结合关注程度判断；此论点对 C5 的敏感性解释是直接先例。Table IV 鲁棒性改善同时有 mAP 下降，不宜等同预测净收益。

> For instance, for a socially ignorant (zero sparsity), we can achieve 100% robustness, but this is not favorable.

定位：§V-B，PDF p.5

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§V 删除非因果输入并测误差变化，没有固定 K 单删换最大非负收益。|
|C2|部分重叠|§IV 推理时由历史估计并门控邻居关系，未报告 oracle 兑现或封存。|
|C3|相邻|§V 仅删除扰动，没有同场景补入分解及精确随机基线。|
|C4|部分重叠|§IV 学习门控并与无门控模型比较，但重训且没有随机单删对照。|
|C5|高度重叠|§V-B/Fig.3 已明确“鲁棒”可能仅因忽略交互；覆盖敏感性解释核心，未做日级 H—L。|
|C6|相邻|§V 留出基准与域泛化不等同预登记、封存和按日统计。|

### #14 Scene-Aware Explainable Multimodal Trajectory Prediction

Pei Liu; Haipeng Liu; Xingyu Liu; Yiqun Li; Junlan Chen; Yangfan He; Jun Ma；2024（预印本）；arXiv 预印本；[原文](https://arxiv.org/abs/2410.16795)。
阅读：PDF 1–7，实读v2（2025-03），无附录。

**任务/数据/模型**：DMTP条件扩散+场景编码+GRU/KAN解码，WOMD576012个9s序列，1s→8s，联合minSADE/minSFDE/sMR/mAP。

**预算/时机/冻结**：未限定固定agent K；训练完整预测器，在测试集作事后特征归因，无独立部署筛选器。

**动作/来源**：§III-E用静止不交互agent替代目标历史基线，邻居/交通灯/地图用缺失基线，近似Shapley；未给具体子集采样数。模块消融另见IV-E/F。

**Oracle/穷举**：§III-D/E未来真值参与误差归因，近似Shapley不是全部单删单换max收益；未穷举H。

**部署/留出比较**：无由归因训练历史选择器或oracle兑现；报告特征组全局及场景重要度。

**删除补入/随机对照**：特征存在/缺失归因，不分固定同o删除与补入，无均匀随机agent对照。

**统计纪律**：§IV训练/验证/测试，未报告预登记、封存、车日聚类、多重校正；Shapley近似细节不足，不补猜。

**结论**：在真实驾驶联合预测中做真值辅助事后归因；全局按场景内最大再跨场景平均，不是day权重H。不能将作者关于解释性证明鲁棒性的论断当作已建立因果结论。

> we modify the Shapley Value method by using a static, non-interacting agent as the baseline.

定位：§III-E，PDF p.4

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§III-E/IV-D输入缺失的真值辅助归因，无单动作最优H。|
|C2|相邻|§IV-D事后解释，无可部署选择与oracle对齐。|
|C3|部分重叠|§III-E有缺失基线贡献，无固定o的F_excess。|
|C4|相邻|§IV-E模块消融非学删agent竞争策略。|
|C5|部分重叠|§IV-D已分析场景重要度差异，不是日级H/L。|
|C6|相邻|§IV未报告封存车日协议。|

### #15 Co-MTP: A Cooperative Trajectory Prediction Framework with Multi-Temporal Fusion for Autonomous Driving

Xinyu Zhang; Zewei Zhou; Zhaoyi Wang; Yangjie Ji; Yanjun Huang; Hong Chen；2025；实读 v3；arXiv 预印本；正式 venue 待 API/出版方核对；[原文](https://arxiv.org/abs/2502.16589)。
阅读：1–7，含全部参考文献，无独立附录。

**任务/数据/模型**：V2X-Seq 车路协同多模态周车预测；超过 5 万个 10 秒片段，每片切 20 样本，3 秒历史预测 5 秒、降采样至 5 Hz。异质图融合车端/路端历史、AV 规划和路端未来预测。

**预算/时机/冻结**：§III-B 每节点最多 32 邻接边并有距离限制，不是固定 14 邻居单换；保留所有原始路端对象历史节点。端到端训练图融合模型，未冻结既有预测器。

**动作/来源**：多视角特征融合、图邻域限制和注意力；没有定义删除/替换单个输入或截断外同场景候选动作。

**Oracle/穷举**：无合法动作收益穷举或非负 headroom；多模态 minADE 为输出预测评价。§III-A 用 ego 未来真值的五次插值模拟规划输入，不能把完整实验称为历史信息限定。

**部署/留出比较**：学习时空注意力与规划条件融合，非独立可部署 agent 选择器；无同动作集 oracle 对比。

**删除补入/随机对照**：Table II 移除多视角/未来信息组件；没有固定被删者下选入相对随机的对照或学习删谁对随机删谁。

**统计纪律**：§IV 未明确 vehicle-day 封存、等权或聚类推断；切片有重叠但文本不足以断言跨 split 泄漏。无预登记或多重比较校正说明。

**结论**：Table I minADE .76；这反映多视角与未来规划条件框架，不能归为冻结模型的输入选择净收益。Tables III/IV 测 .2m 噪声与 .5s 延迟，没有 H/L 分析。

> All the original objects’ history trajectories from the infrastructure are encoded in the graph nodes.

定位：§III-B，PDF p.3

|主张|等级|依据|
|---|---|---|
|C1|相邻|§III/IV 是协同融合，没有动作穷举上限。|
|C2|相邻|§III-A 使用真值模拟规划，不是仅历史输入选择器的 oracle 兑现。|
|C3|相邻|§IV 组件添加消融不等于固定被删对象的 F/F_excess。|
|C4|无关|§III/IV 未定义学习删除竞争策略。|
|C5|相邻|§IV 噪声/延迟鲁棒性没有日级 H—L 或收益关联。|
|C6|相邻|§IV 基准评估未报告预登记、封存或按日处理相依。|

### #16 IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming

Jiawei Sun; Xibin Yue; Jiahui Li; Tianle Shen; Chengran Yuan; Shuo Sun; Sheng Guo; Quanyun Zhou; Marcelo H. Ang Jr；2025；实读 v4 (2026)；arXiv 预印本；RA-L 出版信息待 API/出版方核对；[原文](https://arxiv.org/abs/2504.09103)。
阅读：1–19，正文、参考文献和 Supplementary §§1–9 全部。

**任务/数据/模型**：WOMD marginal/joint motion forecasting，1.1秒历史→8秒未来；Argoverse 1/2 的 SIMPL/HiVT 集成；私有 870万训练/100万验证片段及实车部署。RMP-YOLO 编码、MTR 解码、意图与向量占用联合预测。

**预算/时机/冻结**：§3.3/附录4：编码器 KNN=16；解码器每模态 top-m=24 agent、top-n=192 map polyline。整体模型联合训练，不是冻结预测器输入端的固定 K 单次交换。

**动作/来源**：§3.3.3/4 由预测意图和占用分数剪枝解码上下文；意图权重 [0,1,1,1]，分别对应 ignore/nearby/overtaking/yielding。候选来自场景已编码对象，没有原生 K 外单次换入、保序压紧或删除后尾槽补入协议。

**Oracle/穷举**：无输入动作穷举上限。训练 winner-take-all 选择最接近真值的输出模态；附录算法用未来轨迹构造监督标签，但运行时使用预测意图，不能把训练标签误称推理泄漏或动作 oracle。

**部署/留出比较**：历史及地图生成的意图/占用分数用于推理期选择；Table 3 validation 对 all-agent、braid、二类/四类筛选及地图过滤作比较；没有同动作集的事后 oracle 兑现率和封存确认。

**删除补入/随机对照**：Table 3 从 all+dynamic 到 YOIN+occupancy，minADE .5718→.5652；没有均匀随机删/补、F 或 F_excess。训练模型参数不同（69.469M 对48.944M），不能当同一冻结模型上的纯输入净收益。

**统计纪律**：标准训练/验证/测试，Fig.6 在 validation 扫选择数量；未报告预登记、一次性封存 confirmation 或 vehicle-day 等权/聚类与多重比较校正。

**结论**：已有显式固定数量 agent 筛选与预测收益/效率权衡。Fig.6 最佳数量24，平均原始43.85；Table3最终18.27ms比braid23.92ms快，但比all baseline14.67ms慢，不能泛称比全部输入更快。

> We then select the top-m highest-scoring agents for downstream trajectory decoding.

定位：§3.3.3，PDF p.5

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3/4 有固定数量输入上下文裁剪与误差比较，未穷举冻结模型单删换。|
|C2|部分重叠|§3.3/4.3 以历史可得预测意图选择 top-m，并有留出收益；没有同集 oracle 兑现。|
|C3|相邻|Table3 agent/map 组件消融未定义删除与补入分解。|
|C4|部分重叠|§4.3 学习筛选与 all-agent 比较，但重训且缺随机单删。|
|C5|相邻|Fig.6 数量敏感性不是日级 headroom/策略收益或 H/L。|
|C6|相邻|§4 为常规验证测试，未报告预登记及按日相依处理。|

### #17 ProxySPEX: Inference-Efficient Interpretability via Sparse Feature Interactions in LLMs

Landon Butler; Abhineet Agarwal; Justin Singh Kang; Yigit Efe Erginbas; Bin Yu; Kannan Ramchandran；2025；实读v2；arXiv预印本；正文标NeurIPS2025，正式venue以API核对为准；[原文](https://arxiv.org/abs/2505.17495)。
阅读：1–35，全文、附录A–C及checklist。

**任务/数据/模型**：LLM/CLIP输入归因、CIFAR-10训练数据归因、MMLU attention-head剪枝；不是驾驶或轨迹预测。代理GBT拟合mask查询输出，稀疏Fourier表示求交互。

**预算/时机/冻结**：§4.2固定删除r个feature；§5.2/C.2在三层共96heads中保留50/66/83%。输入归因/heads消融使用既有模型，无逐mask重训；但§5.1数据归因对每个训练子集重新训练ResNet，必须区分。

**动作/来源**：token/patch mask、heads输出置零并按层保留比例重缩放；训练数据子集删除。没有同场景agent单删/单换或outside-K候选。

**Oracle/穷举**：§4.2/A.3整数规划最大化代理预测的绝对输出变化，不是真模型合法动作穷举；§C.2 Best-of-N从5000随机子集中按训练准确率择优，再到测试评估，既非测试oracle也非穷举。§4.3 10000-mask KernelSHAP是近似归因参考真值。

**部署/留出比较**：§C.2 MMLU231题：前120拟合代理和选head子集，余111评估；选择为跨样本固定子集而非每实例历史selector。不同删除数量在测试画曲线；没有与真值穷举oracle相同动作集的兑现率。

**删除补入/随机对照**：§5.2/C.2无剪枝、LASSO及Best-of-5000随机搜索基线；Best-of-N不是均匀随机单删的精确期望。无删除后补入及F_excess。

**统计纪律**：§3.3/B.1代理5-foldCV；§4 faithfulness每输入1000test masks；Shapley图10次运行SD。§C.2独立训练/测试题，未见预登记、封存一次确认、依赖聚类或多重比较校正。

**结论**：已将学到的交互代理用于固定基数删除优化，并检验留出性能；与只报告解释分数不同。不能把其代理argmax或Best-of-N误写为输入真值oracle。正文HotpotQA/DROP模型8B与附录B.1的3.2-3B配置冲突，记录而不凭猜测统一。

> we split this data into two sets—training split

定位：附录C.2，PDF p.28（短句摘录；完整划分见卡片）

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§4.2/A.3求固定基数删除最优，但作用于代理且非轨迹真值穷举。|
|C2|部分重叠|§C.2训练选子集后留出测试，非逐实例输入选择或oracle兑现。|
|C3|相邻|§C.2随机子集搜索无删除后补入分解。|
|C4|部分重叠|§5.2/C.2学习删head与无删及Best-of-N竞争；非随机单删精确期望。|
|C5|部分重叠|§4.2区分代理输出变化与真实响应，§6讨论代理失真；无日级H/L。|
|C6|部分重叠|§C.2明示训练选集与独立测试，但无预登记封存或按日依赖。|

### #18 Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction

Yota Urano; Hiromu Taketsugu; Norimichi Ukita；2025；arXiv 预印本（未核定正式 venue）；[原文](https://arxiv.org/abs/2506.18291)。
阅读：1–5，全文含参考文献；无附录；PDF p.4 已渲染核对表 1/2。

**任务/数据/模型**：JRDB 行人单目标轨迹预测；Social-Transmotion 预测器加 Importance Estimator；9 步历史、12 步未来，2.5 Hz（未来 4.8 秒），历史位置及 2D 框。

**预算/时机/冻结**：输入人数随场景及阈值变化，无固定 K。§3.3 先训练预测器再训练估计器，但未明确声明所有预测器参数在后阶段始终冻结，不据此强推冻结。

**动作/来源**：学习每个邻居的重要度，训练用 Gumbel-Softmax，推理阈值 0.5 排除 agent；可删多个，不加入原截断外候选。

**Oracle/穷举**：§5/Table 2 对每场景逐人屏蔽、根据真值挑选最准预测，明确单次删除最优诊断。基线用所有人；文中未明确把 no-op 纳入 oracle 候选，也未说明 ADE/FDE 是否共用同一个最优动作。

**部署/留出比较**：同篇提出只依赖观测的学习删除模块，但 learned mask 可以多删，与单删 oracle 动作集不一致。Table 1 ADE 0.376→0.377、FDE 0.741→0.747，不能声称实现精度收益；平均 FLOPs 降 8.1%。

**删除补入/随机对照**：Table 2 单删 oracle：ADE 0.376→0.314、FDE 0.741→0.589。没有学习删谁相对均匀随机单删、没有补入或 F_excess。

**统计纪律**：沿用 JRDB/Social-Transmotion 实验划分；报告总体平均误差和 FLOPs。未报告按车日相依、预登记、封存一次确认或多重比较校正。

**结论**：C1 中“穷举单删，真值选最优、展示可改善空间”已经直接存在；同篇 oracle 改善与学习选择器未改善精度也是 C2 的重要反例。

> masking each person one at a time and selecting the prediction with the highest accuracy for each test scene.

定位：§5，PDF p.4

|主张|等级|依据|
|---|---|---|
|C1|高度重叠|§5/Table 2 已逐人单删并用真值选最优；仍缺固定 K 单换、截断外候选和 nuPlan。|
|C2|部分重叠|§4.2/5 同篇有 oracle 与历史学习删除，但动作集不一致且学习器 ADE 微恶化。|
|C3|相邻|§5 只有删除，没有空槽补入或同一 o 下随机换入基线。|
|C4|高度重叠|§3/4.2 已把学习删除与不删除相比较；尚未比较随机单删，也非固定一次动作。|
|C5|相邻|§4/5 报告总体精度与人数/FLOPs，未建立日级 H/L 关联。|
|C6|相邻|§4 标准实验划分，未报告预登记、封存确认、vehicle-day 相依。|

### #19 RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving

Carlo Bosio; Greg Woelki; Noureldin Hendy; Nicholas Roy; Byungsoo Kim；2025；arXiv 预印本；页眉 Submitted to ICLR 2026 不是录用证据；[原文](https://arxiv.org/abs/2509.19789)。
阅读：1–10，全文含参考文献；无附录。

**任务/数据/模型**：自动驾驶闭环规划而非离线轨迹预测损失；私有约 2 million 个 10 秒训练场景、12k 评估场景，来自 LV/SEA/SF/SLAC。已有驾驶策略加 RL relevance scorer。

**预算/时机/冻结**：§3 明确驾驶策略冻结。训练随机 k，部署按分数取 top-k；固定 k=10 有定量表。候选为完整场景中的 agent，无原生距离 K 截断外单换限制。

**动作/来源**：每时间步选择 k 个 agent，其他输入掩蔽；一次可删许多，后续动作改变环境状态，是闭环 MDP。

**Oracle/穷举**：没有未来真值穷举最优输入集合或单次动作上限。Attribution 基线做 N+1 次前向，计算省略各 agent 后动作分布 JS divergence；这不是按任务误差取最优的 oracle。

**部署/留出比较**：使用当前场景、历史状态、路网与路线，不用未来真值。§5/6 在留出场景闭环评估；k=10 时碰撞率 RDAR full scene 0.77%、closest-k 1.34%、random-k 12.5%、不筛选 0.68%。

**删除补入/随机对照**：同 k 有 closest/random/attribution，并有完整输入基线；已把学习筛选当作实际竞争策略。但目标是保持驾驶性能/节省计算，不是离线 ego ADE 净正收益；random-k 不等于单删均匀随机。

**统计纪律**：2m/12k 分离；训练与验证不按地点隔离，可能同地点不同时间。未报告预登记、按车日封存确认、日等权或策略多重比较校正。

**结论**：“冻结已有模型后训练 agent 选择器，和随机选择及不筛选比较”已有直接先例；不可借预测/规划任务之别忽略这个方法学先例。

> The RDAR scoring policy is trained in the loop with a frozen, pre-trained driving policy and a simulator.

定位：§1，PDF p.2

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3 冻结模型、top-k 输入筛选；没有单次动作真值穷举上限。|
|C2|部分重叠|§5/6 有可部署学习策略的留出比较，但无同动作集 oracle 兑现。|
|C3|相邻|§5 的 random-k 比较不分删除和补入，不定义 F_excess。|
|C4|高度重叠|§5/Table 1 已把冻结模型的学习输入筛选与随机及不筛选并列；仍非 ADE 单删动作。|
|C5|部分重叠|§2/5 区分输出变化与行为好坏，未计算日级 H/L。|
|C6|相邻|§5 有留出场景，但未报告封存预登记与 vehicle-day 相依处理。|

### #20 Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features

Lu Bowen；2025；arXiv 预印本；[原文](https://arxiv.org/abs/2511.00126)。
阅读：1–13，含 Appendix A–C；PDF p.13 已渲染核对原表矛盾。

**任务/数据/模型**：nuPlan-mini 的 1,287 个 ego 场景；2 秒历史、4 秒未来；LSTM-KF、GameFormer、scene-conditioned Transformer 三专家选一，另有 Qwen3-4B supervisor。

**预算/时机/冻结**：K=3 是专家数，不是输入 agent 数。已有/微调专家固定后学习 gate；无 agent 输入预算和单删/单换动作。

**动作/来源**：选择整条专家预测，基于历史几何、MC-dropout 方差、输入扰动稳定性、物理违例及语义提示；不是更换邻居输入。

**Oracle/穷举**：PDF p.4 定义每样本最小误差专家 oracle，ORR=(Lbaseline−Lgate)/(Lbaseline−Loracle)。三专家 oracle FDE=2.371；文中称它从 validation logs 估计，未提供独立穷举审计证据。

**部署/留出比较**：主表 FDE 2.835→2.567，ORR 57.8%。但 p.6 用 validation ORR 早停、阈值在 validation 确定，p.7 主结果仍为 1,287 validation 场景；不能认定为封存/独立前瞻确认。

**删除补入/随机对照**：有多种 gate、单专家、三专家 oracle 与两专家附录；没有输入删除/补入随机基线。

**统计纪律**：报告 5 runs、95% CI、paired t-test(df=4)，不是按样本/vehicle-day 聚类。正文训练 lr=5e−4/batch128/30epochs、阈值0.4；Appendix A 为 1e−3/64/50、0.3；正文/讨论混用三专家49.6%与两专家27.0%。Table 4 regression FDE=4.4103 优于 baseline4.4548，却列 ORR=−5.2%，与 p.4 公式符号不一致。仅据原文指出不一致，不推定原因。

**结论**：“在轨迹任务量 oracle gap，并报告 history/inference-only selector 兑现比例”明确已有；其具体数值与泛化证据不能无保留照搬。全量 nuPlan、固定输入 agent 动作与封存评估仍是不同问题。

> ORR measures the percentage of the total “Oracle Gap” that our learned gate successfully closes

定位：Problem Setup / Evaluation Metrics，PDF p.4

|主张|等级|依据|
|---|---|---|
|C1|相邻|p.4 为专家池最优预测，不是 agent 输入单删/单换上限。|
|C2|高度重叠|p.4/7 已定义并报告 oracle 实现比例；动作是选专家，评估非封存确认。|
|C3|无关|全文不做输入删除—补入分解。|
|C4|无关|全文没有学习 agent 删除策略。|
|C5|相邻|p.5/8 有扰动稳定性特征和切片，但没有按日 H—收益及 H—L 关系。|
|C6|相邻|p.6/7/12 有多种子 CI，却使用调参 validation 报告主结果，非预登记封存车日评估。|

### #21 V2X-RECT: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction

Xiangyan Kong; Xuecheng Wu; Xiongwei Zhao; Xiaodong Li; Yunyun Shi; Gang Wang; Dingkang Yang; Yang Liu; Hong Chen; Yulong Gao；2025；arXiv 预印本；稿头T-ITS且日期XX不能认定正式出版；[原文](https://arxiv.org/abs/2511.17941)。
阅读：1–14，含参考文献，无独立附录。

**任务/数据/模型**：V2X-Seq 51146个10秒场景，5秒→5秒；V2X-Traj 10102个8秒场景，4秒→4秒；车端/路端多视角联合预测，身份修正、缓存、信号引导attention及双阶段解码。

**预算/时机/冻结**：§III/IV 端到端训练64epochs，不冻结；没有固定输入K，K=6是输出模态。图按空间邻域与信号关系过滤。

**动作/来源**：§III-E.5 为同一信号控制的agent建模关系、过滤无效交互；ID拆分合并属于跟踪纠错，不是删除/替换候选动作。无原生K外单次换入。

**Oracle/穷举**：没有输入oracle、穷举或非负headroom；训练winner-takes-all和评价minADE都是输出模态相关。

**部署/留出比较**：信号当前状态/倒计时、历史运动与地图构造关系，可用于推理；没有预测收益选择器与同动作集oracle比较。

**删除补入/随机对照**：Tables VIII–X 删除ST-A/M-A/SS-A等模块以及信号；无随机删/补、空槽插入或F_excess。无SS-A版本解码阶段仍有社交attention，不能当完全删掉邻居。

**统计纪律**：§IV-A写train/validation且主比较在validation；§IV-D正文称test而Table VIII标题称validation，版本内部不一致。未见预登记、封存或按vehicle-day处理相依/多重比较。

**结论**：Table IX移除信号minADE .58对.53，Table VIII无SS-A .64对.53；这些是架构/特征组件收益，非同一冻结预测器输入动作收益。密度分组稳定性不是H/L分析。

> Experiments demonstrate that SS-A can effectively utilize traffic signal states to filter out irrelevant interactions.

定位：§IV-D，PDF p.12

|主张|等级|依据|
|---|---|---|
|C1|相邻|§III/IV 过滤交互但没有动作oracle。|
|C2|部分重叠|§III-E/IV-D 已用信号语义过滤交互并评估收益，缺冻结与oracle兑现。|
|C3|相邻|Tables VIII–X组件消融不是删除/补入分解。|
|C4|相邻|§IV-D 学习attention消融不是单删与随机单删竞争。|
|C5|相邻|Table V密度敏感性未量化日级H/L。|
|C6|相邻|§IV验证/测试称谓不一致，未见封存预登记及按日推断。|

### #22 Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction

Daniel Jost; Luca Paparusso; Martin Stoll; Jörg Wagner; Raghu Rajan; Joschka Bödecker；2026；arXiv 预印本；PDF 自称 IROS 2026，不单凭页眉确认正式发表；[原文](https://arxiv.org/abs/2604.03463)。
阅读：1–8，含参考文献；arXiv v2。

**任务/数据/模型**：nuScenes：Q-EANet、LAformer；WOMD：MTR、EDA；BeTop 联合双目标。用预测负 NLL 的近似 Shapley 识别有益 super agents 与 confounders。

**预算/时机/冻结**：归因诊断使用现成模型；Shapley 计算只在最多 24 agent 的部分场景做，以限制开销。另提出并训练 CIB 模块，改变预测器；不能把 CIB 结果称为冻结原模型的输入策略。

**动作/来源**：依据归因排序逐步插入 agent，比较全上下文、super agents 子集及无上下文；不是原生固定 K 上单次删除/从截断外换入。

**Oracle/穷举**：§III-A 明说事后需要真值；ApproShapley 采样排列估计联盟贡献。选 super agents 的可改善性能是 hindsight 子集诊断，非穷举合法单次动作 oracle。

**部署/留出比较**：CIB 在训练中缓解上下文混杂；没有 history-only 选择器在同一冻结模型/动作集兑现 Shapley hindsight 收益。

**删除补入/随机对照**：§III-C/§V-A 有 insertion 曲线和 all/super/none 比较。随机基线主要用于模型归因一致性分析，不能移用为随机输入删除/补入策略。

**统计纪律**：nuScenes/WOMD 部分模型 5 个训练种子，BeTop 3 个；WOMD 对 MTR/EDA 使用 20% 数据。未报告预登记、封存车日确认或按日等权。

**结论**：Table I/III 展示移除 confounders 可降低误差；例如 Q-EANet minADE10 1.053→0.961，BeTop joint minADE 0.988→0.912。收益依赖目标、架构和种子；这已经做了宽泛的事后有益子集分析。

> This analysis is performed post-hoc, requiring ground-truth data

定位：§III-A，PDF p.3

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§III/§V 已量化真值辅助的有益上下文子集收益，但非固定 K 单次动作穷举。|
|C2|部分重叠|§V-C 讨论缓解混杂，但 CIB 需训练改模型，未同模型同动作集兑现 oracle。|
|C3|部分重叠|§III-C/§V-A 有插入曲线及无上下文对照，无固定 o 的随机截断外补入。|
|C4|部分重叠|§V-A 的有益子集优于全上下文是删减收益先例，但非可部署学习单删比较。|
|C5|部分重叠|§V-B/D 分析归因稳定性、噪声与移除敏感性，无日级 H/L 关联。|
|C6|相邻|§IV 有多随机种子与留出评估，未报告 CL112 的预登记和车日封存。|

### #23 Not All Agents Matter: From Global Attention Dilution to Risk-Prioritized Game Planning

Kang Ding; Hongsong Wang; Jie Gui; Lei He；2026（预印本）；arXiv 预印本；[原文](https://arxiv.org/abs/2604.05449)。
阅读：PDF 1–17正文与参考文献全读；文中所称补充材料未包含，获取状态另列UNVERIFIED。

**任务/数据/模型**：GameAD端到端驾驶：SparseDrive类查询骨干；nuScenes700/150场景训练/验证，Bench2Drive base1000片段与220路线；开放环规划L2/碰撞/PRE和闭环分数。

**预算/时机/冻结**：§3.2检测top-K/地图top-K′，§3.3各ego模式取risk top-M；正文未给这些具体值。§4.2先感知再端到端训练，非冻结预测器。

**动作/来源**：§3.3对计划与预测agent模式/时刻的最坏碰撞风险选top-M，稀疏交互mask加risk logits；非单次输入删除替换或同场景截断外换入。

**Oracle/穷举**：max是对预测行为模式/时间的风险max，不是未来真值下动作误差oracle；PRE评估用GT障碍盒，不是可部署输入信号。

**部署/留出比较**：推理按感知和预测计算风险；验证比较基线与模块消融，无oracle兑现率。

**删除补入/随机对照**：§4.4模块消融，未报告随机agent选择、单删no-op或删除插入分解。

**统计纪律**：验证集调riskβ/历史帧数，闭环标准220路线；正文无预登记、封存车日、聚类或多重校正。补充未知。

**结论**：风险优先top-M规划交互已有；其minimax风险不能混作CL112真值收益上限，端到端重训也不同于冻结后替换。

> only the M agents with the highest risk values are retained.

定位：§3.3，PDF p.8

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.3风险稀疏agent交互，无固定K单动作H。|
|C2|部分重叠|§4部署风险筛选有留出比较，无同动作oracle。|
|C3|相邻|§3.3多对象mask，无条件补入F。|
|C4|部分重叠|§3.3/4.4筛选及模块消融，无随机单删。|
|C5|相邻|§4.1最坏预测碰撞风险/PRE不同于H与L。|
|C6|相邻|§4验证超参非封存车日；补充未得。|

### #24 Rethinking Foundation Model Collaboration: Enhancing Specialized Models through Proxy Task Reasoning

Hongyi Lin; Yang Liu; Jinhua Zhao; Xiaobo Qu；2026；arXiv 预印本；未核实 ECCV 2026 身份；[原文](https://arxiv.org/abs/2606.31157)。
阅读：1–12，含附录A–C。

**任务/数据/模型**：COCO检测、KITTI三维框、Argoverse轨迹、Cityscapes车类分割；轨迹由HPNet六模态加四扰动构成，Qwen2.5-VL-7B/LoRA选一条。

**预算/时机/冻结**：§3–4 K=10是输出候选预算；既有specialist生成候选，训练LoRA selector，无固定agent输入预算。

**动作/来源**：选择/扰动模型输出假设；历史与地图渲染供VLM比较。没有删除/替换输入邻居或原生K外换入。

**Oracle/穷举**：§4.3.1/Table3同候选集合GT best-of-K为不可部署上限；轨迹oracle ADE .594，specialist1.339，selector.812。有限候选择优；不是穷举输入动作空间。

**部署/留出比较**：附录B.2明确annotated future只用于训练标签与评估、不展示给selector；Table1训练15000轨迹、评估10000。Table3在相同候选集比较随机、confidence、heuristic、LoRA和oracle。

**删除补入/随机对照**：随机候选平均5seeds；confidence继承原模式概率并加扰动惩罚；不是随机agent删除/补入。没有F或F_excess。

**统计纪律**：Table1给训练/评估规模，附录随机打乱candidate ID防固定位置；未见预登记、封存一次确认、vehicle-day加权与聚类推断。Table4在同评价数据展示多种设计消融。

**结论**：C2宽泛叙述已有直接先例：候选覆盖oracle与真实可用selector明确分开。按报告均值计算(1.339-.812)/(1.339-.594)=70.7%为本审计派生量（原文未报ORR），不代表日等权或输入选择。正文p8指出coverage不够且oracle gap仍存在。

> the oracle is a non-deployable upper bound over the same candidate set.

定位：Table3，PDF p.6

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§4.3/Table3量化有限输出候选oracle，非固定输入K单删/单换。|
|C2|高度重叠|§4.3/Table3已对同集合oracle、随机、启发式与学习selector评估；高度仅指宽泛范式，未覆盖输入动作及封存按日协议。|
|C3|相邻|§4.3随机候选对照不等于空槽补入与条件随机补入。|
|C4|相邻|Table3选择输出候选而非学习删输入agent。|
|C5|部分重叠|§5明确candidate coverage不保证selection成功，未做日级H/L。|
|C6|部分重叠|Table1有训练/评估划分，无预登记封存或vehicle-day处理。|

### #30 CaDeT: a Causal Disentanglement Approach for Robust Trajectory Prediction in Autonomous Driving

Mozhgan Pourkeshavarz; Junrui Zhang; Amir Rasouli；2024；CVPR 2024（CVF 出版方）；[原文](https://openaccess.thecvf.com/content/CVPR2024/papers/Pourkeshavarz_CaDeT_a_Causal_Disentanglement_Approach_for_Robust_Trajectory_Prediction_in_CVPR_2024_paper.pdf)。
阅读：正文 PDF 1–11（出版页14874–14884）及 Supplementary 1–3，全读。

**任务/数据/模型**：AGV2 5秒→6秒，WOMD 1秒→8秒，多目标车辆/行人等预测；DyHIN/DyHGT，因果/伪相关潜在表示解耦。

**预算/时机/冻结**：§4.1 所有100m内 agent/lane，非固定 K；6层DyHGT整体训练。推理只用因果表示；不是冻结既有模型的输入筛选。

**动作/来源**：§3 潜在特征软注意力和不确定性驱动干预；§4.3 测全部非因果 agent 删除及历史轨迹对抗扰动。§4.4 M4 随机替换跨节点/时间的潜在 pattern，不是同场景原生 K 外 agent 换入。

**Oracle/穷举**：无合法动作最大收益或穷举 oracle。PRS=[1−平均每样本绝对误差差/原误差]×100，是敏感性指标；minADE_K 的 K 为输出模态数。对抗优化至多100步、最大偏移1，非离散动作穷举。

**部署/留出比较**：推理用已学因果表示；不是历史输入单删换策略，也没有 oracle 兑现比例。训练未来真值用于损失和监督，无证据表明运行时使用未来真值。

**删除补入/随机对照**：Table4 原始/删除全部非因果；Table5 表示/时空/随机潜在干预消融。没有 F/F_excess、均匀截断外补入或学习单删对随机单删。

**统计纪律**：标准train/validation/test，另按城市分离 seen/unseen；表格给±但未说明 vehicle-day 聚类。未见预登记、封存一次确认、按日等权或多重比较校正。

**结论**：鲁棒训练及删除敏感性有直接先例；其 PRS 不保留改善/恶化符号，不能替代净收益或 H/L。Supplement §3 明确干预只增加训练开销，推理仍保留解耦 attention。

> In the inference stage, we only use causal patterns to make predictions.

定位：§3.5，PDF p.5 / 出版页14878

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§4.3 真实数据上删除非因果输入并测变化，但非固定 K 单动作收益上限。|
|C2|相邻|§3.5 使用学习因果表示，不是冻结输入选择器 oracle 兑现。|
|C3|相邻|§4.4 随机潜在 pattern 替换与固定被删者的同场景 agent 补入不同。|
|C4|相邻|§4.3 是标签删除测试，不是学习单删的竞争策略比较。|
|C5|部分重叠|§4.1/4.3 明确定义绝对误差变化与PRS，覆盖敏感性诊断但无日级H/L。|
|C6|相邻|§4.3 有城市留出，未报告预登记或vehicle-day推断。|

### #31 Load-Aware Agent Selection via Delay Prediction in V2X Cooperative Perception

Sumiko Miyata; Takamichi Miyata; Yasir Ali; Irfanullah Khan; Paul Harvey；2026（作者稿）；作者公开稿；作者页面称GLOBECOM 2026 to appear，未据此认定正式出版；[原文](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf)。
阅读：1–6，含全部参考文献，无独立附录。

**任务/数据/模型**：车路协同LiDAR 3D车辆检测而非轨迹预测；V2XSet仿真、2–7个合作agent，2833测试帧；PointPillars与V2X-ViT。

**预算/时机/冻结**：§III 按预测时延≤500ms筛选，数量动态、无固定K；在V2X-ViT融合前筛特征，全文未明确冻结checkpoint或重新训练细节，不能补猜。

**动作/来源**：传输前共享标量GPU负载元数据，以M/G/1非抢占队列模型预测端到端时延，跳过预计超时agent并抑制特征传输；无单次删除替换、截断外换入或固定槽位。

**Oracle/穷举**：无误差最优oracle或穷举；队列期望时延是分析模型预测，不是未来真值感知收益最优。

**部署/留出比较**：当前负载/服务时间等决策时信息可得，规则可部署；§IV比较全融合、不融合和时延过滤，无同动作集oracle兑现。

**删除补入/随机对照**：全融合与ego-only基线；高负载概率p扫描，没有同数量随机删除、随机补入或F分解。

**统计纪律**：§IV 2833帧测试及合成负载p=0到1；没有按日相依、封存确认、预登记或多重比较说明。元数据流量未计入通信测量并明确称开销可忽略。

**结论**：§IV-C p=.5时AP约提升6个百分点、流量约减50%；p=1所有合作agent被排除，结果回到ego-only。覆盖主动剔除有害输入的宽泛思想，但目标是时延与3D检测。

> Only agents in Nactive are selected for subsequent feature exchange and fusion.

定位：§III-B，PDF p.4（变量排版规范化）

|主张|等级|依据|
|---|---|---|
|C1|相邻|§III/IV 协作感知过滤非轨迹误差动作oracle。|
|C2|部分重叠|§III/IV 当前信息驱动选择且比较下游收益，但无固定K或oracle兑现。|
|C3|相邻|§IV 有全融合/不融合，没有固定被删者下补入分解。|
|C4|相邻|§III 队列规则过滤不是学习删除策略。|
|C5|相邻|§IV 负载敏感性扫描不同于日级H/L。|
|C6|相邻|§IV 测试帧评估未采用预登记与按日相依纪律。|

### #34 PlanT: Explainable Planning Transformers via Object-Level Representations

Katrin Renz; Kashyap Chitta; Otniel-Bogdan Mercea; A. Sophia Koepke; Zeynep Akata; Andreas Geiger；2022（API 年份）；Conference on Robot Learning；[原文](https://arxiv.org/abs/2210.14222)。
阅读：正文12页及作者公开补充11页全读。

**任务/数据/模型**：CARLA模仿规划，PlanT对象Transformer与PlanCNN；Longest6闭环DS/RC/IS/车辆碰撞，228k样本起、最多95小时数据。

**预算/时机/冻结**：30m内车辆、两段路线token；联合辅助未来属性训练。相关性评估保持已训模型和执行专家固定，但不是CL112冻结预测ADE实验。

**动作/来源**：§4.3 PlanT注意力选最高对象；PlanCNN逐对象遮蔽后量输出相对原输出L1。仅把选中一个车辆交给规则专家执行，其余车辆隐藏；不是同一预测器的一次删除/替换。

**Oracle/穷举**：RFDS为受限专家DS/全信息专家DS，不是未来真值最优选择；PlanCNN穷举遮蔽衡量输出敏感性而非GT收益H。

**部署/留出比较**：历史/当前对象注意力部署；PlanT选一对象RFDS96.82±2.12%，CNN82.83±6.79%，距离29.13±0.54%；无最优动作兑现率。

**删除补入/随机对照**：注意力、遮蔽敏感性、最近距离比较；无随机单删/随机补入，亦无同o的F分解。

**统计纪律**：正文三次评估均值SD；补充§3.4三训练种子各三评估；补充§2.1规则参数在Longest6子集调优，非封存确认。

**结论**：选择与移除可做规划相关性诊断已有明确先例；关键差别是输出变化、规则专家信息限制与预测真值收益三种量不能互换。

> we restrict the observation of the expert to a single vehicle.

定位：正文§4.3

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§4.3逐对象移除但不是预测真值最优单动作H。|
|C2|部分重叠|§4.3可部署选择对全信息专家，不是同动作oracle。|
|C3|相邻|§4.3无条件插入或随机补入期望。|
|C4|部分重叠|§4.3学注意力选择对象，非学习单删净收益。|
|C5|部分重叠|§4.3输出敏感性与执行效用不同于日级H/L。|
|C6|相邻|补充§2.1/3.4有调参和种子方差，无封存车日。|

### #35 Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis

Luca Lusvarghi; Javier Gozalvez; Pablo Urbano Hidalgo；2026；arXiv 作者后印本；VTC2026-Spring 官方录用列表已匹配（DOI 未核）；[原文](https://arxiv.org/abs/2606.10688)。
阅读：1–5，方法、实验、参考文献完整；无独立附录。

**任务/数据/模型**：SUMO 模拟车辆，CARLA Town01 的 T 字路口地图，Autoware 规划器；LightGBM 预测对象相关性。不是在 CARLA 跑全部动力学（§II/III）。

**预算/时机/冻结**：无固定 K；按道路距离300m收集对象；对象维度与10s模拟未来真值注入固定 Autoware 规划模块；另训练 LightGBM（§II-A/III）。

**动作/来源**：每次将单个对象加入完全空的参考场景，比较5s规划轨迹；没有 CL112 在 K−1 个保留邻居上的空槽补入，也没有同场景截断外单换（§II-B）。

**Oracle/穷举**：逐对象计算规划输出相对空场景的 ADE；这是两条规划轨迹的距离，非相对未来真值的预测损失改善，不取 max/no-op 上限。

**部署/留出比较**：LightGBM 由 ego 状态/目标及对象运动和预测轨迹回归相关性；数据中的对象预测轨迹由 SUMO 向未来推进得到真值，因此实验证据不等于纯历史部署输入。§III-B 仅评估相关性回归，未评估选择后预测收益兑现。

**删除补入/随机对照**：§II-B 显式对比删除与单对象加入空场景，解释两个互相遮蔽重要度的对象；无条件于同一 o 的均匀随机补入对照、无 F_excess。

**统计纪律**：10000 场景，密度50–400辆/km²，80/20训练测试，Bayesian超参搜索、RMSE早停50轮；未说明独立调参集、预登记或按录制日推断（§III-B）。

**结论**：相对空场景做逐对象插入并学习回归影响已有先例；RMSE .5m/R² .79、.9ms/object 是相关性估计，不是预测净收益。作者将其他对象称 confounders，不据此认同所有因果识别主张。

> Instead, we selectively add each object to an empty reference scenario.

定位：§II-B，PDF p.2

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§II-B 逐对象输入干预，度量是规划输出变化，非预测损失最优上限。|
|C2|部分重叠|§III-B 从离线干预监督训练快评分器，但未报部署选择收益或同动作上限。|
|C3|部分重叠|§II-B 明确单对象加入空场景，缺 K−1 条件、随机补入及 F_excess。|
|C4|相邻|§III-C 提议过滤，未实验学习单删竞争策略。|
|C5|部分重叠|§II-B 讨论多对象遮蔽单删影响，未量化 H/L 或日级关系。|
|C6|相邻|§III-B 80/20划分，不是封存车日评估。|

### #37 Contextual Reliability: When Different Features Matter in Different Contexts

Gaurav Ghosal; Amrith Setlur; Daniel S. Brown; Anca D. Dragan; Aditi Raghunathan；2023（API 年份）；International Conference on Machine Learning；[原文](https://arxiv.org/abs/2307.10026)。
阅读：arXiv v1 PDF1–25，正文、参考文献与附录A–E全读。

**任务/数据/模型**：WOMD AV轨迹预测MultiPath++；另有线性模拟、Waterbirds及控制任务。WOMD采用CausalAgents人工无关agent标签。

**预算/时机/冻结**：无固定K；MultiPath++约21M参数在100训练shards重训120epochs；ENP先学习非伪相关标签，再用标签指导增强，非固定预测器的推理输入优化。

**动作/来源**：训练时随机删除被标无关的agents；测试统一移除人工标注无关agents，置零数据和valid字段。无截断外单换。

**Oracle/穷举**：理论部分有Bayes最优比较，WOMD人类标签不是逐动作GT ADE oracle，没有穷举H。

**部署/留出比较**：轻量MultiPath++预测标签准确率84.9%；附录D.3说明WOMD不采用测试时ENP增强，因为测试输入已经人工删去无关agent；不能称其为部署选择器兑现。

**删除补入/随机对照**：Table3比较普通训练、随机删除所有类型agent的增强、人工标注增强、ENP增强；minADE分别.817/.815/.801/.774。无单次删除净收益、同o补入或F_excess。

**统计纪律**：标注数据20%训练、80%测试；线性模拟五次run，未报告车日封存、预登记及相依校正。

**结论**：直接处理预测输入agent删除并有随机删除基线，必须列A；主要结论是上下文相关的增强标签改善重训鲁棒性，不是冻结模型输入最优收益。

> we simply performed random deletion across all agents.

定位：附录D.2，PDF p.24

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§6.3/附录D直接删除输入agent，但重训且无固定K单换H。|
|C2|相邻|§5理论最优及§6.3人类标签不等于同动作输入oracle兑现。|
|C3|相邻|附录D没有条件补入或随机补入差。|
|C4|部分重叠|Table3有学习相关性指导删除与随机删除增强，非推理单删净收益。|
|C5|部分重叠|§3/6讨论上下文依赖及删无关对象的鲁棒性，无日级H/L。|
|C6|相邻|附录D划分标注数据，无封存车日协议。|

### #39 Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving

Manuel Muñoz Sánchez; Emilia Silvas; Jos Elfring; René van de Molengraft；2023（API 年份）；IFAC-PapersOnLine；[原文](https://arxiv.org/abs/2304.01895)。
阅读：PDF 1–6全读，无附录。

**任务/数据/模型**：WOMD轨迹预测，CV/LSTM/MotionCNN/MultiPath++，1s→8s；原验证集三分之一作测试，54903车辆、6958行人、1784骑行者。

**预算/时机/冻结**：先原始训练模型固定测试扰动，后用混合扰动数据重训；无固定agent K。

**动作/来源**：去全部地图、去历史只留最新状态、目标朝向90度错误影响场景坐标；不是删整个agent身份或外部单换。

**Oracle/穷举**：无最优输入动作oracle；minADE为多轨迹输出指标。

**部署/留出比较**：无部署选择策略；检验输入降质与重训鲁棒性。

**删除补入/随机对照**：原始/扰动/重训模型对照，没有随机agent选择或删除补入分解。

**统计纪律**：§3/4标准独立测试，逐轨迹误差差分布、中位数及四分位；无预登记、车日相依或封存。

**结论**：扰动不总导致误差上升，MultiPath++对朝向错误尤其脆弱；重训改善特定扰动不能代表普适鲁棒性。保留既有A级，新增标准下不以agent操作纳入。

> there are a significant number of cases for which the perturbed data leads to better predictions.

定位：§4.3，p.6

|主张|等级|依据|
|---|---|---|
|C1|相邻|§3扰动地图/历史/朝向，非固定K输入身份单换。|
|C2|相邻|§4无oracle和部署选择对齐。|
|C3|相邻|§3无删除与条件补入分解。|
|C4|相邻|§4重训鲁棒模型非学习单删策略。|
|C5|部分重叠|§4.3误差变化异质性与改善先例，但没有日级H/L。|
|C6|相邻|§3测试划分，非封存车日。|

### #40 Multi-agent trajectory prediction with adaptive perception-guided transformers

Ngan Linh Nguyen; Myungsik Yoo；2024；IET Intelligent Transport Systems 18(7),1196–1209（出版方HTML）；[原文](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/itr2.12502)。
阅读：出版方HTML全文§1–5、参考文献及图表说明全读；PDF被拒。

**任务/数据/模型**：PerG/HiVT，Argoverse官方划分，2s→3s，多agent。

**预算/时机/冻结**：§3/4整体训练；50m等面积椭圆，无固定K。

**动作/来源**：§3.3依速度朝向裁剪局部agent/地图边；最终仍全agent全局交互。无单换。

**Oracle/穷举**：§4 min-of-6为输出指标，无输入oracle。

**部署/留出比较**：历史筛边可部署；验证/测试比较HiVT，无oracle兑现率。

**删除补入/随机对照**：§4.4模块、半径、编码级数消融；无随机删除/补入。

**统计纪律**：官方留出、验证调参；未报告封存车日。

**结论**：自适应邻域已有；局部裁边与删除整个输入agent不同。

> we discard the edges that lie outside the elliptical area.

定位：§3.3.1

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.3局部裁边，非冻结K单换上限。|
|C2|相邻|§4无oracle兑现。|
|C3|相邻|§4无条件补入。|
|C4|相邻|§4无学单删/随机删。|
|C5|相邻|§4无日级H/L。|
|C6|相邻|§4官方划分非封存车日。|

### #41 KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving

Rufan Bai; Tianyi Xue; Tiantian Zhou; Weiwei Wu; Changle Li; Yuhuan Lu；2026；CVPR Findings 2026（CVF 官方论文页及 PDF 水印）；[原文](https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html)。
阅读：正文 10 页（980–989）及独立 Appendix A 1 页，均已读。

**任务/数据/模型**：车辆为主的多 agent 轨迹预测，WOMD 与 nuPlan；GameFormer、MTR、BeTop、EDA；历史 1s/2s，预测 8s（§5.1）。

**预算/时机/冻结**：§4.2/4.3 top-K；附录 A 网格 K∈{3,5,10,20}、R∈{5,10,20,30}，最终 K=5 或10。§4.4 明确使用原训练损失训练整合后的基线，非证明冻结模型仅换输入；调参所用 split 未说明。

**动作/来源**：按历史状态嵌入 L2 相似度保留 top-K，另以 TTC/TET/TIT 的安全嵌入相似度选 top-K（不是直接按碰撞风险从大到小）；含局部区域半径 R。不是至多单删/单换，无原生截断外、压紧尾部槽约束；两个过滤器集合组合细节不充分。

**Oracle/穷举**：无每窗口 GT 输入选择 oracle 或全部合法动作穷举；附录 exhaustive 指 K/R 超参数组合，不能写成 oracle。

**部署/留出比较**：§4 只用历史位置/速度/朝向/类型及安全指标；§5.1 有 train/val/test 数量，nuPlan 189377/23672/23672，不是全量 nuPlan 车日确认。无上限兑现率。

**删除补入/随机对照**：Table 3 去除 pos/vel/angle/type/safety；没有同一 o 条件的补入、随机删除/补入精确期望，也没有单删 no-op 策略竞争。

**统计纪律**：未报告预登记、封存一次确认、vehicle-day 等权或聚类推断。附录按预测效果搜索 K/R，未交代锁定集；正文个别口头“all metrics”与 nuPlan MR 小幅变差不一致。

**结论**：直接先例是模型兼容的历史运动/安全驱动输入选择，在真实预测数据上比较准确率与效率；不等于冻结预测器上的单动作 headroom。Table 2 MTR minADE 1.4211→1.2120，同时 MR .3111→.3156。

> only the historical states of the most relevant agents are fed into the model.

定位：§4.1，PDF p.4（983）

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§4/5 固定数量邻居过滤并在 nuPlan 评估，缺单动作真值穷举上限。|
|C2|部分重叠|§4.2/4.3 历史输入选择已做；无同动作 oracle 与封存车日兑现。|
|C3|相邻|§4/5 没有删除/空槽补入的条件分解。|
|C4|部分重叠|§4/5 用筛选与基线比较，但非学习单删对随机单删。|
|C5|相邻|§5.5/6 有失败案例，无日级 H/L 关系。|
|C6|相邻|§5.1/附录 A 有数据划分和网格调参，无指定封存及相依协议。|

### #45 SmartRefine: A Scenario-Adaptive Refinement Framework for Efficient Motion Prediction

Yang Zhou; Hao Shao; Letian Wang; Steven L. Waslander; Hongsheng Li; Yu Liu；2024；待API venue/出版方核定；[原文](http://arxiv.org/abs/2403.11492v2)。
阅读：PDF 1–21，含附录A–G全读；图中乱码文字以图注及表格核对。

**任务/数据/模型**：Argoverse1/2多模态预测，HiVT、ProphNet、mmTransformer、DenseTNT、QCNet骨干；2→3s或5→6s，6输出模式。

**预算/时机/冻结**：新训练refinement模块与quality评分；上下文半径随速度及迭代变化，2–10m，不固定agent K；文本未清楚声明所有骨干参数冻结，不补推。

**动作/来源**：按轨迹锚点检索局部agent/地图，并迭代修正输出；不是只改一次输入。

**Oracle/穷举**：§3.3质量监督以同轨迹各迭代GT误差的最大最小归一化；不是穷举输入动作H，训练用未来真值。

**部署/留出比较**：质量网络只用部署时特征判断是否refine/停止，阈值0.5；Algorithm1质量下降时返回当前结果，不声称回滚至最优。

**删除补入/随机对照**：固定/自适应迭代、半径、锚点和坐标编码消融；无随机agent/单删no-op/条件补入基线。

**统计纪律**：官方训练验证测试；32epoch训练，延迟均值SD不同于模型种子CI；无预登记、封存车日相依。

**结论**：事后质量监督到部署停止已有；附录F指出非每条轨迹都受益。它改变预测架构和多轮输出，不能直接当作CL112单动作兑现率。

> not every trajectory benefits from refinement

定位：附录F，p.14；Fig.11 p.16

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.2局部上下文检索，非固定K单换H。|
|C2|部分重叠|§3.3事后质量标签训练部署停止，无同输入动作oracle兑现。|
|C3|相邻|§3无删除补入分解或精确随机期望。|
|C4|相邻|§4消融非学习单删竞争策略。|
|C5|部分重叠|附录F非每轨迹受益，但无日级H/L。|
|C6|相邻|§4/附录A标准验证调参，无封存车日。|

### #46 A Player Selection Network for Scalable Game-Theoretic Prediction and Planning (PSN Game)

Tianyu Qiu; Eric Ouano; Fernando Palafox; Christian Ellis; David Fridovich-Keil；2025首版；2026 v3；arXiv预印本v3；DOI10.65109/nzap5192对应会议记录，未取得该版全文；[原文](https://arxiv.org/abs/2505.00213)。
阅读：arXiv2505.00213v3 PDF1–20，含附录A–C；2026会议版OpenReview被验证页阻挡。

**任务/数据/模型**：PSN Game新版题名A Player Selection Network for Scalable Game-Theoretic Prediction and Planning；4/10/20agent仿真及CITR行人，1s历史、5s滚动预测/规划。

**预算/时机/冻结**：PSN可阈值.5选可变数量或rank固定1/2邻居；20agent先近邻截至10再PSN；学习mask并通过固定可微博弈求解器训练，非冻结AutoBot。

**动作/来源**：连续mask训练时重权共享代价，推理阈值化剔除玩家及其状态、动力学和目标；不补入截断外agent。

**Oracle/穷举**：已知真值目标和GIN推断目标两组，不是按GT ADE穷举最优子集；All全玩家博弈也不是oracle上界。

**部署/留出比较**：PSN仅用历史位置/状态，GIN估目标；§3.5预测评估只对ego用选择，非ego仍解完整博弈，不能将选择人数当整场景加速倍数。

**删除补入/随机对照**：对距离/kNN/梯度/Hessian/代价演化/BF/CBF/全玩家；无随机删或F分解。

**统计纪律**：模拟训练迁移CITR无微调；表报告bootstrap均值与最大SE，但无车日封存预登记；附录ADE公式写求和而未除步数，度量定义有报告不一致风险。

**结论**：已提供历史驱动学习agent剔除与固定人数启发式对照；不提供同动作集穷举上限或上限兑现。

> For the non-ego agents, we use actions obtained from the full game.

定位：§3.5 p.7

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.2/4筛博弈agent，非固定预测器单删换H。|
|C2|部分重叠|§4比较真值/推断目标，不是最优输入与部署对齐。|
|C3|相邻|§4无删除补入分解。|
|C4|部分重叠|§3.3学习多agent剔除，缺随机单删净优势。|
|C5|相邻|§4无日级H/L。|
|C6|相邻|Tables2–5 bootstrap而非车日封存。|

### #50 Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction

Abhishek Silwal; Anku Jaiswal；2026；待API venue/出版方核定；[原文](https://doi.org/10.47001/irjiet/2026.106001)。
阅读：出版PDF1–25全读，无附录。

**任务/数据/模型**：nuScenes子集ego预测3s→6s，五种LSTM编码解码架构比较，车道6条各20点。

**预算/时机/冻结**：硬筛K=5（距离/TTC），MLP物理门控，整模型联合训练；测试固定模型做全邻居置零/噪声。

**动作/来源**：top5及软门控、全邻居表征置零、ego位置高斯噪声；无截断外替换。

**Oracle/穷举**：无真值最优输入、穷举或H。

**部署/留出比较**：历史距离、相对速度、朝向进入MLP，直接部署；五模型重训结果不能当同冻结模型选谁的净效果。

**删除补入/随机对照**：ego-only、attention、topK、gate、topK+gate重训；固定模型zero-neighbor/zero-lane及高斯噪声；无随机单删/单补入。

**统计纪律**：子集规模与具体划分未清楚报告；早停15，标准化称whole dataset（隔离范围不明）；无封存车日或统计推断。

**结论**：§3.5/4.4全邻居去除后评价预测损失，部分支持输入敏感性先例；全部架构比较不能归因于冻结模型选择收益。

> All of the neighbor representations were replaced by zero tensors

定位：§3.5(b) p.9

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.3 K5及全邻居置零，缺单删换枚举H。|
|C2|相邻|§4.1重训架构比较无oracle兑现。|
|C3|相邻|§3.5全空而非同o补入。|
|C4|部分重叠|§3.4门控学习已有，非随机单删对照。|
|C5|部分重叠|§4.4误差退化和敏感性已有，无H/L。|
|C6|相邻|§3.4数据隔离报告有限，无车日封存。|

### #51 PLMT-Net: A Physics-Aware Lightweight Network for Multi-Agent Trajectory Prediction in Interactive Driving Scenarios

Wan Yu; Fuyun Liu; Huiqi Liu; Ming Chen; Liangliang Zhao；2025；待API venue/出版方核定；[原文](https://doi.org/10.3390/drones9120826)。
阅读：MDPI官方PDF1–26，含附录A.1–A.2全读。

**任务/数据/模型**：PLMT-Net Argoverse1车辆2s→3s；局部时空编码/全局交互/6模态Laplacian解码。

**预算/时机/冻结**：K=ceil(.8候选数)，不是固定agent数；本地交互按距离/速度/方向筛，global仍聚合所有agent编码；端到端训练64epochs。

**动作/来源**：物理评分top80%局部邻居、物理先验attention、门控混合自身和邻居；非原生K中单删换。

**Oracle/穷举**：无输入oracle；best-of6是真值辅助输出指标，不能当选择谁的上限。

**部署/留出比较**：只用历史物理量a=1,b=1,c=.1部署；无同模型oracle兑现。

**删除补入/随机对照**：比较70/80/90%与阈值.1；去物理筛选改50m半径；无随机输入选择、单删/补入分解。

**统计纪律**：官方训练/验证/测试划分，80%由比较结果选择；无封存车日、预登记或依赖统计。

**结论**：已有历史物理先验的top-K邻居筛选，但预算按比例变化，全局路径仍可传其他agent，不能视为冻结模型输入整个agent删除。

> The top K agents ranked by Aij are retained

定位：§3.3.1 p.7

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.3/3.4局部筛邻居并有全局路径，无固定K单动作H。|
|C2|相邻|§4无oracle/selector兑现。|
|C3|相邻|§4.2无条件F。|
|C4|部分重叠|§3.3门控/筛选存在，非随机单删竞争。|
|C5|相邻|§5.2明确噪声鲁棒性留未来，无H/L。|
|C6|相邻|§4官方划分而非封存车日。|

### #52 Trajectory prediction via proposal guided transformer with out way attention

Wei Xu; Ruochen Li; Xiaodong Du; Bingjie Li; Lei Xing；2025；待API venue/出版方核定；[原文](https://doi.org/10.1038/s41598-025-97244-4)。
阅读：出版PDF1–15全读，无另附录。

**任务/数据/模型**：PowFormer：车辆Argoverse2s→3s、TrajNet++及ETH/UCY行人；AutoBot式时空Transformer和learnable proposal多模态。

**预算/时机/冻结**：无固定输入K：符号K有特征维/输出模式等多义；端到端重训。

**动作/来源**：Softmax分母加1，等效零值虚拟对象吸收注意力；全邻居可获极低权重；没有实际删/替换身份或枚举。

**Oracle/穷举**：best-of输出指标不是输入oracle；无事后动作最优。

**部署/留出比较**：历史输入注意力可部署，未在同冻结模型比较策略与上限。

**删除补入/随机对照**：移除OWA/proposal后重训的架构消融，没有输入单删随机或条件F。

**统计纪律**：标准数据训练验证/网格调参，未报告车日封存、相依或预登记。

**结论**：软忽略无关agent先例，和Soft Attention门控相邻。表1 AutoBots与PowFormer minFDE都1.10，正文称提升19%；MR .10也未优于HiVT .09，不能复述作者的这两项优势。

> This allows the entire model to be trained in an end-to-end manner.

定位：Introduction p.1

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|Approach pp4–6软抑制输入交互，非单动作H。|
|C2|相邻|Experiments无oracle部署比较。|
|C3|相邻|Ablation p12无输入删除补入分解。|
|C4|部分重叠|OWA pp4–5学习近零权重，非单删竞争。|
|C5|相邻|Experiments只有注意力图及指标，无H/L诊断。|
|C6|相邻|Experiments p7–12未报告封存车日。|

### #55 Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs

Qiyuan Wu; Katie Z Luo; Bharath Hariharan; Wei-Lun Chao; Mark Campbell；2026；arXiv 预印本；另有ECCV官方接受列表近似题名，身份详见消歧记录；[原文](https://arxiv.org/abs/2606.26424)。
阅读：1–17，全正文及参考文献，无独立附录。

**任务/数据/模型**：NuScenes与WOMD车辆/道路使用者预测；UniTraj框架下Wayformer、MTR-e2e、EMP。分析WTA导致模式过分割与概率不可靠。

**预算/时机/冻结**：§6输出K=64压成M=5，非邻居输入预算；merging无需重训；one-step EM新增两层MLP概率头并在训练集微调，不能笼统称全部模型冻结不改。

**动作/来源**：§5输出轨迹加权聚类合并、NMS/greedy选模式、调整模式概率；输入agent保持原样。

**Oracle/穷举**：§3.1 minADE/minFDE是输出best-of-M；§6将direct training称error lowerbound，但不是逐窗口输入动作穷举oracle，也没有ORR。

**部署/留出比较**：§5–6依据预测轨迹与分数选择；训练集未来用于soft responsibility标签，测试不读GT。Table2–5比较输出策略与direct training，不报告同动作集输入oracle兑现。

**删除补入/随机对照**：greedy/NMS/merging/direct training比较，无随机删/补或空槽分解。

**统计纪律**：§6训练集拟合新增概率头，标准benchmark指标；未明确封存一次确认、预登记、vehicle-day依赖或多重比较。

**结论**：Table4 NuScenes Wayformer greedy minADE5 3.302→2.419；Table5 WOMD greedy4.143→3.804，但miss rate .695→.757，不能泛称所有指标改善。已读全文后判为输出选择相邻工作，保留A卡不倒删。

> only the mode likelihoods are changed, leading to improved selection

定位：§6.2，PDF p.12

|主张|等级|依据|
|---|---|---|
|C1|相邻|§3/6 best-of输出指标非输入动作oracle。|
|C2|部分重叠|§5–6训练头后测试时重新选输出、固定轨迹而更改分数；缺输入选择与oracle兑现。|
|C3|无关|§5–6没有输入删除/补入分解。|
|C4|无关|§6没有学习删除输入agent策略。|
|C5|相邻|§4概率失真分析不是日级H与最坏损失L分析。|
|C6|相邻|§6标准训练/评估无封存按日协议。|

### #56 Human Trajectory Prediction via Counterfactual Analysis

Guangyi Chen; Junlong Li; Jiwen Lu; Jie Zhou；2021；ICCV 2021（S2 引用记录 venue 字段）；实读 arXiv v1；[原文](https://arxiv.org/abs/2107.14202)。
阅读：1–11，含 Appendix A/B 全部内容。

**任务/数据/模型**：行人ETH/UCY，附录SDD；STGAT、Social-STGCNN、PECNet；8步历史/12步未来（§4/附录B）。

**预算/时机/冻结**：无固定agent预算；改变预测模型训练目标，原/反事实两次推理共享权重；非冻结模型仅换输入（§3.3–3.5）。

**动作/来源**：用零/均值/随机向量替换历史轨迹特征或图节点输入，同时固定interaction adjacency，最终输出是factual减counterfactual；非删除指定邻居或外部agent换入（§3.3/3.5）。

**Oracle/穷举**：§4.1 从20个生成输出按GT取最近，仅是min-of-20评估，未比较输入选择oracle或部署收益。

**部署/留出比较**：替换规则训练与推理固定，random训练U[-.1,.1]而测试用期望零；没有选择具体输入agent策略。

**删除补入/随机对照**：Table2 zero/mean/random counterfactual特征；不是对同一被删对象o的同场景随机补入，也未报告F/F_excess。

**统计纪律**：ETH/UCY留一场景、SDD标准train/test；计时重复3次不是精度不确定性。无预登记、封存确认或依赖聚类（§4.1/4.2）。

**结论**：预测任务中反事实替换与差分已做，但差分在输出/特征层，并非CL112的损失收益分解。STGAT复现 .47/.93→.40/.77；全模型重训，不能当frozen输入替换收益。

> we replace the history trajectory features in the system with the imagined trajectory or its embedding.

定位：§3.3，PDF p.4

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.3/3.5轨迹输入反事实替换，非agent身份单换穷举H。|
|C2|相邻|§4.1 min-of-20输出指标不是部署选择兑现上限。|
|C3|相邻|§3.3差分是两次预测输出，不是删除后补入的损失差。|
|C4|相邻|§3.5不学习选择删哪个邻居。|
|C5|部分重叠|§1/3分析环境偏差及社交依赖，不是日级H/L。|
|C6|相邻|§4/附录B有留出场景，无指定封存车日纪律。|

### #57 SocialCircle+: Learning the Angle-based Conditioned Interaction Representation for Pedestrian Trajectory Prediction

Conghao Wong; Beihao Xia; Ziqian Zou; Xinge You；2024；出处待核实；不推断会议；[原文](http://arxiv.org/abs/2409.14984v1)。
阅读：PDF 1–21，含附录A–D全读。

**任务/数据/模型**：SocialCircle+行人ETH/UCY、SDD及NBA；Transformer/MSN/V2/E-V2，街景8→12步0.4s，NBA5→10步；best-of20。

**预算/时机/冻结**：§4.1近50邻居构建角度平均表征；训练改造骨干600epoch；反事实测试固定训练模型。分区数等于历史步数，不等于agent K。

**动作/来源**：§4.3置零社会/物理表征；§4.4额外插入人为线性/曲线邻居、修改场景障碍；不是同场景截断外真实身份替换，新增邻居未配对先删。

**Oracle/穷举**：无动作最优oracle或枚举；best-of20仅输出指标，干预用于解释诊断。

**部署/留出比较**：角度表征历史可用；没有训练部署输入选择器或oracle兑现。

**删除补入/随机对照**：有空社会/物理分支及人工插入，未固定同o估F/F_excess，无均匀随机候选或学单删。

**统计纪律**：ETH/UCY留一，SDD60/20/20视频划分，NBA50k随机样本65/10/25；附录B纠正旧文univ划分不一致；附录D多训练曲线，无车日封存。

**结论**：固定模型人工邻居插入及零干预已有。输出随人工输入变化可证明模型响应，不能仅凭这一点把作者的因果性说法提升为真实人类行为因果识别。

> placing an extra neighbor agent that does not exist in the scene

定位：§4.4 p.11

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§4.4固定模型人工插入，无单次删除替换最优H。|
|C2|相邻|§4只有诊断无部署选择收益。|
|C3|部分重叠|§4.3/4.4零干预及补入先例，无同o均匀随机超额。|
|C4|相邻|§4.3清空社会表征非学习单删。|
|C5|部分重叠|§4.4响应依方向距离速度异质，无日级H/L。|
|C6|相邻|附录B划分纠正及D多次训练，不是封存车日。|

### #58 Learning Adaptive Neighborhoods for Graph Neural Networks

Avishkar Saha; Oscar Mendez; Chris Russell; Richard Bowden；2023；ICCV 2023（CVF官方出版页/补充）；[原文](http://arxiv.org/abs/2307.09065v1)。
阅读：正文10页+CVF补充6页全读。

**任务/数据/模型**：DGG通用图模块，但§4.2实际做ETH/UCY、SDD、SportVU轨迹预测；Social-STGCNN及DAGNet骨干。

**预算/时机/冻结**：§3端到端联合训练图和骨干；每节点连续度数学习后硬化，K可变，不冻结。

**动作/来源**：边排名Gumbel采样、度数高斯重参数、可微top-k，前向离散mask；不是原生输入身份单删/外部单换。

**Oracle/穷举**：节点分类可用真实类别指导图；补充B明确轨迹任务禁用该辅助loss，仅未来轨迹损失，无真实最优图oracle。

**部署/留出比较**：历史特征选择图；补充A.3推理关闭随机噪声，端到端预测误差比较，不报告oracle兑现。

**删除补入/随机对照**：全图、固定度DGM与自适应DGG；随机边扰动只在节点分类鲁棒性，不是轨迹随机单删对照。

**统计纪律**：按骨干公开训练/测试协议；补充详述分类划分，未报告轨迹车日相依、预登记或封存。

**结论**：一般GNN论文确有轨迹预测输入邻居选择实验，必须保留A；ETH/UCY平均ADE/FDE相对骨干改善12.6%/23%，不能写成冻结模型输入上限。

> the training signal is entirely from the downstream task.

定位：补充B.1 p.2

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3/4.2选择轨迹交互邻域，但无固定K冻结单换H。|
|C2|相邻|补充B无轨迹oracle对齐。|
|C3|相邻|§3无删除补入F。|
|C4|部分重叠|§4.2学习删边对照全图，非单删且无随机轨迹对照。|
|C5|相邻|补充A.6随机噪声属分类，不是轨迹H/L。|
|C6|相邻|补充B沿用骨干协议，无封存车日。|

### #59 Soft Attention: Does it Actually Help to Learn Social Interactions in Pedestrian Trajectory Prediction?

Laurent Boucaud; Daniel Aloise; Nicolas Saunier；2021；arXiv 预印本，实读 v1；[原文](https://arxiv.org/abs/2106.15321)。
阅读：1–8 全文含参考文献；无独立附录。

**任务/数据/模型**：行人 ETH/UCY 五场景，8步观察12步预测（3.2s/4.8s）；复现 VAIN、Social-Ways、Social-BiGAT 为单输出 MSE 模型，取消原 GAN（§IV/VI）。

**预算/时机/冻结**：无固定邻居 K；最后观察时刻在场的邻居均可输入，缺失历史零填充；全模型训练及继续微调（§VI）。

**动作/来源**：§V-A 训练时以均匀采样数量及[0,1]随机点轨迹替换全部社交信息；§V-B 为整个 social/trajectory 模块加两个 L0 hard-concrete门，不是逐人单删，随机来源不是其他同场景agent。

**Oracle/穷举**：无输入动作事后最优上限；§IV 批评未来真值挑输出的评估解释，研究自身用单输出，不是 oracle兑现比较。

**部署/留出比较**：训练学门，测试取确定门值；gate置零社交模块；留一场景测试，没有逐窗口单动作选择器。

**删除补入/随机对照**：正常/随机社交/门控三种训练；不是 frozen/no-op vs学习单删与随机单删。

**统计纪律**：§VI 五场景留一测试，另外训练/验证调参；五次重复报均值SD，场景均值平均；无车日、预登记、封存一次确认。

**结论**：§VII Tables II–IV 社交门可置零且精度未差；Social-BiGAT ADE .69→随机.65/门控.62。作者指出门控继续训练可能解释部分改善，不能全部归因于删除。模型数“三/四”及 social-forces/ways 名称有内部不一致。

> The attention gate is consistently set to zero whereas the trajectory gate always keeps its original value of one.

定位：§VII-c，PDF p.5

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§V/VI 随机替换邻居及门控社交输入，非冻结固定K单动作上限。|
|C2|相邻|§VI 留出测试门控模型，无同动作oracle兑现。|
|C3|相邻|§V随机替换是合成噪声且用于训练，不是条件空槽补入增量。|
|C4|部分重叠|§V-B学习关闭社交输入并对照正常模型，非逐人单删或随机删除期望。|
|C5|高度重叠|§VII/VIII 不用社交信息也可维持精度，直接限制敏感性/精度证明有效上下文利用的宽泛主张；未做日级H/L。|
|C6|相邻|§VI 留一场景与重复均值SD，未报告车日封存纪律。|

### #60 Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations

Ahmad Rahimi; Po-Chien Luan; Yuejiang Liu; Frano Rajic; Alexandre Alahi；2023首版；CVPR 2025；CVPR 2025（OpenAlex primary_location.raw_source_name）；实读 arXiv v2；[原文](https://arxiv.org/abs/2312.04540)。
阅读：1–17，含 Appendix A–D、全部方法与实验。

**任务/数据/模型**：ORCA 行人模拟；ETH/UCY、NBA、JRDB 迁移。AutoBots、D/S-LSTM、Trajectron++、STGCNN、Multi-Transmotion（§5/附录）。

**预算/时机/冻结**：场景agent数变化：ID均值13.03，OOD约21/30，非固定截断K14；监督因果 regularizer 微调10epoch，非冻结host（附录B/C）。

**动作/来源**：逐个删除邻居并重新模拟 ego未来，标注直接/间接/非因果效应；另增密度及随机删非因果训练增强。无同场景截断外替换；真值反事实发生变化（§3.3）。

**Oracle/穷举**：§3/5 枚举单删因果效应 E_i=两次模拟真值轨迹距离，ACE比较预测变化与真值变化；不是在固定未来真值下 max误差收益，不是 CL112 H。

**部署/留出比较**：历史轨迹预测器加对比/排序regularization；没有选择输入的部署策略或oracle兑现；Fig5按真值因果强度采样比较估计斜率。

**删除补入/随机对照**：有原模型、vanilla sim2real、随机非因果drop augmentation；没有补入分解、条件随机输入替换、学习单删对随机单删。

**统计纪律**：模拟ID训练20k/测试2k，OOD各2k；五随机种子模拟，三种子ETH/UCY；Table6选三种子best而其他图均值需区分；未报告车日封存（附录A/B/C）。

**结论**：§3.2和附录C揭示单个非因果标签不保证联合移除无效，间接因果关系容易被漏标；AutoBots对间接效应低估。与C5解释风险直接相关，但没有 H/L 或收益日排序。

> we remove only one agent at a time.

定位：Appendix C，PDF p.16

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.3 逐个单删和AutoBots，度量是重模拟因果效应而非固定真值收益上限。|
|C2|相邻|§5评估训练正则化后的预测性能，无输入策略oracle兑现。|
|C3|相邻|§3.3 仅删除，无补入及条件随机超额。|
|C4|相邻|§5.2随机删除非因果agent是训练增强，不是部署学习单删。|
|C5|高度重叠|§3.2/附录C指出个体标签、联合移除、间接效应影响敏感性解释；无日级H/L。|
|C6|相邻|附录A/B多seed与holdout，非封存车日纪律。|

### #61 Towards explainable motion prediction using heterogeneous graph representations

Sandra Carrasco Limeros; Sylwia Majchrowska; Joakim Johnander; Christoffer Petersson; David Fernández Llorca；2023；出处待核实；不推断会议；[原文](https://doi.org/10.1016/j.trc.2023.104405)。
阅读：arXiv2212.03806v1 PDF1–16全读；正式TRC版本未逐版核差异。

**任务/数据/模型**：XHGP，nuScenes标准预测挑战2s→6s，10输出模式；异质agent/车道图、图遍历和GRU。

**预算/时机/冻结**：前80m后20m侧50m；动态边20m、agent-lane10m；无固定输入K。先训练模型再固定做解释。

**动作/来源**：GNNExplainer逐样本优化边/特征mask；§VI-C人工添加车辆、改自行车轨迹、移除前车；另对邻居随机历史帧遮蔽。

**Oracle/穷举**：解释优化目标保持原模型最高概率预测，非未来GT误差最优；无穷举输入动作H。

**部署/留出比较**：注意力来自历史，实例解释优化不是学习部署的输入收益选择器；没有oracle兑现。

**删除补入/随机对照**：TableIII随机遮蔽的是agent历史帧，不是随机挑完整agent删除；有手工增删，未同o条件F或截断外均匀超额。

**统计纪律**：标准留出验证、解释fidelity/sparsity与定性反事实；无预登记、封存车日、相依或多重比较校正。

**结论**：固定模型输入增删诊断已有；§V的fidelity定义不能直接解释为ADE收益。全部agent遮蔽minADE10 .94→.99，移除地图→2.11，区别于单动作H。

> we mask random frames of the agents that interact with the focal agent.

定位：§VI-C p.12

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§VI-C固定模型人工增删但无K/穷举H。|
|C2|相邻|§V解释mask保持原预测，不是oracle部署收益。|
|C3|部分重叠|§VI-C增删已有，缺条件空槽F与随机超额。|
|C4|相邻|§V实例优化解释不等于学习单删竞争策略。|
|C5|部分重叠|§VI-C扰动敏感性已有，非日级H/L。|
|C6|相邻|§VI标准数据划分，无封存车日。|

### #64 EdgeVTP: Exploration of Latency-efficient Trajectory Prediction for Edge-based Embedded Vision Applications

Seungjin Kim; Reza Jafarpourmarzouni; Christopher Neff; Hamed Tabkhi; Vinit Amrutlal Katariya；2026；出处待核实；不推断会议；[原文](https://doi.org/10.48550/arxiv.2604.16783)。
阅读：PDF 1–15含附录A–C全读。

**任务/数据/模型**：EdgeVTP车辆联合预测，NGSIM与CHD高/平视，5Hz 3s→5s，GIN+小Transformer+Bezier一次解码。

**预算/时机/冻结**：§3.2半径后取最近K；选定K16，扫8/12/16、半径20/30/40。§4完整训练80epoch，非冻结。

**动作/来源**：半径门控/截断交互边；训练超K时均匀随机抽K，推理始终最近K；无截断外单换。

**Oracle/穷举**：无输入oracle；NGSIM扫参数后选三运行点不是逐窗口事后最优。

**部署/留出比较**：当前位置可部署选邻居；报告预测与端到端延迟，未与oracle对齐。

**删除补入/随机对照**：附录A/B预算半径与模块消融；随机抽K是训练正则，没有部署随机选择效果对照；无F分解/学单删。

**统计纪律**：§4沿用标准划分，NGSIM选运行点再用于CHD；延迟重复平均，不是车日统计。无预登记封存。

**结论**：硬邻居预算及随机训练采样已有；论文将远邻噪声作性能下降解释，未建立固定模型的最坏损失与改善上限联系。

> inference always uses the deterministic K-nearest selection.

定位：§3.2 p.4

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.2固定邻居预算但重训且无单动作H。|
|C2|相邻|§5调参运行点不是同窗口oracle。|
|C3|相邻|§3.2无条件插入增量。|
|C4|相邻|附录A预算消融非学习单删竞争策略。|
|C5|部分重叠|附录A远邻噪声性能下降，未做日级H/L。|
|C6|相邻|§4标准划分无封存车日。|

### #67 Efficient Dense Crowd Trajectory Prediction Via Dynamic Clustering

Antonius Bima Murti Wijaya; Paul Henderson; Marwa Mahmoud；2026；出处待核实；不推断会议；[原文](http://arxiv.org/abs/2603.18166v2)。
阅读：PDF v2 1–7全读，无附录。

**任务/数据/模型**：MOT Head Tracking21三密集人群场景，Trajectron++、SocialVAE、MART、DSTIGCN；8→12步及25→50步，像素minADE/FDE。

**预算/时机/冻结**：§3/4聚类重定义输入并训练预测器，非冻结；群数动态无固定K。

**动作/来源**：同场景方向/距离聚类，LOF十帧更新，以质心替换成员；另随机保留完整个体轨迹基线。非单agent身份交换。

**Oracle/穷举**：GT轨迹输入是干净数据参考，不是输入选择oracle；没有穷举单动作。

**部署/留出比较**：基于当前/历史几何可部署聚类；固定GT评估数据比较三输入来源，无oracle兑现。

**删除补入/随机对照**：§4.5、Tables4–6含随机子采样整轨迹对照；无同o删除补入、无单删no-op。

**统计纪律**：§4.2方法使用不同机器配置，只在各模型内部比；未充分说明独立划分/随机重复，不报告预登记或相依处理。

**结论**：输入群体压缩与随机选择对照已有。注意作者“所有情况都胜随机”与Tables5/6不符：MART场景04随机A50=7.47优于聚类7.96；DSTIGCN03为8.528优于11.584，不照抄概括。

> deciding at random whether to include each individual’s full trajectory

定位：§4.5 p.6

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3质心替换多agent，但不是冻结K单换H。|
|C2|相邻|§4.5无输入oracle兑现。|
|C3|部分重叠|§4.5有随机输入子采样，非同o精确补入超额。|
|C4|部分重叠|§4.5随机整轨迹保留先例，但无学习单删净收益。|
|C5|部分重叠|Tables4–6改善退化并存，非日级H/L。|
|C6|相邻|§4不同配置与统计细节不足，无封存车日。|

### #68 An Interpretable and Edge Deployable Spatio-Temporal Trajectory Prediction for Autonomous Driving

Rajesh Kannan Megalingam; Naveen Prasaad Selvarajan; Pritty Vijay；2026；出处待核实；不推断会议；[原文](https://doi.org/10.3390/s26154692)。
阅读：MDPI官方PDF1–38全读，无另附录。

**任务/数据/模型**：Argoverse1车辆2s→3s；TCN-MHSA、LaneGAT、FusionNet、6模态；Jetson部署。

**预算/时机/冻结**：空间阈值邻域；§4.5部署自适应actor/lane裁剪未详述规则/固定K；训练后固定模型做解释。

**动作/来源**：§4.7.2每个邻居单独特征置零，保留ego及其他邻居；§4.7.3把邻车向外移2/5/10/20m；不是真实候选身份替换。

**Oracle/穷举**：测干预前后输出平均欧氏变化，不是相对未来GT的误差改善；无输入oracle/枚举H。

**部署/留出比较**：attention和部署裁剪不使用未来；无学习收益选择器/上限兑现。

**删除补入/随机对照**：单删诊断已有，未随机删除竞争或同o插入F；噪声扰动不是随机agent选择。

**统计纪律**：100验证场景逐邻居置零，场景内平均再跨场景统计均值.25m SD.37 max2.89；无车日封存、预登记或相依校正。

**结论**：单个输入agent置零后固定模型响应的明确先例。响应大小不是GT收益；梯度Z=1.89不能直接作为统计显著性证据。

> while keeping the feature representation of the ego vehicle and all the other neighboring vehicles the same.

定位：§4.7.2 p.22

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§4.7.2逐邻居置零但优化目标不是GT ADE。|
|C2|相邻|§4无输入oracle兑现。|
|C3|相邻|§4.7.3几何移动不是删后同场景补入。|
|C4|相邻|§4.7.2解释排序不是学习单删策略。|
|C5|部分重叠|§4.7场景敏感性统计已有，无日级H/L。|
|C6|相邻|§4.7验证100场景，无车日封存。|

### #69 FJMP: Factorized Joint Multi-Agent Motion Prediction over Learned Directed Acyclic Interaction Graphs

Luke Rowe; Martin Ethier; Eli-Henry Dykhne; Krzysztof Czarnecki；2023；出处待核实；不推断会议；[原文](https://doi.org/10.1109/cvpr52729.2023.01321)。
阅读：arXiv v2 PDF1–22，含附录A–M全读。

**任务/数据/模型**：FJMP：INTERACTION1s→3s与Argoverse2 5s→6s，多agent联合预测，LaneGCN变体+关系预测+DAGNN，6联合输出模式。

**预算/时机/冻结**：输入保留所有当前可见合格agent；A2A100m、地图20/10m；无固定K输入（K6指输出模式）。两阶段分别训练图预测器和联合解码器。

**动作/来源**：学习三类influencer/reactor/no-interaction边，按最低概率去环；剪未来条件交互图而非删整个输入agent历史，无截断外单换。

**Oracle/穷举**：附录L.1 Table11在同已训模型推理时用未来GT启发式图替代学图，另单列训练/推理都GT图。是特权图诊断，不是全部输入动作误差最优，也不保证上界。

**部署/留出比较**：图预测部署用历史和地图；Argo2全agent minADE0.812→GT推理0.807；GT训练推理0.789。正文稀疏/稠密GT图另有实验，不能混作相同冻结模型比较。

**删除补入/随机对照**：对非因子化、稀疏/稠密图、proposal及teacherforcing；无随机单删/单补入、无F分解。

**统计纪律**：附录G官方留出；INTERACTION最终train+val重训后测试。报告标准联合指标和交互难例指标，无预登记、封存车日或多重校正。

**结论**：这是道路预测里学习选择图与未来真值图的直接对照，进一步坐实C2宽泛范式已有。差别是GT启发式图而非穷举单次输入动作oracle，且输入所有agent仍在。

> we replace the predicted interaction graphs at inference time with the ground-truth interaction graphs

定位：附录L.1 pp.17–18，Table11

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3/附录L裁交互图但保留历史输入，无固定K单动作H。|
|C2|部分重叠|附录L.1同模型学图/GT图已有，GT图不是输入动作最优。|
|C3|相邻|§4无条件删除补入分解。|
|C4|部分重叠|§3学no-interaction并剪边，非单agent删除净收益。|
|C5|部分重叠|附录M错误influencer预测会伤reactor，但无日级H/L。|
|C6|相邻|附录G官方测试，非封存车日。|

### #82 AdvDO: Realistic Adversarial Attacks for Trajectory Prediction

Yulong Cao; Chaowei Xiao; Anima Anandkumar; Danfei Xu; Marco Pavone；2022；arXiv 预印本（摘要页 Comments: To appear in ECCV 2022；未独立核正式出版）；[原文](https://arxiv.org/abs/2209.08744)。
阅读：arXiv2209.08744v1 PDF1–26含附录A–C全读。

**任务/数据/模型**：AdvDO nuScenes150验证场景2s→6s；AgentFormer、Trajectron++有/无地图；规则/MPC规划回放。

**预算/时机/冻结**：无固定K，固定已训预测器评测；另列对抗重训防御实验。

**动作/来源**：对一个adv agent历史动力学连续扰动，PGD30步并物理约束；非删除或同场景候选替换。

**Oracle/穷举**：白盒攻击使用模型参数、所有历史和未来真值，最大化预测误差；数值优化非全局穷举最坏L，也无有益动作H。

**部署/留出比较**：攻击不是只用历史的部署收益选择器；跨模型转移只减少模型知识，不可写成无未来信息策略。

**删除补入/随机对照**：search/search*及固定起点/终点攻击比较；没有随机agent单删/补入基线；附录随机方向是数据增强。

**统计纪律**：150官方验证场景；human study5驾驶者50轨迹；无预登记或封存车日；附录VR分式方向与正文文字不一致，按正文定义说明。

**结论**：明确把单agent输入扰动分为自身motion及他人interaction影响，并检验预测变化对规划的危害；不等于CL112单删换同动作空间L/H关系。

> the adversary has access to both model parameters, history trajectories and future trajectories of all agents

定位：§3 p.5

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3/4固定预测器输入agent扰动，但连续攻击非离散单删换。|
|C2|相邻|§3攻击读未来，非历史部署上限兑现。|
|C3|相邻|§4无删/补分解。|
|C4|相邻|§5无学习单删竞争。|
|C5|部分重叠|§5及附录C敏感性/最坏攻击已有，未日级H/L。|
|C6|相邻|§5官方验证无封存车日。|

### #83 Learning Pedestrian Group Representations for Multi-modal Trajectory Prediction

Inhwan Bae; Jin-Hwi Park; Hae-Gon Jeon；2022；European Conference on Computer Vision；[原文](https://arxiv.org/abs/2207.09953)。
阅读：arXiv v1 PDF1–19，全篇（无单列附录）。

**任务/数据/模型**：行人预测；ETH/UCY留一场景、SDD、GCS；3.2s历史→4.8s；STGCNN/SGCN/STAR/PECNet四骨干，best-of-20。

**预算/时机/冻结**：§3学习分组阈值，组数可变而非固定K；四骨干按原超参数重新训练，未报告冻结同一预测器的单动作比较。

**动作/来源**：组内屏蔽跨组边；组间将成员池化为组节点再unpool；同时保留原始全体agent分支。无截断外输入替换。

**Oracle/穷举**：Table3以人工真实组标签作Oracle，ETH FDE .63→.62、HOTEL .30→.28；这是分组标签oracle，不是未来ADE穷举最佳子集，也未说明该对照固定相同权重。

**部署/留出比较**：历史轨迹学习可部署分组，与Oracle组别作同数据表格比较；不报告输入动作H或兑现比。

**删除补入/随机对照**：Table2/4比较gPool、SAGPool和固定50%池化；无随机单删、空槽补入或条件随机补入。

**统计纪律**：§4 ETH/UCY留一场景，公开基准；未报告预登记、封存车日或车日相依处理。

**结论**：真实组oracle对照与多层级交互压缩已有；全部agent原始分支仍在，不能改写成完全删除输入身份。

> we additionally provide experimental results using the ground-truth group labels (Oracle).

定位：Table3讨论，PDF p.13

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3/4分组边屏蔽/节点压缩，非固定K单删单换穷举。|
|C2|部分重叠|Table3学习分组对真实组oracle，非ADE动作oracle及封存兑现。|
|C3|相邻|§4无删除后条件补入。|
|C4|部分重叠|§3学习屏蔽边但原始分支保留，非均匀单删净收益。|
|C5|相邻|§4报告碰撞和预测误差，无日级H/L。|
|C6|相邻|§4标准划分，未报告封存车日纪律。|

### #84 Robust Trajectory Prediction against Adversarial Attacks

Yulong Cao; Danfei Xu; Xinshuo Weng; Z. Morley Mao; Anima Anandkumar; Chaowei Xiao; Marco Pavone；2022；Conference on Robot Learning；[原文](https://arxiv.org/abs/2208.00094)。
阅读：arXiv v1 PDF1–15，正文及附录A/B全读。

**任务/数据/模型**：nuScenes车辆预测AgentFormer、mini-AgentFormer和SocialGAN；另10个选定碰撞案例接MPC规划。

**预算/时机/冻结**：§3/5对已训练预测器作固定权重攻击评估；另有50/100epoch鲁棒训练，不混同两阶段。无固定K。

**动作/来源**：对一个对抗agent历史轨迹作连续扰动，评估20步PGD、L∞ .5/1m；不删除/替换身份，无截断外候选。

**Oracle/穷举**：攻击用未来真值误差及确定性潜变量均值，PGD是近似最坏搜索；best-of-5为输出指标，不是穷举输入oracle，更没有有益H/no-op。

**部署/留出比较**：防御为重训后的预测器，不是选择合法单动作的历史selector；碰撞案例中其他agent回放真值。

**删除补入/随机对照**：随机自行车方向增强是轨迹增强，非随机agent单删/补入；有攻击与无攻击、鲁棒训练消融。

**统计纪律**：标准nuScenes留出，β/攻击步数消融；10案例不能推为总体零碰撞。未报告预登记或封存车日。

**结论**：Table1在.5m攻击下AF ADE5.09→2.73，clean1.86→1.91；已覆盖固定模型输入扰动的最坏表现诊断，未覆盖有益与有害离散单动作同空间比较。

> We evaluate the model’s performance on both clean and adversarial data.

定位：§5.1，PDF p.6

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3/5固定预测器单agent历史扰动，但连续PGD非单删单换H。|
|C2|相邻|§5鲁棒重训非历史动作selector兑现输入oracle。|
|C3|相邻|§3/5无删除补入分解。|
|C4|相邻|§4重训防御非学习单删竞争策略。|
|C5|部分重叠|§3/5近似最坏损失与clean表现；无日级H/L及有益上限。|
|C6|相邻|§5标准划分与选定案例，非封存车日。|

### #85 Are socially-aware trajectory prediction models really socially-aware?

Saeed Saadatnejad; Mohammadhossein Bahari; Pedram Khorsandi; Mohammad Saneian; Seyed-Mohsen Moosavi-Dezfooli; Alexandre Alahi；2021；Transportation Research Part C: Emerging Technologies；[原文](https://arxiv.org/abs/2108.10879)。
阅读：arXiv v2 PDF1–17正文与参考文献全读；文中所指supplemental未取得，深度未全部完成。

**任务/数据/模型**：行人预测：TrajNet++的ETH/UCY/Wildtrack，9→12步；SSTGCNN ETH/UCY8→12，PECNet SDD8→12；LSTM交互模块与上述骨干。

**预算/时机/冻结**：§3每个agent轮流作为候选，对冻结预测器攻击；另有对抗微调防御。无固定K输入预算。

**动作/来源**：只连续扰动所选agent观测，其他输入不动；ε=.2m、100步优化，碰撞距离阈值.2m；soft attention选碰撞邻居与时间。无身份替换。

**Oracle/穷举**：目标为预测轨迹之间碰撞，不需未来真值；非ADE最佳动作oracle，PGD不保证全局最坏。

**部署/留出比较**：攻击可用模型梯度，但不是以改善预测为目标的可部署selector；防御重新微调。

**删除补入/随机对照**：Table2随机Gaussian扰动对照：D-Pool碰撞率17.6%对soft88%，平均扰动.199对.042m；不等于随机删除对照，无F。

**统计纪律**：§4不同模型采用各自数据划分，不能直接横比碰撞率；未报告预登记、车日封存。补充材料未核。

**结论**：输入扰动可诱发社会碰撞；冻结其他agent输出的对照说明攻击依赖模型交互反应。§4.6最后观测点敏感；不把敏感性自动当有效社会理解。

> all agents are considered as the candidate agent one by one.

定位：§3.1.2，PDF p.4

|主张|等级|依据|
|---|---|---|
|C1|部分重叠|§3.1逐agent固定模型扰动，非离散删换收益上限；补充未读。|
|C2|相邻|§3/4攻击/防御无有益oracle兑现。|
|C3|相邻|§3无条件补入。|
|C4|相邻|§4有随机扰动，非学单删。|
|C5|部分重叠|§4.3/4.6交互与敏感性诊断，无日级H/L；补充未读。|
|C6|相邻|§4标准基准，不是封存车日。|

## A级：4项未取得全文

不因不可得而降级；缺失字段不补猜，最高部分重叠（未读全文），#47/#48另报疑似风险。

### #32 Interpretable Trajectory Prediction for Autonomous Vehicles via Counterfactual Responsibility

2023（API 年份）；IEEE/RJS International Conference on Intelligent RObots and Systems；[记录](https://doi.org/10.1109/IROS55552.2023.10341712)。
作者：未核
保留理由：任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C1/C5：反事实责任量度与已有预测器的模块化结合，需查清是否含输入扰动收益及排序。
任务/预算/冻结/动作/oracle/部署/对照/统计/主要结果/页码：未完成全文核查，不填推测。
C1–C6：待判，最高部分重叠（未读全文）；不是六项均已证明部分重叠。

### #33 Enhancing pedestrian trajectory prediction with dynamic interaction pruning and dual-path encoding

2026（API 年份）；International Journal of Machine Learning and Cybernetics；[记录](https://doi.org/10.1007/s13042-025-02973-7)。
作者：未核
保留理由：任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；C2/C4：基于每个观测时刻的规则剪枝和动态交互，可能与历史输入选择部分重叠。
任务/预算/冻结/动作/oracle/部署/对照/统计/主要结果/页码：未完成全文核查，不填推测。
C1–C6：待判，最高部分重叠（未读全文）；不是六项均已证明部分重叠。

### #47 Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation

2026；Zenodo 软件记录（不是已核实发表论文）；OpenAlex 摘要线索待原稿复核；[记录](https://doi.org/10.5281/zenodo.23266552)。
作者：未核
保留理由：摘要描述冻结预测器的邻居选择与消融蒸馏，属于直接风险；仅软件禁运记录也保留待核 A。
任务/预算/冻结/动作/oracle/部署/对照/统计/主要结果/页码：未完成全文核查，不填推测。
C1–C6：待判，最高部分重叠（未读全文）；不是六项均已证明部分重叠。

### #48 CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift

2026；Zenodo 软件记录（不是已核实发表论文）；OpenAlex 摘要线索待原稿复核；[记录](https://doi.org/10.5281/zenodo.23261308)。
作者：未核
保留理由：摘要涉及轨迹预测输入 agent 的机制扰动与诊断，保留直接风险 A；仅禁运记录不冒称全文已读。
任务/预算/冻结/动作/oracle/部署/对照/统计/主要结果/页码：未完成全文核查，不填推测。
C1–C6：待判，最高部分重叠（未读全文）；不是六项均已证明部分重叠。

## B级：52项（仅读摘要及设定，非全文）

### #7 Learning to Maximize Mutual Information for Dynamic Feature Selection

2023（预印本）；arXiv 预印本；[来源](https://arxiv.org/abs/2301.00557)。
分级理由：选择动态特征而非输入 agent；按新范围降为 B。
阅读：摘要、§6及附录B实验设定
设定：医学表格、Spam、MiniBooNE、MNIST/CIFAR；以CMI oracle作贪心动态特征选择的理论参照，学习摊销选择器；不是agent选择。
不据B级材料作正式完全相同/高度重叠判定。

### #25 Oracle Gap and Signal Fidelity: A Fixed-Pool Diagnostic for Test-Time Collaboration

2026（预印本）；arXiv 预印本；[来源](https://arxiv.org/abs/2607.17531)。
分级理由：跨领域 oracle fidelity，C2 宽泛范式不再主张新颖性。
阅读：摘要、§3.6及附录A.2设定
设定：LiveCodeBench1055、MATHL5、GPQA198、HumanEval164；固定五个Qwen3.6成员，公共测试验证器属于部分oracle；LLM路由。
不据B级材料作正式完全相同/高度重叠判定。

### #26 Opportunity Is Not Realizability: Selection-Valid Diagnostics for Multi-LLM Routing

2026（预印本）；arXiv 预印本；[来源](https://arxiv.org/abs/2608.08265)。
分级理由：跨领域机会分解与选择上限，非预测输入 agent 选择。
阅读：摘要、实验Tables1–3
设定：8 checkpoints、6模型族；ARC/Hella/GSM/MMLU样本300/300/200/300，区分机会与可实现收益并给选择有效区间；LLM路由。
不据B级材料作正式完全相同/高度重叠判定。

### #27 Picking the Right Image to Classify: Reliable-Input Selection in Teledermatology

2026（预印本）；arXiv 预印本；[来源](https://arxiv.org/abs/2608.16198)。
分级理由：图像输入选择，非轨迹预测或驾驶输入 agent。
阅读：摘要、§4实验设定
设定：远程皮肤影像6数据集、9冻结骨干、10随机种子；随机、oracle、confidence选择与F1比较；不是轨迹agent。
不据B级材料作正式完全相同/高度重叠判定。

### #28 Partition Scores Are Not System Scores: Deployment-Fidelity Gaps in Decomposed Algorithm Selection

2026（预印本）；arXiv 预印本；[来源](https://arxiv.org/abs/2609.13785)。
分级理由：跨领域分区选择推断，非轨迹输入 agent。
阅读：摘要、§5.1
设定：TabZilla/TabRepo/TALENT/ASlib MAXSAT及PROTEUS，5种子5折及test-instance cluster；算法/模型选择。
不据B级材料作正式完全相同/高度重叠判定。

### #29 When Learned Context Planning Fails to Beat Strong Retrieval: A Controlled Study of Planning, Routing, and Reranking for Long-Context QA

2026（预印本）；arXiv 预印本；[来源](https://arxiv.org/abs/2609.26976)。
分级理由：上下文规划/选择的跨领域范式，非驾驶输入 agent。
阅读：摘要、§2
设定：LongBenchV2 503样本，部分transductive含168 SFT样本，152独立test；Qwen2.5-7B LoRA、18k/9k/6k文本预算。
不据B级材料作正式完全相同/高度重叠判定。

### #36 Deletion and Insertion Tests in Regression Models

2022（API 年份）；Journal of machine learning research；[来源](https://arxiv.org/abs/2205.12423)。
分级理由：解释方法的通用删除/插入检验，按用户指定跨领域 B 范围。
阅读：摘要、§5
设定：Banglore房价与CERN回归，IG/SHAP及随机排序期望删除插入AUC；通用特征解释。
不据B级材料作正式完全相同/高度重叠判定。

### #38 Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift

2026（API 年份）；arXiv 预印本；[来源](https://arxiv.org/abs/2609.22582)。
分级理由：评估纪律/鲁棒性基准；C6 不再主张新颖性。
阅读：摘要、§IV实验设定
设定：冻结六种E2E/VLA，nuScenes/NAVSIM246场景，移除行人的图像inpaint/LiDAR操作和夜间风格；按用户指定端到端诊断类B。
不据B级材料作正式完全相同/高度重叠判定。

### #42 Leveraging Smooth Attention Prior for Multi-Agent Trajectory Prediction

2022；待API venue/出版方核定；[来源](http://arxiv.org/abs/2203.04421v2)。
分级理由：§III/IV 为全连接邻居软注意力与时间平滑，无实际 agent 筛除或门控；稀疏图仅列未来工作。
阅读：摘要、§III/IV设定pp.1–5
设定：CARLO Double Merge/Halting Car各20干扰车，major训练50、minor30%/80%，20%验证、每类50测试；另INTERACTION；全图attention时间平滑。
不据B级材料作正式完全相同/高度重叠判定。

### #43 Efficient Baselines for Motion Prediction in Autonomous Driving

2023；待API venue/出版方核定；[来源](http://arxiv.org/abs/2309.03387v2)。
分级理由：§III/IV 主要选择地图中心线、社交为全连接；训练随机点增强不等于以 agent 为对象的选择/反事实诊断，降 B。
阅读：摘要、§III-A/B与IV-A/B pp.1、4–9
设定：Argoverse1训练205942/验证39472/测试78143，2→3s；社交全连接，地图三条候选中心线；随机历史点增强。
不据B级材料作正式完全相同/高度重叠判定。

### #44 Causality-Aware End-to-End Autonomous Driving via Ego-Centric Joint Scene Modeling

2026；待API venue/出版方核定；[来源](http://arxiv.org/abs/2605.13646v2)。
分级理由：§3.2 Eq.2–4 的选择限定训练监督目标；未选 agent 仍有边际监督，非输入 agent 筛除。
阅读：摘要、§3.2/4.1与Table3
设定：Bench2Drive闭环及NAVSIM PDMS；HiP-AD骨干；按GT路径选joint监督，其余agent保留marginal监督。
不据B级材料作正式完全相同/高度重叠判定。

### #49 CogSig-Mamba: Hippocampal-Inspired Explainable Motion Forecasting with Causal Temporal Attribution

2026；待API venue/出版方核定；[来源](https://doi.org/10.3390/vehicles8080177)。
分级理由：筛选观察时间窗而非 agent 身份；按输入 agent 范围降级。
阅读：出版方PDF摘要、§4.1与Table8
设定：Argoverse2 24988验证场景，5s→6s、6模态、31邻居；删除时间证据窗口诊断输出位移，非删除整个邻居agent。
不据B级材料作正式完全相同/高度重叠判定。

### #53 Sparse Pedestrian Character Learning for Trajectory Prediction

2024；待API venue/出版方核定；[来源](https://doi.org/10.1109/tmm.2024.3443591)。
分级理由：摘要为行人动作/外观特征及类别/时间稀疏图，非周围输入 agent 选择。
阅读：arXiv2311.15512摘要、§IV-A/B
设定：PIE/JAAD第一视角，.5s→.5/1/1.5s，best20；筛行人的动作/外貌类别与时刻属性，不是选择输入邻居。
不据B级材料作正式完全相同/高度重叠判定。

### #54 World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning

2026；待API venue/出版方核定；[来源](https://doi.org/10.48550/arxiv.2607.10630)。
分级理由：世界模型反事实诊断，属于用户明定 B 范围。
阅读：摘要、§4
设定：nuPlan Val14/Test-hard/random、InterPlan及长尾；世界模型攻击后固定攻击器再训练PlanR1规划器，按用户指定世界模型诊断类B。
不据B级材料作正式完全相同/高度重叠判定。

### #62 DRIV-EX: Counterfactual Explanations for Driving LLMs

2026；出处待核实；不推断会议；[来源](https://doi.org/10.18653/v1/2026.findings-acl.1152)。
分级理由：端到端/VLA 解释诊断，属于用户明定 B 范围。
阅读：arXiv2603.00696摘要、§4.1/4.2
设定：highD文本化场景，LC-LLM Llama3/Mistral/Qwen；验证集4s恒速潜在碰撞场景，对车辆类型/速度/位置文本做最小反事实使安全决策翻转；LLM规划诊断B。
不据B级材料作正式完全相同/高度重叠判定。

### #63 CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation

2026；出处待核实；不推断会议；[来源](https://doi.org/10.48550/arxiv.2603.21104)。
分级理由：端到端驾驶反事实诊断，属于用户明定 B 范围。
阅读：摘要、§4.1
设定：nuScenes100验证场景，3历史帧→10s闭环，tbsim扩散100步、16rollouts挑最对抗；世界模型场景生成B。
不据B级材料作正式完全相同/高度重叠判定。

### #65 Destination Support Restoration for Finite-Set Multimodal Trajectory Prediction

2026；出处待核实；不推断会议；[来源](http://arxiv.org/abs/2609.25942v1)。
分级理由：摘要、§III/IV：修复输出轨迹假设集合；随机 donor/candidate 对照不等于 oracle 对可部署选择，无输入 agent 操作。
阅读：摘要、§III/IV-A与随机对照
设定：Edinburgh3719轨迹/86404在线更新，三seed；MIF64输出候选每次最多换7条；wADE/wFDE/NLL；操作输出假设。
不据B级材料作正式完全相同/高度重叠判定。

### #66 Learning When to Listen: Gated Affect Fusion for Human Motion Prediction

2026；出处待核实；不推断会议；[来源](http://arxiv.org/abs/2607.00296v1)。
分级理由：人体姿态/情感特征，非车辆/行人周边输入 agent 选择。
阅读：摘要、§4.1–4.5
设定：243 YouTube/TED/vlog片段，169/39/35主体划分；33身体关节与情感流，1s→.5/1/2/3s；随机情感是特征而非周边agent。
不据B级材料作正式完全相同/高度重叠判定。

### #70 FastDriveVLA: Efficient End-to-End Driving via Plug-and-Play Reconstruction-based Token Pruning

2025；出处待核实；不推断会议；[来源](https://doi.org/10.48550/arxiv.2507.23318)。
分级理由：VLA token 剪枝，用户指定降为 B。
阅读：摘要、Experiments/Experimental Settings
设定：Impromptu-VLA/Qwen2.5-VL视觉token；nuScenes6019测试样本，25/50/75%剪枝，L2/碰撞/道路相交指标；用户指定VLA token类B。
不据B级材料作正式完全相同/高度重叠判定。

### #71 Efficient Transformer-based 3D Object Detection with Dynamic Token Halting

2023；出处待核实；不推断会议；[来源](https://doi.org/10.1109/iccv51070.2023.00775)。
分级理由：视觉 token 剪枝，非输入 agent。
阅读：arXiv2303.05078摘要、§6.1
设定：WOD798/202/150序列，单帧LiDAR SST+CenterPoint，24epochs，动态停止并回收token；3D检测非预测agent。
不据B级材料作正式完全相同/高度重叠判定。

### #72 SToRe3D: Sparse Token Relevance in ViTs for Efficient Multi-View 3D Object Detection

2026；出处待核实；不推断会议；[来源](https://doi.org/10.48550/arxiv.2605.14110)。
分级理由：3D 检测 token 剪枝，用户指定降为 B。
阅读：摘要、§4与§5.1
设定：nuScenes检测及nuScenes-R，ViT-B/L、24epochs、保留1/2、1/3、1/10；§4另对固定规划器作对象数量分析，但不满足新A级轨迹预测输入动作条件。
不据B级材料作正式完全相同/高度重叠判定。

### #73 Revisiting Token Compression for Accelerating ViT-based Sparse Multi-View 3D Object Detectors

2026；出处待核实；不推断会议；[来源](https://doi.org/10.48550/arxiv.2604.14563)。
分级理由：视觉 patch/token 选择，非轨迹输入 agent。
阅读：摘要、§4.1/4.2
设定：nuScenes/Argoverse2验证集3D检测，StreamPETR ViT-L，8帧历史与64queries；patch尺寸/语义细化，不是输入agent。
不据B级材料作正式完全相同/高度重叠判定。

### #74 Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models

2026；出处待核实；不推断会议；[来源](https://doi.org/10.48550/arxiv.2610.40935)。
分级理由：跨领域 token 选择，非轨迹输入 agent。
阅读：摘要、§4.1
设定：nuScenes28k/6k及NAVSIM85k/12k；DINOv2-S、世界模型各12epochs，随机/grid/attention/几何token基线；不是邻居agent选择。
不据B级材料作正式完全相同/高度重叠判定。

### #75 Downstream-Aware Context Selection for Online In-Context Reinforcement Learning

2026；出处待核实；不推断会议；[来源](https://doi.org/10.48550/arxiv.2609.33166)。
分级理由：LLM 历史上下文选择，非轨迹输入 agent。
阅读：摘要、§4设定pp.8–9
设定：SUMO/LimSim++ 23 ID、13 OOD、27未见路线条件；ScienceWorld18任务40轮，滚动20条经验；GPT-4o/4.1mini历史文本选择，非周边agent。
不据B级材料作正式完全相同/高度重叠判定。

### #76 Who2com: Collaborative Perception via Learnable Handshake Communication

2020；出处待核实；不推断会议；[来源](http://arxiv.org/abs/2003.09575v1)。
分级理由：协同感知通信者选择，用户指定 B；非轨迹预测输入筛选。
阅读：摘要、§IV数据与设定
设定：AirSim-CP五无人机，四种视觉退化/位姿设定，10–20k图像、60/20/20划分、ResNet18；语义分割通信伙伴选择。
不据B级材料作正式完全相同/高度重叠判定。

### #77 When2com: Multi-Agent Perception via Communication Graph Grouping

2020；出处待核实；不推断会议；[来源](http://arxiv.org/abs/2006.00176v2)。
分级理由：协同感知通信时机/伙伴选择，用户指定 B。
阅读：摘要、§4.1
设定：AirSim-MAP五至六无人机，单请求、多请求、部分支援三类；另ModelNet多视角3D分类；感知通信分组非轨迹输入。
不据B级材料作正式完全相同/高度重叠判定。

### #78 SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data

2026；出处待核实；不推断会议；[来源](http://arxiv.org/abs/2609.32863v1)。
分级理由：V2V 协同感知选择，用户指定 B。
阅读：摘要、§4.1/4.2
设定：UE5四图/四天气/六时段，203K LiDAR、402K RGB，7:3划分30epochs三次平均；PointPillars+SVA协作3D检测。
不据B级材料作正式完全相同/高度重叠判定。

### #79 Where2comm: Communication-Efficient Collaborative Perception via Spatial Confidence Maps

2022；出处待核实；不推断会议；[来源](http://arxiv.org/abs/2209.12836v1)。
分级理由：协同感知空间通信选择，用户指定 B。
阅读：摘要、§5.1
设定：OPV2V、V2X-Sim、DAIR-V2X、CoPerception-UAVs，汽车/无人机相机/LiDAR检测；AP@.5/.7对通信字节，非轨迹预测。
不据B级材料作正式完全相同/高度重叠判定。

### #80 HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems

2026；出处待核实；不推断会议；[来源](http://arxiv.org/abs/2607.00191v1)。
分级理由：协同感知伙伴选择，用户指定 B。
阅读：摘要、§V-A/B
设定：V2X-R/V2X-Radar/UAV3D-mini，端到端softgate→topK特征，车辆K1、无人机K4相机；协同感知。
不据B级材料作正式完全相同/高度重叠判定。

### #81 Select2Col: Leveraging Spatial-Temporal Importance of Semantic Information for Efficient Collaborative Perception

2024；出处待核实；不推断会议；[来源](https://doi.org/10.1109/tvt.2024.3390414)。
分级理由：协同感知协作者选择，用户指定 B。
阅读：arXiv2307.16517摘要、§VII-A
设定：OPV2V/V2XSet/V2V4Real，AP@.3/.5/.7，历史2帧、异步及带宽建模；GNN挑协作者，感知非轨迹。
不据B级材料作正式完全相同/高度重叠判定。

### #F7 ASlib: A Benchmark Library for Algorithm Selection

2015预印本；2016期刊版；Artificial Intelligence（OpenAlex primary_location）；[来源](https://arxiv.org/abs/1506.02465)。
分级理由：用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。
作者：Bernd Bischl; Pascal Kerschke; Lars Kotthoff; Marius Lindauer; Yuri Malitsky; Alexandre Fréchette; Holger Hoos; Frank Hutter; Kevin Leyton-Brown; Kevin Tierney; Joaquin Vanschoren
阅读：摘要、§1、§4脚注5/6、§6.1–6.3及Fig.5，PDF pp.1–2、10、19–22
设定：17个算法选择场景，分类/回归/聚类选择器；统一10折，SVM/随机森林用内部3折嵌套CV调参；计入特征计算成本，评价解决比例、PAR10及相对逐实例最佳的误分类惩罚。
结论：VBS逐实例选真实最佳，SBS按全实例平均性能选单一solver；Fig.5直接报告关闭SBS到VBS差距的比例，0=SBS、1=VBS，负值比SBS更差。因此‘上限—可部署选择器—兑现比例’不是新范式。作用对象是算法而非固定K轨迹输入；不据B级判断CL112完全或高度重叠。

> a value of 0 corresponds to the single best solver and a value of 1 to the virtual best.

定位：Fig.5，PDF p.22
不据B级材料作正式完全相同/高度重叠判定。

### #F7 Automated Algorithm Selection: Survey and Perspectives

2018（预印本及OpenAlex年份）；Evolutionary Computation（OpenAlex primary_location；不推断卷期年）；[来源](https://arxiv.org/abs/1811.11597)。
分级理由：用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。
作者：Pascal Kerschke; Holger H. Hoos; Frank Neumann; Heike Trautmann
阅读：摘要、§2相关定义PDF p.5、§4/5交界的TSP实例p.21；综述无统一新实验的完整protocol
设定：综述离散/连续优化中的实例特征与选择器；p.5以VBS、SBS及gap关闭比例评估，p.21以TSP、PAR10及特征成本说明可兑现差距。
结论：明确把oracle/VBS当理想选择下界（损失越低越好），SBS作为自然参照；强调互补性与廉价有信息的特征共同决定实际收益。这是C2宽泛表述的已知方法学背景，而非CL112具体输入动作先例。

> the fraction of the VBS-SBS gap closed by any per-instance algorithm selector

定位：§2，PDF p.5
不据B级材料作正式完全相同/高度重叠判定。

### #F7 From dynamic classifier selection to dynamic ensemble selection

2007在线/API年份；2008卷期（出版方）；Pattern Recognition 41(5):1718–1731（出版方检索返回）；[来源](https://doi.org/10.1016/j.patcog.2007.10.015)。
分级理由：用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。
作者：Albert H. R. Ko; Robert Sabourin; Alceu Souza Britto, Jr.
阅读：出版方可索引摘要、Introduction、Experimental protocol for KNN和Discussion片段；直接open返回403
设定：NIST SD19十类手写数字；随机子空间生成KNN池，每分类器取132特征中的32，KNN的K=1；比较静态、动态分类器与动态集成选择。
结论：KNORA用验证集邻域中oracle性质估计可用分类器组合；指出动态分类器与oracle之间已有较大差距。它提供较早的范式出处，但不是未来标签可在部署时取得，也不是穷举固定K轨迹输入。

> a large performance gap between dynamic classifier selection and the oracle

定位：Introduction，出版方公开检索片段
不据B级材料作正式完全相同/高度重叠判定。

### #F7 Dynamic classifier selection: Recent advances and perspectives

2017在线/API年份；2018卷期（出版方）；Information Fusion，2018年5月，pp.195–216（出版方检索返回）；[来源](https://doi.org/10.1016/j.inffus.2017.09.010)。
分级理由：用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。
作者：Rafael M. O. Cruz; Robert Sabourin; George D. C. Cavalcanti
阅读：出版方摘要和Introduction公开片段；直接open返回403
设定：18种动态分类器/集成选择方法，与静态集成、按验证集选single-best、majority vote及常规分类器比较；同数据划分、同分类器池。未取得§6完整数据集清单，不猜数量。
结论：综述按局部能力估计、oracle/ranking等信息来源以及单分类器/集成选择方式分类，证明逐查询选择与理想选择之间的差距属于成熟研究背景；不据摘要赋予A级重叠等级。

> the same division of datasets, as well as the same pool of classifiers.

定位：Introduction，出版方公开检索片段
不据B级材料作正式完全相同/高度重叠判定。

### #86 Social-Transmotion: Promptable Human Trajectory Prediction

2023；International Conference on Learning Representations；[来源](https://arxiv.org/abs/2312.16168)。
分级理由：遮蔽模态/身体关键点/时间步，未选择整个输入agent身份。
阅读：摘要、§3.6/4.1及Table3/4
设定：JTA/JRDB/ETH等，9→12步@2.5Hz；缺失模态、关键点和时间帧mask。
不据B级材料作正式完全相同/高度重叠判定。

### #87 Multi-Transmotion: Pre-trained Model for Human Motion Prediction

2024；Conference on Robot Learning；[来源](https://arxiv.org/abs/2411.02673)。
分级理由：预训练缺失身体关键点/时间步，不是选择整agent。
阅读：摘要、§3/4.1及附录A.3
设定：六个预训练数据集；NBA2→4s、JTA3.6→4.8s、AMASS/3DPW姿态；随机关键点与10%帧mask。
不据B级材料作正式完全相同/高度重叠判定。

### #88 A Generalizable Physics-guided Causal Model for Trajectory Prediction in Autonomous Driving

2026；IEEE International Conference on Robotics and Automation；[来源](https://arxiv.org/abs/2602.13936)。
分级理由：干预潜在因果变量而非输入agent身份。
阅读：摘要、§IV实验设定及干预对象
设定：nuPlan Pittsburgh35058→nuScenes，10%WOMD→nuPlan20756；100epoch、六输出模态。
不据B级材料作正式完全相同/高度重叠判定。

### #89 SGCN:Sparse Graph Convolution Network for Pedestrian Trajectory Prediction

2021；Computer Vision and Pattern Recognition；[来源](https://arxiv.org/abs/2104.01528)。
分级理由：有交互边门控，但未见冻结预测器选择实验、输入oracle或随机agent选择对照，不满足新增A交集。
阅读：摘要、§4/消融
设定：ETH/UCY3.2→4.8s，best20，150epochs；端到端学习稀疏图。
不据B级材料作正式完全相同/高度重叠判定。

### #90 Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective

2021；Computer Vision and Pattern Recognition；[来源](https://arxiv.org/abs/2111.14820)。
分级理由：域/特征扰动与因果表征学习，非整个输入agent选择或反事实替换。
阅读：摘要、§4.1及输入噪声定义
设定：STGAT/PECNet、ETH/UCY和合成分离距离域，五seed；第三输入特征为曲率噪声α1–64。
不据B级材料作正式完全相同/高度重叠判定。

### #91 Generative Causal Representation Learning for Out-of-Distribution Motion Forecasting

2023；International Conference on Machine Learning；[来源](https://arxiv.org/abs/2302.08635)。
分级理由：域生成与潜在因果表示，非输入agent删换选择。
阅读：摘要、§4及设定
设定：STGAT、ETH/UCY噪声第三特征，八个合成分离距离域10k/3k/5k。
不据B级材料作正式完全相同/高度重叠判定。

### #92 CILF: Causality Inspired Learning Framework for Out-of-Distribution Vehicle Trajectory Prediction

2023；Asian Conference on Pattern Recognition；[来源](https://arxiv.org/abs/2307.05624)。
分级理由：因果域表示与风格迁移，非整agent选择。
阅读：摘要、§5
设定：NGSIM/INTERACTION，3→5s，S/CS-LSTM/MFP；域对比和潜变量解耦。
不据B级材料作正式完全相同/高度重叠判定。

### #93 Forecasting the Past: Gradient-Based Distribution Shift Detection in Trajectory Prediction

2026；arXiv.org；[来源](https://arxiv.org/abs/2604.12425)。
分级理由：重构历史片段诊断分布漂移，未作用于输入agent身份。
阅读：摘要、§4
设定：冻结编码器配post-hoc重构解码器；Shifts388406/36804及Argoverse1左/右转/速度OOD。
不据B级材料作正式完全相同/高度重叠判定。

### #94 Causally-Aware Hierarchical Graph Neural Networks for Robust Trajectory Prediction

2026；IEEE Transactions on Vehicular Technology；[来源](https://ira.lib.polyu.edu.hk/handle/10397/120309?mode=simple)。
分级理由：图注意力/时间帧屏蔽和传感噪声，不是整个agent的删换/反事实；不满足新增A交集。
阅读：作者机构公开稿摘要、§V-A/B，PDFpp.12–17
设定：Argoverse333k五秒片段，minADE/minFDE；曲率噪声训练α2测试α6，测试删除20%内部时间帧而保留首尾。
不据B级材料作正式完全相同/高度重叠判定。

### #95 SC-Mamba: Causal Disentanglement of Driver Intent and Style for Autonomous Driving Motion Forecasting

2026；International Conference on Information, Intelligence, Systems and Applications；[来源](https://doi.org/10.1109/IISA71656.2026.11705543)。
分级理由：反事实作用于intent/style潜变量，非输入agent身份；无同动作H。
阅读：作者预印本摘要、§4.3/4.4及限制；https://www.preprints.org/manuscript/202607.2010
设定：Argoverse2标准focal agent协议，30epochs、batch32；另三seed；validation评估，潜在intent/style交换。
不据B级材料作正式完全相同/高度重叠判定。

### #96 Planning-Aware Diffusion Networks for Enhanced Motion Forecasting in Autonomous Driving

2024；arXiv 预印本；[来源](https://arxiv.org/html/2410.19639v1)。
分级理由：全agent多模态融合和规划信息，非输入agent删换选择。
阅读：摘要、§III-A/IV-A–C HTML（PDF404）
设定：Argoverse；§IV-C称训练/验证各载入1000样本，AdamW 1e−5；minADE/FDE/MR/Brier。
不据B级材料作正式完全相同/高度重叠判定。

### #97 BEVTraj: Map-Free End-to-End Trajectory Prediction in Bird’s-Eye View with Deformable Attention and Sparse Goal Proposals

2025；arXiv 预印本；[来源](https://arxiv.org/abs/2509.10080)。
分级理由：选择BEV位置和输出目标候选，不是整agent身份选择。
阅读：摘要、§IV-A/B
设定：nuScenes约32k/9k，AV2Sensor28k/6k；2→6s；30epochs，batch8；端到端。
不据B级材料作正式完全相同/高度重叠判定。

### #98 Rethinking Trajectory Forecasting Evaluation

2021；arXiv 预印本；[来源](https://arxiv.org/abs/2107.10297)。
分级理由：评估指标加权，不是输入agent选择；不是所找ECCV2026。
阅读：摘要、§3.1 PDFpp.3–4
设定：64次预训练GA3C-CADRL rollout拟合CIOC代价，单轮车避碰示例；规划梯度加权ADE。
不据B级材料作正式完全相同/高度重叠判定。

### #99 Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles

2026；arXiv 预印本；[来源](https://arxiv.org/abs/2609.04364)。
分级理由：V2X感知贡献者选择，用户指定B；其oracle不是预测输入动作ADE。
阅读：摘要、§V/VI设定及oracle定义
设定：CAV仿真最多31车；Kcav0/2/4/8/N−1，每配置50帧；300ms AoI；对比随机协作者及GT检测增益greedy oracle。
不据B级材料作正式完全相同/高度重叠判定。

### #100 CASTNet: A Context-Aware, Spatio-Temporal Dynamic Motion Prediction Ensemble for Autonomous Driving

2024；ACM Transactions on Cyber-Physical Systems（API）；[来源](https://doi.org/10.1145/3648622)。
分级理由：选择专家输出而非输入agent；新增A严格标准下只计B。
阅读：作者机构摘要及实验范围；web作者索引502，公开GET200但download链接仍为ACM摘要页；详细实验设定未取得
设定：nuScenes，CNN及图预测骨干，动态上下文ensemble/轨迹融合；性能、延迟、模型规模消融。
不据B级材料作正式完全相同/高度重叠判定。

### #101 Atten-LTC-Enhanced MoE Model for Agent Trajectory Prediction in Autonomous Driving

2026；Sensors（出版方）；[来源](https://doi.org/10.3390/s26020479)。
分级理由：MoE专家/特征融合，非agent删除或输入oracle。
阅读：摘要、§4.1 PDF
设定：Argoverse单目标与INTERACTION多目标；随机7:1:2，minADE6/minFDE6；MoE端点生成。
不据B级材料作正式完全相同/高度重叠判定。

### #102 STRAP: Spatial-Temporal Risk-Attentive Vehicle Trajectory Prediction for Autonomous Driving

2025；IEEE ITSC（出版方）；[来源](https://arxiv.org/abs/2507.08563)。
分级理由：风险注意力训练，未见冻结输入选择、输入oracle或随机选择基线。
阅读：摘要、§III/IV-A PDFp.5
设定：NGSIM7.7M/HighD17.7M目标片段，3→5s，7:1:2；风险损失及attention整体训练。
不据B级材料作正式完全相同/高度重叠判定。

### #103 SWIFT: A Small-World Interaction Framework for Flow-Aware Trajectory Prediction in Autonomous Driving

2026；IEEE TPAMI（API）；[来源](https://arxiv.org/abs/2607.09741)。
分级理由：随机增删换是结构优化内部提案，不是随机agent选择对照；拓扑最优不是未来误差oracle，未见冻结预测器的选择比较。
阅读：摘要、Algorithm1、§IV-A/B/C
设定：nuScenes/MoCAD/NGSIM；图结构模拟退火随机增删换边但优化拓扑代价，随后整体训练；噪声ρ0/3/6，60%训练及跨地点评估。
不据B级材料作正式完全相同/高度重叠判定。
