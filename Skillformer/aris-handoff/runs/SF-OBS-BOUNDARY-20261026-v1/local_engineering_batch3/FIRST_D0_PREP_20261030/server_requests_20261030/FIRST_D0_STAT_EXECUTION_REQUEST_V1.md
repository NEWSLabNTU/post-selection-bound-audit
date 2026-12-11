# 首个 D0 stat 执行请求 v1（待单独批准，尚未执行）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`（D0 / `train_vegas_1`）  
状态：`PENDING_EXPLICIT_USER_APPROVAL / REQUIRES_UPLOAD_PASS / NOT EXECUTED`

本请求只允许固定四个 DB 的 metadata-only `realpath/lstat`、固定 Las Vegas GPKG 的一次 `realpath/lstat`，以及读取 `/proc/sys/kernel/pid_max`。不打开 DB 或 GPKG 内容，不列目录，不读轨迹/未来/label，不运行 nuPlan，不用 GPU。

## 1. 绑定项

- 已上传工具：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/stat_first_d0_shards_v1.py`
- 工具 SHA-256：`ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32`
- 命令记录：`stat_execute_v1.sh`
- 命令记录 SHA-256：`ca1643fd6ccd870b81a4ec67ca9f183fd6eaea36ba5291ea9bd656d99aa1293c`
- 唯一新输出目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_stat_v1_20261030`

命令记录只负责预检、调用已复审工具、固定 GPKG 的额外 `lstat`、读取 pid_max 和封装验收结果；不是研究实现代码。GPKG 只取文件身份，以便同时得到后续硬限额所需的 `M`，不读取其内容。

## 2. 启动与停止门槛

必须同时满足 `load1 <= 24.0`、`MemAvailable >= 8,388,608 KiB`、I/O PSI `some avg60 <= 10.0`、`full avg60 <= 5.0`。缺失、无法解析或超限立即停止且不创建输出目录。

此外，上传目录及工具不得是符号链接；工具须为普通单硬链接且 SHA 完全匹配；输出目录必须不存在；`pid_max` 必须可读为正整数字符串。任一失败均停止，不重试、不放宽。

## 3. 确切命令

运行目录固定为 `D:\Codex\Skillformer`，使用 PowerShell 7。只有上传验收 PASS 且本请求文件的 SHA 被用户明确批准后，才可执行一次：

```powershell
Set-Location 'D:\Codex\Skillformer'
$payload = 'aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\stat_execute_v1.sh'
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $payload).Hash.ToLowerInvariant() -ne 'ca1643fd6ccd870b81a4ec67ca9f183fd6eaea36ba5291ea9bd656d99aa1293c') { throw 'stat command-record SHA mismatch' }
$ssh = 'C:\Windows\System32\OpenSSH\ssh.exe'
$sshOptions = @('-F','none','-T','-x','-o','BatchMode=yes','-o','IdentitiesOnly=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=2','-o','ForwardAgent=no','-o','ClearAllForwardings=yes')
$remoteRunner = '/usr/bin/nice -n 19 /usr/bin/timeout -k 5 180 /usr/bin/env -i PATH=/usr/bin:/bin HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t /bin/bash --noprofile --norc -s'
Get-Content -Raw -Encoding utf8 $payload | & $ssh @sshOptions 'thsxw@10.4.42.243' $remoteRunner
if ($LASTEXITCODE -ne 0) { throw "stat action failed: $LASTEXITCODE" }
```

## 4. 输出与验收

成功时目录中固定留下：

```text
result.json
stat.raw.json
stat.stderr.txt
tool_exit_code.txt
pid_max.txt
```

`result.json` 必须记录：预检四指标及阈值、工具完整 SHA、服务器 `pid_max`、四个固定分片的 path/size/mtime/ctime/device/inode/hard_links、总大小 `S`，以及固定 GPKG 的相同文件身份和大小 `M`。四个 DB 和 GPKG 都必须是普通单硬链接；`data_opened=false`、`directory_listed=false`；四条 DB path 必须与工具中固定顺序完全一致。

命令末尾把 `result.json` 全文及 `result.json`、raw stat、pid_max、服务器工具的 SHA 回读到本地。工具非零时保留 stderr、退出码和 pid_max 的 pending/final记录后停止；不自动清理或重试。该结果只用于生成地图复查白名单和硬限额，不授权地图复查或提取。
