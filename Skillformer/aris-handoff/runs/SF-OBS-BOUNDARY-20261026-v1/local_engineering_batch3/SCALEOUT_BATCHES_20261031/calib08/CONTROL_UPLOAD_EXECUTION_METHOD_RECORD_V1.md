# calib08 control-upload 执行方式记录

- 动作：`control-upload`，attempt 1；只启动一次。
- 本机固定命令：`Python 3.9 -I -B scaleout_batch_runner_v1.py calib08 control-upload`。
- 仅该 runner 命令以 `sandbox_permissions=require_escalated` 请求宿主网络权限；gate 的
  open/close 均在本地执行且未提权。
- 宿主权限结果：命令获准并启动；是否向用户显示了单独的宿主确认界面：无法确定。
- runner exit code：0；SSH 子动作 returncode：0；`shell=false`；stream 完整；无 transport
  error；stderr 0 B。
- 批准 JSON 文件完成时间：`2026-11-01T16:46:49.2190990+08:00`；runner 的 SSH 开始时间：
  `2026-11-01T16:47:01.6777740+08:00`；相差 12.459 秒，小于 240 秒。
- runner 返回后先执行 close，再读取证据；close 后 policy SHA：
  `109a44e2ddac31cb489f325aeadcf4a57c517167ae4b7d8bb18b6b9d3936ce9a`，目标 entry 的执行
  开关全 false，`execution_forbidden=true`。
- 未重试、未清理、未自动重连；未运行 batch-extract、GPU 查询、时钟重测、过滤器、K、
  A4 或训练。

固定证据 SHA：

- `SUMMARY.json`：`f23ef02a5b0a00408ebc5a9dcd3ffcc61874232e550c81a3a9fa32eb28d5dd54`
- `001_control_upload.command.json`：`16bc05a180ea05b6eadb59e9743483b45ac7e4f9d54efcb521e6037d69961501`
- `001_control_upload.outcome.json`：`b745dedab5a3abf4e4b5c320d7e804a03a059a86f3c74696ae917d053f559618`
- `001_control_upload.stdout.bin`：`92ed192ec407472bfe1c63bf77864bae484a27506872c925d59fec57d3d9a196`
- `001_control_upload.stderr.bin`：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

