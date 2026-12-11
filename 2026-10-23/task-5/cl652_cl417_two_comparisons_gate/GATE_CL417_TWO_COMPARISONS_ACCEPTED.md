# CL652 把关记录：M_Y 的两项登记比对交付 [C01]，接受

级别 1 - 写错的代价是带着一处未发现的两臂差异把 M_Y 训完；恢复途径是比对所读的文件由运行长期保存，可随时重读重判，在任何打分之前都来得及。
Action: none
写于 2026-11-27 19:42，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C02]。收件：负责人，以及交付了两项比对报告 [C01] 的会话。输入：该报告 [C01]、两次只读连接的原始输出与回执 [C03][C04][C05][C06]、两份判定输出 [C07][C08]、执行方的检查脚本 [C09]、派发 r4 [C10]。写入目标：本文件与回执。下游：M_Y 训完后的打分决定。可能的花费：无。

## 结论：接受

| 项 | 我做的核对 | 结果 |
|---|---|---|
| 发出去的就是登记的那两份脚本 | 两次连接回执里的请求摘要，分别等于派发绑定的两份脚本的摘要 [C05][C06][C10] | 相同 |
| 判定可复现 | 我在本机用同两份判定器对两份原始输出各重跑一次，输出与执行方保存的判定输出逐字节相同（乙的判定器内含本机绝对路径，我替换路径后运行，再还原路径比较） | 相同，两项都以 `ALL_HOLD` 结束 [C07][C08] |
| 甲：smoke 对正式首批 | smoke 有 73 个完整行、无残行；步记录与暴露记录各 73 行逐行相等；E1、E2 各四个字段相等；smoke 无检查点，E5 为 NONE；b3 的运行目录不存在，按从未运行接受 | 通过 [C03][C07] |
| 乙：两臂初始记录 | 两臂各 123 个参数条目；重算的参数摘要相同，且等于 11-22 重建记录里两臂各自的值；状态文件字节数与摘要相同；I1 至 I9 两臂各自通过，X1 通过 | 通过 [C04][C08] |
| 我在派发里提醒的截断假象 | 在乙的原始输出里查截断标记 | 0 处，未发生 |
| 两份原始输出有无报错行 | 查 `X_ERROR` | 无 |

到此，负责人 11-23 就初始权重所定条件里，“两臂各自在正式运行里记录初始参数、直接相比”一项已有实测并通过：两臂的初始参数逐条目相同。smoke 用未修订入口、正式运行用带记录的修订入口，前 73 步的步记录与暴露记录逐行相同，说明这次只加记录的修订没有改变训练数值（范围：这 73 步）。

本文件不放行任何 dev 打分，不放行任何受保护标签的读取。M_Y 是否训完，以作业自己的终态文件为准。

## 我读了什么

报告全文、检查脚本的前 70 行（工具与摘要绑定、包装器规则检查、回执核对部分）、两份判定输出全文、两份原始输出的框架行与关键行（甲的全部 A、B、R 行；乙的 R 行与各臂的根目录、记录、重算、状态文件行，及条目行计数）。乙的原始输出里逐条目的 246 行我没有逐行读，由判定器的 X1 条目比较与我的重跑覆盖。服务器上的状态是执行方读数。

```claims
C01 | sha | T5\cl650_cl417_my_launched\REPORT_CL417_TWO_COMPARISONS_r4.md | ce9d715055ca78398b592e004371706e4d8042e6d882f7e82a694e35bfd70ee2
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3040_10.4.42.241\stdout.txt | 33de72eb9c117bed7cefcdf6d63cd22cf2d4a5c3130a7f80ab3235702a9cdb91
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3041_10.4.42.241\stdout.txt | bef072d45cd46ea4ed668152ad5daa2b16c0bfdebcc6cda6f40f5dc061d63e4e
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3040_10.4.42.241\meta.json | regex d7a272705519bc033d948c81a6153621e52d82a35e9d429b3e17794e66c39972 | exactly 1
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3041_10.4.42.241\meta.json | regex 9ea6ec72adddfdad8aaebd1d85b76a51b5e87ad60b5f8a98ea11b4e9631252e0 | exactly 1
C07 | sha | T5\cl650_cl417_my_launched\comparison_r4_smoke_3040\judge_stdout.txt | 0e3bc6ce1d31fe2cf8b8036a943e1aa2af9d616f664eb9a847929f5ae250e4d2
C08 | sha | T5\cl650_cl417_my_launched\comparison_r4_init_3041\judge_stdout.txt | c1d169c6df502743b4e2091fea925ecfcae1d2c5f0718edc4a0b592ea0e7ce7e
C09 | sha | T5\cl650_cl417_my_launched\check_two_comparisons_r4.py | 07c3449174cbe3632c7008df4137694ac997fe6c29ed64494ddfc32b00f090d6
C10 | sha | T5\cl650_cl417_my_launched\GATE_CL417_MY_LAUNCHED_AND_TWO_COMPARISONS_r4.md | 396f46fe91d5b6e78e81e9b59b3a2e491096538a81efb301a360d7c819ec5cd1
```
