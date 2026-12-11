# 首个 D0 地图复查执行请求 v2（最终候选；尚未授权）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`  
状态：`FINAL_PREPARED_NOT_AUTHORIZED / WAITING_FOR_CL90_P2_AND_CL92_READ_CONFIRMATION / NOT EXECUTED`

本文件只把 stat v3 已回读的固定身份展开为可审批请求。它不是执行授权；上传请求 JSON 和运行地图工具都必须等用户确认 CL90 P2 与 CL92 已读完，并另行逐项明确批准。失败不重试、不清理。

## 1. stat v3 依据

- stat 申请：`FIRST_D0_STAT_EXECUTION_REQUEST_V3.md`，SHA-256 `12009f5e74a1588b6384259adbc707dcc76661809dd4475b2fa1339f9a17330c`
- stat 本地记录：`STAT_V3_ATTEMPT1/`
- 服务器 `result.json` 回读 SHA-256：`ffece2399a51953d7c20bfc000dbaae21b91f035ef34e650d0f097b3dd8962ba`
- 本地 stdout SHA-256：`0d4b55524abcf35d1d480f93a1249a70bb7559bd8a690738607b0f45fdabe4dd`
- 本地 receipt SHA-256：`5421a9b032332ad4589ee5e4d41a325a06f9d28c67ce98524eaacd226dba8c59`
- 实际四分片总大小 `S = 765,145,088 B`，与历史值完全一致。
- 实际 GPKG 大小 `M = 523,767,808 B`，与历史值完全一致。
- `pid_max = 4,194,304`；四个 DB 与 GPKG 均为普通单硬链接；`data_opened=false`、`directory_listed=false`、`content_opened=false`。

## 2. 固定输入与输出

- 本地请求 JSON：`FIRST_D0_MAP_RECHECK_REQUEST_V2_20261031.json`
- 本地请求 JSON SHA-256：`64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653`
- 本地请求 JSON 大小：`2,111 B`
- 服务器请求路径：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_map_recheck_v2_20261031.json`
- 地图工具：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/verify_server_parent_map_v2.py`
- 地图工具 SHA-256：`c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294`
- 唯一服务器输出目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_map_recheck_v2_20261031`
- 服务器报告：上述目录的 `report.json`
- 本地上传记录目录：`MAP_RECHECK_V2_REQUEST_UPLOAD_ATTEMPT1`
- 本地执行记录目录：`MAP_RECHECK_V2_EXEC_ATTEMPT1`

请求固定四个 stat v3 分片的 `path/size_bytes/mtime_ns`，固定 Las Vegas GPKG 的 `path/size_bytes/mtime_ns/version/approved_sha256`，并固定 metadata SHA。参数为 `samples=50`、`median_m<=1.0`、`p95_m<=3.0`、`fraction_within_5m>=0.95`。

## 3. 每个服务器动作的共同启动门槛

每个动作开始前都必须重新读取并通过：

- `load1 <= 24.0`
- `MemAvailable >= 8,388,608 KiB`
- I/O PSI `some avg60 <= 10.0`
- I/O PSI `full avg60 <= 5.0`

任一缺失、不可解析或超限即停止；不得上传、不得运行后续动作、不得重试或清理。固定使用 Windows OpenSSH、默认身份文件，私钥路径不得写入任何文件或日志。所有远端写入仅限 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1`。

## 4. 确切命令一：上传并封存请求 JSON

只有单独批准后，才可在 PowerShell 中原样执行一次。不得使用 `cmd.exe`，不得使用 PowerShell 文本管道发送文件。prepare、SCP 和 finalize 任一步失败即保留现状并停止。

```powershell
$ErrorActionPreference = 'Stop'
$ssh = 'C:\Windows\System32\OpenSSH\ssh.exe'
$scp = 'C:\Windows\System32\OpenSSH\scp.exe'
$hostName = 'thsxw@10.4.42.243'
$localRequest = 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\FIRST_D0_MAP_RECHECK_REQUEST_V2_20261031.json'
$remotePartial = '/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_map_recheck_v2_20261031.json.partial'
$remoteFinal = '/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_map_recheck_v2_20261031.json'
$record = 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\MAP_RECHECK_V2_REQUEST_UPLOAD_ATTEMPT1'
if (Test-Path -LiteralPath $record) { throw 'upload record already exists' }
$null = New-Item -ItemType Directory -Path $record
$sshOptions = @('-F','none','-T','-x','-o','BatchMode=yes','-o','IdentitiesOnly=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=2','-o','ForwardAgent=no','-o','ClearAllForwardings=yes')
$scpOptions = @('-F','none','-B','-q','-o','IdentitiesOnly=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=2','-o','ForwardAgent=no','-o','ClearAllForwardings=yes')
$prepare = @'
/usr/bin/nice -n 19 /usr/bin/timeout -k 5 60 /usr/bin/env -i PATH=/usr/bin:/bin HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t /bin/bash --noprofile --norc -c 'set -eu; load1=$(awk "NR==1 {print \$1}" /proc/loadavg); mem=$(awk "\$1==\"MemAvailable:\" {print \$2}" /proc/meminfo); some=$(awk "\$1==\"some\" {for(i=2;i<=NF;i++) if(\$i~/^avg60=/){split(\$i,a,\"=\");print a[2]}}" /proc/pressure/io); full=$(awk "\$1==\"full\" {for(i=2;i<=NF;i++) if(\$i~/^avg60=/){split(\$i,a,\"=\");print a[2]}}" /proc/pressure/io); printf "PREFLIGHT load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n" "$load1" "$mem" "$some" "$full"; awk -v l="$load1" -v m="$mem" -v s="$some" -v f="$full" "BEGIN {exit !(l<=24.0 && m>=8388608 && s<=10.0 && f<=5.0)}"; work=/mnt/disk1/thsxw/skillformer_obs_boundary_v1; test -d "$work" && test ! -L "$work" && test "$(realpath "$work")" = "$work"; if test -e "$work/requests"; then test -d "$work/requests" && test ! -L "$work/requests" && test "$(realpath "$work/requests")" = "$work/requests"; else mkdir -m 700 "$work/requests"; fi; test ! -e "$work/requests/first_d0_map_recheck_v2_20261031.json"; test ! -e "$work/requests/first_d0_map_recheck_v2_20261031.json.partial"'
'@
& $ssh @sshOptions $hostName $prepare 1> "$record\001_prepare.stdout.txt" 2> "$record\001_prepare.stderr.txt"
$prepareRc = $LASTEXITCODE
[IO.File]::WriteAllText("$record\001_prepare.exit_code.txt", "$prepareRc`n", [Text.Encoding]::ASCII)
if ($prepareRc -ne 0) { exit $prepareRc }
& $scp @scpOptions $localRequest "${hostName}:$remotePartial" 1> "$record\002_scp.stdout.txt" 2> "$record\002_scp.stderr.txt"
$scpRc = $LASTEXITCODE
[IO.File]::WriteAllText("$record\002_scp.exit_code.txt", "$scpRc`n", [Text.Encoding]::ASCII)
if ($scpRc -ne 0) { exit $scpRc }
$finalize = @'
/usr/bin/nice -n 19 /usr/bin/timeout -k 5 60 /usr/bin/env -i PATH=/usr/bin:/bin HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t /bin/bash --noprofile --norc -c 'set -eu; load1=$(awk "NR==1 {print \$1}" /proc/loadavg); mem=$(awk "\$1==\"MemAvailable:\" {print \$2}" /proc/meminfo); some=$(awk "\$1==\"some\" {for(i=2;i<=NF;i++) if(\$i~/^avg60=/){split(\$i,a,\"=\");print a[2]}}" /proc/pressure/io); full=$(awk "\$1==\"full\" {for(i=2;i<=NF;i++) if(\$i~/^avg60=/){split(\$i,a,\"=\");print a[2]}}" /proc/pressure/io); printf "PREFLIGHT load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n" "$load1" "$mem" "$some" "$full"; awk -v l="$load1" -v m="$mem" -v s="$some" -v f="$full" "BEGIN {exit !(l<=24.0 && m>=8388608 && s<=10.0 && f<=5.0)}"; p=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_map_recheck_v2_20261031.json.partial; f=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_map_recheck_v2_20261031.json; test -f "$p" && test ! -L "$p" && test "$(stat -c %h "$p")" -eq 1 && test "$(stat -c %s "$p")" -eq 2111; test "$(sha256sum "$p" | awk "{print \$1}")" = 64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653; test ! -e "$f"; chmod 400 "$p"; mv -n "$p" "$f"; test "$(stat -c %a "$f")" = 400 && test "$(stat -c %h "$f")" -eq 1; sha256sum "$f"; printf "mode=%s hard_links=%s bytes=%s\n" "$(stat -c %a "$f")" "$(stat -c %h "$f")" "$(stat -c %s "$f")"'
'@
& $ssh @sshOptions $hostName $finalize 1> "$record\003_finalize.stdout.txt" 2> "$record\003_finalize.stderr.txt"
$finalizeRc = $LASTEXITCODE
[IO.File]::WriteAllText("$record\003_finalize.exit_code.txt", "$finalizeRc`n", [Text.Encoding]::ASCII)
exit $finalizeRc
```

上传验收必须同时满足：三个退出码为 0、三个 stderr 为空、两次预检通过、服务器回读 SHA 为 `64167d3b…c653`、`mode=400`、`hard_links=1`、`bytes=2111`。否则停止，不授权命令二。

## 5. 确切命令二：运行地图复查

只有命令一独立验收 PASS 且用户再次明确批准命令二后，才可原样执行一次：

```powershell
$ErrorActionPreference = 'Stop'
$ssh = 'C:\Windows\System32\OpenSSH\ssh.exe'
$hostName = 'thsxw@10.4.42.243'
$record = 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\MAP_RECHECK_V2_EXEC_ATTEMPT1'
if (Test-Path -LiteralPath $record) { throw 'map execution record already exists' }
$null = New-Item -ItemType Directory -Path $record
$sshOptions = @('-F','none','-T','-x','-o','BatchMode=yes','-o','IdentitiesOnly=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=2','-o','ForwardAgent=no','-o','ClearAllForwardings=yes')
$run = @'
/usr/bin/nice -n 19 /usr/bin/timeout -k 5 960 /usr/bin/env -i PATH=/usr/bin:/bin HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t /bin/bash --noprofile --norc -c 'set -eu; load1=$(awk "NR==1 {print \$1}" /proc/loadavg); mem=$(awk "\$1==\"MemAvailable:\" {print \$2}" /proc/meminfo); some=$(awk "\$1==\"some\" {for(i=2;i<=NF;i++) if(\$i~/^avg60=/){split(\$i,a,\"=\");print a[2]}}" /proc/pressure/io); full=$(awk "\$1==\"full\" {for(i=2;i<=NF;i++) if(\$i~/^avg60=/){split(\$i,a,\"=\");print a[2]}}" /proc/pressure/io); printf "PREFLIGHT load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n" "$load1" "$mem" "$some" "$full"; awk -v l="$load1" -v m="$mem" -v s="$some" -v f="$full" "BEGIN {exit !(l<=24.0 && m>=8388608 && s<=10.0 && f<=5.0)}"; work=/mnt/disk1/thsxw/skillformer_obs_boundary_v1; python="$work/env/sf_server_cu128/bin/python"; tool="$work/tools/first_d0_gate_v1/verify_server_parent_map_v2.py"; request="$work/requests/first_d0_map_recheck_v2_20261031.json"; out="$work/runs/first_d0_map_recheck_v2_20261031"; test -f "$tool" && test ! -L "$tool" && test "$(stat -c %h "$tool")" -eq 1 && test "$(sha256sum "$tool" | awk "{print \$1}")" = c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294; test -f "$request" && test ! -L "$request" && test "$(stat -c %h "$request")" -eq 1 && test "$(stat -c %a "$request")" = 400 && test "$(sha256sum "$request" | awk "{print \$1}")" = 64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653; test -x "$python"; versions=$(CUDA_VISIBLE_DEVICES= "$python" -I -B -c "import sys, numpy, pyogrio; from importlib.metadata import version; print(sys.version.split()[0], numpy.__version__, version(\"nuplan-devkit\"), pyogrio.__gdal_version_string__)"); test "$versions" = "3.9.25 2.0.2 1.2.2 3.10.3"; test ! -e "$out"; mkdir -m 700 "$out"; printf "%s\n" "$versions" > "$out/environment.txt.pending"; set +e; /usr/bin/nice -n 19 /usr/bin/timeout -k 5 900 /usr/bin/env -i PATH=/usr/bin:/bin HOME="$work/tmp/home" LANG=C.UTF-8 LC_ALL=C.UTF-8 TMPDIR="$work/tmp/t" CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 "$python" -I -B "$tool" "$request" 64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653 "$out/report.json.pending" > "$out/stdout.txt.pending" 2> "$out/stderr.txt.pending"; rc=$?; set -e; printf "%s\n" "$rc" > "$out/tool_exit_code.txt.pending"; mv -n "$out/environment.txt.pending" "$out/environment.txt"; mv -n "$out/stdout.txt.pending" "$out/stdout.txt"; mv -n "$out/stderr.txt.pending" "$out/stderr.txt"; mv -n "$out/tool_exit_code.txt.pending" "$out/tool_exit_code.txt"; if test "$rc" -ne 0; then chmod 400 "$out"/*; printf "MAP_TOOL_FAILED exit=%s output=%s\n" "$rc" "$out" >&2; exit "$rc"; fi; test -f "$out/report.json.pending"; mv -n "$out/report.json.pending" "$out/report.json"; chmod 400 "$out"/*; sha256sum "$out/report.json" "$out/stdout.txt" "$out/stderr.txt" "$out/tool_exit_code.txt" "$out/environment.txt"; cat "$out/report.json"'
'@
& $ssh @sshOptions $hostName $run 1> "$record\001_map.stdout.txt" 2> "$record\001_map.stderr.txt"
$runRc = $LASTEXITCODE
[IO.File]::WriteAllText("$record\001_map.exit_code.txt", "$runRc`n", [Text.Encoding]::ASCII)
exit $runRc
```

命令二验收要求：SSH 与工具退出码均为 0，stderr 为空，预检与环境版本完全匹配，服务器报告 schema/合同/角色/父日志/请求 SHA 正确，四分片身份仍与请求一致，`future_target_or_label_read=false`、`directory_listing=false`，并且 `aligned_by_precommitted_rule=true`。任何一项失败即停止，不重试、不清理，也不进入提取。

## 6. 读取边界与等待条件

获批后只允许读取四个固定 DB 的 `log.logfile/log.map_version`，身份门禁通过后读取 `ego_pose.timestamp/x/y`；读取固定 metadata JSON 和 GPKG 的 `meta`、`baseline_paths`。禁止读取 target、future、label、box、token，禁止列目录、初始化 nuPlan/cache、访问 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5` 或任何 `runtime` 路径，禁止使用 GPU。

当前 `map_execution_authorized=false`、`formal_extraction_authorized=false`。用户必须先确认 CL90 P2 和 CL92 已读完，再对命令一与命令二分别批准；本文件本身不改变任何执行权限。
