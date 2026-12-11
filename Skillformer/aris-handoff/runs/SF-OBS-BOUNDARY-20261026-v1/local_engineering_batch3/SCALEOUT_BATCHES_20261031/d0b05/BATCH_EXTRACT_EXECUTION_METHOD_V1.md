# d0b05 batch-extract 执行方式记录 v1

- 动作：`scaleout_batch_d0b05 / batch-extract / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b05' 'batch-extract'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；本地 gate open/close 均未提权。提权获准，runner 只启动一次；是否显示了独立宿主确认界面：无法确定。
- approval 文件完成时间 `2026-11-02T15:55:40.0748035+08:00`；gate open 记录时间 `15:55:56.6730842+08:00`；首条 SSH `15:57:06.563160+08:00` 启动，早于用户固定的 `17:15` 限制。
- runner 返回 `accepted=28 / COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED / reason=null / unclosed_running_parent=null`，exit code `0`。末条 SSH 于 `17:45:32.613099+08:00` 返回。
- runner 返回后先执行 gate close；close 记录时间 `17:45:40.8301023+08:00`，随后才读取证据。close 后 policy SHA 为 `0af7d7d04fb3ae6786671f7bd2f6a1a69084713b886730d9fe15c24a7ce0d7bf`，授权开关为空且 `execution_forbidden=true`。
- approval/open/close SHA：`4e3944ad7c11734e5afffcca0197da7d9ee25a17a1a7f1cc99eea5681131de88` / `5514e20ca25b4172115c0993e2b7eab6cb85753d2f91bce713437d3c353d639d` / `a229067984372cabc71accd3621ec07b9775cc010c01b3ba20f7b0185a042b83`。
- 没有重试、清理、自动重连或门槛放宽；没有额外服务器探测。28 个父日志各自单独 SSH，服务器上没有常驻批次 driver。
- 用户在长时运行期间确认 VPN 未断开；现有 runner 从未返回 transport error。该确认只解释网络状态，不改变验收门槛。

