# VAE权重与 z_stats 的来源溯源报告

日期：2026-10-15

## 目的

确认当前 SkillFormer 使用的 VAE 权重与 `z_stats.pt` 在生成、验证或选择过程中，是否使用过本课题后期确定的 80 个开发 recordings，从而判断 Q2 是否存在数据复用风险。

## 搜寻范围

本次只读核查覆盖：

- 本机既有来源审计、训练资产、迁移包及研究输出；
- WSL 工程 `real-Skillformer`、嵌套工程 `real-Skillformer-master/real-Skillformer-master`；
- WSL 中两个项目压缩包、Shell 历史、PyCharm 项目状态和已关闭终端的残留记录；
- 私有仓库本地克隆的 `master`、`fine-tune`、全部现存提交、reflog、不可达对象和被删除文档；
- 两台服务器 52950、48329 上的工程副本、训练迁移包和相关记录。

未执行训练、模型前向或重新生成统计量，也未修改既有工程和实验输出。

## 主要结果

### 1. 当前 VAE 权重

- 当前实验使用的 VAE best 权重 SHA256 为 `2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30`。
- 同一训练资产组中保存了 `ego_trajs.npy`、400 epoch 的 loss CSV、best 权重和 last 权重。
- `ego_trajs.npy` 含 1,460 条轨迹；逐条核对后，全部对应 NuPlan mini 的 43 个 recordings，且与当时 SF 的 train+val 缓存完全一致。
- NuPlan mini 的 52 个 recordings 与本课题 80 个开发 recordings 在 recording 和 vehicle-day 层面均无交集。
- loss CSV 的最低在线训练重建损失出现在 epoch 398。源码表明 best 权重按训练批次重建损失选择，没有独立的 VAE 验证集或验证损失 checkpoint 选择。
- 私库历史还保存了另一份结构相同但参数不同的 VAE 权重 `9918138b…`。被删除的同期文档同样记载约 1,460 条轨迹和 80/20 重建评估，支持早期 VAE 工作基于 mini，但该权重不是当前实验使用的版本。

结论：现有成套资产、数据逐条核对及时间关系共同强力支持当前 VAE 权重来自 NuPlan mini，没有使用这 80 个开发 recordings。缺少的只是把输入哈希、运行命令与输出权重哈希绑定在一起的同期运行清单。

### 2. `z_stats.pt`

- 当前 `z_stats.pt` SHA256 为 `13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9`；本机、WSL、私库和服务器副本一致。
- README 记载曾运行 `python compute_z_stats.py`，但该脚本不在现存目录、压缩包、Git 历史或服务器副本中。
- `z_stats.pt` 仅保存均值和标准差，没有输入名单、encoder 哈希或运行元数据。
- 作者确认：SF、VAE 和 z 统计均在本课题开始前约半年完成，当时只使用 NuPlan mini；后来的 80 个开发 recordings 尚未定义或收集。

结论：`z_stats.pt` 的精确生成脚本、输入清单和 encoder 版本无法从遗留文件中恢复；其 mini 来源由作者声明、生成时间顺序及同项目配套资产共同支持。该缺项属于可复现记录缺失，没有发现使用80个开发 recordings 的证据。

## 其他核查结论

- PyCharm 已关闭终端没有保存历史输出；现存项目状态仅保留终端工作目录和启动方式。
- Shell 历史没有找到 VAE 或 z 统计生成命令，且历史容量有限、无时间戳，因此不能用“未找到”证明命令从未运行。
- 私库现存提交已全部核查。旧文档中提到的若干短提交号不属于现存 GitHub 历史，不能作为可恢复证据。
- 两台服务器和迁移包只提供相同资产副本，没有新增运行级来源绑定。

## 对 Q2 的处理

Q2 可按“VAE 与 `z_stats.pt` 未使用这80个开发 recordings”继续设计和执行。登记与论文中应同时披露：

1. VAE 的 mini 来源有数据级和成套资产证据；
2. `z_stats.pt` 的 mini 来源主要依据作者声明与时间顺序；
3. `compute_z_stats.py` 和同期运行清单未保存，因此无法复现其精确生成过程。

## 补充：encoder 数值绑定检查

2026-10-15 在预先冻结算法和容差后，用两份 VAE encoder 对已确认来自 mini 的1,460条轨迹进行一次 CPU 编码。当前 `2006c182…` encoder 和私库 `9918138b…` encoder 的三个预登记统计定义均未精确复现现有 `z_stats.pt`。

当前 encoder 的最大绝对差为 `1.11059`；私库对照 encoder 的最大绝对差为 `0.04388`，明显更接近但仍不满足容差。故不能完成精确绑定。结果提示统计量可能来自 `9918138b…` 或相近 encoder，并使用了不同 mini 子集或额外处理；不得据此作确定归因。

该补充检查没有发现80个开发 recordings 被使用的迹象，但应披露：现有 `z_stats.pt` 无法由当前 encoder、完整1,460条轨迹和三种常见确定性统计直接复现。完整结果见 `outputs/vae_source_investigation_v6/`。

随后按源码确定的顺序预登记检查了mini训练段（前1,195条）和mini验证段（后265条）。两份 encoder、三个统计定义共12个候选均未匹配；对照 `9918138b…` encoder 对完整1,460条mini轨迹仍是最接近的预登记候选。未继续枚举任意子集或随机种子，以避免事后搜索。

综合判断：在科研审计所需的合理证据标准下，可以基本确认 VAE 与 `z_stats.pt` 没有使用这80个开发 recordings。无法恢复的是 `z_stats.pt` 的精确计算配方和encoder版本，这属于可复现性限制，不构成已发现的数据泄漏。

