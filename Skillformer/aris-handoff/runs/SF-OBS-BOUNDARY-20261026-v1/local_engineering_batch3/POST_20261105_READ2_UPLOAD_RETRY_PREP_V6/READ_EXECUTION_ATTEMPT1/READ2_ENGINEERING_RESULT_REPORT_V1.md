# 读取二动作二工程结果报告 V1

## 结论

- runner与reader均正常退出，工程执行成功。
- 固定终态：`COMPARISON_REQUIRES_USER`。
- 比较状态：`DIFFERENCES_REPORTED_REQUIRES_USER_INTERPRETATION`。
- 差异物质性尚未决定：`materiality_decision_made=false`。
- 已执行`record-result`并重新全锁；未冻结K、未启动A4或训练。
- `read2-final-20261105-hold`继续保持`ACTIVE_NOT_RELEASED`。

## 执行与边界

- 本地runner：`2026-11-05T22:52:37.791273+08:00`至`2026-11-05T22:56:41.117237+08:00`，exit `0`。
- 服务器脚本记录：`2026-11-05T22:50:00.363900+08:00`至`2026-11-05T22:53:42.439179+08:00`。
- reader exit `0`，reader秒数`11.470988`；report `27,464,641 B`。
- stderr `0 B`。
- 远端报告明确：`A_array_read=false`、`B_access=false`、`DB_read=false`、`feature_target_map_array_read=false`。
- 本次读取仅覆盖固定白名单工程回执/排除文件与读取一固定D2 JSON；没有打开数值数组、DB、地图、B、loader或模型，没有使用GPU。

## 门禁采样

- 共保留8次门禁采样，全部`hard_pass=true`；其中3次`conservative_pass=true`，5次为false并如实保留。
- load1范围`7.60–13.17`。
- MemAvailable范围`38,258,724–48,647,428 KiB`。
- I/O PSI some avg60范围`0.51–2.49`，full avg60范围`0.46–2.44`。
- 未放宽门槛、未重试、未清理、未自动重连。

## D0/V0逐点比较

- 比较父日志：D0 `174`、V0 `133`，共`307`。
- full-time-rule与lidar-proxy行数均为`167,476`。
- 差异行：`28,770`（`17.1786%`）。
- 其中仅排除原因标签不同：`28,209`（`16.8436%`）。
- eligibility不同：`561`（`0.3350%`），分布于`188`个父日志；全部方向均为full-time-rule=`eligible=true`、lidar-proxy=`eligible=false`：
  - D0：`265`；
  - V0：`296`。
- 按角色总差异：D0 `15,116/75,681`（`19.9733%`）；V0 `13,654/91,795`（`14.8744%`）。

最多的原因映射为：

- `missing_anchor_grid` → `lidar_anchor_in_gap`：`25,238`；
- `missing_future_grid` → `lidar_future_incomplete`：`1,277`；
- `missing_history_grid` → `lidar_history_incomplete`：`776`；
- `missing_future_grid` → `lidar_anchor_in_gap`：`510`；
- full-time-rule无排除原因 → `lidar_future_incomplete`：`269`；
- full-time-rule无排除原因 → `lidar_history_incomplete`：`264`；
- `missing_history_grid` → `lidar_anchor_in_gap`：`263`；
- `missing_future_grid` → `lidar_future_beyond_recording`：`145`；
- full-time-rule无排除原因 → `lidar_future_beyond_recording`：`28`。

这些是工程计数，不在本报告中解释其科学物质性。

## 排除原因诊断计数

- 总排除数：`32,225`。
- D0：records `60,830`、exclusions `14,851`、parents `174`。
- V0：records `78,437`、exclusions `13,358`、parents `133`。
- A：input-only candidate records `17,620`、exclusions `4,016`、parents `45`；A记录不是final full-valid A。
- `A_arrays_read=false`，统计方法未改变。

## 固定证据

- request SHA-256：`3fbd84111ab674c015f19cb3ee161c71bc942151c8e846c0de01ba19d80fcfc1`
- read plan SHA-256：`87287a8177431394988ec85d727d2169b6fe966b879be214f36d8e0cc68bd68b`
- approval SHA-256：`8d8f984e3627e120ced8155e3dc1fd849d570b97c3b5fcebf5e4213a355b07af`
- summary SHA-256：`dd823701f969fa37c1f956e4981bcfeda8d5650e0df821b9c2cb496c7e9f28f0`
- stdout SHA-256：`2e614ff09e83986d1c99a0b001620491617c32d7393a16cc993fb4545e5122dc`
- stderr SHA-256：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- report SHA-256：`e5a8038f76a800517fbcafcbfc5881a96efe49615a37026b402e6afccb67184d`
- comparison SHA-256：`b478270fe10255c89a24b0cde1b9137094e1fea7557be0685263725a61c466b3`
- reason counts SHA-256：`bbc775e68caddff71df486a119847ef13dacf4ec9c25d8ad289ef11632d0c645`
- local acceptance SHA-256：`e444eb55940656a262036b32fbff849d22e67647feb981d3f88e21342becf509`
- execution method SHA-256：`5ea9ee67eb1eea75d6d2ef0d4c36885d1262ae79e59bd9894727c109c73f3d90`
- close audit SHA-256：`4c44c4cf182916bc513c2a4af9bc5bd7c34f82f5288d44b35ac6d0b938dfa150`
- record-result audit SHA-256：`f2c034ae0297950d498bc1fabf12269067d156dce61568a178e0d334704aa624`
- 最终policy SHA-256：`0a808be248c7ef86d3d0ec854cb66de2b485525b1173cc72dc4f7e5985aa1b07`

## Policy最终状态

- `k_read2_fv2br.status=COMPARISON_REQUIRES_USER`
- `attempts_started=1`
- `execution_forbidden=true`
- `active_action=null`
- `active_approval=null`
- 所有动作授权开关均为false。

下一步必须由用户决定这些差异是否允许K线继续；本报告不自动作出该决定。
