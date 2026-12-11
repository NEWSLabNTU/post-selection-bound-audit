# 附记：incoming 同阶段约束与中心身份核对

状态：`LOCAL_PREPARATION_ONLY / NOT_RUN / NOT_DEPLOYMENT_ACCEPTANCE`

本附记只补充现有阶段 2 骨架的部署接入前提，不修改已有 README、绑定模板、脚本或 SHA 清单；不实现新的预处理，不连接服务器，不运行模型前向。

## 1. 已绑定 `base_dataset.py` 中的实际调用阶段

部署登记文件为 `unitraj/datasets/base_dataset.py`，SHA-256：

`dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907`

依据该完整 hash 对应的源码内容，顺序是：

1. `get_agent_data` 先构造坐标变换后的 `obj_trajs`、mask、位置、最后位置、future state/mask 和中心真值。
2. 先用 `valid_past_mask` 删除过去窗口全无效的原始对象。
3. 再计算相对当前预测中心的末帧距离，执行原生 `np.argsort`、前 K 截断，并用同一 `topk_idxs` 同步重排全部逐对象数组；之后尾部 padding，`track_index_to_predict_new` 写为 0。
4. 返回 `process` 后先构造地图输入。
5. `masked_attributes` **在前 K 截断和 padding 之后调用**。已执行配置的 `['z_axis', 'size']` 会清零 `obj_trajs[..., 2]`、`map_polylines[..., 2]` 和 `obj_trajs[..., 3:6]`。
6. 随后把 float64 数组转成 float32。
7. `remove_outliers` 分支位于更后面；若开启，会按完整 K 槽集合改动 `obj_trajs_mask[:, 1:]`。当前已执行的 AutoBot、Wayformer H5 配置均为 `remove_outliers=false`，但骨架不能把这个值外推到其他运行配置。

所以，截断外 incoming 行不能直接取“截断前、尚未清零 z/size”的行，与“截断后、已执行 `masked_attributes`”的 S0 混拼。即使形状、身份和其他数值都一致，这仍是阶段不一致，必须拒绝。

## 2. 骨架后续应怎样接入

现有合成骨架只验证槽位动作，不应自行复制或重写真实预处理。部署接入必须由一个部署版绑定适配器提供明确的阶段标签和来源 hash，并采用以下契约之一：

### 首选：同一截断后变换钩子

1. 在部署管线中，从同一个“已完成坐标/特征构造、尚未执行截断后属性或 mask 变换”的检查点取得：
   - 原生排序确定的 S0 前 K 身份与逐对象行；
   - 已确认 `rank >= K` 的 incoming 候选行；
   - 逐槽身份 sidecar。
2. 按唯一动作语义构造修改集合：删除后保持 S0 相对顺序压紧，swap incoming 只在尾部插入，尾部补空。
3. 对整个修改后的 K 槽集合调用**同一部署版、同一配置**的截断后变换：`masked_attributes`、dtype 变换，以及配置若开启时的 `remove_outliers`。
4. 该钩子不得再次调用距离排序或 `argsort`；若现有部署函数会连带重新排序，不能直接复用整段函数，必须在部署代码的准确边界接入或只读导出阶段一致的结果。

### 允许的替代：阶段一致的已变换 incoming

适配器也可以直接提供已通过相同部署版截断后变换的 incoming 行，但必须同时登记：

- 与 S0 完全相同的阶段标签；
- 相同的部署源码、配置和完整 hash；
- `masked_attributes`、dtype 和所有启用的后处理已经一致应用；
- incoming 身份不在 S0 且原生 `rank >= K`。

只要 `remove_outliers` 或其他后处理依赖完整槽集合、槽位位置或地图上下文，单行预变换就不足够，必须使用上一节的集合级钩子。当前 `remove_outliers=false` 只说明已执行 H5 pilot 没有触发该分支，不把单行方案自动变成未来部署的通用方案。

现有骨架的 `incoming_npz` 应视为“适配器已经证明与 S0 同阶段”的接口占位；它本身不会、也不能证明真实预处理等价。部署绑定前至少还需新增并核对 `stage_id`、部署源码/配置 hash、候选原生 rank 和变换清单。不得把云端或本机合成性质测试写成对真实预处理的覆盖。

## 3. 第 0 槽、当前预测中心与 ego

部署版每个 H5 记录对应一个当前预测中心，`center_objects_id` 是该目标身份。绑定源码把中心标志写入 `obj_trajs[..., 9]`，把 SDC/ego 标志写入 `obj_trajs[..., 10]`，并在距离截断后把 `track_index_to_predict` 写为 0；源码没有在截断后另行强制插入中心对象。

未来全量 H5 身份检查不能只验证“ego 在某槽”，还必须同时验证：

1. 逐槽身份 sidecar 与该 H5 记录来自同一次部署预处理。
2. `slot_ids[0] == center_objects_id`，且 `track_index_to_predict == 0`；若部署绑定版本不再固定为 0，则应按身份验证重映射结果，而不是硬编码 0。
3. 中心标志通道只在当前预测中心槽的有效帧成立；ego 标志通道只在真实 ego 槽的有效帧成立。
4. 当前预测中心与 ego 分别各出现一次，动作后两个身份及其索引都正确，且不得删除当前预测中心或 ego。
5. 多目标训练记录中，当前预测中心不一定是 ego，允许 `center_objects_id != ego_id`；只有明确的 ego-only 评估记录才要求两者相同。

因此，合成任务书把“单个中心对象”称为 ego，只是合成夹具约定，不能替代部署 H5 的双身份核对。现有骨架将 `center_id` 与 `ego_id` 分开是必要的；真正执行仍须等部署适配器、全量身份 sidecar 和冻结前向链完成绑定。

## 4. 边界

- 本附记没有生成 incoming 行，没有实现 `masked_attributes` 或 `remove_outliers`。
- 没有重新排序任何动作集合，也没有修改既定的“压紧 + 尾插”顺序。
- 没有验证真实 H5 身份、模型输入或 checkpoint。
- 合成测试仍只证明合成数组上的动作语义；准备后的逻辑仍待部署源码核对与冻结模型前向。
