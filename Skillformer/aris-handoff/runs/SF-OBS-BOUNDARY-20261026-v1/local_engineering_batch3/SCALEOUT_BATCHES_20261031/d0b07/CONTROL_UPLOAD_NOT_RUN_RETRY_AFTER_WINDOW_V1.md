# d0b07 用户通知 VPN 已连接后的重试检查：未运行

- 用户新指令：`现在VPN已连接，请重试。`
- 用户原文文件：`D0B07_USER_RETRY_AFTER_VPN_CONNECTED_VERBATIM_V1.txt`
- 最终本机时间核对：`2026-11-03T08:26:31.1399882+08:00`
- 状态：`NOT_RUN_LATEST_CONTROL_START_PASSED`；同时 C2 命令在本执行环境中仍未形成可接受的 VPN 证据。
- occupancy window：`d0b07-t8-coexist-hold`
- hold：**保留，未释放**。

## 时间门禁

- 固定方案只允许在 `2026-11-03 04:00–05:30+08:00` 启动 control-upload。
- batch driver cutoff 为 `2026-11-03 06:55+08:00`。
- 用户本次指令没有修改这两个时间条件。
- 核对时已经是 `08:26+08:00`，所以本 bundle 已过期，不能 open gate 或启动 runner。

## 本机 C2 重试检查

1. 在默认 PowerShell 中原样执行 `Get-VpnConnection -Name NEWSLAB442 | Select-Object Name,ConnectionStatus`，仍报 `无法从客户端中访问 CIM 资源。`
2. 为排除 PowerShell 版本差异，在不提权、不使用 SSH 的前提下，于系统 Windows PowerShell 5.1 中执行同一 cmdlet，仍报 `Access to a CIM resource was not available to the client.`
3. 因 VPN 状态未能由固定命令确认为 `Connected`，route 前置条件未成立；没有把用户口头确认替代为机器门禁通过。
4. 按用户“请重试”的新指令，本轮只执行一次无账号、无密码的 `rasdial NEWSLAB442`；exit code 为 `1`，完整输出为 `Access is denied.`。未输入凭据，未再次执行。

## 停止与锁定核对

- 没有 open `control-upload` 或 `batch-extract` gate。
- 没有运行任何 runner。
- 没有使用 SSH，也没有连接服务器 22 端口。
- 没有连接服务器、写服务器、读取真实数据、使用 GPU、重试 runner、清理或自动重连。
- 真实 policy SHA-256 仍为 `5c5a6f3fbebe794b1b53e61695ced80748a9b7c8817bfa0dc14a5523e2f01abe`。
- `scaleout_batch_d0b07` 仍为 `ALL_OPERATIONAL_SWITCHES_LOCKED`，`execution_forbidden=true`、`active_action=null`、18 个授权开关全 false。
- `control-upload` 与 `batch-extract` 都是 `attempts_started=0`、`status=NOT_STARTED`。
- d0b07 当前 bundle 不再执行；若要继续，需要用户另行决定新的有效时间/bundle 与 hold 处置，不能自行改时间。
- K 线真实 policy 互斥继续有效，直到用户决定 d0b07 的收尾状态。
