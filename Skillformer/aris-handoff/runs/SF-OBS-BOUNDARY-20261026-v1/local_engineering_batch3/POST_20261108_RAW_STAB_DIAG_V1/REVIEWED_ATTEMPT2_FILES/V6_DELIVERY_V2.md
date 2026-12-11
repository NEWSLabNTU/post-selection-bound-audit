# 训练器 v6 与 native 模型 v4：交付说明 V2（2026-11-08，Claude Opus 5.5）

V1（`2178f192…`）是第一次复审的对象，原样保留在 `REVIEWED_ATTEMPT1_FILES/`。本版是修复 6 项阻断后的状态，逐项说明见 `REVIEW1_FIXES_V1.md`。

- **依据：** `AMENDMENT_REQUEST.md` 中 2026-11-08 条目的第 3.1–3.4 节。用户原话："S2 分阶段"、"开始实现 v6"。
- **性质：** 只有本地实现和本地测试。没有连接服务器，没有修改合同或预注册，正式训练定义不变。
- **测试：** WSL `sf_server_cu128`，Python 3.9.25，torch 2.7.1+cu128；整套 16 个测试的结果见 `TEST_RESULT_V2.txt`。

## 文件与 SHA-256

由 `write_codex_review_request_v2.py` 生成的清单（`CODEX_REVIEW_ATTEMPT2/REQUEST_RECORD.json`）为准，包括：

- `formal_native_model_v4.py`
- `formal_s6_train_v6.py`
- `formal_s6_diag_record_v1.py`
- `test_raw_stab_diag_wsl_v1.py`
- `TEST_RESULT_V2.txt`
- `REVIEW1_FIXES_V1.md`

依赖的已审文件未改动：native v3 `d4a9a698…`、trainer v5 `ef23c13b…`、`formal_s6_train_v2.py`、prefix v3 `0f2e4005…`，以及 `RAW_RERUN_V1/bundle` 中的 4 份经过 SHA 校验的原版源码。

## native 模型 v4（只改了说明文字）

- **`mask=None` 修复：** 不变。
- **候选 Q 用的 `qk_rms` 注意力：** 不变。
- **类替换：** 不新建模块，不抽随机数。
- **新增说明：**
  - 只承诺 `state_dict` 的保存与加载；
  - Q 的显式 dropout 在 GPU 上可能与融合路径消耗不同的随机流。

## 训练器 v6（修订 2）

训练定义与 v5 相同。所有诊断都只在传入 `recorder` 时启用，`recorder` 就是诊断开关。不开诊断时额外执行的只有修订条目第 3.1 节要求的更新后有限性检查（覆盖全部参数和全部 AdamW 浮点状态）。这项检查只会让坏轨迹提前停止，不改变任何数值。

- **前置条件：**
  - 诊断运行必须提供 recorder；
  - recorder 需要 `d0.record_ids`（生产装载器已有，顺序与下标对齐）。
- **第 0 步 V0：** 只在诊断路径上计算，计算时 fork 随机流；它不是 validation，不进入前缀或最佳选择。
- **每步记录：**
  - loss、LR、β1；
  - FP32 裁剪前范数，回退步另记 FP64 范数；
  - 裁剪系数、是否回退；
  - batch 的下标与 record_ids。
- **故障 detail（可写入 JSON）：**
  - update、phase、batch、record_ids、LR、β1、loss；
  - 非有限梯度：每个参数的计数；
  - 更新后非有限：参数与 AdamW 状态的计数。

  随机状态不在 detail 里，只进快照。
- **诊断：**
  - **触发：** 每 `diag_every` 步一次；异常时也触发，异常在裁剪之前判定，至少相隔 `anomaly_gap` 步。
  - **梯度：** 在任何裁剪或缩放之前读取：裁剪前总范数（FP64）、全局前 10 名、跟踪张量（Q/K/V 拆分）。
  - **参数与 AdamW：** 相对更新为 ‖Δ‖/‖w_before‖；AdamW 的 m、√v̂ 与 eps 主导比例。
  - **注意力：** 只统计真实有效的 query 和 key，包括 logit、top-2 差、有效 key 上的 entropy、实际概率在无效 key 上的质量、归一化前的 Q/K RMS。主 encoder 的有效性取自 block 在解封之前的 padding，roadgraph 取自 `map_valid`。结果分 pooled 与每个头两部分。
  - **分位数：** 来自确定性的子样本，`max` 与 `n` 用全量计算。
- **快照：**
  - 滚动快照取边界上的同一时刻；故障快照的 RNG 与 sampler 都是"抽 batch 之前"的同一时刻。
  - 快照中记录 `state_position`、模型变体，以及后端设置（TF32、cudnn、确定性、MHA 快速路径、SDPA 各开关）。
  - `restore_snapshot` 只接受滚动快照和 `before_optimizer_step` 的故障快照。变体不一致时拒绝；后端不一致时默认拒绝。
- **故障写入：** 故障行、故障快照和 flush 各自独立执行，失败记入 `recording_errors`，原异常照常抛出。
- **诊断变体：** 只在诊断模式下允许。
  - B：3e-4，标准注意力；
  - L：1e-4，标准注意力；
  - Q：3e-4，qk_rms。

## 记录器（修订 2）

- **`byte_cap` 的含义：** 记录器所有文件的峰值磁盘占用。
  - 为截断标记预留 4,096 字节；
  - 替换快照时，旧文件与 `.pending` 同时计入；
  - 超限时跳过写入并记录，不抛异常；
  - 真实的 I/O 错误会抛出，抛出前先删掉 `.pending`。
- **JSON 可写性：** 任何内容都能写入 JSON：ndarray、NumPy 标量、张量、元组；不认识的对象一律写成 `"<类型> repr"`。
- **`diagnostic_gates` 的输入校验：** 先校验完整、有序、有限的 20 点 V0 网格，以及有限的第 0 步 V0，再判定两道门。

## 测试（键名都在 `TEST_RESULT_V2.txt` 的 results 里）

| 测试 | 证明了什么 |
|---|---|
| `sampler_equals_v2_batches_and_resumes` | 序列与 v2 相同，保存后可以恢复 |
| `v4_standard_bitwise_v3_and_qk_same_parameters_no_rng` | v4 标准版与 v3 逐位相同；Q 的参数与标准版相同；同一变体能通过 `state_dict` 重建加载 |
| `encoder_block_mask_none_fixed_masked_path_unchanged` | `mask=None` 修复；传 mask 的路径不变 |
| `qk_layer` | 手工计算与 PyTorch 的差为 1.9e-6；打开快速路径也不会绕过 QK 层；logit 不超过 √128 |
| `v6_bitwise_v5_and_recorder_changes_nothing` | 不开诊断时与 v5 逐位相同（第 0 步为 None）；开诊断时也逐位相同；每步记录带 record_ids |
| `first_v0_access_without_recorder_at_U_over_20_and_step0_never_a_validation` | 第 0 步 V0 只在诊断路径上计算 |
| `rolling_snapshot_replay_bitwise_and_refusals` | 逐位重放；变体或后端不一致时拒绝 |
| `variant_and_recorder_preconditions` | 不合规的变体被拒绝；缺少 record_ids 时被拒绝 |
| `q_variant_trains_logits_bounded` | Q 能训练，logit 有界 |
| `attention_validity` | 有效行数与真实 token 数完全相等（含空车道、部分帧无效的邻车） |
| `anomaly_gradients_preclip` | 不整百的回退步上，梯度在裁剪之前读取 |
| `real_recorder_failure_rows_snapshots_positions` | 真实文件记录器在 5 种故障下都把故障行和快照写到盘上，位置标记正确；能重放的快照可以恢复，不能重放的被拒绝 |
| `recording_errors_isolated` | 故障行写入失败时，快照和 flush 仍然执行，原异常被抛出 |
| `post_update_parameter_and_all_adam_state_checks` | 参数 NaN 与 AdamW `step` 为 inf 都被拒绝 |
| `recorder_cap_counts_all_files_at_peak_skips_never_raise_io_errors_raise` | 所有文件合计及替换快照时的峰值都不超过 cap；超限只跳过不抛异常；I/O 错误会抛出 |
| `diagnostic_gate_table` | 20 个门槛用例 |

## state encoder 的事实（只登记，不修改）

`StateAttnEncoder(state_channel=8, dropout=0.5)` 中，dropout 0.5 作用在两处：

- 训练时，后 5 个状态通道各以 0.5 的概率作为 key 被遮掉（`torch.rand`）；
- 注意力权重的 dropout 为 0.5。

eval 时两者都关闭。

## 部署链需要做的事（尚未实现，另行审查和批准）

1. **run 层：**
   - 传入 `diagnostic_variant` 与 `diagnostic_observation`；
   - 用装载器的 `d0`（自带 `record_ids`）创建 `DiagnosticRecorder(root, byte_cap)`；
   - 结束时调用 `close()`。
2. **bundle 与闸门：** 加入新模块；闸门允许诊断变体，并把它们标为不进入 U。
3. **输出上限：** 约 256 MiB，按记录器的峰值口径计算，两个快照各约 90 MB。回传集合不含快照。
4. **耗时与显存：** 都要在服务器上实测，计划的时间上限要留出余量。

## 已知限制

- **注意力统计：** 来自 eval 模式下的另一次前向。按定义它是"dropout 之前"的统计，但不是训练那一次前向本身。
- **重放：** 在 CPU 上逐位一致；GPU 上的重放不保证逐位一致。
- **测试数据：** 用的是合成数据和 CPU。
