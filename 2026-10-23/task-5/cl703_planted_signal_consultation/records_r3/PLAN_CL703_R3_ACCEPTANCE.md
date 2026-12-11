# CL703 r3 验收计划（第一次运行用例前定下）

**依据：** CL689 派发第 3 节的四条性质，经 CL703 派发第 2 节与 r3 派发第 3 节沿用；以及 r3 派发第 3 节"拒绝用例在副本上再走一遍"。

**本轮情况：** 审查结论为 `VERDICT: REVISE`。按 r3 派发第 2 节第 3 条，不运行真实脚本的 check 或 send。下面的用例只在副本上运行，作为"结论不是 CLEAN 时不会发送"的证据：

- 被测脚本为 `send_packet_cl703_r3_stream.py`（`01e7fe32…543f`，派发 C02）。
- 用例脚本为 `records_r3\rehearse_stream_r3.py`，由上一轮的 `records\rehearse_stream_cl703.py`（`e2c389f0…96a2`）改名派生，用例不变。
- 只用 check 模式；解析函数以导入副本的方式测试。
- 不读密钥，不发起任何连接，不运行真实脚本。

| 性质 | 检查 | 必须通过 | 只改一处、必须失败 |
|---|---|---|---|
| 被发送的字节就是审查过的问询包 | `gates()` 中钉住摘要 `a5a18805…` | R0：副本 + 原样 r3 问询包 + 一行 CLEAN 的演练审查文件，`CHECK_OK nothing sent` | R1：问询包副本改一位，须报 "packet digest differs from the pinned one" |
| 审查结论为 CLEAN 才会发送 | `gates()` 中结论行恰为一行 `VERDICT: CLEAN` | R0 | R2a：无审查文件；R2b：本轮真实审查文件 `PRE_SEND_REVIEW_CL703_r3.md`（REVISE）的副本，须报 `pre-send review verdict is ['VERDICT: REVISE']`；R2c：两行 CLEAN。三者都须拒绝 |
| 发生的调用不多于一次 | `gates()` 中四个输出任一已存在即拒绝 | R0 | R3a：已有 `fable.reserved`；R3b：已有 `records_r3\fable_stream_raw.sse`。都须拒绝 |
| 答复原样保存 | `assemble()` 由事件流重建消息；`answer_text()` 为各 text 块以换行拼接 | R5：合成事件流（含 ping、thinking 块与 signature 增量、两个 text 块、message_delta）重建结果等于预期 | R5：答复改一字，须判不等；R6：流中出现 error 事件，`assemble()` 须抛出 |

**未覆盖：** send 模式中的 `OUTS[3].parent.mkdir(exist_ok=True)`，理由同上一轮：要覆盖它就得走到读密钥与发请求。真实的 `records_r3\` 已存在。

**判读：**

- R0–R6 任一不符预期：停下，在报告中列出，不改用例去迁就。
- 全部满足：写入报告。本轮仍不运行真实脚本。
