# a0b01 control-upload 执行方式记录 v1

- 动作：`scaleout_batch_a0b01 / control-upload / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'a0b01' 'control-upload'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；理由为“仅用于用户已明确批准的 a0b01 control-upload 一次执行”。本地 policy 的 open 和 close 均未提权。
- 提权请求已发出并获准，固定 runner 实际启动一次；是否向用户显示了独立宿主确认界面：无法确定。
- approval 文件完成时间：`2026-11-02T12:33:31.8321019+08:00`；SSH 起止：`2026-11-02T12:33:41.309536+08:00` 至 `2026-11-02T13:01:17.053955+08:00`，从 approval 完成到 SSH 启动约 `9.477 s < 240 s`。
- runner 外层返回后先执行 gate close；close 记录时间为 `2026-11-02T13:01:31.156303+08:00`，随后才读取 attempt 证据。
- runner 只运行一次，returncode `0`，没有重试、清理或自动重连；SSH 使用固定 `C:\Windows\System32\OpenSSH\ssh.exe`、`shell=false`，本记录不写入私钥路径。
- approval/open/close audit SHA：`3f3b5866ff9fb085e74c73ada0b2562260314428d5d37e15441f764e17ecaee9` / `0058b99cba37f0c9cf1eb34529746eae0acf0fe8dc19ae53d5c640b410a05a81` / `b6957a15da4699ee58c364574095a79770528bdd3d36c6d1fe367abcc8720399`。

