# 地图复查请求 v3 动作一：第 3 节独立验收

合同：`SF-OBS-BOUNDARY-20261026-v1`  
动作：`map-request-upload`（动作一）  
结论：`PASS`  
动作二：`NOT AUTHORIZED / NOT EXECUTED`

## 1. 授权与次数

- 用户确认 CL90 P2 和 CL92 已读完，且当时没有另一主线服务器动作运行。
- 获批请求：`FIRST_D0_MAP_RECHECK_EXECUTION_REQUEST_V3.md`，SHA-256 `c1b0254761114c721086d5cd49d1719736f9062f8d61e8d94fa79d23a9042714`。
- 获批 runner：`first_d0_server_request_runner_v4.py`，SHA-256 `bc66ea8c8b1fcfe3262a9d05c657a29d0390b52e4b2b213e0b429a69a5a98d54`。
- 获批脚本：`map_request_upload_v1.sh`，SHA-256 `1752c228bad90b2a67ceac730a60802590fe5ddc823a7ee1fed228658953c159`。
- 采用复审 082，回复 SHA-256 `2cdf49c7ab9e2f78e4501271a6d2a7ed4cffca3e11250b5c78d7e70691df5eef`。
- 本地记录目录执行前不存在；动作一只启动一次。外层 exit code 为 0；没有重试或清理。
- 进程返回后，在读取任何回执前已关闭 runner、上传、服务器连接和写入开关；动作二开关始终为 false。

## 2. 本地落盘证据

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `001_map_request_upload.command.json` | 1,098 | `293c9cdb1d9b240ce3bf92acfe5a75b4e36ba57c9a26fb5af8eabcddad5bc770` |
| `001_map_request_upload.receipt.json` | 1,269 | `83840dc9befe610b597a0182ab85b3d7cdbb9addddfe4d62178e203ec9709ea3` |
| `001_map_request_upload.stdout.bin` | 398 | `a41d716ae22290bb34ec1d9d00362d82bc71d05c763b64d2c5da11b161e6e232` |
| `001_map_request_upload.stderr.bin` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `SUMMARY.json` | 2,770 | `1bf3d590245132b8a5cfe7600658d1d621a4d238cdcc98bb245b4dc636cbad7b` |

receipt 记录：`returncode=0`、`transport_error=null`、`stream_complete=true`、发送 4,244 B，发送 SHA 与上传脚本完全相同；`shell=false`，耗时 0.985 秒。SUMMARY 的 schema、action、runner SHA、全部输入 SHA 与预期相符，状态为 PASS。

## 3. 请求第 3 节逐项验收

- 预检：`load1=0.94 <= 24.0`；`MemAvailable=47,271,624 KiB >= 8,388,608 KiB`；I/O PSI `some avg60=0.00 <= 10.0`、`full avg60=0.00 <= 5.0`，全部通过。
- 服务器 stdout 回读请求文件 SHA 为 `64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653`，与冻结地图请求 JSON 相同。
- 服务器 stdout 明确报告：路径 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_map_recheck_v2_20261031.json`、`mode=400`、`hard_links=1`、`bytes=2111`，全部符合第 3 节。
- stderr 为 0 B；stdout 是完整二进制落盘证据；command 只包含 `map-request-upload` 的固定 SSH argv，不含地图工具运行或动作二。
- `retry_performed=false`、`automatic_cleanup_performed=false`；没有额外服务器连接。

因此，动作一按请求第 3 节登记为 `map_request_upload_status=PASS`。这不批准或执行动作二；地图数据仍未读取。
