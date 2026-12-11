# CL757 派发：07 v0.9 与设计页 r4 相对 v0.8 / r3 的差异确认（给 Codex）

级别 3 - 写错的代价是签字的 07 里仍留着你 CL755 指出的错；恢复途径是签字前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-29 00:21，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `CONFIRM_CL755_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl757_supp07_v0_9_confirm\CONFIRM_CL757_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 范围

- 旧稿 v0.8 [C03]、设计页 r3 [C04]；新稿 v0.9 [C05]、设计页 r4 [C06]；审查方对你 CL755 九点的处理 [C07]；对象成对的间隔重算 [C08][C09]。
- 第 0 步核回执与 [C01]–[C09] 的摘要；不符就停下。用 `diff` 只看改动。

## 要回答的

1. 你 CL755 的九点在新稿里是否落实正确；对第 8 点（审查方不加“不能写转移”，理由是 05 第 6 节已允许在 L* 存在时写第一轮没兑现不是管线不灵敏、并已写明置换去掉动作身份等限定，再加会与已签条文冲突）你是否同意，不同意给理由。
2. 改动处有没有新的错或与 05/06/推导 v1.2、彼此矛盾的句子。

## 交付

`CONFIRM_CL757_CODEX.md`（英文，不超过约 300 词，第一行 `VERDICT: CONFIRMED` 或 `VERDICT: REVISE`），REVISE 指出文件与行；然后停下。不提新议题；只读引用的文件，不读任何收益或标签表。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl755_supp07_v0_8_confirm\CONFIRM_CL755_CODEX.md | 6f5311dda77429e03f01e11d42182a5dee6c35c79d7c00775cc2b32c9c2fe03c
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_8.md | a7a34d60eda192370d5d1b26289e0528e14d85e79371cf172983332c50f44613
C04 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r3.md | 781a086768c85f7a5460bf054fc16a52859019108b5bb0872f6f7d40b935685a
C05 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_9.md | 921aa8c9517cb4a16afd22ebcb0bd6d3e021452a65bd504bf02ca2ffc66ccb62
C06 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r4.md | 742dd7d5a43e293a294358c34b510fbbab57577cb6be64ce054ac9e02c175c39
C07 | sha | T5\cl756_gate_cl755_confirm\GATE_CL755_CODEX_CONFIRM.md | 6a65c052921a596fbbaad5885ea62bc079298dc3436c1db9ceffef9ae70f2de1
C08 | sha | T5\cl756_gate_cl755_confirm\object_pair_gaps.py | 87b6332da66d8ac41f6fd50e8aac9cc630adb6d3201fc1c546ded7ad359f03ca
C09 | sha | T5\cl756_gate_cl755_confirm\object_pair_gaps_run1.txt | be4e2092df334e7685852e74bf88f8d6f49db1e3a92954f78157cc9f0101462f
```
