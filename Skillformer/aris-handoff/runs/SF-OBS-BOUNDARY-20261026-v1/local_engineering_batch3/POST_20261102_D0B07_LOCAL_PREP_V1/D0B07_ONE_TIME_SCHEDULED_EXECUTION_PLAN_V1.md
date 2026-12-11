# d0b07 一次性定时执行方案 v1（仅方案，未批准、未部署）

状态：LOCAL_PLAN_ONLY / PENDING_CLAUDE_LIMITED_REVIEW / NO_TIMER_CREATED / DO_NOT_EXECUTE。

本文件描述一次性、有人预先批准但可在用户不操作时按固定时间启动的流程。它不是执行授权，也没有创建 Windows 计划任务、后台进程、自动化或服务器轮询。真实 policy 中也没有初始化 d0b07 条目。

## 1. 固定时间

- 最早允许启动 control-upload：2026-11-03 04:00:00+08:00。
- 最晚允许启动 control-upload：2026-11-03 05:30:00+08:00。若本地时钟已经晚于该时刻，不打开 gate、不连接服务器，写 NOT_RUN_LATEST_CONTROL_START_PASSED 后结束。
- batch driver cutoff：2026-11-03 06:55:00+08:00。
- policy_expires_at：2026-11-03 07:50:00+08:00。
- 另一主线下一动作：2026-11-03 09:00:00+08:00。
- 时钟记录 t8c1102b 测量时刻约为 2026-11-02 19:52:00.583204+08:00；到 07:50 仍未满 24 小时。

## 2. 必须在定时器建立前完成的前置条件

1. Claude 对 d0b07 bundle、执行请求、全锁 init 草案和本方案给出 PASS。
2. 用户另行批准：真实条目初始化、control-upload 与 batch-extract 各一次、一次性定时触发条件、有效期、occupancy window、另一主线事实和异常时 hold 处理。
3. 按经复审的 init 草案在真实 policy 中创建完全上锁的 scaleout_batch_d0b07；初始化后所有授权开关仍为 false，execution_forbidden=true。
4. 定时执行器必须固定自身文件 SHA 和本方案 SHA；若未来需要新代码实现定时器，该代码属于二级工具，须先单独测试并通过 Claude 复审。本方案本身不允许临时拼接未复审脚本。
5. 04:00 前不打开任何 gate，不连接服务器。用户批准文本若过期、被撤销或与实际另一主线事实不符，则不启动。

## 3. Control-upload 状态机

在 04:00 到 05:30 间只允许一次进入以下流程：

1. 读取本机 Asia/Shanghai 时钟。若早于 04:00，继续等待；若晚于 05:30，写 NOT_RUN_LATEST_CONTROL_START_PASSED，并保持真实条目全锁。
2. 核对固定 request、plan、manifest、runner、gate、driver、ledger、时钟记录和 Claude 回复 SHA；任何不符写 NOT_RUN_BINDING_MISMATCH，不打开 gate。
3. 重新读取 clock_measurement.json，核对 SHA 为 58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4，并按本机当前时间确认年龄大于等于 0 且小于 86,400 秒。失败写 NOT_RUN_CLOCK_INVALID_OR_EXPIRED。
4. 确认当前时间同时早于 05:30 和 06:55；确认用户批准仍在有效期、occupancy hold 未释放，另一主线字段与批准原文一致。
5. 用 gate v10 为 control-upload 执行 open。随后立即重新读取真实 policy 和 open audit，必须同时确认：active_action=control-upload、execution_forbidden=false、该动作允许的开关恰好为 true、其余授权开关全 false。若 gate 未打开或状态不精确，禁止启动 runner。
6. 在 runner 启动前再次执行第 1、3、4、5 项检查。只有 gate 仍为打开、时钟仍未过 24 小时、时间仍不晚于 05:30 且早于 06:55，才可对固定 runner 命令申请 require_escalated 并启动一次。
7. runner 返回、提权被拒或启动异常后，第一件事必须是用对应 open audit 执行 close；close 完成并确认 policy 全锁后，才读取 stdout、stderr、SUMMARY 或其他证据。
8. 若 control-upload 工程验收不是 PASS，不进行 batch-extract；保持 hold，写明失败或未知状态，等待用户决定。不重试、不清理、不重连。
9. 只有固定验收全部通过并用 gate v10 record-result PASS 后，才进入下一节。

Control-upload 自身可能在服务器首次写入前等待门槛最多 1,800 秒。最晚 05:30 启动时，理论上约 06:00 返回，仍早于 06:55；返回后仍必须重新检查真实时间，不能凭理论值继续。

## 4. Batch-extract 状态机

1. 必须已经存在 control-upload 的正式 PASS 记录；否则不打开 batch-extract。
2. 读取本机时钟，必须严格早于 06:55。
3. 重新读取并核对固定时钟记录 SHA；按当前时间确认年龄大于等于 0 且小于 86,400 秒。
4. 再次确认用户批准仍有效、occupancy hold 未释放、另一主线事实没有被新信息取代。
5. 用 gate v10 为 batch-extract 执行 open，并立即重读真实 policy 与 open audit。必须确认 active_action=batch-extract、execution_forbidden=false、该动作允许的开关恰好为 true、其余授权开关全 false。
6. runner 启动前再次逐项确认 gate 仍打开、时钟仍未过 24 小时、本机时间仍严格早于 06:55。任一不符都不启动，先 close，写 NOT_RUN_BATCH_PREFLIGHT_FAILED，保持 hold 等用户决定。
7. 只对固定 batch-extract runner 命令申请 require_escalated，只启动一次。
8. runner 返回、提权被拒或异常后，第一件事是 close；确认 policy 全锁后才读证据并运行 validate_full_batch_acceptance_v4。
9. cutoff 前未启动的父日志保持 NOT_STARTED，不自动补跑；进入 RUNNING 后失败的父日志保留 FAILED_PRESERVED，整批停止。
10. 不论异常来自门禁、SSH、证据、SHA、路径、validator 或 policy，均不重试、不清理、不自动重连、不放宽。异常或状态未知时 hold 保留，等待用户决定。

## 5. 正常完成与 hold

正常完成也不得由本方案擅自推断释放。未来用户批准可以明确写正常完成并通过全部验收后自动释放；若批准没有该句，则完成后保持 hold、报告结果并等用户决定。每次服务器动作都记录本地和可得的服务器起止时间。

## 6. 明确不包含的动作

- 不创建或运行定时器、计划任务、后台守护、服务器端轮询进程。
- 不自动初始化或修改真实 policy。
- 不自动建立 VPN、SSH 重连、重试、清理或续跑。
- 不访问 B、mini、data/h5、runtime、GPU 或另一主线文件。
- 不授权 K、A4、训练、首个历史 D0 或其他父日志。

本方案必须与 d0b07 执行请求和 init 草案一起经 Claude 有限核对。之后仍需用户对真实 policy 初始化和全部服务器动作另行明确批准。
