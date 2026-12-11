# 首批 8 个 D0：启动前缺项与时钟依赖

状态：`LOCAL_PLANNING_ONLY / FIRST_BATCH_NOT_EXECUTABLE`。

## 1. 计划边界与首个历史 D0

现有首批规划仍固定 8 个 D0，四城各 2 个；plan spec / validation / estimate SHA 为：

- `1366d1af306b16ee20b7f25b08757487588afef4691ae4fbdc797ef034ae3c36`；
- `a89948404d6393a40cf7a226e950f9da0bf43204125e49da3a240e8438f3becb`；
- `a2f0f484e76fb9f7a211e526b05e0049d3eb9293b44b1e849b2fdbf5402a50c9`。

历史首个 D0 `2021.05.14.00.01.18_veh-30` 继续不在这 8 个父日志中。用户本轮决定：
**不再为首批启动先做它的 receipt runner/gate 或 ledger 导入；它排在首批之后。** 因此，
旧缺项报告中“首个 D0 导入后才能启动首批、并须按新 ledger head 重建”的文字被本决定
取代。它仍保持 deferred，不得在首批中调度，也不得重复提取。

`rcharv4tools02` 的 7 个新工具已完成上传工程验收，因此“新工具尚未上传”也不再是缺项。
calib04 继续锁定，不进入首批。

## 2. 真正启动前仍须生成或完成

按依赖顺序：

1. **时钟本地包复审与全锁初始化。** Claude 对新 runner/gate/request/test 作有限核对并
   PASS；用户另行决定后，才可把 `scaleout_clock_remeasure_v1_20261101` 以 init 模式写入
   真实 policy，且所有开关必须保持 false。
2. **新时钟工程记录。** 在新的用户担保占用窗口内，单独批准并执行一次时钟动作；生成
   `clock_measurement.json`、runner SUMMARY、open/close audit、执行方式和验收报告，并在
   约定复审后登记结果。新记录必须满足
   `offset - ceil(round_trip) - 30 >= -300` 且使用时年龄不超过 24 小时。
3. **首批真实 runtime bundle。** 以当时最新 D0 ledger（当前 rev8）、固定 8 个父日志、
   已上传 rchar-v4 工具和新时钟记录生成：
   - batch input/spec；
   - `bundle/plan.json` 与 `bundle/upload_list.json`；
   - 8 份 `extraction_request.json`、8 份 `control_policy.json`、8 份
     `worker_request.json`；
   - 该批的 `control_upload.sh` 和 `control_upload_manifest.json`。
   当前 ledger 规划 spec/estimate 不是 runtime bundle，不能直接交给 runner。
4. **首批具体执行请求和 policy 条目。** 对完整 bundle 做本地 validator/参数/SHA 核对，
   生成版本化执行请求、init JSON 和完全上锁的首批 policy 条目。请求须列明 8 个父日志、
   预计物理读 `5,808,724,062 B`、预计 active wall `1,142 s`、极端串行上界
   `23,040 s`、占用/释放/失败停止规则，以及 control-upload→验收→batch-extract 的固定
   顺序。具体条目仍须复审和用户批准，不能因工具代码已 PASS 而省略。
5. **批准时才生成的记录。** 用户逐字批准、当时另一主线/占用/VPN/唤醒事实、approval
   JSON、open/close audit 和两条 runner 的执行方式记录；这些不能提前伪造。
6. **首批验收与后置抽查。** 固定批次验收器及 ledger 合并路径已通过代码复审，但要在
   真实 bundle 中绑定确切 SHA。首个全量批次完成或异常后仍须做跨模型证据抽查；这是
   后置义务，不是启动前可以预先生成的 PASS。

## 3. 哪些文件依赖新时钟记录

### 直接依赖

- 待生成的 batch input/spec：写入时钟记录路径/SHA、offset、真实开始截止线和另一主线
  时间基准；
- `bundle/plan.json`：直接固定 `clock_offset_measurement`、
  `server_clock_offset_seconds`、`true_start_deadline_utc`、
  `true_next_mainline_action_utc` 和 safety margin；
- 8 份 `worker_request.json`：复制 offset、两条真实时间、clock basis 和 margin；worker
  用它们和 driver 传入的 clock-binding SHA 复核同一 cutoff。

### 传递依赖，必须在直接依赖文件生成后再定 SHA

- `bundle/upload_list.json`、`control_upload_manifest.json` 和 `control_upload.sh`：固定
  bundle 文件集合、路径和 SHA；
- 首批 policy init、具体执行请求和未来 approval JSON：固定 plan、runner、请求、manifest
  及复审回复 SHA；
- 验收输入和报告：必须核对运行使用的 plan/clock 副本、measurement SHA、年龄和公式。

### 不依赖新时钟记录，可继续作为本地规划输入

- 上述 3 个首批 ledger 规划/估算文件；
- `batch_sources_v2.json`、D0 ledger rev8、冻结父日志表、已存 full-stat/map 报告；
- `rcharv4tools02` 上传验收证据。

不过，只要 ledger、工具或冻结输入在真实 bundle 生成前变化，仍须重新生成并重新绑定；
“不依赖时钟”不等于可以跳过新鲜性或一致性检查。

