# CL v0.98 T8 读回作业（A）：路径、读取上限、写域（提议，未批准）

`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`R` = `P/code/task_CL98_t8_readback`（新目录，已存在就停），T8 部署目录 `P/code/task_CL98_t8`，T8 运行根 `P/runtime/task_CL98_t8/t8-full`。

**只读：** T8 的部署目录和运行根，20 个根的 `file_list.pkl`。**不写：** T8 的任何文件、任何运行根、账本。A 不预占、不结算、不占卡、不训练。

## 1. 启动 SSH（一次）

**读：**

| 内容 | 方式 | 上限 |
|---|---|---|
| 身份、时钟、boot id | 系统调用、`date`、`/proc/sys/kernel/random/boot_id` | 64 KiB |
| 账本 | `status` RPC：阶段上限、T8 运行行（`autobot_training:t8-full`，COMMITTED，token `6cb463b3…`，根路径）、HELD、可用空间 | 64 MiB |
| logind | 与 T7 相同 | 每份 64 KiB |
| T8 作业已结束 | `P/code/task_CL98_t8/job/terminal.json`、`job_started.json`（SHA 与 read_05 相同）；`/proc/749952/stat` 的启动 ticks（等于 709024695 才算仍在运行） | 64 KiB |
| T8 运行根的 12 个文件 | 只 lstat：是普通文件，大小等于 read_05 的 `run_tree` | — |

**写（排他新建，不覆盖、不删除）：** `R/` 下 t8_readback.py（2545b22f…，T8 原字节）、它在 rev9 里的导入闭包（entry_budget、entry_checkpoint、entry_determinism、entry_ledger、entry_verification、lineage_check，与 T7/T8 部署的字节相同）、`job_rb.py`、`job_payload.json`，都是 0444；`R/job/` 的 `job.json`、`job_started.json`、`rows.jsonl`、`stderr.txt`；空目录 `R/logs/`。合计约 0.13 MB。

## 2. 作业（SSH 之外）

**读：**

| 内容 | 时机 | 量 |
|---|---|---|
| T8 运行根全部文件（os.walk，逐个 SHA） | 读回前一次、读回后一次 | 175,679,203 B × 2 |
| 20 个 `file_list.pkl` 的 SHA | 读回前一次 | 357,177,441 B |
| `/proc/*/stat`、读回进程树的 `smaps_rollup` 和 `status` | 读回进行中每 5 秒 | — |
| `nvidia-smi --query-compute-apps` | 读回进行中每 5 秒，只看读回的进程有没有上任何卡 | 64 KiB |
| 读回的 stdout | 读回结束后 | 8 MiB |

**读回进程本身（t8_readback.py，不改字节）读：** checkpoint `epoch=001-b22718d6974f04161.ckpt`（torch.load，CPU，`weights_only=False`）、`run_record.json`、`run_events.jsonl`、`sample_manifest.jsonl`（142,838,099 B）、20 个 `file_list.pkl`（pickle.load）。它只把一行 JSON 写到自己的 stdout。

**写：** `R/logs/rb-readback.stdout|.stderr`（排他）；`R/job/rows.jsonl`；`R/job/terminal.json`（排他、0444）。

**启动的进程：** 一次 `python -B t8_readback.py --spec …`，stdin /dev/null，自己的会话，`CUDA_VISIBLE_DEVICES` 为空，工作目录 `R`。等读回 3,600 秒，这是检查时限，不终止进程。

## 3. 状态读取（每次另批，一次 SSH，只读）

远端脚本与 T7、T8 相同（`remote_t7_status.py`，4d016635…）。读：`R/job/` 五个文件、`R/logs/rb-readback.stdout|.stderr`、作业 PID 与账本 daemon 的 `ps`。没有运行根要读。单文件 16 MiB，合计 32 MiB。
