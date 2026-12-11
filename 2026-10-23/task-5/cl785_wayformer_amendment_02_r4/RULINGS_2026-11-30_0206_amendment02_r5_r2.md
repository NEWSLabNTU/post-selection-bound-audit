# 裁定记录（r2；无 r2 的一份被提交检查拒绝，作废）：修订 02 出 r5（负责人 02:06）

Tier 1 - 写错的代价是修订 02 引用不存在的带，或与已签的修订 03 冲突；恢复途径是签字前的复审。
Action: none
写于 2026-11-30 02:08，CL779 审查会话。

## 1 裁定的内容（逐句对应负责人原话）

1. “修订 02 r4 先不发，出 r5 和新派发” → r5 [C01]，派发 r2；r4 的派发作废（上一份裁定记录 [C02]）。
2. “(1) 第 4 节第 1 项……请改成对 Δ 的位置读登记过的逐系统带、三系统只报点，或者若你认为必须新登记三系统带，写明它在修订 03 第 5 节下的归类，并说明理由。” → 取前一种：逐系统带对 Δ 读，三系统只报点，不新登记带。
3. “(2) 第 2 项的 U 带已由计划 v1.0 第 85 行登记……直接引用第 85 行，不另行定义；只有“半宽对 Δ 的比值”是新增的描述量，派发里也照此改。” → r5 第 4 节第 2 项与派发照改 [C03]。
4. “(3) 新派发的审读范围加上修订 03 r10（6dd9cd9f…）和计划第 45、81–85 行，问题里加一条：修订 02 第 4 节与修订 03 第 5、5A 节有无冲突。” → 派发第 1 节与第 2 节第 3 问 [C04][C03]。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 三系统 H 没有登记带，属 (a) 类 | 修订 03 r10 第 5 节第 5 条 [C04] | 成立，r4 写错 |
| 2 | AutoBot 只有单系统 H 带 | CL715 最终报告第 407 行 [C05] | 成立 |
| 3 | U 的各系统与三系统带已登记 | 计划 v1.0 第 85 行 [C03] | 成立，r4 写成新登记是错的 |
| 4 | 第 81 行的例外（出手域因系统而异时三系统只报点）不涉及全窗 U | 计划 v1.0 第 81 行 [C06] | 成立：第 2 项读的是全窗 U |

## 3 我的错

两处都是动笔前没有把引用的条文读到：三系统 H 的带状态写在我自己起草、负责人已签的修订 03 第 5 节里；U 的带写在计划第 85 行 [C03][C04]。这属于“写规则之前先读管辖原文”这条已有规则管的错，TALLY +1。

## 4 审查方补充（待确认）

Hdel 与 Hcomb 的三系统均值也只报点。计划第 45 行写的是“三种指标各自……的均值均按 A1:18–25 配名义 98.75% 带”，可以读成也有三系统带 [C07]；但 AutoBot 的实物只有单系统带，修订 03 也没有把它们列为有界读数。三项统一按点处理，不新登记任何带。

```claims
C01 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | bcfad16050330152765aeb9331da36f571dd897a911ec810b4916d809170b932
C02 | sha | T5\cl785_wayformer_amendment_02_r4\RULINGS_2026-11-30_0145_mtr_r10_walk_amendment02.md | 0350c8013640a266e59b20b2014d8f42a6665ebd17be782196bd67e401828be3
C03 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 85 | contains "各系统及共同支持三系统均值配名义 98.75% 城市分层学生化日带"
C04 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 44 | contains "point only; the three-system H"
C05 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 407 | contains "P7 里没有 H 的三系统带"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 81 | contains "三系统平均只报点"
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 45 | contains "均按 A1:18–25 配名义 98.75% 带"
```
