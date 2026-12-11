# v0b03 batch-extract 执行方式记录

- 动作：`batch-extract`
- 唯一允许的 runner argv：
  1. `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
  2. `-I`
  3. `-B`
  4. `D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py`
  5. `v0b03`
  6. `batch-extract`
- 只对上述 runner 命令申请一次宿主网络权限；不使用命令字符串拼接，不增加其他服务器动作。
- gate open 后 policy SHA-256：`0106288ebb90b0819c544532b15dd7955ff949e842e4aec0a856ec7b64cd5bdc`。
- approval SHA-256：`f93d13e9cf3fc66e820c10ef7ef4a5f01cd30834a0308977e24a53f317b43fbf`。
- runner 返回或权限被拒后，必须先 close gate，再读取执行证据。
- 不重试、不清理、不自动重连、不放宽门槛。
