# a0b01 control-upload attempt 1 工程验收报告 v1

结论：`PASS`。该结论只覆盖 66 个控制文件的上传工程验收；它不授权或证明 batch-extract、科学结果、GPU、K、A4 或训练。

## 固定绑定与运行

- request / plan / script / manifest SHA：`deebf1fda830c5dd9c002e5960edfe9f3b9c5d30a5702bdb0f3357df0cf66737` / `f81d7c62748f111f46997b8e478ed0ad0eb0d4de7acb0412837bacc996b392d3` / `7f3f64c32cec8e3afcdaf654ac0260059882690db43f517ad4dbac221b45be31` / `c31d7688e8b3949f7a1d4ccfde2c8ab25bf7fb12b0f24fbc69cd098b54822a41`；
- runner v4 / gate v9 SHA：`a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae`；
- approval SHA：`3f3b5866ff9fb085e74c73ada0b2562260314428d5d37e15441f764e17ecaee9`；
- runner 只运行一次，returncode `0`，`stream_complete=true`，`transport_error=null`，没有重试或自动清理；
- SSH 起止：`2026-11-02T12:33:41.309536+08:00` 至 `2026-11-02T13:01:17.053955+08:00`，墙钟 `1,655.75 s`；
- runner 返回后先 close，policy 恢复全锁后才读取证据；close 后 policy SHA 为 `c43c09abfffb668cc6d5000c964ba25cc9fd0b7898111e6af1d398ab366e3fb8`，授权开关为空且 `execution_forbidden=true`。

## 门禁样本

- 共保留 `56` 个样本；前 `55` 个为 `hard_pass=false`，等待期间的超限样本没有丢弃。
- 第 56 个样本放行：`elapsed_seconds=1654`、load1 `23.84`、MemAvailable `34,884,188 KiB`、I/O PSI some/full avg60 `0.00/0.00`，`hard_pass=true`。
- 固定门槛未放宽；等待时间约 `1,654 s`，未超过 `1,800 s`。

## 逐项验收

- SUMMARY schema/status：`skillformer_scaleout_batch_control_summary_v1 / CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`；
- 唯一步骤 returncode `0`，stderr 计数和文件大小均为 `0 B`；
- stdout 完整，完成标记严格为 `CONTROL_UPLOAD_COMPLETE files=66`；
- `FINAL` 行共 `66` 条、唯一远端路径 `66` 条，无重复；
- 66 条远端路径与 SHA 和固定 manifest 按顺序逐项完全相等；SUMMARY 的 66 条文件记录也与 manifest 按顺序完全相等；
- 每条均明确报告 `mode=400 nlink=1`；
- 私钥路径未记录；未读取 DB、地图、数组、B、mini、`data/h5`、`runtime`、GPU 或另一主线文件。

## 证据 SHA

- SUMMARY：`c077981fd91d1f998d77013248319bea0469f7ecf04d5f95e30fd80431f8f3aa`；
- stdout：`232dfce372295167c8b24fcb4156ff3608055926a3cea049cbdd5e4d2f6f72ac`；
- stderr：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`；
- outcome：`c9ef0656537bf31c239d3f7f835908286645572234202e2078cb1aadb0c58a24`；
- command：`b5a2633c5b4b798dbbd3972b19ff2615dcb7ef62241451cfc445a2c3d2741fb1`。

所有固定工程门槛均满足。可以按同一用户批准登记 control-upload PASS；只有登记成功且本机时间仍早于 `2026-11-02 15:30:00+08:00`，才允许打开 batch-extract。
