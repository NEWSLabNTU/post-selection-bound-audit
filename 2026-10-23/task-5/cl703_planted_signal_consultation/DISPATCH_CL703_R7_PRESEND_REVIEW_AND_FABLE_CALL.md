# CL703 r7 派发：问询包 r7 的发送前审查，与一次 Fable API 调用

级别 1 - 写错的代价是一份带倾向或缺事实的问询包被发出，得到的答复不能用，损失一次调用与半天；恢复途径是换新文件名重写问询包后重审重发。
Action: run [C02]
写于 2026-11-28 12:41，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C05]。收件：交付了 `REPORT_CL703_R3_PRESEND.md` 的 Claude Code 会话。输入：本文件、问询包 r7 [C01]、发送脚本 [C02]、你的上一份审查 [C08]、上一份派发 [C07]。写入目标：`T5\cl703_planted_signal_consultation\` 下由你新建的 `PRE_SEND_REVIEW_CL703_r7.md`、`records_r7\` 目录、一份报告，以及发送脚本自己写出的文件。可能的花费：一次 API 调用，预留上限 4 美元 [C04]。

发送条件：负责人把本派发发给你，即批准在审查结论为 CLEAN 时发出这一次调用。结论不是 CLEAN 时不发。

## 0 这项工作服务于论文的哪句话

与前两份派发相同：论文要报告登记的选择策略相对事后收益空间兑现了多少，负责人要一项植入信号的对照来回答这条策略管线能不能兑现出东西。问询要定的是对照的档位与信号形式。

## 1 上一轮之后改了什么

你的审查结论 REVISE 成立，决定性的一条与四条可补意见全部采纳。r3 作废；r4 被提交检查拒绝，r5、r6 是中间稿，都不读、不用。

r7 不是在 r3 上打补丁，是审查方把来源读完之后重写的，变动大：

- 标签来源不再出现在约束里。新的第 6.4 节明写标签来源、大小定义、档位、形式、跑哪些策略、读什么都未定；第 6.3 节只列登记事实；问题 6 分“用到已存的真实收益”与“没用到”两支问。
- 新增第 3.2 节：真实标签上已登记并跑过的两个标签变体诊断，它们的定义、结果与读法边界。
- 第 4 节补了出手窗口数、实现收益的分位数与集中度、强制出手诊断与排序版本、P_del 的预测对实现、删除侧 headroom、分数与真实收益的窗内秩相关、种子 2 的参照尺度。
- 新增第 5 节：同一开发集上后来的第二轮结果与一条机制发现。机制发现那一句没有摘录，因为它所在文件的路径被我们的引用检查工具拒绝；包里照实写了这一点。
- 新增第 6.1、6.2 节：登记的“不主张”、呈现规则、判读表里对应本结果的一行、已定的三条。
- 来源从五个文件变为十三个，另有两个只因摘录里出现了它们的摘要而被绑定。

## 2 你要做的事，按先后

1. 第 0 步：核本派发旁的回执，再核问询包 r7 [C01] 的摘要与它的回执 [C06]。任何一项不符就停下。
2. 发送前审查：把 r7 当作一份新包通读全文，查的还是那两件事：有没有倾向或引导；对七个问题而言事实有没有缺（缺的那条本可以从包里第 8 节列出的十三个来源读到）。新加的第 3.2、5、6 节本身有没有把回答者推向某一种设计，在范围内，请专门看：例如第二轮结果与机制发现的取舍和写法、第 6.2 节三条的写法、问题 6 的两支。结果写成 `PRE_SEND_REVIEW_CL703_r7.md`，单独一行 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，全文出现一次；发送脚本读这一行 [C03]。行号由脚本读出。
3. 来源多了，其中首轮结果报告与第二轮留出登记很长。读的范围由你定，但审查文件要写明每个来源读了全文还是哪些部分；“事实有没有缺”的结论只对你读过的范围下。没有标签的句子是审查方自己的描述，你能从来源核到的就核，核不到的列出来，不因此单独判 REVISE。
4. 结论为 CLEAN 时发送：先 check 再 send，各一次，输出原样存入 `records_r7\`。结论为 REVISE 时不发送，交付后停下。

## 3 约束、验收、授权

第一份派发 [C07] 的第 2 节继续适用（它沿用的约束、验收性质、要防的失误、授权与禁读清单都不变），其中的问询包、发送脚本、审查文件与目录换成本派发所指的。发送脚本 [C02] 与你上一轮用例走过的脚本相比，只换了钉住的摘要、问询包与审查文件名、输出目录；拒绝用例在副本上再走一遍。子代理仍然允许；被权限拦下时不重试。

禁读清单补一项：同目录的 `GATE_CL703_*` 把关记录及其回执，里面有审查方对这一轮的判断。

判定的尺度不变：只有会改变回答者作答的倾向或缺漏才决定 REVISE；其余列为可改，不决定结论。看不懂或拿不准的地方停下问，不要猜。

## 4 交付

`PRE_SEND_REVIEW_CL703_r7.md`；`records_r7\` 下的原始输出；发送了才有的 fable 文件；简短报告 `REPORT_CL703_R7_PRESEND.md`，按核对纪律 v4 的 C 节。交付后停下。

```claims
C01 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r7.md | 370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329
C02 | exec | T5\cl703_planted_signal_consultation\send_packet_cl703_r7_stream.py | ae94936a5f527afc81826ef5177f2697b43bf979c4b2a376a3f16e6122824477
C03 | line | T5\cl703_planted_signal_consultation\send_packet_cl703_r7_stream.py | 33 | contains "VERDICT: CLEAN"
C04 | line | T5\cl703_planted_signal_consultation\send_packet_cl703_r7_stream.py | 24 | contains "CAP_USD = 4.0"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl703_planted_signal_consultation\CLAIMS_PACKET_PLANTED_SIGNAL_r7.txt | 37082544effa355d42cfe86ee5e0827068c9ce4894f70636308444dda8c11015
C07 | sha | T5\cl703_planted_signal_consultation\DISPATCH_CL703_PRESEND_REVIEW_AND_FABLE_CALL.md | d532c0617bec840721804a1032832c1852a67cf95b25492d3a210385a264b269
C08 | sha | T5\cl703_planted_signal_consultation\PRE_SEND_REVIEW_CL703_r3.md | d91cfe504f3ddc396715e1074c136ad3163a832e5a87c387947e2ff0d3b95e53
```
