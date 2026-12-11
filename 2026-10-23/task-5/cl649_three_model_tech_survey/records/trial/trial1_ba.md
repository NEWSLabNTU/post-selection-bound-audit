## 5 Beyond Accuracy（Park 等，NeurIPS 2026）的四个事实

来源三类，分开标注：论文原文（负责人放入 refs 的 PDF，摘要见补充 01 的 [C03]；我用的是同目录下它的文本抽取件 `refs\ba_pdftotext_layout.txt`，sha256 `a95c6ab2e5cf773a4a692817e29ad898bf5813ec6ba2202e3296e29891edecab`）；代码仓库 `beyond-accuracy/beyond-accuracy` 提交 `6432c5996e7700051f8b2b62020d8bfa0a38d363`；项目主页与数据卡。派发写的是“PDF 若已放入则以 PDF 为准”：我开工时 refs 是空的，PDF 随补充 01 到达，此后以论文为准，论文与代码不一致处两边都列。

本节由子代理读论文文本与仓库后给出：63 条代码出处由脚本解析出行号，28 条论文引文由脚本在文本抽取件里逐条找到（`records\quotes_ba_run1.tsv`）。

**补充 01 里审查方读到的四个事实，与我这边读到的一致，没有不符之处：**五个模型及“在 UniTraj 内从头训练”〔BA仓库 README.md:25〕；公共接口对象上限 32 〔论文 Appendix A.1〕；五个模型的轮数（见下表）；两个数据集各三颗种子 〔论文 Appendix D.1〕 〔论文 Appendix D.2〕；删除为置零加关掉有效标志 〔BA仓库 analysis/loo_analyzer.py:146〕。

### 5.1 五个模型、代码框架、对象槽数

- 五个模型是 DeMo、ForecastMAE、Wayformer、AutoBot、MTR，全部在同一个由 UniTraj 派生的仓库里实现 〔BA仓库 README.md:25〕 〔BA仓库 README.md:136〕。AutoBot、Wayformer、MTR 用 UniTraj 自带的实现；DeMo 与 ForecastMAE 是移植进来的 〔论文 Appendix A.1〕 〔BA仓库 models/__init__.py:12〕。
- 对象槽数：论文写公共接口为 `max_num_agents = 32` 〔论文 Appendix A.1〕；五个方法配置都是 32 〔BA仓库 method/DeMo.yaml:30〕 〔BA仓库 method/forecast.yaml:25〕 〔BA仓库 method/wayformer.yaml:37〕 〔BA仓库 method/autobot.yaml:26〕 〔BA仓库 method/MTR.yaml:62〕，审计脚本也强制设为 32 〔BA仓库 experiments/loo_analysis.py:60〕。这个数含预测目标自己，周围对象最多 31 个；选取是最近的 32 个，目标在 0 号槽 〔BA仓库 datasets/base_dataset.py:633〕 〔论文 Appendix A.2〕。
- 论文与代码不一致的一处：ForecastMAE 预训练阶段的配置是 15 个槽 〔BA仓库 method/MAE.yaml:24〕，论文没有列预训练设置。
- 历史 21 步、未来 60 步、10 Hz 〔BA仓库 configs/config.yaml:35〕 〔BA仓库 configs/config.yaml:36〕。推断：当前帧是第 20 帧，不是 WOMD 官方的第 10 帧，论文没有写时间窗 〔BA仓库 configs/config.yaml:32〕。
- 地图：论文写范围 150 米（AV2 为 100 米）、256 条折线 〔BA仓库 dataset/av2.yaml:11〕 〔BA仓库 datasets/base_dataset.py:49〕。

### 5.2 是否各自训练、种子数

- 两个数据集各有一套独立训练的五个检查点 〔BA仓库 scripts/run_loo_full_2datasets.sh:23〕 〔论文 Appendix H〕。配置里没有指向任何外部预训练权重；ForecastMAE 用的是作者自己先做的 MAE 预训练再微调 〔BA仓库 method/forecast.yaml:22〕 〔论文 Appendix A.1〕。
- 种子：AV2 上每个架构三颗 〔论文 Appendix D.1〕；Waymo 上在原有一颗之外再加两颗，共 15 个检查点 〔论文 Appendix D.2〕。
- 论文与仓库不一致的一处：主结果和已发布的数据都是种子 42 那一套 〔BA仓库 README.md:68〕 〔网页 https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores〕；仓库里没有另外两颗种子的训练或审计入口，检查点也没有发布 〔BA仓库 README.md:28〕 〔BA仓库 configs/config.yaml:12〕。

### 5.3 训练轮数与其余配方

论文表 2 与仓库配置一致（已核实，两边都读了）：

| 模型 | 学习率 | 批大小 | 轮数 | 出处 |
|---|---|---|---|---|
| DeMo | 3e-3 | 128 | 60 | 〔论文 Appendix A.1, Table 2〕 〔论文 Appendix A.1, Table 2〕 |
| ForecastMAE | 1e-3 | 128 | 100 | 〔论文 Appendix A.1, Table 2〕 〔论文 Appendix A.1, Table 2〕 |
| Wayformer | 1e-4 | 128 | 150 | 〔论文 Appendix A.1, Table 2〕 〔BA仓库 method/DeMo.yaml:19〕 |
| AutoBot | 7.5e-4 | 128 | 100 | 〔BA仓库 method/forecast.yaml:14〕 〔BA仓库 method/wayformer.yaml:23〕 |
| MTR | 1e-4 | 256 | 40 | 〔BA仓库 method/autobot.yaml:15〕 〔BA仓库 method/MTR.yaml:41〕 |

- 论文与代码不一致的一处：Wayformer 的代码把调度器的峰值学习率写死为 2e-4，实际峰值不是表里的 1e-4 〔BA仓库 wayformer/wayformer.py:190〕。
- 硬件：单张 RTX A6000（48 GB）〔论文 Appendix A.1（下一行接 a single NVIDIA RTX A6000 GPU (48 GB)）〕 〔BA仓库 configs/config.yaml:14〕。训练耗时论文与仓库都没有给（未查到）〔论文 Appendix A.1〕。
- 所用检查点都不是最后一轮：README 列出的轮次均低于最大轮数 〔BA仓库 README.md:73〕。推断：是按验证集指标选的最优检查点，而这个验证集就是审计用的集合 〔BA仓库 unitraj/train.py:112〕。
- 训练集全量，不抽样 〔BA仓库 configs/config.yaml:31〕；预测目标只取车辆 〔BA仓库 configs/config.yaml:41〕；`only_train_on_ego` 默认关 〔BA仓库 datasets/base_dataset.py:322〕。Waymo 训练时是否只以自车为目标：未查到 〔BA仓库 README.md:56〕。

### 5.4 删除操作在各模型里怎么实现

- 位置：在整理好的批张量上做，不在数据预处理里做；一个场景一批，把原始输入与 32 份“各去掉一个对象”的输入叠在一起一次前向 〔BA仓库 analysis/loo_analyzer.py:147〕 〔BA仓库 analysis/loo_analyzer.py:148〕。
- 改动只有两样：该槽的 `obj_trajs` 全部时刻全部属性置零，该槽的 `obj_trajs_mask` 全部置假 〔BA仓库 analysis/loo_analyzer.py:146〕 〔BA仓库 analysis/loo_analyzer.py:316〕。最后有效位置、未来张量、地图都不动；槽不删除、不压紧、不补位 〔论文 Section 3 (Eq. 1 之后)〕 〔论文 Appendix A.3（下一行接 valid flag is off）〕。
- 谁可以被删：除预测目标（0 号槽）和全无效的补零槽之外的所有槽 〔BA仓库 analysis/loo_analyzer.py:122〕 〔网页 https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores〕，不设距离条件。
- 各模型怎样消化这个掩码：AutoBot 把它用作注意力的填充掩码 〔BA仓库 autobot/autobot.py:363〕；Wayformer 同理，粒度到每个对象每个时刻 〔BA仓库 wayformer/wayformer.py:136〕；MTR 按“任一帧有效”判定 token 是否存在，局部注意力先滤掉无效 token 再找近邻 〔BA仓库 mtr/MTR.py:240〕（与本报告第 2 节 Q4 读到的一致）；DeMo 与 ForecastMAE 在审计时把改动后的输入现场转成它们自己的格式，对象是否有效只看“当前帧有效且不超过 150 米”〔BA仓库 demo/trainer.py:95〕 〔BA仓库 fmae/trainer_forecast.py:92〕。推断：在这两个模型里，当前帧无效或 150 米以外的槽，删除分数恒为 0 〔BA仓库 base_model/base_model.py:450〕。
- 度量：6 条轨迹里的最小 ADE，对 60 步取平均 〔BA仓库 analysis/loo_analyzer.py:46〕。
- 论文写了但仓库里没有实现的：坐标噪声、随机丢弃、注入假对象三种扰动，以及蒙特卡洛 Shapley 〔论文 Appendix B.3 (ii)〕 〔论文 Appendix B.3 (iii)〕。仓库里有的：5 个一组的成组删除 〔BA仓库 analysis/loo_analyzer.py:201〕。

### 5.5 与我们的做法对照时要注意的三点（事实）

1. 它的 32 是含目标的槽数，对五个模型统一；我们是每个模型用各自流水线的原生槽数（AutoBot 15、Wayformer 32，均含目标）。
2. 它的删除是“置掩码、不压紧、不补位”一种；没有替换，没有换序。
3. 它用验证集上最优的检查点、6 条里最小的 ADE、6 秒时域；我们登记的是最后一轮、Top-1、3 秒。
