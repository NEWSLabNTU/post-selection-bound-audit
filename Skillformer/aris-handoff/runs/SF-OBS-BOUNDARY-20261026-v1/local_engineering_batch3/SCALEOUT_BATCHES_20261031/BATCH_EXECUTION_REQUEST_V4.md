# 校准批次的执行请求 v4（未批准，不可执行）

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

这是批量提取的规则，比轻量动作严（`ISOLATION_BASIS_V5.md` 第 7 节）。**是否释放，只看连接和退出的证据，不看批次状态字符串，也不看任何查询的输出。**

“已启动”指账本里进入过 `RUNNING`、并且确实启动过 SSH 的父日志。driver 在启动 SSH 之前就停下时，父日志也可能进入过 `RUNNING`，这时 `worker.stdout.bin` 不存在，这个父日志没有连接服务器，不算已启动。`worker.stdout.bin` 存在，就算已启动。

**可以释放（全部满足）：**

1. 本次占用期间的**每一条** SSH，本机记录都显示正常结束，没有断线、超时或传输错误。这包括 `control-upload` 的连接：没有父日志启动，不等于没有建立过 SSH。
2. 每个已启动的父日志都是 `ENGINEERING_ACCEPTED`，有通过 driver 检查的 `parent_receipt.json`。回执 v3 要求 supervisor 确认组清空、最终计量完整、没有错误和触发，这是该父日志的提取已退出的证据。
3. `unclosed_running_parent` 为空。

**不释放：** 任何一条 SSH 异常结束或记录缺失；任何一个已启动的父日志缺少上面的证据，包括 `FAILED_PRESERVED`、回执缺失或不通过；`unclosed_running_parent` 非空；证据读不到或状态不明。执行者立刻告诉用户，不自动连接服务器。

**不释放之后如何解除：** 由用户决定，每一步都单独批准，只运行一次。需要同时具备三样，缺一样就继续占用：

1. **每个已启动父日志的 supervisor 退出证据。** 只读回传该 attempt 的 `supervisor_receipt.json`，要求 `group_clear=true`、`final_measurement_complete=true`、`errors` 为空。没有这个文件（比如 supervisor 被杀），或者不满足，这一项就不成立。没有已启动的父日志时，这一项为空。
2. **查询没有发现残留。** 固定查询 `scaleout_release_check_v2.QUERY`，输出保存到本机，用 `scaleout_release_check_v2.py` 读，结果必须是 `NOTHING_FOUND_NOT_A_RELEASE`。`RESIDUE_FOUND`、`INCOMPLETE_OUTPUT` 都不能完成解除。
3. **这些核查连接自己正常结束。** 回传和查询都是新的 SSH，同样可能留下 sshd。要保存本机的 ssh 退出码和是否超时，最后一次查询连接必须正常结束。完整的 stdout、`END_QUERY` 或查询结果都不能替代这一条。记录缺失就算不成立。

查询只用来**发现**残留：它列出账号所有的 sshd（不按路径过滤，只排除查询自己的那一条），以及 cwd、打开的文件或参数涉及本线服务器目录的进程。它不能证明没有残留：检查失败或进程读不到，看起来和没有结果一样。所以工具没有“可以释放”这个结论。`judge` 也不读连接记录，第 3 项要另外核对。

核查连接异常时，占用继续，要不要再查一次由用户决定。任何一项拿不到时，要不要放行另一主线也是用户的决定，并记录用户接受了这个风险；这不算证据成立。

回传和查询的具体命令到需要时单独写请求，必须保存 ssh 退出码。占用还在时对方不会扫描，所以这些连接不会触发拒绝。

**例子：**

| 情况 | 结论 |
|---|---|
| 全部完成，回执都通过，所有 SSH 正常 | 释放 |
| 前面的父日志已通过，后面的因截止线没有启动，所有 SSH 正常 | 释放；不能登记为全计划完成 |
| `control-upload` 正常结束，driver 在启动 SSH 前到截止线（没有 `worker.stdout.bin`） | 释放 |
| `control-upload` 连接异常，没有父日志启动 | **不释放** |
| `control-upload` 的远端脚本失败，但 ssh 正常结束 | 动作失败，连接正常，没有提取，释放 |
| 父日志 `FAILED_PRESERVED`，SSH 正常结束 | **不释放**：SSH 正常不等于提取已退出 |
| 有效 supervisor 回执 + 查询没有发现残留 + **查询的 ssh 返回 255 或超时** | **不释放** |
| 有效 supervisor 回执 + 查询输出 `INCOMPLETE_OUTPUT` | **不释放** |
| 查询没有发现残留，但 supervisor 回执缺失或 `group_clear=false` | **不释放** |
| 三项都成立 | 用户决定后释放 |

**批次失败：** 该父日志记为 `FAILED_PRESERVED`，停批，保留全部产物，不重试，不清理。再次提取这个父日志需要账本的重试批准，不在本请求内。

## 6. 不授权

本请求不授权：全量提取、首个 D0 导入、finalizer、loader、GPU、模型、科学分析、B 的任何访问。A 只提取输入。校准结束后的全量提取要按实测重新估算并另行批准。
