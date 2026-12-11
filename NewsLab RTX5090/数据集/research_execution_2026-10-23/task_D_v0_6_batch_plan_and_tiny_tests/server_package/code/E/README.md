# Task E v0.10：双批次单次 `load_data` 读取验收

状态：**接口已在本地自测通过；两个模型的服务器真实测试均未运行。**

本版本绑定且只绑定 D v0.5 的 `tiny_test_batches.json`（SHA256 `0d5ae773...b096`）：tiny01 有 42 个目标，tiny02 有 36 个目标，合计 78 个目标；四个锚点各含一个 `ego`。

## 唯一运行接口

每个模型恰好执行一条 runner 命令，不再接收 `--batch-id`：

```text
run_load_data_read_acceptance.py --plan PLAN --model autobot --output-json RESULT
run_load_data_read_acceptance.py --plan PLAN --model wayformer --output-json RESULT
```

每条命令只创建一次 `BaseDataset`，由一次 `BaseDataset.__init__ -> load_data` 同时接收：

```text
train_data_path = [isolated-tiny-01 目录, isolated-tiny-02 目录]
starting_frame  = [0, 0]
max_data_num    = [42, 36]
```

tiny01 目录内是两条固定场景、42 个目标；tiny02 目录内是两条固定场景、36 个目标。一次 load 后 `data_loaded` 必须恰好为 78，否则 runner 失败。`max_data_num` 可以更大但不可小于 `[42,36]`；模板使用精确值。worker 显式为 1。cache 根目录必须全新，存在即停，不复用、不删除。

## 身份检查

inspector 同样不接收 `--batch-id`。它从实际 H5 record 读取内部 `scenario_id` 和 `center_objects_id`，再由预先填写的显式映射获得：

- `scenario_id -> (test_batch_id, recording_id, actual_anchor_timestamp_us, metadata.sdc_id)`；
- D 固定文件中的锚点 -> 该场景完整 `eligible_vehicle_track_ids_json`。

检查必须同时满足：

- 全体 `(recording_id, actual_anchor_timestamp_us, target_id)` 多重集与固定预期 78 条完全相等；
- 只按显式 scenario 映射归批，tiny01 为 42、tiny02 为 36；
- 四个字面值 `ego` 分别精确替换为各场景的 `metadata.sdc_id`；
- 未知、重复或多义 `scenario_id`，以及缺失、替换或重复目标均失败。

不得用 loader key、H5 路径或文件名推断批次或身份。expected 只从 D 固定文件生成，不受实际记录或 `max_data_num` 截断结果影响；不得把两个独立批次结果离线相加冒充本验收。

## 本地自测

- D 固定文件与 A 冻结目标列表闭合：`PASS`。
- 计划结构：AutoBot 一次调用、Wayformer 一次调用，每次同时输入两个目录：`PASS`。
- 合成两个目录、四个场景、78 个 record：全体 78、分批 42/36、四个精确 sdc_id：`PASS`。
- 未知 scenario：按预期 `FAIL`。
- 缺一条、重复一条、总数不变但替换身份：均按预期 `FAIL`。
- runner/inspector CLI 均无 `--batch-id`；两模型合并报告校验器：`PASS`。
- 显式 worker 补丁对固定源码：`PASS`。

## D 执行边界

D 是唯一真实测试执行方。任何服务器操作前先运行 `nvidia-smi`，只写新的 `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10`；CPU 单进程、内部线程 1、worker 1。D 应先从四个实际场景 metadata 填入精确 `sdc_id` 并将模板具体化，然后按上述两条模型命令执行，再对每个模型运行一次合并 inspector 和一次两模型比较。

禁止写生产账本、解除生产 `HELD`、启动生产转换或训练、停止生产调度器、删除任何 H5。Optimizer/LR 预算不是本读取验收的前置。
