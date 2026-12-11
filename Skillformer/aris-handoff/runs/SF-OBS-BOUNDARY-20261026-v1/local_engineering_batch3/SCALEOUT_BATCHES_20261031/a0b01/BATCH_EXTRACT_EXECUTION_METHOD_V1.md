# a0b01 batch-extract 执行方式记录 v1

- 动作：`scaleout_batch_a0b01 / batch-extract / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'a0b01' 'batch-extract'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；本地 policy 的 open、close 和后续只读工程验收均未提权。
- 提权请求已发出并获准，固定 runner 实际启动一次；是否向用户显示了独立宿主确认界面：无法确定。
- batch-extract gate open 记录时间为 `2026-11-02T13:06:09.386593+08:00`；首条父日志 SSH 于 `2026-11-02T13:07:19.674915+08:00` 启动，末条父日志 SSH 于 `2026-11-02T14:01:36.319851+08:00` 结束。
- runner 返回后先执行 gate close；close 记录时间为 `2026-11-02T14:01:48.912600+08:00`，随后才读取 attempt 证据。close 后 policy SHA 为 `788080df24f7487c4fbbd90b8709cbd339cea21f378d4a17d9bad8d6d8104528`，所有执行授权开关为 `false`，`execution_forbidden=true`。
- runner 只运行一次，返回码 `0`，结果为 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，接受 `22` 个父日志，`reason=null`，没有未关闭的 RUNNING 父日志；没有重试、清理或自动重连。
- 每个父日志恰好一条 SSH，单父日志串行；本记录不写入私钥路径。逐条 SSH 起止、等待时间和门禁读数固定在 `BATCH_EXTRACT_ACCEPTANCE_REPORT_V1.md` 与 `A0B01_ENGINEERING_SUMMARY_V1.json`。
- approval / open / close audit SHA：`85abe3982ceafe3959e9303aaaa3523931c4baf832834b5ed1ab15d315402d47` / `5bc682dd540e2f78cd00251af7d751f20b366c246a6b6f1d8e929576d69c367f` / `208f09bcc230280d9d7b9b56c4a752f61e5a50bb66519cdee608a32556974954`。
- 按用户要求，本记录不执行 `batch-extract record-result`，也不作占用释放决定；`a0b01-hold` 继续保持，等待用户决定。

