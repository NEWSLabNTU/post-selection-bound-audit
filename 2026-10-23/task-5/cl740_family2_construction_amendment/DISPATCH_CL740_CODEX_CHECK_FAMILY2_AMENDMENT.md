# CL740 派发：核对补充说明 06 草稿 v0.1（第二族新构造与按策略的可行性）与推导 v1.1（给 Codex；只看这两份）

级别 1 - 写错的代价是冻结的新构造在窗内分布或进出代价上与所述不符，第二族的读数写不成句子；恢复途径是负责人签字前再改。本派发不批准任何运行。
Action: read-only
写于 2026-11-28 20:36，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `CONFIRM_CL735_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：你新建的 `T5\cl740_family2_construction_amendment\CHECK_CL740_CODEX.md`；别的文件一律不动。可能的花费：你的会话额度。

发送条件：负责人把本派发发给你，即批准你照做。

## 1 背景（一段）

补充说明 05 [C03] 已冻结并于第 62 次推送公开。负责人 20:30 推出：05 的第二族构造（k₁ 秩对 k₂ 秩）在一个对象离开时，排位落在它两个秩之间的对象都换替身，平均约三分之一；按推导 v1.0 [C04] 的 κ 过半规则，第二族很可能不可行。审查方核实后写了补充说明 06 草稿 [C05]：改用“每个抽次、每段录制一个均匀随机置换 σ，窗内取沿 σ 往后第一个在场的对象”的构造；可行性改为按策略判（P_del 只看槽位）。推导 v1.1 [C06] 随之改。模拟脚本与输出 [C07][C08]。阶段 0 还没有在真实输入上运行，没有任何保持率被算出。

## 2 你要做的事

1. 第 0 步：核本派发旁的回执，核 [C03]–[C08] 的摘要；任何一项不符就停下。
2. 对下面四点各答：成立，或不成立并给出反例或推导。
   - (a) 定理：均匀随机置换删去一个元素后在剩余集合上仍均匀（每个置换恰有 n 个原像的计数），从而在任一窗口对象集合上诱导出均匀随机双射，含自配。与 r3 作废的单轮换构造的区别是否说对。
   - (b) 窗口删去或加进一个对象时，新构造下替身改变的对象至多一个。
   - (c) 05 构造下替身改变的对象是 k₁ 秩落在两个秩之间的那些，均值约 n/3。
   - (d) 按策略判可行（P_del 槽位；G_direct 槽位与候选都过）与 05 其余条文、06 第 2 节所列的改读处是否一致，有没有漏改的“第二族可行”。
3. 可以运行模拟脚本 [C07] 复核其输出 [C08]；不另写新的测试。
4. 写 `CHECK_CL740_CODEX.md`（英文，不超过约 400 词，第一行 `VERDICT: CONFIRMED` 或 `VERDICT: REVISE`），然后停下。不提新议题；不评价 κ 的 1/2 界（负责人 19:53 已同意推导形式随推送公开，06 不改它）。

## 3 约束（不可变）

同 CL733 派发 [C09] 第 3 节。读取范围限于本派发引用块里的文件。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | line | T5\cl735_planted_signal_design_codex_diff_confirm\CONFIRM_CL735_CODEX.md | 1 | contains "VERDICT: CONFIRMED"
C03 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C04 | sha | T5\cl737_rulings_1953_freeze_addendum05\DERIVATION_FAMILY2_FEASIBILITY_v1_0.md | 9c1617d5c22d9ec3fb4ea8894d7d4a0c7edad9d4f51dfb0a67697682901f5029
C05 | sha | T5\cl740_family2_construction_amendment\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06_DRAFT_v0_1.md | c64f05db13bb4c53337361b58c975e2b50350578b2a776f4f3e84565ff0fe692
C06 | sha | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_1.md | b95c5ab41d38b51d4764f30dac31f14e686eca1841e4c1387ef820ec27dd42b3
C07 | sha | T5\cl740_family2_construction_amendment\sim_family2_constructions.py | 17b4fd713dd0cb37ce7d8bb08c2a60bf32d091adb46d09e7f7c7965d6c601ff1
C08 | sha | T5\cl740_family2_construction_amendment\sim_family2_constructions_run1.txt | 87e4187725d4d2c4cec367e539dd99a2e0d6142d90cc0dd122735d39d3be50dc
C09 | sha | T5\cl733_planted_signal_design_codex_final_check\DISPATCH_CL733_CODEX_FINAL_CHECK_PLANTED_SIGNAL_DESIGN.md | b6c2267684df686777cfa2d571d4d656162137a8c5ac5e62b22fcb7d2f4f6216
```
