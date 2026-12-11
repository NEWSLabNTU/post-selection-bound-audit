# Raw 诊断版 B · 交 Claude 复审

请审查本地诊断版的数值等价性、异常证据和下一次独立授权所需的接线。请记录审查者、模型家族、会话是否 fresh 和 blocking / non-blocking 项。

## 两个新文件

- `formal_s6_train_v3.py` · SHA-256 `f08502e4a232ec397a337a78e5e3aae08cc8bfaeea48c5e4442da4a219189058`。沿用 v2 的 seed、批次流、FLOPs 路径、AdamW、OneCycle、验证公式、checkpoint 选择和训练产物。每 100 步和每次验证向 `progress/progress.jsonl` 追加记录并 flush，包含 step、loss、裁剪前范数、使用的 lr 和验证 ADE（适用时）。
- `formal_training_run_v6.py` · SHA-256 `a9bb62055cff1b1dfa620a157f2704f4d17b0f5fddbaa1a94767b6133f5ad5bc`。仅作为将来独立批准的 raw A4 worker，沿用已存在的角色加载、GPU 检查及验收函数，把观察文件写到 task 根下的 `progress/`。未授权 scope 在数值导入和数据加载前拒绝。现有 gate 和静态包未接入，文件的直接入口拒绝执行。

范数记录使用 `clip_grad_norm_(…, error_if_nonfinite=False)` 的返回值。裁剪前另用同一套总范数归约探测失败，因为用非有限范数做原位裁剪可能污染原本健康的梯度。探测失败时，先采集真实非有限梯度对应的参数名及其权重绝对值峰值。若 clip 返回非有限，写入并同步 `nonfinite.json`，flush 失败进度行，然后抛出与当前 PyTorch v2 路径完全相同的 RuntimeError，optimizer 不迈步。有限梯度元素但总范数溢出时，参数名单为空。另在 loss 或验证度量非有限时保存对应 batch 的 record_id，保留原异常。

每次成功验证后，把 step、模型和优化器状态写到同目录独占临时文件，flush/fsync 后原子替换 `last_validation_state.pt`。旧状态在新文件成功写成前保留。快照供离线定位使用。它没有记录 RNG 游标或 batch 流游标，单凭快照无法保证后续逐位重放。

## 本地测试

- 本机 WSL、CPU、torch 2.7.1+cu128、seed 1001。真实 raw SceneModel 和原版 / 诊断版训练入口各执行 50 步，训练合成夹具 batch 1，沿用 H=19,200 的 OneCycle 配置。测试在更新 50 后停止，逐步核对 FP32 loss 位表示以及所有参数和 AdamW 状态的字节指纹。50 步全部一致。
- 独立小模型合成夹具跑完整个 120 步测试循环，核对第 100 步进度、20 个验证进度和最后原子快照（step 120），并读取快照检查模型和优化器状态。
- 注入非有限梯度、有限梯度元素导致范数溢出、非有限 loss、非有限验证，四项原版和诊断版异常类型和文本完全一致。诊断证据分别包含正确的 batch record_id 和故障阶段，梯度注入只归因于受影响参数。
- 测试为 `test_raw_diagnostics_v1.py`。结果 `test-evidence/RAW_DIAGNOSTICS_B_V1/SUMMARY.json` 的 SHA-256 为 `242846b9697455279bc0d9b46bb49edca840705db4d96104c2432731cb545d9d`。

CPU 测试验证观察路径的数值等价性。真实服务器上的每步额外范数读取、验证快照 I/O 和存储占用尚未实测。按 7.63M FP32 参数估算，模型与 AdamW 两组矩约 91.6 MB，原子更替峰值可能同时容纳两份。部署需另外评审模块闭包、磁盘和回传边界，再由用户审批。现有 v5/v2、真实 policy、科学参数和失败证据保留，hold 仍有效，U 未冻结。
