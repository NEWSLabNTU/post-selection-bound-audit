# CL779 把关：Codex 对修订 03 r7 的核对（CONFIRM6，REVISE，三条 MUST）与 r8 的重构

Tier 3 - if this is wrong, a published bound is smaller than the true difference, an enclosure rests on inputs that do not contain the scoring error, or one seed's access is required to produce products that need the other seeds; recovered before the owner signs the exact bytes of r8.
Action: none
Written 2026-11-30 01:01 by the CL779 reviewer; skills release `T5\cl635_skills_release_active`. Review [C01]; r7 [C02]; r8 [C03]; MTR clauses r4 [C04]. Nothing runs.

## 1 结论

三条 MUST 都成立。前两条是数值层面的：一是普通精度下实测差与界可能同时舍入成同一个数，掩盖一个约为界的 2^-55 倍的超出；二是区间重算要求输入区间真的覆盖打分时的舍入误差，只凭已存的舍入值做不到。第三条是逻辑错误：第一颗种子的访问写不出三系统与冻结后的策略产物。

我没有逐条打补丁，而是退一步重构：开发集上已经有了实测（第 0 轴），论文写的是两份打分的实测值，界的句子在实测可用时根本不印。这样第 1 条的“印出的 b 偏小”在实测可用时不存在；界只在实测不可用时作为退路，并且那时用严格的外向舍入区间来算、印上端。第 5A.7 条从“认证”改成“完整性检查”：它的用途是发现识别、打分或界的错误，任何表面超出都进入搁置与调查，未见超出只写“在计算精度内未发现不符”，不当作证明。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 普通精度下 fl(d+s) = d 使超出被掩盖 | 复审反例 [C01]：d = 1000·2^-10、s = d·2^-55 | 成立 |
| 2 | r7 漏写“绝对值”，端点只查了一侧 | r7 [C02] 第 5A.7 条；r6 第 5A.7 条有 absolute | 成立，r8 写 \|θ_C − θ_F\| 与 L − x、x − U 两侧 |
| 3 | 已舍入的损失与收益不覆盖打分时的误差 | 推导：相同舍入值可对应不同精确值 | 成立；r8 第 5A.2 条要求每个损失随附由打分代码与精度推出的误差半径，没有则判“未定” |
| 4 | 迁移读数的来源赢家在放宽后可能不唯一 | 复审 [C01] | 成立，r8 第 1 轴写明包住所有可行来源分支 |
| 5 | 第一颗种子的访问写不出三系统、冻结后策略的产物 | r7 第 5A.2 条 [C02] 与第 5A.3 条的可见期限 | 成立；r8 第 5A.2 条：访问只写本次能产生的原始量（逐动作损失、收益、身份、误差半径，两份账本各自回执），其余在锁定与选择之后由原始量派生，按摘要绑定，不需重开标签 |
| 6 | “每种情形都报”与“暂停科学判读”冲突 | r7 第 5A.7 条与第 6 节 [C02] | 成立；r8 区分诊断保留与发表 |

## 3 逐条：原判断、复审意见、现判断、理由

- **MUST 1（舍入掩盖超出）。** 原：第 (a) 支在普通精度下判一致。复审：等号不是单侧证书。现：采纳，但改结构而不是加更多数值规则：实测可用时只发表第 0 轴，不印界，所以不存在“印出的 b 小于实测差”的句子；第 5A.7 条只作完整性检查，未见超出写成“在计算精度内未发现不符”。被否的做法：对每个读数都做外向舍入的单侧证明后再印界。理由：实测已经直接给出两种装批的值，再印一个界对论文没有增量，却要为每个读数做严格数值证明。
- **MUST 2（区间输入）。** 原：用已存损失加一个代码推出的半径。复审：r7 没把半径的推导绑定到实际代码与精度，也没要求在打分时生成。现：采纳；r8 第 5A.2 条要求访问时随每个损失写下误差半径，其推导与代码一起记录；第 1 轴的严格区间只在实测不可用时用，缺半径或分母区间含零即“未定”。
- **MUST 3（分阶段产物）。** 原：一次访问写全部产物。现：采纳；见上表第 5 项。
- **SHOULD**：发表与诊断分开；设计页列出“搁置”“未定”两种结果。

## 4 我的错

- r7 第 5A.7 条把“普通精度下没超出”当成一致的证明，并漏写绝对值；第 5A.2 条把需要三颗种子与冻结之后才有的产物排进了单颗种子的访问。前者是“检查能否在它管的全部情形里成立”（已有规则），后者是“没有按每一步手上有什么走一遍流程”（executor-dispatch-writing 第 2 节，已有规则）。TALLY +2。
- 这条修订已经走了六轮跨家族核对，后三轮集中在数值细节。r8 的重构把界退到退路的位置，下一轮若仍只剩数值细节，我会把它们列为实现规格交给执行方，不再写进登记条文。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM6_CL779_CODEX.md | 2702b25e7c0efaf05b1294a4696b8a514a056e351791eafd41c51f9483859270
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r7.md | 3214aa7cf8da18a697256f000698b7e805adc05df035d07debeffb2da60543ed
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 92b1629c07ad45bd51d2f2f1217f245afc548f40d7a4bc01d3d3225a9c421fab
C04 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r4.md | 2bc0fde7882fd89db38801f4079df1d356d3bd06a4918c41ff47a5ce010c7706
```
