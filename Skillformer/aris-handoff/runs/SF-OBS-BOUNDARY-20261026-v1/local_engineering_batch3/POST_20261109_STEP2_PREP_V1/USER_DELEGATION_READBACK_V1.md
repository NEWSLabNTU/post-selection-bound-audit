# 用户委托：停止 D0 预热进程与随后的 readback（v1）

## 用户原话

- **2026-11-09 约 22:35（本地），Claude Code 会话：** "停掉 D0 预热进程和随后的 readback你来替我批准即可，按照你的建议。"
- **之前一条（约 22:20）：** "好的，VPN保持连接，交给你了"。

"按照你的建议"指 Claude 在同一会话里给出的执行顺序，也就是 `READBACK_CHECKLIST_V7.md`（SHA `81a74ecc…14c9`）。该清单是本记录的依据，以原文为准；下面只写这次委托覆盖什么、不覆盖什么、怎么执行。

## 覆盖的范围

只在批次 `a4_diagb_task_1109` 结束后执行。结束的判断标准是：`batch_state.json` 中没有 PENDING 和 RUNNING，或者窗口已经结束并写出了 `batch_result.json`；同时探测中看不到我们的 watchdog、supervisor、调度器和 run-one。

按清单顺序执行：
- 第 0 步：确认批次已经结束。
- 第 1 步：用 `warm_stop_v7.py stop w0658 <新的探测>` 停止 D0 预热进程，然后另做一次独立探测确认。
- 第 2 步：开一个新的时钟条目，重测时钟。
- 第 3 步：做 readback 专用的前提检查，包括新的 VPN 证据和新的探测。
- 第 4 步：执行器 v13 的 readback。
- 第 5 步中只做机械部分：
  - 读取 `verified.selection`；
  - 运行 `compute_u_v2.py` 和估算工具 v4；
  - 写记录。

## 不覆盖的范围（仍需用户决定）

- final U 的冻结，以及 stage-2 预算的确认。
- 对 UNDEFINED 比值的逐项裁定；`U_UNDETERMINED` 之后怎么走。
- 预注册的写入、正式网格和批次 E 的启动、test unlock。
- 任何针对另一主线的动作。底线不变：不 kill，也不中断另一主线的任何进程。
- 任何重试。

## 时钟审批中"用户确认"字段的填法

这些字段由 Claude 依据本次委托和当时核实的事实填写。审批文本会写明这一点，不写成用户当时又确认了一次。

- **`local_awake`：** 本会话正在本机运行，这就说明本机醒着。
- **`vpn_connected`：** 依据清单前提 2 的 VPN 记录。
- **另一主线是否在运行：** 依据当时的探测结果。
- **另一主线下一次 preflight 或 launch 至少在多少分钟之后：**
  - 引用已绑定的 `BINDINGS_V1/QUIET_CONFIRMATION.json`（SHA `62261237…38e2`）。用户原话为"至少4天"，窗口从 2026-11-08T10:15Z 起，共 5,760 分钟，到 2026-11-12T10:15Z 结束。
  - 填的是当时剩余的分钟数。剩余不足 60 分钟时停下，交给用户。
- **occupancy_hold、共存决定和另一主线的回复：** 沿用 `rb1108a` 绑定的记录。同时引用用户 2026-11-09 的底线原话："后续所有的任务只要不kill另一主线的进程就行"。

## 停下的条件

出现下面任何一种情况：立即停下，不重试，不清理，保留现场，通知用户。

- 探测中有不认识、也不属于另一主线的同账号进程。
- VPN 重连一次后仍然断开（重连只在两个动作之间进行）。
- `warm_stop_v7` 没有得到 `STOPPED_AND_RESCAN_EMPTY`。例如出现 `STOP_HALTED_*`、`MEMBER_IDENTITY_DIFFERS`，或者独立复扫不为空。
- 时钟没有登记为 PASS，或者有效期覆盖不到 readback。
- readback 的 `verified.outcome` 不是 `COMPLETE`；`reconcile_state` 不是 `COMMITTED_RELEASED`；或者 final check 不符合清单第 4 步。

## 特殊情况

D0 预热进程自带 72 h 上限，大约在 2026-11-11T23:00Z 到期。如果它到 readback 时已经自行退出：
- 第 1 步改为只读核对，确认 PID 4096789 和它的子进程都不在了，不发任何信号；
- 记录这一情况后，再继续第 2 步。
