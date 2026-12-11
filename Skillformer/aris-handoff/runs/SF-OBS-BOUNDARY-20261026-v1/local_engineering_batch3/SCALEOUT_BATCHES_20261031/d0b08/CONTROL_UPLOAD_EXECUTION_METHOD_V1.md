# d0b08 control-upload 执行方式记录 v1

- 动作：`scaleout_batch_d0b08 / control-upload / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b08' 'control-upload'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；本地 policy 的 init、open 和 close 均未提权。此前无参数 `rasdial` VPN 检查使用了独立的提权请求和独立记录。
- 提权请求已发出并获准，固定 runner 实际启动一次；是否向用户显示了独立宿主确认界面：无法确定。
- SSH 本机时间起止：`2026-11-03T08:48:07.842590+08:00` 至 `2026-11-03T08:48:09.932238+08:00`，墙钟约 `2.078 s`。
- 按固定时钟记录的 `server_clock_offset_seconds=-242` 推算，服务器时钟起止约为 `2026-11-03T08:44:05.842590+08:00` 至 `2026-11-03T08:44:07.932238+08:00`；这是固定偏移换算，不是新增服务器读取。
- runner 外层返回后先执行 gate close；close 后 policy SHA 为 `b41ac0e0aab2f81f7add70900a84bfc7584a9c8d1ee1ad74a8bf9663c16f3ddf`，随后才读取 attempt 证据。
- runner 只运行一次，returncode `0`，没有重试、清理或自动重连；SSH 使用固定 Windows OpenSSH、`shell=false`，本记录不写入私钥路径。
- approval/open/close audit SHA：`3095a72cde3967bc80cf822644a2b1788f27454130a4127caf466437455a749c` / `5f1ce0b5e61a6263addfc49454af26a1912919fb096ea5c5e9c4ed9e09701606` / `8c82d9c8cf7f19423e1d2fb93977dd122b5f5223b69573225f8613c7750c55c3`。

注：open/close audit SHA 在本记录写入前由本地文件重新计算；不代表另一次服务器动作。
