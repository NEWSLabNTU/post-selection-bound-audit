# d0b03 control-upload 执行方式记录

- 动作：`control-upload`，attempt 1；仅运行一次。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b03' 'control-upload'`。
- 仅该 runner 命令请求了 `sandbox_permissions=require_escalated`；理由为“仅用于用户已批准的 d0b03 control-upload 一次。”
- 宿主权限请求已发出并获准；未使用命令前缀持久授权。
- 本机记录的 runner 调用前时刻：`2026-11-01T23:36:53.7780389+08:00`。
- 远端 SSH 起止（runner outcome）：`2026-11-01T23:37:00.730799+08:00` 至 `2026-11-01T23:37:02.097352+08:00`，耗时 `1.359 s`。
- runner 返回码：`0`。返回后先执行 close，上锁完成时刻：`2026-11-01T23:37:07.6740042+08:00`；其后才读取证据。
- 未重试、未清理、未自动重连。

