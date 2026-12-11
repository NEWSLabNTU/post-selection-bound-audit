# v0r01 batch-extract 执行方式记录

- 动作：`batch-extract`
- 唯一允许的 runner argv：
  1. `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
  2. `-I`
  3. `-B`
  4. `D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py`
  5. `v0r01`
  6. `batch-extract`
- 只对上述 runner 命令申请一次宿主网络权限；不使用命令字符串拼接，不增加其他服务器动作。
- runner 返回或权限被拒后，必须先 close gate，再读取执行证据。
- 不重试、不清理、不自动重连、不放宽门槛。

