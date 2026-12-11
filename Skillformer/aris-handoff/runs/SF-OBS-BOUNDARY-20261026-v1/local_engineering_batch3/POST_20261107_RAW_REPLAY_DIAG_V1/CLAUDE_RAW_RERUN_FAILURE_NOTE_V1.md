# Claude 记录：A4 正式 raw 重跑（trainer v4）失败 V1

- 证据：
  - readback `a4_raw_readback_20261107_v1` ATTEMPT1，验收 `8e9eab38…`；
  - 回传终态 `FAILED_NO_RETRY`，child exit 2；
  - stderr 末行原文为 `nonfinite S6 gradient element at update 9560 (gradient_norm_zeroed_count=1087)`。
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07
- 本记录只陈述事实，不做决定，不改动合同或预注册。

## 事实

1. **运行时间与失败点。** child 在 07:43:10Z 至 10:44:41Z 之间运行，约 3 小时 01 分钟，在第 9,560 步因梯度元素出现 NaN 或 ±inf 而停止。这正是方案 A 中"比原版更严格"的那一条规则：元素非有限即 FAIL_STOP。
2. **清零步数。** 停止前共清零 1,087 步，即总范数溢出、元素仍有限的步数。按方案 A 的语义，这些步都继续推进了训练。清零日志 `training/gradient_norm_zeroed.jsonl` 仍留在服务器上，本次没有回传，因为 readback 的 outcome 是 UNRESOLVED。
3. **两次 raw 都失败了。** 诊断 raw（trainer v3）在第 14,676 步因总范数溢出而终止；这次（trainer v4）在第 9,560 步因元素非有限而终止。两次都发生在 OneCycle 的下降段。
4. **速度变慢。** 本次约 1.14 s/步，诊断 raw 约 0.50 s/步（14,676 步用了 7,319 s）。原因尚未确认，可能来自 v4 每步额外的 isfinite 检查和 `get_total_norm` 带来的同步开销、清零步的 fp64 统计，或者共享机器的负载。
5. **验证曲线没有保留。** 失败前约 9 个 V0 验证点只存在于内存中，trainer v4 的失败路径没有把它们写出来，因此这次的 V0 曲线没有保留下来。
6. **UNRESOLVED 的原因。** readback 时 watchdog（pid 4176593）仍在运行。按设计，它要守到硬截止，大约台北时间 01:55 前后。此外扫描还碰到 2 个瞬时的 unknown。所以 occupancy 保持 `LAUNCHED`，hold 保持有效。

## 与预注册的关系（只引原文，不作解释性扩展）

- **重试限制。** `retry_limit` 的原文是："1, infrastructure failures only (OOM, disconnect), never because of results"。这次发散属于结果性失败，不能重试。
- **U 无法确定。** `updates_U` 的原文是："the smallest U at which both A4 calibration runs improve V0 ADE by less than 1%…"。raw 没有完成，这条规则按原文无法得出 U。
- **全网格的风险。** `equal_budget` 规定 "every trial, failed or not, counts against the budget"；判定标准中 "failed required jobs" 会导致结论为 indeterminate。如果 raw 臂在全网格中也频繁失败，确证性结论有被判为 indeterminate 的风险。网格中还有 lr 1e-3，比本次更高，风险更大。

## 下一步只需要做事实性收尾（都要另行批准）

1. **readback ATTEMPT2。** 在 watchdog 退出后进行，即台北时间约 02:00 之后，最好放在明早。目的有两个：一是在认证终态加独立扫描全零的前提下释放 occupancy；二是取回清零日志，这是失败时允许回传的原始字节。
2. **把失败前的事实补全。** 取回清零日志后，在本地分析三件事：第一次溢出发生在哪一步、溢出的频率、涉及哪些参数。
3. **工具改进（供网格阶段使用，不影响本次结论）。**
   - 失败时也把已经算出的 V0 验证曲线写成诊断证据；
   - supervisor 已写出终态、且扫描全零后，watchdog 可以提前退出；
   - 查明 v4 变慢的原因。

## 需要用户决定的事项（取回事实之后再提）

raw 在登记的配置下两次发散，A4 的 U 规则因此无法按原文执行。如何处理属于协议层面的问题，需要走 AMENDMENT，由用户决定。可以考虑的方向包括：
- 失败时保留到当时为止的最佳 V0 checkpoint 及其曲线。这对应原版 Lightning `ModelCheckpoint(monitor='val_loss', save_top_k=1)` 的行为。
- 让学习率调度对齐原版：按 epoch 推进，峰值为基础学习率的 2 倍。
- 其他稳定化手段。

在拿到清零日志之前，不就这些方向给出推荐。
