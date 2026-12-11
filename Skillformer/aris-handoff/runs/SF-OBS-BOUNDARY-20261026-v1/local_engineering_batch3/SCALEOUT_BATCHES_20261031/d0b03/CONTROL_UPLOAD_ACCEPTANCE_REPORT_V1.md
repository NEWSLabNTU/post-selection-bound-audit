# d0b03 control-upload 工程验收报告 v1

结论：`PASS`。这只是控制文件上传的工程验收，不是数据提取或科学结论。

## 固定对象和时序

- request / plan / script / manifest / runner / driver / clock / ledger / Claude 回复的 SHA-256 均与用户批准值一致。
- approval 文件完成时刻：`2026-11-01T23:36:16.3974305+08:00`；SSH 于 `23:37:00.730799+08:00` 启动，满足 4 分钟要求。
- SSH 起止：`2026-11-01T23:37:00.730799+08:00` 至 `23:37:02.097352+08:00`；耗时 `1.359 s`。
- 返回后先 close；close 后 policy 无任何 true 授权开关，`execution_forbidden=true`。

## 逐项验收

- `SUMMARY.status=CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`；step returncode `0`；`stream_complete=true`；`transport_error=null`。
- stderr 为 `0 B`、SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`，确认为空。
- manifest、SUMMARY 和 stdout 中的 FINAL 集合均为 24 条，三者路径与 SHA 完全相同。
- 24 条 FINAL 全部逐条报告 `mode=400 nlink=1`；存在 `CONTROL_UPLOAD_COMPLETE files=24`。
- 门禁只采样一次即通过：`load1=6.33`、`MemAvailable=33,620,624 KiB`、I/O PSI some/full avg60 均为 `0.00`，`hard_pass=true`；等待 `0 s`。
- stdout SHA-256：`9b91c638d0f7754c81fe2e2a7286c61b6c546002a61cfdf13f532969a504d7ac`。
- SUMMARY SHA-256：`42b5854f38ee907d09c46172893f094de367e26e82ffcad8da04aa08cd5d42ec`。
- outcome SHA-256：`04168fba06e385fefec380fcdee90e6eabc2e05057fe82bf20e6645a19a56627`。

因此可登记 `control-upload=PASS`，然后在 `00:17` 前按原批准直接进入 `batch-extract`。占用窗口仍保持，不释放。
