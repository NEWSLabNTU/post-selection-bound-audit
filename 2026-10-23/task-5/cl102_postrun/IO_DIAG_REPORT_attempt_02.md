# I/O 诊断运行：执行报告（attempt_02）

批准：用户 2026-11-06 原文「批准 CL102：I/O 诊断运行（一次 SSH）……」（attempt_01 的批准已于 11:19 用完，那次连接超时）。发送前再次向用户说明：结果只留在服务器上的 `result.json`，取回要另批；nvidia-smi 只在开始时读一次。用户当面确认现场后选择按批准原样发送。本报告只列读数，不做判断。

## 1. 发送前本机核对
| 项 | 读数 |
|---|---|
| 申请 `IO_DIAG_REQUEST.md` SHA-256 | `ff02c45c8f0ea0b9cbb9b00e265bccc8f143b6cd2b3e105bdb260fd1e06b3e9c` |
| stdin `io_diag.py` SHA-256（发送前重算） | `ed9de3d72ed596a09864dfe65d1276226dc7bdd253a3bd76225a6dec4a83016c`，与批准相符 |
| VPN NEWSLAB442；本机 ssh 进程；到服务器的 TCP 连接 | Connected；0；0 |

## 2. 执行
| 项 | 读数 |
|---|---|
| 命令 | 申请 §2 原样 |
| 本机时间 | 2026-11-06 11:44:12.005 → 11:47:28.927（+08:00），约 197 s |
| SSH 退出码 | **0** |
| stderr（42 B，逐字） | `Seed set to 20261006` 两行 |
| stdout（315 B，逐字） | 三组 `Loading training data...` / `Loaded 38063 samples from data/train-s02-batch-0007-autobot-full/h5` / `Data loaded` |

只用了这一次 SSH，没有重试、重连、发信号或清理。

stdout 的三组输出对应脚本里根 0007 的三次 `build_dataset`（先取样本总数一次，再 workers 0、workers 2 各一次）。stderr 两行对应两遍各一次 `seed_all`。按脚本，`main()` 只有在写完 `result.json` 后才返回 0；`result.json` 本身没有读到，所以它的内容和是否完整都没有核实。

## 3. 批准要求给出的各项
这些读数都写在服务器上的 `P/runtime/task_CL102_io_diag/result.json` 和 `log.jsonl` 里，这一次 SSH 没有取回（申请 §2）。以下各项**本地未获得**：
- lsblk、df、nproc、free 的原文；
- 根 0007 上 workers 0、workers 2 两遍各自的样本数、`__getitem__` 耗时（中位数、P90、合计）、collate 耗时、总吞吐；
- 根 0012 顺序读的 MB/s；
- 各阶段前后的 Cached；
- 开始时 nvidia-smi 上的他人进程。

结束时的 nvidia-smi：脚本不读，没有。最后一段（顺序读）之后的 Cached：脚本不记，只记了结束时的 `free -g`。P90 不在脚本的汇总字段里，但 `result.json` 的每批 `h5_each_s` 存有每个样本的耗时，取回后可以在本地算出。

## 4. 证据
目录 `cl102_postrun/evidence/io_diag/attempt_02/`

| 文件 | SHA-256 |
|---|---|
| `stdout.txt`（315 B） | `a1b015c3abbb4ea0f72fc7fcba1de7e85875f6e68ab5687fb8561bead323894c` |
| `stderr.txt`（42 B） | `fd5e50b954c2ff98fb87b30081a45b63cbf0e30c6c62b4d2e5e0d8e648dcbed1` |
| `SSH_EXIT.json` | `8d2f8893471aec718d120c8685d1ecb22e7703ac22a0470aa4872fc7e7005d21` |

## 5. 状态
- 服务器上新增 `P/runtime/task_CL102_io_diag/`（`log.jsonl`、`result.json`），未纳入账本预占。
- 本次批准的一次 SSH 已用完。读取 `result.json`／`log.jsonl` 需要新的批准。已停。
