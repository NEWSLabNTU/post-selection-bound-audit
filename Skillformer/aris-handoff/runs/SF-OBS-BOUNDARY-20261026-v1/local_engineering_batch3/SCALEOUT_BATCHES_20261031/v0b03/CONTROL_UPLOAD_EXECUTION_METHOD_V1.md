# v0b03 control-upload 执行方式记录

- 动作：`control-upload`
- 唯一允许的 runner argv：
  1. `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
  2. `-I`
  3. `-B`
  4. `D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py`
  5. `v0b03`
  6. `control-upload`
- 只对上述 runner 命令申请一次宿主网络权限；不使用命令字符串拼接，不增加其他服务器动作。
- gate open 后 policy SHA-256：`ef536a0866cd578e382a0f791cad3ee9c5cf56305bd9e3be6c4e22610f3d2b97`。
- approval SHA-256：`439c267836938a972c9e10296edc446efa1131bdc94e8946988d71f3e586ab12`。
- runner 返回或权限被拒后，必须先 close gate，再读取执行证据。
- 不重试、不清理、不自动重连、不放宽门槛。
