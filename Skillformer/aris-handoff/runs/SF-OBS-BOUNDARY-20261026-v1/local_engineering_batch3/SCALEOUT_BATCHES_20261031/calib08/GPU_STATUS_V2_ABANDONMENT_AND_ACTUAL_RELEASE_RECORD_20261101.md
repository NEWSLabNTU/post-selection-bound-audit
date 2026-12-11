# calib08 GPU 状态 v2 放弃与实际恢复记录

- 实际恢复时刻：`2026-11-01T17:09:30.5278287+08:00`。
- 时刻来源：用户明确指示“从这条消息发出时起恢复”，以上为工作区收到并开始处理该消息
  时记录的本地 Asia/Shanghai 时钟值；不作其它推测。
- 从该时刻起：calib08 的用户担保占用结束，另一主线服务器批准行恢复。
- calib08 GPU 状态请求 v2：`ABANDONED_BY_USER / DO_NOT_EXECUTE / DO_NOT_RETRY`。
- 该请求此前唯一 runner 启动在本机绑定门禁拒绝，未创建动作目录、未启动 SSH、未连接
  服务器、未查询 GPU。
- 旧 v1/v2 请求、runner、gate、approval、open/close audit、执行方式和拒绝报告全部保留。
- 本记录没有修改真实 `execution_policy.json`，也没有初始化任何新 policy 条目。
