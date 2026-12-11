# CL767 把关记录：CL765 交付（M_Y 终态原件，SSH 3131）接受

级别 1 - 写错的代价是带着一处未发现的终态差异去准备暴露对评估；恢复途径是原件留在本机与 241，可随时重核。
Action: none
写于 2026-11-29 10:00，旧主审查会话（写出 CL765 派发 [C01] 的那个），skills 发布 `T5\cl635_skills_release_active`。本文件不批准任何运行或打分。

## 1 核对表（我用自己的脚本从本机原件重算）

| 项 | 依据 | 结果 |
|---|---|---|
| 交付回执 | [C02] | 末行 PASS |
| 连接回执 | [C03] | rc 0，三项摘要与本机文件一致 |
| 三件原件摘要 | [C04][C05][C06] | 与清单一致 |
| 终态 | [C07] | completed_finished / finished |
| lineage | [C06] | 运行开始 1 条、检查点完成 100 条；轮次 1–100 各一；全局步均为 4,111 × 轮次；每条带 64 位摘要；末尾有换行 |
| 末轮摘要 | [C06][C04] | lineage 第 100 轮与 terminal 的最后完整检查点一致 |
| T1 | [C08] | N_X 529,498，N_Y 526,206；r_samples 823/131963 ≈ 0.6237%，r_steps 13/2062 ≈ 0.6305%，均不超过 0.10；向上取整 529,498/128 = 4,137、526,206/128 = 4,111，与两臂每轮步数一致 |
| 日志验收（甲） | 交付报告 [C02] 第 19 行 | 登记工具只验收了正式 M_Y 前 73 行 |
| 扰动（乙） | [C07] | disturbed 为真，第 1 轮出现两个他人进程；策略 continue_disclose。M_X v3 同样为真（轮次之间） |

交付接受。

## 2 带给评估讨论的两件事（审查方意见，待负责人确认）

- M_X 的步日志与暴露日志由 S1 累计比对（E3、E4）全程验收过；M_Y 没有对应的全程验收，只有前 73 行。暴露检验的前提是 M_Y 训练中没有见过 Y 块的样本，所以评估之前应当用无标签、只读的方式，对 M_Y 全部 100 轮的暴露记录核一次：每条记录都属于 M_Y 保留名单，每轮条数等于 N_Y。这一条设计原文没有逐字写（我检索了冻结设计全文，没有“暴露日志”一词），是按 M_X 的做法类推的。
- 两臂都记为受扰动，按登记的 continue_disclose 处理，写进披露，不作为停止条件。

```claims
C01 | sha | T5\cl765_cl417_my_terminal_and_handoff\DISPATCH_CL765_CL417_MY_TERMINAL_ORIGINALS.md | 8a3ef613f6109f0b1c17d6a90aa9f5fa87d8cb29d1a97d53c82f8c56f0d24eeb
C02 | line | T5\cl765_cl417_my_terminal_and_handoff\REPORT_CL417_MY_TERMINAL_ORIGINALS_3131.md | 19 | contains "验收 M_Y 前 73 行步日志与暴露日志"
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3131_10.4.42.241\stdout.txt | 03e4ac93218f9342f3870fc6354b978a0631a07a4eb73d356e113de465d58ea4
C04 | sha | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\terminal.json | f127abe6d512ffb6fff3db580389e2f04349dc697654d17bb0114a17805a61ae
C05 | sha | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\run_record.json | 13ebe8d65664a25d30fea01a75c70d24b6175bdafa90ab8820d4852e31cfd03b
C06 | sha | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\RUN_LINEAGE.jsonl | c641300e5f3cb133f7aeb1c01a688977ca75e525e8dff95ef66bd1f75b8e2da3
C07 | output | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\terminal.json | regex "disturbed": true | exactly 1
C08 | sha | T5\cl417_exposure_retraining\lists\P1_P2_RESULT.json | 3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d
```
