# rcharv4tools02 占用实际恢复记录

- 占用窗口：`rcharv4tools02-upload-hold`
- 用户决定：GPU 步骤已结束；从用户本条消息发出时起，恢复另一主线的服务器批准行。
- 本机可记录的实际恢复时刻：`2026-11-01T18:42:19.7476168+08:00`。
- 时刻依据：Codex 在收到并开始处理该消息时立即读取的本机 Asia/Shanghai 时钟；消息平台
  没有向执行者提供更精确的独立“发送时刻”字段，因此不作更早时刻的推测。
- 状态：`OTHER_MAINLINE_SERVER_APPROVAL_QUEUE_RESTORED`。
- 本条之后不再把 `rcharv4tools02-upload-hold` 视为有效、未释放的占用窗口。
- 本记录只登记协调事实；没有连接服务器、没有运行 GPU/提取/训练，也没有修改真实
  `execution_policy.json`。
