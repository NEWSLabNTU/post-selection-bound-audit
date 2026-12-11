# CL755 派发：补充说明 07 v0.8 与设计页 r3 相对你终核过的 v0.6 / r1 的差异确认（给 Codex）

级别 3 - 写错的代价是冻结一份没有正确落实终核意见、或新加的对齐读数推导有错的登记补充；恢复途径是冻结前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-29 00:16，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `REVIEW_CL753_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl755_supp07_v0_8_confirm\CONFIRM_CL755_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 1 范围（只核差异）

- 旧稿：07 v0.6 [C03]、设计页 r1 [C04]（你终核的对象）。新稿：07 v0.8 [C05]、设计页 r3 [C06]。审查方对你终核的逐条处理 [C07]；22:28 裁定补记 [C08]；负责人 00:14 裁定 [C09]；跨角色覆盖的计算 [C10][C11]。
- 第 0 步：核回执与 [C01]–[C11] 的摘要；任何一项不符就停下。
- 用 `diff` 比新旧稿，只看改动的部分与它们引起的前后矛盾。

## 2 要回答的

1. 你终核的每一条，在 [C07] 里的处理（采纳、部分采纳、不采纳）是否在新稿里落实正确；对“不采纳”的一条（置换重新分配尾部，理由：是零假设本身）你是否同意，不同意给理由。
2. 新加的第 3 节第 8 项：β_F = Σ w·x̃·F ÷ Σ w·F²、k_F = β_F · A(F) ÷ Δ，说“真实背景在 F 方向上的投影恰等于 05 档位下 k_F 倍 Δ 的同形植入”——对 05 第 2 节第 3、4、6 项的定义（中心化、A 的三级聚合与最大值、档位 a_k = k·Δ ÷ A(F)）是否成立；加权与 05 的训练权重是否一致；对齐句与“不能写”是否超出这个量能说的。
3. 新稿里有没有新的数学错误、与 05/06/推导 v1.2 或彼此矛盾的句子、超出证据的措辞。

## 3 交付

`CONFIRM_CL755_CODEX.md`（英文，不超过约 500 词，第一行 `VERDICT: CONFIRMED` 或 `VERDICT: REVISE`），REVISE 必须指出哪个文件哪一行、错在哪里；然后停下。不提新议题；不评价负责人已签的取舍；只读引用的文件，不读任何收益或标签表。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl753_supp07_final_review\REVIEW_CL753_CODEX.md | 7afbdfbc175ec38f0f05a85b289c5fc8a0ece56d858f740eb72385b7002e0482
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_6.md | e539fe97c945d0b278310effb86e4eba21a6f62e423ec21cb3dcc54302186dde
C04 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128.md | b20a1e6be8598fc46bc7d7a36ae74c4ab269a4b22a4efbe58b0d4a73e52e4a2f
C05 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_8.md | a7a34d60eda192370d5d1b26289e0528e14d85e79371cf172983332c50f44613
C06 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r3.md | 781a086768c85f7a5460bf054fc16a52859019108b5bb0872f6f7d40b935685a
C07 | sha | T5\cl754_gate_cl753_review\GATE_CL753_CODEX_FINAL_REVIEW.md | 6b15dc865944f5eb27a8c9d14b8642b7f2e2bd5149de4e88f5fc2fe8b928f4e8
C08 | sha | T5\cl754_gate_cl753_review\RULINGS_2026-11-28_2228_backfill.md | d99d75436919d91ee98b78de842b88ffa0f83e27a36a0b2e48e81b013fb42191
C09 | sha | T5\cl755_supp07_v0_8_confirm\RULINGS_2026-11-29_0014.md | 153d9eaa1bcf7306296de04cdb9979ef90cb42629d572741d86a0ee4c457f2ce
C10 | sha | T5\cl750_neff_recompute\cross_role_coverage.py | 0154b20473b5f4ce4a6627eeb4eadefd61035a4c3cb76948cd918d4e645ff94c
C11 | sha | T5\cl750_neff_recompute\cross_role_coverage_run1.txt | 29f74ed18c09e9f3e868cca8bcc8a15b2b7ddc807e9e014ba091fc75d0bed0e0
```
