# d0b09 control-upload 执行方式记录 v1

- 动作：`scaleout_batch_d0b09 / control-upload / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b09' 'control-upload'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；本地 policy 的 init、open 和 close 均未提权。此前无参数 `rasdial` VPN 检查使用独立提权请求和独立记录。
- 提权请求已发出并获准，固定 runner 实际启动一次；是否向用户显示了独立宿主确认界面：无法确定。
- SSH 本机时间起止：`2026-11-03T11:40:15.624305+08:00` 至 `2026-11-03T11:40:17.583783+08:00`，墙钟约 `1.953 s`。
- 按固定时钟记录的 `server_clock_offset_seconds=-242` 推算，服务器时钟起止约为 `2026-11-03T11:36:13.624305+08:00` 至 `2026-11-03T11:36:15.583783+08:00`；这是固定偏移换算，不是新增服务器读取。
- runner 外层返回后先执行 gate close；close 后 policy SHA 为 `1c2c7df37e9d254b12db7024cb8607c32eeb9094b14eac5143aa1ee4538ced38`，随后才读取 attempt 证据。
- runner 只运行一次，returncode `0`，没有重试、清理或自动重连；SSH 使用固定 Windows OpenSSH、`shell=false`，本记录不写入私钥路径。
- approval/open/close audit SHA：`d272afffc61404f761192366b4b18ce87afe0fcdd5677be50c7a28153b400833` / `e1bb966f58c2a5ef4d7f1792de7ab6845ec0410bea6f17a4b38acedcf16ed651` / `01353423aab60de1f9629d38bc646ebb27a6c42182e2f345f4a4b09b8f71cc6b`。

注：open/close audit SHA 在本记录写入前由本地文件重新计算；不代表另一次服务器动作。
