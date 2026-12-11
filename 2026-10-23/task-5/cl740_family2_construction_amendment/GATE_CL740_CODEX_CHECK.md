# CL740 Codex 核对的把关记录：REVISE 成立，补充说明 06 改出 v0.2

级别 3 - 写错的代价是采纳了不成立的意见或漏掉成立的，第二族构造带着与第一族不同的窗内联合分布冻结；恢复途径是逐条复算，v0.2 再送 GPT 一侧确认改动。
Action: none
写于 2026-11-28 20:53，审查方，skills 发布 `T5\cl635_skills_release_active`。核对对象：`CHECK_CL740_CODEX.md` [C01] 全文。

| 项 | 依据 | 审查方的复算 | 结论 |
|---|---|---|---|
| (a) 共用 σ 时槽位与候选的映射不独立，2+2 两边同时互换 7/24，第一族 1/4 | [C01] (a) | 手算：两角色同时互换要求两个槽位同在一个轮换、两个候选同在一个轮换；4-轮换 6 个全满足，两个 2-轮换只有 (s1 s2)(c1 c2) 1 个，3-轮换加不动点与其余型都不满足，共 7/24。枚举脚本 [C02] 输出 [C03] 同为 7/24；两角色各用独立置换为 1/4 | 成立；采纳独立置换（不采纳“披露联合分布改变”的备选，因为独立置换没有代价、联合分布与第一族相同） |
| (b) 一次增删至多改一个留存对象的替身 | [C01] (b) | 与 v0.1 的推导一致（删去 x 只改 x 在诱导轮换上的前驱） | 成立 |
| (c) 旧构造改变替身的个数是 \|a − b\|，均值 (n² − 1)/(3n) | [C01] (c) | 逐项推：秩 r 落在 a、b 之间（含较大一端）才变；E\|a − b\| = 2Σd(n − d)/n² = (n² − 1)/(3n)，n = 14 时约 4.6 | 成立 |
| (c′) 模拟的第一族基线应为 (n − e)/n² | [C01] (c) | 两个替身都要落在两窗口的共同对象里，概率 Σ(1/n)² 对 n − e 个对象求和；v2 脚本改用它 [C03]，κ 变化在千分位到百分位，结论不变 | 成立 |
| (d) 按策略判可行与 05 其余条文一致 | [C01] (d) | 与 06 第 2 节所列改读处逐条对过 | 成立 |
| (d′) 05 第 2 节第 8 项与第 7 节仍写第二族的“键”，v0.1 漏改 | [C01] (d) | 05 冻结版里两处原文都在（第 8 项“第二族的由抽次号、录制与对象编号确定”、第 7 节“门、符号与第二族键的规则”） | 成立；v0.2 补改 |

- 处置：补充说明 06 v0.2 [C04]、推导 v1.2 [C05]（v1.1 未推送、作废）、CL739 r2（取代未发出的 r1 与补充 01）。
- 审查方的错：v0.1 只证了每个角色的边际，就写“窗内分布与第一族相同”；第一族的行、列置换是独立的，这一条没有对上；也没有把 05 里所有写到“键”的地方找全。

```claims
C01 | sha | T5\cl740_family2_construction_amendment\CHECK_CL740_CODEX.md | f6acfd2c58a0b533ef5176541d8ac663aa25d6bfcd866165cecc6058049a11a8
C02 | sha | T5\cl740_family2_construction_amendment\sim_family2_constructions_v2.py | facca72d2013815a8e20f53e658c775f09b405436ff72efa2c91f2363223b7c7
C03 | output | T5\cl740_family2_construction_amendment\sim_family2_constructions_v2_run1.txt | regex shared sigma: P\(both roles swap\) = 7/24 | exactly 1
C04 | sha | T5\cl740_family2_construction_amendment\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06_DRAFT_v0_2.md | d61a8b9ef9bbf8431104cf7b812258443d7490132e9b1161822dcbcec601374f
C05 | sha | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c
```
