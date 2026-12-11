# Task A 共享资格模块 v1.0.1

版本：`training-ego-eligibility-v1.0.1`

## 生产绑定

- UniTraj commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`
- `unitraj/datasets/base_dataset.py` SHA256 `dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907`
- MetaDrive commit `fe54b03327b14bcfc17a9a04b60c8abbee4d7ab1`
- `scenario_description.py` SHA256 `f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf`

模块不是对资格条件的另写近似：训练入口调用绑定版本的 `ScenarioDescription.get_object_summary()` 与 `BaseDataset.trajectory_filter()`。诊断性逐原因代码只解释生产结果，不参与资格决定。

## 训练入口

```python
from eligibility_v1_0_1 import training_target_eligibility

result = training_target_eligibility(
    scenario=converted_track_scenario,       # 原对象集合保持不删，供上下文使用
    timestamps_us=exact_81_sdk_timestamps,   # 21 历史含锚点 + 60 未来
    selected_object_types=("VEHICLE",),
)
target_ids = result["target_track_ids"]
```

生效资格条件来自生产代码：支持类型；全 81 帧有效比例至少 0.5；VEHICLE 在有效点序列上的累计移动至少 2 m；第 20 帧（锚点）有效；模型配置再只选 VEHICLE。绑定源码读取 future mask 但没有把它用于淘汰。`remove_outliers=False`，所以资格不依赖地图；生产转换仍须保留其他类型作为上下文 agent。

AutoBot 与 Wayformer 在上述资格字段上相同，因此发布一套共同名单。两者的 `max_num_agents`、道路容量和 crop 参数属于后续特征构造差异，不改变本入口的训练目标资格。

## ego 评估入口

```python
from eligibility_v1_0_1 import ego_evaluation_eligibility

result = ego_evaluation_eligibility(
    scenario=ego_eval_scenario_51_frames,
    timestamps_us=exact_minus2_to_plus3_timestamps,
)
future_scoring_mask = result["future_scoring_mask"]
```

该入口只以 ego 为目标，只查看 10 Hz 的 `[-2,+3]` 共 51 帧；评分 mask 对应 `+0.1..+3.0`。不使用训练目标的 2 m 移动阈值或全 81 帧有效比例。

## 缓存键

`anchor_cache_key(namespace_sha256, recording_id, actual_anchor_timestamp_us)` 绑定：

- 冻结提取运行、成员结果清单和 split 名单哈希；
- 81 帧窗口、采样间隔和模型资格配置；
- 生产代码 commit/文件哈希与本模块源码哈希；
- `(recording_id, actual_anchor_timestamp_us)` 身份键。

## 扫描约束

扫描器只打开冻结 allowlist 中 `train_pool_v2` 的 DB，使用 SQLite `mode=ro&immutable=1` 和 `PRAGMA query_only=ON`；不读取 confirmation/sealed20，不读地图，不写 H5，不启动训练，不使用 GPU。所有格点以 Unix epoch 整数微秒定义，并在 25 ms 内映射最近 native ego 观测；81 帧窗口不跨 shard 拼接。

