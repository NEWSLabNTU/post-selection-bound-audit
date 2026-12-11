# rcharv5tools01 control-upload 执行方式记录

- 批准动作：`control-upload`，仅一次。
- 固定 runner：`D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v5.py`
- 固定参数：`rcharv5tools01 control-upload`
- Python：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B`
- 网络权限：仅对上述 runner 命令申请宿主网络权限。
- VPN 检查：动作 open 前，单独执行无参数 `rasdial`，只列出现有连接；不得用该命令重连。
- 顺序：init → VPN check → open → runner once → close → evidence read → acceptance → record-result。
- 失败规则：不重试、不清理、不自动重连；先 close；hold 保留。
