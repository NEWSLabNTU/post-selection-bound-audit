## 4 NDPNet

版本：`HuaHu-yizhou/NDPNet` 提交 `814544e98171f2bd1e27e63f99aa4ba6794f05ab`（提交号取自 [C03]，克隆后核对一致）。README 写明代码基于 QCNet 〔NDPNet README.md:172〕；仓库里没有 UniTraj 的代码或导入。本节由子代理通读全部源码后给出，121 条代码出处全部由脚本解析出行号；我独立复核了其中决定结论的几处（对象保留规则、各交互半径与 300 上限、`interp_arc` 无定义、两处删除数据的代码、写死的步数常量、种子），与子代理一致。

论文正文没有取到（CVF 页面返回 403，arXiv 检索无结果），凡只能从论文得到的条目写未查到 〔网页 https://openaccess.thecvf.com/content/CVPR2026/papers/Hu_Perceiving_the_Near_Reasoning_the_Distant_Coherent_Long-Horizon_Trajectory_Prediction_CVPR_2026_paper.pdf〕。

### Q1 输入表示（已核实）

- 对象是图节点，离散条目。每个 WOMD track 是 PyG 异构图里的一个 `agent` 节点 〔NDPNet datasets/waymo_dataset.py:315〕，带逐时刻的位置、朝向、速度、尺寸和有效掩码 〔NDPNet datasets/waymo_dataset.py:259〕。模型读入的都是相对量：相对自身朝向的位移与速度、类型嵌入 〔NDPNet modules/NDPNet_agent_encoder.py:76〕 〔NDPNet modules/NDPNet_agent_encoder.py:138〕；对象之间的边特征是相对距离、方位、朝向 〔NDPNet modules/NDPNet_agent_encoder.py:192〕。
- 地图是两级节点：一条车道一个 `map_polygon` 节点 〔NDPNet datasets/waymo_dataset.py:877〕，折线逐段是 `map_point` 节点，车道的点由左边界、右边界、中心线拼成并带侧别 〔NDPNet datasets/waymo_dataset.py:477〕；polygon 之间有带类型的拓扑边（前驱、后继、左右邻）〔NDPNet datasets/waymo_dataset.py:200〕；交通灯按车道按时刻挂在 polygon 上 〔NDPNet datasets/waymo_dataset.py:804〕。
- 结论：QCNet 式的异构图，不是栅格，也不是固定槽位张量。

### Q2 对象上限与选取（已核实，两条推断）

- 没有对象个数上限，也没有“选 K 个”这一步。只要历史 11 步内有一步有效，这个 track 就保留 〔NDPNet datasets/waymo_dataset.py:238〕；节点次序是 WOMD 原始次序，不排序 〔NDPNet datasets/waymo_dataset.py:237〕；ego 的下标取自 `sdc_track_index` 〔NDPNet datasets/waymo_dataset.py:249〕。
- 谁能影响 ego 由交互半径决定（取值来自 README 的训练命令 〔NDPNet README.md:118〕 〔NDPNet README.md:116〕）：
  - 编码器里对象之间：每个历史时刻建一次半径图，25 米 〔NDPNet modules/NDPNet_agent_encoder.py:183〕。推断：编码器 2 层，25 米以外的对象可经中间对象间接影响 ego，最多两跳。
  - 解码器里其他对象到 ego 的模态查询：按当前时刻位置，200 米，源对象须在当前时刻有效 〔NDPNet modules/NDPNet_decoder.py:256〕。
  - 地图到对象 25 米 〔NDPNet modules/NDPNet_agent_encoder.py:173〕，地图到模态查询 200 米 〔NDPNet modules/NDPNet_decoder.py:233〕。
- 代码里唯一与个数有关的上限是半径搜索的 `max_num_neighbors=300` 〔NDPNet modules/NDPNet_decoder.py:255〕 〔NDPNet modules/NDPNet_agent_encoder.py:184〕。推断：对象之间的 300 个名额在剔除无效时刻之前分配 〔NDPNet modules/NDPNet_agent_encoder.py:185〕；超过 300 时留谁由第三方库的搜索顺序决定，未实测。
- 我们的最近 K 规则只能放在数据集的 `get_agent_features` 里，即在保留对象那一步筛成“ego 加最近 K 个”（推断，依据 〔NDPNet datasets/waymo_dataset.py:238〕）；单靠半径排除不了名单外的对象。

### Q3 次序敏感（已核实，结论为推断）

- 所有注意力层都是按边聚合的消息传递，按接收节点分组做 softmax 〔NDPNet layers/attention_layer.py:38〕 〔NDPNet layers/attention_layer.py:101〕；没有按槽位或节点下标的位置编码；解码器唯一的“槽位”是 6 个模态的嵌入，与对象次序无关 〔NDPNet modules/NDPNet_decoder.py:203〕。
- 推断：调换名单次序在数学上不改变 ego 的输出，可能的差别只有散列加和的浮点累加次序，以及某个接收节点邻居超过 300 时的取舍 〔NDPNet modules/NDPNet_decoder.py:250〕。换序时须同步改 ego 下标 〔NDPNet predictors/NDPNet.py:181〕。
- 与 README 不一致的一处：README 说结果没有用 NMS 〔NDPNet README.md:35〕，但测试步骤调用了 `nms`，返回值被丢弃，概率张量却被它原地改写 〔NDPNet predictors/NDPNet.py:465〕 〔NDPNet utils/nms.py:61〕。这只影响提交测试集的文件，不经过训练和验证。

### Q4 删除的语义（已核实，等价性为推断）

- 所有交互边每次前向都由输入位置现建，没有缓存的边，也没有固定槽位 〔NDPNet modules/NDPNet_agent_encoder.py:173〕。“去掉节点并压紧”得到的是一个结构完整的图；场景的对象数本来就各不相同，这就是训练见过的形态。训练里没有对象丢弃或扰动增强 〔NDPNet transforms/target_builder.py:33〕。
- “历史掩码全置假”：向量表示下第 0 步一律无效，第 t 步须 t 与 t−1 都有效才有效 〔NDPNet datasets/waymo_dataset.py:279〕，所以只出现过一步的对象在训练里就是“历史掩码全假”的节点 〔NDPNet datasets/waymo_dataset.py:276〕，这种形态训练见过，频率未统计。推断：它与删除节点的差别只在 300 名额和浮点累加次序 〔NDPNet modules/NDPNet_agent_encoder.py:175〕。
- “位置置零而掩码保持有效”不是训练见过的形态：原生坐标是全局坐标 〔NDPNet datasets/waymo_dataset.py:287〕，置零等于把对象搬到坐标原点 〔NDPNet datasets/waymo_dataset.py:287〕。不应使用。

### Q5 预测目标与输出（已核实）

- ego 可以作单一预测目标。训练时参与回归损失的对象里总有 ego 〔NDPNet predictors/NDPNet.py:191〕；解码器只为预测掩码为真的对象建查询，推理时把预测掩码只留给 ego 即可 〔NDPNet modules/NDPNet_decoder.py:208〕。作者自己的验证指标是 minADE6 一类，只在数据集指定的对象上算，不是 Top-1 〔NDPNet predictors/NDPNet.py:383〕。
- 6 个模态 〔NDPNet predictors/NDPNet.py:545〕，每个模态一个未归一化的分数 〔NDPNet modules/NDPNet_decoder.py:400〕；分类损失是 sigmoid focal loss，评估取 sigmoid，各模态分数互相独立、和不为 1 〔NDPNet losses/focal_loss.py:37〕 〔NDPNet predictors/NDPNet.py:393〕。Top-1 取分数最大的模态仍有定义。
- 原始输出逐步 10 Hz，不下采样 〔NDPNet modules/NDPNet_decoder.py:386〕，坐标在各对象当前时刻的局部系 〔NDPNet transforms/target_builder.py:43〕；按 README 配置是 +0.1 至 +8.0 秒共 80 步 〔NDPNet predictors/NDPNet.py:574〕。只有提交测试集时才降到 2 Hz 〔NDPNet predictors/NDPNet.py:476〕。
- 结构上分近段与远段：近段 30 步，正好是 +0.1 至 +3.0 秒 〔NDPNet README.md:113〕。但近段的精修偏移和模态分数都来自同时读入两段特征的循环单元，所以 Top-1 的选择和前 3 秒轨迹都受远段影响 〔NDPNet modules/NDPNet_decoder.py:375〕。

### Q6 历史与坐标（已核实）

- README 配置为 11 个历史步、80 个未来步 〔NDPNet README.md:109〕。模型的步数能从命令行改，但数据侧多处写死。改成我们的 21/60 步须动的地方：数据模块把变换写死为 `(11, 80)` 〔NDPNet datamodules/waymo_datamodule.py:44〕；数据集默认 11/80 且构造时不传步数 〔NDPNet datasets/waymo_dataset.py:84〕；分类掩码写死取总下标 40、60、90，总步数为 81 时下标 90 越界 〔NDPNet predictors/NDPNet.py:195〕；行人与骑车人进入损失的条件写死为下标 40 〔NDPNet predictors/NDPNet.py:188〕；损失步数默认 80 〔NDPNet predictors/NDPNet.py:573〕；数据集长度与原始文件数按 WOMD 写死 〔NDPNet datasets/waymo_dataset.py:153〕；地图抽点步长按 0.5 米原始点距写死 〔NDPNet datasets/waymo_dataset.py:395〕。
- 坐标：数据集保存全局坐标，不做归一化 〔NDPNet datasets/waymo_dataset.py:287〕；模型只用相对量 〔NDPNet modules/NDPNet_agent_encoder.py:101〕。推断：模型对整体平移与旋转不变。

### Q7 训练配方

- 已核实（代码与 README）：32 轮 〔NDPNet train.py:48〕；每卡批 8、4 卡，总批 32 〔NDPNet README.md:108〕；AdamW，学习率 2e-4，权重衰减 0.1 〔NDPNet predictors/NDPNet.py:532〕 〔NDPNet predictors/NDPNet.py:567〕；按轮余弦退火，无预热 〔NDPNet predictors/NDPNet.py:533〕；dropout 0.1 〔NDPNet layers/attention_layer.py:53〕；README 报的是第 31 轮的结果 〔NDPNet README.md:41〕。参数量只在提交元数据里以字符串写作“10.9M”，代码没有计算 〔NDPNet predictors/NDPNet.py:498〕。
- 未查到：显卡型号、训练耗时、论文里的参数量 〔网页 https://openaccess.thecvf.com/content/CVPR2026/papers/Hu_Perceiving_the_Near_Reasoning_the_Distant_Coherent_Long-Horizon_Trajectory_Prediction_CVPR_2026_paper.pdf〕。
- 随机源（已核实）：种子只有一处 `seed_everything(2023)`，全仓库没有确定性开关 〔NDPNet train.py:28〕；dropout；训练集打乱 〔NDPNet datamodules/waymo_datamodule.py:84〕；样本次序取决于未排序的目录列表，换机器时同一下标可能对应不同场景 〔NDPNet datasets/waymo_dataset.py:124〕；没有数据增强 〔NDPNet transforms/target_builder.py:34〕。
- 不确定性算子（推断）：没有自编 CUDA 算子 〔NDPNet modules/NDPNet_decoder.py:23〕，但依赖的第三方算子有三类风险：图聚合的散列加和 〔NDPNet layers/attention_layer.py:38〕、半径图在 GPU 上的边次序 〔NDPNet modules/NDPNet_decoder.py:24〕、cuDNN 的循环单元 〔NDPNet modules/NDPNet_decoder.py:153〕。打开 PyTorch 的确定性开关后它们是报错还是换成确定实现，读代码定不下来，须在目标卡上实测。
- 一处会影响复现的代码问题（已核实）：README 的命令不开 `--output_head` 〔NDPNet predictors/NDPNet.py:542〕 却开着 `--head_ac`，此时朝向一致性损失比较的是 x 方向的尺度参数而不是朝向，代码注释自己写着这一点 〔NDPNet losses/motion_consistency_loss.py:87〕。是否作者本意，代码里看不出。

### Q8 环境

- 已核实：Python 3.10 〔NDPNet environment.yml:77〕；PyTorch 2.1.0、CUDA 12.1 〔NDPNet environment.yml:78〕；PyG 2.5.2 〔NDPNet environment.yml:75〕；需要 torch-cluster 等扩展的预编译轮子 〔NDPNet environment.yml:137〕；数据集模块一导入就 import TensorFlow，所以训练进程也得装 TensorFlow 与 waymo-open-dataset 〔NDPNet datasets/waymo_dataset.py:24〕 〔NDPNet environment.yml:142〕。`environment.yml` 是从某台 Linux 机器导出的混合环境，CUDA 12.1 的运行库旁边列着 cuda-version 13.0 〔NDPNet environment.yml:22〕。
- 推断：模型代码只用常规 PyTorch 与 PyG 接口，在 PyTorch 2.6 至 2.8 上应能运行；50 系显卡的风险在第三方扩展（torch-cluster、torch-scatter）有没有对应 PyTorch 版本加 CUDA 12.8 的轮子，没有就要从源码编译。PyG 官方轮子是否覆盖这些组合，未查到。
- 原生预处理按现状跑不通（已核实）：处理人行横道、减速带、车道入口时调用了 `interp_arc`，全仓库没有它的定义或导入 〔NDPNet datasets/waymo_dataset.py:509〕。推断：它与 Argoverse 2 工具包里的同名函数对应，是移植时漏了导入。

### Q9 数据接入

- 原生只支持 WOMD 〔NDPNet datasets/__init__.py:17〕；README 报了 Argoverse 2 的结果，但仓库里没有对应的数据代码 〔NDPNet README.md:51〕。原生输入是 WOMD 的 scenario TFRecord，逐条解析后每个场景存成一个 pkl 字典，训练时读 pkl 〔NDPNet datasets/waymo_dataset.py:224〕 〔NDPNet datasets/waymo_dataset.py:234〕；预处理是单进程循环 〔NDPNet datasets/waymo_dataset.py:223〕。
- 转换器须产出：对象的逐步状态、类型、ego 下标、预测目标标记 〔NDPNet datasets/waymo_dataset.py:295〕 〔NDPNet datasets/waymo_dataset.py:306〕；车道中心线、类型、限速、左右边界及其在中心线上的起止下标、前驱后继与左右邻 〔NDPNet datasets/waymo_dataset.py:407〕 〔NDPNet datasets/waymo_dataset.py:821〕；人行横道等多边形；逐时刻交通灯状态 〔NDPNet datasets/waymo_dataset.py:798〕。
- 会删数据的两处（已核实，我复核过）：数据集类发现目录下原始文件数不等于写死的数目时，对整个划分目录执行 `rmtree` 〔NDPNet datasets/waymo_dataset.py:937〕；处理结果的 pkl 数不等于写死的样本数时，先删掉处理目录里全部 pkl 〔NDPNet datasets/waymo_dataset.py:950〕。用部分 WOMD 或我们自己转换的数据按原样调用会删数据。
- 路线甲，把模型代码接到 UniTraj 的数据流水线：写一个适配层把 UniTraj 的样本张量变成异构图。对象节点可直接对应；地图只能把每条 20 点折线当一个 polygon，丢掉左右边界与车道拓扑，输入表示偏离作者。估 6 至 8 个工作日覆盖两个数据集（推断）。此路线下只能写“模型实现不来自 UniTraj”，数据流水线来自 UniTraj。
- 路线乙，把我们的数据与名单规则接到原生流水线：WOMD 原生支持，须补 `interp_arc`、去掉两处删除逻辑、样本数改按实际、文件列表排序、加最近 K 筛选与 ego Top-1 评估，估 2 至 3 个工作日，另加约 48.7 万场景的预处理时间（单进程，须自行并行，耗时未测）；nuPlan 须写从 ScenarioNet 场景到原生 pkl 字典的转换器并改 21/60 步的常量，估 5 至 8 个工作日（推断）。ScenarioNet 的 nuPlan 场景是否带左右边界及其起止下标，未查到。此路线下“这个模型的代码不来自 UniTraj”可以照写。
