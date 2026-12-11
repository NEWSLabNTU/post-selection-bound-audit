# d0b04 真实 policy 全锁初始化与批准信息报告 v1

状态：`REAL_ENTRY_INITIALIZED_ALL_LOCKED / LOCAL_BOUNDARY_TEST_PASS / NO_SERVER_ACTION / UNAPPROVED`。

## 1. Claude 核对归档

- verdict：`PASS`，blocking `0`；
- reviewer：Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family；
- 会话：**不是 fresh**，且该会话提出过本批构成与 calib04 并入；
- canonical response SHA-256：`d0150ef9760d72b9edbc7a2385e25bf46be41f3a15fa6ba679f69c4e7ecb9a8e`；
- trace：`.aris/traces/experiment-bridge/2026-10-27_run02/172-d0b04-claude-limited-review.response.md`，逐字节 SHA 与 canonical response 相同。

Claude 披露其重跑了 Windows 等长路径测试，并用 Windows/WSL 只读脚本核对本地控制文件、账本、冻结表、stat/map 报告和 worker request；未连接服务器或读取真实数据。

## 2. 真实 policy 初始化

固定 gate v9 以 `init` 模式只运行一次：

- policy SHA before：`9dca3111a979817097769f6819693c8ff5a59e0680383a8d0ed1441a161ed231`；
- init JSON SHA：`ed3074b66c4307377f548644ad97ebbded53e8abb22d91182422012477f5b474`；
- policy SHA after：`2769f964bff56ab5ae970107734d5ba285711b186e7708d7f5cdac936e61c8e6`；
- init audit SHA：`485a29645c0592f0faa9897f36b369ed73460d8b236c39558dbc17aabb4614ce`；
- 非目标条目：67 个，结构和值全部相等；
- `server_connection_performed=false`。

新条目 `scaleout_batch_d0b04` 为：

- `status=ALL_OPERATIONAL_SWITCHES_LOCKED`；
- `execution_forbidden=true`；
- `active_action=null`；
- 18 个授权开关全 false；
- `control-upload` 与 `batch-extract` 均为 attempts 0 / `NOT_STARTED`；
- 两个动作均绑定最终请求 SHA `0f10594b790a3f2ead483ca61b3257b4734a3c7e10ec9b005a8a318aed5d49b0`。

旧 `scaleout_batch_calib04` 条目保持原样：全部上锁、`execution_forbidden=true`、18 个授权开关全 false、两个动作 attempts 0；后续不用该条目。

## 3. 真实条目副本等长边界测试

测试脚本 SHA：`1a66830436c74b4baa6dd89499fdbd5bb429edc8b837241f90cce31f7ef96264`；Windows Python 3.9 `-I -B` exit 0。结果 SHA：`b3787957df2ba2e0499d833e081e30c5ed0b235d09decb116f4a77b6f0c7f9ce`。

测试从初始化后的真实 policy 字节制作副本，分别经过：

1. 真实 gate v9 → runner v3 → control-upload SSH `Popen` 创建点；
2. 真实 gate v9 → runner v3 → driver v13 `run_batch` → 首个 worker SSH `Popen` 创建点。

仅两个独立测试中的最终 SSH `Popen` 被替换；没有创建 SSH 进程。真实、control 测试和 worker 测试的 batch 目录长度均为 123 字符。固定真实时钟记录通过 `validate_plan`，cutoff 为 `2026-11-02 12:07:00+08:00`；12/12 `worker_argv → worker_request(path,SHA) → extraction_argv` 成立，`CUDA_VISIBLE_DEVICES=` 均恰好一次且值为空。

测试前后真实 policy 保持 SHA `2769f964…c8e6`，权威 D0 ledger 和固定 plan 未改变；`server_connection_performed=false`。

## 4. 不得修改的固定绑定

- 执行请求 SHA：`0f10594b790a3f2ead483ca61b3257b4734a3c7e10ec9b005a8a318aed5d49b0`；
- plan SHA：`65fc3471858b77a89adf15f2666a72c8b29e2569b193d7f422d150107b65edd7`；
- control script SHA：`1ea0d353147e67b17a8b8437c8b1b28b82be2daf622d15f9815ec7c279b417b4`；
- manifest SHA：`5f8f331cf80d1a13678c015d66cbb6f88763a35a17d830164ce6f378bd60337e`；
- runner v3 SHA：`b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c`；
- driver v13 SHA：`630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`；
- gate v9 SHA：`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae`；
- D0 ledger revision 24 SHA：`0b90bf0d75e43b1a597aaa6cb5e396280b9d214928f71e06da8a19b86420aed2`；
- clock SHA：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- Claude review response SHA：`d0150ef9760d72b9edbc7a2385e25bf46be41f3a15fa6ba679f69c4e7ecb9a8e`。

## 5. 未来批准必须明确的事实

未来批准须分别覆盖请求第 6 节的两个动作；先 `control-upload`，工程验收和 `record-result PASS` 后才可进入 `batch-extract`。两个动作分别写 approval JSON 和执行方式记录，只对各自 runner 命令申请宿主网络权限。

批准必须明确写出：

1. 同意 calib04 `2021.09.13.13.20.43_veh-45` 随 d0b04 解锁并入全量；旧 `scaleout_batch_calib04` 继续保持上锁且不用；
2. 当时另一主线是否有服务器动作；若无，control-upload 至少 20 分钟、batch-extract 至少 60 分钟静默窗口；若有 T7 共存，须满足 gate v9 的固定共存证据；
3. 一个尚未释放的 occupancy window，用户担保在验收和释放判断前不给另一主线新的批准行；
4. VPN、本机保持唤醒、批准有效期和启动时间条件；
5. 失败、断线、超时、状态不明均停止并继续占用，不重试、不清理、不自动重连、不放宽门槛。

固定 runner 命令为：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b04' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b04' 'batch-extract'
```

本报告不授权运行这两条命令，也不授权服务器、数据、GPU、K、A4 或训练。
