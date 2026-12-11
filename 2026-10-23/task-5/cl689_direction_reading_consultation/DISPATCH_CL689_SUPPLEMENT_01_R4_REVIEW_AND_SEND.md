# CL689 补充派发 01：问询包 r4 的发送前审查，与一次 Fable API 调用

级别 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [C02]
写于 2026-11-28 09:37，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C05]。收件：交付了 `REPORT_CL689_PRESEND.md` 的 Claude Code 会话。输入：本文件、问询包 r4 [C01]、发送脚本 [C02]、对你上一份交付的把关记录 [C07]。写入目标：`T5\cl689_direction_reading_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL689_r4.md`、`records_r4\` 目录、一份报告，以及发送脚本自己写出的三个文件。可能的花费：一次 API 调用，预留上限 4 美元 [C04]。

发送条件：负责人把本补充派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用。结论不是 CLEAN 时不发。

## 0 对上一份交付的处置

你的审查接受，意见逐条的处置在把关记录 [C07] 第 2 节：四条缺的事实与三条倾向全部采纳，其中“只列一格的后果”一条改写后采纳。问询包 r2 作废，r4 [C01] 取代它；同目录的 r3 是被提交门拒绝的中间稿，不读、不用。原派发除下面写明的改动外继续适用：第 0 节（服务的论文句子）、第 2 节（约束与禁读清单）、第 3 节（验收性质与要防的失误）、第 5 节（授权）。

## 1 你要做的事，按先后

1. 第 0 步：核本文件旁的回执，再核问询包 r4 [C01] 的摘要与它的回执 [C06]。任何一项不符就停下。
2. 发送前审查 r4：与上次相同的两件事（倾向或引导；对六个问题缺的事实），通读全文，不限于改动处。结果写成 `PRE_SEND_REVIEW_CL689_r4.md`，单独一行 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次；发送脚本读这一行 [C03]。上一轮你提的每一条，写明在 r4 里是否已解决。
3. 结论为 CLEAN 时发送：先 check 再 send，各一次，输出原样存入 `records_r4\`。结论为 REVISE 时不发送，交付后停下。

## 2 相对原派发的改动

- 发送脚本换成 [C02]，它钉住的是 r4 的摘要，读的审查文件是 `PRE_SEND_REVIEW_CL689_r4.md`。
- 传输方式由你定。你上一份报告第 5 节指出非流式请求有超时而白费一次调用的风险；你可以把发送脚本另存新文件名改为流式，写明原因。要保持的性质不变：钉住的摘要、审查结论的判断、模型、花费上限、不给工具、调用不多于一次、答复正文原样保存且与响应里的文本块拼接相同。改后的脚本在发送前先在副本上用你上一轮的用例走一遍 check 一类的拒绝情形。
- 审查文件里引源文件行号时由脚本读出，不手数。
- 新增一项禁读：`T5\cl690_direction_reading_codex_answer\` 下的答复与报告（另一位回答方按 r2 作的答复）。

## 3 交付

`PRE_SEND_REVIEW_CL689_r4.md`；`records_r4\` 下的原始输出；发送了才有的三个 fable 文件；简短报告 `REPORT_CL689_R4.md`，按核对纪律 v4 的 C 节。交付后停下。看不懂或拿不准的地方停下问，不要猜。

```claims
C01 | sha | T5\cl689_direction_reading_consultation\PACKET_DIRECTION_READING_r4.md | 368fbaa310355aaeb87ebfd19a6c105fd2ac44d1b8e167dec491769952be6118
C02 | exec | T5\cl689_direction_reading_consultation\send_packet_cl689_r4.py | 62ea749a123c605261852daef49baa0f4107573c3672b6b0ac607a901256087a
C03 | line | T5\cl689_direction_reading_consultation\send_packet_cl689_r4.py | 21 | contains "VERDICT: CLEAN"
C04 | line | T5\cl689_direction_reading_consultation\send_packet_cl689_r4.py | 14 | contains "CAP_USD = 4.0"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl689_direction_reading_consultation\CLAIMS_PACKET_DIRECTION_READING_r4.txt | dc75505a602998e972e37c40fc828f7344a101fedfcdd94fb900be2e0c9f500f
C07 | sha | T5\cl689_direction_reading_consultation\GATE_CL689_PRESEND_REVIEW.md | 04dc4b54fd7cd9f42623eff9c646f3444d95bec077a732efbfef9436f25fce66
```
