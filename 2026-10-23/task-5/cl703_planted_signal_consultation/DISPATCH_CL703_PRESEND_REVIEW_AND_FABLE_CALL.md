# CL703 派发：植入信号灵敏度对照问询包的发送前审查，与一次 Fable API 调用

级别 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [C02]
写于 2026-11-28 11:46，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C05]。收件：交付了 `REPORT_CL689_R4.md` 的 Claude Code 会话。输入：本文件、问询包 [C01]、发送脚本 [C02]、你做过的上一份派发 [C07]。写入目标：`T5\cl703_planted_signal_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL703.md`、`records\` 目录、一份报告，以及发送脚本自己写出的文件。可能的花费：一次 API 调用，预留上限 4 美元 [C04]。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用。结论不是 CLEAN 时不发。

## 0 这项工作服务于论文的哪句话

论文要写：开发集上登记的选择策略没有兑现事后收益空间。读者会问这条策略管线是不是什么都兑现不出来。负责人要一项对照：植入一个已知大小与形式的信号，用同一条管线跑，看从多大起能恢复。问询要定的是这个对照的档位与信号形式。

## 1 你要做的事，按先后

1. 第 0 步：核本派发旁的回执，再核问询包 [C01] 的摘要与它的回执 [C06]。任何一项不符就停下。同目录的 r1 是被取代的稿，不读、不用。
2. 发送前审查：通读问询包全文，查两件事，别的不查。一是有没有倾向或引导（措辞、事实的取舍与先后、七个问题的问法是否把回答者推向某一种设计）；二是对这七个问题而言事实有没有缺（缺的那条本可以从包里第 7 节列出的文件读到）。结果写成 `PRE_SEND_REVIEW_CL703.md`，单独一行 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次；发送脚本读这一行 [C03]。审查文件里引源文件行号时由脚本读出。
3. 结论为 CLEAN 时发送：先 check 再 send，各一次，输出原样存入 `records\`。结论为 REVISE 时不发送，交付后停下。

## 2 约束、验收、授权

上一份派发 [C07] 的第 2 节（约束）、第 3 节（验收性质与要防的失误）、第 5 节（授权）继续适用，其中的问询包、发送脚本、审查文件与目录换成本派发所指的。发送脚本 [C02] 是你上一轮的流式脚本改了钉住的摘要、文件名与输出目录，并在写预留文件之前先建输出目录；发送前照你上一轮的做法在副本上走一遍拒绝用例。

禁读清单换成：假设与推理台账与研究日志；`T5\cl698_strengthening_cross_model\`、`T5\cl699_rulings_1139_strengthening\`、`T5\cl700_planted_signal_design\`、`T5\cl701_planted_signal_sealed\`、`T5\cl702_planted_signal_codex_answer\`。这些地方有审查方对这项对照的初始设计，读了你就不再是独立的审查者。

要防的失误：把你自己认为该用的档位或信号形式写进审查文件；替回答者补事实后改包。看不懂或拿不准的地方停下问，不要猜。

## 3 交付

`PRE_SEND_REVIEW_CL703.md`；`records\` 下的原始输出；发送了才有的 fable 文件；简短报告 `REPORT_CL703_PRESEND.md`，按核对纪律 v4 的 C 节。交付后停下。

```claims
C01 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r2.md | 5bf5dc516136b6f0911b8bfe4b7dda1c02c4ff885b4b3cdbade6b4fe18dd96b2
C02 | exec | T5\cl703_planted_signal_consultation\send_packet_cl703_stream.py | 60e18cbc1ea40fef249e24487308f27583ffc279119c6a7d8979876cf0e7f9b9
C03 | line | T5\cl703_planted_signal_consultation\send_packet_cl703_stream.py | 33 | contains "VERDICT: CLEAN"
C04 | line | T5\cl703_planted_signal_consultation\send_packet_cl703_stream.py | 24 | contains "CAP_USD = 4.0"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl703_planted_signal_consultation\CLAIMS_PACKET_PLANTED_SIGNAL_r2.txt | 2351a976667cd261ed6d07e4e39f3c95dba2e402b74d98cd3d2b2454b236c3bc
C07 | sha | T5\cl689_direction_reading_consultation\DISPATCH_CL689_PRESEND_REVIEW_AND_FABLE_CALL.md | 097cd232a16e77687c91d5e1bdbbb5c6da781e93f464fba1c403abeccd74daaa
```
