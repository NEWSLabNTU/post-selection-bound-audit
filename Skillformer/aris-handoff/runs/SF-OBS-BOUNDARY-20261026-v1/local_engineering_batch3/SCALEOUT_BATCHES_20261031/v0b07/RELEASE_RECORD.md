# v0b07-hold 实际释放记录

- occupancy window：`v0b07-hold`。
- 预设释放条件：runner 正常结束、13 个已启动父日志全部通过本地完整工程验收、证据无误、batch-extract 先完成 `record-result PASS`、policy 全锁。
- v5 验收结果：`13/13`，状态 `BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY`；结果 SHA-256 `49819e81780cc27259a7cc9d6a6d7a2177cafdfcf87d2faffc8507413310d6dc`。
- batch-extract 已通过 gate v10 唯一一次本地 `record-result PASS`；audit SHA-256 `d346e84eeb3258e1df4c9ada3852cdbc95ffc987f14f27fa0e895af677e226b9`。
- 登记后的真实 policy SHA-256：`66e30d76b371ffc5722dff6edb21e879d085d9e824180c76e7ce1a804ba0dec7`。
- policy 状态：`ALL_OPERATIONAL_SWITCHES_LOCKED`；除 `execution_forbidden=true` 外没有布尔授权项为 true；batch-extract 为 `RESULT_PASS_RECORDED / PASS`。
- reviewer：fresh GPT-6 Astra / OpenAI Codex / same-family provisional / ultra；PASS、0 blocking；回复 SHA-256 `9a27576af3199722fcaf5cbd369735c5c1c0a0d30afb44ed051c5f9dd962f739`。它不是 cross-family 或 Claude 替代。
- 实际释放时刻：`2026-11-04T10:33:01.1370961+08:00`（Asia/Taipei；在 PASS 登记并确认 policy 全锁后）。
- 实际状态：`RELEASED / OTHER_MAINLINE_APPROVAL_LINE_RESTORED`。
- 本记录不授权下一批、loader、数值数组读取、GPU、K、A4、训练或任何新的服务器动作。

