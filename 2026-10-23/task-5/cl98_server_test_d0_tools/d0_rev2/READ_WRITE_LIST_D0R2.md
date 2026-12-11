# CL v0.98 D0 修订版第 2 步：路径、上限、写域（提议，未批准）

与 `d0\READ_WRITE_LIST_D0.md`（3907a51f…）第 2 步相同的部分不重复。路径简写同原清单：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`L` = `P/runtime/cross_stage_scheduler_v1`。第 1 步不重跑。

## 变化

| 项 | 原工具 | 修订版 |
|---|---|---|
| 绑定 | `D0_EXECUTE_BINDING.json`（已作废） | `D0_EXECUTE_BINDING_v2.json` |
| 批准行 | `批准 CL v0.98：D0 停服迁移重启` | `批准 CL v0.98：D0 修订版停服迁移重启` |
| 重读次数 | 一遍 | 两遍，第二遍紧贴发信号之前 |
| 新增读取 | — | socket 的 lstat（inode、权限）。旧代码目录文件加载旧配置一次（子进程，`-B`，不开数据库） |
| RPC `status` | 发信号前 1 次，重启后读回 | 发信号前 2 次，重启后读回 |
| 全库快照 | 停服后 | 停服后，且是唯一的数据库基线 |
| 本机证据 | `d0\evidence\d0_execute\` | `d0_rev2\evidence\d0r2_execute\` |

写入路径和权限不变：`L/d0_cl98/`、`P/code/task_CL98_ledger_autobot_training/`、`P/configs/task_CL98_ledger_autobot_training/production.json`、`L/cross_stage_ledger.sqlite3`（L2 单事务）、`L/scheduler.sock`、新守护进程日志。

**发给进程的信号：** 只有一次 SIGINT，发给绑定的 PID 和 start_ticks。

**不做：** 不发 SIGTERM、SIGKILL；不 checkpoint，不删 `-wal`、`-shm`，不解析 WAL；不重试；不清理；不处置 `973eb53b…`；不碰其他用户进程；不用 sudo。

## 退出码

| 码 | 含义 |
|---|---|
| 0 | 全部完成并读回 |
| 6 | SIGINT 之前停，服务未被触碰 |
| 7 | SIGINT 之后停，服务可能已停，不会被自动拉起 |
| 1 | SSH 结果不明，服务状态未知 |
| 2 / 3 / 4 / 5 | 参数 / 本地核对（含 v1 绑定或 SHA 不符）/ attempt 已存在 / 停在本地列示 |
