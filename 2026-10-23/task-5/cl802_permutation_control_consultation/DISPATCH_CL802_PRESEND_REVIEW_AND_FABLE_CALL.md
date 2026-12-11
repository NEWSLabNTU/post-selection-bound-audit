# CL802 派发：置换对照问询包的发送前审查，与一次 Fable API 调用

Tier 1 - 写错的代价是发出一份带倾向或缺事实的问询包，答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包，重审后重发。
Action: run [C02]
写于 2026-11-30 13:53，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C05]）。收件：一个新开的 Claude Code 会话。
- 输入：本文件、问询包 [C01]、发送脚本 [C02]。
- 写入目标：`T5\cl802_permutation_control_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL802.md`、`records\` 目录、一份报告，以及发送脚本自己写出的三个文件。
- 下游：负责人把同一份问询包转给 Codex；两份答复回来后，由审查方并列对照。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用；结论不是 CLEAN 就不发。

## 0 这项工作服务于论文的哪句话

Wayformer 的固定置换对照 16 次全部超出登记的 1e-3 m 线。原因已经查明：模型带按槽号的位置参数。登记里这一项要换成什么对照、是否另加一项“只换顺序”的零对照，要在 Wayformer 开发集打分前定下，并登记为一份修订。这次问询为这个决定收集独立意见。

## 1 你要做的两件事，按先后

第 0 步：核本派发旁的回执（存在、最后一行是 `RESULT: PASS`、记录的摘要等于你收到的派发的摘要），再核问询包 [C01] 的摘要与它旁边的回执 [C06]。任何一项不符就停下。同目录里 `PACKET_CL802.md`、`_r2`、`_r3` 是被提交检查拒收的作废稿，不读、不用。

**第一件：发送前审查。** 通读问询包 [C01] 全文，只查两件事：
- **倾向或引导：** 措辞、事实的取舍与先后、两个方案的写法、两个问题的问法，有没有把回答者推向某个答案。两个方案应当原样并列，每个方案附其提出者的理由。
- **事实缺漏：** 对这两个问题，有没有回答者照包里的材料答不了，而缺的事实本可以从包里 claims 块列出的文件读到。

把结果写成 `PRE_SEND_REVIEW_CL802.md`：逐条列出你认为有倾向的句子（引原句，说明推向哪边）和缺的事实（说明哪个问题需要它）。另起一行写结论，写法是 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文只出现一次，发送脚本读这一行 [C03]。

**第二件：结论为 CLEAN 时发送。** 先运行 `python send_packet_cl802.py check`，再运行 `python send_packet_cl802.py send`，各一次，输出原样存入 `records\`。结论为 REVISE 时不运行 send，交付审查文件后停下。

## 2 约束（不可变）

- **不得打开下列材料**，它们含有审查方对这个问题的判断，读了你就不再是独立的审查者：
  - 假设与推理台账、研究日志（两份云端文档）；
  - `T5\cl802s_permutation_control_judgement\`；
  - `T5\cl788_wayformer_ledger_stage_b\` 下文件名以 `GATE_AND_SUPPLEMENT_` 开头的文件；
  - `T5\cl803_permutation_control_codex_answer\`。
- 你可以打开问询包 claims 块列出的源文件，核对摘录是否与原文相同。逐个点名打开，不做目录检索。
- 不改问询包 [C01] 的任何字节，不改发送脚本 [C02]。你认为该改的地方写进审查文件。
- 发送只做一次。请求发出后无论结果如何都不重发；失败就保全现场，停下报告。
- 不给模型任何工具，答复就是回复的正文。
- 不读任何受保护的标签、分数或封存判断；不连接服务器。

## 3 验收（性质；验收计划由你写，随交付交回）

| 性质 | 它保护什么 | 检查在什么情形下必须失败 |
|---|---|---|
| 被发送的字节就是审查过的问询包 | 审查与发送针对同一份文本 | 问询包摘要与脚本内钉住的值不同时，check 与 send 都拒绝 |
| 审查结论为 CLEAN 才发送 | 带倾向或缺事实的包不被发出 | 审查文件缺失、结论行不是 CLEAN、或结论行多于一行时，脚本拒绝 |
| 调用不多于一次 | 花费与答复不重复 | 目录里已有上一次发送的输出时，脚本拒绝 |
| 答复原样保存 | 事后对照用的是模型原话 | 保存的正文与响应 JSON 里文本块的拼接不相同 |

要防的失误：
- 为了让 check 通过去改审查结论或改脚本；
- 把你自己对这两个问题的看法写进审查文件（审查文件谈的是倾向与缺漏，不谈该怎么判）；
- 替回答者补事实后改包。

看不懂或拿不准的地方停下问，不要猜。

## 4 交付

- `PRE_SEND_REVIEW_CL802.md`；
- `records\` 下 check 与 send 的原始输出；
- 脚本写出的 `fable.reserved`、`fable_response.json`、`fable_response.md`（发送了才有）；
- 一份简短报告 `REPORT_CL802_PRESEND.md`，按核对纪律 v4 的 C 节附第 0 步结果、验收计划、前提文件与破坏性命令扫描。

交付后停下。

## 5 授权

环境与工具问题你自己解决并事后记录，例如密钥读取方式、Python 解释器路径、接口参数名。发送脚本在发出请求之前因环境原因失败时，可以另存新文件名修正后运行，写明原因并保留两次输出；改动不得触及钉住的摘要、审查结论的判断、模型和花费上限。可以使用子代理，子代理受同样的禁读清单与检索范围约束，交付里附它们的工具调用范围记录。

```claims
C01 | sha | T5\cl802_permutation_control_consultation\PACKET_CL802_r4.md | de0a21f1a8e62af2e1db9b339b14c0cf83156a81c12da7f100d883053ee4e0ae
C02 | exec | T5\cl802_permutation_control_consultation\send_packet_cl802.py | e169dc58ed4e24912af1f0006f60861c52ac65b4c63a52fbc35ac7ac73238de1
C03 | line | T5\cl802_permutation_control_consultation\send_packet_cl802.py | 21 | contains "VERDICT: CLEAN"
C04 | line | T5\cl802_permutation_control_consultation\send_packet_cl802.py | 14 | contains "CAP_USD = 4.0"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | output | T5\cl802_permutation_control_consultation\CLAIMS_PACKET_CL802_r4.txt | regex ^RESULT: PASS$ | exactly 1
```
