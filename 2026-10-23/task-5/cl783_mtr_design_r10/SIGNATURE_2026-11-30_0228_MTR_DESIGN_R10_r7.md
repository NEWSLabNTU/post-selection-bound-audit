# 签字记录：MTR 设计页 r10（_r7）（负责人 02:28）

Tier 3 - if this is wrong, the registered MTR packing clauses and configuration are not the bytes the owner signed; recovered by the digest check below before the first MTR ledger is built.
Action: none
Written 2026-11-30 02:29 by the CL779 reviewer. The signature is recorded here, outside the file it binds.

## 1 负责人原话

“签字：MTR 设计页 r10（_r7），按以下精确字节；连同其中第 10 节第 3.6 条对 S4(b) “Top-1 相同”条件的取代；8.6 节不在本次签字内，MTR 第一个标签前另签。”

## 2 所绑字节与范围

- MTR 设计页 r10 `_r7` [C01]，签字时盘上摘要与负责人所写相同（签字后重算）。
- 一并生效：第 10 节 MTR 评估装批条款（绑定已签的修订 03 r10 [C02]）、第 11 节配置与工程改动，以及第 10 节第 3.6 条对偏离草稿 S4(b) 中“Top-1 序号相同”条件的取代（只在装批比较里取代；0.1 mm 调查线与 1 mm 坐标线照旧）[C03]。
- 不在本次签字内：8.6 节第二轮与噪声对照的结果区间，MTR 第一个标签之前另签。
- 复审来历：整页复审 [C04] 与差异确认 [C05]，把关记录 [C06][C07]。

```claims
C01 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C03 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 38 | contains "通过条件是不超过 1 mm 且 Top-1 序号相同"
C04 | sha | T5\cl783_mtr_design_r10\REVIEW_CL783_CODEX.md | eb8fd6b176db0ee7d7231b1ac8bb09504da7757a733a8ba0cbdfa9c50684d864
C05 | sha | T5\cl783_mtr_design_r10\CONFIRM_CL783_CODEX.md | 393f23245c1bd03d393fea457a96247b39deb481e0dc54f178e2654b1937b69d
C06 | sha | T5\cl783_mtr_design_r10\GATE_CL783_CODEX_REVIEW_r2.md | 24a046d8ffb192e883d29bad6c99dfb60066c24d387ad9bb96a0a908d9ac021a
C07 | sha | T5\cl785_wayformer_amendment_02_r4\GATE_CL785_REVIEW_AND_CL783_CONFIRM_r2.md | c7e35bf3d085c987075792c5e43d5f1ff7904dbb2b5a64113186fd8ab2c95ffe
```
