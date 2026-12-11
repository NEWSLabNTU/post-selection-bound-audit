# calib08 释放记录

记录日期：2026-11-01。

## 工程释放资格

- calib08 `control-upload` 和 `batch-extract` 的唯一获批尝试均工程 PASS，且都已通过 gate `record-result` 登记。
- 通用执行请求 v4 第 5 节的三项正常释放条件均已满足：本批每条 SSH 正常结束；唯一已启动父日志为 `ENGINEERING_ACCEPTED` 且回执要求 supervisor 组清空、最终计量完整、无错误或触发；`unclosed_running_parent=null`。
- 没有为释放另行连接服务器或运行残留查询。正常完成路径不需要增加查询；本轮最终答复将通知用户可以恢复另一主线服务器批准行。

## 实际恢复状态

状态：`NORMAL_RELEASE_CONDITIONS_SATISFIED_NOTIFICATION_IN_FINAL_RESPONSE_ACTUAL_RESTORATION_NOT_YET_RECORDED`。

用户的占用担保持续到提取结束并完成释放判断；本记录确认工程释放资格已经满足。实际是否、以及何时恢复给另一主线批准行，须以用户后续说明为准，本记录不推测。

## 边界

本记录没有新增服务器连接、查询、重试或清理，也没有读取排除内容或数组；不授权 GPU 查询、时钟重测、其他父日志、过滤器、K、A4、训练或 B 的任何访问。工程 PASS 不是科学结论。

## 2026-11-01 实际恢复时刻补记

用户明确决定放弃 calib08 GPU 状态请求 v2，并从该消息发出时起恢复另一主线的服务器
批准行。工作区可用的消息接收时钟记录为：

`2026-11-01T17:09:30.5278287+08:00`

按用户指令，将该时刻登记为 calib08 的**实际恢复时刻**。从此时起，calib08 用户担保
占用结束，另一主线服务器批准行已恢复。GPU 请求 v2 永久记为
`ABANDONED_BY_USER / DO_NOT_EXECUTE / DO_NOT_RETRY`；旧请求、失败关闭证据和 policy
未启动历史均保留，不删除、不重写。

本补记只是本地记录，没有连接服务器，也没有修改真实 execution policy；真实 policy
仍完全上锁。
