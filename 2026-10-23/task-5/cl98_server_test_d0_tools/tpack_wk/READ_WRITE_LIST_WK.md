# CL v0.98 WK（B，workers 短测）：路径、读取上限、写域（提议，未批准）

`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`D` = `P/code/task_CL98_wk`，`W` = `P/runtime/task_CL98_wk`。D 和 W 都是新目录，启动 SSH 发现已存在就停。

**不读不写：** T7、T8 和更早工具的部署目录与运行根（`task_CL98_entry_rev9_t7`、`task_CL98_t8`、`task_CL98_t7`、`task_CL98_t8` 运行根等），A 的目录 `task_CL98_t8_readback`。工具本身不写账本，预占和结算都由入口完成。不处置他人进程。

## 1. 启动 SSH（一次，与 T7 相同的读取，另加 T8 的空间下限检查）

**读：**

| 内容 | 方式 | 上限 |
|---|---|---|
| `nvidia-smi`（普通输出、`--query-gpu`、`--query-compute-apps`） | 命令 | 64 KiB |
| 身份、时钟、boot id | 系统调用、`date`、`/proc/sys/kernel/random/boot_id` | 64 KiB |
| 账本 | `P/runtime/cross_stage_scheduler_v1/scheduler.sock` 的 `status` RPC | 64 MiB |
| logind | `/etc/systemd/logind.conf` 及四个 drop-in 目录的 `*.conf`；`busctl … KillUserProcesses`（只读属性）；`/var/lib/systemd/linger/thsxw` 是否存在（只 lstat） | 每份 64 KiB |
| 卡上进程归属 | 目标卡上那些 PID 的 `/proc/<pid>/status` | — |
| 输入 | `P/data/h5/train-s02-batch-0007-autobot-full/file_list.pkl`，只取键 | 64 MiB |
| 作业进程 | `/proc/<pid>/stat`、`cmdline`、`cgroup`，`ps -o lstart=` | 64 KiB |

**写（都是排他新建，不覆盖、不删除）：**

- `D/`：入口的导入闭包（12 个 rev9 文件）、`compare_runs.py`、`tpack_compare.py`、`job_wk.py`、`wk_cpu.py`、`job_payload.json`，都是 0444
- `D/frozen/`：`test_application.json`（13 个运行）、`segment_indices.json`（T7 的 0–804）、`wk_window_indices.json`（8,192 个位置）、`frozen_h_manifest.jsonl`、`frozen_roots.json`
- `D/job/`：`job.json`、`job_started.json`、`rows.jsonl`、`stderr.txt`
- `D/configs/`、`D/logs/`：空目录
- `W/`：空目录

部署合计约 0.5 MB 加冻结清单约 7.7 MB；部署上限按 64 MiB 计入空间下限检查，不计费。

## 2. 作业（SSH 之外）

**读：**

| 内容 | 时机 |
|---|---|
| `nvidia-smi` 三项 | 每次运行前和运行后各一次；等卡时每 1,800 秒一次 |
| `nvidia-smi --query-compute-apps` | 运行中每 5 秒一次 |
| 目标卡上**不属于本运行进程树**的进程的 `/proc/<pid>/status` | 上述任一次读到时，只取 `Uid` |
| `/proc/*/stat`（只取父进程号） | 运行中每 5 秒一次，用来找本运行的进程树 |
| 本运行进程树每个进程的 `/proc/<pid>/smaps_rollup`（`Pss:`）和 `/proc/<pid>/status`（`VmRSS`、`VmHWM`、`State`） | 同一采样时刻逐个读取 |
| `/proc/meminfo`（`MemTotal`、`MemAvailable`） | 一次：第一段 B1 开始前，等卡和账本读取之后 |
| 账本 `status` | 每次运行前一次、运行后一次 |
| 每次运行的报告行、日志、运行根内的记录 | 运行结束后；stdout 上限 8 MiB |
| 父运行根 | `wk-rest` 前后各算一次全部 SHA，确认没有变 |

**写：**

- `D/configs/<运行>.json`：每次运行一份，另有 4 份 B2a 配置 `wk-b2a-w{0,2,4,8}.json`，排他、0444
- `D/logs/<步骤>.stdout|.stderr`：13 个运行、4 个 B2a、3 个比对，排他
- `D/job/rows.jsonl`（作业的 stdout）、`D/job/terminal.json`（排他、0444）
- `W/<运行>/`：只由入口写；作业不写运行根

**启动的进程（都是 stdin /dev/null、各自会话）：**

- 入口：`entry_launcher.py --mode segment|resume`（launcher 在 Linux 上 exec 成入口，所以作业启动的 PID 就是入口；DataLoader worker 是它的子进程）
- B2a：`python -B wk_cpu.py digest …`，`CUDA_VISIBLE_DEVICES` 为空
- 比对：`python -B wk_cpu.py order …`（B2b）、`python -B tpack_compare.py --spec …`（B3），`CUDA_VISIBLE_DEVICES` 为空

## 3. 状态读取（每次另批，一次 SSH，只读）

远端脚本与 T7、T8 相同（`tpack_t7r1/remote_t7_status.py`，4d016635…）。读：`D/job/` 五个文件；13 个运行的配置；20 个步骤的日志；13 个运行根里的小记录（不含 checkpoint 和 `sample_manifest.jsonl`）；作业 PID 与账本 daemon 的 `ps`。单文件 16 MiB，合计 96 MiB。不写，不发信号。
