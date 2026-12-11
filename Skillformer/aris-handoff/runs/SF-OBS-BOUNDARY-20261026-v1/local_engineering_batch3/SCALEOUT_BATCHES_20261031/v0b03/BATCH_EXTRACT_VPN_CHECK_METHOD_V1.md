# v0b03 batch-extract VPN 检查方法记录

- 本机检查时刻：`2026-11-03T20:01:56+08:00`
- 命令：`rasdial`（不带参数）
- 权限：按既定 VPN 检查方式单独申请宿主权限。
- exit code：`0`
- 完整有效输出：`Connected to`、`NEWSLAB442`、`Command completed successfully.`
- 结论：`NEWSLAB442` 已连接，可以继续本次 batch-extract 的 gate open。
- 本检查没有使用 SSH、没有连接服务器 22 端口、没有尝试重连、没有输入凭据。
- 同时核对：control-upload 已 `RESULT_PASS_RECORDED`；本机时刻早于21:00 cutoff；固定时钟记录 SHA `31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056` 尚未满24小时；v0b03 条目全锁且 batch-extract attempts 为0。
