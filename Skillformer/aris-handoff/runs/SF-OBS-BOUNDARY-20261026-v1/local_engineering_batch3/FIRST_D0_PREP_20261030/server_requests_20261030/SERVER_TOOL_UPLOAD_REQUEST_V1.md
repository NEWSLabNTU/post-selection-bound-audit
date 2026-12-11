# 服务器工具上传请求 v1（待逐项批准，尚未执行）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
动作：仅上传三个已复审工具到本线工作目录  
状态：`PENDING_EXPLICIT_USER_APPROVAL / NOT EXECUTED`

本请求不授权 stat、地图复查、真实数据读取、mini、安装、GPU 或正式提取。私钥及其路径不写入命令、文件或日志；连接沿用 Windows OpenSSH 的默认身份文件。

## 1. 冻结输入

| 本地文件 | SHA-256 | 复审状态 |
|---|---|---|
| `aris-handoff/tools/stat_first_d0_shards_v1.py` | `ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32` | 075 单项 PASS |
| `aris-handoff/tools/verify_server_parent_map_v2.py` | `c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294` | 075 单项 PASS |
| `aris-handoff/tools/proc_io_supervisor_v4.py` | `cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f` | 076 Claude Opus 5.5 cross-family PASS，5/5 补测条件已满足 |

本请求的两个远端命令记录不是研究实现代码，不修改以上工具：

| 命令记录 | SHA-256 |
|---|---|
| `upload_preflight_prepare_v1.sh` | `2aa62c0caa2fe69653b0c54e8d840d2acf5593b39b64d1beb133ddadcab959c0` |
| `upload_finalize_readback_v1.sh` | `32d4e59f982f3cd476fecded356c3ffe153bd5d7a2b9825e2370511990dcec0a` |

## 2. 唯一服务器写入范围

只允许新建并写入：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/stat_first_d0_shards_v1.py
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/verify_server_parent_map_v2.py
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/proc_io_supervisor_v4.py
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/UPLOAD_READBACK_V1.txt
```

传输期间只允许同目录的三个 `*.partial` 和 `UPLOAD_READBACK_V1.txt.pending`。不得写数据集目录、另一主线目录、用户 home 或本线工作根之外的路径。若目标目录已存在、任一 partial 已存在、SHA 不符、路径是链接或硬链接数不为 1，立即停止；不覆盖、不删除、不重试。失败留下的 partial 只报告，清理须另行决定。

## 3. 启动门槛

准备和最终落盘各自重新预检，四项必须同时成立：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`；
- `/proc/pressure/io` 的 `some avg60 <= 10.0`；
- `/proc/pressure/io` 的 `full avg60 <= 5.0`。

任一指标缺失、无法解析或超限均不启动下一步。连接、哈希和传输均以 `nice -n 19`/固定 timeout 约束；不用 GPU。

## 4. 确切命令

运行目录固定为 `D:\Codex\Skillformer`，使用 PowerShell 7。只有本请求文件的 SHA 被用户明确批准后，才可按顺序执行一次：

```powershell
Set-Location 'D:\Codex\Skillformer'
$ErrorActionPreference = 'Stop'
$ssh = 'C:\Windows\System32\OpenSSH\ssh.exe'
$scp = 'C:\Windows\System32\OpenSSH\scp.exe'
$hostName = 'thsxw@10.4.42.243'
$sshOptions = @('-F','none','-T','-x','-o','BatchMode=yes','-o','IdentitiesOnly=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=2','-o','ForwardAgent=no','-o','ClearAllForwardings=yes')
$scpOptions = @('-F','none','-B','-q','-o','IdentitiesOnly=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=2','-o','ForwardAgent=no','-o','ClearAllForwardings=yes')
$remoteRunner = '/usr/bin/nice -n 19 /usr/bin/timeout -k 5 120 /usr/bin/env -i PATH=/usr/bin:/bin HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t /bin/bash --noprofile --norc -s'

$inputs = @(
  @('aris-handoff\tools\stat_first_d0_shards_v1.py','ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32','stat_first_d0_shards_v1.py'),
  @('aris-handoff\tools\verify_server_parent_map_v2.py','c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294','verify_server_parent_map_v2.py'),
  @('aris-handoff\tools\proc_io_supervisor_v4.py','cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f','proc_io_supervisor_v4.py')
)
foreach ($row in $inputs) {
  $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $row[0]).Hash.ToLowerInvariant()
  if ($actual -ne $row[1]) { throw "local SHA mismatch: $($row[0])" }
}
$commandRecords = @(
  @('aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\upload_preflight_prepare_v1.sh','2aa62c0caa2fe69653b0c54e8d840d2acf5593b39b64d1beb133ddadcab959c0'),
  @('aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\upload_finalize_readback_v1.sh','32d4e59f982f3cd476fecded356c3ffe153bd5d7a2b9825e2370511990dcec0a')
)
foreach ($row in $commandRecords) {
  $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $row[0]).Hash.ToLowerInvariant()
  if ($actual -ne $row[1]) { throw "command-record SHA mismatch: $($row[0])" }
}

Get-Content -Raw -Encoding utf8 'aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\upload_preflight_prepare_v1.sh' | & $ssh @sshOptions $hostName $remoteRunner
if ($LASTEXITCODE -ne 0) { throw "remote upload preflight/prepare failed: $LASTEXITCODE" }

foreach ($row in $inputs) {
  $destination = $hostName + ':/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/' + $row[2] + '.partial'
  & $scp @scpOptions $row[0] $destination
  if ($LASTEXITCODE -ne 0) { throw "scp failed: $($row[0])" }
}

Get-Content -Raw -Encoding utf8 'aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\upload_finalize_readback_v1.sh' | & $ssh @sshOptions $hostName $remoteRunner
if ($LASTEXITCODE -ne 0) { throw "remote finalize/readback failed: $LASTEXITCODE" }
```

## 5. 回读验收

`upload_finalize_readback_v1.sh` 在改名之前逐文件重算 SHA；改名后把三份 SHA 和 `size/mtime_epoch_s/inode/hard_links/mode` 写入 `UPLOAD_READBACK_V1.txt`，再把该回执全文及其 SHA 输出到本地。验收要求：三份 SHA 与第 1 节逐字相同，三文件均为普通单硬链接、mode `400`，回执也为新建文件。任何不一致均判上传失败，不授权后续 stat。

SSH 服务端自身可能留下登录审计记录；除此之外，本请求不授权本线工作根以外的任何写入。
