# 把关记录：Codex CL758 差异确认（REVISE）

级别 3 - 写错的代价是签字的 07 里留着一句越出 05 的推论或互相重叠的结果分支；恢复途径是 CL759 差异确认与负责人签字前核对。
Action: none
写于 2026-11-29 00:44，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4。对象：CONFIRM_CL758_CODEX.md [C01]；07 v0.11 [C02] → v0.12 [C03]；设计页 r6 [C04] → r7 [C05]。

## 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| CL758 交付摘要 | 本机重算 [C01] | 一致；VERDICT: REVISE |
| CL757 两处已落实 | Codex 原文 | Codex 确认，与审查方 CL757 把关一致 |
| 推论一：L* = 4、k̄ = 5 时第 5 档没测过 | 05 第 31、62 行 [C06][C07]；05 第 72 行 [C08] | 成立：网格是 2、4、8、16（删除 2、4、8；稀疏 4、8、16），向上封闭只对所测档；第 72 行禁止档与档之间的结论。v0.11 写“同形、同向、不小于 L* 的植入按判据恢复”越出所测档 |
| 推论二：恰等于所测档时，原生投影也不是施加的植入 | 07 v0.11 第 3 节第 8 项定义；05 第 61 行 [C09] | 成立：真实表 = β̄_F·F + 残差，残差是真实结构而不是置换背景；恢复判据还含 V 对 V_ref 的捕获比较（05 第 61 行 [C09]），真实表上没有对应的植入面。只有在“残差与置换背景可比”这一转移假定下才推得出矛盾，而那正是要检验的假定 |
| U ≤ M 一步 | 05 第 60、61 行 [C11][C09] | 成立，Codex 同意 |
| 范围划分用“全部有效”还是“全部 B 次” | 05 第 44 行 [C10]、第 45 行 [C12]、第 51 行 [C13]、第 66 行 [C14] | 拟合失败时 05 走“不完整”，优先于其余；进入本项时有效抽次就是 B 次。改用 B 次，与第 44 行同字，并写明 05 的优先次序照旧 |
| 设计页分支重叠 | r6 第 34–35 行 [C15] | 成立：“U 在范围内→写”与“U 在范围内但投影 ≥ L*→不写”同时可触发；也没写 L* 存在 |

## 判断

- **理由改，规则不改。** 负责人 00:37 的写作规则（这一格不写后半句、两个事实并列）保留；理由从“构成反证”改为“不写的理由，不是反证”。规则本身不需要那个推论：在不写一侧，保守的规则不要求证明矛盾。我找过保住“反证”的更强推导：在转移假定之下 U 一条确实冲突，但这只是说这一格与转移假定不相容，不能当作独立于假定的反证，所以不保留这个词。
- **否决的另一种：** 把条件改成“k̄_F 不小于 L* 以上最近的所测档”以回避档间问题——触发条件 Codex 已确认边界无漏洞，档间问题只影响理由，不影响规则，改条件反而偏离负责人原话。
- **互斥三支：** v0.12 第 5 节第 7 项写成 (a)(b)(c)，设计页 r7 对应四行（另一行是 L* 不存在或 05 优先次序在先）。r7 里 (a) 行的 0.25 / 0.30 是封存的 0.75 / 0.70 的补数，不是新封存。

## 未核

- 无。本轮读了：Codex 原文全文、v0.11 第 5 节第 7 项与第 4 节“不能写”、r6 结果表与第 2 节、05 第 5、6 节与第 3 节相关条。

```claims
C01 | sha | T5\cl758_supp07_v0_10_confirm\CONFIRM_CL758_CODEX.md | 35a0b7e381c6299b2eab69a7e09f9e7f70a8f7748bded5aae213d0a6b45505ab
C02 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_11.md | 01f8fd56ecf1acc55b3309d670a277ea32c103a4a57efa8f36d5831f5a408190
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | e36a12949b0376d968aaf48ec6e425a9d3909bc438409ca7d308cba07aed54be
C04 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r6.md | ec810d8a449bc2c915fa0d299f357a790289beb817309d00b7fd546f9b09ec7d
C05 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r7.md | 1252ec3617b254ac6aa219a787c1757769f06008cfd20771101447c072603c33
C06 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 31 | contains "G_direct 0、2、4、8、16 个 Δ；P_del 0、2、4、8 个 Δ"
C07 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 62 | contains "在所测网格上不是向上封闭的"
C08 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 72 | contains "档与档之间、高于最高档"
C09 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 61 | contains "且三系统平均 V 严格大于 max(0, V_ref)"
C10 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 44 | contains "U 的真实值严格低于或严格高于全部 B 次第一族零档时"
C11 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 60 | contains "M = 同一策略、同一族的 B 次零档三系统平均 U 的最大值"
C12 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 45 | contains "该组读数不完整"
C13 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 51 | contains "有效抽次数"
C14 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 66 | contains "负对照失效 > 拟合不完整"
C15 | line | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r6.md | 35 | contains "前提成立，但某形式投影同向"
```
