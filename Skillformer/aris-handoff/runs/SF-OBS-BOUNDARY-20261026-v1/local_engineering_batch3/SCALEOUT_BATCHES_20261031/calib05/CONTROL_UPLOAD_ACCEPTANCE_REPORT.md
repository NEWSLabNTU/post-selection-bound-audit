# calib05 control-upload attempt 1 工程验收报告

结论：`PASS`。范围仅为动作一控制文件上传的工程验收；不授权动作二、真实数据读取、重试或其他服务器动作。

## 1. 批准与占用语义

- 用户批准只运行一次 `calib05 control-upload`，绑定请求 v1 SHA `5cb969efa478960ba69902abdecab69c19087f3c98555be882dd523a72b1b089`。
- 本批占用事实按本次批准重新记录：另一主线当时没有服务器任务；占用由用户本人担保，另一主线没有自己确认。该表述没有沿用旧批次。
- 从本次占用开始到 calib05 提取结束并按通用请求 v4 第 5 节作出释放判断，用户不给另一主线任何服务器批准行；到时间也不算释放。另一主线下一次 preflight 或 launch 至少在 60 分钟以后。
- VPN 已连接，本机在动作和验收期间保持唤醒。用户接受 `20:30` 最晚开始和 `20:25` 代码截止线；`21:30` 只是 plan 占位，不代表另一主线的真实安排。
- 用户明确要求动作一通过后不释放占用；动作二没有获批。
- 批准记录写入后 16.499 秒启动 runner，满足 4 分钟启动门槛。

## 2. gate 与执行方式

- open audit SHA `6ccbd8987cc5d04f9b859926768f3dc26326ad8efdb41a9ddda10dba52239f93`；只打开 control-upload 的固定开关。
- 只有 runner 命令使用 `sandbox_permissions=require_escalated`；本地 open/close 没有提权或网络。
- runner 只启动一次并返回 exit 0；没有重试。
- runner 返回后先执行 close，再读取证据。close audit SHA `832db7e648dcf533bad315ab098fc758d1f79fcd538dd11841d153b75931c2bd`；close 后 policy SHA `b347b6c699b277e3c7bc48cb90cf6c0f7a65d3876f4f3913c54b70f0757bebeb`，`execution_forbidden=true`，true authorization switches 为空。

## 3. 本机传输证据

- `001_control_upload.command.json`：830 B，SHA `51d84a8628c4096e5f5d7c1c9faccbbcdec2e8f320c5fda7f3e0fb52297d2f84`；`shell=false`。
- `001_control_upload.outcome.json`：811 B，SHA `42a1f3c0865a193a2184e3d9a3e9e296cfdad5bd968c6e521f44c8b564a40907`；returncode 0、elapsed 0.781 s、`stream_complete=true`、`stream_errors=[]`、`transport_error=null`、stderr 0 B。
- stdout：806 B，SHA `740979f5ec62779268ca4f9d0b6c1ab83daa646f11336c09b08c9169ff905fc0`。
- stderr：0 B，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。

## 4. 远端脚本回传

stdout 完整记录支持以下核对：

- preflight：load1 `5.74`、MemAvailable `38,672,888 KiB`、IO PSI some/full avg60 `0.14/0.13`，满足脚本固定的 `24 / 8,388,608 KiB / 10 / 5` 门槛。
- `CONTROL_UPLOAD_PREPARED` 目标是本线 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib05`。
- extraction request：SHA `2ff2561c3acf772a6e44f439f6bb08e0efddd53510e1111e6e0d9ca657d9113a`，mode 400，nlink 1。
- control policy：SHA `f4f33e68ecac6389d3a4e8740fddaae7fdf94cbeb1468dd09cc763e1fdb3e67b`，mode 400，nlink 1。
- worker request：SHA `b207ece33840abf5970652defeef120eda4e7de8845eb7e5faa4c2d6d4c0988b`，mode 400，nlink 1。
- 完成行：`CONTROL_UPLOAD_COMPLETE files=3`。

以上是本次已批准上传脚本自身的回读校验；验收阶段没有建立新的服务器连接。

## 5. SUMMARY 与判定

- `SUMMARY.json`：1,493 B，SHA `b6f45d4a9fb649aea7a860a1a33d90745bac00b31ac1c66abd14199f1108c8da`。
- schema `skillformer_scaleout_batch_control_summary_v1`；status `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- runner SHA `8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226` 与请求 v1 和实际文件一致。
- `retry_performed=false`、`automatic_cleanup_performed=false`、`private_key_path_recorded=false`。
- SUMMARY 中 3 个远端路径和 SHA 与固定 manifest `db580fcde7189cfb7d90bd48092e11d013f0e69d42ea68298811a40a7592ff0f` 完全一致；stdout 又分别确认 mode 400 和 nlink 1。

因此动作一满足通用执行请求 v4 第 4 节的工程 PASS 条件。本文同时作为 gate `record-result` 所需的同一执行者 review response；它不是独立或 cross-family 复审，不增加证据独立性。

## 6. 当前边界

- 不通知释放；用户担保的占用继续到动作二结束并按 v4 第 5 节作出释放判断，除非用户另有决定。
- 动作二仍为 `NOT_STARTED` 且未批准。
- 本次没有打开 DB、地图、数组、标签、`data/h5` 或 `runtime`，没有使用 GPU、安装、重试或清理。
