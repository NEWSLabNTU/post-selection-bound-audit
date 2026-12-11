# CL779 把关：Codex 对修订 03 r8 的核对（CONFIRM7，REVISE，一条 MUST）

Tier 3 - if this is wrong, the paper's best-action count includes windows whose best action differs between the two scored ledgers; recovered before the owner signs the exact bytes of r9.
Action: none
Written 2026-11-30 01:08 by the CL779 reviewer; skills release `T5\cl635_skills_release_active`. Review [C01]; r8 [C02]; r9 [C03]; MTR clauses r5 [C04]. Nothing runs.

## 1 结论

复审确认 r8 解决了上一轮三条 MUST。剩下的一条 MUST 结论成立，但它给的反例本身没有实际意义：两个动作的损失只差约 2^-75 mm（约 3e-23 mm），在 1 附近被舍入放大到 2^-53。真实数据里不会有这样的窗口。

我仍然采纳它的修法，理由不是这个反例，而是 r8 自己定下的原则：能实测的就发表实测。两份账本都打了分时，每个窗口的最佳动作在两种装批下是否相同，可以直接逐窗比对，用不着证书这个下界。r8 第 0 轴对读数这么做了，第 2 轴对最佳动作却没跟上，是一处前后不一致。r9 补上：两份打分都在时，第 2 轴发表实测的相同窗口数，证书计数并列作为事先陈述；被证书判为相同、实测却不同的窗口，记为完整性搁置；证书一侧打分不可用时，只有严格区间通过全部不等式的窗口才计入证书数。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 第 2 轴的分子只由已存正式收益判定，没有逐窗对照两份打分的最佳动作 | r8 [C02] 第 4 节与第 6 节第 2 轴 | 成立 |
| 2 | 反例的量级 | 复审 [C01]：h = 2^-54、t = 2^-75，损失约 1 | 数学上成立；动作差约 3e-23 mm，与任何真实读数的分辨率相差二十个数量级以上 |
| 3 | 修正只用已落盘的原始量，不重开标签 | r8 第 5A.2 条 | 成立：两份逐动作损失都在 |
| 4 | 设计页摘要写“axis 1 stands” | 设计页 r8 | 成立（NIT），r9 改为“严格区间，或判不出” |

## 3 对复审方式的判断（负责人问）

- 后四轮的 MUST 里，有实质作用的是：实测范围的前后矛盾、无定义状态、单颗种子访问写不出跨种子产物、第 2 轴没跟上实测原则。属于数值病态构造的是：1e-5 mm 容差的端点反例、2^-55 的舍入掩盖、本轮 2^-75 的反例。后一类反例本身不会在数据里出现，但它们指向的结构问题（不该把普通精度下的比较当证明；能实测就不靠界）是真的，所以我改的是结构，没有为它们加数值规则。
- 第三类意见我不再接受为 MUST：只改变浮点实现细节、不改变论文能写什么的意见。r9 之后再有这类意见，列为执行方的实现规格。下一轮核对把这一条写进派发。

## 4 我的错

r8 在读数上贯彻了“实测优先”，第 2 轴却没贯彻。这属于派发自身前后对照不到位，是已有规则管的错，TALLY +1。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM7_CL779_CODEX.md | fc4e3d42d04ba045797aed4d537cc23501bfc6f504e14c309f5bf882f14df0c2
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 92b1629c07ad45bd51d2f2f1217f245afc548f40d7a4bc01d3d3225a9c421fab
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r9.md | 57010a6ec8bbafe7bfb8d69a6ee3c45426af8590bb5079b02bb5a30ab761c7e3
C04 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r5.md | 756eb75b739975b750b0c67bd90edf89c752568f4cfb2837e34dca97708372e1
```
