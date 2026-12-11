# 首批 8 个 D0 `d0b03` 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_REVIEW / DO_NOT_EXECUTE`。

本请求仅固定未来的 `control-upload → 工程验收并 record-result PASS → batch-extract`。`scaleout_rchar_v4_v2` 工具已由 `rcharv4tools04` 上传并工程验收 PASS，本批不重传工具。旧 `full_d0_batch02_runtime_v3` 已失败并永久停用。本地准备未连接服务器，也未初始化真实 policy 条目。

## 1. 固定对象

- batch / entry / role：`d0b03` / `scaleout_batch_d0b03` / `D0`；
- plan SHA-256：`206385b43a96aa1771781e6161af0e2e65233e4f10835f6537223ea82e4bc97c`；
- control script / manifest SHA-256：`6252bf1a45dfd5eaa7cf7be31d2fee255c416f0e1b4272093add39709763804a` / `fbf5f8f31fb48ca5b84b48941c3dd29e1870610d9562f5a4d5d0b6734fe174ca`；
- gate v9 / runner v3 / driver v13 / ledger v2 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` / `b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5`；
- D0 ledger revision 8 SHA-256：`b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`；
- 时钟记录 SHA-256：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- worker v13 固定在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/formal_scaleout_remote_worker_v13.py`，SHA-256：`0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。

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

合计预计物理读 `5,808,724,062 B`。无额外 gate 等待时，规划为 `1,142 s` 提取 + `8×60 s` 冷却 + `8×30 s` 最小双样本间隔 = `1,862 s`（约 31 分 02 秒）。这是规划值，不是上界，也不保证 8 个全部完成。

## 3. 时间公式与最晚结束证明

plan 固定 `mainline_time_clock_basis=local`，`true_next_mainline_action_utc` 和 `true_start_deadline_utc` 均为 `2026-11-02T01:10:00+08:00`。真实 driver 公式为：

```text
cutoff = min(01:10, 01:10 - 2880 s) - 300 s
       = 00:17:00+08:00
```

单父日志 worker SSH 本机上限为 `1800 + 1080 + 120 = 3000 s`。driver 只允许严格早于 00:17 启动，所以最后一个实际启动的父日志严格早于 01:07 返回，早于 01:10 三分钟。未在 cutoff 前启动者保持其真实账本状态，不以计划推断。

如果在 `00:17` 前没有进入 batch-extract，或 plan/时钟在启动时已不能通过验证，本 bundle 不执行、不自行改时间。时钟记录在整批期间必须保持 24 小时有效。

## 4. 路径长度门槛

真实 batch 目录为 `.../SCALEOUT_BATCHES_20261031/d0b03`。逐父日志按 driver 的实际命名计算：`worker_argv.json=227`、`worker.stdout.bin=228`、`handshake_timing.json=232`、`parent_receipt.json=230` 字符；全体最大 `232 < 240`。正式边界测试必须使用与真实 batch 目录字符串长度相同的测试 batch 目录，不能用缩短路径。

## 5. 顺序、等待和停止规则

1. open `control-upload`，固定 runner 运行一次，返回后先 close，再验收；
2. 24 条 FINAL 的路径/SHA、mode 400、nlink 1、stderr 空等全部通过并 record-result PASS 后，才可 open `batch-extract`；
3. batch-extract 一次一个父日志，每个父日志启动前按不变门槛等待，最多 1,800 秒；
4. 任一步失败、断线、超时、身份/SHA 不符或状态不明，立即停止并保留证据，不重试、不清理、不自动重连、不放宽。

四项硬门槛仍为 load1 `<=24.0`、MemAvailable `>=8 GiB`、I/O PSI some `<=10.0`、full `<=5.0`；保守放行仍要求最后两样本 some `<=2.0`、full `<=1.0`。持续不满足或到 cutoff 时，按固定工具链失败关闭。不得访问 B、mini、`data/h5`、`runtime`、GPU 或 T7 的 `terminal.json`、`ps` 或目录。

未来批准必须绑定尚未释放的 occupancy window。用户担保在本批结束并完成释放判断前不给另一主线新的批准行；T7 若仍在运行，使用 gate v9 的 coexistence true 路径。两个动作分别写 approval JSON 和执行方式记录，只对各自固定 runner 命令申请 `sandbox_permissions=require_escalated`；runner 返回后先 close 再读证据。

## 6. 固定命令（现在不得运行）

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b03' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b03' 'batch-extract'
```

Claude PASS、真实条目另行全锁初始化及用户明确批准前，以上命令不得运行。本请求不授权服务器、数据、GPU、训练、K、A4、calib04 或其他父日志。
