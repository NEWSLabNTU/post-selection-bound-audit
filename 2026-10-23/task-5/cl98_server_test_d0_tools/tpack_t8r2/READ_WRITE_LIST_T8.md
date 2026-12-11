# CL v0.98 T8：路径、读取上限、写域（提议，未批准）

`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`D` = `P/code/task_CL98_t8`，`W` = `P/runtime/task_CL98_t8`。

**不读不写：** 第 0003 批旧根 `P/data/h5/train-s02-batch-0003-autobot-full`；第 0006 批旧根 `P/data/h5/train-s02-batch-0006-autobot-full`；`P/code/task_CL98_entry_rev9_t7`、`P/runtime/task_CL98_t7`、其他 T4–T7 目录；`dev-v1` 产物。工具不向账本写内容，预占和结算都由入口完成。不处置 `973eb53b…`，不处置其他用户的进程。

20 个采纳根以 `T8_ROOTS_FINAL.json` 为准，它由 `build_t8_roots.py` 从 ① v1.1 和最终材料生成。

## 1. 启动 SSH（一次）

**读：**

| 内容 | 方式 | 上限 |
|---|---|---|
| `nvidia-smi`（普通输出、`--query-gpu`、`--query-compute-apps`） | 命令 | 64 KiB |
| 身份、时钟、boot id | 系统调用、`date`、`/proc/sys/kernel/random/boot_id` | 64 KiB |
| 账本 | `P/runtime/cross_stage_scheduler_v1/scheduler.sock` 的 `status` RPC | 64 MiB |
| logind | `/etc/systemd/logind.conf` 和四个 drop-in 目录的 `*.conf`；`busctl` 只读属性 | 每份 64 KiB |
| linger | `/var/lib/systemd/linger/thsxw` 是否存在 | — |
| 卡上进程归属 | 目标卡上那些 PID 的 `/proc/<pid>/status` | — |
| **输入：20 个 `file_list.pkl`** | 整份读入，只取键和 `h5_path`，其他内容不执行 | 每份 64 MiB（已知最大 23.5 MB） |
| 作业进程 | `/proc/<pid>/stat`、`cmdline`、`cgroup`，`ps -o lstart=` | 64 KiB |

**写（都是排他新建，不覆盖、不删除）：**

- `D/`：入口的导入闭包（12 个文件，字节与 T7 相同）、`job_t8.py`、`t8_readback.py`、`job_payload.json`，都是 0444
- `D/frozen/`：`test_application.json`；`segment_indices.json`（约 5.2 MB，服务器按规则生成，核对绑定 SHA 后才写）；`frozen_h_manifest.jsonl`（约 143 MB，T7 实测每行 202.1 B × 705,832）；`frozen_roots.json`
- `D/job/`：`job.json`、`job_started.json`、`rows.jsonl`、`stderr.txt`
- `D/configs/`、`D/logs/`：空目录
- `W/`：空目录

## 2. 作业（SSH 之外）

**读：**

| 内容 | 时机 |
|---|---|
| `nvidia-smi` 三项 | 运行前和运行后各一次；等待时每 1,800 秒一次 |
| `nvidia-smi --query-compute-apps` | 运行中每 5 秒一次 |
| 目标卡上其他进程的 `/proc/<pid>/status` | 上述任一次读到时，只取 `Uid` |
| 运行进程的 `/proc/<pid>/status` | 运行中每 5 秒一次，只取 `VmHWM` |
| 账本 `status` | 预占前一次，运行后一次；等待期间不读 |
| `D/` 内自己的文件；`W/t8-full/` 内的记录和文件 | 机械核对，算 SHA |

**写（排他新建）：** `D/job/terminal.json`（终态）、`D/configs/t8-full.json`、`D/logs/t8-full.stdout`、`.stderr`、`D/logs/t8-readback.stdout`、`.stderr`；`D/job/rows.jsonl`、`stderr.txt` 只追加。

**入口读（rev9，字节不变）：** 20 个根的 `0.h5` 和 `file_list.pkl`，各读一遍算 SHA，再读 `acceptance.basis` 指向的文件；训练时读 `0.h5`。这一步是 `entry_samples.check_read_binding`（第 77–89 行）做的，每次启动都要做。

**入口写：** 只在 `W/t8-full/` 内，受预占约束；入口经账本 socket 预占和结算。

**读回步骤（CPU，`CUDA_VISIBLE_DEVICES` 为空）：** 读 checkpoint、`run_events.jsonl`、`sample_manifest.jsonl`、`run_record.json`、20 个 `file_list.pkl`。不写任何文件，只往 `D/logs/t8-readback.*` 输出。

**写入增长：** 只有 `D/frozen/`（约 148 MB，一次写完）、`D/job/rows.jsonl`、`D/logs/` 的增长没有预占约束，都不计入阶段账本。`rows.jsonl`：5 秒一次采样，等满 28,800 秒约 5,760 行、每行约 250 B，再加每次查卡 3–5 KiB，几 MiB 量级。这些都没有硬上限，与 T7 相同，只在启动时核对 `free − 在途 − 预占 − 256 MiB ≥ 4 TB`。

## 3. 状态读取（每次一次 SSH，只读）

远端脚本就是 `tpack_t7r1\remote_t7_status.py`，字节不变。**不写服务器，不发信号。**

| 路径 | 上限 |
|---|---|
| `D/job/`：`job.json`、`job_started.json`、`rows.jsonl`、`stderr.txt`、`terminal.json` | 每份 16 MiB，超过时取末尾 |
| `D/configs/t8-full.json`，`D/logs/t8-full.*`、`t8-readback.*` | 同上 |
| `W/t8-full/` 下的 `reservation.json`、`RUN_LINEAGE.jsonl`、`run_record.json`、`run_events.jsonl`、`step_log_rank0.jsonl`、`timing_rank0.jsonl`、`exposure_rank0.jsonl`、`budget_log.jsonl`、`coverage.json`、`verification_record.json` | 同上 |
| `ps` 作业 PID 和 `2553001` | 64 KiB |

一次读取合计上限 96 MiB。checkpoint 和 `sample_manifest.jsonl` 不取回，它们的大小和 SHA 在作业记录里。

**本机写：** 只在 `tpack_t8\evidence\` 内。

## 4. 不做的事

不发信号，不重试，不清理，不启动或重启账本守护进程，不换卡，不改任何文件的既有内容，不增加常驻监控，不做第二次运行，不做恢复。
