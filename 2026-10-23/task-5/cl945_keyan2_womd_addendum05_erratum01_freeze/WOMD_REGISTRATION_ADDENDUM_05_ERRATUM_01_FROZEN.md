# WOMD 训练与评估登记稿 v1.0 补充说明 05 勘误 01（冻结版）

**冻结于 2026-12-05 01:30（UTC+08:00）**，依据负责人 2026-12-05 01:28 的裁定（`cl945_keyan2_womd_addendum05_erratum01_freeze\RULINGS_2026-12-05_0128_womd_addendum05_erratum01.md`）。正文与勘误草稿 r4（`cl933_keyan2_heldout_v1_1_candidates_r8\ERRATUM_01_DRAFT_r4_WOMD_ADDENDUM_05.md`，SHA-256 `90babd4b9d554a4e720bb55d2432638280a6517e4b82d203fb3d9266748cc727`）相同，改动有三处：本标题；本段；下面“草稿原文的抬头”一行（原为一级标题，去掉了行首的井号）。自该行之后，以下全文与 r4 第 2 行以后逐字节相同。正文里“草稿”“未冻结、未推送”等字样是草稿的历史文字，冻结状态以本段为准。第 4 节所说随留出登记 v1.1 的推送一并打时间戳是当时的建议；本勘误在留出登记 v1.1 的推送之后单独推送。

草稿原文的抬头：WOMD 登记补充说明 05 勘误 01（草稿 r4，未冻结、未推送）

级别 1 - 一份勘误草稿；写错的代价是勘误本身再出错，推送前由负责人的裁定改正。本件不改补充说明 05 冻结件的任何字节，不放行任何运行或真值读取。
Action: none
写于 2026-12-05 00:55（UTC+08:00），统筹会话「科研（2）」。r4 替换草稿 r2 [C20] 与其后的 r3，两者与第一版 [C14] 都作废。r4 相对 r2 的全部变动有四处：标题里的版次；本段；第 1 节里说明五处所在位置的一句（照 Codex 会话对派发 CL928 的核查给的替换句；该核查的文件夹名含受保护词，本稿不绑它的摘要）；声明块新增 C20 一行。其余与 r2 逐字相同。r2 相对第一版的改动依据跨家族核查记录 [C15]。[N01]

## 1 范围

补充说明 05 冻结件 [C01] 已随登记仓库的提交 6a6fee3b161025b028008cfd17b1e3690ae2cca1 推送，字节不能改。本勘误逐句列出回查找到的五处，每处给原句、对照的出处与更正。五处都是事实叙述：第 0 节依据的裁定一处，第 6 节“不登记的量”一处，第 7 节“披露”第 1 条三处，其中前两处在同一句内。第 2 至 5 节登记的定义、带、读法、核对与门槛没有一处受影响。[N01]

## 2 五处

1. 第 7 节披露第 1 条写“第三个系统的点值为零” [C02]。原始报告里该系统的超出部分是 −0.01878722 mm，带 −1.11324268 至 1.07566823 [C03][C04][C05]。更正为：第三个系统的点值为 −0.019 mm，带 −1.114 至 1.076（端点向外取整）。[N02]
2. 同一条写“名义 98.75% 日级带 0.111 至 1.781” [C06]。原始报告里下端是 0.11092149，上端是 1.78063847 [C07][C08]；下端写成 0.111 是向内取整。更正为：0.110 至 1.781（端点向外取整）。同一条的 60.7% 与 0.946 mm 与原始报告相符 [C09][C10]。[N02]
3. 第 6 节写 S(F0) 输出与 N6 输出之间的位移“负责人已裁定不为它改读取器” [C11]。台账记的负责人 12-04 21:02 原话，是对“位移改为所选动作到原生输出的 ADE，并列报两个量的超出部分”回“同意” [C16]。“不为前一种位移改读取器”是统筹建议里写的理由 [C12]，不是负责人单独作的裁定。更正为：负责人同意改用所选动作到原生输出的位移；统筹的建议里写明不为前一种位移改读取器。[N02]
4. 第 7 节披露第 1 条末句写“WOMD 的评估真值在本稿冻结时没有被读过” [C13]。统筹写这句时的依据是假设与推理台账的记载。WOMD 评估真值的访问日志对统筹是不打开的路径，统筹没有直接核对它。更正为：据台账，AutoBot WOMD 的确认性读取在本稿冻结时尚未进行；访问日志本身统筹没有核对。[N02]
5. 第 0 节写依据的三句负责人裁定“冻结裁定时一并确认” [C17]。台账记负责人 12-04 22:08 的原话是“冻结” [C18]；对这三句的转述，台账记的是“负责人未另作更正，按相符处理”，并注明这是审查方的补充 [C19]。三句裁定各自成立，错在把审查方的判断写成了负责人的一次明示确认。更正为：（12-04，由「模态翻转做强」转述；负责人 22:08 裁定冻结，未另作更正，审查方据此按三句相符处理）。[N02]

## 3 成因（统筹的错）

第 1、2 处：统筹没有把披露里的每个数对到执行方的原始报告，用的是另一个会话把关记录里的文字与取整。第 3、5 处：把统筹自己的建议或判断写成了负责人的裁定或确认。第 4 处：把一个没有直接核对的事实写成了陈述句。[N01]

## 4 推送

本勘误推送与否、何时推送，由负责人裁定；统筹的建议是随留出登记 v1.1 的那次推送一并打时间戳，早于读取器放行。[N01]

```claims
C01 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C02 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 80 | contains "第三个系统的点值为零"
C03 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "-0.01878722"
C04 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "-1.11324268"
C05 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "1.07566823"
C06 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 80 | contains "0.111 至 1.781"
C07 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "0.11092149"
C08 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "1.78063847"
C09 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "60.716395%"
C10 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "0.94577998"
C11 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 76 | contains "负责人已裁定不为它改读取器"
C12 | sha | T5\cl902_keyan2_reply_displacement_draft\REPLY_CL902_DISPLACEMENT_DRAFT_FACTS.md | 01647040079fd3d1a12e90673eac4756b189a698ccf2921b63d43ed544f3a9b1
C13 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 80 | contains "没有被读过"
C14 | sha | T5\cl921_keyan2_erratum01_womd_addendum05_draft\ERRATUM_01_DRAFT_WOMD_ADDENDUM_05.md | b62ad8cbddc88aa60312ccdd9a45188e08cc8d5fa7dfd359a66ac99d01655c5e
C15 | sha | T5\cl923_autobot_independent_check\CHECK_CL923_ERRATUM_01.md | 0d0474263ae146b494b7179ae4d089e334315f9fead91511eb029eacf7a82fdd
C16 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4658 | contains "负责人 21:02 原话"
C17 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 15 | contains "冻结裁定时一并确认"
C18 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4686 | contains "负责人 22:08 裁定“冻结”"
C19 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4689 | contains "负责人未另作更正，按相符处理"
C20 | sha | T5\cl927_keyan2_erratum01_draft_r2\ERRATUM_01_DRAFT_r2_WOMD_ADDENDUM_05.md | d63300b8a33de58c306c747bc12e0d280b47a3da69043b4d1c23c43287449dd9
N01 | nocode | 勘误的范围、成因与推送安排；不是对代码行为的断言
N02 | nocode | 逐处的原句、出处与更正；所引的原句、数字与负责人原话各有 C 声明
```
