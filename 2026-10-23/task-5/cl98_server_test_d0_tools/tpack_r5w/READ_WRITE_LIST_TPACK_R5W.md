# CL v0.98 T4–T6 等卡脱离执行 v2：路径、读取上限、写域（提议，未批准）

`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`D` = `P/code/task_CL98_entry_rev8_r5w`，`W` = `P/runtime/task_CL98_r5w`。

**不读不写：** 第一次启动的 `P/code/task_CL98_entry_rev8_r4w`、`P/runtime/task_CL98_r4w`（含 `w-t4-a`、`w-t4-b`）；`tpack_r3g` 的部署目录 `P/code/task_CL98_entry_rev7_tpack`、写域 `P/runtime/task_CL98_tpack`；本机 `tpack_r3g\evidence\tpack\attempt_01`。工具也不向账本写入任何内容，预占和结算都由入口完成。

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

**写（都是排他新建，不覆盖、不删除）：**

- `D/`：入口 14 个文件、`job_r5w.py`、`job_payload.json`，都是 0444
- `D/frozen/`：`test_application.json`、`segment_indices.json`、`frozen_h_manifest.jsonl`、`frozen_roots.json`
- `D/job/`：`job.json`、`job_started.json`、`rows.jsonl`、`stderr.txt`
- `D/configs/`、`D/logs/`：空目录
- `W/`：空目录

## 2. 作业（SSH 之外）

**读：** 第 1 节的 `nvidia-smi` 三项和进程归属；账本 `status`；`D/` 内自己的文件；`W/` 内各运行的记录和文件（算 SHA）。

**写（排他新建）：**

- `D/job/rows.jsonl`、`D/job/stderr.txt`（作业的标准输出和错误，只追加）
- `D/job/terminal.json`（终态）
- `D/configs/<运行>.json`、`D/configs/x-t5-rest.refusals.json`
- `D/logs/<步骤>.stdout`、`.stderr`

**入口写：** 只在 `W/<运行>/` 内，受预占约束；入口经账本 socket 预占和结算。比对只读，CPU。

**只有两个写位置的增长没有预占约束：** `D/job/rows.jsonl`（每次检查约 3–5 KiB，最多约 49 次等待加 8 次运行）和 `D/logs/`。与 T2–T6 的日志相同，都不计入阶段账本。

**不做：** 不发信号，不重试，不清理，不启动或重启账本守护进程，不换卡，不改任何文件的既有内容。

**第三方包的副作用：** 正常 site、`.pth` 和第三方导入可能有的写入，这里不作保证，与 T2–T6 相同。

## 3. 状态读取（每次一次 SSH，只读）

**不写服务器，不发信号。** 每次读的都是下列点名路径。

| 路径 | 上限 |
|---|---|
| `D/job/`：`job.json`、`job_started.json`、`rows.jsonl`、`stderr.txt`、`terminal.json` | 每份 8 MiB，超过时取末尾 |
| `D/configs/<运行>.json` | 同上 |
| `D/logs/<步骤>.stdout`、`.stderr` | 同上 |
| `W/<运行>/` 下的 `reservation.json`、`RUN_LINEAGE.jsonl`、`run_record.json`、`run_events.jsonl`、`step_log_rank0.jsonl`、`exposure_rank0.jsonl`、`budget_log.jsonl`、`coverage.json`、`verification_record.json` | 同上 |
| `ps -o pid=,ppid=,pgid=,sid=,uid=,stat=,etimes=,lstart=,args= -p <作业 PID>` 和 `-p 2553001` | 64 KiB |

一次读取的内容合计上限 64 MiB，超过后只给文件大小。checkpoint 和 `sample_manifest.jsonl` 不取回，它们的 SHA 在作业记录里。

**本机写：** 只在 `tpack_r5w\evidence\` 内。
