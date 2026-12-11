# CL720 验收计划（第一次运行用例前定下）

**依据：** CL689 派发第 3 节的四条性质，经 CL713 派发第 2 节沿用，CL720 派发第 2 节再沿用；另加一例：r7 的字节被改动一处时脚本拒绝。

**本轮情况：** 审查结论为 `VERDICT: REVISE`（`PRE_SEND_REVIEW_CL720.md`）。按派发不发送：真实脚本不运行 check，也不运行 send，不读密钥。用例只在副本上跑。

- 被测脚本：`send_packet_cl720_stream.py`（`1a5b9232…38ab`，派发 C02）。
- 用例脚本：`records\rehearse_stream_cl720.py`。
  - 每例建一个与真实布局相同的两级目录（脚本从 `here.parent\cl703_planted_signal_consultation\` 读 r7）。
  - 只用 check 模式；解析函数以导入副本的方式测试。

| 性质 | 检查 | 必须通过 | 只改一处、必须失败 |
|---|---|---|---|
| 被发送的字节就是审查过的两份问询包 | `gates()` 中钉住的两个摘要 | R0：副本 + 原样两份问询包 + 一行 CLEAN 的演练审查文件，`CHECK_OK nothing sent` | R1：新问询包改一位，须报 "packet digest differs from the pinned one"；R1b：r7 改一位，须报 "packet r7 digest differs from the pinned one" |
| 审查结论为 CLEAN 才会发送 | 结论行恰为一行 `VERDICT: CLEAN` | R0 | R2a 无审查文件；R2b 本轮真实 REVISE 审查的副本，须报 `['VERDICT: REVISE']`；R2c 两行 CLEAN |
| 发生的调用不多于一次 | 四个输出任一已存在即拒绝 | R0 | R3a 已有 `fable.reserved`；R3b 已有 `records\fable_stream_raw.sse` |
| 答复原样保存 | `assemble()` 与 `answer_text()` | R5：合成事件流重建结果等于预期 | R5 改一字判不等；R6 error 事件须抛出 |

**未覆盖：**
- send 模式中的 `mkdir`；
- 拼接后的完整消息（`raw + JOIN + raw7`）只在 send 模式里交给请求，check 模式不打印它。拼接一行由 `diff` 读过。

**判读：** 任一不符预期即停下报告，不改用例迁就。全部满足后也不发送（结论为 REVISE），交付后停下。
