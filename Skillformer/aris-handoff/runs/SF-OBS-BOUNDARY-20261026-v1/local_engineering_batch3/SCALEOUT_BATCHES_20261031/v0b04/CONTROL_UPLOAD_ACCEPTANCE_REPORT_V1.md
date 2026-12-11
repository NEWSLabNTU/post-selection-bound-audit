# v0b04 control-upload 工程验收报告 v1

结论：`PASS`。

- runner exit code：`0`；summary status：`CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- stream：完整；transport error：无；stderr：`0 B`。
- 预检：首样本即通过；load1 `7.75`，MemAvailable `39,735,252 KiB`，I/O PSI some/full `0.88/0.53`。
- manifest 固定文件：75；stdout 中 FINAL：75；全部可解析。
- FINAL 的路径与 SHA 按顺序与 manifest 完全一致；每项均为 `mode=400`、`nlink=1`。
- stdout 最终包含 `CONTROL_UPLOAD_COMPLETE files=75`。
- 自动重试：无；自动清理：无；私钥路径未写入证据。
- 本机动作时段：`2026-11-03T21:18:53.421062+08:00` 至 `2026-11-03T21:18:55.905397+08:00`。
- 服务器时钟换算时段（固定 offset -243 s）：`2026-11-03T21:14:50.421062+08:00` 至 `2026-11-03T21:14:52.905397+08:00`。
- summary SHA-256：`0098330d4abcdbe31193cdca3e9304359ddabdeddea671ce78e1328e559b9447`。

本报告只认定固定控制文件上传的工程完整性，不授权其他服务器动作，也不构成科学结论。
