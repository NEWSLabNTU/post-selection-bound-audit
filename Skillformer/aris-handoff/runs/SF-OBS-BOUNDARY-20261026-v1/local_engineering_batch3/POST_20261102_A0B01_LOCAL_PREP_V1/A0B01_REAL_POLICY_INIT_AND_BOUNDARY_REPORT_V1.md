# a0b01 真实 policy 全锁初始化与 SSH 创建边界报告 v1

日期：2026-11-02（Asia/Shanghai）  
范围：只做本地 policy 初始化与 policy 副本边界测试；不连接服务器、不读取 DB/地图/mini/数组/另一主线文件、不使用 GPU。

## 1. Claude 回复核验与归档

- 首个 D0 元数据修复重审：Claude Opus 5.5 / Anthropic / cross-family / 会话不是 fresh；PASS，0 blocking。源与 trace response SHA-256 均为 `497ebc9eac25d0d2dfb9666362d7578e143414d281b6f8f8c6772c96a8c4fbc4`，归档为 trace 177。
- a0b01 有限复审：Claude Opus 5.5 / Anthropic / cross-family / 会话不是 fresh；PASS，0 blocking。源与 trace response SHA-256 均为 `9ba15685eb5566bf3c150811fb1b5e7c6515bbb6162e161bc8ea406ae49e4035`，归档为 trace 178。
- 两个 PASS 都是各自限定范围的工程复审，不是服务器授权、科学结论或训练解锁。

## 2. 唯一获批的真实 policy 写入

写入前只读门禁：

- `execution_policy.json` SHA-256 为用户固定的 `3344ab2eb10b7a72ffbc3c97688ae04d42848bf84496e0ba49bfbf7c9be07adb`；
- `scaleout_batch_a0b01` 不存在；
- init pending 不存在；
- gate v9、runner v4、driver v13、plan、请求和上传 manifest 的 SHA 均与用户绑定一致。

gate v9 `init` 仅执行一次，新增 `scaleout_batch_a0b01`。结果：

- policy 写入后 SHA-256：`8eae7bd1d62b15532d264d274bf8f805c137d87c4a66b5a4305354b4469d6ee7`；
- init JSON SHA-256：`331e2dc9e80222854398c1b8625e1ed35884ff8cf6c6d9e49dac80aa2ee50aee`；
- init audit SHA-256：`6183b7d2eacbdccf88f9256d5c34de658a2712776e374a98865174f673a790c2`；
- 审计确认其他 68 个 policy 条目逐项相等且顺序不变；
- 18 个授权开关全部为 false，`execution_forbidden=true`，`active_action=null`；
- `control-upload` 与 `batch-extract` 都是 `NOT_STARTED`、`attempts_started=0`，各自绑定请求 SHA `deebf1fda830c5dd9c002e5960edfe9f3b9c5d30a5702bdb0f3357df0cf66737`；
- plan、runner v4、driver v13、gate v9、角色 A 和上传 manifest 绑定全部与 init 一致；
- audit 的 `server_connection_performed=false`，pending 文件不存在；
- `first_d0_metadata_receipt_v2_20261102` 没有初始化。

## 3. 真实条目副本的两个 SSH 创建边界

测试：`test_a0b01_real_initialized_entry_boundaries_v1.py`，SHA-256 `c1687d08a57f6964c03e3c3b4e9c7cbbcb4ddc1b3d1fab95d0d8f00a32784a2d`。  
解释器：Windows CPython 3.9，参数 `-I -B`。  
结果：exit 0，stderr 为空，结果 SHA-256 `6e613ee052ae61c060070b77ffa8bc488018a6a5f90378d33db094c642c43f7d`。

核对结论：

- 使用真实 gate v9、runner v4、driver v13、真实 plan 和真实时钟记录；
- 真实 policy 仅复制，测试 gate 的 open/close/record-result 全部发生在副本；
- control-upload 到达 `C:\Windows\System32\OpenSSH\ssh.exe` 的 `subprocess.Popen` 创建边界；
- batch-extract 经真实 `run_batch` 到达首个 worker 的同一 SSH `Popen` 创建边界；
- 两处均只替换最终 `Popen`，`shell=False`，没有创建 SSH 进程或建立服务器连接；
- 真实、control 测试、worker 测试的 batch 目录长度均为 123 字符；首个真实与测试 `worker_argv.json` 路径均为 227 字符；
- 真实 driver 验证固定 plan 和时钟，计算 cutoff 为 `2026-11-02 17:55:00+08:00`；
- 22/22 worker request 的路径/SHA 链与 `CUDA_VISIBLE_DEVICES=` 单一空值通过；
- 测试前后真实 policy、真实 plan、权威 A ledger revision 2 的 SHA 均不变；测试只在副本中改 role-ledger pin，以免触碰权威 A 账本；
- 测试完成后所有 policy 副本均重新全锁。

## 4. 用户附加时间门禁

用户决定已单独写入 `A0B01_TIME_CONDITION_USER_DECISION_20261102.md`：本批 `batch-extract` 必须不晚于 `2026-11-02 15:30:00+08:00` 启动；错过则当前 bundle 不运行并为下一窗口重新准备。该限制早于 driver 的 17:55 cutoff，原因是 extractor 在运行中继续检查 18:00 的 `policy_expires_at`。从下一批起，`policy_expires_at` 不得早于 `cutoff + 3000 seconds`。

## 5. 当前状态

- `scaleout_batch_a0b01` 已初始化但完全上锁；
- control-upload、batch-extract、服务器连接、时钟重测、首个 D0 元数据、K、A4 和训练均未获授权；
- 本轮没有服务器连接、网络操作、真实数据读取、mini/数组读取、另一主线文件读取或 GPU 操作。

