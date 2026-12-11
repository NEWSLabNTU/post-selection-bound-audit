# CL713 派发：批内位置问询包的发送前审查，与一次 Fable API 调用

级别 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [C02]
写于 2026-11-28 14:24，审查方（写出把关记录 `GATE_CL709_CODEX_REPLY.md` 的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C05]。收件：交付了 `REPORT_CL703_R7_PRESEND.md` [C09] 的 Claude Code 会话。输入：本文件、问询包 [C01]、发送脚本 [C02]、你做过的两份派发 [C07][C08]。写入目标：`T5\cl713_batch_position_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL713.md`、`records\` 目录、一份报告，以及发送脚本自己写出的文件。可能的花费：一次 API 调用，预留上限 4 美元 [C04]。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用。结论不是 CLEAN 时不发。

## 0 这项工作服务于论文的哪句话

这是一个新题目，与你此前审过的植入信号对照无关。论文的收益读数是“动作的输出减同一窗口原始输入的输出”再接标签。账本按固定批大小切块前向，批的行数不同会带来浮点末位的差。论文要能写明这种取决于装批方式的数值偏差有多大、够不够得着“哪个动作最好”与靠近零的读数；负责人已裁定要在留出集揭示之前做一项无标签的检查，但“偏差有没有方向”怎么判还没有定。问询要定的是这项检查的量、分组、统计量、线，以及各种结果之后怎么办。

## 1 你要做的事，按先后

1. 第 0 步：核本派发旁的回执，再核问询包 [C01] 的摘要与它的回执 [C06]。任何一项不符就停下。
2. 发送前审查：通读问询包全文，查两件事，别的不查。一是有没有倾向或引导（措辞、事实的取舍与先后、七个问题的问法是否把回答者推向某一种做法）；二是对这七个问题而言事实有没有缺（缺的那条本可以从包里第 7 节列出的十二个来源读到）。请专门看两处：第 3 节对已有测量的取舍与写法（其中噪声对照代码冻结记录的那几条是新近读到后加进去的）；第 4 节末条把项目内部的一个未经检验的假设写进包里，这样写是否构成引导。结果写成 `PRE_SEND_REVIEW_CL713.md`，单独一行 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次；发送脚本读这一行 [C03]。审查文件里引源文件行号时由脚本读出。
3. 各来源读的范围由你定，审查文件写明每个来源读了全文还是哪些部分；“事实有没有缺”的结论只对你读过的范围下。没有标签的句子是审查方自己的描述，你能从来源核到的就核，核不到的列出来，不因此单独判 REVISE。
4. 结论为 CLEAN 时发送：先 check 再 send，各一次，输出原样存入 `records\`。结论为 REVISE 时不发送，交付后停下。

## 2 约束、验收、授权

你做过的派发 [C07] 的第 2 节继续适用（它沿用 [C08] 的约束、验收性质、要防的失误与授权），其中的问询包、发送脚本、审查文件与目录换成本派发所指的。发送脚本 [C02] 与你上一轮用例走过的那份相比，换了钉住的摘要、问询包与审查文件名、输出目录名；拒绝用例在副本上再走一遍。子代理仍然允许；被权限拦下时不重试。

禁读清单换成：假设与推理台账与研究日志；`T5\cl712_batch_position_own_judgement\`、`T5\cl714_batch_position_codex_answer\`、`T5\cl715_autobot_single_sample_ledger\`；设计页各稿（`T5\cl695_design_r9\` 及更早的）。这些地方有审查方对这项检查的判断，读了你就不再是独立的审查者。同目录的 `body_*`、`build_*`、`excerpts_*` 是生成问询包用的，不必读。

判定的尺度：会改变回答者作答的倾向或缺漏才决定 REVISE；其余列为可改，不决定结论。要防的失误：把你自己认为该用的统计量或线写进审查文件；替回答者补事实后改包。看不懂或拿不准的地方停下问，不要猜。

## 3 交付

`PRE_SEND_REVIEW_CL713.md`；`records\` 下的原始输出；发送了才有的 fable 文件；简短报告 `REPORT_CL713_PRESEND.md`，按核对纪律 v4 的 C 节。交付后停下。

```claims
C01 | sha | T5\cl713_batch_position_consultation\PACKET_BATCH_POSITION_r1.md | 9834f86752d4bf32b4f7861b40dde8bcf20529382730db581ab0d8fc21b543cb
C02 | exec | T5\cl713_batch_position_consultation\send_packet_cl713_stream.py | 5df3de0b51cf6c836ba1a94c0d5cea3a03c0d464255fc5d681e570270d61ffbb
C03 | line | T5\cl713_batch_position_consultation\send_packet_cl713_stream.py | 33 | contains "VERDICT: CLEAN"
C04 | line | T5\cl713_batch_position_consultation\send_packet_cl713_stream.py | 24 | contains "CAP_USD = 4.0"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl713_batch_position_consultation\CLAIMS_PACKET_BATCH_POSITION_r1.txt | 08dbdb08f3377b786bbf91f648c4cf3a6a0ef153d6777c31b251cd3d141dfead
C07 | sha | T5\cl703_planted_signal_consultation\DISPATCH_CL703_PRESEND_REVIEW_AND_FABLE_CALL.md | d532c0617bec840721804a1032832c1852a67cf95b25492d3a210385a264b269
C08 | sha | T5\cl689_direction_reading_consultation\DISPATCH_CL689_PRESEND_REVIEW_AND_FABLE_CALL.md | 097cd232a16e77687c91d5e1bdbbb5c6da781e93f464fba1c403abeccd74daaa
C09 | sha | T5\cl703_planted_signal_consultation\REPORT_CL703_R7_PRESEND.md | 7088cff9aba0bb2e50d628dc90b43c0fd11bf1e1a5efca3319ee589a9f835521
```
