# v0b01 control-upload attempt 1 工程验收报告 v1

结论：`PASS`。该结论只覆盖 120 个 V0 控制文件的上传工程验收；不授权或证明 batch-extract、科学结果、GPU、K、A4 或训练。

## 固定绑定与运行

- request / plan / manifest SHA：`df3071e1c1913939239b3fb5de1db069e2d193e624ffd56ba5152c0bac4d335c` / `64b824b36f5a38e659109d35b8e9796d383d2e2b4bfa2a4561223a794410d147` / `d1706898825b56e3e9100577db39c1c2c0a8b5174b70ec016ed40ecaf3695923`。
- runner v4 / gate v10 / Claude review SHA：`a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `a16904b068a54139c719093c684f9097e5b02062c549a97d87b55e58baa285da`。
- approval SHA：`406c78d54c8e00010097ad5b2471b554115af93e89a4584f458f098c4a7853c2`。
- runner 仅运行一次；returncode `0`、`stream_complete=true`、`transport_error=null`，没有重试、自动清理或自动重连。
- SSH 本机时间起止：`2026-11-03T14:13:34.228444+08:00` 至 `2026-11-03T14:16:36.196636+08:00`，墙钟约 `181.968 s`。
- 按固定时钟 offset `-242 s` 推算，服务器时钟起止约为 `2026-11-03T14:09:32.228444+08:00` 至 `2026-11-03T14:12:34.196636+08:00`；这不是额外服务器读取。
- runner 返回后先 close，policy 恢复全锁后才读取证据；close 后 policy SHA 为 `371bd62ce90925a77f5726212febf89f23ae1ec3693eb0b9ef4d060f5d187768`。

## 门禁样本

- 共保留 `7` 个样本；前 6 个 `hard_pass=false`，均如实保留。
- 放行样本（index 7，elapsed 180 s）：load1 `23.58`、MemAvailable `48,799,584 KiB`、I/O PSI some/full avg60 `2.80/1.90`，`hard_pass=true`。
- 固定硬门槛未放宽；等待后才首次写入。

## 逐项验收

- SUMMARY schema/status：`skillformer_scaleout_batch_control_summary_v1 / CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- 唯一步骤 returncode `0`；stderr 计数与文件大小均为 `0 B`。
- stdout 完整，完成标记严格为 `CONTROL_UPLOAD_COMPLETE files=120`，且仅出现一次。
- `FINAL` 行 `120` 条，唯一远端路径 `120` 条，无重复。
- 120 条路径和 SHA 与固定 manifest 按顺序逐项完全相等；SUMMARY 文件记录也与 manifest 完全相等。
- 每条均报告 `mode=400 nlink=1`。
- 私钥路径未记录；未读取 DB、地图、数组、B、mini、`data/h5`、`runtime`、GPU 或另一主线路径。

## 证据 SHA

- SUMMARY：`834558f3b2e6f2d98372144d830c2d5b8d7790048adb0699183061aee0628c02`。
- stdout：`20cd75882fe982155f29fc2669581431124b45b57e5d73bf2d8cd29f48794b45`。
- stderr：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- outcome：`2187174b9db13f62b9dca8bf770eab38b36e994d2585d4894bf90b060a70efde`。
- command：`7a2165e92d6f67369ae0a131009372aa31680d14ab51ab2389663757faa07763`。

全部固定工程门槛满足，可以登记 control-upload PASS；登记成功后才允许进入 batch-extract 的 VPN 检查和 open。
