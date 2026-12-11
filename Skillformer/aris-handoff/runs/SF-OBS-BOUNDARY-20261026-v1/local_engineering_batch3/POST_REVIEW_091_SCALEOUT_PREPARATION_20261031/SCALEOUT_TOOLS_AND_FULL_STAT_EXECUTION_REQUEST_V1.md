# 规模化工具上传与全量 metadata stat 执行请求 v1

状态：**仅本地准备；未复审、未批准、不得执行。** 本文件包含三个彼此独立的服务器动作。每个动作均须先取得 Claude cross-family 复审 PASS，再由用户逐项明确批准；一次批准不能自动授权后续动作。当前 `execution_policy.json` 中所有动作开关均为 `false`。

合同：`SF-OBS-BOUNDARY-20261026-v1`。本请求不授权正式提取、DB/GPKG 内容读取、mini、loader、模型、安装、GPU、科学分析、重试或清理。

## 1. 固定文件与 SHA-256

本机执行器：

- `D:\Codex\Skillformer\aris-handoff\tools\scaleout_server_request_runner_v1.py`
- SHA-256：`eec570b62df6d6bb7795f113f4b6eb22fd233de57519d34c114d99f3f78f9930`
- 固定解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`（CPython 3.9.13）
- Windows 端始终 `shell=False`；`.sh` 以原始字节送入 SSH stdin；SCP 也用直接 argv，不经 `cmd.exe` 或 PowerShell 命令文本。

待上传工具：

- `formal_frozen_parents_v1.py`：`fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377`
- `stat_parent_shards_v3.py`：`19f4238a5b6e62d0206ce92bd97e068b37063ab39e493c89f59ebc1974e66009`
- `verify_server_parent_map_v4.py`：`3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368`

全量 stat canonical 请求：

- `FULL_STAT_REQUEST_V3_20261031.json`
- SHA-256：`098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`
- 大小：650,308 B；352 个父日志（D0 174、V0 133、A 45；B 0），3,295 个固定 DB 路径，4 个固定 GPKG。
- `parents.csv`：`ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca`

命令记录：

- `scaleout_tools_upload_prepare_v1.sh`：`bdb9ea1f13be8939da1257b076c17fb553d3fcdcc7792f871238ad03e36e4618`
- `scaleout_tools_upload_finalize_v1.sh`：`408185af5160ef49b2344389bdd9de914a372dc2f44bd8cba6f878f3ed15534c`
- `full_stat_request_upload_prepare_v1.sh`：`b26847054555c85b22b35ae4a41baa09c31b0434a9ec9ef1f244ebd13401794f`
- `full_stat_request_upload_finalize_v1.sh`：`b317e84ad0a69bc0e6dae97791bb76a77e591b068aa3da5618874b86e9390972`
- `full_stat_execute_v1.sh`：`114d7d687a47ca1cf666f69e4f0e066f55caf87766f73245e658c7487cc8bffe`

所有服务器 Python 工具调用固定为 `python -E -s -B`，明确不使用 `-I`；helper 与调用工具位于同一目录。

## 2. 共同资源预检与停止规则

每个动作开始前均检查四项；任一不满足即拒绝，不写后续内容、不重试、不清理：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`；
- I/O PSI `some avg60 <= 10.0`；
- I/O PSI `full avg60 <= 5.0`。

用户批准时还需确认：另一主线当时没有服务器动作。动作三预计 2–8 分钟、硬超时 15 分钟；距离另一主线下一次 preflight/launch 不足 20 分钟时不得启动动作三。任何动作只运行一次；失败保留 `.partial` 或本地证据，等待用户决定。

## 3. 动作一：tools-upload

只写本线新目录：

- partial：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/tools_post091_v1.partial`
- final：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/tools_post091_v1`

三个工具先以 `.partial` 名上传；finalize 对每个文件重新计算完整 SHA，要求普通文件、非符号链接、单硬链接，随后原子改名、设为 mode 400，再逐个回读 SHA/nlink/mode。预计 1–3 分钟；prepare/finalize 的远端单步上限各 180 秒，本地封套各 240 秒。

经批准后的确切 PowerShell argv：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_server_request_runner_v1.py' 'tools-upload'
```

验收：所有步骤 returncode 0、无 transport error、stdin stream complete；stdout 中三项 `TOOL_READBACK` 的路径、完整 SHA、`hard_links=1`、`mode=400` 全部一致。执行器的传输成功不自动等于验收 PASS。

## 4. 动作二：stat-request-upload

只写本线新目录：

- partial：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/full_stat_v3_20261031.partial`
- final：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/full_stat_v3_20261031/request.json`

finalize 要求 canonical 请求的完整 SHA 为 `098d5374…1647`、普通非链接文件、单硬链接、mode 400，并打印完整回读值。预计 1–3 分钟；prepare/finalize 的远端单步上限各 180 秒，SCP 本地上限 300 秒。

经批准后的确切 PowerShell argv：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_server_request_runner_v1.py' 'stat-request-upload'
```

验收：三步 returncode 0、无 transport error、stdin stream complete；stdout 的路径、完整 SHA、650,308 B、单硬链接、mode 400 全部一致。

## 5. 动作三：full-stat

前置条件：动作一和动作二分别已登记 PASS，另一主线静默窗口满足第 2 节。该动作在服务器上**不写文件**；stdout 二进制直接回传到本机唯一证据目录。它只对请求中固定的 3,295 个 DB 路径和 4 个 GPKG 做 `realpath/lstat`，并读取本线中的固定 request、parents.csv、tool/helper；不打开 DB/GPKG 内容、不列目录、不访问 `data/h5` 或 `runtime`。

服务器确切工具调用（由固定 `.sh` 展开）：

```text
/usr/bin/choom -n 1000 -- /mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python -E -s -B /mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/tools_post091_v1/stat_parent_shards_v3.py /mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/full_stat_v3_20261031/request.json 098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647
```

整个远端 bash 由 `nice -n 19` 和 `timeout -k 5 900` 包装；本机等待上限 960 秒。预计 2–8 分钟，最坏 15 分钟硬停。

经批准后的确切 PowerShell argv：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_server_request_runner_v1.py' 'full-stat'
```

验收必须同时满足：returncode 0、无 transport error、stdin stream complete；stdout 是 canonical `skillformer_parent_shard_stat_report_v3`；352/3,295/4 计数完全一致；每个父日志的角色/archive/city/分片数、每个 DB 路径与大小、每个地图的 location/version/path/大小/批准 SHA 均与请求逐项相等；`data_opened=false`、`map_content_opened=false`、`directory_listed=false`。任何不一致均停止，不重试、不清理、不生成提取请求。

## 6. policy 与记录要求

每次仅打开当前动作所需的一个动作开关，同时绑定本文件 SHA、执行器 SHA、相应 `.sh` 和输入文件 SHA、用户批准原话及复审回复 SHA。其他动作、真实内容读取、提取、mini、安装、GPU、loader、模型和科学分析保持 false。动作返回后必须先全部重新上锁，再解读本地回执。记录目录固定且必须事先不存在：

- 动作一：`SCALEOUT_TOOLS_UPLOAD_V1_ATTEMPT1`
- 动作二：`FULL_STAT_REQUEST_UPLOAD_V1_ATTEMPT1`
- 动作三：`FULL_STAT_EXECUTE_V1_ATTEMPT1`

本请求本身不是执行授权。
