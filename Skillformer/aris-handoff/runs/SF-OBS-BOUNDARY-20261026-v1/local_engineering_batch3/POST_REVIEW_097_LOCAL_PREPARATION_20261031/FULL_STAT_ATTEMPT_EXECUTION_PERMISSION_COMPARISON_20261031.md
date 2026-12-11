# full-stat 两次尝试的本地执行权限证据对照

日期：2026-10-31  
范围：只读本地证据与当前会话权限元数据；未连接服务器、未探测端口、未读取私钥路径。

## 可核实事实

两次尝试的 `001_full_stat.command.json` 都记录：

- `shell=false`；
- 由 Windows OpenSSH 客户端按 argv 直接启动；
- SSH argv 和传入脚本相同；
- 脚本 SHA-256 都是 `114d7d687a47ca1cf666f69e4f0e066f55caf87766f73245e658c7487cc8bffe`。

执行结果不同：

| 项目 | `FULL_STAT_EXECUTE_V1_ATTEMPT1` | `FULL_STAT_EXECUTE_V2_ATTEMPT2` |
|---|---|---|
| runner | v1，`eec570b6…9930` | v2，`588531bf…ac47` |
| SSH step return code | `1` | `255` |
| elapsed | `1.0 s` | `0.39 s` |
| 本地 stderr | 收到远端脚本打印的 `PREFLIGHT load1=162.72 ...` | `ssh: connect to host 10.4.42.243 port 22: Permission denied` |
| 可证明的网络结果 | 该次调用实际建立了 SSH 会话并执行到远端 preflight；stat 工具未启动 | 该次调用在 SSH 连接层失败；没有远端 preflight 或 stat 证据 |
| 宿主沙箱模式 | **无法确定**。command、receipt、summary 都没有该字段 | **无法确定**。command、receipt、summary 都没有该字段 |
| 宿主网络授权来源 | **无法确定**。只能确认该次调用实际具备到服务器的有效网络连通性，不能由结果倒推出是默认权限还是一次性提升 | **无法确定**。只能确认该次调用未获得有效连接；本地证据不能区分宿主沙箱、系统网络策略或其他本机拒绝来源 |
| 是否提权/沙箱外运行 | **无法确定**。本地运行证据没有记录 `sandbox_permissions` 或审批回执 | **无法确定**。本地运行证据没有记录 `sandbox_permissions` 或审批回执 |

因此，不能把“第一次连通、第二次拒绝”改写成已经证明的“第一次提权、第二次未提权”。现有证据只支持网络结果差异，不支持对两次宿主权限配置作确定归因。

## 第 3 次若获批准，怎样获得网络权限

当前 Codex 宿主会话的本地权限元数据显示：文件沙箱为 `workspace-write`，网络访问受限。项目 `execution_policy.json` 的四个开关只约束项目流程，不能授予操作系统网络权限。

所以，第 3 次即使以后获得用户对实验动作的明确批准，也必须另外在启动确切 runner 命令时，通过宿主工具请求沙箱外执行，即使用 `sandbox_permissions=require_escalated`，并给出仅针对该次 SSH/full-stat 的批准理由。不能在默认受限网络沙箱中靠修改脚本、探测端口或重复执行来获得网络。

是否一定弹出需要用户手动点击的界面确认，**无法从项目本地文件确定**；这由 Codex 宿主的审批路由决定。当前会话标示为 `auto_review`，因此不能承诺一定会或一定不会出现人工确认。如果宿主显示确认界面，用户必须确认后才能运行；如果提升请求被拒绝或宿主不提供网络权限，则第 3 次无法运行，应保持上锁并报告，不能绕过。

本说明不构成第 3 次批准；复审 097 已明确第 3 次未批准。

## 本地依据

- `FULL_STAT_EXECUTE_V1_ATTEMPT1/{001_full_stat.command.json,001_full_stat.receipt.json,001_full_stat.stderr.bin,SUMMARY.json}`
- `FULL_STAT_EXECUTE_V2_ATTEMPT2/{001_full_stat.command.json,001_full_stat.receipt.json,001_full_stat.stderr.bin,SUMMARY.json}`
- `FULL_STAT_ATTEMPT2_SSH_TRANSPORT_FAILURE_REPORT_20261031.md`
- 当前会话环境中的 filesystem sandbox、network restriction 与 approval reviewer 元数据

