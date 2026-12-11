# 全量 rchar-v4 工具上传执行请求 v2

状态：`PENDING_FINAL_CROSS_MODEL_REREVIEW / NOT_APPROVED / DO_NOT_EXECUTE`。本文件只准备
未来上传动作；不授权服务器连接、写入、真实数据、GPU、提取或训练。

## 1. 唯一动作和固定路径

动作名为 `rcharv4tools / control-upload`。只允许在本线服务器目录中新建：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1
```

该目录及其 `.partial` 文件在启动前必须都不存在；不覆盖、不删除、不清理、不重试。
脚本不打开 DB、地图、数组、`data/h5`、`runtime`，也不使用 GPU。上传仍必须由用户
单独批准；本请求的跨模型重审 PASS 也不构成批准。

## 2. 全部同目录运行依赖

下表是服务器新目录的**完整**文件集合。v12/v10/v4 包装层在启动时分别固定校验
前代实现和公式 SHA；缺文件或字节不符即拒绝启动。

| 文件 | SHA-256 | 字节 |
|---|---|---:|
| `formal_rchar_formula_v4.py` | `ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6` | 1,948 |
| `formal_scaleout_remote_worker_v12.py` | `e385043cf21801c6e35f3db2cc7b64e9fe52d3ce82f937ba4dbc80a43e154132` | 4,623 |
| `formal_scaleout_remote_worker_v11.py` | `f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4` | 34,568 |
| `proc_io_supervisor_v10.py` | `8c4061c13b21385075d5c70f4a7b7aa7af7146513554ef4ab9419500133ad154` | 6,240 |
| `proc_io_supervisor_v9.py` | `16b4fb056aedcc2d3e8b1d9a34d8d97f048a84bf70aa53a617fbed57569f8ffe` | 30,032 |
| `formal_parent_receipt_v4.py` | `4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863` | 5,797 |
| `formal_parent_receipt_v3.py` | `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab` | 26,295 |

本机 driver v12 和 runner v2 不在服务器运行，因此不上传；提取器 v5 已在另一固定
代码目录，由每个请求继续按原 SHA 绑定，不复制到上述同目录。

## 3. 控制文件

| 文件 | SHA-256 |
|---|---|
| `SCALEOUT_BATCHES_20261031/rcharv4tools/control_upload.sh` | `599228b0b437d9aeed4717190d62b8b029563761f184d89e1b23c70b8fbcdc2b` |
| `SCALEOUT_BATCHES_20261031/rcharv4tools/control_upload_manifest.json` | `f8bf004b5ef5bf391e9bef7b9457d71a68448303c7d1f33285c8c06ff1428f3c` |
| `SCALEOUT_BATCHES_20261031/rcharv4tools/plan.json` | `a0320113c4e863f590ea3ad0d4a140936e0cc00533c0a6fb85c8b43e09f9de41` |
| `aris-handoff/tools/scaleout_batch_runner_v2.py` | `e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f` |
| `aris-handoff/tools/update_execution_policy_gate_v8.py` | `febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6` |

本机 runner v2 固定加载的 driver v12 SHA 为
`a3d924ad7c95a082730169ec3eada07edfc30ce7aef1fb256bafa194edd57812`；driver v12 已把
加载后的 v11 模块 `__file__` 绑定到 v12 自身，因此真实 `run_batch` 的 policy SHA 门与
runner 的 v12 门一致。driver 和 runner 都只在本机运行，不属于七个服务器上传文件。

`plan.json` 是 upload-only 控制绑定，不是提取 plan；其中
`batch_extract_authorized=false`。未来 policy 的 `approved_role=D0` 只为复用 gate v8 的
结构门禁，不代表 D0 提取授权；`batch-extract` 永久保持未批准。跨模型重审 PASS 后，
才可用本请求最终 SHA 初始化一个完全上锁的 `scaleout_batch_rcharv4tools` 条目；初始化
本身不连接服务器、不打开任何开关。

## 4. 预检、传输和验收

同一 SSH、原始脚本字节经 stdin、`shell=False`。服务器端先检查：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`；
- I/O PSI `some avg60 <= 10.0`；
- I/O PSI `full avg60 <= 5.0`。

通过后才新建目录。每个文件先写 `.partial`，核对 SHA、普通文件、单硬链接，再设
mode 400 并原子改名。脚本 151,653 B，低于 runner 的 256 KiB stdin 上限；本机
`bash -n` 已通过。

工程 PASS 必须逐一核对：runner exit 0、stream complete、stderr 为空、七条完整
`FINAL <绝对路径> <SHA> mode=400 nlink=1`、目标目录和文件集合恰好等于第 2 节，且
policy 已重新全锁。runner 自己写的 pending 状态不能代替人工验收。

预检超限、SSH/提权失败、partial、SHA/mode/nlink/文件集合不符：保留证据，立即停止，
不重试、不清理、不放宽。

## 5. 未来确切命令

只有在 Claude 本轮重审 PASS、完全上锁 policy 条目已按本请求 SHA 初始化、用户另行
逐字批准且另一主线窗口事实重新确认后，才可对下面**唯一**命令请求
`sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'rcharv4tools' 'control-upload'
```

gate open/close 不提权。runner 一返回，不论退出码，必须先 close 再读证据，并另写
执行方式记录。上传 PASS 后也只说明七个工具已安装；不授权 full batch、calib04、A、
K、A4、loader、训练或科学结论。

