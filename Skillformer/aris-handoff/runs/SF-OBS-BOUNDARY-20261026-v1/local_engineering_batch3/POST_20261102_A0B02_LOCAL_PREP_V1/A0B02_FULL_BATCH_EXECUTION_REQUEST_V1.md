# 第二批 22 个 A `a0b02` 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_LIMITED_REVIEW / DO_NOT_EXECUTE`。

本请求只固定未来可能执行的 `control-upload → 工程验收并 record-result PASS → batch-extract`。本地准备没有连接服务器，没有初始化或修改真实 execution policy，也没有读取 DB、地图、mini、数值数组、排除文件或另一主线文件。

## 1. 固定对象

- contract / batch / future policy entry / role：`SF-OBS-BOUNDARY-20261026-v1` / `a0b02` / `scaleout_batch_a0b02` / `A`；
- plan SHA-256：`8499eabc158244353cb69ec1c5afbbbe2a6989f15a32d013c6468b3391800178`；
- batch specification SHA-256：`8a5ac6a9e17f12eada26323f78e3f94b4a9c0bf9806dc9b668fb197ab5af55ef`；
- control script / manifest SHA-256：`adc59e3522d6862a44da6764ccc6fffcc0d2fbc92b20c37c81b9d05c7c261ddf` / `4c0b838da4ec6b7ec352446230ed81b4e59c813d38aa5db1b72ad419f256634b`；
- control script 大小：`441,726 B < 1,048,576 B`；1 MiB 仅为 runner v4 的上传载荷上限，不是资源门槛；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- A ledger revision 46 SHA-256：`43b876eb3f2a598a9f577309b97433cec78ff91061e0b3fbea708d2c9befdf58`；
- 时钟记录 SHA-256：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- preparer v5 / bundle validator v2 / A acceptance validator v2 SHA-256：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c` / `dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee` / `021038d4a788b1a656f7ef2757f93dc8da13a86d64c94c708b6cca48f5f1eeb2`；
- gate v9 / runner v4 / driver v13 / worker v13 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。

## 2. 固定父日志与规划量

以下是 revision 46 中全部 22 个 `NOT_STARTED` A 父日志，按字典序固定。`冻结 grid_points` 来自 SHA 固定的 `parents.csv`，不是提取器网格；`valid_anchors_provisional` 也只是冻结表规划字段。提取器网格只有实际提取后才能从固定时间线按正式规则重算，验收时必须单列，不能用本表任一列替代。

| # | 父日志 | 城市 | 冻结 grid_points | valid_anchors_provisional | max_records | 预计物理读 (B) | 规划活动时长 (s) |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | `2021.08.30.14.36.46_veh-08` | Pittsburgh | 324 | 297 | 341 | 519,651,785 | 85 |
| 2 | `2021.08.30.15.12.56_veh-08` | Pittsburgh | 349 | 233 | 367 | 426,369,989 | 69 |
| 3 | `2021.09.15.02.49.19_veh-53` | Singapore | 392 | 322 | 412 | 695,410,236 | 91 |
| 4 | `2021.09.24.14.23.05_veh-45` | Pittsburgh | 755 | 658 | 793 | 973,506,589 | 175 |
| 5 | `2021.09.27.00.26.37_veh-53` | Singapore | 347 | 295 | 365 | 699,635,679 | 84 |
| 6 | `2021.09.27.00.59.11_veh-53` | Singapore | 349 | 314 | 367 | 655,382,351 | 89 |
| 7 | `2021.09.27.01.39.29_veh-53` | Singapore | 343 | 257 | 361 | 596,836,919 | 75 |
| 8 | `2021.09.27.02.14.28_veh-53` | Singapore | 352 | 293 | 370 | 687,714,487 | 84 |
| 9 | `2021.09.27.03.01.16_veh-53` | Singapore | 334 | 255 | 351 | 630,285,106 | 74 |
| 10 | `2021.09.27.03.33.50_veh-53` | Singapore | 355 | 291 | 373 | 677,531,225 | 83 |
| 11 | `2021.09.27.04.07.22_veh-53` | Singapore | 354 | 299 | 372 | 712,783,970 | 85 |
| 12 | `2021.09.27.07.01.13_veh-53` | Singapore | 240 | 186 | 252 | 589,685,314 | 57 |
| 13 | `2021.09.27.07.38.19_veh-53` | Singapore | 322 | 231 | 339 | 604,454,932 | 68 |
| 14 | `2021.10.18.12.56.18_veh-28` | Boston | 453 | 356 | 476 | 974,361,673 | 99 |
| 15 | `2021.10.18.13.41.04_veh-28` | Boston | 435 | 338 | 457 | 850,580,061 | 95 |
| 16 | `2021.10.18.14.24.40_veh-28` | Boston | 312 | 241 | 328 | 717,225,960 | 71 |
| 17 | `2021.10.18.14.57.04_veh-28` | Boston | 381 | 248 | 401 | 721,723,475 | 72 |
| 18 | `2021.10.18.15.36.48_veh-28` | Boston | 318 | 235 | 334 | 766,271,085 | 69 |
| 19 | `2021.10.18.17.49.44_veh-28` | Boston | 309 | 225 | 325 | 763,567,024 | 67 |
| 20 | `2021.10.18.18.22.08_veh-28` | Boston | 347 | 239 | 365 | 729,124,942 | 70 |
| 21 | `2021.10.18.18.54.22_veh-28` | Boston | 244 | 157 | 257 | 526,742,312 | 50 |
| 22 | `2021.10.18.19.25.53_veh-28` | Boston | 512 | 325 | 538 | 802,056,870 | 92 |

合计冻结 grid `8,127`、provisional anchors `6,295`、预计物理读 `15,320,901,984 B`。预计物理读沿用六个已验收 D0/V0 点的 `read_bytes/(shard+map)` 中位数 `1.35558785353449` 跨角色外推；缓存、城市地图与 A input-only 差异均未覆盖，所以它不是保证或门槛。逐父日志 read_bytes 硬上限合计 `58,546,675,712 B`。

规划活动时间合计 `1,804 s`；再加 22 次 30 s 最小双采样间隔和 22 次 60 s 冷却，无额外等待时约 `3,784 s`（1 小时 03 分 04 秒）。该值不含 control-upload、本地验收及额外门禁等待，不保证 22 个或其中 8 个以上全部完成。

## 3. A input-only 边界与方法披露

1. 所有 extraction request 固定 `role=A`、`targets=false`；禁止 B、未来目标、loader、过滤器、K 与科学评分。
2. 工程验收必须由固定 A acceptance validator v2 核对：`A_future_read=false`、`future_validity=UNCHECKED_A_INPUT_ONLY`、只有 inputs manifest、没有 targets manifest，并逐父日志验证 `records + formal_exclusions = extractor_grid`。此处的 extractor grid 必须从该父日志固定时间线按正式范围规则重算，不能用冻结 `grid_points` 或 `valid_anchors_provisional` 代替。
3. “无 targets”的证据边界是 extractor v5 的 A 分支、每父日志全新的输出根，以及回执只列 inputs manifest/inputs 数值工件；回执不枚举服务器目录。因此后续报告不得把它描述成远端目录的完整枚举证明。
4. `A_future_read=false` 只表示没有读取未来坐标、朝向、物体数据或目标，不表示未读取未来 lidar/ego-pose 时间戳元数据。timeline/anchor 构造会读取未来时间戳元数据；跨分片时间戳冲突或非整数时间戳可以中止整个父日志；缺 ego-pose 行会使相应帧从 timeline 消失。这些披露必须保留。

若出现任何未来坐标、朝向、物体数据或目标被读取的证据，立即停止并按严重问题报告，不得自行修改或解释。

## 4. 时间与最晚结束证明

plan 固定 `mainline_time_clock_basis=local`、start deadline `18:00`、next mainline action `19:30`、policy expiry `18:50`。真实 driver 截止线为：

```text
cutoff = min(18:00, 19:30 - 2880 s) - 300 s = 17:55:00+08:00
```

单父日志 worker SSH 本机上限为 `1800 + 1080 + 120 = 3000 s`。最后一个父日志必须严格早于 17:55 启动，因而严格早于 18:45 返回；这既早于 18:50 policy expiry，也早于 19:30。固定时钟记录在约 `2026-11-02 19:56:40+08:00` 满 24 小时，最晚上界仍在有效期内；执行时必须由真实 `validate_plan` 再核对。

到 cutoff 尚未启动的父日志留在 `NOT_STARTED`，不算单父日志失败，但整批不能登记完整 PASS，runner 也不是成功退出；A validator v2 没有自动部分验收路径，必须停下报告并另行决定。

## 5. 等待、失败与占用

- 四项硬门槛不变：load1 `<=24.0`、MemAvailable `>=8 GiB`、I/O PSI some avg60 `<=10.0`、full avg60 `<=5.0`；真正放行要求连续两次 some `<=2.0`、full `<=1.0`。
- control-upload 与每个父日志在首次服务器写入/数据读取前最多等待 1,800 秒；一直不满足则 fail-closed。
- 已进入 `RUNNING` 的父日志若门禁超时，记为 `FAILED_PRESERVED` 并停止整批；重跑必须单独批准。失败、断线、超时、身份/SHA 不符或状态不明都停止、保留证据和占用；不重试、不清理、不自动重连、不放宽。
- 未来 occupancy window 固定为 `a0b02-hold`。用户已说明另一主线在 19:30 前没有服务器动作且 T7 已结束；正式批准仍须按当时事实填写 `running=false`、两个 T7 字段为 `null`，并由用户担保占用、VPN 与唤醒。

## 6. 固定命令（现在不得运行）

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'a0b02' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'a0b02' 'batch-extract'
```

未来每个动作必须有单独 approval JSON 和执行方式记录，只对固定 runner 命令申请 `sandbox_permissions=require_escalated`；runner 返回或提权被拒后先 close，再读证据。control-upload 工程验收并 record-result PASS 后才可打开 batch-extract。

Claude 对本批有限复审 PASS、真实条目另行全锁初始化且用户逐项批准前，上述命令不得运行。本请求不授权任何服务器连接、真实数据读取、GPU、K、A4、训练或其他父日志。
