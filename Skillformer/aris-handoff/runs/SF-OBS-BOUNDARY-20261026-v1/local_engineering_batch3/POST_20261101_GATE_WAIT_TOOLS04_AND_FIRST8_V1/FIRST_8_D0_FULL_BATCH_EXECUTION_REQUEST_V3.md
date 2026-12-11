# 首批 8 个 D0 全量提取执行请求 v3（23:00 监看版，未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_REVIEW / DO_NOT_EXECUTE`。

本请求只固定未来的 `control-upload → 验收 → batch-extract` 顺序。本地准备未连接服务器、未初始化真实 policy；必须先有 rcharv4tools04 上传在 23:20 前工程 PASS。

## 1. 固定对象

- batch / role：`full_d0_batch02_runtime_v3` / `D0`；
- plan SHA-256：`e591054e0811b4356c50c1276ec426b8eff57de2baee337edebe1ffdd3502e5f`；
- control script / manifest SHA-256：`109e24a773df422da718f7495dc2e39a9f5e496a609cff50108081b753cd81ac` / `d199b796d5d7e3361f1173e8bbbaec72c7e18639f327b668ad5b9882f688c325`；
- gate v9 / runner v3 / driver v13 / ledger v2 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` / `b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5`；
- D0 ledger revision 8 SHA-256：`b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`；
- 时钟记录 SHA-256：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- worker v13 固定在新工具目录 `scaleout_rchar_v4_v2`，SHA-256：`0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。

## 2. 8 个固定父日志与规划量

| # | 父日志 | 城市 | 预计物理读 (B) | 原提取规划 (s) |
|---:|---|---|---:|---:|
| 1 | `2021.05.14.16.27.17_veh-35` | Las Vegas | 1,396,406,274 | 137 |
| 2 | `2021.05.17.16.59.41_veh-30` | Las Vegas | 1,502,530,975 | 145 |
| 3 | `2021.08.18.18.46.28_veh-40` | Boston | 459,862,597 | 121 |
| 4 | `2021.08.18.19.08.11_veh-40` | Boston | 530,728,999 | 134 |
| 5 | `2021.08.23.14.02.02_veh-42` | Pittsburgh | 383,699,121 | 136 |
| 6 | `2021.09.13.21.07.09_veh-45` | Pittsburgh | 353,488,034 | 144 |
| 7 | `2021.09.24.06.28.45_veh-51` | Singapore | 597,275,566 | 162 |
| 8 | `2021.09.28.08.23.59_veh-50` | Singapore | 584,732,496 | 163 |

合计预计物理读 `5,808,724,062 B`。无 gate 等待时的规划为 `1,142 s` 提取 + `8×60 s` 冷却 + `8×30 s` 最小双样本间隔 = `1,862 s`（约 31 分 02 秒）。这是规划而非上界；T7 共存、其他用户、缓存和 gate 等待均会改变结果。

## 3. 时间公式与最晚结束证明

plan 固定 `mainline_time_clock_basis=local`，`true_next_mainline_action_utc` 和 `true_start_deadline_utc` 均为 `2026-11-02T00:30:00+08:00`。真实 driver 公式为：

```text
cutoff = min(00:30, 00:30 - 2880 s) - 300 s
       = 23:37:00+08:00
```

单父日志 worker SSH 本机上限为 `1800 + 1080 + 120 = 3000 s`。driver 要求每次启动严格早于 23:37，因此最后一个实际启动的父日志即使在截止线前一瞬启动，也严格早于 00:27 返回，早于 00:30 三分钟。没有在 cutoff 前启动的父日志不会有结束时刻，也不保证 8 个全部完成。

任何 SSH 不得早于 `23:00`。rcharv4tools04 必须在 `23:20` 前验收 PASS，否则本 bundle 不启动、以后也不再使用。时钟记录必须继续处于 24 小时有效期。

## 4. 顺序、等待与停止规则

1. 工具上传工程 PASS 后，open 本批 `control-upload`，运行一次 runner，立即 close；
2. 控制文件上传完整验收并 record-result PASS 后，才可 open `batch-extract`；
3. batch-extract 一次一个父日志；每个父日志启动前按不变硬门槛等待，最多 1,800 秒；
4. 完成工程验收和释放判断后停止。

四项门槛仍为 load1 `<=24.0`、MemAvailable `>=8 GiB`、I/O PSI some `<=10.0`、full `<=5.0`。若一直超限而等满 1,800 秒，或在等待期间到达 cutoff，该父日志记为 `FAILED_PRESERVED`，整批停止；此路径没有读取 DB/地图、没有启动提取，重跑必须另行批准。SSH 断线、超时、SHA/身份不符、状态不明或任何已启动父日志失败也立即停止，保留证据并继续占用，不重试、不清理、不自动重连、不放宽门槛。

8 个不一定都完成；到截止线未启动者的最终状态必须以真实 driver/账本证据为准，不得用计划推断。不得访问 B、mini、`data/h5`、`runtime`、GPU 或 T7 的 `terminal.json`、`ps` 或目录。

## 5. 占用与未来批准条件

未来批准必须列出尚未释放的 occupancy window。用户担保在全部获批动作结束并完成释放判断前不给另一主线新的批准行，时间到不自动释放。若 T7 仍在运行，必须使用 gate v9 已复审的 coexistence true 路径并绑定原决定和回复 SHA；除 T7 外有新动作则另行确认。两条 runner 命令分别申请 `sandbox_permissions=require_escalated`、分别写 approval JSON 和执行方式记录；返回后先 close 再读证据。

## 6. 固定命令（现在不得运行）

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'full_d0_batch02_runtime_v3' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'full_d0_batch02_runtime_v3' 'batch-extract'
```

Claude PASS、真实条目另行全锁初始化及用户逐字批准前，以上命令不得运行。本请求不授权服务器、数据、GPU、训练、K、A4、calib04 或其他父日志。
