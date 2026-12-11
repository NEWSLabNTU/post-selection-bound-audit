# CL v0.98 D0：路径、读取上限、等待上限、写域（集中列出）

路径简写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`L` = `P/runtime/cross_stage_scheduler_v1`。

## 等待上限（都是提议，待批；只是上限，不是预计时长）

| 项 | 值 | 到限处理 |
|---|---|---|
| 第 1 步 SSH | 1,800 s | 记 `remote_completion_unknown` 后停 |
| 第 2 步 SSH | 1,800 s | 同上。**此时服务状态未知**，不重连 |
| SIGINT 后等待退出且 socket 消失 | 120 s | 报告后停，不发其他信号，不删 socket |
| 重启后等待 `status` | 60 s | 报告后停，不再次启动 |

## 读取上限（都是提议）

| 对象 | 上限 |
|---|---|
| 账本配置 | 2 MiB |
| 代码目录每个文件 | 2 MiB；目录最多 5,000 个名字 |
| RPC `status` 响应 | 64 MiB |
| 逻辑快照取回 | 64 MiB，超限只留 SHA 和计数 |
| 日志 | 2 MiB |
| 数据库字节复制（第 2 步） | 4 GiB，超限就停 |

## 第 1 步：只读预检（服务器零写入）

| 读取 | 方式 |
|---|---|
| `nvidia-smi`（先跑）、身份、时钟、`boot_id` | — |
| 本账号进程扫描（CL97 同一函数） | 其他账号不读，只计数 |
| 守护进程：PID、start_ticks、四项 UID、argv、cwd、exe、root、cgroup、打开的文件 | 由 argv 精确匹配定位，须恰好一个，不按进程名 |
| 该进程 `/proc/<pid>/status` 的 `SigIgn`、`SigCgt`、`SigBlk` | 判断它是否会响应 SIGINT |
| `P/configs/task_C_cross_stage_ledger_v1_0/production.json` | 全文与 SHA |
| socket `L/scheduler.sock` | lstat；RPC 只发 `status` |
| `P/code/task_C_cross_stage_ledger_v1_2/` 下所有文件 | 全文与 SHA，须为扁平目录 |
| `L/cross_stage_ledger.sqlite3` | `mode=ro&immutable=1`，经绑定的 `logical_snapshot` 读全部行；另记 `-wal`、`-shm`、`-journal` 大小 |
| 第 2 步要新建的路径 | lstat，须确认不存在 |
| `statvfs(P)` | 只登记 |

## 第 2 步：执行（服务器写入，全部排他创建，不覆盖、不删除）

| 路径 | 内容 | 权限 | 时机 |
|---|---|---|---|
| `L/d0_cl98/` | 目录 | 0755 | SIGINT 前 |
| `L/d0_cl98/execute.jsonl` | 本次全部输出行，SSH 断开也留记录 | 0644 | SIGINT 前起 |
| `P/code/task_CL98_ledger_autobot_training/` | 旧代码目录逐文件复制，`cross_stage_ledger.py` 换成 L1 版本 | 文件 0444 | SIGINT 前 |
| `P/configs/task_CL98_ledger_autobot_training/production.json` | L3：旧配置加一个阶段 | 0444 | SIGINT 前 |
| `L/d0_cl98/cross_stage_ledger.sqlite3.before_d0` | 数据库字节备份 | 0444 | 停服后 |
| `L/cross_stage_ledger.sqlite3` | L2：单事务，只有两处变化；`-wal`、`-shm` 随新守护进程出现 | 原样 | 备份后 |
| `L/scheduler.sock` | 新守护进程创建 | — | 重启后 |
| `L/d0_cl98/scheduler.stdout`、`scheduler.stderr` | 新守护进程日志，没有写入上限 | 0644 | 重启时 |

**旧文件不改：** 旧代码目录、旧配置、0001 的所有记录。

**发给进程的信号：** 只有一次 SIGINT，发给绑定的 PID 和 start_ticks。

**不做：** 不发 SIGTERM、SIGKILL；不重试；不清理；不处置 973eb53b…；不碰其他用户进程；不用 sudo。

## 本机写域

只在 `cl98_server_test_d0_tools\d0\evidence\`：`local_scan\`、`d0_preflight\attempt_01\`（含 `files\` 和 `D0_EXECUTE_BINDING.json`）、`d0_execute\attempt_01\`。

## 退出码

| 码 | 第 1 步 | 第 2 步 |
|---|---|---|
| 0 | 判据全过（或只剩已接受的 sshd 未知），写出绑定候选 | 全部完成并读回 |
| 6 | 判据不过，无绑定 | **SIGINT 之前停，服务未被触碰** |
| 7 | — | **SIGINT 之后停，服务可能已停，不会被自动拉起** |
| 1 | SSH 结果不明 | SSH 结果不明，**服务状态未知** |
| 2 / 3 / 4 / 5 | 参数 / 本地核对 / attempt 已存在 / 停在本地列示 | 同左（3 含绑定文件或远端文件 SHA 不符） |
