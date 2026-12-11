# CL761 派发：07 v0.13 与设计页 r8 相对 v0.12 / r7 的差异确认（给 Codex）

级别 3 - 写错的代价是签字冻结的 07 里留着改错的句子；恢复途径是签字前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-29 01:00，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `CONFIRM_CL759_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl761_supp07_v0_13_confirm\CONFIRM_CL761_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 范围

- v0.12 [C03] → v0.13 [C04]；r7 [C05] → r8 [C06]；签字前通读 [C07]；审查方把关记录 [C08]；05 冻结版 [C09]；等效样本复算输出 [C10]；22:40 裁定记录 [C11]。第 0 步核回执与摘要；不符就停下。用 `diff` 只看改动。

## 要回答的

1. 通读与把关记录里的八处改动是否落实正确，有没有改出新的错或与 05 矛盾的句子。
2. 94% 的取整方向是否对（[C10] 候选级的 ratio_weighted）。

## 交付

`CONFIRM_CL761_CODEX.md`（英文，不超过约 200 词，第一行 `VERDICT: CONFIRMED` 或 `VERDICT: REVISE`），REVISE 指出文件与行；然后停下。不提新议题，不建议新增读数；只读引用的文件，不读任何收益或标签表。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl759_supp07_v0_12_confirm\CONFIRM_CL759_CODEX.md | 23574345bdc20a1b10be3e6de3b38821a21c8d922759a20d9da8642916a8f381
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | e36a12949b0376d968aaf48ec6e425a9d3909bc438409ca7d308cba07aed54be
C04 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_13.md | 220dbdede628cd11ea9538dcc665290deec3bb5f3a7cf6755ee0f83369e53d39
C05 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r7.md | 1252ec3617b254ac6aa219a787c1757769f06008cfd20771101447c072603c33
C06 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r8.md | 4c46dc4d5ae923d2551f99e2977367f45a20fa4ff739c408f7f5a9412122c5a6
C07 | sha | T5\cl760_supp07_readthrough\READTHROUGH_SUPP07_v0_12.md | 049e99282dbd8ab2049062b3bf1b1826cd149164c512d12823345119894361ea
C08 | sha | T5\cl761_supp07_v0_13_confirm\GATE_CL760_READTHROUGH.md | 054abeee337c049fd41a66c55649829cfb520c453afee47539b0d0eef57d2f12
C09 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C10 | sha | T5\cl750_neff_recompute\recompute_neff_run1.txt | 1e7e953b62d692c822da43f84559ac8166f2b40109e2f1add27b7e118a32a8a6
C11 | sha | T5\cl748_stage0_feasibility_stop\RULINGS_2026-11-28_2240_stage0_stop.md | 21a308aff27ece44aad41173b5c2b94e90357ef4cfd360c21f4b144a2a5a11dd
```
