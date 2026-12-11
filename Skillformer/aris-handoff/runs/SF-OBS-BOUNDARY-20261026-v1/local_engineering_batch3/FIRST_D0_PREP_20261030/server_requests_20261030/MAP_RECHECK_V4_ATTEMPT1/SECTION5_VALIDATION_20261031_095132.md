# 地图复查请求 v3 动作二：第 5 节独立验收

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`（D0）  
动作：`map-recheck`（动作二）  
结论：`PASS / aligned_by_precommitted_rule=true`  
用途：仅工程地图对齐复查，不是科学结果或提取授权。

## 1. 授权、次数与重新上锁

- 用户确认当时没有另一主线服务器动作，其下一次 preflight/launch 至少在 30 分钟后。
- 获批请求、runner、脚本 SHA-256 分别为 `c1b0254761114c721086d5cd49d1719736f9062f8d61e8d94fa79d23a9042714`、`bc66ea8c8b1fcfe3262a9d05c657a29d0390b52e4b2b213e0b429a69a5a98d54`、`31e291bba35285daf563a70550ac48650a3b4fcf5a40e1f33c93953749b1f892`；采用复审 082，回复 SHA `2cdf49c7ab9e2f78e4501271a6d2a7ed4cffca3e11250b5c78d7e70691df5eef`。
- 动作一已登记 PASS；`MAP_RECHECK_V4_ATTEMPT1` 在动作二前不存在。动作二只启动一次，外层 exit code 0。
- 进程返回后、读取任何回执前，已关闭 runner、地图执行、真实数据读取和服务器连接/写入；提取控制上传与提取开关始终为 false。
- 没有重试、清理、阈值放宽或额外服务器连接。

## 2. 本地传输证据

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `001_map_recheck.command.json` | 1,100 | `7950ad628d6eec34472d857994fd8c974772802718b641af3c6de807b2861b69` |
| `001_map_recheck.receipt.json` | 1,234 | `cb058cf74999d92e2de86439083b1617034f94b4664b8925080dae1daea8bb68` |
| `001_map_recheck.stdout.bin` | 5,727 | `6444cb1771c07e8d31e43af8cfe141d53848e16f116f9a1b8bf60822481f460b` |
| `001_map_recheck.stderr.bin` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `SUMMARY.json` | 2,742 | `a58105610ee707b19ae84ebab5c9e9756b7ebb0c8d952f227e1f3ca0d3f2b81e` |

SUMMARY/receipt 一致记录：returncode 0、`transport_error=null`、`stream_complete=true`、发送 3,374 B、发送 SHA 与获批脚本相同、`shell=false`、耗时 7.750 秒；本地 SSH stderr 为 0 B。

## 3. 资源、环境、身份与读取边界

- 启动预检：`load1=1.89 <= 24.0`；`MemAvailable=46,745,908 KiB >= 8,388,608 KiB`；I/O PSI `some avg60=0.00 <= 10.0`、`full avg60=0.00 <= 5.0`。
- wrapper 成功通过固定环境门禁：Python `3.9.25`、NumPy `2.0.2`、nuPlan devkit `1.2.2`、GDAL `3.10.3`。报告正文另明确记录 Python `3.9.25`、NumPy `2.0.2`、GDAL `3.10.3`、pyogrio `0.11.1`、pyproj `3.6.1`、Shapely `2.0.7`、SQLite `3.53.2`。
- 报告 schema、合同、D0 角色、父日志和请求 SHA 均匹配；四个固定 DB 的路径、大小与 mtime 逐项匹配请求。总计 121,690 个 ego poses、4,583 条 baseline paths，固定抽样数 50。
- `future_target_or_label_read=false`、`directory_listing=false`。报告列出的读取仅为日志身份、`ego_pose.timestamp/x/y`、地图 metadata JSON、GPKG meta 与 baseline_paths；命令、报告与日志中均未出现 `data/h5` 或 `runtime`。
- 服务器报告时钟约比本机 runner UTC 时钟慢 239 秒；这是跨主机时钟差异，fresh 输出目录、传输回执和内容 SHA 仍形成同一次运行的证据链，未据此改动或放宽任何门槛。

## 4. actual 与预设门槛

| 项目 | actual | 预设门槛 | 判定 |
|---|---:|---:|---|
| `fraction_within_5m` | `1.0` | `>= 0.95` | PASS |
| `median_m` | `0.08431212920566225` | `<= 1.0` | PASS |
| `p95_m` | `0.35205614871584906` | `<= 3.0` | PASS |
| `max_m` | `0.9179238804122286` | 仅报告 | — |

报告明确给出 `metrics_rounded_before_decision=false` 和 `aligned_by_precommitted_rule=true`。

## 5. 各偏移对照的实际数值

| 偏移 | fraction within 5m | median (m) | p95 (m) | max (m) |
|---|---:|---:|---:|---:|
| north 5 m | `1.0` | `0.7076809308016343` | `1.3526832765113281` | `1.3735903602000512` |
| east 5 m | `0.96` | `1.4330590158087246` | `4.526861343317379` | `5.008807366965996` |
| north 50 m | `0.7` | `1.3397054362367204` | `19.971032258210318` | `34.53419445095747` |
| east 50 m | `0.08` | `21.900568014542856` | `43.75220951690734` | `49.91159418981838` |

## 6. 服务器输出回读 SHA

| 服务器文件 | SHA-256 |
|---|---|
| `report.json` | `bf725af6b60fdee9d4264764fbffd140674ca357b9c6314b154b369e877656f2` |
| `stdout.txt` | `51b59044c4f1818632779968a930faf207fe74bf8eea93b622cb006c13ecf6f6` |
| `stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `tool_exit_code.txt` | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` |
| `environment.txt` | `d52b16c1a3ffadfde82516e85c759c2cbfd0be9514ced8c198021d7ae8c726c4` |

第 5 节全部门槛通过，因此登记地图复查 `PASS`。这不构成提取控制上传或真实提取授权；后续动作仍须单独批准。
