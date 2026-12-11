# 稳定化部署链设计 V1（实现者 Claude Opus 5.5）

- **合同：** `SF-OBS-BOUNDARY-20261026-v1`
- **预注册：** `0fa06289…`（已写入）
- **基础：** Codex 已部署过的 raw rerun 链（stage v10、supervisor v7、run v9、boundary v9、common/gate/runner v14、accept v7、remote v8、training_accept v2），以及 output_only 链（stage v11、supervisor v8、v15）
- **范围：** 本文只规定本地实现。上传、启动、回读这三个服务器动作，各自都要单独复审、单独获得用户批准。

## 1. 训练端（worker）

- **`formal_training_boundary_v10.py`**
  - 逐字核对预注册中的 `nonfinite_step_handling`、`initialization`、`updates_U`、`validation`，任何不一致都拒绝。
  - `TRAINING_FILES` 改为：boundary v10、run v10、`formal_native_model_v3.py`、`formal_s6_train_v5.py`、`formal_prefix_artifacts_v1.py`。
- **`formal_training_run_v10.py`**：调用 trainer v5，并且三个回调全部是必需的：
  - `record_rescaled` 写入 `training/gradient_norm_rescaled.jsonl`，每条事件写完都 fsync；
  - `on_validation` 由 `PrefixWriter` 写入 `training/prefix/`；
  - `on_failure` 写入 `training/prefix/failure_record.json`。
  - 输出目录在训练开始前就创建好。
  - `PrefixWriter` 的 identity 包含：attempt_id、head、q、seed、lr、updates（即 H）、interval（即 H/20）、codec checkpoint 的 SHA（raw 记为 None）、预注册 SHA。
- **产物与上限**
  - 正式产物（checkpoint.pt、provenance.json、completion.json，以及重缩放日志）沿用 `output_bytes` = 44 MiB，计算方式不变。
  - 前缀目录单独计一个上限：`prefix_storage_bytes` = 2 × 44 MiB + 1 MiB。理由是新旧两个 checkpoint 可能同时存在，再加上曲线和失败记录。这是一个新增限额，launch 的批准文本必须写明。
  - 成功时不删除前缀 checkpoint：它属于预注册要求"持久化"的内容，只保留在服务器上，不回传。
- **provenance 中写入以下内容：**
  - `prefix_curve` 的 pin；
  - 成功时，要求曲线中的 best 与结果一致，且 `checkpoint.sha256` 等于 `checkpoint.pt` 的 SHA。前提是 `torch.save` 对同一个 state 的输出逐字节一致，这一点由测试验证；
  - `rescaled_log` 的 pin（无事件时为 None）、`ordinary_clip_count`、`scheduler_horizon`。

## 2. 校验模块 `stabilization_artifacts_v1.py`

替代原来的 `raw_rerun_artifacts_v1` 和 `output_only_artifacts_v1`，按 stage 参数区分 head：

- **`validate_rescaled_log`：** 事件格式必须为 update、`total_gradient_norm_fp32` = "+inf"、有限且大于 0 的 FP64 范数、0 < coefficient ≤ 1、top-10 按范数降序。事件数与 provenance 记录一致，并且与 provenance 中的完整事件列表逐条相等。
- **`validate_curve`：** 有 20 个验证点；best 取最早出现的最小值；head、q、seed、lr 与 spec 一致。
- **`validate_prefix_success`：** 前缀曲线与 provenance 中的 validations 相等，best 一致，checkpoint SHA 等于产物 SHA，identity 与 spec 一致。
- **`validate_prefix_failure`：** 用于失败回读。曲线按 `read_prefix` 的规则检查节奏，failure_record 结构合法。不检查 checkpoint 的字节，因为它不回传。

## 3. Stage 与计划门禁

- **`formal_a4_calibration_plan_gate_v6.py`：** 把 phase plan 中的预注册 pin 还原为历史值后，SHA 必须与历史 native phase 完全一致。也就是说，除了这个 pin，其他内容都不能变。
- **`a4_remote_stage_v12.py`：** 合并 v10（raw）和 v11（output_only），由 stage 参数决定走哪个分支；只认新预注册 `0fa06289…`。codec-1 前驱仍然必须引用旧预注册 `d9d617a7…`。
- **`formal_calibration_run_v9.py`：** 改为导入 run v10 和 boundary v10。

## 4. 远端 supervisor、readback 与验收

- **supervisor v9：** 成功验收时，核对正式产物、重缩放日志和前缀曲线是否一致。
- **remote v10：** 当 readback 的结果为 FAILED、CHILD_HARD_KILLED 或 WATCHDOG_KILLED 时，回传以下可选原始字节：重缩放日志、`prefix/prefix_curve.json`、`prefix/failure_record.json`，三者都有上限。前缀 checkpoint 不回传，只回传曲线里记录的 SHA。
- **accept v9 与 training_accept v4：** 放行上述可选文件，按第 2 节的规则校验；失败时标注 `FAILURE_PREFIX_EVIDENCE`。
- **watchdog 提前退出：** 本版**不**改。等完整前缀落地之后单独提出，避免一次改动面过大。

## 5. 动作链（common、gate、runner v16）

- 新的条目名：`a4_raw_bundle_20261108_v1`、`a4_raw_task_20261108_v1`、`a4_raw_readback_20261108_v1`，以及对应的 output_only 三个条目。
- 新的读取范围原文：读取重缩放日志、前缀曲线和失败记录，作为可选原始证据。
- 新增限额字段 `prefix_storage_bytes`。

## 6. 测试

- **CPU 合成测试：** 覆盖 worker 全流程，包括成功、中途失败、溢出后失败三种情况。
- **本地 preflight：** 真实 stage v12，两种 stage 都要跑。
- **policy 副本 + 注入 SSH Popen：** 覆盖 upload、launch、readback（成功与失败）。
- **对抗用例：** 篡改前缀、篡改日志、预注册不一致、上限超出。

全部通过后，先自查，再送跨家族复审。
