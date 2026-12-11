# a0b02 control-upload attempt 1 工程验收报告 v1

结论：`PASS`。该结论只覆盖 66 个控制文件的上传工程验收；它不授权或证明 batch-extract、科学结果、GPU、K、A4 或训练。

## 固定绑定与运行

- request / plan / script / manifest SHA：`41c6c62797d55d88f715a1bb47076e6809c8273a4dcbf6ae1990e0fd760f10e7` / `8499eabc158244353cb69ec1c5afbbbe2a6989f15a32d013c6468b3391800178` / `adc59e3522d6862a44da6764ccc6fffcc0d2fbc92b20c37c81b9d05c7c261ddf` / `4c0b838da4ec6b7ec352446230ed81b4e59c813d38aa5db1b72ad419f256634b`；
- runner v4 / gate v9 SHA：`a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae`；
- approval SHA：`79f68f29fe48dc91d407e1faa282d7429edc4ea37c6e8875d61c188e4252530c`；
- runner 只运行一次，returncode `0`，`stream_complete=true`，`transport_error=null`，没有重试或自动清理；
- SSH 起止：`2026-11-02T15:04:42.145334+08:00` 至 `2026-11-02T15:04:43.802301+08:00`，墙钟 `1.656 s`；
- runner 返回后先 close，policy 恢复全锁后才读取证据；close 后 policy SHA 为 `812018f985c6383feea09dcadc4295d418068d612bfcec373133e1169000fb1b`，授权开关为空且 `execution_forbidden=true`。

## 门禁样本

- 共保留 `1` 个样本；样本为 `hard_pass=true`。
- 放行样本：`elapsed_seconds=0`、load1 `7.54`、MemAvailable `38,729,760 KiB`、I/O PSI some/full avg60 `0.00/0.00`。
- 固定门槛未放宽；没有等待重采样。

## 逐项验收

- SUMMARY schema/status：`skillformer_scaleout_batch_control_summary_v1 / CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`；
- 唯一步骤 returncode `0`，stderr 计数和文件大小均为 `0 B`；
- stdout 完整，完成标记严格为 `CONTROL_UPLOAD_COMPLETE files=66`；
- `FINAL` 行共 `66` 条、唯一远端路径 `66` 条，无重复；
- 66 条远端路径与 SHA 和固定 manifest 按顺序逐项完全相等；SUMMARY 的 66 条文件记录也与 manifest 按顺序完全相等；
- 每条均明确报告 `mode=400 nlink=1`；
- 私钥路径未记录；未读取 DB、地图、数组、B、mini、`data/h5`、`runtime`、GPU 或另一主线文件。

## 证据 SHA

- SUMMARY：`86a6215544a5458e6a97f2e5721c603183e82f3b9238f1702d522a06d1788804`；
- stdout：`1f184354aa6b7812f0f164fe97858b90d39d6ee58efd5081ec16d0231287a66d`；
- stderr：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`；
- outcome：`d067fab2264ec50e75420714407b4bdc8b20073c00c87140de845cbf8c3b59e4`；
- command：`6c1fd58c685b90406f1fadf1aac7617372585d72bfeff5ef5fc3967e61bf1e36`。

所有固定工程门槛均满足。可以按同一用户批准登记 control-upload PASS；只有登记成功才允许打开 a0b02 batch-extract。
