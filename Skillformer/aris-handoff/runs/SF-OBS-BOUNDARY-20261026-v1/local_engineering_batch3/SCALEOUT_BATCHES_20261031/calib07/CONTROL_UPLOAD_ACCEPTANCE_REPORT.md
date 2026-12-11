# calib07 control-upload attempt 1 工程验收报告

结论：`PASS`。范围仅为动作一控制文件上传的工程验收；不授权动作二、真实数据读取、重试或其他服务器动作。

## 1. 批准与占用语义

- 用户批准只运行一次 `calib07 control-upload`，绑定请求 v1 SHA `e884bdcd4e151d4b1cf601b6e6e7e5fda86db1362c79a3bf95e5d455ebcad450`；用户已看过资源风险报告 SHA `3546f31654b8977f7e0a8593991a296563a4c18a43a42e6d2468818488233c90`。
- 本批占用事实按本次批准重新记录：另一主线当时没有服务器任务；占用由用户本人担保，另一主线没有自己确认。该表述没有沿用旧批次。
- 从本次占用开始到 calib07 提取结束并按通用请求 v4 第 5 节作出释放判断，用户不给另一主线任何服务器批准行；到时间也不算释放。另一主线下一次 preflight 或 launch 至少在 60 分钟以后。
- VPN 已连接，本机在动作和验收期间保持唤醒。用户接受 `20:30` 最晚开始和 `20:25` 代码截止线；`21:30` 只是 plan 占位，不代表另一主线的真实安排。
- 用户明确要求动作一通过后不释放占用；动作二没有获批。
- gate 使用的批准记录写入后 `12.109` 秒启动 runner，满足 4 分钟启动门槛。

## 2. gate 与执行方式

- open audit SHA `8b2b8dee2fc1a5a9e1736afa521eaf40eadfe160eafd8cb013c50a63e84a4e83`；只打开 control-upload 的固定四个开关。
- 只有 runner 命令使用 `sandbox_permissions=require_escalated`；本地 open/close 没有提权或网络。
- runner 只启动一次并返回 exit 0；没有重试。
- runner 返回后先执行 close，再读取证据。close audit SHA `1fd4e5269b2bf6da6ac61be5b46142110e813048b3747898134f4e4452858630`；close 后 policy SHA `e7f913fb77fbb253522d3d8d17479d00e5e21a611699153b82f5a007aabcf731`，`execution_forbidden=true`，true authorization switches 为空。

## 3. 本机传输证据

- `001_control_upload.command.json`：830 B，SHA `331d91ff95bcb675564749d93c3881d15b94f5b1ffdd757a83e8d0e4705d0168`；`shell=false`。
- `001_control_upload.outcome.json`：809 B，SHA `ff3f97244e574ddd76c2584710bf16b5fa1616955a7fadda0ec6ce4c9ef1499f`；returncode 0、elapsed 2.390 s、`stream_complete=true`、`stream_errors=[]`、`transport_error=null`、stderr 0 B。
- stdout：806 B，SHA `bbc248f9e69aff329370362fb2af364467b5dcdb906a931c9cee9c4d220cb887`。
- stderr：0 B，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。

## 4. 远端脚本回传

stdout 完整记录支持以下核对：

- preflight：load1 `8.79`、MemAvailable `39,113,200 KiB`、I/O PSI some/full avg60 `0.42/0.42`，满足脚本固定的 `24 / 8,388,608 KiB / 10 / 5` 门槛。
- `CONTROL_UPLOAD_PREPARED` 目标是本线 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib07`。
- extraction request：SHA `c25eb24cb8adb7bd15ba914756d13d807ccb956c6ddf9686039117191c5992ed`，mode 400，nlink 1。
- control policy：SHA `7aea2487e894339738f533ee1795aaa0c2080f39dced7494125ce858ea00c9b2`，mode 400，nlink 1。
- worker request：SHA `1218acc2b23a0ebc1382c5641ba3aa4289beb7e84444fe6dc1b35f0dcdef769d`，mode 400，nlink 1。
- 完成行：`CONTROL_UPLOAD_COMPLETE files=3`。

以上是本次已批准上传脚本自身的回读校验；验收阶段没有建立新的服务器连接。

## 5. SUMMARY 与判定

- `SUMMARY.json`：1,491 B，SHA `728506e5dbda57bf55ae0a6d6b0a86dfeabe02f87afa8345a71b12b96ed08a35`。
- schema `skillformer_scaleout_batch_control_summary_v1`；status `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- runner SHA `8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226` 与请求 v1 和实际文件一致。
- `retry_performed=false`、`automatic_cleanup_performed=false`、`private_key_path_recorded=false`。
- SUMMARY 中 3 个远端路径和 SHA 与固定 manifest `493b217bd74c4f4e386b4333a95cac8e579bdf3493e8ddb41db743044adee25d` 完全一致；stdout 又分别确认 mode 400 和 nlink 1。

因此动作一满足通用执行请求 v4 第 4 节的工程 PASS 条件。本文同时作为 gate `record-result` 所需的同一执行者 review response；它不是独立或 cross-family 复审，不增加证据独立性。

## 6. 重批次风险补充与当前边界

- 用户明确确认：提取运行中没有持续 I/O 压力检查，I/O 压力只在开始前检查；本批主要依靠用户担保的独占窗口保护共享磁盘。动作一只上传控制文件，没有发生真实数据提取。
- 本地风险报告给出的未来动作二物理读主规划区间为 `3.69–5.01 GB`。用户转达 Claude 按固定开销估算约 `4.4 GB`；后者明确是推断。若动作二另获批准，验收须把实际物理读与这两种估算并列，不能把 4.4 GB 写成已验证结论。
- 不通知释放；用户担保的占用继续到动作二结束并按通用请求 v4 第 5 节作出释放判断，除非用户另有决定。
- 动作二仍为 `NOT_STARTED` 且未批准。
- 本次没有打开 DB、地图、数组、标签、`data/h5` 或 `runtime`，没有使用 GPU、安装、重试或清理。
