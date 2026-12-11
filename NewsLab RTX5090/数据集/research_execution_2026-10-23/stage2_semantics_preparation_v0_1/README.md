# 阶段 2 语义预演准备 v0.1

状态：`PREPARED_NOT_RUN / NOT_ACCEPTANCE / LOCAL_ONLY`

日期：2026-10-24（UTC）

本目录只包含本机阶段 2 预演准备。未连接服务器，未运行模型前向，未使用 GPU，未启动训练，未修改已有代码或冻结登记，也未把草稿当成验收结果。

## 1. 部署材料定位结果

| 项目 | 本机材料能确认的内容 | 状态 |
|---|---|---|
| 部署 UniTraj 根 | `/mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj` | 已登记的服务器路径；本轮未连接 |
| commit | `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`，只读服务器证据记载工作树未修改 | 已证（既有只读证据） |
| 部署 `base_dataset.py` | `/mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj/unitraj/datasets/base_dataset.py`；SHA-256 `dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907` | 路径、commit、完整 hash 已证；部署文件副本未随本机证据包保存 |
| 错误替代件 | `writer_adapter_2026-10-22/vendor/UniTraj/unitraj/datasets/base_dataset.py`；SHA-256 `baddda02d5e6082d139b5b40b1a9fd67a9dc01f61f828febfcfc84c1e4c69b24` | 明确不是部署文件，未作为部署文件登记 |
| 换行关系 | 上述 `baddda02…` 文件只在内存中将 CRLF 规范成 LF 后，SHA-256 恰为部署登记的完整 `dbb15c61…1907` | 只用于解释可核对的同内容关系；没有生成或冒充部署源码副本 |
| 数据集类 | 配置绑定 `unitraj.datasets.autobot_dataset.AutoBotDataset`、`unitraj.datasets.wayformer_dataset.WayformerDataset`，共同走 `BaseDataset.process_data_chunk` | 已证（实际 H5 pilot 配置和结果） |
| 部署模型代码 | 既有包未保存部署版 AutoBot/Wayformer 模型源码文件或逐文件完整 hash | **待服务器只读绑定**；不能用本地 vendor 模型文件替代 |
| 冻结 checkpoint / eval 配置 | 本机相关交付中未找到可把 checkpoint、模型配置、commit、文件 hash 串成一体的部署登记 | **待接** |
| 阶段 2 损失实现 | 找到历史 `J0/J_delete/J_swap` 及 `J0-J1` 口径记录，但未找到本次 AutoBot/Wayformer 冻结 eval 可直接绑定的已登记损失实现、配置和 hash | **待接**；本准备不另选损失 |

部署 `base_dataset.py` 的完整 hash 来源：

- `task_D/server_readonly_pretraining_evidence/v0_1/EVIDENCE_INDEX.json`，本机 SHA-256 `7d0adc3dacf755e01a54b21001b628d5cbe54e7e03ebabf225131594f27813a8`。
- `task_D/server_readonly_pretraining_evidence/v0_1/REMOTE_READONLY_EVIDENCE.md`，本机 SHA-256 `0d8fb600510e2d7dc8235e5df2c89cbc7a43e60813ecb11d8fc5f890cfed4c8f`。

没有在 `research_execution_2026-10-23` 项目树中找到名为 `base_dataset.py` 的部署源码副本；模型源码也没有随部署证据打包。因此模型侧槽位消费、位置编码和 ego 路径仍必须以服务器部署版只读文件为准。

## 2. 真实执行配置与最终输入前的变换顺序

实际完成并留有 H5 检查结果的两份配置是：

- AutoBot：`task_D/upstream/task_E_v0_1/autobot_pilot_config.json`，SHA-256 `1542ed0a0f1f359facff91656f06c7a524bc015e86f9d598bf7c66bb86113bc9`。
- Wayformer：`task_D/upstream/task_E_v0_1/wayformer_pilot_config.json`，SHA-256 `51ab5b0d6c5f198374c02f061caeda0e21b0880673c4cd2811b0c408edaf3a95`。

两者都明确设置：

- `masked_attributes = ["z_axis", "size"]`
- `remove_outliers = false`
- `only_train_on_ego = false`
- AutoBot `max_num_agents = 15`
- Wayformer `max_num_agents = 32`

实际保留 H5 的检查报告分别为：

- AutoBot `task_D/reports/server/autobot_inspection.json`，SHA-256 `6f9de3b8588dd20beca90b9ed4b4f3d9089c9c5b8b569034046009664da2a29f`。
- Wayformer `task_D/reports/server/wayformer_inspection.json`，SHA-256 `a6edd9cc80cb40e71293539d9eb44709ca7fc9056054154e15fc2a447e0b2c92`。

依据与部署完整 hash 相符的 LF 字节内容，`BaseDataset` 的相关顺序为：

1. 从原始对象生成全部 per-object 数组和中心/ego one-hot 特征。
2. 删除过去窗口全无效的对象（`valid_past_mask`）。
3. 按当前中心坐标系末帧距离做原生 `np.argsort`，取前 `max_num_agents`。
4. 对 `obj_trajs`、`obj_trajs_mask`、`obj_trajs_pos`、`obj_trajs_last_pos`、`obj_trajs_future_state`、`obj_trajs_future_mask` 使用同一 `topk_idxs`，再同步尾部 padding。
5. `track_index_to_predict_new` 被写为 0；代码没有单独把中心对象再次插入或另行重排。这个 0 依赖中心对象在距离排序中成为第 0 槽，故阶段 2 必须显式核对中心身份和重映射，不能只信标量 0。
6. 截断/padding 之后才应用 `masked_attributes`：实际配置会把 `obj_trajs[...,2]`、`map_polylines[...,2]` 和 `obj_trajs[...,3:6]` 清零。
7. 再将 float64 数组转为 float32。
8. 最后才进入 `remove_outliers` 分支。若开启，该分支只改 `obj_trajs_mask[:,1:]`，使用了“跳过槽 0”的位置假设；**本次两份实际配置均为 `false`，所以该分支没有改动实际 H5 mask**。
9. H5 读取的 `__getitem__` 直接返回记录，`collate_fn` 只堆叠；但模型内部随后如何消费槽位仍待部署模型源码绑定。

因此，对“截断之后是否还有步骤改 mask 或属性”的回答是：**有**。属性遮蔽一定发生在截断之后；`remove_outliers` 也位于截断之后并可再改 mask，但实际已执行配置将它关闭。不能把这个结论推广成“AutoBot/WF 掩码等价”，也不能推广到未绑定的其他配置。

额外边界：

- 原生预算是包含中心对象的总 K；代码没有“中心不计预算”的单独分支。
- 基础数据编码先拼接 6 个运动/尺寸属性和 5 个 one-hot 通道；因此中心/预测对象标志是 `obj_trajs[...,9]`，SDC/ego 标志是 `obj_trajs[...,10]`。两者之后同其他槽位一起排序；没有单独强制插入 ego 的步骤。实际 S0 是否含 ego 必须逐样本核对，缺失即失败。实际 pilot 中两模型的 `obj_trajs` 最后一维均为 39，与该数据侧编码一致；模型如何消费这些通道仍待部署模型源码绑定。
- `np.argsort` 没有登记稳定排序种类。预演动作不得对子集重新排序；必须固定使用已经形成的 S0 顺序。
- 即使被删对象全部 mask，删除仍会使后续槽位前移。脚本不会把它判成 no-op，也不会自动排除。

## 3. 预演动作契约

`stage2_semantics_rehearsal.py` 只操作一条样本的 NPZ 输入，不导入模型、不导入 torch、不调用 CUDA。它要求外部 sidecar 给出逐槽身份，因为已保存的原生 H5 没有逐槽 object-id 数组。

动作语义固定为：

- `S0/roundtrip`：同一原生排序前 K，所有输入按 dtype、shape、逐字节内容完全往返一致。
- `delete(o)`：禁止删除 ego 或中心；删去 `o`，其余真实对象保持 S0 相对顺序，尾部补空。
- `swap(o,i)`：`i` 必须声明并核对为不在 S0；删去 `o`，其余保持 S0 相对顺序，把 `i` 放在最后一个真实槽，之后补空。无需重新取得完整截断前排序。

每个动作都同时核对：

1. 身份向量与按动作定义计算出的预期向量恰好相等。
2. ego 与中心各出现一次、未被删除、索引正确；所有登记的索引字段（包括 `track_index_to_predict`）按身份重映射。
3. 所有登记的 per-object 数组使用同一来源槽序列，静态数组逐字节不变，未知字段直接失败。

模板 `runtime_binding.template.json` 的 `binding_complete` 为 `false`，所以当前脚本会 fail-closed。后续只有在部署模型源码、实际 eval 配置、checkpoint、逐槽身份/候选行来源和损失登记全部只读绑定后，才应复制成新的实际 binding；不要改写本模板。

动作清单的最小结构如下（hash 和身份仅为占位，不能照抄）：

```json
{
  "sample_id": "REGISTERED_SAMPLE_ID",
  "baseline_npz_sha256": "FULL_64_HEX_SHA256",
  "ego_id": "REGISTERED_EGO_OBJECT_ID",
  "center_id": "REGISTERED_CENTER_OBJECT_ID",
  "actions": [
    {"action_id": "S0", "kind": "roundtrip"},
    {"action_id": "delete-o", "kind": "delete", "outgoing_id": "o"},
    {
      "action_id": "swap-o-i",
      "kind": "swap",
      "outgoing_id": "o",
      "incoming_id": "i",
      "outside_native_topk_confirmed": true,
      "incoming_npz": "REGISTERED_SINGLE_ROW_NPZ",
      "incoming_npz_sha256": "FULL_64_HEX_SHA256"
    }
  ]
}
```

模板已按部署 `base_dataset.py` 的完整 hash 内容登记 center=9、ego=10 两个 role-marker 检查。实际 binding 仍必须从部署模型源码登记 `forward_input_fields` 并确认模型的真实消费路径。脚本要求两个角色检查恰好各一个，并要求角色标记在有效帧与身份严格一致。

脚本中还提供 `record_repeatability_probe(...)` 接口：调用方必须提交 checkpoint/config hash、eval/无梯度/参数冻结证明，并用完全相同的输入重复调用冻结前向。接口只记录输出的精确 hash、逐项精确相等、最大绝对差和不一致数；不设置未经验证的浮点容差。若没有传入项目已登记损失回调，损失状态只写 `PENDING_REGISTERED_LOSS_BINDING`。

## 4. 未完成与后续只读门槛

本准备没有关闭以下门槛：

- 部署版 `autobot_dataset.py`、`wayformer_dataset.py`、AutoBot 模型、Wayformer 模型及其辅助文件的实际路径与完整 SHA-256。
- 两模型真正 forward 读取哪些数组、槽位位置编码如何进入模型、ego 标志的完整消费路径。
- 冻结 checkpoint、eval 配置、模型配置与 commit/hash 的一体绑定。
- 截断外 incoming `i` 的部署版预截断单行数组来源；原生 H5 只有截断后的 K 槽，不能凭 H5 伪造 incoming。
- 项目已登记的本次评估损失实现与配置。
- 任何实际 S0、delete、swap 或重复前向结果。

这些项目必须在后续获准的服务器只读核对/前向阶段完成。本目录是准备件，不是验收件。
