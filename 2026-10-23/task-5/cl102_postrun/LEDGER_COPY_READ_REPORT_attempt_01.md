# 账本副本只读读取：执行报告（attempt_01）

批准：用户 2026-11-06 原文「批准 CL102：账本副本只读读取（一次 SSH）……」。现场由用户在发送前当面确认（VPN、其他会话、闲置终端）。

## 1. 发送前本机核对
| 项 | 读数 |
|---|---|
| 申请 `LEDGER_COPY_READ_REQUEST.md` SHA-256 | `8596f8bff8a1bbe2e1f6c127e54d586255b1d4e0c9375bd1d105683692f5ce89`，与批准相符 |
| stdin `ledger_copy_read.py` SHA-256（发送前重算） | `7e37cb1d85642ac6cee5e3376817c7735d2d81b0b44ea4d92ec24df1001f463c`，与批准相符 |
| VPN NEWSLAB442 | Connected |
| 本机 ssh 进程、到 10.4.42.243 的 TCP 连接 | 都没有 |
| 证据目录 | 发送前不存在，新建 |

## 2. 执行
| 项 | 读数 |
|---|---|
| 命令 | 申请 §2 原样（`cmd /d /s /c "ssh … /usr/bin/python3 -B -I -S - < ledger_copy_read.py …"`） |
| 本机时间 | 2026-11-06 11:17:11.176 → 11:17:26.628（+08:00），约 15.5 s |
| SSH 退出码 | **255** |
| stderr（逐字） | `ssh: connect to host 10.4.42.243 port 22: Connection timed out` |
| stdout | 0 B |

**SSH 没有连上服务器，远端脚本一行都没有运行。** 只用了这一次 SSH，没有重试、重连、发信号或清理。

## 3. 批准要求逐字给出的各项
没有远端输出，下列各项全部**未获得**：boot_id；uptime；PID 2553001 状态；socket 的 lstat；三个原文件的大小与 SHA；副本 SHA 是否一致；integrity_check 结果；autobot_training 阶段的上限、已提交、已预占字节；`autobot_training:formal-s20261006-main` 整行；全部 HELD 行；canonical SHA 与各表行数。

服务器上没有新建 `P/runtime/task_CL102_ledger_copy_read/`，也没有复制任何文件（连接未建立）。

## 4. 证据
目录 `cl102_postrun/evidence/ledger_copy_read/attempt_01/`

| 文件 | SHA-256 |
|---|---|
| `stdout.jsonl`（0 B） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `stderr.txt` | `a7e3f963c6712096600c005e8e61ab8bf9f30a5d809ed574782a8f3687fcf2cd` |
| `SSH_EXIT.json` | `725416ecc4e8809f0b6ad187a429f08e6c2c3c85835f9f8da558e9474b9f8e0e` |

## 5. 状态
本次批准的一次 SSH 已用完。再次发送需要新的批准。已停。
