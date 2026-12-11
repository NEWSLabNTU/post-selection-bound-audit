# d0b08-hold 释放记录

- occupancy window：`d0b08-hold`。
- 实际恢复时刻：`2026-11-03T10:51:02.0777125+08:00`（`2026-11-03T02:51:02.0777125Z`）。
- 依据：用户预先决定，runner 正常结束、所有已启动父日志通过验收且证据无误时自动释放。
- 实际结果：control-upload PASS；batch-extract runner returncode `0`；40/40 父日志 `ENGINEERING_ACCEPTED`；固定 validator v4 退出码 `0`；policy 已关闭全部授权开关。
- 从该时刻起恢复另一主线的服务器批准行。此次释放不影响任何既有数据或另一主线文件；没有新增服务器动作。
- 该释放记录不授权下一批、K、A4、训练、GPU 查询或任何其他服务器动作。

