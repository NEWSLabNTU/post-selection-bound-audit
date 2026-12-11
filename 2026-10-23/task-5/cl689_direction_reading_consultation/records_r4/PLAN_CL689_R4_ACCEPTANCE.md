# CL689 r4 验收计划（第一次运行用例前定下）

依原派发第 3 节的四条性质与补充 01 第 2 节。发送用 `send_packet_cl689_r4_stream.py`。它是 `send_packet_cl689_r4.py`（`62ea749a…`）另存的流式版本，原因写在其文档字符串里。用例脚本为 `records_r4\rehearse_stream_r4.py`，在副本上只用 check 模式，并以导入副本的方式测试解析函数，不发起任何连接。

| 性质 | 检查 | 必须通过 | 只改一处、必须失败 |
|---|---|---|---|
| 被发送的字节就是审查过的问询包 | `gates()` 中钉住摘要 `368fbaa3…` | R0：副本 + 原样 r4 + 一行 CLEAN，`CHECK_OK nothing sent` | R1：问询包副本改一位，须报 "packet digest differs from the pinned one" |
| 审查结论为 CLEAN 才会发送 | `gates()` 中结论行恰为一行 `VERDICT: CLEAN` | R0 | R2a：无审查文件；R2b：上一轮的 REVISE 审查文件；R2c：两行 CLEAN。三者都须拒绝 |
| 发生的调用不多于一次 | `gates()` 中四个输出任一已存在即拒绝 | R0 | R3a：已有 `fable.reserved`；R3b：已有 `records_r4\fable_stream_raw.sse`。都须拒绝 |
| 答复原样保存 | `assemble()` 由事件流重建消息；`answer_text()` 为各 text 块以换行拼接，与原脚本第 43 行同式。发送后以 `records_r4\verify_saved_r4.py` 核对：md 等于 JSON 中 text 块拼接，JSON 中每个 text 块等于原始流里同一 index 的 text_delta 依次拼接 | R5：合成事件流（含 ping、thinking 块与 signature 增量、两个 text 块、message_delta）重建结果等于预期，md 与拼接相等 | R5：md 改一字，须判不等；R6：流中出现 error 事件，`assemble()` 须抛出 |

**判读：**

- R0–R6 任一不符预期：停下，不发送，不改用例去迁就。
- 全部满足后：真实脚本 check 一次，再 send 一次。输出原样存入 `records_r4\`。
- send 之后不重发，无论结果如何。
