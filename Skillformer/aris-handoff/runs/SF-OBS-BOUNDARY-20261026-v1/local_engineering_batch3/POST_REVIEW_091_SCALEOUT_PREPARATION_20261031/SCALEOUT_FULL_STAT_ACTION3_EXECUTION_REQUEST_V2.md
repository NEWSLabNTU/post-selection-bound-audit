# 全量 metadata stat 动作三执行请求 v2

状态：**仅本地准备；等待 Claude cross-family 复审；未批准、不得执行。**

合同：`SF-OBS-BOUNDARY-20261026-v1`。本请求只重发原请求 v1 的动作三 `full-stat`；已通过的 tools-upload 和 stat-request-upload 不重跑。它不授权正式提取、DB/GPKG 内容读取、mini、loader、模型、安装、GPU、科学分析、自动重试或清理。

## 1. 固定输入

- 执行器：`D:\Codex\Skillformer\aris-handoff\tools\scaleout_server_request_runner_v2.py`
- 执行器 SHA-256：`588531bff9d976e222a2a6fd418eea43d6948771782c7aa02eb32b85f244ac47`
- 固定解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`（CPython 3.9.13）
- 命令记录 `full_stat_execute_v1.sh`：`114d7d687a47ca1cf666f69e4f0e066f55caf87766f73245e658c7487cc8bffe`
- canonical 请求 `FULL_STAT_REQUEST_V3_20261031.json`：`098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`
- stat 工具 `stat_parent_shards_v3.py`：`19f4238a5b6e62d0206ce92bd97e068b37063ab39e493c89f59ebc1974e66009`
- helper `formal_frozen_parents_v1.py`：`fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377`
- 地图工具 `verify_server_parent_map_v4.py`：`3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368`

脚本、canonical 请求和三个服务器工具均未修改，SHA 与 v1 相同。Windows 端继续使用 `shell=False`；脚本原始字节送入 SSH stdin，stdout/stderr 二进制落本机唯一证据目录。

## 2. 已有状态与本次版本变化

- tools-upload 已验收 PASS；stat-request-upload 已验收 PASS。
- 首次 full-stat 的 `FULL_STAT_EXECUTE_V1_ATTEMPT1` 原样保留。它在服务器初始预检因 `load1=162.72` 和 I/O PSI 超限而停止，stat 工具没有启动。
- v2 唯一的运行逻辑变化是：full-stat 记录目录由 policy 中的 `full_stat_attempt_number` 决定，格式为 `FULL_STAT_EXECUTE_V2_ATTEMPT<n>`。
- `n` 必须是非布尔的正整数，且目标目录在本地必须完全不存在（包括不得是符号链接）；否则执行器在建立连接前拒绝。
- tools-upload 和 stat-request-upload 的记录目录及其逻辑保持 v1 不变。

当前候选编号为 `n=2`，对应目录 `FULL_STAT_EXECUTE_V2_ATTEMPT2`。该编号只是待复审的本地绑定，不是执行许可。

## 3. 每次尝试的授权规则

预检超限不算获得或消耗批准之外的新权限：它只结束当次明确批准的尝试，不产生自动重试权。后续每次尝试都必须：

1. 在 policy 中绑定新的正整数 `full_stat_attempt_number`；
2. 确认对应 `FULL_STAT_EXECUTE_V2_ATTEMPT<n>` 不存在；
3. 绑定本请求、执行器、脚本、request JSON 和工具的确切 SHA；
4. 由用户再次明确批准该编号的一次尝试，并确认另一主线当时没有服务器动作；
5. 只打开 full-stat 所需开关，返回后立即全部重新上锁。

一次批准不得用于其他编号，也不得授权重试、清理、放宽门槛或其他服务器动作。

## 4. 固定预检和读取边界

服务器开始时检查：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`；
- I/O PSI `some avg60 <= 10.0`；
- I/O PSI `full avg60 <= 5.0`。

任一不满足即停止，不运行 stat 工具、不重试、不清理。通过后只对 canonical 请求中的 3,295 个固定 DB 路径和 4 个固定 GPKG 做 `realpath/lstat`；不打开 DB/GPKG 内容、不列目录、不访问 `data/h5` 或 `runtime`，服务器上不写文件。

远端包装和超时不变：`nice -n 19`、`timeout -k 5 900`、`env -i`、Python `-E -s -B`、`choom -n 1000 --`；本机等待上限 960 秒。预计 2–8 分钟，最坏 15 分钟硬停。

## 5. 获批后的确切本机命令

仅在 Claude 复审 PASS、用户明确批准指定编号并按键更新 policy 后，运行一次：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_server_request_runner_v2.py' 'full-stat'
```

## 6. 验收与停止

runner exit 0 不等于验收 PASS。必须同时满足：returncode 0、无 transport error、stdin stream complete；stdout 是 canonical `skillformer_parent_shard_stat_report_v3`；352/3,295/4 计数完全一致；每个父日志、DB 路径和地图身份与请求逐项相等；`data_opened=false`、`map_content_opened=false`、`directory_listed=false`。

任何预检超限、失败、超时、身份不符或 SSH 断线都停止并保留本地证据，不重试、不清理、不放宽。只有完整验收 PASS 后才可另行准备后续动作。

本请求本身不是执行授权。
