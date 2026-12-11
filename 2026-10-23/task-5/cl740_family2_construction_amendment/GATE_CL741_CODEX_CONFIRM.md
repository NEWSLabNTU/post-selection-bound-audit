# CL741 Codex 确认的把关记录：CONFIRMED 成立，补充说明 06 v0.2 与推导 v1.2 可交负责人签字

级别 3 - 写错的代价是带着未发现的不一致去签字冻结；恢复途径是签字前审查方逐条对照确认文件与草稿原文。
Action: none
写于 2026-11-28 21:01，审查方，skills 发布 `T5\cl635_skills_release_active`。核对对象：`CONFIRM_CL741_CODEX.md` [C01] 全文。

| 项 | 确认文件所说 | 审查方的核对 | 结论 |
|---|---|---|---|
| 联合分布 | 两个独立置换的诱导映射独立，2+2 同时互换 1/4 | 与审查方的枚举输出一致 [C02] | 成立 |
| 随机流与合成验证 | 05 第 2 节第 2、8 项与第 7 节有关条款都已替代，没有残留的“键”规则 | 审查方在 05 冻结版里查“键”：只出现在第 2 节第 2 项、第 8 项与第 7 节三处，06 v0.2 [C03] 第 1 节三处都改了 | 成立 |
| 范围 | 06 第 3 节列全改动处，条件性后续与分策略签字相容 | 审查方通读 06 v0.2 全文 | 成立 |
| 模拟基线 | (n − e)/n²，n = 14、e = 1 时 13/196 ≈ 0.0663 | 存储输出里 R1=0.0663 [C02] | 成立 |
| 其余改动 | 抽次 0 恒等、分角色的理由、更新的保持率与对照、审查史、版本与引用 | 与审查方写入的改动一致 | 无异议 |

- 一处不改的小瑕疵（审查方自己发现）：06 第 0 节引的旧模拟数（05 构造保持率约 0.50、κ 约 0.46）用的是 1/n 基线；同节随后写明基线已改、结论不变，第 1 节给出改正后的数（约 0.49）。属如实披露的历史数，不改字节。
- 冻结前的两份文件（只列 06 改动的行）：走查增量 [C04]、证据增量 [C05]。

```claims
C01 | sha | T5\cl740_family2_construction_amendment\CONFIRM_CL741_CODEX.md | 6b5ef6362a12fdf5500d0b1f43f6b5f346e9c2e799cc43e1bbc181363f3aed0f
C02 | output | T5\cl740_family2_construction_amendment\sim_family2_constructions_v2_run1.txt | regex n=14 swaps=1: R1=0\.0663 | exactly 1
C03 | sha | T5\cl740_family2_construction_amendment\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06_DRAFT_v0_2.md | d61a8b9ef9bbf8431104cf7b812258443d7490132e9b1161822dcbcec601374f
C04 | sha | T5\cl740_family2_construction_amendment\WALK_ADDENDUM06_DELTA_20261128.md | 26b3a3e78d1750232cdbce2727a2d5e9586e52471a96930f2bee855941ab5448
C05 | sha | T5\cl740_family2_construction_amendment\EVIDENCE_ADDENDUM06_DELTA_20261128.md | 5a23622698431ccbd5b37ce58ddfcd3bc2a675643b7c9245c67f67e178c2f4b9
```
