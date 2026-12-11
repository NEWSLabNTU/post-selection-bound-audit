# CL765 派发：CL417 M_Y 训练终态原件的一次只读取回与本机复核

级别 1 - 写错的代价是在一条终态记录没有在本机核过的 M_Y 上开始准备暴露对的评估讨论；恢复途径是这些记录由运行长期保存，可随时重取重核，在任何打分之前都来得及。
Action: read-only
写于 2026-11-29 09:50，旧主审查会话（写出 CL645 把关记录 [C03] 的那个），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C09]。收件：交付了 SSH 3130 号只读采样 [C01][C02] 的会话。本文件由负责人发出时生效。输入：该采样的原始输出与回执 [C01][C02]；M_X 那次取回用的两份脚本 [C04][C05]（作样式参照，不是要你原样复用）。写入目标：`T5\cl765_cl417_my_terminal_and_handoff\` 下你新建的子目录与报告。下游：新审查会话对 M_Y 终态的把关，以及之后暴露对评估的讨论。可能的花费：一次只读连接，不占卡。

## 1 为什么要取

3130 号采样 [C10] 是执行方在服务器上算好的摘要，审查方没有连服务器，核到的是摘要字段。M_X v3 结束时做过一次原件取回并在本机复核 [C03]；M_Y 要有同样的一份，审查方才能在本机核原件。

## 2 要取回的东西（一次只读连接，逐件带 SHA-256 与字节数）

路径以 3130 号请求里你自己用的为准：

1. M_Y 的 `code/job/terminal.json`。
2. M_Y 本次运行的 `run_record.json`。
3. M_Y 的 `RUN_LINEAGE.jsonl` 全文。
4. P2 步骤封存的两臂样本数与 T1 两项 r 的那份记录（设计 [C06] 的 T1 条 [C08]）。它若已在本机，给出本机路径与摘要即可，不必再取。

另请在报告里各用一句话回答，没有的就写“没有”：

- 甲：M_Y 的步日志与暴露日志，有没有一份已登记的工具做过验收；有的话，工具路径与摘要、输出路径与摘要。
- 乙：M_Y 的 `terminal.json` 里 `disturbed` 与受影响轮次两栏的值（原样抄出，不解释）。

## 3 本机复核要成立的性质

由你写复核脚本并在首次运行前记下它的摘要。每条性质给一个应当通过的情形和一个改动单一字段后应当失败的情形。

| 性质 | 它保护什么 | 检查应当失败的情形 |
|---|---|---|
| 传输完整：每件解码后的摘要与字节数等于服务器端打印的值，连接回执的三项摘要与返回码自洽 | 本机核的是原件而不是损坏的副本 | 任一件改一个字节 |
| 终态一致：`terminal.json` 的状态与结果等于 3130 号采样里的两栏 [C10] | 采样摘要没有读错文件 | 状态栏换成别的值 |
| 身份一致：`run_record.json` 的运行身份与 lineage 里的运行开始记录指向同一次运行，且 lineage 里运行开始记录为一条 | 取回的是本次 M_Y 而不是别的运行 | 身份串改一个字符，或多出一条运行开始记录 |
| 检查点记录完整：lineage 里检查点完成记录的轮次为 1 到 100 各一条；每条的全局步等于轮次乘以每轮步数（每轮步数取末轮全局步除以 100，须为整数）；每条带 64 位十六进制摘要 | 设计要求取末轮并保留正式 lineage [C06] | 删去一轮、重复一轮、某条步数加一、某条摘要缺失 |
| 末轮摘要一致：lineage 第 100 轮的检查点摘要等于 `terminal.json` 记的最后完整检查点摘要 | 之后评估绑定的是同一个文件 | 两处摘要任改一位 |
| lineage 末尾完整：文件以换行结束 | 没有写了一半的尾行 | 去掉末尾换行 |

你认为还缺的性质可以加，至多三条，各写明它防的是什么损失。

## 4 约束

- 不启动、不停止、不改动任何进程；不向服务器写入、删除任何东西；不动别人的进程。
- 不读任何 dev、确认集、封存或留出的标签与分数；不读检查点文件的内容，也不为它们重新算摘要（用 lineage 里已记的）。
- 一次连接；每件读取设字节上限；路径不跟随符号链接。超上限就停下报告，不分段绕过。
- 连接日志包装器若拒收请求，停下报告，不改写请求去绕过它的扫描。
- 工程问题（编码、超时、本机脚本的毛病）你在上述约束内自行解决并在报告里记一笔，不必停下来问。
- 取回的原件与 3130 号采样有任何不符：保存首次输出，停下报告，不自行解释，不改脚本重跑到通过。

## 5 交付

`T5\cl765_cl417_my_terminal_and_handoff\originals_<连接号>\`（原件、清单），复核脚本及其首次输出，以及一份报告：前提清单（由共用扫描脚本生成）、第 2 节两句回答、第 3 节每条性质的结果、你没有核的东西。

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3130_10.4.42.241\stdout.txt | 9559e52c843e2aed7cbf6bbf398a7b367c07dc96c778ea4a75a544a4020e746e
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3130_10.4.42.241\meta.json | 8a5247ed62945b4d8ed9e787370b6bc3d715868f2f2140ea2e44e6c829887524
C03 | sha | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 529c0609dd054aaab39eebbaab63853f0f586d46f97f4ceb32103f282f2e06ff
C04 | sha | T5\cl645_cl417_mx_v3_terminal\read_241_final_originals_once.sh | 7e80a8592813f03a9852a584bcbbbaa1ed11b0aa71e46759f7244f7a1edfc906
C05 | sha | T5\cl645_cl417_mx_v3_terminal\verify_final_originals_3030.py | f7b5168b85e00e551e6cb9ff8031d29b390ac347f3524b577084f6fadf611e58
C06 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C08 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 114 | contains "任一 r > 0.10 即在开训前停下报告"
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3130_10.4.42.241\stdout.txt | regex "terminal": "completed_finished", "terminal_result": "finished" | exactly 1
```
