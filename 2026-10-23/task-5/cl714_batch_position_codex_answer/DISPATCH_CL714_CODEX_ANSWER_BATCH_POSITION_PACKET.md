# CL714 派发：作答批内位置问询包（给 Codex）

级别 1 - 写错的代价是拿回一份不能与另一位回答方并列对照的答复，损失一轮问询；恢复途径是换新文件名重发。
Action: read-only
写于 2026-11-28 14:24，审查方（写出 `REBUTTAL_CL709_TO_CODEX_r2.md` 的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C03]。收件：交付了 `REPLY_CL709_CODEX.md` [C05] 的 Codex 会话。输入：本文件、问询包 [C01]、你做过的派发 [C04]。写入目标：`T5\cl714_batch_position_codex_answer\` 下由你新建的 `ANSWER_CL714_CODEX.md` 与 `REPORT_CL714_CODEX.md`，别的文件一律不动。可能的花费：你的会话额度。

发送条件：负责人把本派发发给你，即批准你照做。负责人在问询包的发送前审查结论为 CLEAN 之后才发本派发。

## 0 这项工作服务于论文的哪句话

这是一个新题目，与你此前答的植入信号对照无关。论文的收益读数是“动作的输出减同一窗口原始输入的输出”再接标签；账本按固定批大小切块前向，装批方式会带来浮点末位的差。论文要能写明这种数值偏差够不够得着“哪个动作最好”与靠近零的读数。问询包问的是一项无标签检查怎么判、之后怎么办，见包里第 6 节的七个问题。

## 1 你要做的事

1. 第 0 步：核本派发旁的回执，再核问询包 [C01] 的摘要与它的回执 [C02]。任何一项不符就停下。
2. 读问询包全文，照它第 0 节的要求回答第 6 节的七个问题：逐题作答；全文约 1200 词；用英文；每个判断写明依据的是包里哪条摘录（标签）、一般的数值计算或统计知识，还是推测；末尾列出你需要而包里没有的事实。
3. 写进 `ANSWER_CL714_CODEX.md`，再写一份简短的 `REPORT_CL714_CODEX.md`（第 0 步结果、打开过的文件清单、破坏性命令扫描），然后停下。

## 2 约束（不可变）

派发 [C04] 的第 2 节与第 3 节继续适用，其中的问询包换成 [C01]：依据限于问询包这一个文件加你的一般知识；不打开包里点名的源文件，不检索目录，不联网，不运行代码；不改问询包的任何字节。

不得打开或列出：`T5\cl713_batch_position_consultation\` 下除问询包 [C01] 与它的回执 [C02] 之外的任何文件（那里会有另一位回答方的答复与审查记录）；`T5\cl712_batch_position_own_judgement\`、`T5\cl715_autobot_single_sample_ledger\`；T5 下名字里带 sealed 的任何目录；假设与推理台账与研究日志。

不做包里没有问的事：不写实现代码，不写测试，不替我们起草登记条文。要防的失误：把答复写成实施方案；篇幅远超要求；包里某条事实你认为不对时自行改用你认为对的版本而不说明。看不懂或拿不准的地方停下问，不要猜。

```claims
C01 | sha | T5\cl713_batch_position_consultation\PACKET_BATCH_POSITION_r1.md | 9834f86752d4bf32b4f7861b40dde8bcf20529382730db581ab0d8fc21b543cb
C02 | sha | T5\cl713_batch_position_consultation\CLAIMS_PACKET_BATCH_POSITION_r1.txt | 08dbdb08f3377b786bbf91f648c4cf3a6a0ef153d6777c31b251cd3d141dfead
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl690_direction_reading_codex_answer\DISPATCH_CL690_CODEX_ANSWER_DIRECTION_PACKET.md | 2f648f92ea6ac94c8e9f04c0aa4acafedee3eed36f4218c483ea1be2c53d786c
C05 | sha | T5\cl702_planted_signal_codex_answer\REPLY_CL709_CODEX.md | f7a4eb0d744f26f8a7e15b2ba3d58c69be09d6c20829d4bbd7da2397a47de94a
```
