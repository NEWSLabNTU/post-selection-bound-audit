# CL720 r2 派发：零档种子数问询包 r2 的发送前审查，与一次 Fable API 调用

级别 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [C02]
写于 2026-11-28 16:36，审查方（写出问询包 r1 的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C05]。收件：交付了 `REPORT_CL720_PRESEND.md` [C09] 的 Claude Code 会话。输入：本文件、问询包 r2 [C01]、旧问询包 r7 [C10]、发送脚本 [C02]、你做过的派发 [C07]。写入目标：`T5\cl720_planted_zero_seeds_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL720_r2.md`、`records_r2\` 目录、一份报告，以及发送脚本自己写出的文件。可能的花费：一次 API 调用，预留上限 4 美元 [C04]。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用。结论不是 CLEAN 时不发。

## 0 审查方的错

你的审查成立。问询包 r1 第 2 节把拟合的可重复性写成“没有核”，而记录就在 r7 引用的来源里；我写包之前没有读到。r1 作废。你列的两条可改（计划组数、真实运行用了 GPU）也照改了。

## 1 r2 相对 r1 改了什么

- 标题加了版本说明。
- 第 2 节：“置换之间 U 的离散度”与“可重复性”拆成两条；可重复性照首轮报告与补充说明 04 的记录写，并写明覆盖范围；成本一条补了真实运行配置里的设备与线程数；计划组数逐项列出。
- 第 5 节第 4 问末句改了问法。
- claims 增加六条，指向首轮报告与补充说明 04 的原文行。
- 其余各句与 r1 相同。

## 2 你要做的事，按先后

1. 第 0 步：核本派发旁的回执，再核问询包 r2 [C01] 的摘要与它的回执 [C06]、旧问询包 [C10] 的摘要。任何一项不符就停下。
2. 发送前审查：照你做过的派发 [C07] 第 1 节第 2、3 条的两件事与尺度，对 r2 全文重做一遍，不是只看改动处。请专门看三处：第 2 节对可重复性记录的转述与它的覆盖范围，是否与来源原文相符、有没有说重或说轻；这条事实写进去之后，第 2、4 两问的问法是否反过来把回答者推向某一种做法；计划组数的逐项列法能否由第 1 节数出。结果写成 `PRE_SEND_REVIEW_CL720_r2.md`，单独一行 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次；发送脚本读这一行 [C03]。
3. 结论为 CLEAN 时发送：先 check 再 send，各一次，输出原样存入 `records_r2\`。结论为 REVISE 时不发送，交付后停下。

## 3 约束、验收、授权

你做过的派发 [C07] 的第 2 节继续适用，其中的问询包、发送脚本、审查文件、记录目录与报告名换成本派发所指的。发送脚本 [C02] 与你演练过的那份相比，换了问询包文件名与它钉住的摘要、审查文件名、用法行与文件头说明；拒绝用例在副本上再走一遍。

禁读清单照旧，并加上 `T5\cl723_cl720_presend_review_gate\` 与 `T5\cl724_planted_zero_seeds_codex_answer_r2\`。有一处放开：`T5\cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt` 这一个文件可以打开，用来核 r2 的两条成本引用；该目录其余文件仍不读。

要防的失误与上一份相同；另加一条：因为上一轮判过 REVISE 而在这一轮放松或加严尺度。尺度不变：会改变回答者作答的才决定结论。

## 4 交付

`PRE_SEND_REVIEW_CL720_r2.md`；`records_r2\` 下的原始输出；发送了才有的 fable 文件；简短报告 `REPORT_CL720_R2_PRESEND.md`，按核对纪律 v4 的 C 节。交付后停下。

```claims
C01 | sha | T5\cl720_planted_zero_seeds_consultation\PACKET_ZERO_LEVEL_SEEDS_r2.md | e31dd951def828d88217918f76b4703eda73cb6ad2e77ea053e537da3260efbd
C02 | exec | T5\cl720_planted_zero_seeds_consultation\send_packet_cl720_r2_stream.py | dae2fb7d9164e3ab66849d7fd1fe981338a1aceaf07ddbffbc97e51bc89a090d
C03 | line | T5\cl720_planted_zero_seeds_consultation\send_packet_cl720_r2_stream.py | 44 | contains "VERDICT: CLEAN"
C04 | line | T5\cl720_planted_zero_seeds_consultation\send_packet_cl720_r2_stream.py | 32 | contains "CAP_USD = 4.0"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl720_planted_zero_seeds_consultation\CLAIMS_PACKET_ZERO_LEVEL_SEEDS_r2.txt | 23bcf3142a609df01100741d7a6da49b29d05417460338dba0317eda8e6d3dd0
C07 | sha | T5\cl720_planted_zero_seeds_consultation\DISPATCH_CL720_PRESEND_REVIEW_AND_FABLE_CALL.md | 6733a764d8f965eeb08bcd975fec0e52c3ca06c19b90ae3a4de93b0c4d6dc94f
C09 | sha | T5\cl720_planted_zero_seeds_consultation\REPORT_CL720_PRESEND.md | 327b329e2c541c029d8393786d8d06ad3f2d3c4cba4200c7abf1704bf47a637c
C10 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r7.md | 370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329
```
