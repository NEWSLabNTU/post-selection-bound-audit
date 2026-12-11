# CL802 验收计划（首次运行前写定）

写于 2026-11-30 14:1x（UTC+08:00）。管辖文本：派发第 3 节的四条性质；发送脚本 `send_packet_cl802.py`（`e169dc58ed4e24912af1f0006f60861c52ac65b4c63a52fbc35ac7ac73238de1`）。
脚本：`records\rehearse_send_cl802.py`（`714573f17c1354eaade4dfaace89392035b343b2b41972612d4acb92225a98f0`），它调用 `records\mock_send_cl802.py`（`b4cf7dc58964f53bed02d283b8f3252e262738a8e371ab5f0d1a9fec2268f7e3`，假 winreg、假 urlopen，不联网、不读真实密钥）和 `records\verify_saved_cl802.py`（`c8949af7b67963d21144f7db19d33c0b718835a25304babed97069baba86cd1b`）。演练只在 `records\rehearsal_01\` 下的副本上进行。
真实 check、send 只跑原脚本，各一次；运行前后各记一次原脚本摘要。真实答复先用 `verify_saved_cl802.py` 核对，不读答复内容。

| 性质 | 检查（脚本与位置） | 预期值及来源 | 必须通过的用例 | 只改一个字段、必须失败的用例 |
|---|---|---|---|---|
| P1 发送的字节就是审查过的问询包 | send 脚本第 18 行；演练 R0、R1；R4 比较截获请求体里的 content 与问询包 | 摘要 `de0a21f1…e0ae`（派发 C01，脚本第 11 行） | R0：真包加真审查，check 返回 0 并打印 `CHECK_OK`；R4：截获的 content 的 SHA 等于钉住值 | R1：包末字节翻转一位，报 `packet digest differs` |
| P2 结论为 CLEAN 才发送 | send 脚本第 19–21 行；演练 R2a/R2b/R2c | 只有一行，且为 `VERDICT: CLEAN`（派发第 1 节、C03） | R0（真审查文件，结论 CLEAN） | R2a 审查文件缺失；R2b 结论改成 REVISE；R2c 再加一行 CLEAN。三者都必须拒绝 |
| P3 调用不多于一次 | send 脚本第 25–26 行；演练 R3a/R3b/R4b | 目录里已有任一输出就拒绝（派发第 3 节） | R0（目录里没有输出） | R3a 预置 `fable.reserved`；R3b 预置 `fable_response.md`；R4b 在已发送的目录里再发一次，输出摘要不变 |
| P4 答复原样保存 | `verify_saved_cl802.py`：md 字节等于 json 中 text 块按 `\n` 拼接的结果（与脚本第 42 行相同） | 相等（派发第 3 节） | R4：模拟答复含 thinking 块、两个 text 块和非 ASCII 字符，核对通过 | R5：md 末字符改成 X，核对返回 1 |
| 未列 P5 请求参数与派发一致 | 演练 R4 截获的请求 | model `claude-fable-5-2`、max_tokens 64000、effort high；不带 tools/system/thinking；只有一条 user 消息（派发第 2 节“不给工具”、C04 上限） | R4 | 不另设反例（只读截获的请求） |
| 未列 P6 密钥不进记录 | 演练 R4 的 stdout 与 stderr | 不含假密钥字符串 | R4 | 不另设反例 |

防止的损失：P5 防的是发出去的请求带了工具或换了模型，答复不可比；P6 防的是密钥被写进 records 里交付出去。
已知局限：演练不覆盖真实网络、真实 API 的参数校验，也不覆盖超过 900 秒的等待；脚本不走流式，若服务端拒绝或超时，按派发不重发，保全现场后报告。
