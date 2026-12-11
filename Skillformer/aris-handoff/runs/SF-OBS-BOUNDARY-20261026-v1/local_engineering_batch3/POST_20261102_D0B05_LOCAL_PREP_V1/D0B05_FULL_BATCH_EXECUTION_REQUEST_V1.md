# 第三批 28 个 D0 `d0b05` 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_LIMITED_REVIEW / DO_NOT_EXECUTE`。

本请求只固定未来可能执行的 `control-upload → 工程验收并 record-result PASS → batch-extract`。本地准备没有连接服务器，没有初始化或修改真实 execution policy，也没有读取 DB、地图、mini、数值数组、排除文件或另一主线文件。

## 1. 固定对象

- contract / batch / future policy entry / role：`SF-OBS-BOUNDARY-20261026-v1` / `d0b05` / `scaleout_batch_d0b05` / `D0`；
- plan SHA-256：`143da067d650b6715ac959fa6317ba49c93da7056156a89f5a6ae137a3f01745`；
- batch specification SHA-256：`1efe3a0ba2a5cb526b7c27bef773b4ed8ea783a03daa96751f7ddad5f5f61bf8`；
- control script / manifest SHA-256：`15772fc37bcc3f6589acd433fa2b7272deb08714c4d7eb3dc20a137df2067cea` / `f6ad932479b5d0d9fe9bfd79f5a4df768307e291b6a711afb8df337c316ddaef`；
- control script 大小：`660,389 B < 1,048,576 B`；1 MiB 仅为 runner v4 的上传载荷上限，不是资源门槛；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- D0 ledger revision 48 SHA-256：`b1eb2287a1cb5d9df1b2d95f2d1dcd7ddf9f0f4d06349cda63cf229abdb56813`；
- 历史首个 D0 `2021.05.14.00.01.18_veh-30` 已明确排除，不在本批；
- 时钟记录 SHA-256：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- preparer v5 / bundle validator v2 / full-batch acceptance validator v4 SHA-256：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c` / `dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee` / `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`；
- gate v9 / runner v4 / driver v13 / worker v13 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。

## 2. 固定父日志与规划量

以下是 revision 48 中排除历史首个 D0 后，按字典序最前的 28 个 `NOT_STARTED`。`冻结 grid_points` 来自 SHA 固定的 `parents.csv`，不是提取器网格；提取器网格只有实际提取后才能从固定时间线按正式规则重算，验收时必须单列。

| # | 父日志 | 城市 | 冻结 grid_points | valid_anchors_provisional | max_records | 预计物理读 (B) | 规划活动时长 (s) |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | `2021.05.14.16.44.42_veh-35` | Las Vegas | 705 | 555 | 741 | 3,140,331,657 | 149 |
| 2 | `2021.05.14.17.13.58_veh-30` | Las Vegas | 880 | 751 | 924 | 4,191,961,751 | 198 |
| 3 | `2021.05.14.18.15.19_veh-35` | Las Vegas | 1006 | 855 | 1057 | 4,618,337,293 | 224 |
| 4 | `2021.05.14.22.06.56_veh-30` | Las Vegas | 1088 | 961 | 1143 | 5,495,102,886 | 251 |
| 5 | `2021.05.17.17.32.24_veh-30` | Las Vegas | 1053 | 801 | 1106 | 4,589,830,820 | 211 |
| 6 | `2021.05.17.22.28.24_veh-30` | Las Vegas | 1020 | 898 | 1071 | 4,878,354,746 | 235 |
| 7 | `2021.05.18.17.16.52_veh-30` | Las Vegas | 1134 | 1024 | 1191 | 5,506,901,923 | 266 |
| 8 | `2021.05.18.21.31.22_veh-30` | Las Vegas | 1030 | 764 | 1082 | 4,313,511,262 | 201 |
| 9 | `2021.05.20.16.52.07_veh-35` | Las Vegas | 1013 | 785 | 1064 | 4,441,823,704 | 207 |
| 10 | `2021.05.20.17.51.23_veh-24` | Las Vegas | 840 | 753 | 882 | 4,819,098,596 | 199 |
| 11 | `2021.05.20.19.08.30_veh-35` | Las Vegas | 672 | 590 | 706 | 3,506,562,651 | 158 |
| 12 | `2021.05.20.19.10.19_veh-24` | Las Vegas | 962 | 797 | 1011 | 4,597,659,828 | 210 |
| 13 | `2021.05.21.11.47.54_veh-27` | Las Vegas | 1307 | 1084 | 1373 | 5,620,355,907 | 281 |
| 14 | `2021.05.21.13.48.27_veh-27` | Las Vegas | 1084 | 929 | 1139 | 5,707,146,845 | 243 |
| 15 | `2021.05.21.19.37.23_veh-27` | Las Vegas | 551 | 514 | 579 | 3,582,642,839 | 139 |
| 16 | `2021.05.24.12.22.13_veh-47` | Las Vegas | 1048 | 878 | 1101 | 4,685,072,644 | 230 |
| 17 | `2021.05.24.14.25.02_veh-47` | Las Vegas | 1066 | 865 | 1120 | 5,072,752,898 | 227 |
| 18 | `2021.05.26.12.29.50_veh-35` | Las Vegas | 1071 | 872 | 1125 | 4,325,443,559 | 228 |
| 19 | `2021.05.26.17.56.15_veh-35` | Las Vegas | 1032 | 957 | 1084 | 4,678,576,233 | 250 |
| 20 | `2021.08.23.12.33.24_veh-42` | Pittsburgh | 458 | 342 | 481 | 527,813,942 | 96 |
| 21 | `2021.08.23.13.17.08_veh-42` | Pittsburgh | 492 | 411 | 517 | 541,384,223 | 113 |
| 22 | `2021.08.23.16.51.29_veh-42` | Pittsburgh | 476 | 430 | 500 | 719,335,906 | 118 |
| 23 | `2021.08.23.17.05.22_veh-40` | Boston | 309 | 255 | 325 | 784,111,229 | 74 |
| 24 | `2021.08.23.17.36.45_veh-42` | Pittsburgh | 419 | 403 | 440 | 744,633,040 | 111 |
| 25 | `2021.08.23.18.02.44_veh-40` | Boston | 369 | 252 | 388 | 706,420,819 | 73 |
| 26 | `2021.08.23.18.16.02_veh-42` | Pittsburgh | 358 | 335 | 376 | 611,684,271 | 94 |
| 27 | `2021.08.23.18.38.30_veh-40` | Boston | 365 | 246 | 384 | 730,524,169 | 72 |
| 28 | `2021.08.23.19.08.29_veh-42` | Pittsburgh | 406 | 380 | 427 | 644,654,944 | 105 |

合计冻结 grid `22,214`、provisional anchors `18,687`、预计物理读 `93,782,030,585 B`。预计值沿用六个已验收 D0/V0 点的 `read_bytes/(shard+map)` 中位数 `1.35558785353449`；缓存状态和共享负载造成的偏差未覆盖，它不是保证或门槛。逐父日志 read_bytes 硬上限合计 `129,311,358,976 B`。

规划活动时间合计 `4,963 s`；再加 28 次 30 s 最小双采样间隔与 28 次 60 s 冷却，无额外等待时约 `7,483 s`（2 小时 04 分 43 秒）。该值不含 control-upload、本地验收及额外门禁等待，不保证 28 个或其中 8 个以上全部完成。

## 3. 工程验收与部分完成

- 每个父日志必须满足 D0 正式验收，包括 `records + formal_exclusions = extractor_grid`；这里的 extractor grid 从固定时间线按正式规则重算，不与冻结 `grid_points` 混用。
- 完整批次使用 `validate_full_batch_acceptance_v4.py`。它必须以非零退出码拒绝任何缺项、顺序差异、证据绑定或限额不符。
- cutoff 前未启动的父日志保持 `NOT_STARTED`，下一批再跑；这不是单父日志失败，但整批 runner 非成功退出，且不得登记 batch-extract PASS 或 FAILED。validator v4 的完整批次验收会 fail-closed；保留证据、停下报告，由用户另行决定如何登记部分完成。
- 已进入 `RUNNING` 的父日志如果门禁或提取失败，则保留失败历史并转为 `FAILED_PRESERVED`，整批立即停止；不得静默重试或跳到下一父日志。

## 4. 时间与最晚结束证明

plan 固定 `mainline_time_clock_basis=local`、start deadline `18:00`、next mainline action `19:30`、policy expiry `18:50`。真实 driver 截止线：

```text
cutoff = min(18:00, 19:30 - 2880 s) - 300 s = 17:55:00+08:00
```

单父日志 worker SSH 本机上限为 `3000 s`。最后一个父日志严格早于 17:55 启动，因此严格早于 18:45 返回；早于 18:50 policy expiry 与 19:30 主线时刻。固定时钟记录约在 `2026-11-02 19:56:40+08:00` 满 24 小时，最晚上界仍有效；执行时仍须由真实 `validate_plan` 复核。

## 5. 等待、失败与占用

- 四项硬门槛不变：load1 `<=24.0`、MemAvailable `>=8 GiB`、I/O PSI some avg60 `<=10.0`、full avg60 `<=5.0`；真正放行要求连续两次 some `<=2.0`、full `<=1.0`。
- control-upload 与每个父日志在首次服务器写入/数据读取前最多等待 1,800 秒；一直不满足则 fail-closed。
- 任一步失败、断线、超时、身份/SHA 不符或状态不明都停止、保留证据和占用；不重试、不清理、不自动重连、不放宽。
- 未来 occupancy window 固定为 `d0b05-hold`。正式批准须按当时事实填写 `running=false`、两个 T7 字段为 `null`，并由用户担保占用、VPN 与唤醒。
- 不访问 B、mini、`data/h5`、`runtime`、GPU 或另一主线文件。

## 6. 固定命令（现在不得运行）

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b05' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b05' 'batch-extract'
```

未来每个动作必须有单独 approval JSON 和执行方式记录，只对固定 runner 命令申请 `sandbox_permissions=require_escalated`；runner 返回或提权被拒后先 close，再读证据。control-upload 工程验收并 record-result PASS 后才可打开 batch-extract。

Claude 对本批有限复审 PASS、真实条目另行全锁初始化且用户逐项批准前，上述命令不得运行。本请求不授权任何服务器连接、真实数据读取、GPU、K、A4、训练或其他父日志。
