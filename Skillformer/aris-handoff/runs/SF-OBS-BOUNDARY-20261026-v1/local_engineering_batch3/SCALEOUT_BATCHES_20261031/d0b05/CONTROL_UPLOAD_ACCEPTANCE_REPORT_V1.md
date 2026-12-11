# d0b05 control-upload attempt 1 工程验收报告 v1

结论：`PASS`。该结论只覆盖 84 个控制文件的上传工程验收；它不授权或证明 batch-extract、科学结果、GPU、K、A4 或训练。

## 固定绑定与运行

- request / plan / script / manifest SHA：`2cb4e858b0b004b19c644af4d159a6fa6037a5fd89d14b3ae831290d4da286a9` / `143da067d650b6715ac959fa6317ba49c93da7056156a89f5a6ae137a3f01745` / `15772fc37bcc3f6589acd433fa2b7272deb08714c4d7eb3dc20a137df2067cea` / `f6ad932479b5d0d9fe9bfd79f5a4df768307e291b6a711afb8df337c316ddaef`；
- runner v4 / gate v9 SHA：`a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae`；
- approval SHA：`59c5fe4c9c50fb2e5fc412b1ea6c6cd368fb99479f7af5585256c2f86801ed2f`；
- runner 只运行一次，returncode `0`，`stream_complete=true`，`transport_error=null`，没有重试或自动清理；
- SSH 起止：`2026-11-02T15:53:00.352869+08:00` 至 `2026-11-02T15:53:02.213504+08:00`，墙钟 `1.860 s`；
- runner 返回后先 close，policy 恢复全锁后才读取证据；close 后 policy SHA 为 `0cdbefcff3551ae4485bfb19214a7bd5c042ff0ccbe21f31eb9b97b10c1fe2f7`。

## 门禁样本

- 共保留 `1` 个样本；样本为 `hard_pass=true`。
- 放行样本：`elapsed_seconds=0`、load1 `6.28`、MemAvailable `37,650,344 KiB`、I/O PSI some/full avg60 `0.25/0.24`。
- 固定门槛未放宽；没有等待重采样。

## 逐项验收

- SUMMARY schema/status：`skillformer_scaleout_batch_control_summary_v1 / CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`；
- 唯一步骤 returncode `0`，stderr 计数和文件大小均为 `0 B`；
- stdout 完整，完成标记严格为 `CONTROL_UPLOAD_COMPLETE files=84`；
- `FINAL` 行共 `84` 条、唯一远端路径 `84` 条，无重复；
- 84 条远端路径与 SHA 和固定 manifest 按顺序逐项完全相等；SUMMARY 的 84 条文件记录也与 manifest 一致；
- 每条均明确报告 `mode=400 nlink=1`；
- 私钥路径未记录；未读取 DB、地图、数组、B、mini、`data/h5`、`runtime`、GPU 或另一主线文件。

## 证据 SHA

- SUMMARY：`a30fac13891db5dc8facdd4ba56ac65c71c8539165504ed4deb5b77683e7352c`；
- stdout：`93c6b934f512d24355a14b003bb52cb9a8c706d2e8d4e323ed319238c7b284d6`；
- stderr：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`；
- outcome：`3aab1536ee006ed300f2ec0202d2aead6d82726341d1d91d0f892e09415d0b7e`；
- command：`3b9dbaa2a31dcbcb069839c45a12d7059beee2073674d65211e963d4cc8fb1b5`。

所有固定工程门槛均满足。可以按同一用户批准登记 control-upload PASS；只有登记成功才允许打开 d0b05 batch-extract。
