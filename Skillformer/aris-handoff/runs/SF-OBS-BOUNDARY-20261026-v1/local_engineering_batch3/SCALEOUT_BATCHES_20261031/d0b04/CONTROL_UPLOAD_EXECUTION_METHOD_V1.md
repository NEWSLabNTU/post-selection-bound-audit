# d0b04 control-upload 执行方式记录 v1

- 动作：`scaleout_batch_d0b04 / control-upload / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b04' 'control-upload'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；理由为“仅用于用户已明确批准的 d0b04 control-upload 一次执行”。
- 提权请求：已发出；宿主审批结果：已允许并实际启动固定命令；是否向用户显示了独立宿主确认界面：无法确定。
- runner 外层退出码：`0`；只启动一次；没有重试、清理或自动重连。
- approval 文件完成时间：`2026-11-02T09:39:33.4016120+08:00`；SSH 起止：`2026-11-02T09:39:59.408677+08:00` 至 `2026-11-02T09:40:00.705888+08:00`；从 approval 文件完成到 SSH 启动约 `26.007 s < 240 s`。
- runner 返回后，先执行 gate close；close 起止为 `09:40:07.2107536–09:40:07.5250982+08:00`，随后才读取证据。
- SSH 使用固定 `C:\Windows\System32\OpenSSH\ssh.exe`、`shell=false`；本记录不写入私钥路径。

approval SHA：`e0e3195125ab4c4cc9cd52fdaa0865840ab5fe1f22bd9c8d43b2618282d0e164`；open/close audit SHA：`39d19c811e1e28ae42b5c95ffa6fb4e001fe2818f08259a613f626adb062cfef` / `25fc4c1dc7ff5c20b9b47fbb6e3a89b2e80b7917873d2f6715ca85fe75b953db`。
