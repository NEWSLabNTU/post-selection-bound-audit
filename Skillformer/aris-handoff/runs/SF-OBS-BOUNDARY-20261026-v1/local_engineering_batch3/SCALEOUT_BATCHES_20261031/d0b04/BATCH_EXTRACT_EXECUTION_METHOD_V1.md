# d0b04 batch-extract 执行方式记录

- 动作：`batch-extract`，attempt 1；仅运行一次。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'd0b04' 'batch-extract'`。
- 仅该 runner 命令请求了 `sandbox_permissions=require_escalated`；理由限于用户已批准的 d0b04 batch-extract 一次。宿主允许该命令运行；未使用持久前缀授权。
- gate open 审计时刻：`2026-11-02T09:42:30.309234+08:00`；首个 worker SSH 于 `09:43:40.890163+08:00` 启动，末个 worker SSH 于 `10:19:18.774264+08:00` 返回。
- runner exit `0`，stdout 摘要为 `{"accepted": 12, "reason": null, "status": "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED", "unclosed_running_parent": null}`。
- runner 返回后先执行 close；上锁完成时刻为 `2026-11-02T10:19:25.357075+08:00`。close 完成后才开始解读证据。
- close 后 policy SHA-256：`9d2dcd1fbe26678778799d766cbf1b6ee2e703f72b1f964de697fedb2b355f2a`；18 个操作开关全为 false，`execution_forbidden=true`。
- 未重试、未清理、未自动重连、未放宽门槛；单父日志并发为 1。
- 因正式本地验收器出现计划顺序兼容阻塞，未执行 `record-result PASS`。真实 policy 保持 `GATE_CLOSED_RESULT_PENDING / PENDING_EVIDENCE_INTERPRETATION`。
- 占用窗口 `d0b04-hold` 尚未释放。

