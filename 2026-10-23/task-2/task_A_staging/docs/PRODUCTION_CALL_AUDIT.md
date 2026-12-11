# 生产资格调用核查（2026-10-23）

## 实际调用链

1. ScenarioNet nuPlan converter 的 `extract_traffic()` 生成 81 帧 track state；生产转换使用 21 帧历史（含锚点）和 60 帧未来。
2. MetaDrive `ScenarioDescription.get_object_summary()` 从有效 position 点计算：`track_length`、`valid_length`、按有效点相邻序列累计的 `moving_distance`、`continuous_valid_length`。
3. UniTraj `BaseDataset.trajectory_filter()` 对 summary 和 81 帧 validity 执行生产筛选。
4. `BaseDataset.get_interested_agents()` 再按模型 `object_type=[VEHICLE]` 和锚点帧有效性保留训练中心对象。
5. 其他 track 不因目标资格扫描而从正式转换场景删除；它们仍可作为上下文 agent。

## 绑定版本下的实际生效条件

- `type` 属于 `VEHICLE/PEDESTRIAN/CYCLIST`；
- `valid_length / track_length >= 0.5`；
- VEHICLE 的 `moving_distance >= 2.0 m`；
- 锚点索引 20 有效；
- 模型 `object_type=[VEHICLE]`，因此最终训练目标只取 VEHICLE。

源码还构造 `future_mask`、把最后一格置零并计算首个零的位置，但该值在绑定 commit 的活动代码中没有参与 `continue` 或返回集合。因此不能把“未来必须连续有效”等讨论性条件写入本次资格结果。未来监督仍由 H5 内的 future mask 表示。

`remove_outliers` 位于地图特征处理后的 agent mask 分支；登记配置为 `false`。summary、`trajectory_filter` 与最终目标类型选择均不读地图，所以 Task A 的资格普查跳过地图是等价且已限定范围的优化，不是替代转换器。

## 两模型配置

Task E 的实际 pilot 配置显示两模型资格字段完全相同：

| 字段 | AutoBot | Wayformer |
|---|---:|---:|
| `past_len` | 21 | 21 |
| `future_len` | 60 | 60 |
| `trajectory_sample_interval` | 1 | 1 |
| `object_type` | VEHICLE | VEHICLE |
| `only_train_on_ego` | false | false |
| `remove_outliers` | false | false |

差异仅在 `max_num_agents`（15/32）及地图容量/crop 特征构造，不改变本任务的目标资格。因此共同输出一套资格名单，pilot 表中同时给出 `autobot_predicted_targets` 与 `wayformer_predicted_targets`，两列精确相同。

## 生产对照

批量 DB 路径以同一 81 帧 token/时间戳映射构造 track state，并调用上述生产 summary/filter。它与已验收完整 ScenarioNet 转换的 10 个训练 pilot overlap 锚点逐项比较；目标数量与目标 ID 集合 10/10 相同。ScenarioNet 内部 track 字典迭代顺序不稳定，不作为资格语义；共享模块 v1.0.1 将返回 ID 按 UTF-8 字节序确定性排序。

