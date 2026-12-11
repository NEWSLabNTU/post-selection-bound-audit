# CL v0.98 T7r2 等卡脱离执行：路径、读取上限、写域（提议，未批准）

`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`D` = `P/code/task_CL98_entry_rev9_t7r2`，`W` = `P/runtime/task_CL98_t7r2`。

**不读不写：** `x-*`、`w-t4-*`；`P/code/task_CL98_entry_rev8_r4w`、`P/code/task_CL98_entry_rev8_r5w`、`P/code/task_CL98_entry_rev7_tpack`；`P/runtime/task_CL98_r4w`、`P/runtime/task_CL98_r5w`、`P/runtime/task_CL98_tpack`；旧 T7 的 `P/code/task_CL98_entry_rev9_t7`、`P/runtime/task_CL98_t7`（只有停止工具读，见第 4 节）；本机 `tpack_r3`、`tpack_r3g`、`tpack_r4w`、`tpack_r5w` 的证据和部署。工具也不向账本写内容，预占和结算都由入口完成。不处置 `973eb53b…`，不处置其他用户的进程。

## 1. 启动 SSH（一次）

**读：**

| 内容 | 方式 | 上限 |
|---|---|---|
| `nvidia-smi`（普通输出、`--query-gpu`、`--query-compute-apps`） | 命令 | 64 KiB |
| 身份、时钟、boot id | 系统调用、`date`、`/proc/sys/kernel/random/boot_id` | 64 KiB |
| 账本 | `P/runtime/cross_stage_scheduler_v1/scheduler.sock` 的 `status` RPC | 64 MiB |
| logind | `/etc/systemd/logind.conf`，以及 `/etc/systemd/logind.conf.d/*.conf`、`/run/systemd/logind.conf.d/*.conf`、`/usr/local/lib/systemd/logind.conf.d/*.conf`、`/usr/lib/systemd/logind.conf.d/*.conf` | 每份 64 KiB |
| logind 实际值 | `busctl --system get-property … KillUserProcesses`（只读属性） | 64 KiB |
| linger | `/var/lib/systemd/linger/thsxw` 是否存在（只 lstat） | — |
| 卡上进程归属 | 目标卡上那些 PID 的 `/proc/<pid>/status` | — |
| 输入 | `P/data/h5/train-s02-batch-0007-autobot-full/file_list.pkl`，只取键 | 64 MiB |
| 作业进程 | `/proc/<pid>/stat`、`cmdline`、`cgroup`，`ps -o lstart=` | 64 KiB |
| 旧作业 186679 | `/proc/186679/stat`，只读，判断是否还在运行 | 64 KiB |

**写（都是排他新建，不覆盖、不删除）：**

- `D/`：入口的导入闭包、`job_t7.py`、`job_payload.json`，都是 0444
- `D/frozen/`：`test_application.json`、`segment_indices.json`、`frozen_h_manifest.jsonl`、`frozen_roots.json`
- `D/job/`：`job.json`、`job_started.json`、`rows.jsonl`、`stderr.txt`
- `D/configs/`、`D/logs/`：空目录
- `W/`：空目录

## 2. 作业（SSH 之外）

**读：**

| 内容 | 时机 |
|---|---|
| `nvidia-smi` 三项 | 每次运行前和运行后各一次；等待时每 300 秒一次 |
| `nvidia-smi --query-compute-apps` | 运行中每 5 秒一次 |
| 目标卡上其他进程的 `/proc/<pid>/status` | 上述任一次读到时，只取 `Uid` |
| 本次运行进程的 `/proc/<pid>/status` | 运行中每 5 秒一次，只取 `VmHWM` |
| 账本 `status` | 每次运行预占前一次；等待期间不读 |
| `D/` 内自己的文件；`W/` 内各运行的记录和文件 | 算 SHA、做运行检查、取读数 |

单次 `nvidia-smi` 查询 60 秒无回应就算这次查询失败，查询进程留在原处，不发信号。

**写（排他新建）：**

- `D/job/rows.jsonl`、`D/job/stderr.txt`（作业的标准输出和错误，只追加）
- `D/job/terminal.json`（终态）
- `D/configs/<运行>.json`
- `D/logs/<步骤>.stdout`、`.stderr`

**入口写：** 只在 `W/<运行>/` 内，受预占约束；入口经账本 socket 预占和结算。比对只读，CPU。`W/<运行>/` 里比 r5w 多一个 `timing_rank0.jsonl`。

**写入增长：** 只有 `D/job/rows.jsonl` 和 `D/logs/` 的增长没有预占约束，都不计入阶段账本。五次运行都跑满 3,600 秒时，采样约 3,600 行，每行约 250 B，再加每次检查 3–5 KiB。等满 24 小时是 288 次检查，约 1.3 MiB。这比 r5w 多，量级仍是几 MiB。

**不做：** 不发信号，不重试，不清理，不启动或重启账本守护进程，不换卡，不改任何文件的既有内容，不增加常驻监控。

**第三方包的副作用：** 正常 site、`.pth` 和第三方导入可能有的写入，这里不作保证，与 r5w 相同。

## 3. 状态读取（每次一次 SSH，只读）

**不写服务器，不发信号。** 每次读的都是下列点名路径。

| 路径 | 上限 |
|---|---|
| `D/job/`：`job.json`、`job_started.json`、`rows.jsonl`、`stderr.txt`、`terminal.json` | 每份 8 MiB，超过时取末尾 |
| `D/configs/<运行>.json` | 同上 |
| `D/logs/<步骤>.stdout`、`.stderr` | 同上 |
| `W/<运行>/` 下的 `reservation.json`、`RUN_LINEAGE.jsonl`、`run_record.json`、`run_events.jsonl`、`step_log_rank0.jsonl`、`timing_rank0.jsonl`、`exposure_rank0.jsonl`、`budget_log.jsonl`、`coverage.json`、`verification_record.json` | 同上 |
| `ps -o pid=,ppid=,pgid=,sid=,uid=,stat=,etimes=,lstart=,args= -p <作业 PID>` 和 `-p 2553001` | 64 KiB |

一次读取的内容合计上限 64 MiB，超过后只给文件大小。checkpoint 和 `sample_manifest.jsonl` 不取回，它们的大小和 SHA 在作业记录里。

**本机写：** 只在 `tpack_t7r2\evidence\` 内。

## 4. 停止旧作业 186679（可选，每次一次 SSH，单独批准）

这里的 `D` 和 `W` 指旧 T7 的 `P/code/task_CL98_entry_rev9_t7`、`P/runtime/task_CL98_t7`。

**读：**

| 内容 | 方式 | 上限 |
|---|---|---|
| 进程 | `/proc/186679/stat`、`/proc/186679/status`（信号掩码），`ps -o lstart= -p 186679`，`ps -o pid=,args= --ppid 186679` | 64 KiB |
| `D/job/rows.jsonl` | 整份读 | 8 MiB |
| `D/job/terminal.json`、`D/configs/<运行>.json`、`D/logs/<步骤>.stdout` 和 `.stderr`、`W/<运行>` | 只 lstat 是否存在 | — |
| 账本 | `scheduler.sock` 的 `status` RPC | 64 MiB |

**动作：** 检查全部通过时，向 186679 发一次 SIGTERM，然后最多等 30 秒看它消失。不发第二次，不发 SIGKILL。

**写：** 服务器上不写任何文件。本机只写 `tpack_t7r2\evidence\` 内。
