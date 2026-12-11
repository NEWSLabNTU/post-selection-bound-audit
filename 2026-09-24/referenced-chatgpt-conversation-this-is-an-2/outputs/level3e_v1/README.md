# Level 3E：历史信息选择可行性检验 v1.2

v1.2 根据实际audit确认：49个分片日志对应40次完整驾驶记录；此前有6次记录的分片跨折。现在使用完整“年月日时分秒 + vehicle”作为分组ID，去掉末尾分片范围，原始log token单独保留。分组和bootstrap都使用完整记录，不读取标签确定分组。探针、特征和超参数均不变。

已有v1.1审计无需重新读取数据库，更新工具后执行以下两步（原审计目录保留）：

```bash
python level3e_v1/level3e.py regroup \
  --prepared diagnostic_level3e_audit_v1 \
  --output diagnostic_level3e_audit_v1_2

python level3e_v1/level3e.py fit \
  --prepared diagnostic_level3e_audit_v1_2 \
  --output diagnostic_level3e_results_v1_2
```

regroup校验旧脚本签名和prepared.npz哈希，原样复制特征/标签文件，仅更新分组信息。基于已检查的221个场景，预期40组、五折45/44/44/44/44。fit会再次校验整条驾驶记录不跨折及固定分配规则。

v1.1 修复日志映射中的错误假设：scenario_token 对应提取种子帧；启用 scenario extraction 时，它不一定等于 iteration=0 的实际采样帧。分别保存两者的 token、时间戳及差值，并要求候选池记录的锚点时间戳精确匹配同一日志、同一 LiDAR 数据流中的唯一帧。不设置约3秒容差，不修改候选池时间戳，不改变历史特征、标签或探针设计。本检查确认分组归属，不重建或验证整个 scenario extraction 配置。

本工具独立于 diagnostics，仅读取候选池、原始完整 r=1 结果和 nuPlan 数据库。不修改训练代码、不加载 SkillFormer/VAE、不进行 GPU 前向推理。首次先运行 audit，核对日志分组后再运行 fit。

## 研究问题

根据历史信息预测一次替换的收益，在未参与探针训练的驾驶日志上，能否优于保留距离 Top-K 和均匀随机单次替换？这是探索性可行性检验，不是最终 selector，也不是跨模型或跨数据集验证。

## 固定设计

- 原始 265 场景全部核验池文件；训练/评价使用 N>K 的 221 个场景、107,478 个完整 r=1 swap 标签。其余 44 个场景不进入可替换样本统计。
- K=18 个邻车，ego 固定。标签为原始 r=1 的 ADE 增益，不用此次 r=2 最优结果生成标签。
- 原始 nuPlan .db 以只读方式打开，仅查询 log 信息及 lidar_pc 的 token、timestamp、lidar_token。分别验证场景种子帧与 iteration=0 实际锚点。一个数据库必须只含一个 log；不满足则停止而不是猜测。
- log token 仅作分片溯源，完整驾驶记录名作分组，场景 token 仅作关联；均不作为特征。同记录的不同分片无论log token是否相同，都必须在同一折。
- 固定五折日志分组交叉验证。种子 20260930，按组内场景数平衡折大小；分配过程不读取标签。少于五个日志组停止，禁止退化为 swap 随机拆分。
- 简单 ridge 回归，固定 lambda=0.01，不调参。目标为“场景等权的平均平方误差 + lambda × 系数平方和”，截距不惩罚。
- 每场景的所有 swap 合计权重相同。特征均值、标准差仅使用当前训练折，并采用相同样本权重。
- 在留出场景上取预测收益最大的合法一次替换；只有预测收益>0才替换，否则保留 baseline。阈值固定为0，平局按原矩阵行优先顺序确定。
- 保存独立 rank-only 探针作为额外参考，不依据其结果切换主方法或选择更好的报告模型。

## 历史特征

每个邻车16维：最后有效历史帧的xy、有效历史首尾推导的平均xy速度、历史末帧/最小/平均距离、类型one-hot、末帧/平均速度、末帧朝向正弦余弦、有效历史比例、有效历史跨度。

构造换出和换入特征，以及二者差与绝对差；加上归一化排名、候选数量、baseline邻车历史特征均值、ego末帧速度/加速度/角速度。输入列4是邻车first-seen ID，严禁作为特征。有效历史由类型one-hot识别：本pipeline缺失帧填充为全1，不能用xy=0识别有效性。

程序只读取pool与ego历史数组，不读取labels或未来物理特征；计算标签和评价时读取已有gain matrix。不存在future-derived输入。

## 运行顺序（本地 PyCharm 的 Ubuntu 终端）

将zip解压到仓库根目录，形成level3e_v1目录。使用已有wayformer环境和本地原始mini数据库即可，不需要云端GPU。

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python level3e_v1/level3e.py audit \
  --pools diagnostic_pools_val_v1 \
  --results diagnostic_r1_val_v1 \
  --data-root /home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini \
  --output diagnostic_level3e_audit_v1
```

先检查audit.json中的log_groups、scenes_per_log和scenes_per_fold。核实每个日志映射唯一、时间戳一致，以及原始日志是否属于更大的相关记录。发生错误保留完整报错，不更改验证条件。输出目录已存在时程序拒绝覆盖。

audit成功只表示数据校验和特征准备完成，不代表已训练探针。确认审计结果后：

```bash
python level3e_v1/level3e.py fit \
  --prepared diagnostic_level3e_audit_v1 \
  --output diagnostic_level3e_results_v1
```

fit保存每个留出场景的选择、实际收益、每折模型参数及汇总。全部CPU计算。运行中会打印完成的折；不承诺机器相关的准确耗时。

## 评价与解释

- 主结果为按场景平均的留出实际ADE增益，比较0收益baseline和均匀随机单次替换的期望收益（该场景矩阵均值）。后者不是best-of-B oracle。
- 报告改善、恶化、不替换次数，以及收益超过baseline ADE的2%的场景数。1e-5米用于描述性改善计数，未修改原r=1数据的epsilon。
- 保留逐场景预测和决策；测试标签只在决策确定后用于查表评价。不要通过重新选种子、lambda、阈值反复优化已看到的评价结果。
- 以日志为单位进行2000次cluster bootstrap，区间只描述固定OOF决策的组采样不确定性，不包含重新训练的不确定性；小日志组数量限制解释，不能作为完整确认性显著性检验。
- 已有265场景反复参与研究讨论，所以结果属于探索性go/no-go证据。预测模型训练数据是否与当前日志重叠尚未核实；不能声称同时验证了冻结预测器在全新日志上的泛化。最终selector仍需未参与开发的评价数据。
- 简单探针无收益不能证明所有selector不可行；正收益也不代表已达到oracle收益或证明物理因果作用。

## 文件

- level3e.py：审计、历史特征构造、日志分组、固定探针与评价。
- test_level3e.py：缺失帧/身份泄漏、只读日志匹配与锚点校验、ridge及决策规则测试。
- audit.json / prepared.npz：协议、溯源与准备好的历史特征/标签。
- selected_actions.json / summary.json / fold_models.npz：留出动作、汇总和模型参数。

训练前后都保持旧diagnostics源码及全部实验结果不变。
