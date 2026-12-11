# CL703 r3 派发：问询包 r3 的发送前审查，与一次 Fable API 调用

级别 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [C02]
写于 2026-11-28 12:10，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C05]。收件：交付了 `REPORT_CL703_PRESEND.md` 的 Claude Code 会话。输入：本文件、问询包 r3 [C01]、发送脚本 [C02]、你的上一份审查 [C08]、上一份派发 [C07]。写入目标：`T5\cl703_planted_signal_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL703_r3.md`、`records_r3\` 目录、一份报告，以及发送脚本自己写出的文件。可能的花费：一次 API 调用，预留上限 4 美元 [C04]。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用。结论不是 CLEAN 时不发。

## 0 这项工作服务于论文的哪句话

与上一份派发相同：论文要报告登记的选择策略相对事后收益空间兑现了多少，负责人要一项植入信号的对照来回答这条策略管线能不能兑现出东西。问询要定的是对照的档位与信号形式。

## 1 上一轮之后改了什么

你的审查结论 REVISE 成立，十四条意见全部采纳，r2 作废。r3 的改动：标题与第 1 节用途段改为不含判断；第 4 节表格改为逐系统加三系统平均，由脚本从报告生成；补了可替换窗口数与零扩展、真实运行耗时与事前估计、单个动作收益相对 Δ 的占比、登记的报告量、植入测试其余策略的读数、headroom 的整行；改了合成信号与噪声的描述；Δ 的说法加了出处；问题 2 与问题 4 改了问法；第 0 节说明没有标签的句子是我们自己的描述。来源从五个文件变为五个：去掉了一份只用于旧表格的输出，加了第二阶段修订。

## 2 你要做的事，按先后

1. 第 0 步：核本派发旁的回执，再核问询包 r3 [C01] 的摘要与它的回执 [C06]。任何一项不符就停下。同目录的 r1、r2 是被取代的稿。
2. 发送前审查：把 r3 当作一份新包通读全文，查的还是那两件事：有没有倾向或引导；对七个问题而言事实有没有缺（缺的那条本可以从包里第 7 节列出的文件读到）。另外逐条写明你上一份审查 [C08] 的每条意见在 r3 里是否已处理；新加的内容有没有带进新的倾向，也在范围内。结果写成 `PRE_SEND_REVIEW_CL703_r3.md`，单独一行 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次；发送脚本读这一行 [C03]。行号由脚本读出。
3. 结论为 CLEAN 时发送：先 check 再 send，各一次，输出原样存入 `records_r3\`。结论为 REVISE 时不发送，交付后停下。

## 3 约束、验收、授权

上一份派发 [C07] 的第 2 节继续适用（它沿用的约束、验收性质、要防的失误、授权与禁读清单都不变），其中的问询包、发送脚本、审查文件与目录换成本派发所指的。发送脚本 [C02] 与你上一轮用例走过的脚本相比，只换了钉住的摘要、问询包与审查文件名、输出目录；拒绝用例在副本上再走一遍。子代理仍然允许；被权限拦下时不重试，照上一轮自己完成。

判定的尺度：只有会改变回答者作答的倾向或缺漏才决定 REVISE；其余列为可改，不决定结论。看不懂或拿不准的地方停下问，不要猜。

## 4 交付

`PRE_SEND_REVIEW_CL703_r3.md`；`records_r3\` 下的原始输出；发送了才有的 fable 文件；简短报告 `REPORT_CL703_R3_PRESEND.md`，按核对纪律 v4 的 C 节。交付后停下。

```claims
C01 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r3.md | a5a18805504597570071f5503aa6c38bd03908ee5f45bdb1373ad05f2e726736
C02 | exec | T5\cl703_planted_signal_consultation\send_packet_cl703_r3_stream.py | 01e7fe32cda230cbea558c41f37ea35895856f1443638e3ce87e3153ea83543f
C03 | line | T5\cl703_planted_signal_consultation\send_packet_cl703_r3_stream.py | 33 | contains "VERDICT: CLEAN"
C04 | line | T5\cl703_planted_signal_consultation\send_packet_cl703_r3_stream.py | 24 | contains "CAP_USD = 4.0"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl703_planted_signal_consultation\CLAIMS_PACKET_PLANTED_SIGNAL_r3.txt | ee348263499bec87d5c7525856afd1978e1c7e09ee97b2e3afb842085e2ffb8c
C07 | sha | T5\cl703_planted_signal_consultation\DISPATCH_CL703_PRESEND_REVIEW_AND_FABLE_CALL.md | d532c0617bec840721804a1032832c1852a67cf95b25492d3a210385a264b269
C08 | sha | T5\cl703_planted_signal_consultation\PRE_SEND_REVIEW_CL703.md | 9ab4ec242c8b280187227ff9ef85653a2bb83bfb02e51ad3cf4ac9401fb1eaaa
```
