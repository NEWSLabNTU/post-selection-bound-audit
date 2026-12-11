# calib06 control-upload attempt 1 工程验收报告

结论：`PASS`。范围仅为动作一控制文件上传的工程验收；不授权动作二、真实数据读取、重试或其他服务器动作。

## 1. 批准与占用语义

- 用户批准只运行一次 `calib06 control-upload`，绑定请求 v1 SHA `fcd8c5fff3f0a7dacf9d491a59af46db2a4e7f265b9ef68bf09b3a841dd8963c`。
- 本批占用事实按本次批准重新记录：另一主线当时没有服务器任务；占用由用户本人担保，另一主线没有自己确认。该表述没有沿用旧批次。
- 从本次占用开始到 calib06 提取结束并按通用请求 v4 第 5 节作出释放判断，用户不给另一主线任何服务器批准行；到时间也不算释放。另一主线下一次 preflight 或 launch 至少在 60 分钟以后。
- VPN 已连接，本机在动作和验收期间保持唤醒。用户接受 `20:30` 最晚开始和 `20:25` 代码截止线；`21:30` 只是 plan 占位，不代表另一主线的真实安排。
- 用户明确要求动作一通过后不释放占用；动作二没有获批。
- 批准记录写入后 `17.902` 秒启动 runner，满足 4 分钟启动门槛。

## 2. gate 与执行方式

- open audit SHA `8c15c5a0c959e91b01e5c0d15f73c76459233516e26c5fb72e47476e8b8d9cd7`；只打开 control-upload 的固定四个开关。
- 只有 runner 命令使用 `sandbox_permissions=require_escalated`；本地 open/close 没有提权或网络。
- runner 只启动一次并返回 exit 0；没有重试。
- runner 返回后先执行 close，再读取证据。close audit SHA `478095557410a40052df6f954c5b023e830635985722ab5f4ebf2289e0978876`；close 后 policy SHA `3283bf23db0a0c9b97009193c3effc2997eb132a665851bfbfc06e19b096da96`，`execution_forbidden=true`，true authorization switches 为空。

## 3. 本机传输证据

- `001_control_upload.command.json`：830 B，SHA `e35d7ce1319eda41bebeaab92713de9227f9928c553d8c8da0fcd24f07716d20`；`shell=false`。
- `001_control_upload.outcome.json`：811 B，SHA `67ef3f1993f4071487b563a6841c3ab14bdee744e58193501e4abbf3b59a8b18`；returncode 0、elapsed 0.828 s、`stream_complete=true`、`stream_errors=[]`、`transport_error=null`、stderr 0 B。
- stdout：807 B，SHA `e8f6062c6d10dfc41f8cb86a39539113602a82b475003a65209d943f7703423b`。
- stderr：0 B，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。

## 4. 远端脚本回传

stdout 完整记录支持以下核对：

- preflight：load1 `10.17`、MemAvailable `39,928,252 KiB`、IO PSI some/full avg60 `0.03/0.03`，满足脚本固定的 `24 / 8,388,608 KiB / 10 / 5` 门槛。
- `CONTROL_UPLOAD_PREPARED` 目标是本线 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib06`。
- extraction request：SHA `4bddebe933bc8b8f3d587eedadb53134e4f4b462ae0998a1bd88cf0f982ef323`，mode 400，nlink 1。
- control policy：SHA `51a5dfadebffdb99ce5026e7f98a061a88ea6074661d769ab7cb9584a5856a96`，mode 400，nlink 1。
- worker request：SHA `5a5b072d9b3b9e144a7e63e80654274437cbfa6f1a2b2bdf733425c548a98bbb`，mode 400，nlink 1。
- 完成行：`CONTROL_UPLOAD_COMPLETE files=3`。

以上是本次已批准上传脚本自身的回读校验；验收阶段没有建立新的服务器连接。

## 5. SUMMARY 与判定

- `SUMMARY.json`：1,493 B，SHA `93c974357e5e221e46d0d130bc7e6a215eefd365731615e506e672e0113940ff`。
- schema `skillformer_scaleout_batch_control_summary_v1`；status `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- runner SHA `8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226` 与请求 v1 和实际文件一致。
- `retry_performed=false`、`automatic_cleanup_performed=false`、`private_key_path_recorded=false`。
- SUMMARY 中 3 个远端路径和 SHA 与固定 manifest `0a39ef569f2924bb9f3f0b47179629d2a0adfae5c76c7358a6f179dae5e41907` 完全一致；stdout 又分别确认 mode 400 和 nlink 1。

因此动作一满足通用执行请求 v4 第 4 节的工程 PASS 条件。本文同时作为 gate `record-result` 所需的同一执行者 review response；它不是独立或 cross-family 复审，不增加证据独立性。

## 6. rchar 估算记录与当前边界

- 原请求约 `0.72` 是 Pittsburgh 两点外推，没有覆盖新加坡地图。
- 用户转达 Claude 按新加坡同地图 veh-50 重估为 `0.81–0.87`，并认为其更可信；执行者没有独立复算。两者都只是外推，不是安全保证，不修改现行公式或硬上限。
- 动作一不读取 DB 或地图，因此没有实际 rchar 比例；若动作二以后另获批准，工程验收须把实际比例与约 `0.72`、`0.81–0.87` 并列报告。
- 不通知释放；用户担保的占用继续到动作二结束并按 v4 第 5 节作出释放判断，除非用户另有决定。
- 动作二仍为 `NOT_STARTED` 且未批准。
- 本次没有打开 DB、地图、数组、标签、`data/h5` 或 `runtime`，没有使用 GPU、安装、重试或清理。
