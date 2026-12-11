# d0b06 control-upload attempt 1 工程验收报告 v1

结论：`PASS`。该结论只覆盖 120 个控制文件的上传工程验收；它不授权或证明 batch-extract、科学结果、GPU、K、A4 或训练。

## 固定绑定与运行

- request / plan / script / manifest SHA：`8fdac9a56bafc7cd0e1e16efb48f74ef334a000a2578299053110c42d9aa6ec3` / `22ab062e9448c037a8283e9555f24bf92a5eae0b3966944e0e80a62b64352c4e` / `b89e96ce2d295574bef1d83a79382117e388ba557d8ff71fb14cda4af0e570d1` / `926419405c08a49d1d52f82deb17f8b54fdbdb6364fae3f0defe5de2536c3af7`；
- runner v4 / gate v10 SHA：`a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b`；
- approval SHA：`414312357c75e588ee4aafd08d869a5bc6851525aedbc5b9c022d1177de8a4d9`；
- runner 只运行一次，returncode `0`，`stream_complete=true`，`transport_error=null`，没有重试、自动清理或自动重连；
- SSH 本机时间起止：`2026-11-02T20:23:22.240298+08:00` 至 `2026-11-02T20:23:24.215531+08:00`，墙钟 `1.969 s`；
- 按固定时钟记录 `58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4` 的 `server_clock_offset_seconds=-242` 推算，服务器时钟起止约为 `2026-11-02T20:19:20.240298+08:00` 至 `2026-11-02T20:19:22.215531+08:00`；这是固定偏移换算，不是额外服务器读取；
- runner 返回后先 close，policy 恢复全锁后才读取证据；close 后 policy SHA 为 `a3bee29c8fcc656378fa07a70065c5b89ac0d6881d1bc30311eb7d98a9d564dd`。

## 门禁样本

- 共保留 `1` 个样本，且 `hard_pass=true`；
- 放行样本：`elapsed_seconds=0`、load1 `13.79`、MemAvailable `28,570,848 KiB`、I/O PSI some/full avg60 `0.52/0.30`；
- 固定门槛未放宽；没有等待重采样。

## 逐项验收

- SUMMARY schema/status：`skillformer_scaleout_batch_control_summary_v1 / CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`；
- 唯一步骤 returncode `0`，stderr 计数和文件大小均为 `0 B`；
- stdout 完整，完成标记严格为 `CONTROL_UPLOAD_COMPLETE files=120`；
- `FINAL` 行共 `120` 条、唯一远端路径 `120` 条，无重复；
- 120 条远端路径与 SHA 和固定 manifest 按顺序逐项完全相等；SUMMARY 的 120 条文件记录也与 manifest 一致；
- 每条均明确报告 `mode=400 nlink=1`；
- 私钥路径未记录；未读取 DB、地图、数组、B、mini、`data/h5`、`runtime`、GPU 或 T8 的目录、部署目录、写域和数据根。

## 证据 SHA

- SUMMARY：`5a017a730ac63b5c81fc539c42759c4bb6ceebebb107d00680328a4fda84bc46`；
- stdout：`4ac8b290ab864b487346b644f131b3a9b0dce166394428c0ed9ae42259bbc070`；
- stderr：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`；
- outcome：`305071c741e5fce060aae09b62ed1e38a212e34ceaa91a0faf98a3230a9ccb28`；
- command：`8b40d3b44da21df010207f82b037eff70caeb5032fb91689f405c6c67922f6b6`。

所有固定工程门槛均满足。可以按本次用户批准登记 control-upload PASS；只有登记成功才允许打开 d0b06 batch-extract。
