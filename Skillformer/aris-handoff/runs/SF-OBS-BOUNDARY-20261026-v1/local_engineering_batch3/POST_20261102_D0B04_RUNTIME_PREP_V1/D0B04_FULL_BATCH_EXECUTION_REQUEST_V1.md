# 第二批 12 个 D0 `d0b04` 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_REVIEW / DO_NOT_EXECUTE`。

本请求仅固定未来的 `control-upload → 工程验收并 record-result PASS → batch-extract`。`scaleout_rchar_v4_v2` 工具已经上传并验收；本批不重传工具。本地准备没有连接服务器，也没有初始化或修改真实 execution policy。

## 1. 固定对象

- batch / future policy entry / role：`d0b04` / `scaleout_batch_d0b04` / `D0`；
- plan SHA-256：`65fc3471858b77a89adf15f2666a72c8b29e2569b193d7f422d150107b65edd7`；
- control script / manifest SHA-256：`1ea0d353147e67b17a8b8437c8b1b28b82be2daf622d15f9815ec7c279b417b4` / `5f8f331cf80d1a13678c015d66cbb6f88763a35a17d830164ce6f378bd60337e`；
- control script 大小：`244,766 B < 262,144 B`，距 runner 的 256 KiB 上限尚有 `17,378 B`；
- gate v9 / runner v3 / driver v13 / ledger v2 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` / `b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5`；
- D0 ledger revision 24 SHA-256：`0b90bf0d75e43b1a597aaa6cb5e396280b9d214928f71e06da8a19b86420aed2`；
- 时钟记录 SHA-256：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- worker v13 固定在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/formal_scaleout_remote_worker_v13.py`，SHA-256：`0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。

12 个父日志在 revision 24 中均为 `NOT_STARTED`，四城各 3 个。历史首个 D0 `2021.05.14.00.01.18_veh-30` 明确不在本批中。

## 2. 12 个固定父日志与规划量

| # | 父日志 | 城市 | 预计物理读 (B) | 预计活动耗时 (s) | 含 30 s 门禁与 60 s 冷却 (s) |
|---:|---|---|---:|---:|---:|
| 1 | `2021.05.18.19.20.18_veh-30` | Las Vegas | 2,402,422,680 | 100 | 190 |
| 2 | `2021.05.20.16.57.20_veh-24` | Las Vegas | 3,128,038,450 | 126 | 216 |
| 3 | `2021.05.26.14.20.58_veh-35` | Las Vegas | 2,808,531,641 | 137 | 227 |
| 4 | `2021.09.28.13.45.15_veh-28` | Boston | 615,920,820 | 41 | 131 |
| 5 | `2021.09.24.19.05.37_veh-48` | Boston | 619,640,987 | 41 | 131 |
| 6 | `2021.09.02.15.02.56_veh-40` | Boston | 534,610,188 | 43 | 133 |
| 7 | `2021.10.01.18.24.31_veh-44` | Pittsburgh | 470,756,578 | 63 | 153 |
| 8 | `2021.09.15.12.49.18_veh-45` | Pittsburgh | 462,849,835 | 67 | 157 |
| 9 | `2021.09.13.13.20.43_veh-45` | Pittsburgh；原 calib04 | 719,896,707 | 142 | 232 |
| 10 | `2021.08.25.08.40.28_veh-51` | Singapore | 638,286,241 | 65 | 155 |
| 11 | `2021.08.30.07.59.13_veh-51` | Singapore | 634,554,969 | 67 | 157 |
| 12 | `2021.09.28.07.50.17_veh-50` | Singapore | 602,617,059 | 69 | 159 |

合计预计物理读 `13,638,126,155 B`。无额外 gate 等待时，规划为 `961 s` 活动时间 + `12×60 s` 冷却 + `12×30 s` 最小双样本间隔 = `2,041 s`（约 34 分 01 秒）。

预计物理读使用六个已验收父日志的 `read_bytes / (shard_bytes + map_bytes)` 中位数 `1.35558785353449` 外推；活动耗时使用既有规划式 `max(20, ceil(10 + 0.25 × valid_anchors_provisional))`。二者都是规划值，缓存状态和共享服务器负载会造成偏差，不是上界，也不保证 12 个、或 8 个以上父日志全部完成。

## 3. calib04 的并入条件

`2021.09.13.13.20.43_veh-45` 原来属于锁定的 calib04；本请求把它作为 Pittsburgh 的 D0 父日志并入全量批次。未来用户批准必须逐字明确同意“calib04 随 d0b04 解锁并入全量”。若批准中没有这项明确同意，gate 不得打开、本批不得启动。

旧 policy 条目 `scaleout_batch_calib04` 必须保持全部上锁且不使用；不得把本批执行或结果登记到旧条目，也不得修改或删除旧 calib04 文件和证据。

## 4. 时间公式、时钟有效期与最晚结束证明

plan 固定 `mainline_time_clock_basis=local`，`true_next_mainline_action_utc` 和 `true_start_deadline_utc` 均为 `2026-11-02T13:00:00+08:00`。真实 driver 公式为：

```text
cutoff = min(13:00, 13:00 - 2880 s) - 300 s
       = 12:07:00+08:00
```

单父日志 worker SSH 本机上限为 `1800 + 1080 + 120 = 3000 s`。driver 只允许严格早于 12:07 启动，所以最后一个实际启动的父日志严格早于 12:57 返回，早于 13:00 三分钟。未在 cutoff 前启动的父日志保持 `NOT_STARTED`，留到后续批次；这本身不算提取失败，但整批 runner 不登记 PASS，退出码也不是 0。

固定时钟记录测于约 `2026-11-01 19:56:40+08:00`，24 小时有效期到约 `2026-11-02 19:56:40+08:00`。本批最晚 13:00 结束，整批均位于有效期内；实际启动时仍须由真实 `validate_plan` 复核，不得因本段计算而绕过门禁。

## 5. 等待、失败和 `FAILED_PRESERVED`

1. open `control-upload`，固定 runner 运行一次；返回或提权被拒后先 close，再读取证据；
2. 全部控制文件的 FINAL 路径、SHA、mode 400、nlink 1、stderr 空等条件通过并 `record-result PASS` 后，才可 open `batch-extract`；
3. batch-extract 一次只处理一个父日志，每个父日志启动前按不变门槛等待，最长 1,800 秒；
4. 四项硬门槛仍为 load1 `<=24.0`、MemAvailable `>=8 GiB`、I/O PSI some `<=10.0`、full `<=5.0`；真正放行仍要求最后两次采样 some `<=2.0`、full `<=1.0`；
5. 当前父日志已在本机账本转为 `RUNNING` 后，若远端门禁等满 1,800 秒仍不满足，worker 在读 DB 或写远端 attempt 目录前失败，driver 保存失败证据并把该父日志转为 `FAILED_PRESERVED`，随后停止整批；重跑必须另行批准；
6. 任一步失败、断线、超时、身份或 SHA 不符、状态不明，立即停止并保留证据；不重试、不清理、不自动重连、不放宽门槛；
7. 不访问 B、mini、`data/h5`、`runtime`、GPU，亦不读取 T7 的 `terminal.json`、`ps` 或其目录。

未来批准必须绑定一个当时尚未释放的 occupancy window，并记录另一主线的当时事实。两个动作分别写 approval JSON 和执行方式记录；只对各自固定 runner 命令申请 `sandbox_permissions=require_escalated`。runner 返回后先 close 再读证据。

## 6. 固定命令（现在不得运行）

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b04' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b04' 'batch-extract'
```

Claude PASS、真实条目另行全锁初始化、用户对 calib04 并入作出明确同意并正式批准前，以上命令不得运行。本请求不授权服务器连接、数据读取、GPU、训练、K、A4 或其他父日志。
