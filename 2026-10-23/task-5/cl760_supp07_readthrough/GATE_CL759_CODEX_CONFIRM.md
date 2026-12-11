# 把关记录：Codex CL759 差异确认（CONFIRMED）与 07 v0.12 签字前的审查方精读

级别 3 - 写错的代价是签字冻结的 07 里留着歧义记号；恢复途径是旧主审查会话签字前通读，记号问题与通读结果一起处理。
Action: none
写于 2026-11-29 00:52，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4。对象：CONFIRM_CL759_CODEX.md [C01]；07 v0.12 [C02]；设计页 r7 [C03]；负责人 00:50 第 1、2 条（照录：“Codex 的三点和 v0.12 的改法都同意；‘反证’一词是我说过头了，按‘转移的依据存疑’写。”“CL759 照发……它确认后交我签；签字前旧主审查会话把 v0.12 和设计页 r7 通读一遍。”）。

## 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| CL759 交付摘要 | 本机重算 [C01] | 一致；VERDICT: CONFIRMED |
| Codex 所述三支与优先次序 | v0.12 第 56–60 行 [C04] | 与条文一致：先照 05 优先次序与 L* 存在，再分 (a)(b)(c)；端点并列在范围之内 |
| 设计页结果表互斥 | r7 结果表 [C05] | 一致 |
| 精读发现一：记号 M 撞名 | v0.12 第 34 行 [C06]、第 60 行 [C07] | 第 3 节第 3 项与次要句用 M 表示 999 个参照置换；第 5 节第 7 项理由里的“零档的最大值 M”是 05 第 5 节的 M。第 60 行已写明“零档的最大值”，读者能分辨，但同一文件一个字母两种意思 |
| 精读发现二：β_F 与 β̄_F | v0.12 第 39 行 [C08]、第 45 行 [C09] | 第 3 节第 8 项用 β̄_F = 0 判“投影为零”；第 4 节对齐句写 β_F = 0。第 39 行声明论文句子里的 k_F、k_{−F} 指三系统值，没有覆盖 β_F |

## 判断

- CL759 的确认采纳，没有反对意见。
- 两处记号都是表述层面，不改任何读数或分支；但 07 签字即冻结，冻结后不能改，所以建议改。建议改法：第 5 节第 7 项把“零档的最大值 M”写成“05 第 5 节的 M（零档三系统平均 U 的最大值），与本文第 3 节的 M 无关”；第 4 节对齐句的 β_F = 0 改为 β̄_F = 0。
- 处理时机：负责人已定签字前由旧主审查会话通读 v0.12 与 r7；这两处交给通读一起判断，与通读发现的其他问题一次改成 v0.13，再做一次差异确认后签字，不单独加一轮。

```claims
C01 | sha | T5\cl759_supp07_v0_12_confirm\CONFIRM_CL759_CODEX.md | 23574345bdc20a1b10be3e6de3b38821a21c8d922759a20d9da8642916a8f381
C02 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | e36a12949b0376d968aaf48ec6e425a9d3909bc438409ca7d308cba07aed54be
C03 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r7.md | 1252ec3617b254ac6aa219a787c1757769f06008cfd20771101447c072603c33
C04 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | 56 | contains "各形式分别落入下面互斥的三支之一"
C05 | line | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r7.md | 36 | contains "(b) L* 存在，U 在范围之内"
C06 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | 34 | contains "M = 999 个置换"
C07 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | 60 | contains "真实 U 不大于零档的最大值 M"
C08 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | 39 | contains "β̄_F = 0 时写“投影为零”"
C09 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | 45 | contains "β_F = 0 时整句改为"
```
