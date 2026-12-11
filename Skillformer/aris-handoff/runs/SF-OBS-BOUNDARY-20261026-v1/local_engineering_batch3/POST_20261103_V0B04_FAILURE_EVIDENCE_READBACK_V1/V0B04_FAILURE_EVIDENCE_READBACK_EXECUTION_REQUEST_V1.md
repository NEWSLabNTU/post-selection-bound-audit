# v0b04 失败父日志固定工程证据只读回传请求 v1

状态：`PENDING_CLAUDE_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`

## 1. 目的与边界

仅为查明 v0b04 第 19 个父日志 `2021.07.22.17.54.22_veh-17` 的工程失败原因，回传我们自己的工作目录中 5 个固定文件。只做工程核对，不作科学分析。

- 固定远端根：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/v0b04/2021.07.22.17.54.22_veh-17`
- 固定白名单及完整读取上限：
  - `stderr.bin`：1,048,576 B
  - `stdout.bin`：1,048,576 B
  - `supervisor_receipt.json`：8,388,608 B
  - `gnu_time.txt`：65,536 B
  - `supervisor_exit_code.txt`：64 B
- 每个文件读取前必须确认：存在、普通文件、不是符号链接、大小不超限；不符合即失败，不截断、不冒充完整。
- 不列目录，不读取 DB、地图、`.npy`、其他数组、formal output、排除文件、B、mini、`data/h5`、`runtime` 或另一主线文件。
- 不运行 loader，不使用 GPU，不在服务器写入任何文件。

## 2. 固定实现与 SHA-256

- 只读脚本：`v0b04_failure_evidence_readback_v1.sh`
  - SHA-256：`8cd52e121322f346a23f643d8fb6f75f0b78fc173fb91e6c5ef638e5205795e4`
- runner：`D:\Codex\Skillformer\aris-handoff\tools\v0b04_failure_evidence_readback_runner_v1.py`
  - SHA-256：`8dec336578e635c5b3bf89ff8472ce539f8d619ef2aa10cbe2f2fb8cad37d591`
- gate：`D:\Codex\Skillformer\aris-handoff\tools\update_v0b04_failure_evidence_readback_gate_v1.py`
  - SHA-256：`a80465cd735718929452c2ec23deed8672b4572db8766c562d53b5bd1223811b`
- 原始字节 SSH transport：`first_d0_server_request_runner_v3.py`
  - SHA-256：`2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`

## 3. 未来批准所需条件

本文件不是执行授权。Claude 复审 PASS 后，仍须用户另行批准，并确认：

- 另一主线当前没有服务器动作；
- 下一次 preflight/launch 至少 20 分钟以后；
- 新的 occupancy window 由用户担保且尚未释放；
- VPN 已连接、本机保持唤醒；
- approval JSON 绑定本请求、runner、脚本和 Claude 回复的完整 SHA，`review_status=PASS`。

gate 只允许一次尝试，只打开 `runner_action_execution_authorized`、`server_connection_authorized`、`failure_evidence_read_authorized`。其余授权开关必须保持 false。

## 4. 服务端预检与读取命令

远端脚本在任何目标文件读取前只采样一次四项门槛：

- `load1 <= 24`
- `MemAvailable >= 8 GiB`
- I/O PSI `some avg10 <= 10`
- I/O PSI `full avg10 <= 5`

任一字段缺失、格式错误或超限即失败，不读取目标文件、不重试、不放宽。实际调用固定为低优先级、清洁环境，远端上限 120 秒：

`/usr/bin/nice -n 19 /usr/bin/timeout -k 5 120 /usr/bin/env -i PATH=/usr/bin:/bin HOME=<本线tmp> LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=<本线tmp> /bin/bash --noprofile --norc -s`

脚本以原始字节从 stdin 传给 SSH；stdout/stderr 以二进制直接落入本机唯一证据目录。本机 runner 上限 150 秒。

## 5. 确切执行命令（待另行批准）

只对下面这一条命令申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\v0b04_failure_evidence_readback_runner_v1.py'
```

执行前另用不带参数的 `rasdial` 做 VPN 检查；它不使用 SSH、不连接 22 端口。若输出没有 `NEWSLAB442` 或命令报错，则不 open、不启动 runner，等待用户手工处理。

每个动作只运行一次。runner 返回或提权被拒后，必须先 close 并确认全部开关恢复 false、`execution_forbidden=true`，再读取证据。失败、断线、超时或状态未知均不重试、不清理、不自动重连。

## 6. 验收条件

- runner、请求、脚本、gate、transport 的 SHA 全部匹配；
- 服务端退出码和 SSH 返回码均为 0；
- 远端 stderr 为空；
- 输出中恰好包含一次预检、5 个白名单文件及 `READBACK_COMPLETE`，没有额外文件；
- 每个文件完整 base64 解码，字节数和远端 SHA 一致；
- 本地重新计算 SHA，并在 `SUMMARY.json` 固定记录；
- `stderr.bin`、监督器回执和资源记录只用于工程原因核对，不打开任何数值数组；
- 报告明确列出读取的 5 个文件、大小、SHA、四项预检值、SSH 起止时间及工程结论。

任何条件不满足均不得登记 PASS。该只读回传不授权修复、重跑 v0b04、准备下一批或读取其他证据。
