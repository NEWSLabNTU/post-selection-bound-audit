# WOMD 两条非 UniTraj 实现的科学设计与问询复核

Tier 1 - 若把训练人群或决策时刻的差异当成模型差异，论文会解释错对象。在全量构建前按同一训练分片与实际消费代码纠正。
Action: none

**负责人的最终选择。** 在逐项复核后，负责人确认共同训练人群采用原参考名单中 raw80 物理终点有效的中心，按三份原物理顺序取子序列。两线共用 raw20、0–20 历史、21–80 训练未来、CL250 既有次序的 31 个邻居和单中心监督。评估使用登记自车窗的 raw21–50，资格独立于第 80 帧。此前问询及下文“建议”保留裁定前的论证。正式训练启动仍需实际入口、数据及资源实测；本文记录科研取舍与证据。[C01][C02][C07][C08][N01]

这项取舍服务于同一检查点内对名单干预的配对比较。若 UniTraj 之外的实现也出现响应，可以报告现象在该实现、该训练人群及所测种子中出现。若不同模型的响应强度不同，训练人群仍是可能解释。保留 DenseTNT 用真实六秒终点训练目标打分这一机制，也使两个新模型配到同一批中心；与前三模型做严格同人群的架构归因超出本次结论。若以后确需检验训练人群对某个模型的影响，须在同一模型上改变训练人群、匹配其余训练条件并重训；当前主要问题没有要求这笔开销。[C01][C02][C24][C25][N01]

## 研究问题与可写结论

固定一个已训练模型、一颗种子、同一自车和决策时刻。比较原名单与干预名单下模型自己排第一的 30 帧轨迹。论文中的收益方向是原名单 ADE 减动作 ADE。事后最优收益空间取包含原名单在内的最佳动作；决策时可兑现的收益来自既定信息下选出的动作。两个量回答不同问题。纯粹改变输入名单没有改变现实中车辆的运动。若另一份公开实现也观察到同类结果，可削弱“现象完全来自 UniTraj 模型代码”的解释。共同的成员清单、选择规则和评分仍可能产生共同效应。实现、表示和训练目标同时不同，无法从模型间差值归因到单一架构因素。逐模型、逐种子保留结果，包括不一致或不可用的读数。[C01][C02][C03]

**裁定溯源。** 我回查了在线假设台账和研究日志中两种模型的命中段、上下文、后续跨模型决定及其本地原件。台账索引 222375 记录 11/21 帧待定；225068–226147 区分撤回的公开权重假设、自训背景与负责人同意自训的原话；255324 所引 31 槽裁定的文件及上下文指 MTR。CL649 定义同一批训练记录、三种子、每模型固定最近 K 个邻居、三类动作和 ego 的 3 秒 Top-1 ADE。CL659 确认两条线先做 WOMD。CL699 明定后续模型计划包含第二轮与噪声对照。此前关于 DenseTNT 单样本评估的是审查建议。查阅范围未找到针对这两模型具体 K、历史长度和时域损失的负责人签字。第三模型锁定仍须核对 AutoBot 留出揭示的先后；目前能证实的是 S2 修订签字及独立的 7b 要求，本文件不主张已锁定或已证实事前性。[C01][C02][C03][C04][C05][C06]

## 独立意见与 Fable 的分歧

问询前我的候选是原始第 20 帧为锚、用 10–20 的 11 帧历史、监督 21–80、31 个当前有效邻居、并列按 ID。原意见先留存，发送正文与附录未包含它。Fable 5.2 实收 7,868 个输入 tokens，使用 31,516 个输出 tokens（含 25,255 个思考 tokens），上限 64,000，以 end_turn 正常结束。下表逐项处理它的答复，提案仍待负责人决定。[C07][C08][C09][C10]

| 问题 | 核查、取舍与对论文的影响 |
|---|---|
| 决策时刻及终点 | 采用 raw20，主评分 raw21–50，训练窗口建议 raw21–80。原序列编号 0–90，raw20 后实际至多 70 步。改用原生 raw10 的场景 ID 仍可配对，决策时点与评分标签相差一秒。名义 6 秒监督也不保证各架构评分头表达同一事件。若按 native-clock 做比较，须变更主问题。 [C01][C11][C12] |
| 11 或 21 帧 | 采纳 Fable 对信息差异的批评，优先建议两条新线采用 0–20 的 21 帧。理由是以同一可观察历史重做一次不同代码实现的名单干预。11 帧方案保留模型习惯，但能丢掉早期唯一可见的对象。在 DenseTNT 中不能直接把常数改为 21：20 段的最后一段 j=19，时间独热位置 30+1+19=50，随后类型值恰也写入 50。需分配互不重叠的特征位，并同步时钟、动态地图及训练标签；披露它是输入适配。这一处的工程成本可在全量前用一个真实场景核定。 [C11][C13][C14][N01] |
| K 与候选池 | 建议两条线均用 31 个非中心邻居，加固定中心。采用旧名单构造的实际次序，包括过去 21 帧出现过、当前无效排末以及原生并列顺序。比对物理 ID；Fable 的物理 ID 次键是新规则，会改变边界并列者，我撤回事前的 ID 次键。若两线刻意采用新规则，应改称同一预算、新名单语义。历史 WOMD 的 K=14/31/63 计数为 4,972/3,247/1,084，分母 5,858；共同预算 31 同时保留 3,247 个有替换候选的历史窗。该比例用于相同总体和规则，其它总体没有这个已知上界。原报告还有逐窗外部候选数的合计及分位数。 [C04][C15][C16] |
| 名单干预与可比性 | 删除后冻结其他身份，无补位。替换按明确的槽内和槽外身份一进一出，重排不改成员。目标、地图、时刻和参照坐标保持相同。原建议“资格差异只影响当前有效者不足 K 的窗”对完整动作集不成立：即便已有 K 个当前有效者，增加一个仅早期有效者也能新增一个槽外替换。两线共同有定义的同一物理操作可以配对；不同 K 下也可能共享一对替换 ID，但背景名单和动作集合不同。某人未进入编码器时，应区分表示上的无变化与真实零效应，保留登记分母。 [C02][C15][C16][N01] |
| 单中心与训练标签 | 训练单位建议沿用 486,484 个已接受的场景与中心；507 个 MTR 额外记录排除。评估再固定 SDC。真实例中五个训练中心只有一个是 SDC。Fable 的“SDC 放在 DenseTNT 第零位”适用于 ego 评估；训练时第零位必须是本次预测中心，SDC 身份另存。NDPNet 原生会额外监督互动对象、AV 和部分行人/骑车人，需限制到指定中心；此时重设行人/骑车人的时间阈值没有用途。 [C01][C17][C18][C19] |
| NDPNet 分类及 Top-1 | 60 步下原生比例索引为 21、36、59（零基），即 2.2、3.7、6.0 秒。原生三处有效掩码使用绝对张量位置 40、60、90；短张量会越界，补假值才会导致分类监督全无，不能保证“静默”。Top-1 要由实际训练过的打分头选出。建议保留原 3、5 秒的箱阈值和两个时点的资格，匹配按原代码“任一时点”的含义，同步修改分类掩码与匹配代码，winner 及轨迹回归仍按真实有效的训练未来。原生 8 秒约束被移除，需披露。Fable 的 6 秒 4.4×2.2 是从 5、8 秒线性插值得到的新阈值，无该模型的校准证据；这轮不需要为它设新门。 [C19][C20][C21][N01] |
| NDPNet 一致性项 | 沿用两项开关及 0.5、0.1；披露 x-scale 和真值朝向增量的符号差。代码的 loss_steps 默认是 80，近段 30 属于解码结构，不能据此推断一致性只覆盖评分 30 帧。60 步时必须显式绑定损失长度。位置和朝向项都以图中车辆总数为分母，令上下文车辆数从 1 变成 9 时，含中心的分母从 2 变为 10，即使中心误差相同，项的权重也会缩小到五分之一。建议在单中心任务中按有资格的中心定义分母、明确逐时步有效性，披露归一化调整。无需另训一组模型估梯度份额或采用十倍门槛。 [C01][C19][C22][C23] |
| DenseTNT 端点与回归 | 数据构造把无效未来乘成零。选定的 DenseTNT 损失使用真实终点对应的 goal，分类和 teacher-forced 回归共用该 goal，无效中间点也进入默认 smooth-L1。屏蔽时按有效坐标数定义回归平均，防止较多缺失的中心被额外降权。附加 3/5 秒损失默认系数是零。只屏蔽终点 NLL 不能让缺端点的同一条记录获得原生轨迹回归。建议屏蔽有端点记录的无效中间步；在终点缺失时，零填充、伪造终点、以零梯度宣称等量监督都会改变科学解释。训练用参考缓存的过滤器还写零到未来有效性切片末位，原始 Scenario 的物理有效性才是判断 6 秒监督的依据。 [C24][C25][C26][C27][C28][C29] |
| DenseTNT 的补齐和打分 | 行被切片两次，未屏蔽补齐列。保留公开网络，基线与其变体分别做批大小 1 的前向，以消除同批其他样本导致的补齐差。固定每批成员仍可能产生不等的补齐量，不默认等价。训练时另记真实共同补齐的样本数，吞吐影响交实际计时。Fable 提议修改训练和评估注意力掩码，会产生另一种预测器；现无证据该改动是回答论文问题的必要条件。按原生打分选 Top-1：NDPNet 的 sigmoid 保留 logits 次序；DenseTNT 的 NMS 首先按分数排序，首项无已有目标可抑制。保留原排序和原密度分数，六个截取分数不重新归一。 [C01][C19][C30][C31][C32] |
| 三种子、预算、检查点 | 推荐固定 20261006/7/8，各用已绑定的物理顺序，保留尾批。每颗种子的模型初始化、实际曝光、批大小和每步参与的中心必须分别可追溯。NDPNet 候选 32 轮、DenseTNT 30 轮，采用预写的最后轮检查点。486,484/48,379=10.056 表示平均每个原场景对应的参考中心数，并非优化步数或计算量的十倍定律。共同样本若改为子集，必须重算每轮有效曝光与更新数。不能见到晚期曲线或评估效果再切换为最好检查点。 [C01][C17][C19][C24][N01] |
| 可删的额外工作 | 不增加原生时钟重训、K 扫描、损失消融、同种子整轮重跑或为取得配对 Example 而另下载一套数据。既有三类动作中保留换序，随机权重检查不能替代正式检查点的换序读数；非零结果也可能来自数值次序、并列或稀疏邻域选择，不能直接判为程序错误。minADE6 与输出位移不能单独分解轨迹形变和模式切换。若已有冻结机制读数给出相应证据，按原定义报告。阈值、补充新子组和跨模型显著性检验均无此轮授权。 [C01][C02][C03][C16][N01] |

Fable 在公式中把差写成动作 ADE 减原名单 ADE，后文计算事后收益时又反过来。描述误差变化可以用前一个方向，但登记的收益必须始终按原名单减动作计算。ADE 的单位在各线均为米，逐模型报告实际效应大小及其噪声参照是有意义的。原生模式分数只用于模型内排序，不能把两个模型的分数当成同一种概率。不同种子同时改变初始化与样本顺序，三颗种子只能描述这三次重训的差异。训练时建议沿用基线名单，避免把干预训练成数据增强；对新规则的筛选和任何效果分析仍要保持在原有开发、报告与留出边界内。[C01][C02][C03][C09][N01]

Fable 建议统计名单并列和增删有效性、评估补齐敏感性、比较原版准确率，并根据这些读数决定是否追加实验。已有对象计数足以支持提出预算，已有单样本删除验证支持物理身份操作。在正式数据上保留会影响动作分母的实际身份和每颗种子的曝光即可。批大小 1 直接去掉同批样本这一混杂来源，逐模型正常训练读数足以判断能否进入评分。假如适配后的科学问题改为复现官方榜单，才需要重新审视原生时钟和官方表示；不以见到验证曲线后的主观判断切换实验配方。[C01][C02][C09][C16][C39][N01]

## 一项必须明确的取舍

在第一个原始训练分片，472 个场景与 4,722 个参考中心全部对上。3,805 个中心有 raw80 终点；917 个缺失。3,533 个中心的 60 步全有效。因此有终点但中间缺测的中心是 3,805−3,533=272 个。直接要求全轨迹完整会丢 1,189 个，比原生端点有效条件多丢这 272 个。这个分片没有一个中心完全没有未来。把 DenseTNT 缺端点目标静默筛掉，会使“同一批训练记录”失实。此处覆盖率尚不能外推为全体 486,484 个中心的精确比例。[C33][C34]

如果保持 DenseTNT 的固定 6 秒终点训练目标，我推荐在两条新线采用相同的 raw80 有效训练交集，保留参考种子顺序的子序列，用原始掩码保留中间部分有效的轨迹。这样可以分清两份新实现之间的差异，但相对 AutoBot、Wayformer、MTR 的训练人群少了部分目标。这是对既有共同训练记录要求的实质偏离，须负责人明确同意。这个筛选只涉及训练标签；评估仍用各自登记的自车窗与 30 帧评分资格，不能因 6 秒终点缺失改评估母体。若共同训练成员是不可放宽的前提，应保留全部成员，单独设计可在终点缺失时定义的 DenseTNT 训练目标，并先说明该目标如何给原生 goal 打分头和条件回归提供监督。两条路不能包装为同一实验。交集大小可在正式构建的成员遍历中同时计数，无需事先全量生成模型张量。 [C02][C17][C24][C25][C33][N01]

若负责人保留完整人群，一个可审议的具体替代是：对有终点记录沿用真实 goal 的监督；对缺终点但有可见未来的记录，由模型自己提出候选 goal 并解码轨迹，仅以已观测时步计算最贴近候选的回归损失。这些记录能训练轨迹解码和共享编码，不能提供直接的 6 秒终点类别标签。这样的目标对缺终点样本引入了候选选择，会改变训练计算与解释。现阶段应记录为待单独设计的替代，不据此写成已实现配方。[C24][C25][C26][N01]

对单片三时点联合表独立求和，raw50、70、80 有效的中心分别是 4,581、4,059、3,805。保留原生 3/5 秒分类掩码的分母是 4,048，加上 6 秒则为 3,791。改成 3 秒终点仍会排除 141 个，另有 785 个中心的第 3 秒有标签而第 6 秒没有。这些数是不同的监督人群，不能由“仍用同一份清单”消除差别。[C37]

在建议的 3,805 个共同训练中心里，NDPNet 的 3/5 秒分类资格为 3,791，余下 14 个仍可贡献有标签时步的回归。DenseTNT 可以在 3,805 个上训练终点。两模型可以配到同一条轨迹，但各损失项实际使用的人数和时步仍须分别报告。进入交集取决于未来 6 秒时车辆是否仍有追踪标签。如果可见时长与运动或场景有关，此筛选可能改变训练分布；现有数字只证实覆盖差异。[C24][C33][C37][N01]

## 118 资源安排与开训依据

依负责人最新安排，训练和模型数据构建优先放 118。241 仅作为原始训练资料来源。现场两张 5090 的利用率分别为 97% 和 83%。一次低优先级、仅读训练掩码的 241 普查在 1,200 秒后超时，没有收到已完成分片；恢复入口检测到原读取进程后退出，没有启动第二个读取任务。因此全量 6 秒交集的大小仍未知，留待在 118 准备数据时从原始分片汇总。以下时间范围不包含对 241 计算资源的预订。[C33][C42][C43][C44][N01]

241 的原始清单列出 100 片，现场均存在，共 43,399,739,986 字节。本次重算 00008、物理成员文件及三个顺序文件；其它原片的本次核查仅为在位及大小。118 快照显示两张 4090 分别空闲 24,109 和 24,140 MiB，账户实验盘可写且报告约 20.72 TB 空闲。这是当时的容量，不构成 GPU 预约。原片解码和成员匹配实测 0.513 秒是 00008 已暖缓存的一段，未计清单加载、模型编码、磁盘落地或反向训练。在选定训练样本和表示后，构建计时应按场景共享部分及逐中心部分分别外推；训练排期还需同一设备上的实测步时、可用批量与总步数。目前缺少把两个模型的正式开训日期或六次训练墙钟写成可信数字的依据。[C33][C35][C36]

NDPNet 已消费同一个真实训练样本。原生 11/80 图构建得到 65 个地图多边形、24,614 个地图点、202 条车道拓扑边。原始第 20 帧有效的五个参考成员中，一个在以第 10 帧为锚的原生入图环节消失；五个中只有两个被原生 target 标志选中。该场景无活动信号，也无需要两端点插值的多边形类型。CPU 对象与地图提取分别 0.0082、0.0730 秒，证明实际输入路线可以运行。场景地图应按场景复用；这个记录不能给出换成 21/60、逐中心构建、写盘与训练的完整耗时。[C38]

DenseTNT 已在同一真实场景上调用原生 Cython 道路和对象向量化、VectorNet 及目标解码器。中心 0 有完整 60 步。候选输入使用 11 帧历史，产出 8 条对象折线、37 条地图折线、20,069 个目标候选。随机初始化 CPU 前向和反向用时 0.360 秒，76 组梯度均有限。另一次去掉邻居 35（本场景 SDC）后，中心 0 与其它身份保留，地图张量和候选网格相同。单条中心构建 0.0232 秒。按此例成本机械折算，486,484 条约 3.1 CPU 小时；NDPNet 按场景复用地图，48,379 个场景乘 0.073 秒约 0.98 CPU 小时，限地图提取。这两个数量级都没有包括完整分片生产、输入输出争用、正式 21 帧适配及 GPU 训练。此 DenseTNT 桥使用 Scenario 原始地图顶点，未与官方 Example 的固定采样逐张量对齐；纯向量路径不启用栅格或可选的信号折线分支。不把这条准备结果写成官方 marginal 配方复现。[C38][C39][C40][C41][N01]

训练资源设在 118，每模型拟用一张 RTX 4090，同一模型三颗种子串行。原始 Scenario 与原成员顺序在实验盘共用一份；实际训练读盘根据各自正式分片在本地 NVMe 和实验盘的同顺序加载计时决定。118 提供 Python 3.10、Torch 2.11.0+cu128 及 Linux 编译工具；在盘点的两个环境里未找到 NDPNet 所需的 PyG 扩展。源文件与模型包、历史 MTR H5 必须分开计量。[C35][C45][N01]

已核原件包括裁定与最近交接、当前账本及日志相关段、名单生产与模型消费代码、问询原答、服务器原始只读回执及条件训练统计。未重读无关研发会话，未访问评估原始标签、留出标签或既有封存判断。[N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt\HANDOFF_NDPNET_DENSETNT_WOMD.md | 088bce79ef151f133e73a28b7eb14c8b525fd76cccd53e013d65e5d16d6d8f94
C02 | line | T5\cl649_three_model_tech_survey\DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md | 15 | contains "同一批训练记录，三颗种子"
C03 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照"
C04 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 5 | contains "槽数：31"
C05 | sha | T5\cl659_supplement_to_cl656\SUPPLEMENT_01_TO_CL656_HANDOFF.md | b4869794a7d147ee801e9ee84a2e3d1cfba900a9629fc082ce878376e500c223
C06 | line | T5\s2_heldout_registration_amendment_01\R7_OWNER_SIGNOFF.md | 5 | contains "Formal data access is a separate decision"
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\PRIOR.md | 2e963515dbfce778b556f1de00c2fa3deb9a5bf2f093e8088cef296cbb5e1d34
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\api_02_network\AFTER.json | dc6a69b5d8d190c3538ac7285e3c654c176e8726506419793453171fd0c2f378
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\api_02_network\RESPONSE.md | 7cf92bd60eb3d93538503701c0f02b20c1f4dab85ef6e83516973b7eb55695ad
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\api_02_network\REQUEST.txt | 86a107706f1432ca015dba63750811cb05913152d2be7c0d0caa15860840bf28
C11 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 40 | contains "窗口只用第 0–80 帧"
C12 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 72 | contains "ego['position'][20]"
C13 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils_cython.pyx | 525 | contains "cur + 1 + j"
C14 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils_cython.pyx | 528 | contains "tracks_type[i]"
C15 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 88 | contains "order=np.argsort(distance)"
C16 | sha | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 3124ddd3295212262eb0440154497057aac69c328d443f22c63ae45d934fc5b2
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md | 56d268e92a1aa18adf10ed1bd5ba7ab9d8d63f6785392ece5b2ad76a749c6b37
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\matched_training_member.json | 10120fd9cce9e560497c2096d2062730e53e87eb44db6db6d21ee6fed6765937
C19 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 195 | contains "[40, 60, 90]"
C20 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\metrics\utils.py | 98 | contains "num_steps * 3 // 8 - 1"
C21 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\metrics\utils.py | 112 | contains ".any(dim=-2)"
C22 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 99 | contains "vehicle_mask.sum()"
C23 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 573 | contains "default=80"
C24 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\modeling\decoder.py | 191 | contains "assert labels_is_valid[i][final_idx]"
C25 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\modeling\decoder.py | 138 | contains "goals_2D_labels"
C26 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\modeling\decoder.py | 167 | contains "F.smooth_l1_loss"
C27 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils.py | 228 | contains "default=0.0"
C28 | line | T5\cl208_womd_train_full_data\source_readback\base_dataset.py | 1018 | contains "future_mask[-1]=0"
C29 | line | T5\cl208_womd_train_full_data\source_readback\base_dataset.py | 597 | contains "center_gt_trajs_mask = obj_trajs_future_mask"
C30 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\modeling\vectornet.py | 286 | contains "[:length][:length]"
C31 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils.py | 982 | contains "np.argsort(-scores)"
C32 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 450 | contains "torch.sigmoid"
C33 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shard00008_training_support.json | be4e8c508a45a1aebe8402392a47e59cd00bc7a35a0bf83a08cd5033c931ee80
C34 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\read_training_support_241.py | 76 | contains "valid_endpoint60"
C35 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\118_20261202_a2\readback.txt | dfa86c1978b090646c2065ced31e091c052d6915f9b4535da22d5937ef81e1fb
C36 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\241_20261202_a2\0001_10.4.42.241\stdout.txt | c9fa302e32995cb563b3fe757623de4b3f4a9ff04a55c01ff6c4cd488a458c82
C37 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shard00008_endpoint_support.json | fe4058f37fb72f9d1135ba72c622f723264ca6d4a350f266e3be52d59c85fa62
C38 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\DELIVERY_NDPNET_NATIVE_TRAINING_SCENE.md | adbeadfd94b04841fcb665dae9ab628b7f37316a3eb6cd78eddbda1c08f0a6c1
C39 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\native_dense_cpu_first.txt | b51dc85db50736e7e1547ebe54a6871355778b7a4b917af741fe72aaba1829c9
C40 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\dataset_waymo.py | 734 | contains "if 'tf_poly' in args.other_params"
C41 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\scenario_to_m2i.py | 12 | contains "Use original Scenario vertices"
C42 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\ssh_log\0002_10.4.42.241\meta.json | 44f8eff873fbc1adef9ef92eb677d4526f7b193eaf18a9b6cb47223d64b32fb2
C43 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\recovery_receipt\stdout.txt | 25212c6df7a474188b17f2d78994b201faf3878a1a54f57f31f7206bb752f313
C44 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\recovery_receipt\meta.json | 177a68183744563a457b92d1e272761e0d3d7337875a95193838921024f59f3f
C45 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\118_feasibility\DELIVERY_118_TWO_MODEL_FEASIBILITY.md | ad4b640403856bbe5e99d8cd677b2fde8323d0b4a80e77695b1b8e075ad102ce
N01 | nocode | 当轮审查意见、计算例、阅读边界及本次会话中负责人明确同意的科学取舍。
```
