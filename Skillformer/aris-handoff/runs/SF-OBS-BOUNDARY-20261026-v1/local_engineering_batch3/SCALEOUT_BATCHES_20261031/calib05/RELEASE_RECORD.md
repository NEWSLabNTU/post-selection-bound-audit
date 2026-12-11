# calib05 释放记录

记录日期：2026-11-01。

## 工程释放资格

- calib05 `control-upload` 和 `batch-extract` 的唯一获批尝试均工程 PASS。
- 通用执行请求 v4 第 5 节的三项正常释放条件均已满足：本批每条 SSH 正常结束；唯一已启动父日志为 `ENGINEERING_ACCEPTED` 且回执要求 supervisor 组清空、最终计量完整、无错误或触发；`unclosed_running_parent=null`。
- Codex 已在前一轮最终答复中通知“可以释放本批占用，恢复给另一主线服务器批准行”。
- Claude 的限定范围 cross-family 证据核对 145 同意该释放判断，回复 SHA-256 `a8abd02bb7752b1498d8fbdebc98f75f9d65ac1249bf4a2d8f8b63453806b622`；会话不是 fresh。

## 实际恢复状态

状态：`RESTORED_TO_OTHER_MAINLINE_APPROVAL_QUEUE_EXACT_TIME_NOT_RECORDED`。

用户本轮给出的文字为：

> 释放状态：（已恢复给另一主线批准行，确切时刻没有记录 / 还没恢复，恢复后告诉你）。

该文字当时同时保留了两个互斥选项，因此执行者没有猜测。用户随后明确确认：**calib05 已恢复给另一主线批准行，确切时刻没有记录。** 版本化补记见 `RELEASE_STATUS_UPDATE_20261101.md`；此前的歧义及其处理仍保留在本记录中。

## 边界

本记录没有连接服务器、查询进程、读取 DB/地图/排除内容/数组或修改 policy；也不授权任何新服务器动作。
