# 更正：SERVER_WORK_TO_1229_20261211.md 第 43 行最后一句 [C02]

Tier 0 - 若不更正，读者会以为首小时也在共卡下跑，从而排除共卡这个解释；改正只需本文件。本线不读任何标签。
Action: none
Inputs: SERVER_WORK_TO_1229_20261211.md [C01]；首小时取回的 job.log 与 samples.txt；CAUSE_WINDOW_MIX_20261211.txt。没有访问服务器。下游：统筹看噪声工时的依据。

2026-12-11 16:05，NDPNet/DenseTNT 执行会话写。时间为 UTC+08。

本文件更正 SERVER_WORK_TO_1229_20261211.md（已交付，filled sha ce4c95e2… [C01]）第 43 行的最后一句。原文件不改写，其余各行不变。

- 原句：首小时跑时卡上也有他人的 CarlaUE4，所以不能用无人共卡来解释这个差 [C02]。
- 错在哪：这句只依据作业开跑时的一次快照（job.log 第 30、31 行 [C03][C04]）。首小时每 10 秒记一次卡上的进程，164 次采样里他人进程只出现在开头 8 次（约 80 秒），其余 156 次卡上只有 N0 自己 [C05][C06]。
- 改为：首小时基本是在没有他人共用的卡上跑的，共卡可以是差距的解释之一。现在的判断见 CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md 第 0 节：代码和窗口构成已排除；共卡是推断，未证实 [C07][C08]。
- DELIVERY_N0_FIRST_HOUR_20261211.md 第 13 行写的是开跑时卡上有他人进程 [C09][C10]。这句本身没错，但只说开跑那一刻；整段的情况以本文件为准。
- 怎么错的：写清单时只读了 job.log 开头的快照，没有读整段的 samples.txt。
- 清单里的工时数字不受影响。第 43 行的原因未查明一句 [C11]，已由上面的原因文件回答 [C07]。

SUPERSEDED-OK SERVER_WORK_TO_1229_20261211.md this file is the correction of its line 43 and binds the original on purpose

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | ce4c95e2d0eae0f8ec852ac109344eaf1d2402cfa4f03d9da36e1474126a9924
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | 43 | contains "首小时跑时卡上也有他人的 CarlaUE4 [C71][C72]，所以不能用无人共卡来解释这个差。"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 30 | contains "1955709, /var/tmp/teacup1117_carla0916/CarlaUE4"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 31 | contains "1956027, /home/teacup1117"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 58 | contains "app sets ['1955709', '1956027'] x2; ['1955709', '1956027', '1986113'] x6; ['1986113'] x156"
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\samples.txt | 61df4f5e380f7047933c5bedd3f2d9d1c94b35911af20a7548bd3f7cbfe461ac
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | f943c249d7041c86455488878751c2d2d1c5fa5b7e5391c76ee62aac86841ede
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | 14 | contains "4. 推断，未用对照实测证实：慢的段与他人在同一张卡上的计算同时出现。"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_FIRST_HOUR_20261211.md | 13 | contains "共卡：开跑时卡上有他人 teacup1117 的 CarlaUE4 与 python"
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_FIRST_HOUR_20261211.md | 43215c2869b934f38a7d8495f01d4ceff7ae1e7b74f7b6d3478584901a86a3cb
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | 43 | contains "原因未查明。"
```
