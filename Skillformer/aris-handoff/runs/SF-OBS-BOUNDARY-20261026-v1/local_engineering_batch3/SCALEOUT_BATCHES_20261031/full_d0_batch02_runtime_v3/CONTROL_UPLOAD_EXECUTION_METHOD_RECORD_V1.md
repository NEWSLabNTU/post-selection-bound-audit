# full_d0_batch02_runtime_v3 control-upload 执行方式记录

记录日期：`2026-11-01`（Asia/Shanghai）。

- 只对固定命令申请 `sandbox_permissions=require_escalated`：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py full_d0_batch02_runtime_v3 control-upload`。
- 请求已发出且命令实际启动并返回，宿主执行权限结果记为 `GRANTED`；是否显示独立确认界面：`无法确定`。未申请 prefix rule。
- runner 外层退出码 `0`；真实 runner 以 `shell=false` 启动唯一 SSH，起止 `2026-11-01T23:04:16.179831+08:00` 至 `2026-11-01T23:04:17.376790+08:00`。
- runner 返回后先 close，再读取证据；close 后 policy SHA `75cecfbe291ebbf059c8446fd1881a9dc6ff89ab679e6aa522e9fcb02cd4f6b2`，全部授权开关为 false，`execution_forbidden=true`。
- 无重试、清理或自动重连；未记录私钥路径；占用 `first8-v3-t7-coexist-hold` 未释放。

