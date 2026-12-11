# 全量 rchar-v4 工具重新上传执行请求 v1

状态：`LOCAL_PREPARED / NOT_APPROVED / DO_NOT_EXECUTE / PENDING_CLAUDE_DIFF_CHECK`。
本文件只准备未来的单次上传动作；不授权服务器连接、写入、真实数据、GPU、提取或训练。

## 1. 重新申请的原因与历史边界

上一批 `rcharv4tools / control-upload` 已按批准启动一次，但服务器预检读到
`load1=26.49`，超过固定门槛 `24.0`，因此在创建目录和传输文件之前停止。旧 policy
条目、失败回执、验收报告和全部证据原样保留；不重试旧批次、不清理旧证据、不放宽
任何门槛。

本请求建立独立的新批次 `rcharv4tools02`。它仍只允许在本线服务器目录中新建：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1
```

该目录及其 `.partial` 文件在启动前必须不存在；不覆盖、不删除、不清理、不自动重试。
脚本不打开 DB、地图、数组、`data/h5`、`runtime`，也不使用 GPU。

## 2. 与失败批次的差异

只有以下绑定改变：

- batch id：`rcharv4tools` → `rcharv4tools02`；
- `plan.json` 中的 batch id；
- manifest 中的 batch id、plan 绝对路径和 plan SHA；
- 本请求文件及其未来 policy 条目名称。

`control_upload.sh` 与旧文件逐字节相同，七个服务器文件、服务器目标目录、资源门槛、
传输方式和验收门槛均不变。旧批次文件与失败证据不得修改或删除。

## 3. 全部服务器文件（不变）

| 文件 | SHA-256 | 字节 |
|---|---|---:|
| `formal_rchar_formula_v4.py` | `ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6` | 1,948 |
| `formal_scaleout_remote_worker_v12.py` | `e385043cf21801c6e35f3db2cc7b64e9fe52d3ce82f937ba4dbc80a43e154132` | 4,623 |
| `formal_scaleout_remote_worker_v11.py` | `f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4` | 34,568 |
| `proc_io_supervisor_v10.py` | `8c4061c13b21385075d5c70f4a7b7aa7af7146513554ef4ab9419500133ad154` | 6,240 |
| `proc_io_supervisor_v9.py` | `16b4fb056aedcc2d3e8b1d9a34d8d97f048a84bf70aa53a617fbed57569f8ffe` | 30,032 |
| `formal_parent_receipt_v4.py` | `4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863` | 5,797 |
| `formal_parent_receipt_v3.py` | `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab` | 26,295 |

服务器新目录的最终普通文件集合必须恰好等于上表。

## 4. 固定本地绑定

| 文件 | SHA-256 |
|---|---|
| `SCALEOUT_BATCHES_20261031/rcharv4tools02/control_upload.sh` | `599228b0b437d9aeed4717190d62b8b029563761f184d89e1b23c70b8fbcdc2b` |
| `SCALEOUT_BATCHES_20261031/rcharv4tools02/control_upload_manifest.json` | `0bc6de1ce8adbdd83fcad427982dc5a35dcebc250b2773ea07774f6d0e1c7f68` |
| `SCALEOUT_BATCHES_20261031/rcharv4tools02/plan.json` | `3b93109321c888d51db74a8fe67fd981e19348112f019d364d657129b951176b` |
| `aris-handoff/tools/scaleout_batch_runner_v2.py` | `e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f` |
| `aris-handoff/tools/update_execution_policy_gate_v8.py` | `febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6` |
| `aris-handoff/tools/formal_scaleout_driver_v12.py` | `a3d924ad7c95a082730169ec3eada07edfc30ce7aef1fb256bafa194edd57812` |
| `aris-handoff/tools/formal_extraction_ledger_v2.py` | `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5` |

`plan.json` 是 upload-only 控制绑定，`batch_extract_authorized=false`。policy 中结构性
`approved_role=D0` 只用于复用 gate v8，不授权 D0 提取；`batch-extract` 保持未批准。

## 5. 固定预检、传输和验收门槛

同一 SSH、`shell=False`、脚本原始字节经 stdin。服务器端先检查：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`；
- I/O PSI `some avg60 <= 10.0`；
- I/O PSI `full avg60 <= 5.0`。

任一不满足即停止，且不创建上传目录。通过后，每个文件先写 `.partial`，核对 SHA、
普通文件、单硬链接，再设 mode 400 并原子改名。

工程 PASS 必须逐项满足：runner exit 0、stream complete、stderr 为空、七条完整
`FINAL <绝对路径> <SHA> mode=400 nlink=1`、目标目录和文件集合恰好等于第 3 节、
policy 已重新全锁。runner 的 pending 状态不能替代人工验收。

预检超限、网络/提权失败、SSH 断线、partial、SHA/mode/nlink/文件集合不符时：保留
证据、立即停止、不重试、不清理、不放宽。

## 6. 未来批准所需占用条件

用户另行批准时必须重新逐字确认：

- 另一主线当前没有服务器动作；
- 下一次 preflight/launch 至少在 20 分钟以后；
- 本批占用由用户担保，从启动前持续到动作结束并作出释放判断；时间到不自动释放；
- VPN 已连接，本机在动作和验收期间保持唤醒；
- 失败、断线或状态不明时停止并继续占用，是否释放由用户决定。

批准必须绑定本请求最终 SHA、当时的 policy SHA、runner/gate/plan/manifest/script SHA，
并逐字写入 approval JSON。

## 7. 未来唯一执行命令

只有在 Claude 完成本轮差异核对、真实 policy 中 `scaleout_batch_rcharv4tools02` 条目保持
完全上锁、且用户另行批准后，才可仅对下面这条命令请求
`sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'rcharv4tools02' 'control-upload'
```

gate open/close 不提权。runner 返回后，不论退出码，先 close，再读证据，并另写执行方式
记录。本请求不包含 GPU 查询、时钟重测、首个 D0 回执、提取、训练或其他服务器动作。
