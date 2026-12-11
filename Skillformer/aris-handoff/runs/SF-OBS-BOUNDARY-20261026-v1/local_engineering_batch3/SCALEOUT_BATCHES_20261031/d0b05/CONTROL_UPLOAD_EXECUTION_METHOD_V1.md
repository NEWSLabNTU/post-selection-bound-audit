# d0b05 control-upload 执行方式记录 v1

- 动作：`scaleout_batch_d0b05 / control-upload / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b05' 'control-upload'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；理由为“仅用于用户已批准的 d0b05 control-upload 一次”。本地 policy 的 open 和 close 均未提权。
- 提权请求已发出并获准，固定 runner 实际启动一次；是否向用户显示了独立宿主确认界面：无法确定。
- approval 文件完成时间：`2026-11-02T15:52:40.2333845+08:00`；SSH 起止：`2026-11-02T15:53:00.352869+08:00` 至 `2026-11-02T15:53:02.213504+08:00`，从 approval 完成到 SSH 启动约 `20.119 s < 600 s`。
- runner 外层返回后先执行 gate close；close 记录时间为 `2026-11-02T15:53:08.6466988+08:00`，随后才读取 attempt 证据。
- runner 只运行一次，returncode `0`，没有重试、清理或自动重连；SSH 使用固定 Windows OpenSSH、`shell=false`，本记录不写入私钥路径。
- approval/open/close audit SHA：`59c5fe4c9c50fb2e5fc412b1ea6c6cd368fb99479f7af5585256c2f86801ed2f` / `b79725a8d1b8dd02c2527d388b439f52bf33e2bf176792bbdaee925e18ca1b0d` / `3ce767304f08f9596a6293257d4c6f27d09bb05102085a71c818c481a5e4e4aa`。

