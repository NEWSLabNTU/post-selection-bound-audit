# d0b06 control-upload 执行方式记录 v1

- 动作：`scaleout_batch_d0b06 / control-upload / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b06' 'control-upload'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；理由为“仅用于用户已批准的 d0b06 control-upload 一次”。本地 policy 的 init、open 和 close 均未提权。
- 提权请求已发出并获准，固定 runner 实际启动一次；是否向用户显示了独立宿主确认界面：无法确定。
- approval 文件完成时间：`2026-11-02T20:22:44.2160405+08:00`；SSH 本机时间起止：`2026-11-02T20:23:22.240298+08:00` 至 `2026-11-02T20:23:24.215531+08:00`，从 approval 完成到 SSH 启动约 `38.024 s`。
- 按固定时钟偏移 `-242 s` 推算，服务器时钟起止约为 `2026-11-02T20:19:20.240298+08:00` 至 `2026-11-02T20:19:22.215531+08:00`；未为此增加服务器连接。
- runner 外层返回后先执行 gate close；close 记录时间为 `2026-11-02T20:23:30.368893+08:00`，随后才读取 attempt 证据。
- runner 只运行一次，returncode `0`，没有重试、清理或自动重连；SSH 使用固定 Windows OpenSSH、`shell=false`，本记录不写入私钥路径。
- approval/open/close audit SHA：`414312357c75e588ee4aafd08d869a5bc6851525aedbc5b9c022d1177de8a4d9` / `d7c6190e12050a400bd7356a581605a16803e13b14575271d776cb93c2ff15d4` / `896b8374291dcd2dfb39ca66a85490455586c6792de979e519766495b5dfe189`。
