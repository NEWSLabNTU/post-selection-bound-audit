# d0b03 batch-extract 执行方式记录

- 动作：`batch-extract`，attempt 1；仅运行一次。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b03' 'batch-extract'`。
- 仅该 runner 命令请求了 `sandbox_permissions=require_escalated`；理由为“仅用于用户已批准的 d0b03 batch-extract 一次。”
- 宿主权限请求已发出并获准；未使用命令前缀持久授权。
- 本机记录的 runner 调用前时刻：`2026-11-01T23:38:18.8730347+08:00`，早于 `00:17` 截止线。
- runner 返回：exit `0`，stdout 为 `{"accepted": 8, "reason": null, "status": "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED", "unclosed_running_parent": null}`。
- 返回后先执行 close，上锁完成时刻：`2026-11-01T23:57:05.2557302+08:00`；其后才读取证据。
- 未重试、未清理、未自动重连、未放宽门槛。
- `first8-v3-t7-coexist-hold` 未释放。

