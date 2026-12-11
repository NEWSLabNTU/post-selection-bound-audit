# d0b03 首批 8 个 D0 本地准备报告 v1

状态：`LOCAL_PREPARED / TEST_PASS / UNAPPROVED / PENDING_CLAUDE_REVIEW / DO_NOT_EXECUTE`。

本轮仅做本地生成、绑定核对和 SSH 创建边界测试；没有连接服务器，没有修改真实 `execution_policy.json`，没有读取真实数据、mini、数组、GPU 或 T7 的 `terminal.json`、`ps`、目录。`first8-v3-t7-coexist-hold` 按用户决定继续保持，未在本轮释放。旧 `full_d0_batch02_runtime_v3` 不再使用；服务器上的 `scaleout_rchar_v4_v2` 工具不重传。

## 1. 固定产物

- batch id：`d0b03`；
- spec SHA-256：`67871c8a20be8148e6f0516e1281991f31a9c63f29dfa124b1a548c0a08b16e0`；
- plan SHA-256：`206385b43a96aa1771781e6161af0e2e65233e4f10835f6537223ea82e4bc97c`；
- control script SHA-256：`6252bf1a45dfd5eaa7cf7be31d2fee255c416f0e1b4272093add39709763804a`；
- control manifest SHA-256：`fbf5f8f31fb48ca5b84b48941c3dd29e1870610d9562f5a4d5d0b6734fe174ca`；
- 执行请求 SHA-256：`72b0dba3ef10b13064b4b2834ef2f1126f3c2121c8337def91885f77090c091a`；
- 全锁 init 草案 SHA-256：`d5c4f91ea04e72b7dfcebee2fa3cd78b735b9b571ab75bd39373cb7832e90226`；
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- 时钟记录 SHA-256：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- D0 ledger revision 8 SHA-256：`b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`；
- gate v9 / runner v3 / driver v13 SHA-256：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` / `b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`。

init 只是待审草案；真实 policy 当前仍为 `ac7987bc6079f60154c6e4120a3ef7f005637671772ad55b101ecab015cd683d`，没有 `scaleout_batch_d0b03` 条目，也没有打开任何开关。

## 2. 时间验证

plan 固定 `mainline_time_clock_basis=local`，下一主线时刻和 start deadline 都是 `2026-11-02 01:10:00+08:00`。真实 `driver v13 → validate_plan` 使用固定时钟记录得到：

```text
cutoff = min(01:10, 01:10 - 2880 s) - 300 s
       = 00:17:00+08:00
```

单父日志本机 SSH 上限为 `1800 + 1080 + 120 = 3000 s`。因此最后一个实际启动的父日志若严格早于 `00:17` 启动，也严格早于 `01:07` 返回，早于 `01:10` 三分钟。未在 cutoff 前启动的父日志不属于这个结束证明，保持真实账本状态。

## 3. 等长路径边界测试

正式测试脚本 SHA-256：`66bcbb656c2cd3d3384a4fef43947c4d16fd81a69b895604df5b791c58d134a1`。使用 Windows Python 3.9、`-I -B` 运行，exit `0`；结果 SHA-256：`fd4a373abfe12aad83f5d648a8c32ecfe357472e7cc31fd03a58285b81b6062a`。

测试没有缩短 batch 目录：真实 `.../SCALEOUT_BATCHES_20261031/d0b03` 为 `123` 字符，替代它的测试 batch 目录也是 `123` 字符。真实 gate v9、runner v3、driver v13 和 `run_batch` 走到第一个 worker SSH 的 `Popen` 前；仅该 `Popen` 被替换，捕获到 `ssh.exe`、`shell=False`，没有建立 SSH。

逐父日志的真实未来证据路径长度如下；完整路径逐条保存在结果 JSON 中：

| # | 父日志 | worker_argv.json | worker.stdout.bin | handshake_timing.json | parent_receipt.json | 最大 |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `2021.05.14.16.27.17_veh-35` | 227 | 228 | 232 | 230 | 232 |
| 2 | `2021.05.17.16.59.41_veh-30` | 227 | 228 | 232 | 230 | 232 |
| 3 | `2021.08.18.18.46.28_veh-40` | 227 | 228 | 232 | 230 | 232 |
| 4 | `2021.08.18.19.08.11_veh-40` | 227 | 228 | 232 | 230 | 232 |
| 5 | `2021.08.23.14.02.02_veh-42` | 227 | 228 | 232 | 230 | 232 |
| 6 | `2021.09.13.21.07.09_veh-45` | 227 | 228 | 232 | 230 | 232 |
| 7 | `2021.09.24.06.28.45_veh-51` | 227 | 228 | 232 | 230 | 232 |
| 8 | `2021.09.28.08.23.59_veh-50` | 227 | 228 | 232 | 230 | 232 |

全体最大 `232 < 240`。测试还逐父日志核对了：本地 `worker_request.json` SHA 与 plan 绑定一致，`worker_argv` 中的 request path/SHA 一致，`extraction_argv` 中 `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空（8/8）。真实时钟记录通过 `validate_plan`；真实 policy、真实 plan 和权威 D0 ledger 测试前后字节 SHA 不变。

## 4. 规划量与当前门禁

8 个父日志及顺序与 runtime-v3 相同，生成时在 ledger revision 8 中均为 `NOT_STARTED`。预计物理读合计 `5,808,724,062 B`；无额外 gate 等待时为 `1,142 s` 提取 + `8×60 s` 冷却 + `8×30 s` 最小采样间隔 = `1,862 s`（约 31 分 02 秒）。这些是规划值，不保证 8 个全部完成。

执行顺序固定为 `control-upload → 完整验收并 record-result PASS → batch-extract`。load1、内存、I/O PSI、1800 秒等待、失败停止、一次一个父日志、无重试/清理/自动重连等门槛均未更改。Claude PASS、真实条目全锁初始化和用户明确批准之前，不得运行请求中的任何命令。
