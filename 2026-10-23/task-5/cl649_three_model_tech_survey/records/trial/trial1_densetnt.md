## 3 DenseTNT

涉及三份代码，下文分别称：

- **原仓库 AV2 版**：`Tsinghua-MARS-Lab/DenseTNT` 默认分支 argoverse2，提交 `a07c237ea883b320aedf5e505185589ec4f88d76`。
- **原仓库 AV1 版**：同仓库 origin/main 分支，只用 `git show` 读，没有检出。
- **M2I 版**：`Tsinghua-MARS-Lab/M2I` 提交 `a0ac39245216c678cfd39dcbca6f121cc3d59da9`，是公开的 WOMD 版 DenseTNT。

本节由子代理通读三份代码后给出，149 条代码出处全部由脚本解析出行号。我自己事先读过 M2I 的数据集、向量网络、Cython 预处理和注意力层四个文件，下面关于栅格通道、对象不设上限、注意力掩码三处与我自己读到的一致。子代理纠正了我初读的两处错误，见本节末尾。

### Q1 输入表示（已核实）

- 对象是离散的条目：每个对象一条折线，折线是一组向量。M2I 版每个对象固定 10 个向量，由 11 帧历史里相邻两帧组成，带两帧的位置、尺寸、朝向、速度，以及时刻独热和类型 〔M2I src/utils_cython.pyx:510〕。地图同样是折线 〔M2I src/utils_cython.pyx:221〕。
- **原仓库没有 WOMD 的向量版训练代码，两个分支都没有** 〔DT原仓库 src/utils.py:179〕 〔DT原仓库 src/run.py:328〕：只有一个没被使用的 `--waymo` 参数，主函数在没有 Argoverse 参数时直接断言失败。DenseTNT 论文里的 WOMD 结果来自另一个变体，论文说细节在技术报告里 〔网页 https://ar5iv.labs.arxiv.org/html/2108.09640〕。
- **M2I 版的向量与栅格之别：**
  - 栅格是 `other_params` 里的一个可选项。仓库自带的 `configs/densetnt.yaml` 里没有它 〔M2I configs/densetnt.yaml:13〕，而 README 给的边际预测器训练命令带着它 〔M2I README.md:206〕。也就是说，M2I 发表的边际模型是“向量加栅格”，纯向量版在这份代码里可以训练但不是作者发表的那个。
  - 开栅格时，在向量折线之外再生成一张 224×224×60 的图，两者同时进模型，栅格不替代向量 〔M2I src/dataset_waymo.py:578〕。
  - 通道：预测目标的 11 帧历史写在通道 0 至 10 〔M2I src/utils_cython.pyx:474〕；**其余所有对象共用通道 20 至 30，没有按对象区分的通道**，同一像素上多个对象取并 〔M2I src/utils_cython.pyx:476〕；地图类型写在通道 40 起 〔M2I src/utils_cython.pyx:234〕。
  - 范围：每像素 1 米，目标在像素 (112, 56)，即横向各 112 米、后方 56 米、前方 168 米 〔M2I src/utils_cython.pyx:387〕。
  - 栅格经 VGG16 骨干加上采样解码器 〔M2I modeling/vectornet.py:120〕；解码器里的 BatchNorm 动量设为 1 〔M2I modeling/vectornet.py:20〕。
  - 候选终点：纯向量版是 1 米网格上、以前方 30 米为圆心半径 80 米的圆内的点 〔M2I src/utils_cython.pyx:192〕；栅格版因每个候选点要拼接所在像素的特征，固定为整张 224×224 网格 〔M2I modeling/decoder.py:591〕。
- 论文与代码不一致的一处：M2I 论文说用预训练的 VGG16 〔网页 https://ar5iv.labs.arxiv.org/html/2202.11884〕，代码里写的是不加载预训练 〔M2I modeling/vectornet.py:120〕。以代码为准。

### Q2 对象上限与选取（已核实）

- 三份代码都没有“选最近 K 个”这一步，也没有距离或类型过滤。
- M2I 版：唯一的上界是 WOMD 数据格式每个场景 128 个对象槽 〔M2I src/waymo_tutorial.py:26〕；过去 10 帧与当前帧里至少一帧有效的对象全部保留，之后压紧 〔M2I src/waymo_tutorial.py:187〕 〔M2I src/dataset_waymo.py:105〕；剩下的每个对象各生成一条折线 〔M2I src/utils_cython.pyx:448〕。次序是数据里的原始次序，只有被选中的预测目标与原来排第一的对象对调位置 〔M2I src/dataset_waymo.py:520〕。
- M2I 版对部分无效帧的处理：在归一化之后置零，等于落在目标当前位置上；向量里没有有效位 〔M2I src/utils_cython.pyx:454〕。
- M2I 版的地图：只留离目标前方 30 米那一点不到 80 米的路点 〔M2I src/utils_cython.pyx:121〕；代码断言车道编号小于 1000 〔M2I src/utils_cython.pyx:160〕。
- 原仓库 AV2 版：预测目标在前，其余对象按场景文件次序全部保留 〔DT原仓库 src/dataset_argoverse.py:417〕；地图取整个场景 〔DT原仓库 src/dataset_argoverse.py:507〕。AV1 版：全部对象保留 〔DT原仓库@origin/main src/dataset_argoverse.py:227〕，车道按 50 米范围查询 〔DT原仓库@origin/main src/dataset_argoverse.py:57〕。
- 结论（推断，依据以上各条）：原生的“K”就是全部有效对象。我们的名单规则只能加在数据转换那一步。

### Q3 次序敏感

- 已核实：M2I 版与原仓库 AV2 版的对象向量里没有名单序号 〔M2I src/utils_cython.pyx:510〕 〔DT原仓库 src/dataset_argoverse.py:475〕；全局图是不带位置编码的自注意力，子图是最大池化。推断：调换非目标对象的折线次序只改变浮点求和的先后。
- 已核实的例外：原仓库 AV1 版把折线在列表里的序号写进了对象向量和车道向量 〔DT原仓库@origin/main src/dataset_argoverse.py:266〕 〔DT原仓库@origin/main src/dataset_argoverse.py:161〕，在 AV1 版里换序会改变输入特征。
- 已核实：0 号位置有特殊角色。终点打分用 0 号的隐状态作目标特征 〔M2I modeling/vectornet.py:245〕；车道融合只把 0 号对象融进车道 〔DT原仓库 modeling/vectornet.py:134〕。预测目标必须放在 0 号。
- **批内补齐会泄漏到结果里（三份代码是同一行）。** 已核实：注意力掩码写成对同一维切两次片 〔DT原仓库 modeling/vectornet.py:167〕 〔DT原仓库@origin/main modeling/vectornet.py:167〕 〔M2I modeling/vectornet.py:286〕，结果只屏蔽了补齐的“行”，没有屏蔽补齐的“列”，真实折线仍会注意到批内补零的位置；键投影没有偏置 〔DT原仓库 modeling/lib.py:87〕 〔M2I modeling/lib.py:87〕，补零位置的输入恰为 0 〔DT原仓库 src/utils.py:808〕，所以这些位置得分恰为 0、取到的是 value 的偏置。子图末尾的最大池化也包含补齐行 〔DT原仓库 modeling/vectornet.py:52〕 〔M2I modeling/lib.py:241〕，M2I 版是 16 个样本合在一起编码 〔M2I modeling/vectornet.py:231〕。
  - 推断：一个样本的输出随“同批里最长样本的折线数减本样本折线数”变化，即依赖同批的其他样本。这与名单次序无关，但直接影响删除与替换：删一个对象会改变本样本的折线数。没有实测量级。

### Q4 删除的语义（推断，依据已核实的 Q2）

- 去掉折线并压紧：训练里凡是历史全无效的对象就是这样被剔除的 〔M2I src/dataset_waymo.py:105〕，所以这是训练见过的形态 〔M2I src/dataset_waymo.py:108〕。
- 置零：被置零的对象仍然产生 10 个向量，带时刻与类型特征，坐标落在目标原点上 〔M2I src/utils_cython.pyx:454〕。这与部分无效帧在训练里的形态相同，但它不是“对象不存在”，不能当删除用。
- 置掩码：模型没有对象级的掩码输入，唯一的掩码就是 Q3 里那个只屏蔽行的补齐掩码 〔M2I modeling/vectornet.py:286〕。这个做法在 DenseTNT 上没有定义。
- 栅格版另有一层：删除还要擦掉该对象在通道 20 至 30 的像素；同一帧同一像素上若还有别的对象，该像素不变 〔M2I src/utils_cython.pyx:476〕。删除与替换在栅格上不能干净地分到单个对象头上。

### Q5 预测目标与输出

- ego 不是现成的目标，但改动小。已核实：M2I 版训练时每个场景从数据集指定的待预测对象里随机抽一个 〔M2I src/dataset_waymo.py:513〕 〔M2I src/dataset_waymo.py:144〕，要求当前帧与末帧都有效 〔M2I src/dataset_waymo.py:542〕 〔M2I src/dataset_waymo.py:247〕 且类型符合；数据里的“是否自车”字段被解析了但没有任何地方使用 〔M2I src/waymo_tutorial.py:29〕。推断：把 ego 设成唯一的待预测对象即可。原仓库 AV2 版的目标固定为数据集的 focal 对象 〔DT原仓库 src/dataset_argoverse.py:411〕，AV1 版固定为 AGENT 〔DT原仓库@origin/main src/dataset_argoverse.py:375〕。
- 输出（已核实，M2I 版）：对稠密候选终点打分 〔M2I modeling/decoder.py:603〕，评估时用 NMS 选 6 个终点 〔M2I src/utils.py:989〕 〔M2I modeling/decoder.py:231〕，每个终点解码出一条完整轨迹 〔M2I modeling/decoder.py:99〕。6 个分数直接沿用对全部候选点的对数概率，没有在 6 个之间归一，不是和为 1 的概率；第 1 条是分数最高的终点，可作 Top-1 〔M2I src/utils.py:1003〕。
- 时域与频率（已核实）：轨迹解码器一次输出 `--future_frame_num` 帧的 10 Hz 轨迹 〔M2I modeling/decoder.py:99〕，取第 1 条的前 30 帧即可算 +0.1 至 +3.0 秒的 Top-1 ADE。另有 `eval_time` 选项把终点时刻提前 〔M2I src/dataset_waymo.py:235〕 〔M2I src/dataset_waymo.py:712〕。
- 原仓库 AV2 版的两条评估路径都不适合取 Top-1（已核实）：优化法给的“概率”是 1 减期望代价，且受 CPU 时间预算限制 〔DT原仓库 src/utils_cython.pyx:271〕 〔DT原仓库 src/utils_cython.pyx:220〕；集合预测器路径的概率全为 0 〔DT原仓库 modeling/decoder.py:264〕。
- 训练细节（已核实，M2I 版）：回归损失对全部未来帧求和，不按有效位加权，无效帧的标签被乘成 0 〔M2I modeling/decoder.py:167〕 〔M2I src/dataset_waymo.py:566〕。

### Q6 历史与坐标（已核实）

- 归一化：以预测目标当前帧位置为原点，朝向转到 +y 〔M2I src/dataset_waymo.py:552〕 〔DT原仓库 src/dataset_argoverse.py:436〕。
- 历史帧数不可配，全是写死的。M2I 版：历史 11 帧写死在三处 〔M2I src/dataset_waymo.py:236〕 〔M2I src/utils_cython.pyx:412〕，另有 `+ 80` 〔M2I src/utils_cython.pyx:656〕、`91` 〔M2I src/dataset_waymo.py:608〕、对 80 的特判 〔M2I src/dataset_waymo.py:246〕，数据解析固定为过去 10、当前 1、未来 80 〔M2I src/waymo_tutorial.py:58〕。推断：对象向量里时刻独热只留了 10 个位置，改成 21 帧历史会与类型字段的位置重叠，须重排特征；栅格的通道分配也按 11 帧设计。
- 原仓库 AV2 版写死 110 帧、当前帧为第 50 帧、评估输出 60 帧 〔DT原仓库 src/dataset_argoverse.py:429〕 〔DT原仓库 src/dataset_argoverse.py:433〕 〔DT原仓库 src/do_eval.py:114〕；AV1 版写死 50 帧、未来 30 帧 〔DT原仓库@origin/main src/dataset_argoverse.py:400〕 〔DT原仓库@origin/main src/dataset_argoverse.py:307〕。

### Q7 训练配方

- 原仓库（已核实，代码）：16 轮 〔DT原仓库 src/utils.py:72〕，学习率 1e-3 〔DT原仓库 src/utils.py:65〕，每 5 轮乘 0.3 〔DT原仓库 src/run.py:254〕，总批大小强制为 64 〔DT原仓库 src/run.py:65〕，Adam 〔DT原仓库 src/run.py:236〕；没有权重衰减也没有 dropout。论文的说法与此一致 〔网页 https://ar5iv.labs.arxiv.org/html/2108.09640〕。耗时只有 AV1 版 README 给过：8 张 2080Ti，每轮 20 分钟，共 5 小时 〔DT原仓库@origin/main README.md:97〕。可选的第二阶段（集合预测器）载入并冻结第一阶段模型 〔DT原仓库 modeling/decoder.py:85〕 〔DT原仓库 README.md:107〕。
- M2I 版（已核实，代码）：30 轮 〔M2I src/utils.py:76〕，Adam，学习率 1e-3 〔M2I src/run.py:52〕，README 用批 64 〔M2I src/utils.py:53〕。**名为 `--weight_decay` 的参数实际是学习率衰减系数**，默认 0.3，每 5 轮学习率乘以它，没有真正的权重衰减 〔M2I src/utils.py:72〕 〔M2I src/run.py:416〕。M2I 论文：8 张 RTX 3080，30 轮，批 64 〔网页 https://ar5iv.labs.arxiv.org/html/2202.11884〕 〔网页 https://ar5iv.labs.arxiv.org/html/2202.11884〕。
- 论文与代码不一致的一处：M2I 论文写学习率“每 5 轮衰减 30%”〔网页 https://ar5iv.labs.arxiv.org/html/2202.11884〕，代码是乘以 0.3。以代码为准。
- 未查到：两篇论文都没有给参数量；DenseTNT 论文没有给显卡与时长 〔网页 https://ar5iv.labs.arxiv.org/html/2108.09640〕；M2I 没有给训练时长 〔网页 https://ar5iv.labs.arxiv.org/html/2202.11884〕。
- 随机源与确定性：
  - 已核实：种子（默认 42）只在主进程里设 〔DT原仓库 src/utils.py:368〕 〔M2I src/utils.py:454〕；默认用 8 卡分布式 〔DT原仓库 src/utils.py:104〕，训练在另起的子进程里跑。推断：子进程不再设种子 〔DT原仓库 src/run.py:300〕 〔M2I src/run.py:471〕。
  - 已核实（M2I 版）：文件次序按轮号设种子后洗牌，可复现 〔M2I src/dataset_waymo.py:883〕；但样本块用 Python 的 `random.shuffle` 洗牌 〔M2I src/dataset_waymo.py:893〕，预测目标用 `random.choice` 抽 〔M2I src/dataset_waymo.py:513〕。推断：这两处在子进程里没有种子，两次启动的数据次序和目标选择不同。
  - 已核实（原仓库）：预处理多进程并行，样本表按结果到达的先后拼接 〔DT原仓库 src/dataset_argoverse.py:765〕 〔DT原仓库 src/dataset_argoverse.py:756〕，两次独立预处理的次序可以不同；复用缓存文件可固定次序 〔DT原仓库 src/dataset_argoverse.py:702〕。
  - 已核实：两边都没有自编 CUDA 算子。推断：栅格版的双线性上采样反向与 cuDNN 卷积是不确定性来源 〔M2I modeling/vectornet.py:28〕；纯向量版只用线性层、归一化、矩阵乘和最大值，打开 PyTorch 的确定性开关后有可能做到逐位相同，未实测。
  - 已核实（M2I 版）：不用 PyTorch 的 DataLoader，每张卡在自己的进程里同步读 TFRecord 〔M2I src/dataset_waymo.py:853〕；数据集长度是由 500000 推出的常数 〔M2I src/run.py:335〕。M2I 版不加调试参数时不支持单卡 〔M2I src/run.py:484〕。
- 结论（推断）：按现有代码，两次相同启动的检查点不会逐位相同；原因在种子与样本次序，属于可改的工程问题，纯向量版没有算子层面的障碍。

### Q8 环境

- M2I 版（已核实）：Python 3.6.13 〔M2I conda.cuda111.yaml:30〕，PyTorch 1.8.1 〔M2I conda.cuda111.yaml:32〕，CUDA 11.1 〔M2I conda.cuda111.yaml:12〕，TensorFlow 2.4.0 〔M2I conda.cuda111.yaml:89〕，waymo-open-dataset 的 TF 2.4 版 〔M2I conda.cuda111.yaml:94〕。训练的导入链在模块顶层就导入 Waymo 的指标自定义算子 〔M2I src/waymo_tutorial.py:5〕 〔M2I src/dataset_waymo.py:16〕，只训练也得装它。
- 原仓库（已核实）：只写 Python 不低于 3.8、PyTorch 不低于 1.6，不钉版本 〔DT原仓库 README.md:17〕 〔DT原仓库 requirements.txt:1〕。
- 两边都只有一个 CPU 上的 Cython 扩展，没有 CUDA 扩展；构建脚本用 distutils 〔DT原仓库 src/setup.py:1〕。推断：50 系显卡只需要对应 CUDA 12.8 的 PyTorch，没有编译算子的问题。
- 推断的障碍：M2I 的编译检查写死了 Python 3.6 的文件名 〔M2I src/run.py:24〕，换版本后每次启动都会重新编译；TensorFlow 2.4 与对应的 waymo-open-dataset 不支持 Python 3.10（依据版本发布范围，未实测）。NumPy 2 的旧别名只出现一处且在没被调用的函数里 〔M2I src/dataset_waymo.py:1020〕。
- 其他已核实的工程细节：输出目录已存在时原仓库会等待键盘输入 〔DT原仓库 src/utils.py:279〕；两边都用 shell 的 rm、cp 拷贝源码，只能在类 Unix 系统上跑 〔DT原仓库 src/utils.py:313〕。

### Q9 数据接入

- 原生支持（已核实）：原仓库 AV2 版是 Argoverse 2，AV1 版是 Argoverse 1，M2I 版是 WOMD 的 tf.Example 〔DT原仓库 src/dataset_argoverse.py:372〕 〔M2I src/dataset_waymo.py:758〕。都没有 nuPlan。
- 模型需要的标签（已核实）：离真值终点最近的候选点下标 〔M2I src/dataset_waymo.py:678〕；M2I 的 densetnt 配置的候选点是网格，不依赖车道 〔M2I src/dataset_waymo.py:724〕 〔DT原仓库 src/dataset_argoverse.py:579〕。
- 路线甲，把模型代码接到 UniTraj 的数据流水线：写适配层把 UniTraj 的对象张量转成每对象一条折线（目标放 0 号）、地图折线转成车道向量、在目标坐标系里生成网格候选点并算标签，搬入 M2I 的模型文件。估 5 至 8 个工作日（推断）。模型代码来自 M2I 仓库，“模型实现不来自 UniTraj”成立，但须写明数据流水线来自 UniTraj。
- 路线乙，把我们的数据与名单规则接到 M2I 的原生流水线：推断可以绕开 TFRecord 与 TensorFlow，因为预处理只通过“取字段再转数组”读数据 〔M2I src/utils_cython.pyx:93〕，由我们的转换器直接给出同名字段即可；对象按我们的名单排、ego 在前并作唯一目标；车道编号须重编到 1000 以内 〔M2I src/utils_cython.pyx:160〕；改 21/60 步要动 Q6 列出的全部常数与特征布局；另需去掉 TensorFlow 与 Waymo 算子的导入、给子进程设种子、改编译检查、移植到 Python 3.10。估 8 至 12 个工作日（推断）。“这个模型的代码不来自 UniTraj”可以照写。

### 我初读时的线索，子代理复核后的结果

| 我的线索 | 复核结果 |
|---|---|
| 栅格是可选项；图像附加在向量之外；其余对象共用一组通道 | 一致 |
| 历史无效的对象会产生全零折线 | **错。**历史全无效的对象已被剔除，不产生折线；只有个别无效帧被置零 〔M2I src/dataset_waymo.py:105〕 〔M2I src/utils_cython.pyx:454〕 |
| 预测目标换到 0 号，其余保持原始次序 | **不完整。**是与原来排 0 号的对象对调，那个对象移到目标原来的位置 〔M2I src/dataset_waymo.py:520〕 |
| 注意力掩码只屏蔽行 | 一致，并补全了后果（键投影无偏置） |
| C 语言的 `rand()` 从不设种子 | 一致 〔DT原仓库 src/utils_cython.pyx:124〕；但在 M2I 的 densetnt 分支里它抽的点随后被网格候选点覆盖，不影响输出（推断）〔M2I src/utils_cython.pyx:154〕 |
