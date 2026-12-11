# v0b03 control-upload 工程验收报告 v1

结论：`PASS`。

- runner exit code：`0`；summary status：`CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- stream：完整；transport error：无；stderr：`0 B`。
- 预检：首样本即通过；load1 `12.31`，MemAvailable `36,156,684 KiB`，I/O PSI some/full `0.00/0.00`。
- manifest 固定文件：30；stdout 中 FINAL：30；全部可解析。
- FINAL 的路径与 SHA 按顺序与 manifest 完全一致；每项均为 `mode=400`、`nlink=1`。
- stdout 最终包含 `CONTROL_UPLOAD_COMPLETE files=30`。
- 自动重试：无；自动清理：无；私钥路径未写入证据。
- 本机动作时段：`2026-11-03T20:01:12.806073+08:00` 至 `2026-11-03T20:01:14.157201+08:00`。
- 服务器时钟换算时段（固定 offset -243 s）：`2026-11-03T19:57:09.806073+08:00` 至 `2026-11-03T19:57:11.157201+08:00`。
- summary SHA-256：`f10462bff7b95a0fcb0345d4ea52e0a475778d67ecad6b72e2848ba6f3258f3f`。

本报告只认定固定控制文件上传的工程完整性，不授权 batch-extract，也不构成科学结论。
