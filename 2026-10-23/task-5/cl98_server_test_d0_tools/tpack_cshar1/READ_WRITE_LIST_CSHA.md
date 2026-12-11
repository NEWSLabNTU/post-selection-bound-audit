# CL v0.98 CSHA 脱离作业：读取清单、写域和上限（提议，未批准）

`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`D` = `P/code/task_CL98_csha_v1`。

“只读”只指源产物。工具会写部署目录和作业目录，下面逐项列出。

**修订 r1：** 20 个 `file_list.pkl` 并入作业目标，共 52 个目标。部署目录没变，这个工具从未启动。

**不读不写：** 第 0003 批旧根 `P/data/h5/train-s02-batch-0003-autobot-full`、第 0006 批旧根 `P/data/h5/train-s02-batch-0006-autobot-full`（它们不在任何清单里，有测试）；0001、0006、0007、0008 四批的 `0.h5` 和 `provenance.jsonl`；所有 T7 目录。**不向账本写内容，不预占，不查卡决定任何事，不处置 `973eb53b…`，不处置其他用户的进程。**

## 1. 读取

### 1.1 源内容文件（作业读）

**前 32 个目标**（0.h5、provenance.jsonl）的路径和大小，都由 `run_csha.py` 从绑定的 `BATCH_COUNT_AUDIT_v1_1.md`（e99ca3d4…）“现算目标”表解析，工具里不另抄一份。

**后 20 个目标**是每个采纳根的 `file_list.pkl`，按批次顺序排在最后。路径取 ① v1.1 的采纳根（0003、0006 是 `-r2`）。大小从下表的绑定记录读出，**20 个都查到了登记大小，缺失 0 个。** 所以统一上限和“大小未经登记的当前读取值”这个标记这次没有用上，工具里也没有这条分支；所有结果都标“本次当前读取的登记值”。

| 批 | 字节 | 登记大小所在的记录（SHA 见 `FINAL_SHA_CSHA.txt`） |
|---|---|---|
| 0001 | 8,641,325 | 0001 验收的 `ACCEPT_RESIDUAL_REPORT.json`，并要求与 `poll_011.json` 相等 |
| 0002 | 18,721,385 | `cl83_4_c2_tools` `poll_003.json` 的 products，0.h5 须等于最终值 |
| 0003 | 18,037,405 | `cl88_1_c2r_tools` `poll_006.json` 的 products，按 `-r2` 全名，0.h5 须等于最终值 |
| 0004 | 16,309,683 | `poll_009.json`，同上 |
| 0005 | 17,927,221 | `poll_011.json`，同上 |
| 0006 | 22,365,981 | r2 的 `D_PARENT_RECEIPT.json`（a4e760c5…） |
| 0007 | 18,901,288 | `BATCH_RECEIPT.json`（2cf74cfa…）；T7 启动也读到同值 |
| 0008 | 15,399,640 | `discrepancy_batch8` 按完整路径列出的产物目录 |
| 0009–0020 | 合计 220,873,513 | 各自本地回执副本的 `product_checks.sizes` |
| **合计** | **357,177,441** | |

| 上限 | 值 | 怎么执行 |
|---|---|---|
| 每个文件的读取硬限 | 等于它的登记字节数 | `fh.read(min(CHUNK, size - done))`，不会多读 1 字节 |
| 整组读取硬限 | **395,305,635,457 B**，等于 394,948,458,016 + 357,177,441，**没有余量** | 打开下一个目标前，已读 + 下一个大小超过它就停（`stopped_read_limit`） |
| 块大小 | 1 MiB，串行 | 不整文件载入内存，不并行 |

“＋1%” 已取消。

### 1.2 回执等小文件（启动 SSH 读，作业不读）

16 个 `BATCH_RECEIPT.json`，路径和 SHA 见 `FINAL_SHA_CSHA.txt` 第 3 节。SHA 取自 ① v1.1 的回执绑定列（0002 是 10:34 裁定补的 `c00634d7…`）。服务器路径来自绑定的本地记录：0002–0005 取自四份轮询文件，0009–0020 取自本地回执副本的 `serial.run_tag`。

| 上限 | 值 | 依据 |
|---|---|---|
| 每份 | 1 MiB，超过就不启动 | 本地 12 份副本最大 79,837 B，0002–0005 的大小本地没有 |
| 合计 | 16 MiB | |

内容不取回，只回传 SHA 和大小。与登记 SHA 不符、缺失或超限，都不启动。

### 1.3 启动 SSH 的其他读取（与 T7 相同机制）

| 内容 | 方式 | 上限 |
|---|---|---|
| `nvidia-smi` | 命令，**只记录**；按“每段服务器脚本先跑 `nvidia-smi`”的常规留一次，不用它决定任何事 | 64 KiB |
| 身份、时钟、boot id | 系统调用、`date`、`/proc/sys/kernel/random/boot_id` | 64 KiB |
| 账本 | `P/runtime/cross_stage_scheduler_v1/scheduler.sock` 的 `status` RPC，一次 | 64 MiB |
| logind | `/etc/systemd/logind.conf` 和四个 drop-in 目录的 `*.conf` | 每份 64 KiB |
| logind 实际值 | `busctl --system get-property … KillUserProcesses` | 64 KiB |
| linger | `/var/lib/systemd/linger/thsxw` 是否存在（只 lstat） | — |
| 52 个目标 | 只 lstat，**不打开**。`file_list.pkl` 不在启动 SSH 里读 | — |
| 作业进程 | `/proc/<pid>/stat`、`cmdline`、`cgroup`，`ps -o lstart=` | 64 KiB |

### 1.4 状态读取（每次一次 SSH，只读）

远端脚本就是 `tpack_t7r1\remote_t7_status.py`，字节不变（4d016635…），不另造一套。这次不传运行、日志和记录名。

| 路径 | 上限 |
|---|---|
| `D/job/`：`job.json`、`job_started.json`、`rows.jsonl`、`results.jsonl`、`stderr.txt`、`terminal.json` | 每份 8 MiB，超过时取末尾 |
| `ps -o pid=,ppid=,pgid=,sid=,uid=,stat=,etimes=,lstart=,args= -p <作业 PID>` 和 `-p 2553001` | 64 KiB |

一次读取的内容合计上限 64 MiB。

## 2. 写域和上限

| 写域 | 内容 | 谁写 | 上限 | 怎么限 |
|---|---|---|---|---|
| **部署** `D/` | `job_csha.py`、`job_payload.json`，0444 | 启动 SSH | 1 MiB | 字节由 stdin 绑定；实际 9,496 B 加约 6 KB |
| **作业身份** `D/job/` | `job.json`、`job_started.json`，0444 | 启动 SSH | 128 KiB | 内容固定、很小；一次写入 |
| **日志** `D/job/rows.jsonl`、`D/job/stderr.txt` | 作业标准输出和错误 | 作业 | 每个 4 MiB | 内核 `RLIMIT_FSIZE`，作业一开始设置，软硬限相同 |
| **结果** `D/job/results.jsonl` | 每个目标一行 | 作业 | 4 MiB | 同上 |
| **终态** `D/job/terminal.json` | 一次写入，0444 | 作业 | 4 MiB | 同上 |

作业自己的文件合计最多 16 MiB，加上部署和身份，总写入上限 **17,956,864 B**（`WRITE_CEILING`）。

- **`RLIMIT_FSIZE` 在作业开始时才设，** 它之前解释器若有输出，不受这个限制。正常只有回溯信息。
- **写到上限的后果：** 写入报错，作业写失败终态 `stopped_write_failure`；如果连终态也写不下，就没有终态文件，状态读取显示 `GONE_NO_TERMINAL`，不会显示通过。夹具里测过。按预期大小（52 个结果行、约 25 个进度行）到不了这个上限。
- **排他：** 目录和文件都排他新建，已存在就不启动，不覆盖、不删除。
- **不计入阶段账本：** 这些都在控制目录，不在预占内。启动时读账本核对：`current_free − 在途 − 17,956,864 B ≥ 4 TB`，不成立就不启动。

**本机写：** 只在 `tpack_csha\evidence\` 内。

## 3. 不做的事

不发信号，不重试，不清理，不启动或重启账本守护进程，不改任何文件的既有内容，不扩读，不增加监控。作业里没有子进程，也没有 socket（有测试）。
