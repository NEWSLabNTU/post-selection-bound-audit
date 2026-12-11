# 签字记录：Wayformer 修订 04 r5 与设计页 r6（负责人 18:42）

Tier 3 - if this is wrong, the registered slot-order clauses are not the bytes the owner signed; recovered by the digest check below before the first Wayformer noise-control forward and label.
Action: none
Written 2026-11-30 18:43 by the reviewer session "Wayformer装批修订审查". The signature is recorded here, outside the files it binds.

## 1 负责人原话

“签字：Wayformer 修订 04 r5（b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa）与设计页 r6（5fceac298dcbe94fcdfac04cd8527c8acb5568ef262a6579bd7643b74a3161fe），按精确字节，不再送确认。签字后照修订 02、03 的做法写签字记录并推送时间戳；此后 Wayformer 的噪声对照前向、打分和开发集标签读取才能开始。补充 07 的 AutoBot 越界份额在任何 Wayformer 噪声对照读标签之前绑定。” [N01][C01][C02]

## 2 所绑字节

- 修订 04 r5 [C01]、设计页 r6 [C02]，签字后重算的盘上摘要与负责人所写相同。
- 与冻结的计划 v1.0（405f50ad…）、修订 01（756e5335…）、修订 02 r8（691d068a…）、修订 03 r10（6dd9cd9f…）一起适用 [C03]。
- 依据的裁定：负责人 17:50 [C04]。复审来历：整页复审 [C05]、两次确认 [C06][C07]，把关记录 [C08][C09]。
- AutoBot 越界份额按负责人原话绑定为补充 07 报告的这份字节 [C10]，与本记录同批推送。

```claims
N01 | nocode | 负责人原话照录
C01 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C02 | sha | T5\cl805_wayformer_amendment_04\DESIGN_WAYFORMER_AMENDMENT04_SLOT_ORDER_20261130_r6.md | 5fceac298dcbe94fcdfac04cd8527c8acb5568ef262a6579bd7643b74a3161fe
C03 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\SHA256SUMS_push_cl786.txt | d282b703335cf27b4c9d8bdbbc96f7fa32199018645a976b68906c63e7a596b5
C04 | sha | T5\cl805_wayformer_amendment_04\RULINGS_2026-11-30_1750_amendment04_noise.md | 94668033efb2e568bb5983dbfbd3fbb65bf8ba61d802201f321a6ca4c601da4e
C05 | sha | T5\cl805_wayformer_amendment_04\REVIEW_CL805_CODEX.md | 616f0bbd22c69b88542b6533d48dc9f6d452bc88907073effc189be4c61a6fa1
C06 | sha | T5\cl805_wayformer_amendment_04\CONFIRM_CL805_CODEX.md | 4b628534a712496c001fa7561d71dd7df7ed2497d77bfcc1a86b0eda42c7eef5
C07 | sha | T5\cl805_wayformer_amendment_04\CONFIRM2_CL805_CODEX.md | 662b88201876382622f79f7f5ac0b04be883354e64801a119c4d353c315cb4c8
C08 | sha | T5\cl805_wayformer_amendment_04\GATE_CL805_CODEX_REVIEW.md | 8d942177dd785a0d1401387c811c51681f367abf8cc1dcf37dc03c135e000a20
C09 | sha | T5\cl805_wayformer_amendment_04\GATE_CL805_CODEX_CONFIRM.md | dea9b0206f9e8704876df9d34ea9167a92aaf71882e6037a001e5af6a31b7ec6
C10 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md | 3c9453a2b0c11964a3350eee18799b6a470f93789151ba4209dd1b10805fa05f
```
