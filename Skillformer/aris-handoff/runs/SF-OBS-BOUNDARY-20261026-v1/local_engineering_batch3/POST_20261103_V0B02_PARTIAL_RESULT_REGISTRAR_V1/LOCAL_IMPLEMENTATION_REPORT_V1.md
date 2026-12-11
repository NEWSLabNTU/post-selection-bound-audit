# v0b02 cutoff 部分完成登记器本地实现报告 v1

状态：`LOCAL_TEST_PASS / CLAUDE_REVIEW_REQUIRED / REAL_POLICY_NOT_MODIFIED`。

## 原因

v0b02 固定 validator v4 已确认 5 个已启动父日志全部工程通过、5 个未启动父日志保持 `NOT_STARTED`，但 gate v10 的正常 `record-result PASS` 只接受全批成功状态，拒绝 `STOPPED_AT_START_CUTOFF`。把它登记为 FAILED 会歪曲事实。

## 实现

- `record_partial_cutoff_result_v1.py` 是本地、一次性的严格登记入口；固定加载 gate v10 SHA `be29cc96…5630b`，不修改旧 gate。
- 只接受已全锁、attempt 正在等待解释、summary 为干净 cutoff stop 且无遗留 RUNNING 的 batch-extract。
- 要求固定 validator v4 结果为 `PARTIAL_BATCH_ACCEPTED_PREFIX_VALIDATED_LOCAL_ONLY`，accepted 是严格计划前缀，remaining 是精确后缀；逐父日志 `records + exclusions = extractor_grid`。
- 要求 validation result 明确不授权 loader/下一批、未打开数组、未连接服务器，且 release 尚未由 validator 决定。
- 登记值为 `result_status=PARTIAL_PASS`、`status=RESULT_PARTIAL_PASS_RECORDED`；不把它冒充全批 PASS，也不标成 FAILED。
- 只按键修改目标 policy 条目，核对其他顶层条目逐项相等；完成后仍全锁。工具不连接服务器、不读取数组、不释放 hold。

## 测试

使用真实当前 policy 的副本与真实 v0b02 固定 validator 结果：

- 正例 1：成功登记 PARTIAL_PASS，全部授权开关 false、execution_forbidden=true，非目标条目相等。
- 负例 5：重复登记、错误 validation status、remaining 后缀缺项、grid 等式被破坏、错误授权边界，均 exit 2，不写 audit，policy 副本逐字节不变。
- 测试 exit 0；没有修改真实 policy、没有连接服务器。

真实 policy 当前 SHA `cc92cc6f9579fdcdb8d84fab0bb83ef867a2aca4c9ed27e63d8b8b4c35b533da`，v0b02 batch result 仍为 `PENDING_EVIDENCE_INTERPRETATION`。Claude PASS 前不得对真实 policy 运行本工具，也不得释放 hold。
