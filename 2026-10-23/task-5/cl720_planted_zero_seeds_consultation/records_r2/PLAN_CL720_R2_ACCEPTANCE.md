# CL720 r2 验收计划（第一次运行用例前定下）

**依据：** 与 `records\PLAN_CL720_ACCEPTANCE.md`（649e605a…）相同的四条性质与 R1b；CL720 r2 派发第 3 节“拒绝用例在副本上再走一遍”。

**本轮情况：** 审查结论为 `VERDICT: CLEAN`（`PRE_SEND_REVIEW_CL720_r2.md`）。用例全部满足后，真实脚本 check 一次、send 一次。

- 被测脚本：`send_packet_cl720_r2_stream.py`（`dae2fb7d…090d`，派发 C02）。它相对 `send_packet_cl720_stream.py` 只改了问询包名与钉住摘要、审查文件名、用法行与文件头（`diff` 已读）。
- 用例脚本：`records_r2\rehearse_stream_cl720_r2.py`，由 `records\rehearse_stream_cl720.py` 派生：
  - 改名；
  - R2b 改用上一轮的 REVISE 审查 `PRE_SEND_REVIEW_CL720.md`；
  - 加回 R0b（本轮真实 CLEAN 审查的副本须通过）。

| 性质 | 必须通过 | 只改一处、必须失败 |
|---|---|---|
| 被发送的字节就是审查过的两份问询包 | R0、R0b | R1 新问询包改一位；R1b r7 改一位 |
| 审查结论为 CLEAN 才会发送 | R0、R0b | R2a 无审查；R2b 上一轮 REVISE 审查；R2c 两行 CLEAN |
| 发生的调用不多于一次 | R0 | R3a 已有 `fable.reserved`；R3b 已有 `records\fable_stream_raw.sse` |
| 答复原样保存 | R5 合成事件流重建 | R5 改一字判不等；R6 error 事件抛出；发送后 `records_r2\verify_saved_cl720_r2.py` |

**输出位置：** 发送脚本自己把原始流写到 `records\fable_stream_raw.sse`（上一轮的记录目录，新文件，以 `xb` 打开，已存在即拒绝）。另外三个输出写在任务目录。check 与 send 的终端输出存入 `records_r2\`。

**未覆盖：** send 模式中的 `mkdir`；拼接后的完整消息只在 send 时生成。

**判读：**
- 任一不符即停下，不发送。
- 全部满足后真实脚本 check 一次，再 send 一次，后台运行。之后不重发。
- 运行 `verify_saved_cl720_r2.py` 一次。我不阅读答复。
