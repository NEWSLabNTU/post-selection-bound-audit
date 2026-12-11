# 校准批次的执行请求 v2（未批准，不可执行）

状态：`UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW`  
合同：`SF-OBS-BOUNDARY-20261026-v1`

本文件规定流程。每个批次的具体 SHA 在批准时由 `prepare_scaleout_batch_v1.py` 生成，并逐项告诉用户。

## 1. 范围

校准的 10 个父日志见设计 v9 第 6 节。每段连续同角色的父日志是一个批次，每个批次单独批准。第一个批次只有一个父日志：D0 `2021.08.25.18.10.09_veh-28`（Boston，34 个 grid，2 个分片，约 0.04 GiB）。

每个批次有两个动作，各自只有一次机会：

| 动作 | 做什么 | 读数据 | 本机上限 | 远端上限 |
|---|---|---|---|---|
| `control-upload` | 一条 SSH 送一个脚本，新建 `requests/<batch>/<parent>/`，写入 extraction request、control policy、worker request，逐个核对 SHA，mode 400 | 否 | 120 秒 | `timeout -k 5 60` |
| `batch-extract` | driver v11 逐个父日志运行 worker v11、supervisor v9、提取器和回执 v3 | **是**，该父日志的 DB 和地图 | 每个父日志一条 SSH，3,000 秒 | 内层 `timeout -k 5 900`，worker 等待上限 1,800 秒，父任务 1,080 秒 |

失败的动作不重试。再试是新批次，要新的批准。

`batch-extract` 必然打开另一主线目录下的 DB（`data/extracted`，只读），所以进程 fd 会命中对方的项目根。这是这一步和轻量动作最大的不同。

## 2. 开始前的条件

全部满足才开 gate：

1. **占用约定（`ISOLATION_BASIS_V5.md` 第 2、7 节）。** 另一主线明确确认：在收到科研线的释放通知之前，不启动 preflight 或 launch，也不连接服务器；时间到了不算释放。gate v8 要求批准记录里有这句原话，没有就拒绝。一次确认可以覆盖同一批次的两个动作。
2. 另一主线当前没有服务器动作，它的工具没有运行。
3. 用户给出时间：`true_start_deadline_utc`（批次最晚开始新父日志的时间）和 `true_next_mainline_action_utc`（下一次 preflight 或 launch 的开始时间；没有排期时，填用户认可的最早时间）。这两个值写入 plan，由代码算一次截止线。
4. 窗口：`control-upload` 至少 20 分钟，`batch-extract` 至少 60 分钟。gate 检查的是用户确认的数字，不是另一主线的实际安排。
5. VPN 已连接；本机不会睡眠或关机。
6. 时钟测量在 24 小时内（`clock_measurement.json`，SHA `5f711ef4…9bb9`，2026-10-31 23:06 测得）。过期就先重测，重测另外批准。

**批准的问题必须逐项列出这些条件，批准记录保存问题原文和用户回复。** 确认后 4 分钟内启动 runner，超过就重新确认。

## 3. 流程

1. 用户给出第 2 节第 3 项的时间。执行者运行 `prepare_scaleout_batch_v1.py`，生成批次目录，把 plan、脚本、清单的 SHA 告诉用户。第一次用到某个角色时，同时建立这个角色的账本（revision 0）。
2. 执行者按 gate v8 检查的格式写 init 记录（`prepare` 输出 SHA，不写这个文件），用 gate v8 `init` 加入锁定的条目。这一步不授权任何动作。
3. 用户批准 `control-upload`。gate `open`，只运行一次，`close`，再读证据。验收，`record-result`。
4. 用户批准 `batch-extract`。gate `open`，只运行一次，`close`，再读证据。验收，`record-result`。
5. 按第 5 节判断是否可以释放，告诉用户。

命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' '<batch_id>' '<action>'
```

每个 `*_authorized` 开关由 gate 的硬编码集合决定。`control-upload` 不能读数据，也不能运行 driver。driver 不接受只开了上传的 policy。

## 4. 验收

**`control-upload`：** returncode 0，无 transport error，stdin 完整送出，stderr 空；回读证明每个文件的 SHA、mode 400、单硬链接。

**`batch-extract`（每个父日志）：**

- `batch_summary.json` 的状态是 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，`unclosed_running_parent` 为空。
- `worker.stdout.bin` 以固定 worker SHA 的 READY 行开头，随后是 canonical 结果；`worker.stderr.bin` 为空。
- `parent_receipt.json` 的 role、parent、attempt、control SHA、stat 和地图 SHA、limits 都与 plan 相符。
- 回执 v3 在服务器上已检查 supervisor 回执（`group_clear`、最终计量完整、零触发）、GNU time、summary、manifest。执行者读回执里的数字：记录数、最终 `rchar`、`read_bytes`、输出字节、各限额比例、最大 RSS、墙钟。
- `handshake_timing.json` 显示 GO 决定早于截止线。
- 账本从 `NOT_STARTED` 到 `RUNNING` 到 `ENGINEERING_ACCEPTED`，修订链完整。
- 服务器门禁样本中，最后两个通过保守门槛。

**边界：** 不打开数值数组，不运行 loader，不做科学判断。工程验收不是科学结论。第一个批次的结果用于校准，不外推为全量的耗时和资源。

## 5. 释放和停止

这是批量提取的规则，比轻量动作严（`ISOLATION_BASIS_V5.md` 第 7 节）。

**可以释放：**

- 批次状态是 `COMPLETE_…`，每个已启动的父日志都有通过检查的回执，且 SSH 正常结束。回执 v3 要求 supervisor 确认组清空并且最终计量完整，这是提取已退出的证据。
- 批次在没有启动任何 SSH 时就停止（`STOPPED_AT_START_CUTOFF`，且没有父日志进入 RUNNING）。

**不释放：** `STOPPED_PARENT_FAILURE`、`STOPPED_DRIVER_ERROR`、`unclosed_running_parent` 非空、SSH 断线或超时、回执缺失或不通过、状态不明。SSH 正常结束、或者看不到多余的 sshd，都不能单独替代提取已退出的证据。执行者立刻告诉用户，不自动连接服务器。

**不释放之后：** 由用户决定是否核查。核查用固定查询 `scaleout_release_check_v1.QUERY`，由用户运行或单独批准后运行一次，输出保存到本机，用 `scaleout_release_check_v1.py` 判断。查询做三件事：

1. 列出账号的**所有** sshd（只显示进程号、父进程、存活秒数、进程名），不过滤路径。除查询自己这条连接之外的任何 sshd，都判 `HOLD`。残留的 `sshd: thsxw@notty` 命令行里没有本线路径，所以这一项不能按路径过滤。
2. 查哪些进程的 cwd 或打开的文件在本线的服务器目录里。提取链的 stdout 和 stderr 写在 attempt 目录，后代继承这些文件，所以残留的后代会在这里出现。
3. 查哪些进程的参数里有本线的服务器目录。

判 `RELEASE` 的条件：输出完整，查询自己的 sshd 被认出，没有其他 sshd，后两项只有查询本身。其他一律 `HOLD`，包括输出不完整或行格式不对。

`RELEASE` 不是自动释放：查询要正常结束，由用户决定，再转达另一主线。这个查询只读，不写文件，不含另一主线的路径。它不能证明进程没有引用别的路径；已经启动的父日志的 supervisor 状态，服务器上的 `supervisor_receipt.json` 是更直接的证据，读取它是单独的批准。

**查询本身也是同账号 SSH。** 占用还在时，对方不会扫描，所以它不会触发拒绝。

**批次失败：** 该父日志记为 `FAILED_PRESERVED`，停批，保留全部产物，不重试，不清理。再次提取这个父日志需要账本的重试批准，不在本请求内。

## 6. 不授权

本请求不授权：全量提取、首个 D0 导入、finalizer、loader、GPU、模型、科学分析、B 的任何访问。A 只提取输入。校准结束后的全量提取要按实测重新估算并另行批准。
