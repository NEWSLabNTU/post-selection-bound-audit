# rcharv5tools02 control-upload 工程验收报告

结论：`PASS`。

## 唯一执行

- runner：`scaleout_batch_runner_v5.py`，SHA `a5ea0feb08d777d238444cae920f343eee6741ddaa652d9d797b957fe72e1576`
- action：`rcharv5tools02 control-upload`
- attempt：1；无重试、清理或自动重连
- 本机 UTC：`2026-11-03T16:41:19.943131+00:00` 至 `2026-11-03T16:41:21.392782+00:00`
- 本机北京时间：`2026-11-04T00:41:19.943131+08:00` 至 `2026-11-04T00:41:21.392782+08:00`
- returncode：0；stream complete；transport error：null
- stdout：2,605 B；stderr：0 B

## 门禁

首个样本即通过：elapsed 0 s；load1 `7.93`；MemAvailable `35,019,296 KiB`；I/O PSI some/full avg60 均 `0.00`。门槛未放宽。

## 远端验收

stdout 有且仅有计划中的 13 条 `FINAL`。每条路径均位于新目录 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2`，SHA 与 plan/manifest 一致，mode 400、nlink 1。文件集合为 formula v4/v5、worker v14/v13/v12/v11、supervisor v11/v10/v9、receipt v6/v5/v4/v3。

`SUMMARY.json` 状态为 `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`，SHA `6bda2c27252659794fc2a2328f1f8414d90d63faa7745591d67d8c8888fc9003`。stdout SHA `54b377a7385065791c8f91c20166dd8b1731ec4455d47da5a26910676e766110`；空 stderr SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。

## 边界

只写入本线新工具目录；没有读取 DB、地图、数组或 B，没有使用 GPU，没有运行 batch-extract。runner 返回后先 close，真实条目已恢复全锁。本报告为工程验收，不是科学结论。
