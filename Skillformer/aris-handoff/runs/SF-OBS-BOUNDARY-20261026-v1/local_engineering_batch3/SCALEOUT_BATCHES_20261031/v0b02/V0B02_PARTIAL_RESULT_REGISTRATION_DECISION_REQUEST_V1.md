# v0b02 部分完成登记待决请求 v1

## 已确定事实

- runner 状态为 `STOPPED_AT_START_CUTOFF`，accepted prefix 5/10，`unclosed_running_parent=null`。
- 固定验收器 v4 exit 0，状态 `PARTIAL_BATCH_ACCEPTED_PREFIX_VALIDATED_LOCAL_ONLY`；5 个已启动父日志全部工程通过，5 个未启动父日志保持 `NOT_STARTED`。
- gate v10 的 `record-result PASS` 代码固定要求 batch summary status 为全批成功状态，因此拒绝 `STOPPED_AT_START_CUTOFF`。
- gate v10 可以把该状态登记成 `FAILED`，但这会把已验证的合规部分完成记成失败，与事实不符。
- 当前 policy 全锁，batch result 仍为 `PENDING_EVIDENCE_INTERPRETATION`；hold 未释放。

## 需要用户决定

建议方案：新增并跨模型复审一个 gate 版本，只增加经固定 validator v4 证明的 `PARTIAL_CUTOFF` 登记语义，例如 `PARTIAL_PASS`；不改现有证据、门槛、runner、driver 或旧 gate。复审 PASS 后再对当前已关闭 attempt 登记结果，然后释放 hold。

其他选择：明确决定将当前 attempt 登记为 `FAILED`，或继续保持 pending。前者会造成语义失真，后者会继续保留 hold。

本文件不授权修改 gate、policy、登记结果、释放 hold、重试或任何服务器动作。
