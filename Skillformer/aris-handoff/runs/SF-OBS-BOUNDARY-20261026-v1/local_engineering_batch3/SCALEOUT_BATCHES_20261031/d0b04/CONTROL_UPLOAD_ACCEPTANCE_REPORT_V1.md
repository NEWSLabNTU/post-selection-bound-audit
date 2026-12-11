# d0b04 control-upload attempt 1 工程验收报告 v1

结论：`PASS`。该结论只覆盖 36 个控制文件的上传工程验收，不授权或证明 batch-extract、科学结果、GPU、K、A4 或训练。

## 固定绑定与运行

- request / plan / script / manifest SHA：`0f10594b…49b0` / `65fc3471…edd7` / `1ea0d353…17b4` / `5f8f331c…337e`；
- runner v3 SHA：`b8d0f995…8f68c`；
- approval SHA：`e0e3195125ab4c4cc9cd52fdaa0865840ab5fe1f22bd9c8d43b2618282d0e164`；
- runner 只运行一次，returncode `0`，`stream_complete=true`，`transport_error=null`，没有重试或自动清理；
- SSH 起止：`2026-11-02T09:39:59.408677+08:00` 至 `2026-11-02T09:40:00.705888+08:00`，墙钟 `1.297 s`；
- runner 返回后于 `09:40:07+08:00` 先 close，policy 恢复全锁后才读取证据。

## 门禁样本

唯一启动前样本：`index=1`、`elapsed_seconds=0`、load1 `2.67`、MemAvailable `53,164,092 KiB`、I/O PSI some/full avg60 `0.08/0.08`，`hard_pass=true`；等待时间 `0 s`。

## 逐项验收

- SUMMARY schema/status：`skillformer_scaleout_batch_control_summary_v1 / CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`；
- 唯一步骤 returncode `0`、stderr 计数和文件大小均为 `0 B`；
- stdout 完整，末行严格为 `CONTROL_UPLOAD_COMPLETE files=36`；
- `FINAL` 行共 36 条、36 条唯一，无格式错误；
- 36 条远端路径与 SHA 的集合和固定 manifest 精确相等；
- 每条均明确报告 `mode=400 nlink=1`；
- 私钥路径未记录；未读取 DB、地图、数组、B、mini、`data/h5`、`runtime`、GPU 或 T7 文件。

## 证据 SHA

- SUMMARY：`ef477614c88fe829f1f454735de94a8a369f0578f0814f47b5c74ac70a6db941`；
- stdout：`cb5628d5cb2f71763e1acd713631c6cb258b1db3bcafcb9ece7b384503646c72`；
- stderr：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`；
- outcome：`f99bf68204633ba6ee049854e4c06e75ddfaaef7c74a5d8274fe0e3b05cdfb7a`；
- command：`8c87583b9e65f00f5245e340631712c03ffbe8d903b36e9abd2363afb1a69f31`。

所有固定门槛均满足，可以按同一用户批准登记 control-upload PASS；只有登记成功后才允许准备打开 batch-extract。
