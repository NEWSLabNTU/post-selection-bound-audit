# CL702 r7 派发：作答植入信号灵敏度对照问询包 r7（给 Codex；取代钉住 r2、r3 的两份同名派发，那两份作废）

级别 1 - 写错的代价是拿回一份不能与另一位回答方并列对照的答复，损失一轮问询；恢复途径是换新文件名重发。
Action: read-only
写于 2026-11-28 12:42，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C03]。收件：交付了 `REPLY_CL691_CODEX.md` 的 Codex 会话。输入：本文件、问询包 [C01]、你做过的派发 [C04]。写入目标：`T5\cl702_planted_signal_codex_answer\` 下由你新建的 `ANSWER_CL702_CODEX_R7.md` 与 `REPORT_CL702_CODEX_R7.md`，别的文件一律不动。可能的花费：你的会话额度。

发送条件：负责人把本派发发给你，即批准你照做。

## 0 这项工作服务于论文的哪句话

论文要报告开发集上登记的选择策略相对事后收益空间兑现了多少。负责人要一项植入信号的对照来回答“这条策略管线是不是什么都兑现不出来”。问询包问的是这项对照的档位与信号形式，见包里第 7 节的七个问题。这是一个新题目，与你此前答的读法问题无关。

## 1 你要做的事

1. 第 0 步：核本派发旁的回执，再核问询包 [C01] 的摘要与它的回执 [C02]。任何一项不符就停下。
2. 读问询包全文，照它第 0 节的要求回答第 7 节的七个问题：逐题作答；全文约 1500 词；用英文；每个判断写明依据的是包里哪条摘录（标签）、一般的统计或机器学习知识，还是推测；末尾列出你需要而包里没有的事实。
3. 写进 `ANSWER_CL702_CODEX_R7.md`，再写一份简短的 `REPORT_CL702_CODEX_R7.md`（第 0 步结果、打开过的文件清单、破坏性命令扫描），然后停下。

## 2 约束（不可变）

派发 [C04] 的第 2 节与第 3 节继续适用，其中的问询包换成 [C01]：依据限于问询包这一个文件加你的一般知识；不打开包里点名的源文件，不检索目录，不联网，不运行代码；不改问询包的任何字节。

不得打开或列出：`T5\cl703_planted_signal_consultation\` 下除问询包 [C01] 与它的回执 [C02] 之外的任何文件（那里会有另一位回答方的答复与审查记录）；`T5\cl698_strengthening_cross_model\`、`T5\cl699_rulings_1139_strengthening\`、`T5\cl700_planted_signal_design\`、`T5\cl701_planted_signal_sealed\`；T5 下名字里带 sealed 的任何目录；假设与推理台账与研究日志。

不做包里没有问的事：不写实现代码，不写测试，不替我们起草登记条文。要防的失误：把答复写成实施方案；篇幅远超要求；包里某条事实你认为不对时自行改用你认为对的版本而不说明。看不懂或拿不准的地方停下问，不要猜。

```claims
C01 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r7.md | 370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329
C02 | sha | T5\cl703_planted_signal_consultation\CLAIMS_PACKET_PLANTED_SIGNAL_r7.txt | 37082544effa355d42cfe86ee5e0827068c9ce4894f70636308444dda8c11015
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl690_direction_reading_codex_answer\DISPATCH_CL690_CODEX_ANSWER_DIRECTION_PACKET.md | 2f648f92ea6ac94c8e9f04c0aa4acafedee3eed36f4218c483ea1be2c53d786c
```
