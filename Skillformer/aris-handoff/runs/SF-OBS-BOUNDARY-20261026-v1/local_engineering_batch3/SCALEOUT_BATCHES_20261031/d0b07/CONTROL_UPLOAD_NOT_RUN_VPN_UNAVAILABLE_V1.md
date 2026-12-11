# d0b07 control-upload 未运行记录：VPN 不可用

- 状态：`NOT_RUN_VPN_UNAVAILABLE`
- heartbeat 触发时间：`2026-11-03T04:00:30.110+08:00`
- 最终全锁核对时间：`2026-11-03T04:01:11.9532401+08:00`
- occupancy window：`d0b07-t8-coexist-hold`
- hold：**保留，未释放**。

## C2 检查过程

1. 按用户固定顺序在本机执行 `Get-VpnConnection -Name NEWSLAB442 | Select-Object Name,ConnectionStatus`。命令未返回 `Connected`；PowerShell 报错：`无法从客户端中访问 CIM 资源。`
2. 因第一项已不满足，且同一 PowerShell 调用在该异常处停止，`Get-NetRoute -DestinationPrefix 10.4.42.0/24 -ErrorAction SilentlyContinue` 没有被执行，路由条件未获确认。
3. 按批准只执行一次 `rasdial NEWSLAB442`，未传入账号或密码。它返回：`Access is denied.`
4. 没有输入任何凭据，没有再次执行 `rasdial`。由于唯一一次重连命令本身报错，按 C2 fail-closed 规则直接记为 `NOT_RUN_VPN_UNAVAILABLE`；没有等待后把失败冒充为可用，也没有继续到服务器动作。

## 停止与锁定核对

- 没有 open `control-upload` gate。
- 没有运行 control-upload runner。
- 没有使用 SSH，也没有连接服务器 22 端口。
- 没有连接服务器、写服务器、读取真实数据、使用 GPU、重试、清理或自动重连。
- 真实 policy SHA-256 仍为 `5c5a6f3fbebe794b1b53e61695ced80748a9b7c8817bfa0dc14a5523e2f01abe`。
- `scaleout_batch_d0b07` 仍为 `ALL_OPERATIONAL_SWITCHES_LOCKED`，`execution_forbidden=true`、`active_action=null`、18 个授权开关全为 false。
- `control-upload` 与 `batch-extract` 均为 `attempts_started=0`、`status=NOT_STARTED`、`result_status=NOT_STARTED`。
- `batch-extract` 不启动。
- K 线真实 policy 互斥继续有效，直到用户对本次保留的 hold 和 d0b07 后续状态作出决定。
- 一次性产品内 heartbeat `d0b07-04-00` 已在终止状态记录后删除，避免再次触发；这不是服务器动作，也不改变 hold 或 policy。
