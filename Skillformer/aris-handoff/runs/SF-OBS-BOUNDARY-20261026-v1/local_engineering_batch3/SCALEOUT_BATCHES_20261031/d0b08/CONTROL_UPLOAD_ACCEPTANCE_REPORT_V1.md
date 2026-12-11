# d0b08 control-upload attempt 1 工程验收报告 v1

结论：`PASS`。该结论只覆盖 120 个控制文件的上传工程验收；它不授权或证明 batch-extract、科学结果、GPU、K、A4 或训练。

## 固定绑定与运行

- request / plan / script / manifest SHA：`165e210caf022eb99052d09ff5b160c4350e639d1a16dc57d65870f4c50d80f7` / `5b86fc9f973696bea284cb95a1fc0504cfcd7c4b63e0f21d1b125d4cf8732393` / `7ba17cd4ad1eea2bb06d72ed14f35f36f67294b3a85c580aee40599301cbee3a` / `4eccacad7ca616d4dd3570736891700859ddd8c084520d72be8acb75209174be`。
- runner v4 / gate v10 / Claude review SHA：`a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `027c914affeb00455bfb31a0711d4ded3b54f151bfe42d4fa2b2b7ff4a89d5a5`。
- approval SHA：`3095a72cde3967bc80cf822644a2b1788f27454130a4127caf466437455a749c`。
- runner 只运行一次，returncode `0`，`stream_complete=true`，`transport_error=null`，没有重试、自动清理或自动重连。
- SSH 本机时间起止：`2026-11-03T08:48:07.842590+08:00` 至 `2026-11-03T08:48:09.932238+08:00`，墙钟约 `2.078 s`。
- 按固定时钟 offset `-242 s` 推算，服务器时钟起止约为 `2026-11-03T08:44:05.842590+08:00` 至 `2026-11-03T08:44:07.932238+08:00`；这是固定偏移换算，不是额外服务器读取。
- runner 返回后先 close，policy 恢复全锁后才读取证据；close 后 policy SHA 为 `b41ac0e0aab2f81f7add70900a84bfc7584a9c8d1ee1ad74a8bf9663c16f3ddf`。

## 门禁样本

- 共保留 `1` 个样本，且 `hard_pass=true`。
- 放行样本：`elapsed_seconds=0`、load1 `17.70`、MemAvailable `50,942,148 KiB`、I/O PSI some/full avg60 `0.13/0.12`。
- 固定门槛未放宽；没有等待重采样。

## 逐项验收

- SUMMARY schema/status：`skillformer_scaleout_batch_control_summary_v1 / CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- 唯一步骤 returncode `0`，stderr 计数和文件大小均为 `0 B`。
- stdout 完整，完成标记严格为 `CONTROL_UPLOAD_COMPLETE files=120`，且仅出现一次。
- `FINAL` 行共 `120` 条、唯一远端路径 `120` 条，无重复。
- 120 条远端路径与 SHA 和固定 manifest 按顺序逐项完全相等；SUMMARY 的 120 条文件记录也与 manifest 一致。
- 每条均明确报告 `mode=400 nlink=1`。
- 私钥路径未记录；未读取 DB、地图、数组、B、mini、`data/h5`、`runtime`、GPU 或另一主线任何路径。

## 证据 SHA

- SUMMARY：`12d8f610d64150a1c407c21ccb6ff36ec22029b12dbb29e690f9084d88e45a9b`。
- stdout：`ce7a03e129c929ced221aa4fb3fc9d01a6ad005326c12710337cb2e94c76175c`。
- stderr：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- outcome：`56bd42d429cb293326f6f132c238951d8f3f9fa5566a7a4a0c452ad5ebe055ee`。
- command：`ac9f7921a8ed4ca1c71f052ee61b597740402657f67eda1ce2861989eccf0846`。

所有固定工程门槛均满足。可以按本次用户批准登记 control-upload PASS；只有登记成功才允许进入 batch-extract 的 VPN 检查与 open。
