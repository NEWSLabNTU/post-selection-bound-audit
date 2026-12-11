# Codex 代码复审第一次（BLOCK，6 项）的修复记录 V1（2026-11-08，Claude Opus 5.5）

- **复审回执：** `CODEX_REVIEW_ATTEMPT1/RESPONSE_TEXT.md`（`8f48f42d…`）。复审者是 Codex（GPT 家族），属于已知跨家族复审，非 fresh。作者不改变判定。
- **核实：** 6 项都属实。Codex 的复现证据在 `CODEX_REVIEW_ATTEMPT1/test-evidence/`。
- **被审文件原样保留：** `REVIEWED_ATTEMPT1_FILES/`。其中 native v4 为 `3785ddcf…`，trainer v6 为 `95f0bb73…`，recorder 为 `fa1ad597…`，test 为 `4592b480…`，delivery 为 `2178f192…`。
- **修复方式：** 每项先归纳成一类问题，再按类一次修完，并用下面的自查表对照对抗用例。所有测试名都是 `TEST_RESULT_V2.txt` 中 results 的键。

## B1　真实记录器在故障时丢失故障行和快照

- **原因：** 二进制随机状态（含 NumPy 的 ndarray）放在 `detail` 里，进了 JSON；而故障行、快照和 flush 共用一个 try 块。
- **这一类问题：** 交给记录器的任何东西都必须能序列化；故障时的几项写入必须互相独立。
- **修复：**
  - 写入前的随机状态与 sampler 改放在独立的 `progress["pre_step"]` 里，**不再进入 `detail`**，只进快照。
  - `finite_json` 能处理 ndarray、NumPy 标量、张量和元组；无法识别的对象一律写成 `"<类型> repr"`。JSON 行因此不会再抛异常。
  - 故障时，故障行、故障快照和 flush 各自放在独立的 try 里。任何一项失败都记进 `recording_errors` 和 stderr，其余照常尝试，原异常照常抛出。
- **测试：**
  - `real_recorder_failure_rows_snapshots_positions`：用**真实文件记录器**依次注入 5 种故障，逐一检查落盘的故障行、`snapshot_failure.pt` 和 `recording_errors` 为空：
    - 非有限 loss；
    - 非有限梯度；
    - 更新后参数出现 NaN；
    - 更新后 AdamW 的 `step` 为 inf；
    - scheduler 抛异常。
  - `recording_errors_isolated`：写故障行时抛 OSError，快照和 flush 仍然执行，原异常被抛出。
  - `MemoryRecorder` 现在也走真实的 JSON 编码，序列化问题在内存测试里同样会暴露。

## B2　故障身份、快照所处阶段和重放状态不一致

- **这一类问题：** 每一份证据都要说清"它对应哪一刻"，能恢复的只有自洽的那一刻。
- **修复：**
  - **身份：** 诊断运行必须提供 `d0.record_ids`（生产装载器 `formal_data_load_v5` 已有，顺序与下标对齐），否则拒绝运行。每步记录和故障 detail 都写入 `record_ids`。故障 detail 在前向之前就写入 LR 和 β1；loss 一旦算出也写入，非有限时写成字符串。
  - **阶段：** detail 中的 phase 依次为：

    `pre_step_check → drawing → forward → backward → clipping → optimizer_step → optimizer_stepped → scheduler_stepped → checked → validation`

    快照的 `state_position` 由 phase 决定：
    - `before_optimizer_step`：失败发生在 optimizer step 之前，可以直接重放；
    - `during_optimizer_step`；
    - `after_optimizer_before_scheduler`；
    - `after_failing_update`。

    每步开头都会先清空 detail 和 pre_step，所以两步之间的 `check()` 失败不会沿用上一步的信息。
  - **更新后检查：** 覆盖 AdamW 中所有浮点状态张量，包括 `step`。坏值按名字和计数写入 `detail["nonfinite_after_update"]`。
  - **快照：** 故障快照中的 `rng` 与 `sampler` 都是"抽 batch 之前"的同一时刻；滚动快照取边界上的同一时刻。快照还记录模型变体（attention、head、q、max_lr）和后端设置：TF32、cudnn、确定性、MHA 快速路径，以及 SDPA 的 flash/mem_efficient/math/cudnn 开关。
  - **重放入口：** `restore_snapshot` 只接受两种快照：滚动快照，以及 `before_optimizer_step` 的故障快照。变体不一致时拒绝；后端不一致时默认拒绝，除非显式传入 `check_backend=False`。
- **测试：**
  - `real_recorder_failure_rows_snapshots_positions`：
    - loss 故障的快照经 `restore_snapshot` 恢复后，下一批正好是失败的 batch；
    - 参数故障的快照（`after_failing_update`）被拒绝；
    - scheduler 故障标为 `after_optimizer_before_scheduler`。
  - `rolling_snapshot_replay_bitwise_and_refusals`：逐位重放；Q 模型拒绝标准快照；改动 TF32 后拒绝，`check_backend=False` 时放行。
  - `post_update_parameter_and_all_adam_state_checks`：参数 NaN、`step`=inf 都被拒绝，并带出名字。

## B3　第 0 步 V0 改变了不开诊断时的执行路径

- **这一类问题：** 不开诊断时，执行路径必须与 v5 完全一致。所有诊断专用的调用都只能挂在 recorder 开关之下。
- **修复：**
  - 第 0 步 V0 只在有 recorder 时计算，计算时 fork 随机流，之后恢复 train 模式。
  - 诊断运行（`diagnostic_observation=True`）必须提供 recorder。
  - 逐行核对，挂在 recorder 下的有：pre_step 的状态复制、record_ids、每步记录、诊断、快照。不开诊断时额外执行的只剩修订条目第 3.1 节要求的更新后有限性检查，它只会让坏轨迹提前停止，不改变任何数值。
- **测试：**
  - `first_v0_access_without_recorder_at_U_over_20_and_step0_never_a_validation`：
    - 不开诊断时，V0 第一次被读取是在第 U/20 次更新之后，与 v5 一致；
    - 开诊断时，第 0 步 V0 在循环之前计算，但不进入 validations、前缀或最佳选择；
    - 诊断运行缺少 recorder 时被拒绝。
  - `v6_bitwise_v5_and_recorder_changes_nothing`：不开诊断时 `step0_V0_ADE` 为 None，结果与 v5 逐位一致。

## B4　注意力的有效行和异常步的梯度统计失真

- **这一类问题：** 统计口径必须对应真实的有效 token，异常步的梯度必须在任何改动之前读取。
- **修复：**
  - **有效行：**
    - 主 encoder：在 block 上加 pre-hook，在捕获代码把"全 padding 行"临时解封之前读取真实 padding，并按 block 的 `in_pattern_mask` 重排；
    - roadgraph：用 `map_valid`。

    query 和 key 的有效性都取自真实 token。保底行（解封的全 padding 序列、空车道的 dummy key）不再参与统计。
  - **统计范围：** logit、top-2 差、entropy（只在有效 key 上计算）、实际使用的概率在无效 key 上的质量、Q/K 的 RMS（归一化之前），都只在真实有效的 query 上计算。roadgraph 也有完整统计，结果分为 pooled 和每个头两部分。
  - **异常判定移到裁剪之前：** 裁剪拆成 `preclip`（元素检查与 FP32 总范数，与 v5 相同）和 `apply_clip`（v5 的裁剪或 FP64 回退，数值不变）。异常在两者之间判定，梯度统计在任何裁剪或缩放之前读取，并新增 `preclip_total_norm_fp64`。
- **测试：**
  - `attention_validity`：每条记录都有一条全空车道，外加一个只有部分帧有效的邻车。主 encoder 每层的有效 query 行数等于 2 × 真实有效 token 数，每个头各占一半。roadgraph 的有效行数等于 4 × 有效点数。被遮蔽的概率质量小于 1e-12。
  - `anomaly_gradients_preclip`：在不整百的第 7 步制造 FP32 溢出。所有异常行都有梯度统计；非回退步的裁剪前总范数与记录的 FP32 范数比值为 1（误差 1e-5），且出现了大于 5 的值，说明读取发生在裁剪之前；第 7 步的裁剪前范数大于 1e19，并记为回退。

## B5　门槛函数会接受不完整或非有限的 V0 曲线

- **这一类问题：** 门槛函数必须先校验自己的输入。
- **修复：** `diagnostic_gates` 先校验三件事，任何一项不合格，两道门都不通过，并写明原因：
  - V0 曲线恰好是 horizon/20 … horizon 这 20 个点，有序、无缺、无重复；
  - 每个值都是有限的 float（bool 不算）；
  - 第 0 步 V0 是有限的 float。

  中位数和警报只在完整网格上计算。比较边界保持严格。
- **测试：** `diagnostic_gate_table` 共 20 个用例，包括：
  - 只有 5 个点（分别按未完成和"声称已完成"两种情况）；
  - 末点 inf、中间 NaN；
  - 缺点、重复、乱序；
  - bool 值；
  - step-0 为 inf 或缺失；
  - 警报边界：第一个点在 3,840 不触发；恰好 3 倍不触发；4,800/5,760 只有一个点超标不触发；5,760/6,720 触发。

## B6　实际文件总量会超过字节上限

- **这一类问题：** 上限的计量口径要写明，并覆盖记录器创建的所有文件。
- **修复：**
  - `byte_cap` 定义为记录器所有文件的**峰值**磁盘占用。其中固定为截断标记预留 4,096 字节（标记不会超过这个预留），数据文件可用的上限是 `cap − 4096`。
  - 替换快照时，旧文件和 `.pending` 同时存在，所以新快照按 `used + new` 计入。
  - 超限时跳过写入并记录，不抛异常。真实的 I/O 错误会抛出，抛出前先删掉 `.pending`。
  - cap 不大于预留值时拒绝创建记录器。
- **测试：** `recorder_cap_counts_all_files_at_peak_skips_never_raise_io_errors_raise`：
  - 最终所有文件的合计不超过 cap；
  - 每次替换快照那一刻，目录合计（含 `.pending`）不超过 cap；
  - 截断标记记下了被跳过的步骤日志和快照；
  - fsync 失败时抛出 OSError，且不留下 `.pending`。

## 非阻断项的处理

- **分位数与最大值：** 分位数来自子样本，但 `max` 和 `n` 用全量计算，并用 `quantiles_subsampled` 标明是否经过子采样。
- **相对更新：** 分母改为更新前的权重范数，字段名改为 `weight_norm_before`。
- **持久化：** native v4 的说明写明只承诺 `state_dict` 的保存与加载（测试中有同一变体的重建加载），并写明 Q 的显式 dropout 在 GPU 上可能与融合路径消耗不同的随机流。

## 自查表（对抗用例，按类）

| 类别 | 用例 | 预期 | 覆盖 |
|---|---|---|---|
| 故障写入 | 前向中 loss 非有限 | 故障行与快照落盘，位置为 before | real_recorder… |
| 故障写入 | 梯度元素非有限 | 同上，并带参数名和计数 | real_recorder… |
| 故障写入 | 更新后参数为 NaN | 同上，位置为 after，重放被拒 | real_recorder… |
| 故障写入 | 更新后 Adam `step` 为 inf | 同上 | real_recorder…，post_update… |
| 故障写入 | scheduler 抛异常 | 位置为 after_optimizer_before_scheduler | real_recorder… |
| 故障写入 | 写故障行时磁盘出错 | 快照和 flush 仍执行，原异常抛出 | recording_errors_isolated |
| 序列化 | NumPy 随机状态、任意对象、NaN/inf | JSON 可写 | recorder_cap… |
| 阶段 | 两步之间的 `check()` 失败 | 不沿用上一步信息，不生成快照 | 代码：每步开头清空 |
| 阶段 | 验证阶段失败 | 标为 after，重放被拒 | `_position` 默认为 after |
| 路径 | 不开诊断 | V0 第一次读取在 U/20，结果与 v5 逐位一致 | first_v0…，v6_bitwise… |
| 路径 | 诊断运行没有 recorder 或没有 record_ids | 拒绝 | first_v0…，variant_and_recorder… |
| 口径 | 部分帧无效、空车道 | 有效行数等于真实 token 数 | attention_validity |
| 口径 | 不整百的回退步 | 有裁剪前的梯度统计 | anomaly_gradients_preclip |
| 门槛 | 缺点、重复、乱序、非有限、bool、step-0 异常 | 不通过 | diagnostic_gate_table |
| 上限 | 截断标记、替换快照的峰值 | 合计不超过 cap | recorder_cap… |
| 上限 | I/O 失败 | 抛出，且不留 `.pending` | recorder_cap… |

## 修复过程中一次失败的测试运行（原样保留）

`TEST_RESULT_V2_RUN1_FAILED.txt`：16 个测试中 15 个通过，1 个出错。

- **原因在测试的注入写法：** 我把 `scheduler.step` 设成了实例属性，它因此进入 `scheduler.state_dict()`，故障快照无法 pickle。
- **这次也验证了隔离机制：** 快照写入失败被正确隔离，stderr 显示 `diagnostic failure_snapshot could not be written`，故障行照常落盘，原异常照常抛出。
- **修复：** 注入改为替换类（`scheduler.__class__ = Raising`），不改动实例的 `__dict__`。另外补上了测试中一个记录器漏掉的 `close()`。

修复后单独重跑受影响的 3 个测试，全部通过。之后整套重跑，结果见 `TEST_RESULT_V2.txt`。

**对生产的含义：** 生产代码不会给 scheduler 加实例属性。但这说明快照内容依赖 `state_dict` 可以序列化；如果将来有人给 optimizer 或 scheduler 挂上不可序列化的属性，故障快照会写不出来，而这种失败会被记录、不会掩盖原异常。

## 文件（修复后）

SHA 见 `V6_DELIVERY_V2.md`；测试结果见 `TEST_RESULT_V2.txt`。
