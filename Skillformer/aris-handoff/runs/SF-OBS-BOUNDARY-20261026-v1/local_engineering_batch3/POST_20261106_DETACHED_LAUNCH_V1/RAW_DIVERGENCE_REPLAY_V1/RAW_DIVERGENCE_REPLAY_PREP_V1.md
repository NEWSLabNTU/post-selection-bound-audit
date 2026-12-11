# 诊断 raw 发散记录与 CPU batch 重放 · Claude 复审 V1

**本地重放 PASS。** 第 14,676 步的 32 个 D0 record_id 与 `nonfinite.json` 逐项、按原顺序完全一致。比较以有序数组的规范 JSON 字节计算，两个 SHA-256 均为 `19d176e7b679c78a1545c29fa01df903920536a97aa26e261b3e0bdd76b82c8f`。

## 证据和执行边界

- `a4_raw_diag_readback_20261107_v1` 单次回读登记 `READBACK_PASS`，目标 `a4_raw_diag_task_20261106_v2` 的终态认证为 `FAILED`，child exit 2。进程扫描命中 0、不可读 0、未知 0、排除 3。watchdog 为 `NOT_NEEDED`。目标已 reconcile 为 `RELEASED`，保留原 launch 记录和 `read2-final-20261105-hold`。
- 原始证据、双侧时间和尺寸见 `../DIAG_READBACK_EXECUTION_V1/ACCEPTANCE_V1.json`，SHA-256 `b56fc19ace72e8d51dd77e1a06729b0e20da7d12e4daa1f27a0eb2cc39a58f60`。reconcile 审计 SHA-256 `0590003b97ff30c4404cec3bd4e768dd84e4ff674dec75a3fb77eab4959523c2`。
- 回读后只在本机 WSL 执行。指定 conda Python 3.9.25，Torch 2.7.1+cu128，CPU 单线程。代码和四份模型源逐一按已执行 launch plan 固定的 SHA 校验。读取本地 provenance 的 ID 列表，不加载 D0 数组、训练权重或 `last_validation_state.pt`。训练源码未改动。

## 重放方法

1. 从目标固定训练请求核对 `seed=1001`、`q=full`、`head=raw_waypoint`。用生产 `native_types` 和 `SceneModel` 在 CPU 上构建同一初始化路径，并按原代码构建 AdamW 和 OneCycleLR。未执行优化器更新。
2. 用一个合成 CPU 样本调用生产 `measure_flops`，核对 `fork_rng` 前后 CPU RNG 字节完全一致。样本数仅用于核对 RNG 恢复；实际训练的 FLOPs 探针用 32 条。进入 `batches` 的 RNG SHA-256 与构建模型后的 SHA-256 一致，均为 `e79fb7d250d244f53eba6ba8cc614d495195024e66a5c03919d0c1daa4e47a36`。
3. 使用生产 `batches(60830, 32)` 从第 1 步消耗 CPU 生成器，每个 epoch 一次 `torch.randperm`，跨 epoch 保留不足一个 batch 的尾部。取第 14,401–14,676 步，共 276 个 batch。索引为零基，未重排。
4. 按 codec-1 provenance（SHA-256 `972446cbc17729f6187cbca5e76e32ab53129cbe39b001b70586d758ae9a054d`）的 `record_ids["D0"]` 加载顺序映射。D0 inputs 与 targets 的 manifest SHA 均与诊断 raw 请求一致。第 14,676 步验证了该 batch 的顺序。其余 batch 为同一确定性流的输出。

## 已记录时间序列

`RAW_DIVERGENCE_PROGRESS_V1.csv` 保留全部 162 条事件的顺序和原数值，包括 146 条每 100 步的更新、15 条每 960 步的验证、1 条非有限梯度事件。同一步若有更新和验证，两条都保留。未记录的步不补值，V0 ADE 仅在验证行给出。以下为日志中首次严格超过阈值的观测。

| 裁剪前梯度范数阈值 | 步数 | 观测范数 | Loss | 学习率 |
|---|---:|---:|---:|---:|
| 10 | 1,700 | 10.629239082336426 | 0.20542645454406738 | 6.954545537842259e-05 |
| 100 | 12,300 | 1,681.3192138671875 | 0.17571336030960083 | 0.00015630994804174668 |
| 1e4 | 13,300 | 166,937,952 | 1.1757327318191528 | 0.00012142525734819307 |

第 14,676 步的 loss 为 3.3468029499053955，学习率为 7.634089539508683e-05，裁剪前范数为 `inf`。同一份 `nonfinite.json` 的逐参数非有限列表为空。最后一次已记录 V0 ADE 为第 14,400 步的 0.4091732623112451，最低已记录值为第 8,640 步的 0.30094458152506864。诊断结果不用于 U。

## 可复核文件

| 文件 | SHA-256 |
|---|---|
| `replay_raw_divergence_v1.py` | `fd8869331c191a833ffa080580c7b7e159ac888ecefc12ff7884645f8f2afacc` |
| `REPLAY_SUMMARY_V1.json` | `9cd8f925d8baf89b9bde8ea56570cc4a7162ba9dd47437456f2310b95b38af11` |
| `D0_BATCH_REPLAY_14401_14676_V1.jsonl`（276 行） | `af58078f32164c24dcd10ee7d8d88a0261c435d2a813ed76b0cdbd7aaf8a849b` |
| `RAW_DIVERGENCE_PROGRESS_V1.csv`（162 条事件） | `f5bb189147a4600c27650cf6baf29ab03b17ddb9064328d487abfe411820df2d` |

请核对数据身份、CPU 初始化与 RNG 轨迹、末批顺序，以及阈值是否按原始观测而非插值计算。请记录 PASS 或 BLOCK、blocking 与 non-blocking、审查者身份、模型家族和会话是否 fresh。
