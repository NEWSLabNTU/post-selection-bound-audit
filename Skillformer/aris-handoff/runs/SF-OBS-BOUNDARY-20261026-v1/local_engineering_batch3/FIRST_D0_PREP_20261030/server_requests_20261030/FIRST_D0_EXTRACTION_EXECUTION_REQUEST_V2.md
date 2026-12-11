# 首个 D0 父日志提取确切执行请求 v2

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`（D0；4 分片；248 个网格点）  
状态：`PREPARED_NOT_AUTHORIZED / MAP_RECHECK_PASS_BEFORE_APPROVAL / CLAUDE_REVIEW_REQUIRED / NOT EXECUTED`

旧 v1 执行请求（SHA `ba9a6547…1d92`）已被 Claude 复审 083 判为 BLOCK，回复 SHA `e9cd177075ce5835cb79ddcc19fc0abc99076b1f8041d465c6ea76c52eaddd5a`；旧提取脚本 v1、runner v5 和请求 v1 原样保留且不得执行。083 明确认定 request JSON 与 control policy PASS，因此二者字节和 SHA 在 v2 中保持不变。

**本请求在地图复查被独立验收为 PASS 前不可批准。** 复审 082 只判定地图复查请求 v3 可以分别提交批准；地图请求上传和地图运行尚未获批，082 本身不是地图结果 PASS，也不授权本文件的任一动作。

## 1. 已固定依据

- `HARD_LIMIT_PLAN_V4_DRAFT.md` SHA-256：`249dbb59802e66c1f082f8d4be8982b2227055853258ed499da12b54eb81f3bb`
- stat v3：`S=765145088 B`、`M=523767808 B`，与历史值逐字一致；stat 验收 PASS。
- 地图复查 request JSON SHA-256：`64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653`
- 地图复查请求 v3 SHA-256：`c1b0254761114c721086d5cd49d1719736f9062f8d61e8d94fa79d23a9042714`
- Claude 复审 082 回复 SHA-256：`2cdf49c7ab9e2f78e4501271a6d2a7ed4cffca3e11250b5c78d7e70691df5eef`（PASS；cross-family；同一会话、非 fresh；不授权执行）。
- Claude 复审 083 回复 SHA-256：`e9cd177075ce5835cb79ddcc19fc0abc99076b1f8041d465c6ea76c52eaddd5a`（v1 BLOCK：P1×1、P2×2、P3×1；request/control PASS；不授权执行）。
- 监督器 v4 SHA-256：`cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f`。
- 参数/路径/后缀静态核对：`FIRST_D0_EXTRACTION_PARAMETER_AUDIT_V1_20261031.md`，SHA-256 `3ddc8688b3c4550cf0906e077650583616afa8606ddead929ce29a25bfbe7095`。

## 2. 本地候选文件与 SHA

| 文件 | SHA-256 | 用途 |
|---|---|---|
| `FIRST_D0_EXTRACTION_REQUEST_V1_20261031.json` | `51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79` | v5 正式提取 request；4,681 B |
| `FIRST_D0_EXTRACTION_CONTROL_POLICY_V1_20261031.json` | `f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223` | v5 入口读取的候选 policy；2,141 B |
| `first_d0_extraction_controls_prepare_v1.sh` | `d2384360d230a1edcfd2e0a877afae268edfd395dbe75accf68d54bc2369a05a` | 控制上传预检/新 partial 目录 |
| `first_d0_extraction_controls_finalize_v1.sh` | `961a2d38cf1ad23d4a568bac2d79e65f5385503e706fcad364603f7bf8d91d0e` | 控制 SHA/绑定核验、mode 400、原子改名 |
| `first_d0_extract_execute_v2.sh` | `71b89750f92644d500ecba32aadd6f975da3fb7c5192f25ce84810be661bbd93` | 修复复审 083 的唯一真实提取命令记录 |
| `first_d0_server_request_runner_v6.py` | `51bc68c19b22000b0e44514814585f216a3e63cec9990ddc14ce2af5d82d76a8` | shell=False Python 执行器；只更新脚本 pin 和版本标识 |
| `FIRST_D0_EXTRACT_SCRIPT_V2_V1_FULL.diff` | `b8079fe5d3d82aef6912697a44d50b853f349bdcb4f0dfe97a68e61159b3b24a` | 提取脚本 v2 相对 v1 的完整 diff |
| `FIRST_D0_SERVER_REQUEST_RUNNER_V6_V5_FULL.diff` | `34371248fc3d8c66a72c3793a4a7ae9c3d5f9a5bebeeed952c0e2248db7b8ca9` | runner v6 相对 v5 的完整 diff |

冻结 runner v3 `2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`、已复审 runner v4 `bc66ea8c8b1fcfe3262a9d05c657a29d0390b52e4b2b213e0b429a69a5a98d54`、被 083 阻断所牵连的 runner v5 `761f63a764bc80955fb7208ca8451160581d6ff22dc4c357e2e8c89563566656` 均保留不改。v6 在任何连接前核对 v3/v4、本节全部候选文件、当前用户批准的本请求文档及其 SHA。

## 3. request 与 policy 的绑定

候选 policy 的 `formal_data_extraction` 明确包含：

- `request_sha256=51a9eb19…f79e79`，等于 request 的完整 SHA；
- `control_sha256` 精确绑定 freeze `e3450a0c…944392`、parents `ff525b69…24b4ca`、contract `7889bf9a…74354`；
- `tool_sha256` 与 request 的 12 个 `code_sha256` 完全相同；
- `roles=[D0]`、`sampling_rule=nearest_grid_v3`、固定 DB 身份模式；
- 到期时间 `2026-11-01T23:00:00+08:00`。过期后不放宽，重新生成并复审。

该候选 policy 内的 `authorized=true` 是 `formal_data_extract_v5.py` 将来所需的入口字节，不是当前执行授权。真正执行还需当前 `execution_policy.json` 同时记录：地图结果和验收记录均为 PASS 且各有完整 SHA；Claude 对本文件 PASS；用户批准的本文件 SHA 与复审 SHA 相同；runner/request/control policy SHA 相符；只打开本次单独动作的开关。当前全部动作开关仍为 false。

## 4. 动作一：上传两个新控制文件（需单独批准）

动作一也必须等地图复查 PASS；不读取 DB/GPKG。服务器唯一新写入为：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_extract_v1/
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_extract_v1/request.json
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_extract_v1/policy.json
```

传输期间只允许同级 `first_d0_extract_v1.partial/`。prepare 和 finalize 都重新执行四闸：`load1<=24.0`、`MemAvailable>=8388608 KiB`、I/O PSI `some avg60<=10.0`、`full avg60<=5.0`。任一失败即停；partial 保留；不清理、不重试。

确切本机命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\first_d0_server_request_runner_v6.py' 'extraction-control-upload'
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_server_request_runner_v6.py",
  "extraction-control-upload"
]
```

runner 以 `shell=False` 启动固定 Windows OpenSSH/SCP argv。prepare/finalize 脚本均以 `rb` 原始字节写入 SSH stdin；PowerShell 不接收、转义或传递任何远程命令文本。两个控制 JSON 以 shell=False 的直接 SCP argv 传到 `.partial`，finalize 逐字核对大小、SHA、单硬链接、JSON 绑定，chmod 400 后才原子改名。唯一新本地记录目录 `FIRST_D0_CONTROL_UPLOAD_V6_ATTEMPT1` 必须不存在。

本动作各本地步骤的硬等待上限相加为 840 秒（prepare 240 + 两次 SCP 各 180 + finalize 240）；通常只需几十秒。runner 的 transport PASS 仍须按 stdout/二进制回执、远端回读 SHA、mode 400、单硬链接逐项验收后，才能由记录更新为 `extraction_control_upload_status=PASS`。

## 5. 动作二：首个 D0 真实提取（需再次单独批准）

前置条件：动作一已独立验收 PASS；地图报告 `aligned_by_precommitted_rule=true` 且地图验收 PASS；当前 policy 只打开本动作，上传/stat/地图/mini/install/GPU 均为 false。

确切本机命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\first_d0_server_request_runner_v6.py' 'first-d0-extract'
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_server_request_runner_v6.py",
  "first-d0-extract"
]
```

唯一新本地记录目录为 `FIRST_D0_EXTRACTION_V6_ATTEMPT1`；服务器唯一新运行目录为：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_extract_v1_20261031_attempt1
```

runner 仍以 `shell=False` 启动 OpenSSH，`first_d0_extract_execute_v2.sh` 以原始字节作为 stdin。远端实际提取命令完整展开如下；没有 shell substitution 提供 S/M，也没有 `.pending` 形式的命令行输出参数。

脚本从 `read_pressure` 文本解析四个值后，在顶层逐个执行 `test -n`；load/两个 PSI 必须匹配 `^[0-9]+(\.[0-9]+)?$`，内存必须匹配 `^[0-9]+$`，全部成立后才交给 awk 比较门槛。这样不依赖命令替换子 shell 中的 `set -e`。

```bash
/usr/bin/nice -n 19 "$PYTHON" -I -B "$SUPERVISOR" \
  --record "$RUN/supervisor_receipt.json" \
  --output-root "$RUN/formal_output" \
  --work-root "$RUN" \
  --shard-bytes 765145088 \
  --map-bytes 523767808 \
  --poll-seconds 0.1 \
  --term-grace-seconds 5 \
  --residual-grace-seconds 2 \
  --kill-grace-seconds 2 \
  -- \
  /usr/bin/nice -n 19 \
  /usr/bin/timeout -k 5 900 \
  /usr/bin/env -i \
    PATH=/usr/bin:/bin \
    LANG=C.UTF-8 LC_ALL=C.UTF-8 \
    HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home \
    XDG_CACHE_HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home/.cache \
    XDG_CONFIG_HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home/.config \
    MPLCONFIGDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/mpl \
    TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t \
    CUDA_VISIBLE_DEVICES= \
    OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  /usr/bin/choom -n 1000 -- \
  /usr/bin/prlimit --as=8589934592 --fsize=50331648 -- \
  /usr/bin/time -v -o "$RUN/gnu_time.txt" \
  "$PYTHON" -E -s -B "$EXTRACT" \
    --policy "$CONTROL/policy.json" --policy-sha256 f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223 \
    --freeze "$FREEZE" --freeze-sha256 e3450a0ca1ba49d74c8bd1ec5c4b30751d2807de89d38270d7e07cfee7944392 \
    --parents "$PARENTS" --parents-sha256 ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca \
    --request "$CONTROL/request.json" --request-sha256 51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79 \
    --contract "$CONTRACT" --contract-sha256 7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354 \
    --output "$RUN/formal_output" \
  > "$RUN/stdout.bin" 2> "$RUN/stderr.bin"
```

其中第一层 `nice -n 19` 作用于监督器本身；监督器创建的新 session leader 再以第二层 `nice -n 19` 启动。固定包装顺序与 HARD_LIMIT_PLAN_V4 一致。request 内部总时限 840 秒、单父日志 780 秒；受监督硬墙钟 900 秒；远端 bash 1020 秒；本机 runner 1080 秒。因此一次动作从本机启动到强制返回的总上限为 1080 秒（18 分钟），不含事后另行批准的只读验收。

## 6. stdout/stderr、SSH 断线和下一次 preflight

- **启动前 30 分钟隔离：** 若距离另一主线下一次 preflight 或 launch 不足 30 分钟，本动作不得启动；用户必须在批准本动作时明确确认该 30 分钟窗口满足。对方尚未给出下一次时间或无法确认时，也不得启动。
- 提取器 stdout、stderr 直接落服务器 `$RUN/stdout.bin`、`$RUN/stderr.bin`；GNU time、监督器 receipt、preflight、postflight、控制/输出 SHA 也都落 `$RUN`。本机同时保留 SSH 的二进制 stdout/stderr 与 direct returncode。
- SSH returncode 255、BrokenPipe、local timeout 或其他 transport error 一律记为 `REMOTE_STATE_INDETERMINATE`；不重试、不清理。受监督子命令仍有 900 秒 timeout。断线后，从本机启动时刻起满 1080 秒，再等 120 秒，才可申请新的服务器 preflight；先另行批准只读验收，确认进程已清和证据状态。
- 正常完成后也不得在服务器记录的 `not_before_next_preflight_utc.txt` 之前启动下一次 preflight；固定冷却为 120 秒，覆盖两个 I/O PSI avg60 窗口。

## 7. 验收、失败和边界

成功路径会把 `summary.json` 的实际 `records` 以 `ACTUAL_RECORDS=<整数>` 打印到 SSH stdout，供后续独立验收；这不替代对 summary 文件 SHA 和内容的回读核对。

动作二每次启动前仍重跑四闸。监督器实际限额为：物理读盘 `3436396544 B`、逻辑 rchar `5692522496 B`、可见数据输出 `67108864 B`、每文件 `50331648 B`、每进程地址空间 `8589934592 B`、`max_records=248`。任一门槛、SHA、身份、时限或解析失败即停止；不重试、不放宽、不清理。

runner exit 0 不是验收。只有 HARD_LIMIT_PLAN_V4 第 7 节全部满足，且 v4 receipt、leader exit 0、group clear、最终计量、summary、双 manifest、无 pending、stdout/stderr/time、前后压力、输入输出 SHA 全部核对后，才能登记首次 D0 完成。复审 079 的 P2-1 仍适用：失败目录不得给 loader 授权；规模化提取/自动消费前必须修复 loader 完成状态门禁。

本文件只请求未来的两个独立动作，不授权当前上传、地图复查、真实数据、mini、安装或 GPU。完成本地语法/SHA 检查和 Claude 复审前，所有执行开关保持 false。
