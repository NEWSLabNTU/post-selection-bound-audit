# APPROVAL NOTE — CL v0.97 G3b 只读取回（执行批准，条件执行：2026-10-31 18:00 UTC+8 或之后）

**说明**
- 本文逐字保存用户 2026-10-31 16:41（UTC+08:00）的消息，优先于 G3b_EXECUTION_REQUEST_DRAFT.md 与提示文本。
- 用户说明：本批准现在存档，到时按条件执行，不需要再走一轮文字审批。

**审查方核对**
- 设备上逐项核对的 SHA-256：
  - G3b_EXECUTION_REQUEST_DRAFT.md：295fc686…（CL97 清单第 9 行）
  - run_g3b_read.py：503639b1…
  - G3a_REPORT_CL_v0_97.md：b63eb607…
- 工具行为与原文一致：
  - 读取上限：runner_common_cl97.py 第 60 行 `RETRIEVAL_CAPS`，即 expected_set 64 MiB、verification 64 MiB、report 8 MiB、acceptance 2 MiB、other 2 MiB，与原文第 3 条相同。
  - run 目录：remote_g3b_read.py 第 165–186 行。只有恰好一个驱动 run 目录时才读取其中文件；没有或多于一个时，只报告，不作选择，不读取任何 run 内文件。这与原文第 1 条「不按最新目录选择」一致。
  - 批准行常量：`批准 CL v0.97：G3b 只读取回`（run_g3b_read.py 第 14 行）。

## 用户原文（逐字）

**G3a 已核：启动判定符合批准，验收结果仍待取回。G3b 不需要改工具，可以提前把批准存好，安排在今天本机时间 18:00 或之后执行。** 这只是避免过早读取的安排，不保证届时已经结束。

我更正自己的上一条批准措辞：/tmp、/dev/shm 确实没有列在 CL97 读写清单里，它们来自 CL95 计划 v3 和既有外壳的私有临时挂载。这是我引用依据写错了；不扩张写域，也不要求返工。另，“没有 linger 但 user@ 长期 active”不能单独证明是谁维持了它，更不能证明风险没有变化，维持原先的风险披露即可。

**批准 CL v0.97：G3b 只读取回。**

1. **绑定**
目录：D:\Codex\2026-10-23\task-5\cl97_0001_accept_g1_g3\
- G3a_REPORT_CL_v0_97.md：b63eb6071905c9c2a62b2570be8a23f4fdd02c6ce376cdfaca1689284ae86035
- G3b_EXECUTION_REQUEST_DRAFT.md：295fc686b8ef4eb1cc002001153521bc818848fa5808d09c241e0f3defff644a
- run_g3b_read.py：503639b1946b002f86fe075cb29e41ce4cb16d77e9c441e2d5b90d9a8e3c7327
- runner_common_cl97.py：f57be496935d271b536ecf389de470912cb40b9ff58fe51724b27f298fa9661b
- 最终 stdin：061a80d27019176f90037c931ad4fe2d2b6ec0552fd23e3e1ca1f6a819636b52

只读取本次 token 675f6a5dba724b13a7c382cb01884083 下的固定 run-launcher-1793457600000000000 及其绑定证据，不按“最新目录”选择。与 G3a 回执中的 wrapper、driver 身份交叉核对。

2. **执行**
2026-10-31 本机 UTC+8 时间 18:00 或之后，完成本地列示与完整 SHA 核对，由你在执行会话亲自确认其他会话、闲置终端和 VPN NEWSLAB442 状态后，执行唯一一次只读 SSH，等待上限 7,200 秒。不与其他服务器操作并行。

3. **读取上限**
expected_set.json、verification.json 各 64 MiB；ACCEPT_RESIDUAL_REPORT.json 为 8 MiB；ACCEPTANCE 为 2 MiB；其余已点名证据各 2 MiB。超限、截断或不完整据实报告，不现场放宽、不补查。

4. **结果与停止**
驱动仍运行就报告 RUNNING；退出记录缺失、身份矛盾或状态不可读就报告 UNKNOWN；已有一致退出记录才按工具取回验收证据。返回 0 必须建立在驱动实际 rc 0、报告 PASS、ACCEPTANCE 内容与绑定相符及当前树核对成立之上，不以 SSH 成功代替验收结论。

无论成功、RUNNING、UNKNOWN、失败、255 或超时，都保存证据并完成报告后停。不重试、不再次启动、不发信号、不清理。再次读取须另批。本次不包含 G4 本地登记、D0 或其他批次读取。

这份批准可以现在存档，到时按条件执行，不需要为等到 18:00 再走一轮文字审批。CL94 rev2 继续按已批准的窄范围本地修订推进。
