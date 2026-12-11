# WOMD 登记补充说明 05 勘误 01（草稿，未冻结、未推送）

级别 1 - 一份勘误草稿；写错的代价是勘误本身再出错，推送前由负责人的裁定改正。本件不改补充说明 05 冻结件的任何字节，不放行任何运行或真值读取。
Action: none
写于 2026-12-05 00:12（UTC+08:00），统筹会话「科研（2）」。起因：负责人 12-05 00:08 指出冻结件披露里的数字不准，要求回查。[N01]

## 1 范围

补充说明 05 冻结件 [C01] 已随登记仓库的提交 6a6fee3b161025b028008cfd17b1e3690ae2cca1 推送，字节不能改。本勘误逐句列出回查找到的四处，每处给原句、对照的出处与更正。四处都在第 6 节“不登记的量”与第 7 节“披露”里；第 2 至 5 节登记的定义、带、读法、核对与门槛没有一处受影响。[N01]

## 2 四处

1. 第 7 节披露第 1 条写“第三个系统的点值为零” [C02]。原始报告里该系统的超出部分是 −0.01878722 mm，带 −1.11324268 至 1.07566823 [C03][C04][C05]。更正为：第三个系统的点值为 −0.019 mm，带 −1.114 至 1.076（端点向外取整）。[N02]
2. 同一条写“名义 98.75% 日级带 0.111 至 1.781” [C06]。原始报告里下端是 0.11092149，上端是 1.78063847 [C07][C08]；下端写成 0.111 是向内取整。更正为：0.110 至 1.781（端点向外取整）。同一条的 60.7% 与 0.946 mm 与原始报告相符 [C09][C10]。[N02]
3. 第 6 节写 S(F0) 输出与 N6 输出之间的位移“负责人已裁定不为它改读取器” [C11]。台账记的负责人 12-04 21:02 原话，是对“位移改为所选动作到原生输出的 ADE，并列报两个量的超出部分”回“同意”。“不为前一种位移改读取器”是统筹建议里写的理由 [C12]，不是负责人单独作的裁定。更正为：负责人同意改用所选动作到原生输出的位移；统筹的建议里写明不为前一种位移改读取器。[N02]
4. 第 7 节披露第 1 条末句写“WOMD 的评估真值在本稿冻结时没有被读过” [C13]。统筹写这句时的依据是假设与推理台账：AutoBot WOMD 的确认性读取到 12-04 没有进行。WOMD 评估真值的访问日志对统筹是不打开的路径，统筹没有直接核对它。更正为：据台账，AutoBot WOMD 的确认性读取在本稿冻结时尚未进行；访问日志的条数由执行方在读取器放行前报告。[N02]

## 3 成因（统筹的错）

第 1、2 处：统筹核了交付文件的摘要与行声明，却没有把披露里的每个数对到执行方的原始报告，用的是另一个会话把关记录里的文字与取整。原始报告当时就在本机，统筹在每一轮都把它列在“没读”里。第 3 处：把自己建议里的理由写成了负责人的裁定。第 4 处：把一个没有直接核对的事实写成了陈述句。[N01]

## 4 推送

本勘误经负责人裁定后，随留出登记 v1.1 的那次推送一并打时间戳，早于读取器放行。[N01]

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
N01 | nocode | 勘误的范围、成因与推送安排；不是对代码行为的断言
N02 | nocode | 逐处的原句、出处与更正；所引的原句与数字各有 C 声明，负责人原话取自假设与推理台账
```
