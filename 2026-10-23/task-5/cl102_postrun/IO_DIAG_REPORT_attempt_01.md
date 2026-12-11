# I/O 诊断运行：执行报告（attempt_01）

批准：用户 2026-11-06 原文「批准 CL102：I/O 诊断运行（一次 SSH）……」。发送前已向用户说明：按申请，这一次 SSH 只把结果写到服务器上的 `result.json`，取回要另批；工具只在开始时读一次 nvidia-smi，最后一段之后不记 Cached。用户选择「按批准原样发送」，并当面确认了现场。

## 1. 发送前本机核对
| 项 | 读数 |
|---|---|
| 申请 `IO_DIAG_REQUEST.md` SHA-256 | `ff02c45c8f0ea0b9cbb9b00e265bccc8f143b6cd2b3e105bdb260fd1e06b3e9c` |
| stdin `io_diag.py` SHA-256（发送前重算） | `ed9de3d72ed596a09864dfe65d1276226dc7bdd253a3bd76225a6dec4a83016c`，与批准相符 |
| VPN NEWSLAB442 | Connected |
| 本机 ssh 进程、到 10.4.42.243 的 TCP 连接 | 都没有 |
| 证据目录 | 发送前不存在，新建 |

## 2. 执行
| 项 | 读数 |
|---|---|
| 命令 | 申请 §2 原样 |
| 本机时间 | 2026-11-06 11:19:36.791 → 11:19:52.284（+08:00），约 15.5 s |
| SSH 退出码 | **255** |
| stderr（逐字） | `ssh: connect to host 10.4.42.243 port 22: Connection timed out` |
| stdout | 0 B |

**SSH 没有连上服务器，io_diag 一行都没有运行。** 只用了这一次 SSH，没有重试、重连、发信号或清理。GPU 没有被占用（没有任何远端进程）。

## 3. 批准要求给出的各项
没有远端运行，下列各项全部**未获得**：lsblk、df、nproc、free 的原文；根 0007 上 workers 0 和 workers 2 两遍的样本数、`__getitem__` 耗时（中位数、P90、合计）、collate 耗时、总吞吐；根 0012 顺序读的 MB/s；各阶段前后的 Cached；运行开始和结束时 nvidia-smi 上的他人进程。

服务器上没有新建 `P/runtime/task_CL102_io_diag/`。

## 4. 证据
目录 `cl102_postrun/evidence/io_diag/attempt_01/`

| 文件 | SHA-256 |
|---|---|
| `stdout.txt`（0 B） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `stderr.txt` | `a7e3f963c6712096600c005e8e61ab8bf9f30a5d809ed574782a8f3687fcf2cd` |
| `SSH_EXIT.json` | `fb7b0bdd0c737d625a99663761a5a097d5653acc1b0271007d3d74ca87a5fc87` |

## 5. 状态
本次批准的一次 SSH 已用完，再次发送需要新的批准。同日 11:17 的账本副本只读 SSH 也是同样的连接超时（`LEDGER_COPY_READ_REPORT_attempt_01.md`）。已停。
