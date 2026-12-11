# d0b06 batch-extract 执行方式记录 v1

- 动作：`scaleout_batch_d0b06 / batch-extract / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b06' 'batch-extract'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；本地 gate 的 init/open/close 和验收均未提权。runner 只启动一次，returncode `0`；是否显示了独立宿主确认界面：无法确定。
- approval/open/close SHA：`cf2450d63c949f0f0f444129a099ea16a402d9a6ac3782d5b99f0cdcc3d5acdd` / `5617d1da1e714f4019bf070c2659d174df860f611d66c15711ea036cf64ec3c1` / `0faa969ec03923bd2a4620b2187452b323eb86301c48df144a54430b9eb10f07`。
- gate 于 `2026-11-02T20:26:13.866060+08:00` 打开；首个父日志 SSH 于 `20:27:22.926450+08:00` 启动。末个父日志 SSH 于 `22:27:41.051122+08:00` 返回；runner 正常结束，summary 为 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`、40/40 accepted、`reason=null`、`unclosed_running_parent=null`。
- runner 返回后先执行 gate close；close 记录时间为 `2026-11-02T22:27:48.205977+08:00`。随后才读取证据。close 后 policy SHA 为 `0ce0409f2cb9c126f7db18cf9a9e51a5900a33cd5008c87f4da792f80a88197e`，全部授权开关为 false，`execution_forbidden=true`。
- 没有重试、清理、自动重连、并行提取或门槛放宽；没有额外服务器探测。40 个父日志各自使用一条短 SSH，服务器上没有常驻批次 driver。
- 固定时钟记录 SHA `58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4` 给出的 offset 为 `-242 s`。服务器时钟起止均由本地证据时间加固定 offset 得到，不是额外服务器读取。
- 全部 40 条 SSH 的本机/服务器时钟起止、158 个门禁样本和每条资源工程量固定在 `LOCAL_ACCEPTANCE_V1/D0B06_SSH_GATE_TIMING_REPORT_V1.json`（SHA `bb9fe5d77fec00ff2bd79b37f0b688c615433e6285aba76b3f6cc651eb307109`）。

