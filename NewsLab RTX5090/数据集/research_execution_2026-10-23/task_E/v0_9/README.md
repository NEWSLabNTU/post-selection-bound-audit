# Task E v0.9：修正后的原生 `load_data` 读取验收准备

状态：**本机实现与合成反例通过；两个服务器隔离极小批次尚未运行。**

本包只准备读取路径验收，不写生产账本、不解除生产 `HELD`、不启动生产转换/训练，也不删除或复用任何既有 H5。服务器真实测试只能由 D 在新的隔离目录中串行执行。

Optimizer/LR 预算不属于这两个读取验收测试的前置条件，本包不等待也不推断该预算。

## 固定源码核对

核对对象为 UniTraj commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476` 的 `unitraj/datasets/base_dataset.py`。既有本机证据登记的 CRLF 文件 SHA256 为 `baddda02...69b24`；同一 commit 的 LF 内容为 `dbb15c61...1907`，换行归一化后完全对应。

真实 `BaseDataset.load_data()`：

- 遍历 `data_path` 列表；逐目录读取 `starting_frame[cnt]` 和 `max_data_num[cnt]`。
- 以输入目录末级名作为 `dataset_name`，以倒数第二级为 `phase`；cache 为 `cache_path/dataset_name/phase`。
- H5 group/sample key 只以 `dataset_name` 开头，随后 `self.data_loaded.update(file_list)`；不同输入目录末级同名可能静默覆盖。
- cache 已存在且 `overwrite_cache=false` 时跳过创建；为 true 时调用 `rmtree`。本验收两者都不允许，runner 要求整个 cache 根目录事先不存在。
- `max_data_num` 是逐输入目录的 H5 目标记录截断，并且训练路径在完整 cache 创建后才截断。
- 场景异常会警告并跳过，所以总数和三元身份都必须另行验收。
- 原实现将池大小硬编码为 `os.cpu_count()//2`。补丁新增显式 `load_data_workers`，测试必须为 1；线程环境变量不代替此参数。

补丁仅改该 worker 读取与正整数校验。`test_patch_contract.py` 已对固定源码验证唯一替换、语法和 LF/CRLF 补丁后哈希。

## 两个极小批次

唯一微测输入是 D v0.5 的固定文件 `task_D_v0_5_batch_plan/outputs/tiny_test_batches.json`，SHA256 `0d5ae773...b096`。E 不再选择自己的锚点，也不从锚点数推断目标数。该文件携带来自 A 锁定名单的完整 `eligible_vehicle_track_ids_json`：

- `isolated-tiny-01`：两个锚点按文件顺序分别 7、35 个目标；每模型合计 42。
- `isolated-tiny-02`：两个锚点按文件顺序分别 29、7 个目标；每模型合计 36。
- 两批的每个锚点都包含一个 `ego`；运行前必须用各场景真实 `metadata.sdc_id` 精确替换。

每批均由 AutoBot、Wayformer 串行走一次真实 `BaseDataset.__init__ → load_data → __getitem__`；一次初始化同时接收两个目录，未拆成两个单目录调用。四次读取分别使用全新 cache 根目录。`starting_frame=[0,0]`；`max_data_num` 必须分别为 `[7,35]`、`[29,7]`，从而不截掉固定目标；`load_data_workers=1`。两个模型沿用 E 已验收的 21/60 帧、车辆资格、mask、map 和 padding 配置。

模板带 `replace_before_run=true`，未填写隔离源码、实际 `metadata.sdc_id` 和实际路径前，runner 会拒绝运行。D 必须从每个场景的 `metadata.sdc_id` 精确填写映射；固定 D 文件中携带的字面量 `ego` 只允许由该值替换，其余 target ID 必须逐字相等。

## 身份验收

`scripts/inspect_native_h5.py` 复用 v0.1 的只读 H5 layout/文件检查，并把验收身份提升为：

`(recording_id, actual_anchor_timestamp_us, target_id)`

H5 的 `scenario_id` 必须经显式 mapping 对应锚点；`center_objects_id` 是 target ID。native group key 和 loader 内部序号不参与身份判断。缺失、额外、重复、未映射 scenario 均失败；只对上总数不能通过。

运行时 expected 只从固定 D 文件携带的完整 target ID 列表生成；实际来自 H5。`max_data_num` 和配置中的 declared count 不参与 expected 生成，因此相同错误截断不能让 expected/actual 同时缩小而误通过。静态测试另将 D 的四个锚点、逐锚点目标数和完整 ID 列表逐项回查 A 的锁定 2 秒名单。

本机合成反例结果：

| case | expected |
|---|---|
| normal match | PASS |
| missing one | FAIL，报告 missing |
| duplicate one | FAIL，报告 duplicate/unexpected |
| same total, replaced identity | FAIL，同时报告 missing 和 unexpected |

四份真实模型/批次报告完成后，`verify_two_batch_union.py` 要求每批两模型预期集合一致、各自实际完全匹配，并要求两批联合的 AutoBot/Wayformer 预期及实际三元集合严格相同。

## D 执行顺序

1. 任何服务器动作前执行并保存 `nvidia-smi`；GPU 不使用。
2. 在计划指定的全新隔离根创建输入和隔离源码副本；不得改生产源码或已有 cache。
3. 对隔离源码应用 `patches/base_dataset_explicit_workers.patch`，核对 commit 和补丁后 SHA256。
4. 按登记哈希复制 D v0.5 的唯一 `tiny_test_batches.json` 到隔离输入；按其中四个固定身份生成两个一场景目录/批次，并以真实场景 metadata 填写 mapping。目录若已存在即拒绝，不删除、不复用。
5. 将计划复制为 `read_acceptance_plan.actual.json`，仅替换实际隔离路径并设 `replace_before_run=false`；保存其哈希。
6. 按 `isolated-tiny-01 AutoBot -> isolated-tiny-01 Wayformer -> isolated-tiny-02 AutoBot -> isolated-tiny-02 Wayformer` 串行运行 `run_load_data_read_acceptance.py`。每次保存 stdout/stderr；警告跳过必须进入报告。
7. 每次用 `inspect_native_h5.py` 生成 JSON 和 identities CSV；四次必须各自 PASS。
8. 用 `verify_two_batch_union.py` 生成联合报告；必须 PASS。保留全部 cache/H5，不删除。

升档只在批次边界由主协调会话审阅机器可读结果后确认，D 不自行升档；没有确认就保持单进程/worker=1。当前授权在两个隔离批次后结束，不得据此开始小首批或生产写入。

## 当前测试状态

- worker patch contract：`PASS`
- 计划/选择静态校验：`PASS`
- 身份检查器正常及三种反例：`PASS`
- 真实 isolated-tiny-01 AutoBot/Wayformer（42/42）：`NOT_RUN`
- 真实 isolated-tiny-02 AutoBot/Wayformer（36/36）：`NOT_RUN`
- 两批联合验收：`NOT_RUN`

