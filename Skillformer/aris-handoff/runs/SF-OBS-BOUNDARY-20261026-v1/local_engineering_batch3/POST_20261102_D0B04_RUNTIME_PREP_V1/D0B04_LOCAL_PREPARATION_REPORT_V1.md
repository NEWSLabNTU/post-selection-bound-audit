# d0b04 第二批 12 个 D0 本地准备报告 v1

状态：`LOCAL_PREPARED / TEST_PASS / UNAPPROVED / PENDING_CLAUDE_REVIEW / DO_NOT_EXECUTE`。

本轮仅做本地 bundle 生成、固定绑定核对和 SSH 创建边界测试；没有连接服务器，没有修改真实 `execution_policy.json`，没有读取真实数据、mini、数值数组、GPU 或 T7 的 `terminal.json`、`ps`、目录。

## 1. 固定产物

- batch id / future entry：`d0b04` / `scaleout_batch_d0b04`；
- spec SHA-256：`ab78e107f88581372dd25569e212e41999159e2589f14ea14833f8bb5403408c`；
- plan SHA-256：`65fc3471858b77a89adf15f2666a72c8b29e2569b193d7f422d150107b65edd7`；
- control script SHA-256：`1ea0d353147e67b17a8b8437c8b1b28b82be2daf622d15f9815ec7c279b417b4`；
- control manifest SHA-256：`5f8f331cf80d1a13678c015d66cbb6f88763a35a17d830164ce6f378bd60337e`；
- upload list SHA-256：`44966f4855dbfe0d317de6caa585e12cf6921a40313d0d8638784c5daedce739`；
- 执行请求 SHA-256：`0f10594b790a3f2ead483ca61b3257b4734a3c7e10ec9b005a8a318aed5d49b0`；
- 全锁 init 草案 SHA-256：`ed3074b66c4307377f548644ad97ebbded53e8abb22d91182422012477f5b474`；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- 时钟记录 SHA-256：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- D0 ledger revision 24 SHA-256：`0b90bf0d75e43b1a597aaa6cb5e396280b9d214928f71e06da8a19b86420aed2`；
- gate v9 / runner v3 / driver v13 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` / `b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`。

init 只是待审草案。真实 policy SHA 在本轮前后均为 `9dca3111a979817097769f6819693c8ff5a59e0680383a8d0ed1441a161ed231`；不存在 `scaleout_batch_d0b04` 条目，没有打开任何开关。旧 `scaleout_batch_calib04` 条目仍为 `ALL_OPERATIONAL_SWITCHES_LOCKED`、`execution_forbidden=true`、18 个授权开关全 false、两个动作 attempts 0。

## 2. 父日志选择和规划量

revision 24 中本批 12 个父日志均为 `D0/NOT_STARTED`；Las Vegas、Boston、Pittsburgh、Singapore 各 3 个。Pittsburgh 包含 calib04 `2021.09.13.13.20.43_veh-45`，历史首个 D0 `2021.05.14.00.01.18_veh-30` 被明确排除。

| # | 父日志 | 城市 | 预计物理读 (B) | 预计总耗时 (s) |
|---:|---|---|---:|---:|
| 1 | `2021.05.18.19.20.18_veh-30` | Las Vegas | 2,402,422,680 | 190 |
| 2 | `2021.05.20.16.57.20_veh-24` | Las Vegas | 3,128,038,450 | 216 |
| 3 | `2021.05.26.14.20.58_veh-35` | Las Vegas | 2,808,531,641 | 227 |
| 4 | `2021.09.28.13.45.15_veh-28` | Boston | 615,920,820 | 131 |
| 5 | `2021.09.24.19.05.37_veh-48` | Boston | 619,640,987 | 131 |
| 6 | `2021.09.02.15.02.56_veh-40` | Boston | 534,610,188 | 133 |
| 7 | `2021.10.01.18.24.31_veh-44` | Pittsburgh | 470,756,578 | 153 |
| 8 | `2021.09.15.12.49.18_veh-45` | Pittsburgh | 462,849,835 | 157 |
| 9 | `2021.09.13.13.20.43_veh-45` | Pittsburgh；calib04 | 719,896,707 | 232 |
| 10 | `2021.08.25.08.40.28_veh-51` | Singapore | 638,286,241 | 155 |
| 11 | `2021.08.30.07.59.13_veh-51` | Singapore | 634,554,969 | 157 |
| 12 | `2021.09.28.07.50.17_veh-50` | Singapore | 602,617,059 | 159 |

总物理读规划值 `13,638,126,155 B`；无额外等待时，总耗时规划值 `2,041 s`（活动 `961 s`、冷却 `720 s`、最小门禁间隔 `360 s`），约 34 分 01 秒。估算依据与局限在执行请求第 2 节固定；它们不是安全保证。

`control_upload.sh` 实际为 `244,766 B`，小于 runner 固定上限 `262,144 B`，余量 `17,378 B`，所以没有缩减父日志。manifest 固定 36 个控制文件。

## 3. 时间验证

plan 固定 `mainline_time_clock_basis=local`，下一主线时刻和 start deadline 都是 `2026-11-02 13:00:00+08:00`。真实 `driver v13 → validate_plan` 使用固定时钟记录得到：

```text
cutoff = min(13:00, 13:00 - 2880 s) - 300 s
       = 12:07:00+08:00
```

单父日志本机 SSH 上限为 `1800 + 1080 + 120 = 3000 s`。因此最后一个实际启动的父日志若严格早于 `12:07` 启动，也严格早于 `12:57` 返回，早于 `13:00` 三分钟。时钟记录的 24 小时有效期约到 `2026-11-02 19:56:40+08:00`，晚于整个计划窗口。

## 4. 等长路径 SSH 边界测试

正式测试脚本 SHA-256：`6f4c80877f7dadf1239a6ca549255ba95988828e7c55da6d7f99c774c010d99e`。使用 Windows Python 3.9、`-I -B` 运行，exit `0`；结果 SHA-256：`bcc7a9056f19e2824306ae0530a71ceefc4ee2af62449d1f201237b120454833`。

测试没有缩短 batch 目录：真实 `.../SCALEOUT_BATCHES_20261031/d0b04` 为 `123` 字符，替代测试 batch 目录也是 `123` 字符。真实 gate v9、runner v3、driver v13 和 `run_batch` 走到第一个 worker SSH 的 `Popen`；仅该 `Popen` 被替换，捕获到 `ssh.exe`、`shell=False`，没有创建 SSH 进程。

12 个父日志的未来证据路径长度均为：`worker_argv.json=227`、`worker.stdout.bin=228`、`handshake_timing.json=232`、`parent_receipt.json=230`；完整逐条路径保存在结果 JSON。全体最大 `232 < 240`。

测试逐父日志核对了：

- plan 中的 `worker_request(path,SHA)` 与本地固定请求一致；
- `worker_argv` 继续绑定同一 path/SHA；
- `extraction_argv` 中 `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空，12/12 通过；
- 固定真实时钟记录通过 `validate_plan`，cutoff 为 `12:07+08:00`；
- 真实 policy、真实 plan 和权威 D0 ledger 前后字节 SHA 均未改变；
- `server_connection_performed=false`。

## 5. 待 Claude 核对与明确用户决定

Claude PASS 前不得初始化真实条目。未来初始化也必须只创建完全上锁的 `scaleout_batch_d0b04`，不得打开 gate。

未来用户执行批准还必须明确同意：calib04 `2021.09.13.13.20.43_veh-45` 随 d0b04 解锁并入全量；旧 `scaleout_batch_calib04` 继续保持上锁且不用。没有该明确文字，本批不得启动。

执行时仍固定 `control-upload → 完整验收与 record-result PASS → batch-extract`。任何父日志可能因 1,800 秒等待或 12:07 cutoff 未启动；不保证 12 个或 8 个以上完成。失败、`FAILED_PRESERVED`、未启动和停止规则均在执行请求第 5 节固定，门槛未改变。
