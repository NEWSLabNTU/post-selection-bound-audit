# d0b08 control-upload 前置 VPN 检查方法记录

- 检查动作：在 `control-upload` gate open 之前列出本机现有 VPN 连接。
- 精确命令：`rasdial`（无参数）。
- 权限：仅该命令使用 `sandbox_permissions=require_escalated`；未使用 SSH，未连接服务器 22 端口。
- 运行次数：1。
- return code：0。
- 工具记录 wall time：0.6766074 秒；精确启动时刻未由命令单独落盘，检查完成后的本机记录时刻为 `2026-11-03T08:47:45.0785774+08:00`。
- 完整 stdout：

```text
Connected to
NEWSLAB442
Command completed successfully.
```

- 判定：`NEWSLAB442` 命中，VPN 前置检查 PASS；允许继续到本地 gate open。未执行 `rasdial NEWSLAB442`，未输入凭据，未自动重连。
