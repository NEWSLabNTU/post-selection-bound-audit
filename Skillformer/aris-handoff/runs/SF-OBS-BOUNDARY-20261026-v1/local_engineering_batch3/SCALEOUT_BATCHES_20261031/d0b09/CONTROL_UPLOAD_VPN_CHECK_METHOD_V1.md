# d0b09 control-upload 前 VPN 检查方法记录

- 检查时间（本地，Asia/Shanghai）：`2026-11-03T11:40:01.3605155+08:00`
- 命令：`rasdial`（无参数）
- 权限：仅该命令以 `sandbox_permissions=require_escalated` 执行。
- 未使用 SSH，未连接服务器 22 端口，未尝试重连，未输入凭据。
- 退出码：`0`
- 完整输出：

```text
Connected to
NEWSLAB442
Command completed successfully.
```

- 判定：`PASS`；输出包含 `NEWSLAB442`，可继续打开 control-upload gate。
