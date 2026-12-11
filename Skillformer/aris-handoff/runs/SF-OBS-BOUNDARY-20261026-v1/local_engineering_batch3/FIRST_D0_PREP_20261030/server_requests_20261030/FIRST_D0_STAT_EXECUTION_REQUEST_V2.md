# 首个 D0 stat 执行请求 v2（已修复传输；仅准备，尚未提交批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`  
状态：`PREPARED_NOT_SUBMITTED / REQUIRES_UPLOAD_PASS / FRESH_REVIEW_REQUIRED / NOT AUTHORIZED / NOT EXECUTED`

本文件取代 v1 stat 申请作为未来候选；旧文件原样保留，不得执行其中的 PowerShell 文本管道。

## 1. 固定执行器与环境

- 执行器：`aris-handoff/tools/first_d0_server_request_runner_v2.py`
- 执行器 SHA-256：`14964b6479bddcc1d54b89297bf26155a22dca94170888313c98ade6e88fb6f5`
- 实际解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
- 版本：CPython 3.9.13
- 传输：`subprocess.Popen(..., stdin=PIPE, shell=False)`，`stat_execute_v1.sh` 的原始文件字节直接写入 SSH stdin；直接读取 returncode；stdout/stderr 二进制落盘。
- 本机证明：`RAW_TRANSPORT_PROOF_V1_20261030/REPORT.json`，SHA-256 `5446466655987233b28319cf99e9b637fc003200f0b0ebeae6c1ac0eafbd479f`。

## 2. 冻结输入与读取边界

- 服务器工具：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/stat_first_d0_shards_v1.py`
- 工具 SHA-256：`ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32`
- 命令记录：`stat_execute_v1.sh`
- 命令记录 SHA-256：`ca1643fd6ccd870b81a4ec67ca9f183fd6eaea36ba5291ea9bd656d99aa1293c`
- 唯一服务器输出：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_stat_v1_20261030`

只允许固定四个 DB 与固定 Las Vegas GPKG 的 `realpath/lstat`，以及读取 `/proc/sys/kernel/pid_max`。不得打开 DB/GPKG 内容、列目录、初始化 nuPlan/cache、读取轨迹/未来/label 或使用 GPU。

## 3. 启动门槛

必须先有 v2 上传 PASS 并在 policy 中登记。stat 自己再检查 `load1 <= 24.0`、`MemAvailable >= 8,388,608 KiB`、I/O PSI `some avg60 <= 10.0`、`full avg60 <= 5.0`；任一缺失、不可解析或超限均不创建 stat 输出目录。

上传目录、命令记录、服务器工具身份和 SHA、唯一输出路径、正整数 pid_max 任一不符就停止；不重试、不放宽、不清理。

## 4. 确切命令

未来只有在上传 PASS、fresh 复审 PASS、本申请最终 SHA 被用户明确批准、并在 policy 中只打开 stat 后，才允许执行一次：

```text
"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe" -I -B "D:\Codex\Skillformer\aris-handoff\tools\first_d0_server_request_runner_v2.py" stat
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_server_request_runner_v2.py",
  "stat"
]
```

唯一新的本地执行记录目录为：

```text
D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\STAT_V2_ATTEMPT1
```

目录必须不存在；每一步保留原始 stdout、stderr、直接 returncode、输入字节数和 SHA，不通过 PowerShell。

## 5. 输出与验收

成功时服务器新目录固定包含 `result.json`、`stat.raw.json`、`stat.stderr.txt`、`tool_exit_code.txt`、`pid_max.txt`。`result.json` 必须记录预检、工具 SHA、服务器 pid_max、四分片身份和总大小 `S`，以及固定 GPKG 身份和大小 `M`；四个 DB/GPKG 均须是普通单硬链接，`data_opened=false`、`directory_listed=false`。

SSH returncode 必须为 0，本地 stdout 必须含服务器回读的结果 JSON 和 SHA；断线、timeout、非零、stderr 异常或缺回读均判失败，不授权地图复查。失败不自动重试。

本申请不授权上传、地图复查、真实内容读取、mini、安装、GPU 或正式提取；当前 stat 与服务器连接 policy 均为 false，本文件尚未提交批准。
