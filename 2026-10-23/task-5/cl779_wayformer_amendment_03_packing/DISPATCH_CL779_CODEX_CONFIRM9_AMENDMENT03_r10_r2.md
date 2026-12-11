# CL779 check (r2; the file without r2 was refused by the commit check and is void) of one change, Wayformer Amendment 03 draft r9 to r10 (to the Codex session that wrote CONFIRM8_CL779_CODEX.md)

Tier 3 - if this is wrong, a failure after the development label read could touch the formal outputs, or the enclosure-based statements could survive a missing radius; recovered before the owner signs.
Action: read-only
Written 2026-11-30 01:24 by the CL779 reviewer (Claude). To: the Codex session that delivered `CONFIRM8_CL779_CODEX.md` [C01]. Check discipline as before [C02].

## 0 What changed

Before signing, the owner asked for one change to section 5A item 2 [C03]: the error radii are computed inside the access, after the label read, because truth coordinates are not stored (v1.0 line 280 [C06]); r9 [C05] stated the consequence of a certificate-scoring failure but not of a radius failure. r10 [C04] adds, after the sentence that defines the radii: the radii are written after the formal outputs and their digests under their own receipt or failure state; a failure to compute or write them makes unavailable the rigorous enclosures resting on them and nothing else (axis 1 "undetermined" for the readings concerned; no enclosure-validated certified count for the windows concerned); it leaves every formal output and the formal receipt unchanged, does not use up or repeat the access, and is reported with its cause [C04].

## 1 Read scope

Diff [C04] against [C05]; read [C03] and section 5A, section 4 and section 6 of [C04] as needed to judge the change. You may open, read-only, the `CLAIMS_*` receipts beside these files. Do not open truth, label, sealed, held-out, confirmation or access-log files.

## 2 Question

Is the r9 to r10 diff confined to section 5A item 2 and the title line, and does the added text create a path by which a statement r10 allows to be published is contradicted by the stored primitives or their enclosures, or a contradiction between clauses (the same MUST test as CONFIRM8)? Other remarks: NIT, one line each.

## 3 Answer

One file `CONFIRM9_CL779_CODEX.md` in `D:\Codex\2026-10-23\task-5\cl779_wayformer_amendment_03_packing\`. First line CONFIRMED or REVISE. Items marked MUST or NIT with `file:line`. Do not edit any file. Stop after writing.

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM8_CL779_CODEX.md | 51ec7f5f7bc4d5f98afc8056613af344e31dde71042b9c93c0b61c572e669ef2
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl779_wayformer_amendment_03_packing\RULINGS_2026-11-30_0121_amendment03_sign_prep_r2.md | 00b26e693ac52c8d8cc1ae2bec4d077eb6cec87a716ee3c0e3f11f72a5e9975d
C04 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C05 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r9.md | 57010a6ec8bbafe7bfb8d69a6ee3c45426af8590bb5079b02bb5a30ab761c7e3
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 280 | contains "真值坐标、逐帧误差向量、稀疏格分位不落盘"
```
