# v0b02 / wk1103b occupancy release record

- occupancy window：`wk1103b-clock-hold`
- 实际恢复另一主线服务器批准行时刻：`2026-11-03T19:53:46.7415257+08:00`
- 释放依据：用户决定 v0b02 与 v0b01 相同，按正常 cutoff 部分完成处理；已启动的 5 个父日志全部 `ENGINEERING_ACCEPTED`，未启动的 5 个保持 `NOT_STARTED`，无遗留 `RUNNING` 父日志。
- batch runner 状态：`STOPPED_AT_START_CUTOFF`；原因：到达 cutoff，正常停止。
- 固定验收器 v4 状态：`PARTIAL_BATCH_ACCEPTED_PREFIX_VALIDATED_LOCAL_ONLY`，exit 0。
- 真实 policy 没有因本次释放而修改；释放前 SHA-256：`cc92cc6f9579fdcdb8d84fab0bb83ef867a2aca4c9ed27e63d8b8b4c35b533da`，全部执行开关保持关闭。
- 部分完成登记器保留原样、暂不复审、不使用；没有借此修改真实 policy。
- 本记录不授权下一批、服务器连接、真实数据读取、GPU、K、A4 或训练。
