# 取回 I/O 诊断结果：执行报告（fetch_01）

批准：用户 2026-11-06 原文「批准 CL102：取回 I/O 诊断结果（一次只读 SSH）……」。现场由用户在发送前当面确认。

## 结论
**两个文件没有取回。** 这一次 SSH 只在服务器上运行了 `sha256sum`，`cat` 没有在服务器上运行。原因是我的命令写法错误，见 §2。批准的一次 SSH 已用完，没有重试。

## 1. 发送前本机核对
VPN NEWSLAB442 Connected；本机 ssh 进程 0；到 10.4.42.243 的 TCP 连接 0；证据目录发送前不存在。

## 2. 实际执行了什么
我发出的本机命令（PowerShell 中）：
```
cmd /d /s /c "ssh -n … thsxw@10.4.42.243 sha256sum P/…/result.json P/…/log.jsonl && cat P/…/result.json P/…/log.jsonl 1> …\fetch_01\stdout.raw 2> …\fetch_01\stderr.txt"
```
远端命令没有加引号，**本机的 cmd 把 `&&` 当成了自己的命令分隔符**，于是：
1. `ssh -n … sha256sum <两个文件>`：这是唯一的一次 SSH，远端只运行了 `sha256sum`，只读。它的输出没有被重定向，打印在了本机控制台上（原文见 §3）。
2. 之后 cmd 在**本机**运行 `cat … 1> stdout.raw 2> stderr.txt`。cmd 的 PATH 里没有 `cat`，所以它立即失败，没有读写任何文件。stderr.txt 原文：`'cat' is not recognized as an internal or external command, operable program or batch file.`

服务器上没有写、删、改任何文件，也没有运行 `sha256sum` 以外的命令。PowerShell 记录到的退出码 1 是本机 `cat` 失败的退出码；ssh 自身的退出码没有单独记录下来。

## 3. 读到的内容（服务器 sha256sum 原文，从本机控制台抄存）
```
1fc676976a4b17c315d46c8a1e46be4902af17216bb4114eac7ba747756df356  /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL102_io_diag/result.json
6dc71de5a0c6e68e9da663195feaebac1850117a3d93d6123eb395400ef0d648  /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL102_io_diag/log.jsonl
```
两个文件在服务器上都存在、可读。文件内容没有取回，所以本机重算 SHA 无从比对。

## 4. 批准要求给出的各项
lsblk（含 ROTA）、df、nproc、free 原文；根 0007 两遍的样本数、`__getitem__` 中位数／P90／合计、collate 合计、吞吐；根 0012 顺序读 MB/s；各阶段的 Cached：**全部未获得**。

## 5. 证据
目录 `cl102_postrun/evidence/io_diag/fetch_01/`

| 文件 | 说明 | SHA-256 |
|---|---|---|
| `stdout.raw` | 0 B（本机 cat 未运行） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `stderr.txt` | 本机 cmd 的报错 | `50485a05ec5db1dd638b767f59ffa545da1fcb91c30c63c0f4e7e5397e20353d` |
| `SSH_EXIT.json` | 本机时间 11:49:37.001 → 11:49:37.884（+08:00），exit_code 1（本机 cat） | `3359621a9ce4c39fc9257e575f0cfd78b4de9eba9bf40f94549279f7f5c01827` |
| `server_sha256sum_console.txt` | §3 两行，从控制台抄存 | 见文件 |

## 6. 再取一次时的写法（未执行，需新批准）
在 cmd 里把 `&&` 转义成 `^&^&`，让 cmd 原样传给 ssh，由远端 shell 解析。发送前先在本机、不连服务器的情况下，用 `echo` 代替 `ssh`，确认 cmd 实际传出的参数和重定向是否正确。
