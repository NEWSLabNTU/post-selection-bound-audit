# 训练器 v6 与 native 模型 v4：交付说明 V1（2026-11-08，Claude Opus 5.5）

- **依据：** `AMENDMENT_REQUEST.md` 中 2026-11-08 条目的第 3.1–3.4 节。用户原话："S2 分阶段"、"开始实现 v6"。
- **性质：** 只有本地实现和本地测试。没有连接服务器，没有修改合同或预注册，正式训练定义不变。
- **审查状态：** 尚未经过跨家族复审。部署链改造和每次服务器动作另行批准。

## 文件

| 文件 | SHA-256 | 内容 |
|---|---|---|
| `formal_native_model_v4.py` | `3785ddcf…` | v3 加上 `mask=None` 修复，以及诊断用的 `qk_rms` 注意力 |
| `formal_s6_train_v6.py` | `95f0bb73…` | v5 训练循环，加上故障现场记录和诊断统计，以及 B/L/Q 变体 |
| `formal_s6_diag_record_v1.py` | `fa1ad597…` | 诊断文件记录器，以及第 3.4 节的门槛函数 |
| `test_raw_stab_diag_wsl_v1.py` | `4592b480…` | 13 个测试 |
| `TEST_RESULT_V1.txt` | `404b1479…` | WSL 运行结果：`sf_server_cu128`、Python 3.9.25、torch 2.7.1+cu128；13/13 OK，耗时 1,973 s |

依赖的已审文件均未改动：native v3 `d4a9a698…`、trainer v5 `ef23c13b…`、trainer v2 `formal_s6_train_v2.py`、prefix v3 `0f2e4005…`，以及 `RAW_RERUN_V1/bundle` 中的 4 份经过 SHA 校验的原版源码。

## native 模型 v4

两处改动都只替换已有模块的类，不新建模块，也不抽随机数。

1. **`EncoderBlock` 的 `mask=None` 修复。** 没有传 mask 时，补一个全为 False 的 padding mask（只接受 4 维输入），再调用原样的捕获代码。现有调用都会传 mask，所以走的仍是原代码路径。
2. **`attention="qk_rms"`，只给候选 Q 用。** 6 个主 encoder 层的类换成 `QKRMSEncoderLayer`，参数和 dropout 模块不变。计算顺序：
   1. 对每个头的 Q 和 K 做非 affine 的 RMS 归一化，eps 固定为 1e-6；
   2. 乘以 1/√d_head；
   3. 加上 block 的 additive mask；
   4. softmax，然后做注意力 dropout；
   5. out_proj，然后 dropout1；
   6. 前馈部分不变（仍是 pre-norm）。

   没有可学习的温度。这一层总是走这条显式计算路径，PyTorch 推理时的融合快速路径无法绕过它。roadgraph、decoder、Fourier、state encoder 和所有 dropout 率都不变。

## 训练器 v6

- **训练定义与 v5 相同：** 种子、构造顺序与初始化、AdamW、OneCycle、batch 32、loss、裁剪与 FP64 回退、非有限即停、V0 评估节奏、最佳 checkpoint 规则、前缀回调。
- **新增的都是观测，不改变任何参数、梯度或随机流：**
  - **`ResumableBatches`：** 序列与 v2 的 `batches()` 完全相同，但状态可以保存。
  - **每步一行记录：** loss、实际 LR 与 β1、FP32 裁剪前范数、FP64 范数（只在回退步）、裁剪系数、是否回退、batch 的 D0 下标。
  - **失败现场：**
    - 梯度元素非有限时，按参数记下名字和 NaN/+inf/-inf 的个数；
    - loss 非有限时，记下它的值；
    - 都附上失败那一步的 batch。
  - **每次 optimizer step 之后：** 检查所有可训练参数和 AdamW 状态是否有限，有非有限就带名字停止。
  - **每 100 步做一次诊断：** 另外，出现异常（范数超过 100 或发生回退）时也做，但至少相隔 10 步。内容包括：
    - 跟踪张量拆成 Q/K/V 后的裁剪前梯度范数、权重范数和相对更新；
    - 全局梯度范数前 10 名；
    - AdamW 的 m 与 √v̂ 分位数，以及 √v̂ < eps 的比例；
    - 注意力统计：对当前 batch 另做一次 eval、no_grad 前向，只在这次前向里关闭快速路径，并 fork 随机流。统计有效行和有效 key 上的 logit 分位数、top-2 差、entropy、被遮蔽位置的概率质量，以及各头 Q/K 的 RMS。覆盖 6 个主 encoder 层和 roadgraph 层。
  - **第 0 步的 V0：** 只用于诊断，不进入前缀、U 或任何选择。
  - **快照：** 每 960 步保存一次滚动快照，失败时再存一次。内容包括模型、optimizer、scheduler、CPU/CUDA/NumPy/Python 的随机状态、sampler 和后端设置。失败快照记下失败前那一刻的随机状态、"抽 batch 之前"的 sampler 状态和失败的 batch，并标明模型处于失败那步更新之前还是之后。
  - **诊断变体：** 只在 `diagnostic_observation=True` 时允许。
    - B：lr 3e-4，标准注意力；
    - L：lr 1e-4，标准注意力；
    - Q：lr 3e-4，qk_rms 注意力。

    变体必须与 lr 一致，只限两个主臂。不设变体时一律用标准注意力。
- **记录器：** `steps.jsonl`、`diagnostics.jsonl`、两个快照（原子替换）。记录器**永远不会因为字节上限抛出异常**：超出时跳过这次写入，并记到 `TRUNCATED.json`。

## 测试（键名都在 `TEST_RESULT_V1.txt` 的 results 里）

| 测试 | 证明了什么 |
|---|---|
| `sampler_equals_v2_batches_and_resumes` | 500 个 batch 与 v2 完全一致；保存状态后恢复，后续 batch 也一致 |
| `v4_standard_bitwise_v3_and_qk_same_parameters_no_rng` | 两个 head 下，v4 标准版与 v3 的参数、构造后的随机状态、train 模式 loss 都逐位相同；Q 的参数与 B 相同，loss 不同 |
| `encoder_block_mask_none_fixed_masked_path_unchanged` | 不传 mask 与传全 False mask 的结果逐位相同；原 forward 不传 mask 时报 `UnboundLocalError` |
| `qk_layer` | 不做归一化的手工计算与 PyTorch 标准层的最大差为 1.9e-6。打开快速路径时，Q 层 eval 输出与手工计算的差为 0，即没有被绕过。logit 上界是 √128，实测 4.22 |
| `v6_bitwise_v5_and_recorder_changes_nothing` | 用真实模型跑 20 步：v6 与 v5 的最佳状态和全部结果逐位相同（v5 自身没有的字段除外）。v6 打开诊断（每 3 步一次，还有异常触发和滚动快照）后，结果与不打开时也逐位相同。诊断里有 6 个 encoder 层和 roadgraph 的统计，也有 Q/K/V 拆分 |
| `rolling_snapshot_replay_bitwise` | 从第 10 步的快照恢复，重放第 11–20 步：每步 loss 和最终参数都与原轨迹逐位相同（CPU） |
| `variant_rules` | 5 种不合规的变体都被拒绝 |
| `q_variant_trains_logits_bounded` | Q 跑完 20 步，loss 全部有限；6 个 encoder 层都已归一化，logit 不超过 √128；roadgraph 没有被改动 |
| `nonfinite_gradient_recorded_with_names_batch_snapshot` | 在第 3 步注入 NaN 和 +inf：记录里有参数名和计数（`in_proj_weight`，NaN 1、+inf 1）以及 32 个 batch 下标。失败快照标为"更新前"，用它的随机状态和 sampler 能复现出失败的 batch |
| `nonfinite_loss_value_recorded` | 第 2 步 loss 为 inf，记录的值是 `"inf"` |
| `post_update_parameter_and_adam_state_checks` | 参数或 `exp_avg_sq` 出现非有限值时，报错并带出名字 |
| `recorder_files_cap_never_raises` | 文件写入、非有限值转成字符串、原子替换都正常；超过上限时跳过并记录，不抛异常 |
| `diagnostic_gate_table` | 第 3.4 节门槛的 8 个用例 |

**一个附带观察：** 用随机合成数据（坐标约 30 m 量级）做初始化后，roadgraph 层的 |logit| 最大值已经到 1,299，而主 encoder 第 1 块只有 4.4。这与"roadgraph 第一层直接接收未归一化输入"的判断一致，但只是合成数据，不能作为证据。

## state encoder 的事实（第 3.1 节第 6 项，只登记不修改）

`model_state.py`（`b95184ca…`）的 `StateAttnEncoder(state_channel=8, dropout=0.5)` 中，dropout 0.5 作用在两处：

1. **训练时的随机通道遮罩：** 前 3 个通道（x、y、heading）总是可见；后 5 个通道各以 0.5 的概率作为 key 被遮掉。用的是 `torch.rand`，GPU 上消耗 CUDA 随机流。
2. **`nn.MultiheadAttention` 的注意力权重 dropout：** p = 0.5。

eval 时两者都关闭。这 8 个通道中包含继承自原版的两个瑕疵：转向角加了 rot，时间经过 int 截断。

## 部署链需要做的事（尚未实现，另行审查和批准）

1. **run 层：**
   - 把 `diagnostic_variant` 和 `diagnostic_observation` 传进 spec；
   - 创建 `DiagnosticRecorder`，传给 `train_s6(recorder=...)`；
   - 正常结束时调用 `close()`。
2. **bundle 与 boundary：** 加入 3 个新模块；calibration 计划闸门要允许诊断变体，并把它们标为不进入 U。
3. **输出上限：** 一次 raw 运行的估计如下。

   | 内容 | 估计大小 |
   |---|---|
   | `steps.jsonl` | 约 6–7 MB |
   | `diagnostics.jsonl` | 约 192 行，每行约 10–20 KB |
   | 每个快照 | 约 90 MB（模型约 30 MB，加 AdamW 状态约 60 MB） |

   所以诊断计划的输出上限需要约 256 MiB。回传集合**不含快照**，快照留在服务器上，需要时另行批准取回。
4. **耗时与显存：** 第一阶段每条 raw 需要 19,200 步。v5 约 0.17 s/步；v6 每步多了一次有限性检查和随机状态复制，每 100 步多一次诊断前向。实际开销要在服务器上量，计划的时间上限应留出余量。7,168 MiB 的显存上限对 Q 是否足够，也要在服务器上确认。

## 已知限制

- **注意力统计取自 eval 模式：** 这次前向没有 dropout，所以前面各层的激活与训练前向不同。按定义它是"dropout 之前"的统计，但不是训练那一次前向本身。
- **快照重放在 CPU 上逐位一致：** GPU 上的重放不保证逐位一致（11-07 已经观察到运行之间的不确定性）。
- **测试用的是合成数据和 CPU：** 真实数据和 GPU 上的表现，要在第一阶段才能看到。
