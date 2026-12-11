# v0b02 control-upload 执行方式记录

- VPN 检查：2026-11-03 19:25+08:00，对无参数 `rasdial` 单独申请宿主权限；exit 0，输出包含 `NEWSLAB442`。未自动重连、未输入凭据、未用 SSH/22 端口检查。
- gate：`scaleout_batch_v0b02` / `control-upload` / attempt 1；open 后仅四个固定开关为 true。
- 即将执行的完整 argv（逐项原样）：
  1. `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
  2. `-I`
  3. `-B`
  4. `D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py`
  5. `v0b02`
  6. `control-upload`
- 仅对上述 runner 命令申请宿主网络权限；只启动一次。runner 返回后先 close，再读取证据。
