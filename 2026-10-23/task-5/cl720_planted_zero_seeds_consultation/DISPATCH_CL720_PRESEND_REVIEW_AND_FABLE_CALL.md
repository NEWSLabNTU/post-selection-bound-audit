# CL720 派发：零档种子数问询包的发送前审查，与一次 Fable API 调用

级别 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [C02]
写于 2026-11-28 15:55，审查方（写出把关记录 `GATE_CL717_CL711_MAP_COUNTS_r2.md` 的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C05]。收件：交付了 `REPORT_CL713_PRESEND.md` [C09] 的 Claude Code 会话。输入：本文件、问询包 [C01]、它引用的旧问询包 r7 [C10]、发送脚本 [C02]、你做过的派发 [C07]。写入目标：`T5\cl720_planted_zero_seeds_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL720.md`、`records\` 目录、一份报告，以及发送脚本自己写出的文件。可能的花费：一次 API 调用，预留上限 4 美元 [C04]。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用。结论不是 CLEAN 时不发。

## 0 这项工作服务于论文的哪句话

这是你审过的植入信号对照（问询包 r7）的后续。负责人今天同意了对照的设计，并要求设计页把“真实运行对零档”列为一项预先写定的读数，零档种子数送问询 [C11]。论文要能写：登记的策略管线在真实收益上兑现的量，与特征和收益之间的联系被置换切断之后同一条管线兑现的量相比，分得开还是分不开。问询要定的是这项读数比什么、真实那一侧怎么取、零档跑几次置换以及这个数怎么推导。

## 1 你要做的事，按先后

1. 第 0 步：核本派发旁的回执，再核问询包 [C01] 的摘要与它的回执 [C06]、旧问询包 [C10] 的摘要。任何一项不符就停下。
2. 发送前审查：通读问询包 [C01] 全文，并对照旧问询包 r7 里它引用的各节。查两件事，别的不查。一是有没有倾向或引导（措辞、事实的取舍与先后、六个问题的问法是否把回答者推向某一种做法）；二是对这六个问题而言事实有没有缺，或与 r7 里的数对不上。请专门看三处：第 1 节对“已同意的设计”的转述是否夹带了对本次问题的倾向；第 2 节关于拟合能否逐位重复、置换之间 U 的离散度这两条写的是“没有核”，这样写是否足以让回答者作答；第 5 节第 1 问括号里举的三种形式是否构成引导。结果写成 `PRE_SEND_REVIEW_CL720.md`，单独一行 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次；发送脚本读这一行 [C03]。审查文件里引源文件行号时由脚本读出。
3. 各来源读的范围由你定，审查文件写明每个来源读了全文还是哪些部分；“事实有没有缺”的结论限于你读过的范围。没有标签的句子是审查方自己的描述，你能从来源核到的就核，核不到的列出来，不因此单独判 REVISE。
4. 结论为 CLEAN 时发送：先 check 再 send，各一次，输出原样存入 `records\`。结论为 REVISE 时不发送，交付后停下。

## 2 约束、验收、授权

你做过的派发 [C07] 的第 2 节继续适用（约束、验收性质、要防的失误与授权），其中的问询包、发送脚本、审查文件与目录换成本派发所指的。发送脚本 [C02] 与你上一轮用例走过的那份相比有三处不同：钉住的摘要与文件名换了；发给模型的内容是新问询包后面接上旧问询包 r7，两份各自钉住摘要；用法行里的脚本名换了。拒绝用例在副本上再走一遍，并加一例：r7 的字节被改动一处时脚本拒绝。子代理仍然允许；被权限拦下时不重试。

禁读清单：假设与推理台账与研究日志；`T5\cl719_planted_zero_seeds_own_judgement\`、`T5\cl721_planted_zero_seeds_codex_answer\`、`T5\cl709_planted_signal_answers_gate\`、`T5\cl700_planted_signal_design\`；T5 下名字里带 sealed 的任何目录；设计页各稿。这些地方有审查方对这项读数的判断，读了你就不再是独立的审查者。

判定的尺度：会改变回答者作答的倾向或缺漏才决定 REVISE；其余列为可改，不决定结论。要防的失误：把你自己认为该用的统计量、次数或线写进审查文件；替回答者补事实后改包。看不懂或拿不准的地方停下问，不要猜。

## 3 交付

`PRE_SEND_REVIEW_CL720.md`；`records\` 下的原始输出；发送了才有的 fable 文件；简短报告 `REPORT_CL720_PRESEND.md`，按核对纪律 v4 的 C 节。交付后停下。

```claims
C01 | sha | T5\cl720_planted_zero_seeds_consultation\PACKET_ZERO_LEVEL_SEEDS_r1.md | 0b8aa23309c697e96398c010ccc25b55959509d9dfec25d42e6c1a976ad6b793
C02 | exec | T5\cl720_planted_zero_seeds_consultation\send_packet_cl720_stream.py | 1a5b9232b7579b8050aa01f2db47912551b074e65b049c4ea3c36cbfd12d38ab
C03 | line | T5\cl720_planted_zero_seeds_consultation\send_packet_cl720_stream.py | 42 | contains "VERDICT: CLEAN"
C04 | line | T5\cl720_planted_zero_seeds_consultation\send_packet_cl720_stream.py | 30 | contains "CAP_USD = 4.0"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl720_planted_zero_seeds_consultation\CLAIMS_PACKET_ZERO_LEVEL_SEEDS_r1.txt | ce0caab7b22f2baecf273fcdb8176db7370d8cc6a8c487ea8094102c5a66e9e3
C07 | sha | T5\cl713_batch_position_consultation\DISPATCH_CL713_PRESEND_REVIEW_AND_FABLE_CALL.md | 69990f0622ece40be914bf082fc840d731812b82c06eda4de3cf83c7e8ef7afc
C09 | sha | T5\cl713_batch_position_consultation\REPORT_CL713_PRESEND.md | e7b64bee659f9ecdd1ad637419e6e47836cdb38910981d0441a7eca9e243f73a
C10 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r7.md | 370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329
C11 | ruling | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 13 | contains "零档种子数送问询"
```
