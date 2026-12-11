# full_d0_batch02_runtime_v3 control-upload attempt 1 工程验收报告

结论：`ENGINEERING PASS / ALL OPERATIONAL SWITCHES LOCKED / OCCUPANCY HELD`。

这只证明固定控制文件上传成功，不是科学结论，不单独授权提取。

- 请求 SHA `349285438a8f48fc827514439c6ad6e7e2f95138d99bc1a80523bd1042c9f2fb`；plan SHA `e591054e0811b4356c50c1276ec426b8eff57de2baee337edebe1ffdd3502e5f`；script SHA `109e24a773df422da718f7495dc2e39a9f5e496a609cff50108081b753cd81ac`；manifest SHA `d199b796d5d7e3361f1173e8bbbaec72c7e18639f327b668ad5b9882f688c325`。
- runner v3 SHA `b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c`；Claude PASS 回复 SHA `80e9abb21d6a30246fca5ddd6356a77840858caddf04acd5e0844614357a00d5`；approval SHA `31ae8f4c69c05c9f86b27e008ec401a3ae856a7087536d838324c80bc2ced606`。
- SSH 起止 `2026-11-01T23:04:16.179831+08:00` 至 `2026-11-01T23:04:17.376790+08:00`；墙钟约 `1.203 s`。
- 门禁首样即 PASS，等待 `0 s`：load1 `14.58`、MemAvailable `29,988,900 KiB`、I/O PSI some/full avg60 `1.58/1.34`，分别满足 `<=24`、`>=8,388,608 KiB`、`<=10`、`<=5`。
- SUMMARY SHA `5c564d32d1a262ff454b70af5f12ff19d75f5abdbe2a2cb45bcc2f82e9b9c015`，schema 正确，status `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`，returncode `0`、`stream_complete=true`、`transport_error=null`。
- manifest 与 summary 各 24 条，路径和 SHA 集合完全相等；stdout 的 24 条 FINAL 均 `mode=400`、`nlink=1`，末行 `CONTROL_UPLOAD_COMPLETE files=24`。stderr `0 B`，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- runner 返回后先 close 再读证据。close 后所有开关 false，`execution_forbidden=true`。没有重试、清理、自动重连或额外连接。

因此本次 control-upload 判 `ENGINEERING PASS`。占用继续保持；是否进入 batch-extract 仍受 record-result、23:37 截止线和用户既定批准约束。
