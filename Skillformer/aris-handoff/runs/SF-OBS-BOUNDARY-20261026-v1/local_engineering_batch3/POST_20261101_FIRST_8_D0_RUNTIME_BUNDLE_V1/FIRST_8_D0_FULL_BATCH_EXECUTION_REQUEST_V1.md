# 首批 8 个 D0 全量提取执行请求 v1

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_REVIEW / DO_NOT_EXECUTE`。

本文件只固定未来的 `control-upload → 验收 → batch-extract` 顺序。本轮没有连接服务器，
没有读取 DB、地图、数组、GPU 或 T7 状态，也没有初始化真实 policy 条目。

## 1. 固定批次与控制字节

- batch / role：`full_d0_batch01_runtime_v1` / `D0`。
- plan SHA-256：
  `eab6f7a4b77993f49b7ef46cec7e4d688d3d000ea3979dda3b19efe2c67e7e57`。
- 最新 D0 ledger revision 8 SHA-256：
  `b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`；
  8 个计划父日志均为 `NOT_STARTED`。历史首个 D0 和 calib04 均不在本批。
- 时钟记录 SHA-256：
  `88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
  offset `-241 s`、RTT `0.7190000000118744 s`，证据复审 166 PASS。
- control-upload script / manifest SHA-256：
  `10a5f7d6c6ddf99d3181f63e5cd7c536385742f731c33cf6b0e46ba40a5c224f` /
  `339249c9ad0ee55314b5f17190ed7ec7ebd7cbd0151ffc7c9a0d8ce1e1eea4f9`；
  manifest 固定 24 个新控制文件。
- gate v9 / runner v2 / driver v12 / ledger v2 SHA-256：
  `79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` /
  `e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f` /
  `a3d924ad7c95a082730169ec3eada07edfc30ce7aef1fb256bafa194edd57812` /
  `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5`。
- 远端 rchar-v4 worker v12 / supervisor v10 / receipt v4 已上传且固定 SHA：
  `e385043cf21801c6e35f3db2cc7b64e9fe52d3ce82f937ba4dbc80a43e154132` /
  `8c4061c13b21385075d5c70f4a7b7aa7af7146513554ef4ab9419500133ad154` /
  `4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863`。

## 2. 固定父日志、规划读盘与耗时

以下只是工程规划值，不是安全保证；物理读中央估算沿用六点 median multiplier，耗时沿用
“每父日志 90 秒 gate/cooldown 规划开销 + active extraction”规则。硬门槛仍逐父日志 fail-closed。

| # | 父日志 | 城市 | 预计物理读 (B) | 预计墙钟 (s) |
|---:|---|---|---:|---:|
| 1 | `2021.05.14.16.27.17_veh-35` | Las Vegas | 1,396,406,274 | 137 |
| 2 | `2021.05.17.16.59.41_veh-30` | Las Vegas | 1,502,530,975 | 145 |
| 3 | `2021.08.18.18.46.28_veh-40` | Boston | 459,862,597 | 121 |
| 4 | `2021.08.18.19.08.11_veh-40` | Boston | 530,728,999 | 134 |
| 5 | `2021.08.23.14.02.02_veh-42` | Pittsburgh | 383,699,121 | 136 |
| 6 | `2021.09.13.21.07.09_veh-45` | Pittsburgh | 353,488,034 | 144 |
| 7 | `2021.09.24.06.28.45_veh-51` | Singapore | 597,275,566 | 162 |
| 8 | `2021.09.28.08.23.59_veh-50` | Singapore | 584,732,496 | 163 |

合计预计物理读 `5,808,724,062 B`；batch-extract 预计 `1,142 s`（约 19 分 02 秒）。
control-upload 的本机 SSH 上限为 `120 s`，所以不含本地验收衔接的组合规划上限为约
`1,262 s`。缓存和并发负载会显著改变物理读与耗时；这些估算不是置信区间。

## 3. 时钟、实际 cutoff 与极端上界

plan 固定：

- `mainline_time_clock_basis=local`；
- `true_next_mainline_action_utc=2026-11-02T08:55:00+08:00`；
- `true_start_deadline_utc=2026-11-02T12:56:00+08:00`；
- control policy expiry 也是 `2026-11-02T12:56:00+08:00`。

driver 的唯一公式是：

```text
cutoff = min(true_start_deadline,
             true_next_mainline_action - 2880 s) - 300 s
       = min(12:56, 08:07) - 5 min
       = 08:02:00+08:00
```

每个 worker SSH 的本机上界为 `1800 + 1080 + 120 = 3000 s`。driver 在每次 SSH 前要求
严格早于 cutoff，所以即使最后一个父日志在 `08:02` 前一瞬启动，其最晚返回也早于
`08:52`，仍早于 `08:55`。

为了同时证明 **8 个父日志都能在极端上界内完成**，未来批准还须采用更严格的组合启动规则：

1. 不早于 `2026-11-01T22:35:00+08:00` 启动，避免 `22:25–22:35` 禁入段；
2. 不晚于 `2026-11-02T01:55:00+08:00` 启动 control-upload；
3. control-upload SSH 最多 `120 s`；上传 close、验收、`record-result PASS` 和提取 open 的
   本地衔接最多 `300 s`，超时即停止，不打开提取；
4. 8 个父日志各计 `60 s` 冷却和 `3000 s` worker 上界。

因此极端组合上界为：

```text
120 + 300 + 8 * (60 + 3000) = 24,900 s = 6 h 55 min
01:55 + 6 h 55 min = 08:50
```

最后一项最晚约 `08:50` 返回，早于 `08:55` 五分钟，并不进入 `08:55–09:05` 禁入段。
若不能满足这一启动窗口或本地衔接上界，本批不得启动。

时钟记录测于 `2026-11-01T19:56:40.891768+08:00`；本批在上述窗口完成时小于 17 小时
建议线，也小于 24 小时硬线。driver 仍会在每个父日志启动前重新验证年龄和原始证据。

## 4. 占用含义与禁入时段

用户批准必须逐字给出一个尚未释放的 occupancy window，并保证在释放判断前不给另一主线新的
批准行；时间到不自动释放。若 T7 已在运行，可走 gate v9 的 reviewed coexistence true 路径：
T7 可继续并可能自行训练，但 T7 以外的新动作仍须另行确认。若没有另一主线动作，则走 false
路径；两条路径不得混用证据。

任何本批 SSH 不得覆盖：

- `2026-11-01 22:25–22:35+08:00`；
- `2026-11-02 08:55–09:05+08:00`。

不得读取 T7 的 `terminal.json`、`ps` 或其目录。批次结束后必须报告实际起止时间，由用户转告
另一主线。

## 5. 固定顺序与停止规则

一条用户批准可以覆盖两个动作，但 gate 永远一次只打开一个：

1. open `control-upload`，运行一次 runner，立即 close；
2. 完整验收上传证据并 `record-result PASS`；上传失败或未登记 PASS 就停止；
3. open `batch-extract`，运行一次 runner，立即 close；
4. 完整验收、首批跨模型证据抽查和释放判断后停止。

任一预检超限、SHA/身份不符、SSH 断线、超时、父日志失败、账本无法闭合、状态不明或禁入窗口
冲突：立即停止，保留证据并继续占用；不重试、不清理、不自动重连、不放宽门槛。一次只运行
一个父日志，`MAX_PARALLEL_RUNS=1`。control-upload 只写本线的新 request 目录；提取只读取本批
D0、固定地图和本线控制文件，不得访问 B、mini、`data/h5`、`runtime`、GPU 或训练。

## 6. 两条确切 runner 命令

gate 的 init/open/close/record-result 均为本地动作、不提权。只有获得用户逐字批准和 Claude PASS
后，才可分别对以下两条 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'full_d0_batch01_runtime_v1' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'full_d0_batch01_runtime_v1' 'batch-extract'
```

每条 runner 返回或提权被拒后，都必须先 close，再读取证据。Claude PASS 前不得初始化真实 policy
条目；本请求本身不授权服务器、数据、GPU、训练、K、A4、calib04 或其他父日志。
