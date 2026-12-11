# rcharv5tools02 control-upload 未运行记录

- 记录时间：`2026-11-04T00:40:14.2101600+08:00`
- 结果：`NOT_RUN_VPN_UNAVAILABLE`
- VPN 检查：按用户批准仅执行无参数 `rasdial`；命令 exit 0，但输出为 `No connections`，不含 `NEWSLAB442`。
- gate：只完成全锁 init；未 open。
- runner：未启动；`attempts_started=0`。
- 服务器连接/写入：均未发生。
- policy SHA-256：`e2e15cb1815ea89d81135a4069de9ed45cc96f5491eafb67e45d1223e32b2492`。
- policy 状态：`execution_forbidden=true`，全部动作授权开关 false，`active_action=null`，control-upload/batch-extract 均为 `NOT_STARTED`。
- 占用：`rcharv5-upload2-hold` 保留，等待用户手动恢复 VPN 并明确继续；不自动重连、不重试、不清理。
- 后续：上传未 PASS，因此不生成或执行 v0b06 bundle。
