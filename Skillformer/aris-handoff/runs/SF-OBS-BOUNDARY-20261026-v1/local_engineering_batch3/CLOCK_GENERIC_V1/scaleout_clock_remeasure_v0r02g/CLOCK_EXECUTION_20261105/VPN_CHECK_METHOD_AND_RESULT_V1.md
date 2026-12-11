# VPN 检查方法与结果

- 检查命令：不带任何参数的 `rasdial`。
- 权限：仅此本机查询命令申请宿主权限；未用 SSH、未连接服务器 22 端口。
- 退出码：`0`。
- 完整输出：

```text
Connected to
NEWSLAB442
Command completed successfully.
```

- 判定：输出包含 `NEWSLAB442`，VPN 检查通过；允许继续本次已批准的时钟动作。
