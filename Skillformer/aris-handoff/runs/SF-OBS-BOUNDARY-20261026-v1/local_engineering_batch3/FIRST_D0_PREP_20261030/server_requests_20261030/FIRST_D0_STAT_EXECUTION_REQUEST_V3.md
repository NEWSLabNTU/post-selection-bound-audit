# 首个 D0 stat 执行请求 v3（仅本地准备；等待 Claude diff 复审与用户再次批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`  
状态：`PREPARED_NOT_SUBMITTED / CLAUDE_DIFF_REVIEW_REQUIRED / NOT AUTHORIZED / NOT EXECUTED`

本文件取代 v2 stat 申请作为未来候选。v2 申请、v2 执行器及 `STAT_V2_ATTEMPT1` 原样保留；v2 首次尝试只因 `load1=26.18 > 24.0` 被预检拒绝，未启动 stat 工具，也未得到 S/M。用户决定不放宽门槛、不立即重试；只有另一主线驱动结束、Claude 完成本次 v3-v2 diff 复审且用户再次明确批准后，才可考虑执行本申请。

## 1. 固定执行器、最小差异与环境

- 执行器：`aris-handoff/tools/first_d0_server_request_runner_v3.py`
- 执行器 SHA-256：`2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`
- v2 执行器（保留）：`aris-handoff/tools/first_d0_server_request_runner_v2.py`
- v2 执行器 SHA-256：`14964b6479bddcc1d54b89297bf26155a22dca94170888313c98ade6e88fb6f5`
- 完整 diff：`FIRST_D0_SERVER_REQUEST_RUNNER_V3_V2_FULL.diff`
- 完整 diff SHA-256：`45739bb60b44cb241854fe396065c3687120a77faeacaeb306d502561d7c4cbb`
- v3 相对 v2 只改变：文件头版本标识、stat 本地记录目录 `STAT_V2_ATTEMPT1` → `STAT_V3_ATTEMPT1`、stat 汇总 schema `skillformer_first_d0_stat_v2_summary` → `skillformer_first_d0_stat_v3_summary`、usage 中的执行器文件名。其余字节和逻辑不变。
- 实际解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
- 版本：CPython 3.9.13
- 传输保持不变：`subprocess.Popen(..., stdin=PIPE, shell=False)`；`stat_execute_v1.sh` 的原始文件字节直接写入 SSH stdin；直接读取 returncode；stdout/stderr 二进制落盘。

本次只允许对 v3 执行器做本地语法编译检查和输入 SHA 核对；不得调用 `local-proof`、`upload` 或 `stat`，不得连接服务器。

## 2. 冻结输入与读取边界

- 服务器工具：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/stat_first_d0_shards_v1.py`
- 本地/已上传工具 SHA-256：`ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32`
- 命令记录：`stat_execute_v1.sh`
- 命令记录 SHA-256：`ca1643fd6ccd870b81a4ec67ca9f183fd6eaea36ba5291ea9bd656d99aa1293c`
- 唯一服务器输出：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_stat_v1_20261030`

`stat_execute_v1.sh` 和服务器上的工具均未修改，SHA 保持不变。未来执行时只允许固定四个 DB 与固定 Las Vegas GPKG 的 `realpath/lstat`，以及读取 `/proc/sys/kernel/pid_max`。不得打开 DB/GPKG 内容、列目录、初始化 nuPlan/cache、读取轨迹/未来/label 或使用 GPU；不得访问 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5` 或另一主线的 `runtime`。

## 3. 启动前置条件与门槛

以下条件缺一不可：

1. 另一主线驱动已经结束，并由用户明确确认；
2. Claude 对 `FIRST_D0_SERVER_REQUEST_RUNNER_V3_V2_FULL.diff` 及本申请完成复审，结论允许继续；
3. 用户明确批准本申请当时的完整 SHA、v3 执行器 SHA 和未改命令记录 SHA；
4. policy 只为本次 stat 打开所需开关，上传、地图、提取、mini、安装和 GPU 保持 false；
5. `STAT_V3_ATTEMPT1` 和固定服务器输出目录均不存在；任一已存在即拒绝，不清理；
6. v2 上传 PASS 仍在 policy 中登记，固定输入 SHA 重新核对一致。

stat 保持原门槛，不放宽：`load1 <= 24.0`、`MemAvailable >= 8,388,608 KiB`、I/O PSI `some avg60 <= 10.0`、`full avg60 <= 5.0`。任一缺失、不可解析或超限均不创建 stat 服务器输出目录，停止且不重试。

上传目录、命令记录、服务器工具身份和 SHA、唯一输出路径、正整数 pid_max 任一不符同样停止；不重试、不放宽、不清理。

## 4. 确切命令

仅在第 3 节全部满足并获得新的逐项批准后，允许用 PowerShell 调用运算符 `&` 将各 argv 作为独立参数直接启动一次；不得使用 `cmd.exe`，不得拼接子进程命令字符串：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\first_d0_server_request_runner_v3.py' 'stat'
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_server_request_runner_v3.py",
  "stat"
]
```

唯一新的本地执行记录目录为：

```text
D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\STAT_V3_ATTEMPT1
```

该目录在执行前必须不存在。v2 目录 `STAT_V2_ATTEMPT1` 必须原样保留。若未来执行，每一步须保留原始 stdout、stderr、直接 returncode、输入字节数和 SHA，不通过 PowerShell 文本管道。

## 5. 输出与验收

成功时服务器新目录固定包含 `result.json`、`stat.raw.json`、`stat.stderr.txt`、`tool_exit_code.txt`、`pid_max.txt`。`result.json` 必须记录预检、工具 SHA、服务器 pid_max、四分片身份和总大小 `S`，以及固定 GPKG 身份和大小 `M`；四个 DB/GPKG 均须是普通单硬链接，`data_opened=false`、`directory_listed=false`。

SSH returncode 必须为 0，本地 stdout 必须含服务器回读的结果 JSON 和 SHA；断线、timeout、非零、stderr 异常或缺回读均判失败，不授权地图复查。执行器自己的 PASS 不等于最终验收；须逐项核对本节后才能登记 `stat_status=PASS`。实际 S、M 仍须与历史值 `765,145,088 B`、`523,767,808 B` 比较；任一不一致，或文件名、分片数、身份不符，停止并由用户决定。

本申请当前不构成执行授权，不授权上传、地图复查、真实内容读取、mini、安装、GPU 或正式提取。所有执行开关必须保持 false，直到用户未来针对本申请作出新的明确批准。
