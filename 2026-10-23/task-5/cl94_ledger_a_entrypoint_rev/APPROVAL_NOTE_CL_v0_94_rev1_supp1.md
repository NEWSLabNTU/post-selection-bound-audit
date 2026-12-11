# APPROVAL NOTE — CL v0.94 rev1 补充裁定 1

- 记录时间：2026-10-31 15:16（Asia/Shanghai），用户消息原文如下，逐字保存。
- 本附言并入已批准的 CL94 本地补充修订（rev1），优先级：本附言 > APPROVAL_NOTE_CL_v0_94_rev1.md > 提示。
- 绑定：
  - APPROVAL_NOTE_CL_v0_94_rev1.md `e96e6304b5335a3d065cf2eac3bec745bc47816f3c16922503bf389cdbce8fe5`
  - PROMPT_CL_v0_94_rev1_local.md `a25802a8a848aabe2f54023293f57d905d95e3eec7a9bb97675b91bbcd7a738c`
  - 账本 task_D_batch6_index_gate_native_v0_4\package\C\cross_stage_ledger.py `81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f`
- 被本附言取代的提示文字：§1「（用户确认后执行）」的三点按下文第 1 项执行；§2「其他流程不改……除非用户另有补充裁定」改为按下文第 3 项执行；§3「（用户确认后执行）」的四态按下文第 2 项执行。

## 用户原文（逐字）

同意这三项，并入已批准的 CL94 本地补充修订即可，不另开任务、不再单独等提示审批。 具体以以下文字为准：
1. 迁移失败与恢复。
迁移本身仍用单事务，失败先由事务回滚。只有需要从备份恢复时，才核对当前逻辑状态与备份：除已登记的迁移变更外，任何业务记录、计费或身份变化都必须阻断整库恢复。
核对和恢复全过程保持服务停止、无客户端及并发写，不能“比对完再放开写入”。L1／L3 的新文件用新路径，旧文件保留。这里批准的是本地实现和测试，不是现在恢复生产库。
2. 接受进程四态，但沿用绑定后端的身份判据。
四态必须针对已绑定的 PID／start identity，在同一可比较的 boot／PID 命名空间中解释。只有确认不存在或确认启动身份不同，才能据此认定原进程已退出；权限拒绝、读取失败、身份不可比较都归未知，拒绝关闭。
原进程退出并不替代账本接口已有的其他退出证明、产物引用和结算检查。不要把这四行扩成一套新的进程识别系统。
实际字节超出预占、hold 被拒时，保留原未结状态，记录拒绝原因后停，不调用 extend，也不继续下一段。HOLD_REFUSED 是工具结果，不能写成账本已经成功转成 HELD。
3. 同意把环境拒绝规则扩展到所有进入真实 runtime 的运行分支。
训练、续跑、固定短段及相关运行时测试，都使用同一套已定义的 conflicts／missing／非预期提前导入检查；命中就保留诊断、非零退出，并在预占、建立训练输出根及训练开始前停止。不能依赖此前 T1 通过。
纯逻辑测试仍可使用替身，不要求为它导入服务器环境；也不能据此声称真实环境已验证。这次只统一执行既有规则，不新增版本兼容性规则或研究任务。
把这些要求和相应反例合并进 rev1，一次交付后停。其余范围和服务器操作禁令不变。

## 审查方核对（不改变上文，仅供执行方定位）

- [已核] 账本 `close_held`（第 489–560 行）：`_proc_start_ticks`（第 122–128 行）在 PermissionError / OSError 时返回 None；第 513 行只在 `observed_start == worker_start_ticks` 时拒绝，因此**读不出会被后端记为 `PID_START_IDENTITY_EXITED`**。按上文第 2 项，「读不出 → 未知 → 拒绝」须由结算入口在调用 `close_held` 之前判定；不得修改账本。
- [已核] `close_held` 不传 PID 时走 `LEGACY_UNBOUND_PATH_QUIESCENCE`（第 524 行）；结算入口须始终显式传 PID 与 start identity，不得落入该模式。
- [已核] `_processes_referencing`（第 131–176 行）对读不出的进程静默跳过（docstring：「any unreadable live process is harmless」）。这是后端已有的其他退出证明，按上文第 2 项不扩展，只在报告中披露。
- [已核] 实际 > 预占时 `close_held` 抛 `ExtensionRequired`（第 541–542 行），状态仍为 HELD；`hold` 同类情况被拒时仍为 ACTIVE。
- [已核] 入口 `entry_ledger.py` 第 157 行只记录 `worker_pid`、`worker_start_ticks`，没有记录 boot 或 PID 命名空间身份。
