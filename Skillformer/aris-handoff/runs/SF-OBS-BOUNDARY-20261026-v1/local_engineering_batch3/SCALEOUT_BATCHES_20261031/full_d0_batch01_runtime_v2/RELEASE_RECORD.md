# first8-d0-t7-coexist-hold 实际释放记录

- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 占用窗口：`first8-d0-t7-coexist-hold`
- 实际恢复时刻：`2026-11-01T20:48:14.9474551+08:00`
- 时刻依据：收到用户释放消息后，在执行其他动作前立即读取的本机 Asia/Shanghai 时钟；平台未提供可独立核验的消息发送时刻，不向前推测。
- 用户决定：从该消息发出时恢复另一主线服务器批准行。
- 用户原话：`我决定从这条消息发出时起释放 first8-d0-t7-coexist-hold，请登记这一时刻为实际恢复时刻。这个批次的 control-upload 已是 FAILED，v2 bundle 不再使用。`
- 批次状态：`control-upload=FAILED`，`batch-extract=NOT_STARTED`。
- `full_d0_batch01_runtime_v2` bundle：`DO_NOT_USE_AGAIN`；不重试、不复用、不自行改时间。
- T7 不因本记录被中断或检查。
- 本记录不授权服务器连接、上传、提取、GPU、训练或任何其他动作。

