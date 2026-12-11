# CL779 读取记录（r2；不带 r2 的一份被提交检查拒绝，作废）：第 5A 节与计划 v1.0、修订 01、登记修订、策略阶段登记的冲突核对（r5 之前，负责人 00:28 要求先自己读完）

Tier 3 - if this is wrong, section 5A is registered against a frozen clause on access order, the noise-control reads, the single policy run, Delta, the usability gate or disclosure; recovered before the owner signs the exact bytes of r5.
Action: none
Written 2026-11-30 00:33 by the CL779 reviewer. Owner's instruction 00:28 [C01]; amendment r5 [C02]; MTR clauses [C03]. Nothing runs.

## 1 结论

读完下表各条，第 5A 节与它们没有冲突。有两处原来没写明、可能被读成冲突，r5 已写进条文：F3 只在正式账本上判；策略的标签、拟合与那一次策略运行只用正式账本。留出集 7b 的条文与 r5 已无关（第 7 节只留装批一句）。

## 2 核对表（项、来源、结果）

| # | 冻结条文 | 来源 | 与第 5A 节的关系 |
|---|---|---|---|
| 1 | 开发集的先后：访问门下在 matched 上做 F3，再按登记打分、T6、描述、基线 Δ、一次策略运行 | 计划第 327 行 [C04] | 5A.1 把证书打分放在“按登记打分”那一次访问里，排在 F3 之后、正式打分落盘之后（5A.2）。不改先后，不加访问 |
| 2 | 最低可用性门 F3 的定义与“未通过的模型不得用来证明没有收益空间” | 登记修订第 79、81 行 [C05][C06] | 5A.3：F3 只在正式账本上判，证书账本的值只作描述。不冲突 |
| 3 | Δ 只用 S0 基线、在看任何策略收益之前固定 | 登记修订第 73 行 [C07] | 5A.4：Δ_WF 取自正式账本、不重算。不冲突 |
| 4 | 系统的标签取自预测器的账本与打分结果 | 策略阶段登记第 49 行 [C08] | 5A.3：策略标签、拟合、阈值与 B* 只用正式账本。不冲突 |
| 5 | 阈值、B*、策略冻结等三颗种子到齐 | 策略阶段登记第 38 行 [C09] | 证书读数不进入任何选择（5A.6）。不冲突 |
| 6 | 选择器的信息边界：每个窗口恰好一次目标预测器前向 | 策略阶段登记第 41 行 [C10] | 这条约束选择器能读什么（部署代价），证书账本是评估用，选择器不读。不冲突 |
| 7 | 噪声对照十五次读取 | 计划第 280 行 [C11] | 5A.3：证书打分不是其中之一，也不增加读取。不冲突 |
| 8 | 接真值后改码须披露偏离 | 计划第 280 行 [C11] | 证书打分用同一份登记打分代码，不改码 |
| 9 | 本计划须早于首个正式 Wayformer 标签 | 计划第 325 行 [C12] | 修订第 9 节：登记早于首个正式账本与两种装批的任何比较 |
| 10 | 批次组成翻转是登记的单独核对 | v0.2 草稿第 61 行 [C13] | r5 第 3 节把它算作装批比较，翻转计数并报告 |
| 11 | Wayformer 开发集标签尚未读取 | 开发集访问日志：受保护路径，提交检查不打开。我在设备上检索过，与 Wayformer 有关的只有 11-22 的 H5 构建一条，记为“构建，非读取”。旁证：负责人 11-28 10:51 原话“Wayformer 的开发集打分等修订登记完再做”[C14]，此后台账没有放行 Wayformer 开发集打分的记录 | 成立（访问日志一条是我的读数，负责人按规矩不开该文件；旁证可核） |

## 3 没读的

计划的 7b 十三项回执 [C15] 我只读了与账本容量、先后有关的几项；r5 已不登记留出集输出，7b 条文与 r5 无关，不影响本结论。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\RULINGS_2026-11-30_0028_amendment03_5A.md | 6ec48473e99657db8c6636fc6c89e35e869fb593d3430d558fa382a2951e7206
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 025e26c7adda5d6e61bd00ec12f517c32a58c63b703254fdcbca0584541f2644
C03 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r1.md | 22a7ba8f60e1d221d8fd0c72c465530cd53cd12645fd03036802ed0fbae63a1f
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "依访问门在 matched 作 F3，再按登记打分、T6、描述、基线 Δ、一次策略运行"
C05 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 79 | contains "最低可用性门（F3）"
C06 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 81 | contains "未通过的模型不得用来证明"
C07 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 73 | contains "在查看任何策略收益之前计算并固定"
C08 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 49 | contains "系统 s 的标签取自预测器 s 的账本与打分结果"
C09 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 38 | contains "阈值、B*、策略冻结等一切选择等三颗种子到齐"
C10 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 41 | contains "每个窗口恰好一次目标预测器前向"
C11 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 280 | contains "任何接真值后改码须披露偏离"
C12 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 325 | contains "本模型计划也须早于首个正式 Wayformer 标签"
C13 | line | T5\cl192_wayformer_plan\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md | 61 | contains "非目标槽位置换与批次组成翻转"
C14 | line | T5\cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md | 12 | contains "Wayformer 的开发集打分等修订登记完再做"
C15 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 333 | contains "7b 的十三项回执"
```
