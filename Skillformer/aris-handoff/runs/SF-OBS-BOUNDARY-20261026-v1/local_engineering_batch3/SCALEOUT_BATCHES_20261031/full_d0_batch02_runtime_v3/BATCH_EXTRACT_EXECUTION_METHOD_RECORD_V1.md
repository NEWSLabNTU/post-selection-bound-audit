# full_d0_batch02_runtime_v3 batch-extract 执行方式记录

记录日期：`2026-11-01`（Asia/Shanghai）。

- 只对固定命令申请 `sandbox_permissions=require_escalated`：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py full_d0_batch02_runtime_v3 batch-extract`。
- 权限请求已发出且 runner 实际启动，宿主权限结果记为 `GRANTED`；是否显示独立确认界面：`无法确定`。未申请 prefix rule。
- runner 外层退出码 `1`。driver 在创建第一个本机父日志证据目录时触发 Windows `WinError 206`，未到达父日志 SSH 调用；因此本动作没有可报告的 SSH 起止时间。
- runner 返回后先 close，再系统读取落盘证据。close 后 policy SHA `5316764d61b47e2be6cd2bd41825863fe0409b0f8ba249d46ebd23ae9daed6e0`，全部授权开关为 false，`execution_forbidden=true`。
- 没有重试、清理、自动重连或门槛放宽；占用 `first8-v3-t7-coexist-hold` 继续保持。

