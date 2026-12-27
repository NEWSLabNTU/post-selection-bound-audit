# 把关记录 CL1014：NDPNet/DenseTNT 首小时与工时差原因、清单更正；MTR WOMD 08 停因补充记录 [C01][C02][C03][C04]

Tier 1 - 判错的代价是 DenseTNT 噪声按错的速度排卡，或 MTR 08 停下时处置错；恢复途径：本件不放行任何运行，噪声正幅派发另写 [N01]。
Action: none
写于 2026-12-11 16:33，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

## 1 核对表

| 项 | 原件 | 结果 |
|---|---|---|
| 三份交付的摘要与回执 | 各自回执 [C05][C06][C07] | 三份填时后摘要与交付一致，回执 PASS，无 NO MATCH [N01] |
| 首小时：零幅三臂对 06 主账本逐位相同，负控按要求失败 | 交付第 1 节 [C08] | 以执行方回执的行内声明为据；原始比较输出我没有打开 [N01] |
| 工时倍数与剩余时间 | 原因文件第 0 节第 6 条 [C09] | 我用 Claude Science 重算：两颗全程倍数与三颗方案 A 含 O 的 357.3、496.4 h 相同，到 12-29 00:00 余 416.07 h [N01] |
| 代码与窗口构成已排除 | 原因文件第 0 节第 1、2 条 [C10] | 接受；共卡是推断，执行方已如实标注 [C11] |
| 清单更正 | 更正件 [C03] | 接受；原清单不改 [N01] |
| MTR 08 停因补充 | 补充记录 [C04] | 与 CL1013 第 1 节一致：首批爆显存等显存后从同一检查点续，同点再爆则停 [C12] |

## 2 处置

- 首小时交付与原因分析接受。DenseTNT 噪声排期按主账本实测的倍数计（三颗方案 A 含 O 357.3 至 496.4 h）[C09]，入口外推的数只在独占一张卡时成立 [C09]。
- 采纳执行方的低成本办法：正式噪声跑每窗记完成时刻、每 10 秒记卡上进程，由正式跑自己给出有无共卡的速度 [C13]。
- 噪声的范围（大幅度曲线去留、N2 是否含 O）与放在哪张卡，等我读完噪声登记条文再提；正幅派发此前不发 [N01]。
- 133 盘位腾挪以项目 NAS 为目标，方案接受；复制要单独放行，删除须负责人签字，都在正幅派发里一并处理 [C14]。
- 118 上的工时实测等待程序（任务 3）照 12-08 已交给该线的授权挂起，本件不另把关；结果出来后核其回执 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_FIRST_HOUR_20261211.md | 43215c2869b934f38a7d8495f01d4ceff7ae1e7b74f7b6d3478584901a86a3cb
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | f943c249d7041c86455488878751c2d2d1c5fa5b7e5391c76ee62aac86841ede
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211_CORR01.md | 1983555a20a59bf6d2c48382dfeaeeaaaadfca86831aa64133ecb01d7c6d7b46
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\RULING_20261211_S08_STOPS_SUPP01_CL1013.md | 06cf9fce97d636e629ffac7eb4e753bac4a4e35a94fdd5583cbfade78a942891
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_DELIVERY_N0_FIRST_HOUR_20261211.txt | 2 | contains "43215c2869b934f38a7d8495f01d4ceff7ae1e7b74f7b6d3478584901a86a3cb"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_CAUSE_LEDGER_VS_ENTRY_RATE_20261211_2.txt | 2 | contains "f943c249d7041c86455488878751c2d2d1c5fa5b7e5391c76ee62aac86841ede"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_SERVER_WORK_TO_1229_20261211_CORR01_2.txt | 2 | contains "1983555a20a59bf6d2c48382dfeaeeaaaadfca86831aa64133ecb01d7c6d7b46"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_FIRST_HOUR_20261211.md | 15 | contains "三臂逐行逐位相同，失败 0"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | 16 | contains "三颗方案 A 含 O 357.3–496.4 h"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | 11 | contains "查到：不是代码差"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | 14 | contains "推断，未用对照实测证实"
C12 | sha | T5\cl1013_coord_answers_mtr08_wfwomd\DECISIONS_CL1013_MTR08_OOM_WFWOMD_P5_ARCHIVE.md | 987d038076778103b131ded569fa2c363c844c4aa0d7c41e140564f9b683a6db
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | 87 | contains "不多占卡时"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | 100 | contains "方案（目标盘：133 项目 NAS 的 L）"
N01 | nocode | coordinator's gate record of three read-only deliveries and one executor record; starts nothing
```
