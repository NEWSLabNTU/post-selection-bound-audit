# calib06 释放记录

记录日期：2026-11-01。

## 工程释放资格

- calib06 `control-upload` 和 `batch-extract` 的唯一获批尝试均工程 PASS。
- 通用执行请求 v4 第 5 节的三项正常释放条件均已满足：本批每条 SSH 正常结束；唯一已启动父日志为 `ENGINEERING_ACCEPTED` 且回执要求 supervisor 组清空、最终计量完整、无错误或触发；`unclosed_running_parent=null`。
- Codex 已在前一轮最终答复中通知“可以释放本批占用，恢复给另一主线服务器批准行”。
- Claude 的限定范围 cross-family 证据核对 147 同意该释放判断，回复 SHA-256 `83ca55de2c7bc073c2d9bc187995524ee1fccee85fa4b00eb76f2241100b48f0`；审查者自报 Claude Opus 5.5 / Anthropic，会话不是 fresh。

## 实际恢复状态

状态：`RESTORED_TO_OTHER_MAINLINE_APPROVAL_QUEUE_EXACT_TIME_NOT_RECORDED`。

用户明确给出的实际状态为：

> calib06 已恢复给另一主线批准行，确切时刻没有记录。

本记录不推测恢复时刻。

## 边界

本记录没有连接服务器、查询进程、读取 DB/地图/排除内容/数组或修改 policy；也不授权任何新服务器动作。复审 147 只核对工程证据，不是完整工具代码复审或科学结论。
