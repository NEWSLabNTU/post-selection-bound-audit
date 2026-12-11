# 首批 8 个 D0 全量提取执行请求 v2（今晚监看版）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_REVIEW / DO_NOT_EXECUTE`。

本文件取代 v1 作为候选请求，但不覆盖或删除 v1 bundle、控制文件和测试证据。它只固定未来的
`control-upload → 验收 → batch-extract` 顺序；本轮没有连接服务器，也没有初始化真实 policy。

## 1. 固定批次与控制字节

- batch / role：`full_d0_batch01_runtime_v2` / `D0`。
- plan SHA-256：
  `5862bade2e092c1444c7998bf1736d1de4ef25feb14d5f40eb5652ca53ab99dd`。
- 最新 D0 ledger revision 8 SHA-256：
  `b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`；
  本批 8 个父日志均为 `NOT_STARTED`。历史首个 D0 和 calib04 不在本批。
- 时钟记录 SHA-256：
  `88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
  offset `-241 s`、RTT `0.7190000000118744 s`，证据复审 166 PASS。
- control-upload script / manifest SHA-256：
  `218ea8c9beebb991b3bc00efa737736df9bec8ae8b0a563b517334bcfbcb75c4` /
  `4a4d1353558c7aad9a2ae08f84fabab253bf8bc643ce27cb1a3ca0fd7fe284a6`；
  manifest 固定 24 个本批新控制文件。
- gate v9 / runner v2 / driver v12 / ledger v2 SHA-256：
  `79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` /
  `e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f` /
  `a3d924ad7c95a082730169ec3eada07edfc30ce7aef1fb256bafa194edd57812` /
  `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5`。
- 已上传的 rchar-v4 worker v12 / supervisor v10 / receipt v4 SHA-256：
  `e385043cf21801c6e35f3db2cc7b64e9fe52d3ce82f937ba4dbc80a43e154132` /
  `8c4061c13b21385075d5c70f4a7b7aa7af7146513554ef4ab9419500133ad154` /
  `4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863`。

## 2. 固定父日志、规划读盘与今晚耗时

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

合计预计物理读 `5,808,724,062 B`。按用户本次固定的今晚规划口径，总耗时为：

```text
1,142 s 原提取规划 + 8 × 60 s 冷却 + 8 × 30 s 最小双样本间隔
= 1,862 s ≈ 31 min 02 s
```

因此不能再把本批称为约 19 分钟。`31 分钟`仍只是规划，不是上界：缓存、T7 共存、其他用户
负载、远端 gate 等待和单父日志实际耗时都会改变结果。物理读、rchar、内存、输出和 I/O 门槛
均保持原值，逐父日志 fail-closed。

## 3. 新时间设置、cutoff 与最晚结束证明

plan 固定：

- `mainline_time_clock_basis=local`；
- `true_next_mainline_action_utc=2026-11-01T22:25:00+08:00`；
- `true_start_deadline_utc=2026-11-01T22:25:00+08:00`；
- control policy expiry 为 `2026-11-01T22:25:00+08:00`。

driver 的实际启动截止线为：

```text
cutoff = min(true_start_deadline,
             true_next_mainline_action - 2880 s) - 300 s
       = min(22:25, 21:37) - 5 min
       = 21:32:00+08:00
```

worker SSH 的本机上限为 `1800 + 1080 + 120 = 3000 s`。driver 在每次 worker SSH 前要求
严格早于 `21:32`；所以**最后一个实际启动的父日志**即使在 cutoff 前一瞬启动，也必须在
`22:22` 前返回，早于 `22:25` 三分钟。若第 8 个计划父日志未能在 cutoff 前启动，它没有结束
时刻，而是保持 `NOT_STARTED`；不得把“最后一个实际启动者”的证明冒充“保证 8 个都完成”。

批准不得早于 `21:05` 才启动。若到 `21:20` 仍未收到有效批准，这个 v2 bundle 立即失效，
不得启动，也不得自行改时间；须停下报告。时钟记录在这一窗口内远小于 24 小时硬线。

## 4. 禁入时段与占用含义

本批任何 SSH 不得覆盖：

- `2026-11-01 20:55–21:05+08:00`；
- `2026-11-01 22:25–22:35+08:00`。

第一段结束前不得启动；第二段开始前所有已经启动的 worker 均由 `21:32 + 3000 s < 22:25`
保证结束。批次实际起止时间必须写入报告，由用户转告另一主线。

未来批准必须逐字给出一个尚未释放的 occupancy window，并保证在释放判断前不给另一主线新的
批准行，时间到不自动释放。若 T7 已在运行，可走 gate v9 的 reviewed coexistence true 路径：
T7 可继续且可能自行训练，T7 外的新动作仍须确认；否则走 false 路径。不得读取 T7 的
`terminal.json`、`ps` 或目录。

## 5. 固定顺序、clean cutoff 与停止规则

一条用户批准可以覆盖两个动作，但 gate 一次只打开一个：

1. open `control-upload`，运行一次 runner，立即 close；
2. 完整验收并 `record-result PASS`；上传失败或未登记 PASS 就停止；
3. open `batch-extract`，运行一次 runner，立即 close；
4. 完整验收、首批跨模型证据抽查和释放判断后停止。

如果到 `21:32` 时还有父日志没有启动，driver 按 cutoff 正常停止：已经工程接受的父日志保留
`ENGINEERING_ACCEPTED`，未启动者保持 `NOT_STARTED`，下一批再跑。这是
`CLEAN_CUTOFF_PARTIAL`，不算父日志失败；但整批没有全部完成，所以 runner 退出码不是 0，也
不得登记 `batch-extract PASS`。gate 目前没有 PARTIAL 枚举，因此保持
`EVIDENCE_PENDING_INTERPRETATION`，由用户在证据核对后决定后续记录；不得擅自写成 FAILED 或
PASS。

任何预检超限、SHA/身份不符、SSH 断线、超时、已启动父日志失败、账本无法闭合、状态不明或
禁入窗口冲突都不是 clean cutoff：立即停止、保留证据并继续占用，不重试、不清理、不自动重连、
不放宽门槛。一次只运行一个父日志。不得访问 B、mini、`data/h5`、`runtime`、GPU 或训练。

## 6. 两条确切 runner 命令

Claude PASS、真实条目另行全锁初始化、21:05 后且 21:20 前收到用户逐字批准，才可分别对以下
两条命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'full_d0_batch01_runtime_v2' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'full_d0_batch01_runtime_v2' 'batch-extract'
```

gate init/open/close/record-result 都是本地动作、不提权。每条 runner 返回或提权被拒后先 close，
再读证据。本请求不授权服务器、数据、GPU、训练、K、A4、calib04 或其他父日志；Claude PASS
前不得初始化真实 policy 条目。
