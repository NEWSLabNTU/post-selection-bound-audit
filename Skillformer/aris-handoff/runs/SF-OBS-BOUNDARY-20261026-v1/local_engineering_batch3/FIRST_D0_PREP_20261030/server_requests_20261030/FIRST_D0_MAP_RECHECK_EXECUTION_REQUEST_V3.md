# 首个 D0 地图复查执行请求 v3（本地候选；等待 Claude 复审与分别批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`  
状态：`PREPARED_NOT_AUTHORIZED / CLAUDE_REVIEW_REQUIRED / NOT EXECUTED`

本文件取代被复审 081 判为 BLOCK 的命令请求作为新候选，但不修改或删除任何历史文件。地图请求 JSON 已获 PASS，保持原字节不变；上传请求与运行地图仍是两个独立动作，必须分别批准。

## 1. 保留项与复审 081

- 地图请求 JSON：`FIRST_D0_MAP_RECHECK_REQUEST_V2_20261031.json`
- JSON SHA-256：`64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653`
- 被 BLOCK 的旧请求：`FIRST_D0_MAP_RECHECK_EXECUTION_REQUEST_V2_FINAL.md`
- 旧请求 SHA-256：`65ab06732e162126c37e3baa209d8b68a29d7773bb5bf568347482d35ab10c0b`
- 复审 081：Claude Opus 5.5 cross-family、同一会话非 fresh，结论 `BLOCK`；回复 SHA-256 `fdcc8c42b5c67349b232e079aa63c36cc6b406f22aca36c7863fde0106561625`
- 冻结 v3 runner：`aris-handoff/tools/first_d0_server_request_runner_v3.py`，SHA-256 `2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`
- 冻结地图工具：`aris-handoff/tools/verify_server_parent_map_v2.py`，SHA-256 `c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294`

旧请求原样保留且不得执行。081 的三个问题在本候选中按以下方式修复：不再由 PowerShell 把远程 shell 文本作为 ssh 参数；地图工具输出直接为 `"$out/report.json"`；地图工具前增加 `/usr/bin/choom -n 1000 --`。

## 2. 新执行器、命令记录和完整 diff

- Python 执行器：`aris-handoff/tools/first_d0_server_request_runner_v4.py`
- 执行器 SHA-256：`bc66ea8c8b1fcfe3262a9d05c657a29d0390b52e4b2b213e0b429a69a5a98d54`
- 请求上传脚本：`map_request_upload_v1.sh`
- 请求上传脚本 SHA-256：`1752c228bad90b2a67ceac730a60802590fe5ddc823a7ee1fed228658953c159`
- 地图运行脚本：`map_recheck_execute_v1.sh`
- 地图运行脚本 SHA-256：`31e291bba35285daf563a70550ac48650a3b4fcf5a40e1f33c93953749b1f892`
- v4 相对 v3 完整 diff：`FIRST_D0_SERVER_REQUEST_RUNNER_V4_V3_FULL.diff`
- 完整 diff SHA-256：`4efa462825a9b72535108c3996fed40c5a43a7b4e2eb82dd8a6629d338567545`

v4 在加载 v3 前强制核对 v3 完整 SHA，然后复用 v3 的固定 Windows OpenSSH argv、SSH 选项、`subprocess.Popen(..., shell=False)`、原始字节 stdin、二进制 stdout/stderr、直接 returncode、有界等待和失败关闭记录逻辑。它不通过 PowerShell 管道或 ssh 命令参数传递脚本文本。

两个脚本都作为固定 payload 以 `rb` 原始字节写入 SSH stdin，由远端 `/bin/bash --noprofile --norc -s` 执行；runner 回执必须记录 payload/streamed bytes 与 SHA、`stream_complete`、returncode 和 transport_error。失败不重试、不清理。

## 3. 动作一：上传并封存地图请求 JSON

独立 policy 开关：

- `runner_action_execution_authorized=true`
- `map_request_upload_authorized=true`
- `map_recheck_execution_authorized=false`
- `server_connection_authorized=true`
- `server_write_authorized=true`
- `map_execution_authorized=false`
- `real_data_read_authorized=false`
- upload/stat/formal extraction/mini/install/GPU 均为 false

确切 PowerShell argv；只能在本动作单独获批后启动一次：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\first_d0_server_request_runner_v4.py' 'map-request-upload'
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_server_request_runner_v4.py",
  "map-request-upload"
]
```

本地记录目录固定为 `MAP_REQUEST_UPLOAD_V4_ATTEMPT1`，执行前必须不存在。上传脚本先检查 load/MemAvailable/I/O PSI，再只在本线 `requests/` 中以 `.partial` 写入已冻结 JSON，核对 `2,111 B` 和 SHA `64167d3b…c653` 后 chmod 400 并原子改名。服务器回读必须包含同一 SHA、`mode=400`、`hard_links=1`、`bytes=2111`。只有本地回执、stdout 和 stderr 全部独立验收通过后，才可登记 `map_request_upload_status=PASS`。

## 4. 动作二：运行地图复查

动作一必须先验收并登记 PASS。独立 policy 开关：

- `runner_action_execution_authorized=true`
- `map_request_upload_authorized=false`
- `map_recheck_execution_authorized=true`
- `map_request_upload_status=PASS`
- `server_connection_authorized=true`
- `server_write_authorized=true`
- `map_execution_authorized=true`
- `real_data_read_authorized=true`
- upload/stat/formal extraction/mini/install/GPU 均为 false

确切 PowerShell argv；只能在本动作再次单独获批后启动一次：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\first_d0_server_request_runner_v4.py' 'map-recheck'
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_server_request_runner_v4.py",
  "map-recheck"
]
```

本地记录目录固定为 `MAP_RECHECK_V4_ATTEMPT1`，执行前必须不存在。地图脚本先执行同一组 load/MemAvailable/I/O PSI 门槛，核对工具与请求 SHA、单硬链接、mode、大小和服务器环境版本；唯一服务器输出目录仍为 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_map_recheck_v2_20261031`，执行前必须不存在。

地图工具调用固定为：

```bash
/usr/bin/nice -n 19 /usr/bin/timeout -k 5 900 \
  /usr/bin/choom -n 1000 -- \
  /usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 LC_ALL=C.UTF-8 \
  HOME="$WORK/tmp/home" TMPDIR="$WORK/tmp/t" CUDA_VISIBLE_DEVICES= \
  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  "$PYTHON" -I -B "$TOOL" "$REQUEST" "$REQUEST_SHA" "$out/report.json"
```

输出参数直接以 `.json` 结尾；没有 `report.json.pending`。工具失败时保留输出目录、二进制 SSH 证据和服务器日志，由用户决定，不重试或清理。

## 5. 共同资源门槛与验收

每个动作启动时都必须满足：`load1<=24.0`、`MemAvailable>=8,388,608 KiB`、I/O PSI `some avg60<=10.0`、`full avg60<=5.0`。任一缺失、不可解析或超限均停止。

动作二成功后还须核对：SSH/工具 returncode 0、transport_error null、stream_complete true、stderr 无异常、环境精确为 Python 3.9.25 / NumPy 2.0.2 / nuPlan 1.2.2 / GDAL 3.10.3，报告 schema/合同/角色/父日志/请求 SHA 正确，四分片身份仍匹配，`future_target_or_label_read=false`、`directory_listing=false`、`aligned_by_precommitted_rule=true`，以及服务器报告和日志的回读 SHA。

## 6. 读取与执行边界

动作一不读真实数据。动作二只允许读取四个固定 DB 的 `log.logfile/log.map_version`，身份门禁通过后读取 `ego_pose.timestamp/x/y`；读取固定 metadata JSON 和 GPKG 的 `meta`、`baseline_paths`。禁止读取 target、future、label、box、token，禁止列目录、初始化 nuPlan/cache、访问 `data/h5` 或任何 `runtime` 路径，禁止使用 GPU。

当前两个独立开关和全部服务器/数据/地图/提取开关均为 false。本候选必须先经 Claude 复审；之后仍要等用户确认 CL90 P2 与 CL92 已读完，再对动作一和动作二分别批准。本文件本身不构成任何执行授权。
