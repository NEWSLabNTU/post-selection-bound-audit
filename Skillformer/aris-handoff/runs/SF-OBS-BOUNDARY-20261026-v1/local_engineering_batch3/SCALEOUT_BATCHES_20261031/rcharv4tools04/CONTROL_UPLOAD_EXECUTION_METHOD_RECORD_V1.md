# rcharv4tools04 control-upload 执行方式记录

记录日期：`2026-11-01`（Asia/Shanghai）。

- 只对固定命令申请了 `sandbox_permissions=require_escalated`：
  `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py rcharv4tools04 control-upload`。
- 权限请求已发出且命令实际启动并返回，故宿主执行权限结果记为 `GRANTED`；是否显示了独立宿主确认界面：`无法确定`。
- gate open/close 均为本地操作，没有提权；未申请持久 prefix rule。
- runner 外层退出码 `0`；唯一 SSH 由真实 runner 以 `shell=false` 启动，起止为 `2026-11-01T23:02:30.443808+08:00` 至 `2026-11-01T23:02:31.938588+08:00`。
- runner 返回后先 close，之后才读取证据。close 后 policy SHA 为 `759203749b03de783e0ce9b3402e45a1ba5abf8b000c4d23123d98becb659f70`，全部授权开关为 false，`execution_forbidden=true`。
- 没有重试、清理或自动重连；没有记录私钥路径；占用 `first8-v3-t7-coexist-hold` 未释放。

