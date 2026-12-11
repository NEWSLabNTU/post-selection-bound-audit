# 第一个真实 A 批次：本地合成覆盖补强结果

状态：`BLOCKED_IMPLEMENTATION_ISSUE_CONFIRMED_BY_SYNTHETIC_TEST`

范围严格限于用户批准的本地补强：只新增测试文件、只用合成对象，不改实现、不连接服务器、不读真实数据或 mini、不打开数组、不使用 GPU。

## 被测文件与证据

- 新增测试：`aris-handoff/tools/test_first_real_a_chain_coverage_v1.py`
  - SHA-256：`95d04c9de16d2f4495c5ab814f5ade5ebb89abddd23be6dd46b2176264e12c09`
- 生产入口：`formal_nuplan_source_v3.NuPlanInputs.timeline()` 与 `formal_nuplan_source_v3.NuPlanTargets`
- Attempt 1：WSL 在启动层以 `Wsl/E_ACCESSDENIED` 被沙箱拒绝，测试没有开始；证据目录原样保留为空。
- Attempt 2：提升后 WSL 中真实执行两项 unittest；`stderr.log` SHA-256 为 `d3253e6134b3136b5b4d549f1b5c4bfefcca68b371393d062a03100056ef315a`，`stdout.log` 为空文件（SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`）。
- Attempt 2 的 `exit_code.txt` 只有换行（SHA-256 `01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b`），原因是外层封套的变量/引号错误，因此该文件不是有效退出码证据。宿主侧 WSL 进程实际返回非零，且完整 unittest stderr 明确给出 `FAILED (failures=1)`；不把封套写成 PASS，也不据此重跑。

## 结果

1. `test_a_cannot_construct_the_production_target_capability`：PASS。生产 `NuPlanTargets` 拒绝 role A，说明独立的未来坐标/目标能力没有为 A 构造。
2. `test_a_whole_parent_timeline_does_not_preload_pose_timestamps`：FAIL。测试把合成 SQLite 的未来位姿时间戳入口改成一旦调用就报错；真实 `NuPlanInputs.timeline()` 在选择 anchor/history 之前执行整父日志 `lidar_pc JOIN ego_pose` 并读取 `ep.timestamp`，立即触发该替身。

这与静态核对一致：当前实现会为 A 预读整条父日志的 pose timestamp 元数据。测试没有显示读取了未来位姿坐标、朝向或 xy target，但已违反当前决定中“不提前读 A 的未来或未来位姿时间戳”的明确限制。

## 覆盖边界与停止原因

- 本轮确实调用了生产 source v3 的 A timeline 和生产 target capability 门禁；SQLite 是合成的 fail-closed 对象。
- 因为最靠前的生产 source 边界已经触发实现问题，按用户止损要求立即停止，没有继续拼接 driver、worker、extractor v5、receipt v3 的整链，也没有用替身把部分覆盖冒充完整覆盖。
- 这是一项运行前的实现门禁失败；没有创建或执行真实 A 批次，不能写成已发生真实 A 未来读取。
- 实现文件均未修改。下一步仅提交 Claude 一轮跨模型只读复审；若确认 BLOCK，则回来请求用户决定，不自行修复。
