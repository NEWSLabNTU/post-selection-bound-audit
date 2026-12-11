# v0r02g 服务器时钟测量工程验收报告

## 结论

`PASS`。本结论只覆盖一次只读服务器 `date` 测量及其工程证据；不授权 v0r02g 上传、提取或任何真实数据读取。

## 固定绑定

- entry：`scaleout_clock_remeasure_v0r02g`
- occupancy window：`v0r02g-clock-hold`
- runner v8 SHA-256：`38c2c671e3b41dfab2fed7f470a9422dd46ff1cea993cc72b3346c7ea894c93a`
- clock tool SHA-256：`c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286`
- driver v13 SHA-256：`630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`
- request V4 SHA-256：`e122ee072afc9ca4f80b59a70690647756462289678e2baf5fdae945446aefe0`
- generic clock-chain cross-family review SHA-256：`3625ab250bbfe4a1d07b1ab4bad3a4954b4e77bd166d9164cf0fcd2cd7a74123`

## 执行与证据

- VPN 独立检查：不带参数的 `rasdial`，exit `0`，完整输出包含 `NEWSLAB442`。
- runner：只启动一次，exit `0`；没有重试、清理或自动重连。
- SSH 连接数：`1`；远端命令严格为 `/usr/bin/date -u +%s.%N`。
- 服务器写入：`false`；GPU：未使用；真实数据：未读取。
- transport error：`null`；timeout：`false`；stderr：`0 B`；stdout：`21 B`。
- runner summary 状态：`CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE`。
- `SUMMARY.json` SHA-256：`e3837668b5018b73252972dbae056086f86485fc54af8604d80d2926b6610a01`。
- `clock_measurement.json` SHA-256：`6318b7466361552f9e0533c354f2abc71bddf859e25ed5c4e2f0d89eede6dccf`。

## 时钟数值与时间

- 本地发起前（UTC）：`2026-11-05T11:03:51.177877+00:00`
- 本地发起前（UTC+08:00）：`2026-11-05T19:03:51.177877+08:00`
- 本机动作结束近似时刻（UTC+08:00，按 elapsed 加算）：`2026-11-05T19:03:52.083877+08:00`
- 服务器 `date` 输出：`1793876473.423892579`
- 服务器时钟对应 UTC：`2026-11-05T11:01:13.4238925+00:00`
- 服务器时钟对应 UTC+08:00：`2026-11-05T19:01:13.4238925+08:00`
- 测得 offset：`-159 s`
- round trip：`0.8909999999996217 s`

## 真实 driver 校验

- 真实 `formal_scaleout_driver_v13.py` 重新读取固定路径和 SHA 的 `clock_measurement.json`，调用 `validate_clock_measurement`，结果 `PASS`。
- 固定安全公式：`offset - ceil(round_trip) - 30 >= -300`。
- 本次左侧：`-159 - ceil(0.8909999999996217) - 30 = -190`。
- `-190 >= -300`，通过；没有放宽公式或阈值。

## policy 顺序

- runner 返回后先执行 close；close 后全部授权开关为 `false`、`execution_forbidden=true`，才读取上述证据。
- record-result 尚需由 gate v7 本地写入；写入后再次核对全锁。

## hold

本次批准没有授权自动释放 `v0r02g-clock-hold`。因此即使时钟工程验收 PASS，hold 仍保持，等待后续明确决定或同一窗口内另行批准的动作。
