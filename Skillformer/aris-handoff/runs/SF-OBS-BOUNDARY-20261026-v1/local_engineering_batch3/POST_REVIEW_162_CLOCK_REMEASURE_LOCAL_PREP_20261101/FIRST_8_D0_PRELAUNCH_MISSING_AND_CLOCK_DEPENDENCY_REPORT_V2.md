# 首批 8 个 D0：启动前缺项与时钟依赖 v2

状态：`LOCAL_PLANNING_ONLY / FIRST_BATCH_NOT_EXECUTABLE`。本版新增真实 runtime bundle 到
worker SSH 启动边界的本地集成门槛，并补充整批时钟有效期；v1 原样保留。

## 1. 计划边界与首个历史 D0

现有首批规划仍固定 8 个 D0，四城各 2 个；plan spec / validation / estimate SHA 为：

- `1366d1af306b16ee20b7f25b08757487588afef4691ae4fbdc797ef034ae3c36`；
- `a89948404d6393a40cf7a226e950f9da0bf43204125e49da3a240e8438f3becb`；
- `a2f0f484e76fb9f7a211e526b05e0049d3eb9293b44b1e849b2fdbf5402a50c9`。

历史首个 D0 `2021.05.14.00.01.18_veh-30` 继续不在这 8 个父日志中。用户决定：
**不为首批启动先做它的 receipt runner/gate 或 ledger 导入；它排在首批之后。** 它保持
deferred，不得在首批中调度，也不得重复提取。`rcharv4tools02` 的 7 个新工具已完成上传
工程验收；calib04 继续锁定，不进入首批。

## 2. 真正启动前仍须生成或完成

按依赖顺序：

1. **时钟修复包重审与全锁初始化。** Claude 对 runner v2、固定 gate、请求 v3、init v2、
   正式测试和本清单重审 PASS；用户另行决定后，才可把
   `scaleout_clock_remeasure_v1_20261101` 以 init 模式写入真实 policy，所有开关保持 false。
2. **新时钟工程记录。** 在新的用户担保占用窗口内单独批准并执行一次；生成七字段
   `clock_measurement.json`、runner SUMMARY、open/close audit、执行方式和验收报告，并在
   约定复审后登记。记录须满足 `offset - ceil(round_trip) - 30 >= -300`；driver 在每个
   父日志启动前重新检查 `0..86400` 秒年龄，因此整批期间都不能过期。首批极端串行上界
   6 小时 24 分，建议在首批启动前 17 小时内测量。
3. **首批真实 runtime bundle。** 以当时最新 D0 ledger、固定 8 个父日志、已上传
   rchar-v4 工具和新时钟记录生成：batch input/spec、`bundle/plan.json`、
   `bundle/upload_list.json`、8 份 extraction/control/worker request，以及该批
   `control_upload.sh` 和 manifest。当前 ledger 规划 spec/estimate 不能直接执行。
4. **真实 bundle 的本地 SSH-boundary 集成测试。** 使用上一步生成的真实 bundle、真实
   full-batch gate、`scaleout_batch_runner_v2.py`、真实
   `formal_scaleout_driver_v12.run_batch` 和真实 policy 的字节副本；只替换实际 worker SSH
   启动处的 `Popen`，走到 worker SSH 边界。不得替换 gate、runner、`run_batch`、plan
   validator 或时钟验证。测试必须证明真实时钟记录被 `validate_plan` 接受，且在 SSH 前
   没有绕过 policy/SHA/角色/账本/截止线门禁。该测试尚未编写、尚未运行；它是首批启动
   前的必选门槛。
5. **首批具体执行请求和 policy 条目。** 对完整 bundle 及上述集成测试做本地
   validator/参数/SHA 核对，生成版本化执行请求、init JSON 和完全上锁的首批 policy
   条目。请求须列明 8 个父日志、预计物理读 `5,808,724,062 B`、预计 active wall
   `1,142 s`、极端串行上界 `23,040 s`、占用/释放/失败停止规则，以及
   control-upload→验收→batch-extract 的固定顺序。
6. **批准时才生成的记录。** 用户逐字批准、当时另一主线/占用/VPN/唤醒事实、approval
   JSON、open/close audit 和两条 runner 的执行方式记录；这些不能提前伪造。
7. **首批验收与后置抽查。** 固定批次验收器和 ledger 合并路径须绑定真实 bundle SHA。
   首个全量批次完成或异常后仍须跨模型证据抽查；这是后置义务，不是启动前预先生成的
   PASS。

## 3. 哪些文件依赖新时钟记录

### 直接依赖

- 待生成的 batch input/spec：写入时钟记录路径/SHA、offset、真实开始截止线和另一主线
  时间基准；
- `bundle/plan.json`：固定 `clock_offset_measurement`、
  `server_clock_offset_seconds`、`true_start_deadline_utc`、
  `true_next_mainline_action_utc` 和 safety margin；
- 8 份 `worker_request.json`：复制 offset、两条真实时间、clock basis 和 margin，并由
  worker 与 driver 复核同一 cutoff；
- 第 2 节第 4 项的 SSH-boundary 集成测试输入和证据，因为真实 `validate_plan` 必须读取
  这份新时钟记录。

### 传递依赖，须在直接依赖文件生成后定 SHA

- `bundle/upload_list.json`、control manifest 和 `control_upload.sh`；
- 首批 policy init、具体执行请求、未来 approval JSON 和复审请求；
- 验收输入和报告中的 plan/clock 副本、measurement SHA、年龄和公式绑定。

### 不依赖新时钟记录，可继续作为规划输入

- 上述 3 个首批 ledger 规划/估算文件；
- `batch_sources_v2.json`、D0 ledger rev8、冻结父日志表、已存 full-stat/map 报告；
- `rcharv4tools02` 上传验收证据。

若 ledger、工具或冻结输入在 runtime bundle 生成前变化，仍须重新生成并重新绑定；
“不依赖时钟”不等于可以跳过新鲜性或一致性检查。
