# d0b09 control-upload attempt 1 工程验收报告 v1

结论：`PASS`。该结论只覆盖 123 个控制文件的上传工程验收；它不授权或证明 batch-extract、科学结果、GPU、K、A4 或训练。

## 固定绑定与运行

- request / plan / manifest SHA：`134750a4c957198c6b4fc654391445ebcf2c634ca21bde4baec511604a4fce32` / `e8b027f376da00b091bd2ac81a059e2f0ac6e44e854a1b03708311ca7a5ba898` / `03f0780e0ff4158d1dc9f0a2f35f00acf699da98005ab23978763db6a1ee968f`。
- runner v4 / gate v10 / Claude review SHA：`a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `99cc92f0d646f2f60dbfae27e1fd17b1a7d2c84425ed5ce50a256bce8099551e`。
- approval SHA：`d272afffc61404f761192366b4b18ce87afe0fcdd5677be50c7a28153b400833`。
- runner 只运行一次，returncode `0`，`stream_complete=true`，`transport_error=null`，没有重试、自动清理或自动重连。
- SSH 本机时间起止：`2026-11-03T11:40:15.624305+08:00` 至 `2026-11-03T11:40:17.583783+08:00`，墙钟约 `1.953 s`。
- 按固定时钟 offset `-242 s` 推算，服务器时钟起止约为 `2026-11-03T11:36:13.624305+08:00` 至 `2026-11-03T11:36:15.583783+08:00`；这是固定偏移换算，不是额外服务器读取。
- runner 返回后先 close，policy 恢复全锁后才读取证据；close 后 policy SHA 为 `1c2c7df37e9d254b12db7024cb8607c32eeb9094b14eac5143aa1ee4538ced38`。

## 门禁样本

- 共保留 `1` 个样本，且 `hard_pass=true`。
- 放行样本：`elapsed_seconds=0`、load1 `2.19`、MemAvailable `51,579,636 KiB`、I/O PSI some/full avg60 `0.00/0.00`。
- 固定门槛未放宽；没有等待重采样。

## 逐项验收

- SUMMARY schema/status：`skillformer_scaleout_batch_control_summary_v1 / CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- 唯一步骤 returncode `0`，stderr 计数和文件大小均为 `0 B`。
- stdout 完整，完成标记严格为 `CONTROL_UPLOAD_COMPLETE files=123`，且仅出现一次。
- `FINAL` 行共 `123` 条、唯一远端路径 `123` 条，无重复。
- 123 条远端路径与 SHA 和固定 manifest 按顺序逐项完全相等；SUMMARY 的 123 条文件记录也与 manifest 一致。
- 每条均明确报告 `mode=400 nlink=1`。
- 私钥路径未记录；未读取 DB、地图、数组、B、mini、`data/h5`、`runtime`、GPU 或另一主线任何路径。

## 证据 SHA

- SUMMARY：`62ef8bda26be0282fc0b83a92bcb9ec72b7e8dc1cd6248d68767dc3f155fe52f`。
- stdout：`8fd49e92feabd875614d90a04c949a4f31252bfbb1a83214e306734b2949f3e5`。
- stderr：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- outcome：`bebf96bcfd6b36f1c4d3af53d05383b5eee15a3f5309be1ec4c7e9e9dece8506`。
- command：`b782e355c0e579b878d763ca74a1bc9a488f83be7d51048a3c18c149cdb0cdc3`。

所有固定工程门槛均满足。可以按本次用户批准登记 control-upload PASS；只有登记成功才允许进入 batch-extract 的 VPN 检查与 open。
