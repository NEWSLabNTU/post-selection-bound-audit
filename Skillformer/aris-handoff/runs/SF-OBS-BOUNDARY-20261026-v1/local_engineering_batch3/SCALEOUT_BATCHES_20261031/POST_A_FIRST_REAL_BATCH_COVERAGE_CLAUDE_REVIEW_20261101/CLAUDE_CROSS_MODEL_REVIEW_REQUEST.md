# Claude 跨模型只读复审请求：第一个真实 A 批次覆盖门禁

## 角色与限制

你是独立审查者，只做一轮只读复审。请不要修改代码、运行服务器动作、读取真实数据/mini/数组或提出绕过门禁的执行方案。请在回复中如实写出：模型身份（若界面可见）、当前会话是否 fresh；若无法确定，写未知。

用户已固定的规则是：role A 不得提前读取未来或未来位姿时间戳，不得构造未来位姿坐标/目标；测试若查出实现问题就停止并询问用户，不自行修复。

## 审查输入

1. 新增测试（唯一代码变更，仅测试）：
   `D:\Codex\Skillformer\aris-handoff\tools\test_first_real_a_chain_coverage_v1.py`
   SHA-256 `95d04c9de16d2f4495c5ab814f5ade5ebb89abddd23be6dd46b2176264e12c09`
2. 生产 source：
   `D:\Codex\Skillformer\aris-handoff\tools\formal_nuplan_source_v3.py`
3. 生产 extractor：
   `D:\Codex\Skillformer\aris-handoff\tools\formal_data_extract_v5.py`
4. 决定/问题记录：
   `D:\Codex\Skillformer\aris-handoff\AMENDMENT_REQUEST.md` 末尾“严重待决：A input-only 生产 timeline 会预读未来 pose timestamp”。
5. 测试结果报告：
   `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\SCALEOUT_BATCHES_20261031\A_FIRST_REAL_BATCH_COVERAGE_TEST_RESULT_20261101.md`
6. 原始 stderr：
   `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\SCALEOUT_BATCHES_20261031\A_FIRST_REAL_BATCH_COVERAGE_TEST_ATTEMPT2\stderr.log`

## 已知证据（请独立核对，不要只接受作者结论）

- 两项 unittest 中，A target capability 门禁 PASS。
- A timeline fail-closed 测试 FAIL：生产 `NuPlanInputs.timeline()` 在 anchor/history 选择之前触发了对 `ep.timestamp` 的整父日志查询。
- `exit_code.txt` 因外层封套错误无效；但宿主 WSL 返回非零，unittest stderr 完整且明确为 `FAILED (failures=1)`。这应作为证据局限披露，不能冒充完整封套 PASS。
- 尚未运行真实 A、未读取数组、未修改实现；driver→worker→extractor→receipt 全链因最前端实现问题而停止，不能称为完整覆盖。

## 请回答

请输出 `PASS` 或 `BLOCK`，并按 BLOCKING / NON-BLOCKING / SCOPE LIMITS 分类：

1. 该合成测试是否有效地证明当前生产 A timeline 会在 anchor/history 选择前读取整父日志的 pose timestamp？
2. 这是否与已固定的“不提前读 A 的未来或未来位姿时间戳”直接冲突，从而阻断首个真实 A 批次？
3. 现有证据是否仍支持较窄结论：A 没有构造 `NuPlanTargets`，本轮没有证明读取未来坐标/朝向或 xy target？
4. 测试本身是否存在会推翻上述结论的缺陷？
5. 在不改实现的前提下，能否继续准备或执行真实 A 批次？

请不要把部分测试写成 driver/worker/extractor/receipt 完整链已覆盖；也不要把代码风险写成真实数据事件已经发生。
