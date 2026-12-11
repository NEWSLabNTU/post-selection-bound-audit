## 6 补充 01 第 10 项：Beyond Accuracy 仓库里的 DeMo 与 ForecastMAE

读的是 `beyond-accuracy/beyond-accuracy` 提交 `6432c5996e7700051f8b2b62020d8bfa0a38d363`，对照我们的 UniTraj 提交 `dea7c744…`。本节由子代理通读后给出，135 条代码出处由脚本解析出行号，9 条论文引文由脚本核对。文件级差别另由我自己的脚本逐文件比对（`records\diff_ba_vs_unitraj_run1.tsv`），与子代理读到的一致。

### 6.1 仓库里是否确有这两个模型；训练入口（已核实，一条推断）

- 模型代码都在：DeMo 在 `unitraj/models/demo/` 〔BA仓库 models/__init__.py:14〕；ForecastMAE 在 `unitraj/models/fmae/`，分两个注册名，`MAE` 是预训练，`forecast` 是微调 〔BA仓库 models/__init__.py:13〕。
- 数据集类：DeMo 没有自己的数据集类，三个注册名都用同一个 `FMAEDataset` 〔BA仓库 datasets/__init__.py:12〕，它在公共整理步骤之后按模型名挂上转换好的输入 〔BA仓库 datasets/fmae_dataset.py:264〕。
- 配置都在 〔BA仓库 method/DeMo.yaml:9〕。
- 入口命令（README）：先建缓存 〔BA仓库 README.md:53〕；训练 DeMo 是 `python train.py method=DeMo dataset=<数据集>` 〔BA仓库 README.md:79〕；ForecastMAE 微调须在配置里把预训练权重指向 MAE 的检查点 〔BA仓库 README.md:80〕。推断：MAE 预训练的命令 README 没写，按注册表应为 `python train.py method=MAE dataset=<数据集>` 〔BA仓库 README.md:77〕。
- 训练入口的三个行为（已核实）：没给检查点路径时，会从日志目录下最新的检查点自动续训 〔BA仓库 unitraj/train.py:142〕；固定用 DDP、不设确定性开关 〔BA仓库 unitraj/train.py:136〕；按验证集指标留最优检查点 〔BA仓库 unitraj/train.py:112〕。

### 6.2 与我们所用提交的差别；能否原样放进我们的流水线

文件级比对（我的脚本，已核实）：两边都有的文件里 60 个逐字节相同、19 个不同；只在它那边的 41 个，只在我们这边的 48 个。

- **ForecastMAE 的网络代码在我们所用的 UniTraj 提交里本来就有，而且与它的仓库逐字节相同** 〔UT fmae/model_forecast.py:139〕；不同的只是两个训练器文件 〔UT fmae/trainer_forecast.py:130〕。它的仓库没有 DeMo 之外的新模型；我们这边多 EMP、SMART 〔UT models/__init__.py:16〕 〔UT method/forecast.yaml:22〕。
- 公共文件里实质改动的（已核实）：
  - `base_dataset.py`：只训 ego 时缓存目录加后缀 〔BA仓库 datasets/base_dataset.py:48〕；新增“全部车道插值”开关 〔BA仓库 datasets/base_dataset.py:243〕；把离群过滤整段注释掉 〔BA仓库 datasets/base_dataset.py:447〕；新增对象编号输出 〔BA仓库 datasets/base_dataset.py:402〕。两边都按模型名决定短车道是否插值 〔UT datasets/base_dataset.py:237〕。
  - `fmae_dataset.py`：我们的是空子类，它加了两个格式转换函数 〔UT datasets/fmae_dataset.py:6〕。
  - `config.yaml`：它加了数据集配置组 〔BA仓库 configs/config.yaml:7〕；`forecast.yaml` 改为批 128、32 槽 〔UT method/forecast.yaml:25〕。
  - `base_model.py` 只加了日志 〔BA仓库 base_model/base_model.py:260〕；`common_utils.py` 只加一行 〔BA仓库 datasets/common_utils.py:393〕；`types.py` 等相同 〔BA仓库 datasets/types.py:1〕。
- 两个模型读的输入键，我们的 `base_dataset` 全部产出 〔BA仓库 datasets/fmae_dataset.py:14〕。
- 结论（推断）：ForecastMAE 基本可以原样跑，只缺 32 槽的配置。DeMo 要搬三处：`models/demo` 整个目录、它的 `fmae_dataset.py`、两处注册加 `DeMo.yaml` 〔BA仓库 demo/trainer.py:93〕。我们现有 Wayformer 的缓存地图参数不同，不能共用 〔UT method/wayformer.yaml:36〕。
- 一处我没能核实的：我们这个提交的 `base_dataset` 会无条件读 `remove_outliers` 这个配置键，而上游配置里没有定义它 〔UT configs/config.yaml:21〕。我们的服务器副本已经在这份代码上训过 AutoBot，这个键在我们那边怎么处理的，我没有读（不连服务器）。

### 6.3 两个模型的 Q1 至 Q8

**Q1 输入表示（已核实）。** 两个模型的对象都是离散的槽，每槽是 21 步历史的逐步位移、速度差分与有效标志 〔BA仓库 demo/model.py:125〕 〔BA仓库 fmae/model_forecast.py:91〕。地图是 256 条、每条 20 点的折线槽；六种线型一律当车道处理，类型信息被抹成零，模型分不出车道、路沿、人行横道 〔BA仓库 datasets/fmae_dataset.py:222〕 〔BA仓库 fmae/model_forecast.py:125〕。推断：朝向是用反正弦从正弦值取回的，被折叠到正负 90 度之内，对向行驶的对象朝向会错 〔BA仓库 datasets/fmae_dataset.py:187〕 〔BA仓库 datasets/fmae_dataset.py:112〕。

**Q2 对象上限与选取（已核实）。** 上限 32 槽，含预测目标 〔BA仓库 method/DeMo.yaml:30〕 〔BA仓库 method/forecast.yaml:25〕。选取在 `base_dataset` 里完成，规则与本报告第 2 节 MTR 的 Q2 相同：按历史最后一帧的距离升序取，目标在 0 号槽 〔BA仓库 datasets/base_dataset.py:636〕 〔BA仓库 datasets/base_dataset.py:659〕。转换时另有一层：150 米（写死）以外或历史最后一帧无效的对象被标成无效 〔BA仓库 datasets/fmae_dataset.py:169〕 〔BA仓库 datasets/fmae_dataset.py:94〕。

**Q3 次序敏感（已核实，结论为推断）。** DeMo 的状态空间层（Mamba）只沿时间轴跑：每个对象自己的 21 步历史 〔BA仓库 demo/model.py:137〕、未来时刻的查询 〔BA仓库 layers/time_decoder.py:221〕；没有任何一层把对象序列或车道序列当成有序序列处理。对象与车道 token 走带填充掩码的 Transformer 块 〔BA仓库 demo/model.py:191〕，没有槽位编码 〔BA仓库 demo/model.py:174〕。ForecastMAE 同样是带掩码的 Transformer 块、没有槽位编码、目标取 0 号槽 〔BA仓库 fmae/model_forecast.py:136〕。推断：换序对 ego 的输出在数学上不变 〔BA仓库 demo/model.py:201〕 〔BA仓库 fmae/model_forecast.py:142〕，未实测。

**Q4 删除的语义（已核实，等价性为推断）。** 按 Beyond Accuracy 的做法（属性置零、掩码全置假）删除后，该槽历史最后一帧无效，成为无效 token：不进历史编码器，在所有注意力里只作被屏蔽的键 〔BA仓库 demo/model.py:156〕 〔BA仓库 demo/model.py:183〕 〔BA仓库 fmae/model_forecast.py:106〕。训练里见过无效槽，但都在名单尾部；推断：模型不依赖槽位，名单中间的无效槽与之等价 〔BA仓库 datasets/base_dataset.py:635〕。只置零不改掩码不是训练见过的形态。

**Q5 预测目标与输出（已核实）。** 配置只训 ego 时，自车是唯一的预测目标，位于 0 号槽 〔BA仓库 datasets/base_dataset.py:322〕。两个模型都输出 6 个模态 〔BA仓库 layers/time_decoder.py:126〕 〔BA仓库 layers/multimodal_decoder.py:31〕，模态分数是未归一化的，训练器里做 softmax 后对外给出，和为 1 〔BA仓库 demo/trainer.py:112〕 〔BA仓库 fmae/trainer_forecast.py:106〕；60 步、10 Hz 〔BA仓库 demo/model.py:206〕，坐标在预测目标系 〔BA仓库 datasets/fmae_dataset.py:225〕。推断：取概率最大的模态的前 30 步即 +0.1 至 +3.0 秒的 Top-1 〔BA仓库 demo/trainer.py:117〕。两个模型的训练损失都用到周围对象的未来轨迹 〔BA仓库 demo/trainer.py:178〕 〔BA仓库 fmae/trainer_forecast.py:125〕。

**Q6 历史与坐标（已核实）。** 历史长度取全局配置；DeMo 把未来 60 步写死 〔BA仓库 demo/model.py:205〕 〔BA仓库 demo/model.py:92〕，ForecastMAE 的步数取全局配置 〔BA仓库 fmae/trainer_forecast.py:41〕。归一化以预测目标当前位置与朝向为原点 〔BA仓库 datasets/base_dataset.py:716〕。我们的 21 步历史、60 步未来与之直接对上。

**Q7 训练配方。** 已核实：DeMo 60 轮、学习率 3e-3、批 128 〔BA仓库 method/DeMo.yaml:21〕，与论文表 2 一致 〔论文 Table 2〕；ForecastMAE 微调 100 轮、学习率 1e-3、批 128 〔BA仓库 method/forecast.yaml:14〕，与论文一致 〔论文 Table 2〕；都是 AdamW 加按轮余弦退火 〔BA仓库 demo/trainer.py:260〕 〔BA仓库 fmae/trainer_forecast.py:258〕。论文写单张 A6000，没有给训练耗时 〔论文 A.1〕；参数量未查到 〔BA仓库 demo/trainer.py:84〕。随机源：DeMo 的三种丢弃率都是 0.2 〔BA仓库 layers/transformer_blocks.py:46〕，没有数据增强 〔BA仓库 datasets/base_dataset.py:91〕；ForecastMAE 有预训练的随机掩码与路径丢弃 〔BA仓库 fmae/model_mae.py:130〕。不确定性算子（推断）：DeMo 依赖编译的状态空间扫描算子与因果卷积，不受 PyTorch 的确定性开关约束 〔BA仓库 mamba/vim_mamba.py:13〕；ForecastMAE 用到的线性插值在 GPU 上的反向是不确定性算子 〔BA仓库 layers/agent_embedding.py:81〕，邻域注意力库的反向是否逐位确定未查到 〔BA仓库 layers/agent_embedding.py:4〕。

**Q8 环境。** 已核实：README 的测试环境是 Python 3.10、PyTorch 2.1.1、CUDA 11.8 〔BA仓库 README.md:32〕；DeMo 要按本机 CUDA 编译 mamba-ssm 与 causal-conv1d，版本锁死 〔BA仓库 README.md:41〕，并且建模时必须能导入其中一个依赖 triton 的归一化层 〔BA仓库 demo/model.py:57〕；ForecastMAE 锁死邻域注意力库 natten 的一个旧版本 〔BA仓库 requirements.txt:13〕。推断：DeMo 的代码给 Mamba 传了一个双向参数，公开发行的同版本号包里没有这个参数，须用带双向实现的分支 〔BA仓库 mamba/vim_mamba.py:114〕；在 PyTorch 2.6 至 2.8、CUDA 12.8、50 系显卡上，这些依赖都要从源码编译 〔BA仓库 requirements.txt:15〕；natten 旧版没有对应的预编译包 〔BA仓库 requirements.txt:13〕，换新版则网络结构会变 〔BA仓库 layers/agent_embedding.py:169〕。作者实际装的是哪个 Mamba 分支，未查到。

### 6.4 ForecastMAE 的预训练；DeMo 的特殊依赖

- 预训练是独立的一次训练，微调时按配置加载它的权重 〔BA仓库 fmae/model_forecast.py:83〕；配置默认不加载，不设也不报错，只是从随机初始化训练 〔BA仓库 method/forecast.yaml:22〕。
- 预训练用同一个训练集，**并且用到所有对象的未来轨迹**：未来轨迹的一部分作为编码器输入，被掩掉的部分作为重建目标 〔BA仓库 fmae/model_mae.py:204〕。预训练的验证步把验证集的未来轨迹也当输入，并按它挑检查点 〔BA仓库 fmae/trainer_mae.py:101〕。
- 轮数：预训练按配置是 60 轮、批 32 〔BA仓库 method/MAE.yaml:14〕；微调 100 轮。论文写明 ForecastMAE 用了预训练 〔论文 A.1〕，但没有给预训练的轮数与检查点来源（未查到）〔论文 A.1〕。
- 预训练配置是 15 槽，与 32 槽的共享缓存形状冲突，须改成 32（推断）〔BA仓库 base_model/base_model.py:344〕。
- 预训练里的一处移植缺陷（已核实）：转换函数里“实际对象数”恒等于槽数 〔BA仓库 base_model/base_model.py:436〕，补零槽因此作为可见的历史 token 进入预训练编码器 〔BA仓库 fmae/model_mae.py:137〕。
- 我们所用的 UniTraj 提交随仓库带着一个 MAE 预训练权重文件 〔UT method/forecast.yaml:22〕。负责人已裁定不用公开权重；它的训练条件我也没有查（没有读权重文件）〔UT fmae/model_mae.py:89〕。
- DeMo 的特殊依赖见上面 Q8。

### 6.5 工作量（推断，工作日，不含训练卡时）

| 项 | DeMo | ForecastMAE |
|---|---|---|
| 环境（50 系显卡上编译状态空间算子、因果卷积、triton；或 natten） | 2 至 4，最大的风险 | 1 至 2 |
| 文件移植与注册 | 0.5 | 0.5（模型已在我们的提交里） |
| 名单规则与三种动作的对接、移植缺陷的处置 | 1 | 0.5 |
| 预训练阶段 | 无 | 0.5 至 1 |
| 确定性排查与两次启动比对 | 2 至 4，结果不确定 | 1.5 至 3 |
| nuPlan 与 WOMD 的缓存 | 1 至 1.5 | 1 |
| 冒烟 | 1 | 1 |
| 合计 | 约 7.5 至 12 | 约 6 至 9 |

两个一起做约 11 至 17 个工作日。
