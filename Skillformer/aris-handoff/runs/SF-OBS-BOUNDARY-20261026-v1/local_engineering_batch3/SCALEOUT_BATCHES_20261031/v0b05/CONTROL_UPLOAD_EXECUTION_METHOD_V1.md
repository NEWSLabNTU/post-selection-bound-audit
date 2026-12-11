# v0b05 control-upload 执行方式记录

- 动作：`control-upload`
- 唯一 runner argv：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v5.py v0b05 control-upload`
- 只对该 runner 命令申请一次宿主网络权限；VPN 检查是独立的无参数 `rasdial`。
- runner 返回或权限被拒后先 close，再读证据。
- 不重试、不清理、不自动重连、不放宽门槛。
