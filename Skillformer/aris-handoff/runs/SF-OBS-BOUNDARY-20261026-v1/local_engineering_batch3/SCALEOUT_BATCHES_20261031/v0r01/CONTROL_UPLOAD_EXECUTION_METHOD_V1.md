# v0r01 control-upload 执行方式记录

- 动作：`control-upload`
- 唯一执行的 runner argv：
  1. `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
  2. `-I`
  3. `-B`
  4. `D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py`
  5. `v0r01`
  6. `control-upload`
- 只对上述 runner 命令申请了一次宿主网络权限；未使用命令字符串拼接，也未增加其他服务器动作。
- runner 返回后先 close gate，再读取执行证据。
- 不重试、不清理、不自动重连、不放宽门槛。
- gate open 前的本地时间检查使用了混合 `DateTime`/`DateTimeOffset` 比较，PowerShell 产生一条非终止型类型比较警告；实际本地时间为 `2026-11-04T14:22:36.4263427+08:00`，明确早于 `2026-11-04T16:55:00+08:00`，且 gate open 随后成功。后续时间检查改用同类型 `DateTimeOffset`。

