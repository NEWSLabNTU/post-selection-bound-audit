# CL779 把关：Codex 对修订 03 r5 与 MTR 条款 r1 的核对（CONFIRM4，REVISE，六条 MUST）

Tier 3 - if this is wrong, the exact comparison promises readings it cannot produce, a contradicted bound survives, or MTR is registered without its own threshold, access and storage; recovered before the owner signs the exact bytes of r6 and MTR clauses r2.
Action: none
Written 2026-11-30 00:47 by the CL779 reviewer; skills release `T5\cl635_skills_release_active`. Review [C01]; r5 [C02]; r6 [C03]; MTR clauses r1 [C04] and r2 [C05]. Nothing runs.

## 1 结论

六条 MUST 我逐条对原文核过，都成立，全部采纳。其中第 3 条（实测差超过数学界时的处置）是加强：它把第 5A 节的实测变成了对界本身的检验，一旦不符即停，比原来只“报告是否在界内”更硬。没有反驳。复审确认 r5 解决了第 5.8 节歧义，次序与留出集处理与 00:28 裁定一致。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | r5 第 5.1 节把 minADE 等排除在“本修订”之外，第 5A 节又要求它们的实测 | r5 [C02] 第 5.1 节与第 5A 节 | 成立：我加 5A 时没改 5.1。r6 把 5.1 的排除限于事先界与第 1 轴 |
| 2 | 噪声对照与非自车各有独立账本，主账本的两份打分算不出它们的装批差 | 计划第 268–280 行（噪声臂）[C06]、第 116–132 行（非自车）[C07] | 成立。r6 第 5A.4 条列明覆盖范围，两者不在内 |
| 3 | 实测在固定的正式支撑与成员上算，是配对敏感性，不是另一种装批下重算的登记估计量 | 推导（H > 0 窗的成员随装批变） | 成立，r6 第 5A.5 条写明，第 0 轴句子写“在正式支撑上” |
| 4 | 无定义状态不能判为“位置相同”；“最大差 X mm”不能混入秩相关 | 推导 | 成立，r6 第 5A.6 条 |
| 5 | 实测差超过界即前提有误 | 推导：界是定理，在同一支撑、动作、单位下不可能被实测超过 | 成立，r6 第 5A.7 条：超出 1e-5 mm 即完整性不符，证书与依赖它的陈述撤下、调查；容差由 float64 累积误差推出 |
| 6 | 证书一侧的输出也受可见期限约束 | 登记修订第 73 行（Δ 在看任何策略收益前固定）[C08] | 成立，r6 第 5A.3 条加一句 |
| 7 | MTR 缺自己的 Δ、F3 后的那次访问、登记时点 | MTR 条款 r1 [C04] 第 1 节 | 成立，r2 第 2 节补齐 |
| 8 | MTR 须存每种装批实际保留的 6 条身份与次序、64 路轨迹与概率；Top-1 以存储的 softmax 后向量为准 | MTR 设计页 r9 第 166–167 行 [C09] | 成立，r2 第 3.1、3.2 条；r9 的模型外 Top-1 等同检查保留 |
| 9 | r9 写改批不过时改单样本评估，与已裁的批量加证书矛盾 | MTR 设计页 r9 第 131 行 [C10]；负责人 23:22 裁定 [C11] | 成立，r2 第 3.6 条：取代 r9 的补救，不过即停、证书账本不升为登记账本、改正式装批由负责人裁 |

## 3 两处我取得比复审更强或更具体的写法

- 实测差与界的不符写成可判的容差（1e-5 mm，附推导），而不是“超出即停”这种无法判定浮点误差的写法。
- MTR 的 Δ 明确写成与 Wayformer 同构的定义并在任何 MTR 策略收益之前锁定（审查方补充，随 r10 签字）。

## 4 我的错

- 加第 5A 节时没有回头改第 5.1 节的排除句，两节自相矛盾；写“每个首轮读数”时没核哪些读数在主账本之外（噪声臂、非自车）。TALLY +1（派发自身前后对照，规则已有）。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM4_CL779_CODEX.md | 3d52267617996325706141632a0d88d2eb44d7a98ee947564e57d9c457754e22
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 025e26c7adda5d6e61bd00ec12f517c32a58c63b703254fdcbca0584541f2644
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r6.md | c9f5273f3cb33acc656d1d4e0cef5cef921a877b7db2c37ad218b0b7790811be
C04 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r1.md | 22a7ba8f60e1d221d8fd0c72c465530cd53cd12645fd03036802ed0fbae63a1f
C05 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r2.md | 49100c0e56153fc9933ea8c9466579b6031fe3fa1557ea57c1712e4925c56b9f
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 280 | contains "十五次读取与存储"
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 132 | contains "非自车的共同覆盖和停止线"
C08 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 73 | contains "在查看任何策略收益之前计算并固定"
C09 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 166 | contains "并列规则（我的决定，待负责人裁）"
C10 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 131 | contains "不过时的补救是评估改单样本前向"
C11 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "MTR 评估用批量加证书"
```
