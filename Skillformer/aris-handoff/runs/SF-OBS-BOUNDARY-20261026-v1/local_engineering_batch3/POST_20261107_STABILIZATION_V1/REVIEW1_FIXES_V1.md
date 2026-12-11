# 第一次跨家族复审（gpt-6-astra，xhigh）的处理记录

- 复审：`API_REVIEW_ATTEMPT1/RESPONSE_TEXT.md`（`2675c51e…`），结论"暂不可部署"，共 4 项 blocking。
- 实现与处理：Claude Opus 5.5。每条意见都先核实属实再修复，没有降低任何判定标准。

## Blocking

1. **前缀两文件提交不是原子的（属实，已修）。**
   - 每个新的最佳 checkpoint 改用按更新步命名的文件（`prefix_best_checkpoint_u<step>.pt`），不再覆盖已提交曲线所指向的那个文件。
   - 新 checkpoint 落盘完成后，才原子替换曲线。旧 checkpoint 只在新曲线提交之后才删除。
   - `read_prefix` 改为按曲线中记录的文件名读取。
   - 测试：在"checkpoint 已写、曲线未写"之间注入中断，上一份前缀仍能正常读取；未改善时的记录、之后的再次改善，都只保留一个 checkpoint。
2. **初始化重设 CUDA 随机状态（属实，已修）。**
   - 改为 `torch.default_generator.manual_seed`，只设置 CPU 生成器。
   - 测试：拦截 `torch.cuda.manual_seed(_all)`，调用 0 次；CPU 随机状态前后一致。在 GPU 上的验证待获批后进行。
3. **前缀认证与部署接线缺失（本地部分已补，部署部分待下一阶段）。**
   - `PrefixWriter` 要求 identity 写明 `updates` 和 `interval`，写入时检查验证节奏无缺点、无重复。
   - `read_prefix` 可以按预期 identity 核对，并检查节奏和视界。
   - 新增 `candidate_u`，实现登记的 U 规则：两臂都有完整前缀才检查；不插值；负改善会被标记；视界或节奏不符则拒绝。
   - 接入 boundary、run、stage、supervisor、readback，以及把回调设为必需，属于部署阶段，在复审通过、预注册写入之后另行交付，部署前同样复审。
4. **披露与失败记账不全（属实，已修）。**
   - 每步额外记录 `beta1_used`。
   - 结果中增加 `scheduler_horizon` 和 `ordinary_clip_count`，即有限范数且大于 5 的步数。
   - 新增 `on_failure` 回调，记录最后的进度：已完成的更新数、loss/LR/β1 序列、验证、事件计数和耗时。`PrefixWriter.record_failure` 把它单独写成 `failure_record.json`，不混入前缀。
   - 测试：中途失败后，failure 记录中的已完成步数 ≥ 最后一个验证点，loss 条数等于已完成步数。

## Non-blocking

1. **docstring 已更正。** 使用 native v3 时，因为多抽取了一次初始化种子，batch 顺序与 v4 不同。逐位一致只在同一模型下成立。
2. **`cap_bytes` 的含义已写明。** 它只限制单个 checkpoint；替换过程中会短暂同时存在两个 checkpoint，需要计入存储预算。
3. **证据范围。** 外部审查说得对，这些测试证明的是"v2 加上原版初始化规则和新的初始化顺序"，不是原版 Lightning 入口的逐位复现。这一点保持披露。

## 测试

在 WSL 中用服务器同款 conda Python 3.9.25、torch 2.7.1+cu128 运行，12 项全部 PASS（原 8 项 + 新增 4 项）。证据文件 `test-evidence/WSL_STABILIZATION_TESTS_V2.json`，SHA-256 `6bb0053d…`。

## 文件新 SHA

| 文件 | SHA-256 |
|---|---|
| `formal_native_model_v3.py` | `d4a9a698…` |
| `formal_s6_train_v5.py` | `832dace3…` |
| `formal_prefix_artifacts_v1.py` | `d344b202…` |
| `test_stabilization_wsl_v1.py` | `6474ce3e…` |
