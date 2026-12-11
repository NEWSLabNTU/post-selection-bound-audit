# CL779 把关：Codex CONFIRM8（CONFIRMED）与修订 03 签字请求

Tier 3 - if this is wrong, packing clauses with a gap are registered before the first Wayformer or MTR ledger and label access; recovered before the owner signs, since no Wayformer ledger exists yet.
Action: none
Written 2026-11-30 01:14 by the CL779 reviewer; skills release `T5\cl635_skills_release_active`. Codex confirmation [C01]; dispatch [C02]; amendment r9 [C03]; r8 [C04]; design r9 [C05]; MTR clauses r5 [C06]; rulings of 00:28 [C07]; CONFIRM7 gate [C08]. Nothing runs.

## 1 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 复审读的是派发所列摘要，回执 PASS | [C01] 第 13 行；[C02] claims | 成立：所列 C03 到 C06 的摘要与盘上一致（本轮重算） |
| 2 | r8 到 r9 只有三处差异：标题、第 4 节、第 2 轴 | [C01] 第 11 行；r9 [C03] 第 1、24、82 行 | 成立（本人 diff 结果相同） |
| 3 | 两份打分都在时，证书窗口在可发表结果中是实测相同窗口的子集 | [C03] 第 24 行（证书判同而实测不同即搁置）、第 68 行（搁置时该种子不发表） | 成立：可由这两行直接推出 |
| 4 | 放弃替换的窗口要求每个替换的增益都低于 −(e(S0)+e(b)) | [C03] 第 24 行 | 成立 |
| 5 | 证书分数不可用时，只有严格区间通过全部不等式的窗口才计入；迁移界的认证源分支用同一状态 | [C03] 第 24、42 行 | 成立 |
| 6 | 设计页 NIT 已改 | [C05] 第 7、11 行 | 成立 |
| 7 | MTR 条款绑定 r9 的摘要 | [C06] 第 3 行 | 成立 |

结论：本轮没有未核项。按 [C02] 第 3 节的约定，正文转负责人签字；下面没有遗留的 NIT。

## 2 签字请求（四部分）

**我的决定与方法。** 请签以下精确字节：修订 03 r9（[C03]，57010a6e…）和设计页 r9（[C05]，66fcaff4…）。MTR 条款 r5（[C06]，756eb75b…）现在只签作“并入 MTR 设计页 r10 的文本”；MTR 侧真正生效，等 r10 整体签字。签字连同下面这些审查方的选择（不是你的裁定，靠你的签字确定）：

1. 正式账本窗口内连续满 128 个一组，末组为余数，不跨窗，不加陪同行（[C03] 第 7 行）。依据：v1.0 第 414 行把评估批量列为待签，并记有上游 batch 128；第 276 行噪声对照的写法是“本种子账本 batch、实际尾批、不跨窗、不加陪同行”，与此一致。
2. S1：r4 第 7 节第 2、3 条也拿出去，留到 7b（[C07] 第 22 行）。理由与你 00:28 拿出第 4 条的理由相同：留出集的输出和账本容量归留出集登记管。
3. WOMD 不在本修订内（[C03] 第 91 行）：v1.0 不登记 Wayformer 的 WOMD 部分；WOMD 模块登记时带上同样的装批条款。
4. 事先界只覆盖第 5.1 节的九项读数。其余读数（概率加权、minADE 等）推不出界，只靠第 5A 节的实测比较；实测比较不可用时，这些读数不写任何不变性陈述。
5. 三轴发表口径：实测比较（第 0 轴）、实测不可用时的严格区间界（第 1 轴）、最佳动作（第 2 轴）。
6. MTR 侧的 S2（单独写一份条款并入 r10）、S3（坐标线与 e6 在 64 路查询上按查询序号逐路比）、Delta_MTR 的定义（[C06] 第 11 行），随 r10 签字时一并定。

**理由。** 八轮复审后，剩下的意见都是数值病态构造，而它们指向的结构问题已经在正文里改掉了。最后两轮把第 2 轴从下界升成了实测精确数。开发集上每个登记读数都可以写成“两种装批下实测相同”或“实测随装批变化”，比单靠证书下界强。

**主要风险，以及什么会改变我的判断。** 风险在执行：开发集同一次访问里证书账本打分失败时，退回第 1 轴，而第 1 轴要求严格区间齐备，缺一项就是“判不出”。如果执行方的实现规格表明严格区间所需的误差半径拿不到，我会在第一个种子访问之前回来改条款，不会等到访问之后。

**一个备选。** 再做一轮 Fable 复核。不选：Fable 与我同族，而规则要求三级产物由 GPT 一侧复审，这已经做了八轮。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM8_CL779_CODEX.md | 51ec7f5f7bc4d5f98afc8056613af344e31dde71042b9c93c0b61c572e669ef2
C02 | sha | T5\cl779_wayformer_amendment_03_packing\DISPATCH_CL779_CODEX_CONFIRM8_AMENDMENT03_r9_r2.md | c9b7c3f8b68e4af0315c2c8300ad9b6454cd07d6aab45704d35f10b3bcbdfcf5
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r9.md | 57010a6ec8bbafe7bfb8d69a6ee3c45426af8590bb5079b02bb5a30ab761c7e3
C04 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 92b1629c07ad45bd51d2f2f1217f245afc548f40d7a4bc01d3d3225a9c421fab
C05 | sha | T5\cl779_wayformer_amendment_03_packing\DESIGN_WAYFORMER_AMENDMENT03_PACKING_20261130_r9.md | 66fcaff460b10ebe9c5a64dcf9fc61036cbc923e45f51948fb10ecfa27bb163a
C06 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r5.md | 756eb75b739975b750b0c67bd90edf89c752568f4cfb2837e34dca97708372e1
C07 | sha | T5\cl779_wayformer_amendment_03_packing\RULINGS_2026-11-30_0028_amendment03_5A.md | 6ec48473e99657db8c6636fc6c89e35e869fb593d3430d558fa382a2951e7206
C08 | sha | T5\cl779_wayformer_amendment_03_packing\GATE_CL779_CODEX_CONFIRM7.md | efebc6b5aa9f099d36b9501a4398c3420b7d624eae640ff6a7c342c8bfc828d0
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "各用本种子账本 batch、实际尾批、不跨窗、不加陪同行"
```
