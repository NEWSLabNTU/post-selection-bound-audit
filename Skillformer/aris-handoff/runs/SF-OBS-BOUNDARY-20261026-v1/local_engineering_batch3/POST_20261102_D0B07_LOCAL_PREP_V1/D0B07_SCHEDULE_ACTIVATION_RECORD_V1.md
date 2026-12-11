# d0b07 单次会话唤醒激活记录 v1

状态：ACTIVE / ONE_SHOT / NO_GATE_OPENED / NO_SERVER_CONNECTION。

- 用户明确追加授权：我批准授权改定时任务，电脑不会睡眠。
- 产品内 automation id：d0b07-04-00。
- 类型：当前线程 heartbeat；下一次本地时间 04:00 单次触发，COUNT=1。
- 该 heartbeat 不是 Windows 计划任务，没有写新执行脚本、后台守护或服务器端任务。
- 第一次 ACTIVE heartbeat 因缺少对持久化自动化风险的明确追加授权被产品安全审查拒绝；没有创建任何 automation。
- 用户追加明确授权后，第一次参数调用因 DTSTART 语法不被即时创建接受而失败；没有创建 automation。
- 最终按工具要求省略 DTSTART，以本地 04:00、COUNT=1 创建成功，并以 view 模式显示 automation card。
- 固定唤醒任务要求读取请求、定时方案、Claude 回复、用户原文和 init audit；不得编写新脚本；须执行 C2 VPN 检查；只允许一次 control-upload 和一次 batch-extract；先 close 后读证据；不重试、不清理、不重连。
- CONTROL_UPLOAD_approval.json SHA-256：1ad87ba5e3cde0ead6b6e8f20f1f811f71334ce78f91ad96779fd281aa3a4d2e。
- BATCH_EXTRACT_approval.json SHA-256：1b2af3e001edbe653ee4dbdaaf70cc35970a83c9393939945bcbe9ab519807cc。
- 两份 approval JSON 均已由固定 SHA 的 gate v10 read_approval 只读接受；没有执行 open。
- 当前 policy SHA-256：5c5a6f3fbebe794b1b53e61695ced80748a9b7c8817bfa0dc14a5523e2f01abe；d0b07 条目保持 18 个授权开关全 false、execution_forbidden=true、attempts=0。
- 04:00 前禁止 open gate、检查 VPN 或连接服务器；K 线互斥继续有效。

本记录只证明会话唤醒已创建，不证明未来动作会成功或已获服务器工程验收。
