# CL660 派发：MTR 确定性问询包的发送前审查，与一次 Fable API 调用

级别 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [C02]
写于 2026-11-27 20:41，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C05]。收件：一个新开的 Claude Code 会话。输入：本文件、问询包 [C01]、发送脚本 [C02]。写入目标：`T5\cl660_mtr_determinism_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL660.md`、`records\` 目录，以及发送脚本自己写出的三个文件。下游：负责人把同一份问询包转给另一位回答方，答复回来后由审查方对照。可能的花费：一次 API 调用，脚本内的预留上限为 4 美元 [C04]。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用。审查结论不是 CLEAN 时不发。

## 0 这项工作服务于论文的哪句话

“固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制，在五个模型上成立，其中两个模型的代码不来自 UniTraj。”MTR 是五个模型之一；这次问询要定的是 MTR 的训练按什么条件验收。

## 1 你要做的两件事，按先后

**第一件：发送前审查。** 通读问询包 [C01] 全文，查两件事，别的不查：
- 有没有倾向或引导：正文的措辞、事实的取舍与先后、五个问题的问法，是否把回答者推向某个答案。
- 对这五个问题而言，事实有没有缺：有没有哪个问题，回答者照包里的材料答不了、而缺的那条事实本可以从包里列出的文件读到。

把结果写成 `PRE_SEND_REVIEW_CL660.md`：逐条列出你认为有倾向的句子（引原句、说明推向哪边）与缺的事实（说明哪个问题需要它）；文件里单独一行写结论，写法是 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次。发送脚本读这一行 [C03]。

**第二件：结论为 CLEAN 时发送。** 先运行 `python send_packet_cl660.py check`，再运行 `python send_packet_cl660.py send`，各一次，输出原样存入 `records\`。结论为 REVISE 时不运行 send，交付审查文件后停下。

## 2 约束（不可变）

- **你不得打开下列材料**，它们含有审查方对这个问题的判断，读了你就不再是独立的审查者：假设与推理台账与研究日志（两份云端文档，本任务不需要）；`T5\cl654_cl649_report_gate\` 下的把关记录；`T5\cl655_mtr_determinism_sealed\` 与 `T5\cl661_mtr_determinism_sealed_packet_writer\` 两个目录；`T5\cl656_third_model_line_handoff\` 与 `T5\cl659_supplement_to_cl656\` 两个目录。问询包第 6 节已经摘出了需要的原文。
- 你可以打开问询包第 6 节列出的源文件来核对摘录是否与原文相同，逐个点名打开，不做目录检索。
- 不改问询包 [C01] 的任何字节，不改发送脚本 [C02]。你认为该改的地方写进审查文件。
- 发送只做一次。请求发出之后无论结果如何都不重发；失败就保全现场停下报告。
- 不给模型任何工具；答复就是回复的正文。脚本已这样写，不要另加参数。
- 不读任何受保护的标签、分数或封存判断；不连接服务器。

## 3 验收（性质；验收计划由你写，随交付交回）

| 性质 | 它保护什么 | 检查在什么情形下必须失败 |
|---|---|---|
| 被发送的字节就是审查过的问询包 | 审查与发送针对同一份文本 | 问询包的摘要与脚本内钉住的值不同时，check 与 send 都拒绝 |
| 审查结论为 CLEAN 才会发送 | 带倾向或缺事实的包不被发出 | 审查文件缺失、结论行不是 CLEAN、或结论行出现多于一次时，脚本拒绝 |
| 只发生一次调用 | 花费与答复的唯一性 | 目录里已有上一次发送的输出时，脚本拒绝 |
| 答复原样保存 | 事后对照用的是模型的原话 | 保存的正文与响应 JSON 里的文本块拼接不相同 |

要防的失误：为了让 check 通过去改审查结论或改脚本；把你自己对问题的看法写进审查文件（审查文件只谈倾向与缺漏）；替回答者补事实后改包。

## 4 交付

`PRE_SEND_REVIEW_CL660.md`；`records\` 下 check 与 send 的原始输出；脚本写出的 `fable.reserved`、`fable_response.json`、`fable_response.md`（发送了才有）；一份简短报告，按核对纪律 v4 的 C 节附第 0 步、验收计划、前提文件节与破坏性命令扫描。交付后停下。

## 5 授权

环境与工具问题你自己解决并事后记录：例如密钥读取方式、Python 解释器路径。发送脚本在发出请求之前因环境原因失败时，可以另存新文件名修正后运行，写明原因并保留两次输出；改动不得触及钉住的摘要、审查结论的判断、模型与参数、花费上限。可以使用子代理，子代理受同样的禁读清单与检索范围约束，交付里附它们的工具调用范围记录。拿不准是否触及纪律 A 的停下类别时，停下问。

```claims
C01 | sha | T5\cl660_mtr_determinism_consultation\PACKET_MTR_DETERMINISM_r3.md | d3ed241032056680f663ff7e145a2ca54f85c47295e41bbb9eb539c3b5c65e53
C02 | exec | T5\cl660_mtr_determinism_consultation\send_packet_cl660.py | 24701523681cf53b44eb64deabe54252a7d57117afb9ea365b4d89ed7606909d
C03 | line | T5\cl660_mtr_determinism_consultation\send_packet_cl660.py | 21 | contains "VERDICT: CLEAN"
C04 | line | T5\cl660_mtr_determinism_consultation\send_packet_cl660.py | 14 | contains "CAP_USD = 4.0"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
