# calib03 control-upload attempt 1 工程验收报告

结论：`PASS`。范围仅为动作一控制文件上传的工程验收；不授权动作二、真实数据读取、重试或其他服务器动作。

## 1. 批准与占用语义

- 用户批准只运行一次 `calib03 control-upload`，绑定请求 v2 SHA `c070d2186aa6f74cf4c461b82e01d7dd6390649cb428e1ada996fd07a8784523`。
- HOLD_TEXT SHA `441de51dcfbb81ff70f934629920986d8f85ce563b258b30619bcdcb1f62de4e`；占用由用户本人担保，另一主线未自行确认。
- 用户确认另一主线当时无服务器任务，距下一次 preflight/launch 至少 60 分钟；VPN 已连接，本机保持唤醒。
- `21:30` 仅为 plan 占位，不记为另一主线真实安排；用户接受的是 `20:30` 最晚开始、`20:25` 代码截止线和个人担保。
- 用户明确要求动作一通过后不通知释放；占用继续到动作二结束或停止，除非用户另行决定。

## 2. gate 与执行方式

- open audit SHA `c81c5807002f90b636927d87546ff734fd30aaa115f270b3e0ef1854eed4a0b4`；只打开 control-upload 的四个固定开关，其他 50 个 policy 条目相等。
- 只有 runner 命令使用 `sandbox_permissions=require_escalated`；本地 open/close 没有提权或网络。
- runner 进程实际启动并返回 exit 0。宿主允许命令执行；是否向用户显示了单独的宿主确认界面，执行者无法确定。
- runner 返回后先执行 close，再读取证据。close audit SHA `6e3f3c90735da39af0a7c53db28873408820560ccbcd202e5ddc47cf005803fd`；close 后 policy SHA `72e1fc1498d3a43edc7117dccad38492dc7da0bf2b14f94f7bbaa54bca7587f0`，`execution_forbidden=true`，true authorization switches 为空。

## 3. 本机传输证据

- `001_control_upload.command.json` SHA `f936daab0399573225f475d96dfa306cd4a5ba7301204264d11fe7a93f7d7858`：`shell=false`，固定 Windows OpenSSH，payload 20,559 B，本机上限 120 s。
- `001_control_upload.outcome.json` SHA `aba8e1e819bec764d7564ad1f2250f4101a3dcad61f9550083d916d76995b1cb`：returncode 0，elapsed 0.844 s，`stream_complete=true`，`stream_errors=[]`，`transport_error=null`，stderr 0 B。
- stdout SHA `238a5a56452389dfd61e30d582d477795696d71fdeb3ef1908459c9499386348`；stderr 为空，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。

## 4. 远端脚本回传

stdout 完整记录：

- preflight：load1 `7.47`、MemAvailable `39,548,840 KiB`、IO PSI some/full avg60 均为 `0.14`；全部满足 24 / 8 GiB / 10 / 5 的硬门槛。
- `CONTROL_UPLOAD_PREPARED` 的目标为本线 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib03`。
- extraction request：SHA `74ea903d1ac30546fdfb907fd500109b09b098a894cebfde9893b4cf0ecaca01`，mode 400，nlink 1。
- control policy：SHA `c98c21cc154cd475e63cc171b145d5fa06b783289ef26956ed44149cb7061f5c`，mode 400，nlink 1。
- worker request：SHA `b0eefcdc701301ad71c557132ef36676c631465d21ec1b3e9231b2d01625068c`，mode 400，nlink 1。
- 完成行：`CONTROL_UPLOAD_COMPLETE files=3`。

这些是本次已批准上传脚本自身的回读校验结果；验收阶段没有建立新的服务器连接。

## 5. SUMMARY 与判定

- `SUMMARY.json` SHA `7ff2b5bc351a3968c0ed1efd1924da55897b61e9f4941624d90c7594b3471dc6`。
- schema `skillformer_scaleout_batch_control_summary_v1`；status `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- runner SHA 与批准值一致；`retry_performed=false`、`automatic_cleanup_performed=false`、`private_key_path_recorded=false`。
- SUMMARY 列出的 3 个远端路径和 SHA 与固定 manifest 完全一致。

因此动作一满足执行请求 v4 的工程 PASS 条件。本文既是执行者验收报告，也是 gate `record-result` 所需的同一执行者 review response；它不是独立或 cross-family 复审，不增加证据独立性。

## 6. 当前边界

- 不通知释放；用户担保的占用继续。
- 动作二仍为 `NOT_STARTED` 且未批准。
- 本次没有打开 DB、地图、数组、标签、`data/h5` 或 `runtime`，没有 GPU、安装或重试。
