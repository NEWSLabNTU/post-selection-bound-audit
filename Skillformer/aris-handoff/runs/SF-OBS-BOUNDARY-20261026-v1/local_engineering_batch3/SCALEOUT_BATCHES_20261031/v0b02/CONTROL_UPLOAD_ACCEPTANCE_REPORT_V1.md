# v0b02 control-upload 工程验收报告

结论：`PASS`。

- runner v4 单次执行，return code 0；summary 状态 `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- 本机 SSH：`2026-11-03T11:25:46.597276+00:00` 至 `2026-11-03T11:25:47.803205+00:00`（本地约 `19:25:46.597–19:25:47.803+08:00`）。按固定时钟 offset `-243 s` 换算，服务器侧约 `19:21:43.597–19:21:44.803+08:00`；这是绑定时钟换算，不是另一次服务器读取。
- preflight 首样本即通过：load1 `3.69`、MemAvailable `41,760,188 KiB`、I/O PSI some/full `0.02/0.02`。
- 30/30 个 FINAL 与固定 manifest 的远端路径和 SHA 完全一致；每项 mode 400、nlink 1。
- stderr 0 B，stdout 6,191 B，stream complete=true，无 transport error。
- 未重试、未清理、未自动重连；runner 返回后已先 close，全部授权开关恢复 false。

本报告仅验收控制文件上传，不授权或验收 batch-extract。
