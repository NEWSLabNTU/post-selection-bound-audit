# CL689 验收计划（第一次运行用例前定下）

派发 `DISPATCH_CL689_PRESEND_REVIEW_AND_FABLE_CALL.md`（`097cd232…aa`）第 3 节。

审查结论为 `VERDICT: REVISE`，按派发第 1 节不运行发送脚本（check 与 send 都不运行）。下列用例都在发送脚本的副本上做，只用 check 模式。副本在读取密钥与发起连接之前就退出，真实脚本不运行，任何时候都不传 send。用例脚本为 `records\rehearse_send_gates_cl689.py`（SHA-256 见文末），输出写入 `records\rehearsal_gates_run1.txt`，副本放在 `records\rehearsal_gates\`。

| 性质 | 检查（脚本内位置） | 对照值及其来源 | 必须通过的用例 | 只改一处、必须失败的用例 |
|---|---|---|---|---|
| 被发送的字节就是审查过的问询包 | 发送脚本第 18 行，问询包摘要等于钉住的 `2736327b…` | 发送脚本内钉住值；派发 C01 | R0：原样副本，`CHECK_OK nothing sent` | R1：问询包副本第 101 字节改一位，须报 "packet digest differs from the pinned one" |
| 审查结论为 CLEAN 才会发送 | 发送脚本第 19–21 行 | 派发 C03 | R0：审查文件只有一行 `VERDICT: CLEAN` | R2a：无审查文件；R2b：真实审查文件（`VERDICT: REVISE`）；R2c：两行 `VERDICT: CLEAN`。三者都须拒绝 |
| 发生的调用不多于一次 | 发送脚本第 26–27 行 | 脚本自身 | R0 | R3：目录里已有 `fable.reserved`，须报 "an output of an earlier send exists" |
| 答复原样保存 | 用例脚本内的 `check_saved_text`：md 字节等于 JSON 中 text 块以换行拼接的字节（与发送脚本第 43 行的写法相同） | 响应 JSON 本身 | R4：合成 JSON 与对应 md 相等 | R4：md 改一个字符，须判不等。没有真实答复，因为没有发送；以后发送时用同一函数核对 |

## 未列的性质（另加两条）

| # | 检查 | 防止的损失 |
|---|---|---|
| U1 | `records\compare_excerpts_cl689.py`：第 9 节每条摘录与所引源行整行比对，第 8 节源文件摘要比对 | 防止审查建立在摘录与原文不符的包上 |
| U2 | `records\check_review_quotes_cl689_r2.py`：审查文件里引用的每条原文都在所引源行中，且出现在审查文件里；结论行恰一行 | 防止审查文件自己引错 |

## 判读

- R0–R4 任一不符预期：保存输出，停下报告，不改用例脚本去迁就。
- 用例脚本中 R2b 用的是真实审查文件，它的预期拒绝即"结论不是 CLEAN 时脚本拒绝"。这是预先写明、本该失败的反例，不是停下的理由。
