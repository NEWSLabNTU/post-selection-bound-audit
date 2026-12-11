# 第一批 22 个 A `a0b01` 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_LIMITED_REVIEW / DO_NOT_EXECUTE`。

本请求只固定未来可能执行的 `control-upload → 工程验收并 record-result PASS → batch-extract`。本地准备没有连接服务器，没有初始化或修改真实 execution policy，也没有读取 DB、地图、mini、数值数组或另一主线文件。

## 1. 固定对象

- contract / batch / future policy entry / role：`SF-OBS-BOUNDARY-20261026-v1` / `a0b01` / `scaleout_batch_a0b01` / `A`；
- plan SHA-256：`f81d7c62748f111f46997b8e478ed0ad0eb0d4de7acb0412837bacc996b392d3`；
- batch specification SHA-256：`416d123e2ee6eef43b7d0bfa5cfa28862f148c3cc4985c8ab42977c1be450130`；
- control script / manifest SHA-256：`7f3f64c32cec8e3afcdaf654ac0260059882690db43f517ad4dbac221b45be31` / `c31d7688e8b3949f7a1d4ccfde2c8ab25bf7fb12b0f24fbc69cd098b54822a41`；
- control script 大小：`476,781 B < 1,048,576 B`；1 MiB 是本地上传载荷上限，不是资源门槛；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- A ledger revision 2 SHA-256：`35d2aaa7ce72d66d366464318665f1ae05d92981ea4c1aa7520cc67c29a97e6c`；
- 时钟记录 SHA-256：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- preparer v5 / bundle validator v2 / A acceptance validator v2 SHA-256：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c` / `dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee` / `021038d4a788b1a656f7ef2757f93dc8da13a86d64c94c708b6cca48f5f1eeb2`；
- gate v9 / runner v4 / driver v13 / worker v13 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。

## 2. 固定父日志与规划量

以下是 revision 2 中按字典序最前的 22 个 `NOT_STARTED` A 父日志；顺序已经固定：

| # | 父日志 | 城市 | extractor grid | max_records | 物理读硬上限 (B) | 规划活动时长 (s) |
|---:|---|---|---:|---:|---:|---:|
| 1 | `2021.05.19.13.46.13_veh-27` | Las Vegas | 1011 | 1062 | 5795807232 | 263 |
| 2 | `2021.05.19.16.30.14_veh-27` | Las Vegas | 1062 | 1116 | 5717553152 | 276 |
| 3 | `2021.05.20.16.02.19_veh-36` | Las Vegas | 171 | 180 | 3224539136 | 53 |
| 4 | `2021.05.21.13.15.49_veh-25` | Las Vegas | 1017 | 1068 | 5885808640 | 265 |
| 5 | `2021.05.21.14.55.23_veh-25` | Las Vegas | 956 | 1004 | 5922545664 | 249 |
| 6 | `2021.05.21.19.38.21_veh-25` | Las Vegas | 577 | 606 | 4630614016 | 155 |
| 7 | `2021.05.24.17.57.11_veh-35` | Las Vegas | 1155 | 1213 | 6127083520 | 299 |
| 8 | `2021.08.18.06.04.33_veh-51` | Singapore | 365 | 384 | 2584920064 | 102 |
| 9 | `2021.08.18.06.42.12_veh-51` | Singapore | 362 | 381 | 2644004864 | 101 |
| 10 | `2021.08.18.08.10.40_veh-51` | Singapore | 351 | 369 | 2630008832 | 98 |
| 11 | `2021.08.19.14.17.23_veh-28` | Boston | 360 | 378 | 2619834368 | 100 |
| 12 | `2021.08.25.14.46.50_veh-45` | Pittsburgh | 522 | 549 | 2527178752 | 141 |
| 13 | `2021.08.25.17.10.24_veh-45` | Pittsburgh | 649 | 682 | 2704289792 | 173 |
| 14 | `2021.08.25.18.07.15_veh-45` | Pittsburgh | 591 | 621 | 2781487104 | 158 |
| 15 | `2021.08.25.19.15.01_veh-45` | Pittsburgh | 514 | 540 | 2614276096 | 139 |
| 16 | `2021.08.25.20.03.37_veh-45` | Pittsburgh | 367 | 386 | 2505580544 | 102 |
| 17 | `2021.08.27.14.14.40_veh-45` | Pittsburgh | 669 | 703 | 2689589248 | 178 |
| 18 | `2021.08.27.14.32.45_veh-28` | Boston | 261 | 275 | 2545598464 | 76 |
| 19 | `2021.08.27.15.03.22_veh-28` | Boston | 298 | 313 | 2713333760 | 85 |
| 20 | `2021.08.27.16.46.47_veh-45` | Pittsburgh | 526 | 553 | 2642145280 | 142 |
| 21 | `2021.08.30.13.08.03_veh-08` | Pittsburgh | 376 | 395 | 2549637120 | 104 |
| 22 | `2021.08.30.13.47.20_veh-08` | Pittsburgh | 352 | 370 | 2536435712 | 98 |

合计 grid `12,512`、max_records `13,148`，逐父日志物理读硬上限合计 `76,592,271,360 B`。使用既有六个已验收 D0/V0 父日志的 `read_bytes/(shard+map)` 中位数 `1.35558785353449` 作跨角色外推，预计物理读约 `39,783,292,256 B`；这是缓存和角色差异均未覆盖的规划值，不是保证或门槛。

规划活动时间合计 `3,357 s`；加 22 次 30 s 最小双样本间隔和 22 次 60 s 冷却，无额外等待时约 `5,337 s`（1 小时 28 分 57 秒）。该值不含 control-upload 与本地验收，亦不包含门禁额外等待。22 个不保证全部完成。

## 3. A input-only 边界与方法披露

1. extraction request 固定 `role=A`、`targets=false`；禁止 B、未来目标和科学评分。
2. 工程验收必须由固定 A acceptance validator v2 核对：`A_future_read=false`、`future_validity=UNCHECKED_A_INPUT_ONLY`、只有 inputs manifest、无 targets manifest，且每个父日志 `records + formal_exclusions = extractor_grid`。
3. “无 targets”的证据边界不能只引用回执的 `targets_absent=true`：依据是 extractor v5 的 A 分支、一个新的输出根、回执中只有 inputs manifest/inputs 数值工件；回执不会枚举远端目录。该边界必须在最终验收报告中原样披露。
4. `A_future_read=false` 仅表示没有读取未来坐标、朝向、物体数据或目标，不表示未来 lidar/ego-pose 时间戳元数据未读。timeline/anchor 构造会读取未来时间戳元数据；跨分片时间戳冲突或非整数时间戳可以中止整个父日志；缺 ego-pose 行会使相应帧从 timeline 消失。以上是已批准的方法披露，不得省略。
5. 本批只做 input-only 工程提取，不运行过滤器、不占用 K、不运行 loader、不计算误差或科学统计。

若出现任何未来坐标、朝向、物体数据或目标被读取的证据，必须立即停止并按严重问题报告，不得自行修改或解释。

## 4. 时间、时钟与最晚结束证明

plan 固定：

- `mainline_time_clock_basis=local`；
- `true_start_deadline_utc=2026-11-02T18:00:00+08:00`；
- `true_next_mainline_action_utc=2026-11-02T19:30:00+08:00`；
- `policy_expires_at=2026-11-02T18:00:00+08:00`。

真实 driver 截止线：

```text
cutoff = min(18:00, 19:30 - 2880 s) - 300 s
       = 17:55:00+08:00
```

单父日志 worker SSH 本机上限为 `1800 + 1080 + 120 = 3000 s`。最后一个父日志必须严格早于 17:55 启动，因而严格早于 18:45 返回，早于 19:30 至少 45 分钟。到截止线未启动的父日志保持 `NOT_STARTED`，留到后续批次；这不等于该父日志提取失败，但整批不能登记完整 PASS。

固定时钟记录测于约 `2026-11-01 19:56:40+08:00`，24 小时有效期到约 `2026-11-02 19:56:40+08:00`；本批最晚上界 18:45 仍在有效期内。执行时仍须由真实 `validate_plan` 复核，不能凭本文绕过门禁。

## 5. 等待、失败与占用窗口

- 四项硬门槛不变：load1 `<=24.0`、MemAvailable `>=8 GiB`、I/O PSI some avg60 `<=10.0`、full avg60 `<=5.0`；真正放行仍要求最后两次 some `<=2.0`、full `<=1.0`。
- control-upload 与每个父日志在第一次服务器写入/数据读取前最多等待 1,800 秒；一直不满足则 fail-closed。
- 父日志进入 `RUNNING` 后门禁超时会记为 `FAILED_PRESERVED` 并停止整批；重跑须另行批准。任一步失败、断线、超时、SHA/身份不符或状态不明，停止并保留占用；不重试、不清理、不自动重连、不放宽。
- 未来 occupancy window 固定命名为 `a0b01-hold`。用户已说明另一主线在 19:30 前无服务器动作且 T7 已结束；正式批准时仍须按当时事实写 `other_mainline_server_action_running_user_confirmed=false`，两个 T7 共存字段为 `null`，并由用户明确担保占用、VPN 与唤醒状态。

## 6. 固定命令（现在不得运行）

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'a0b01' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'a0b01' 'batch-extract'
```

未来每个动作都必须有单独 approval JSON 和执行方式记录，只对固定 runner 命令申请 `sandbox_permissions=require_escalated`；runner 返回或提权被拒后先 close，再读证据。control-upload 工程验收并 record-result PASS 后，才能打开 batch-extract。

Claude 对本批有限复审 PASS、真实条目另行全锁初始化且用户逐项批准前，上述命令不得运行。本请求不授权服务器连接、真实数据、GPU、K、A4、训练或任何其他父日志。
