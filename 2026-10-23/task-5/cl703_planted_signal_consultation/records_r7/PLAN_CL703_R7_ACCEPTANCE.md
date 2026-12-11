# CL703 r7 验收计划（第一次运行用例前定下）

**依据：** CL689 派发第 3 节的四条性质，经 CL703 各轮派发沿用（r7 派发第 3 节）；以及 r7 派发第 3 节"拒绝用例在副本上再走一遍"。

**本轮情况：** 审查结论为 `VERDICT: CLEAN`，所以用例全部满足后，真实脚本 check 一次、send 一次。

- 被测脚本为 `send_packet_cl703_r7_stream.py`（`ae94936a…4477`，派发 C02）。
- 用例脚本为 `records_r7\rehearse_stream_r7.py`，由上一轮的 `records_r3\rehearse_stream_r3.py` 改名派生，有两处改动：
  - R2b 改用上一轮的 REVISE 审查 `PRE_SEND_REVIEW_CL703_r3.md`，因为本轮真实审查是 CLEAN，做法同 CL689 r4 那一轮；
  - 新增 R0b，用本轮真实审查文件的副本，须通过 check。
- 用例只用 check 模式；解析函数以导入副本的方式测试。不读密钥，不发起连接，不运行真实脚本。

| 性质 | 检查 | 必须通过 | 只改一处、必须失败 |
|---|---|---|---|
| 被发送的字节就是审查过的问询包 | `gates()` 中钉住摘要 `370026df…` | R0：副本 + 原样 r7 问询包 + 一行 CLEAN 的演练审查文件，`CHECK_OK nothing sent`；R0b：同上，但审查文件为本轮真实审查的副本 | R1：问询包副本改一位，须报 "packet digest differs from the pinned one" |
| 审查结论为 CLEAN 才会发送 | `gates()` 中结论行恰为一行 `VERDICT: CLEAN` | R0、R0b | 三者都须拒绝：R2a 无审查文件；R2b 上一轮 REVISE 审查的副本，须报 `pre-send review verdict is ['VERDICT: REVISE']`；R2c 两行 CLEAN |
| 发生的调用不多于一次 | `gates()` 中四个输出任一已存在即拒绝 | R0 | 都须拒绝：R3a 已有 `fable.reserved`；R3b 已有 `records_r7\fable_stream_raw.sse` |
| 答复原样保存 | `assemble()` 由事件流重建消息；`answer_text()` 为各 text 块以换行拼接。发送后以 `records_r7\verify_saved_r7.py` 核对：md 等于 JSON 中 text 块拼接，JSON 中每个 text 块等于原始流里同一 index 的 text_delta 依次拼接 | R5：合成事件流（含 ping、thinking 块与 signature 增量、两个 text 块、message_delta）重建结果等于预期 | R5：答复改一字，须判不等；R6：流中出现 error 事件，`assemble()` 须抛出 |

**未覆盖：** send 模式中的 `OUTS[3].parent.mkdir(exist_ok=True)`。真实的 `records_r7\` 已存在。

**判读：**

- R0–R6 任一不符预期：停下，不发送，不改用例去迁就。
- 全部满足后：真实脚本 check 一次，再 send 一次（后台运行，以免被工具超时中断）。输出原样存入 `records_r7\`。send 之后不重发，无论结果如何。
- 答复保存后运行 `verify_saved_r7.py` 一次；我不阅读答复内容。
