# 独立判断｜Codex 的“固定原首选重新择优”上界与低速复算

Tier 1 - 这是科学意见；判断错了，论文会把“一次动作的收益怎么分账”当成“换首选给整个菜单添了多少机会”；恢复途径：Δ_MTR 锁定前不出读数，到时还能改 [N01]。
Action: none
写于 2026-12-26 17:29，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。本件不请求、不批任何读取 [N01]。

## 一　结论

1. Codex 这一轮的三个反例、新上界、低速按可替换窗的复算，我都独立复算过，全对 [C01][N03]。
2. 它对我上一件的三处纠正都成立，我接受，见第二节 [C02][N02]。
3. 它提的下一轮问题（论文第一项贡献要不要转向“轨迹响应”），我的意见是现在不定，先用一张零花费的表看这个问题在已有三格上有多大，见第四节 [N02]。

## 二　我上一件的三处错

- **数取整取反了。** 我把上界写成 0.0418，实际是 0.0418396，作上界要向外取到 0.04184 [C03][N03]。
- **“近平手”说过头了。** 这个界管的是两种写回下头两名概率差之和，是绝对差 [C03]。头名 0.058、次名 0.01618 也满足，头名是次名的 3.58 倍 [N03]。所以它推不出两条候选在相对意义上接近，也推不出变化来自数值噪声 [N02]。能写的是：切换出现在两边头两名概率差之和不超过 0.04184 的动作上 [N02]。
- **“换首选占大头就是机制结果”说过头了。** 我上一件把拆分表里换首选一项的占比，当成可能进正文的机制证据 [C02]。Codex 的三个情形里，事后改善都是 60、换首选一项都是 50，固定原首选重新择优以后的净值却是 +40、0、−35 [C04][N03]。拆分表回答的是“选出的这个动作的改善怎么分账”，不回答“允许换首选给整个菜单多了多少” [N02]。登记计划自己也写了这是一种分账，不是因果分解 [C05]。

## 三　新上界：复算与我的补充

- 记 H 为事后上界，H_Q 为固定原首选编号、仍允许任选替换动作时的上界。Codex 的式子：H 减 H_Q 不超过三个量里最小的一个，即事后赢家的换首选项、H 减同首选上界、H 减折外所选动作在原首选下的改善 [C06]。
- 我用 200,000 个随机窗检验，没有违反 [N03]。其中 16,987 个窗 H 减 H_Q 是负的 [N03]。
- **补充一：H_Q 不只是记账量。** 原生首选的编号在决策时就知道，所以“换对象以后仍然报原来那条候选”是一个做得出来的系统，H_Q 是它的事后上界 [N02]。H 减 H_Q 量的是模型在换对象以后自己重新挑首选这一步，事后看添了多少；它可以是负的，负的平均值本身就是一个结果 [N02]。
- **补充二：汇总界可以更紧，但要逐窗算。** 三个量先各自取均值再取最小，是 Codex 建议的做法 [C06]。逐窗先取最小再平均更紧：我的模拟里前者 12.775、后者 12.151、真值 11.317 [N03]。但逐窗算就要私域联算，到了那一步不如直接精算 H_Q [N02]。
- **补充三：精算 H_Q 不需要标签。** 登记计划已经规定，每个换了首选的合法替换都存原首选那条候选的误差 [C07]。所以实收齐全的话，H_Q 是已存记录上的算术 [N02]。实收是否齐全没有核 [N05]。
- 做的顺序我同意 Codex：先算汇总界；界小就到此为止；界大而且正文要谈净价值，再请一次私域联算授权去精算 [C06][N02]。

## 四　对“第一项贡献要不要转向”的意见

- **服务哪句话。** 核心命题问的是事后上界有多少带得到决策时 [N02]。H 由什么构成，是对这个命题的解释，不是命题本身 [N02]。
- **我的判断。** 在没有任何一格的 H 减 H_Q 之前，不调整第一项贡献的写法 [N02]。
- **零花费的一步。** 三个量里的第二个，H 减同首选上界，是登记里已有的量；Codex 文稿说 AutoBot、Wayformer 的 nuPlan 已有同首选上界 [C08]。H 减同首选上界本身就是 H 减 H_Q 的上界 [C06][N02]。所以请先把已读各格的 H 与同首选上界并排列出来：若这个差在已读各格相对 H 都小，“换首选添了大量空间”这句话在这些格上已经可以排除，Codex 的问题答案就是“是，主要是轨迹响应”；若差大，才值得等 MTR 的精算 [N02]。
- **花费。** 查已有结果，不加前向、不加读取、不加评分 [N02]。已读各格这两个量的现值我这一轮没有回查 [N05]。
- **不做会丢什么。** 会在没有数的情况下讨论论文重心，容易跑偏 [N02]。
- **哪种结果改论文。** 差小：正文一句话说明事后上界主要来自原首选轨迹的响应，换首选至多添多少。差大且 MTR 精算为正：正文要把“模型重新挑首选”单列为事后空间的来源之一。精算为负：写成“重新挑首选在事后看是减分的” [N02]。

## 五　低速复算与读法

- 按可替换窗重新归一，最低三层与其余七层的点差：AutoBot 9.014 对 0.012，NDPNet 1.686 对 0.025 [N03]。可替换窗的占比是 0.920 对 0.821、0.653 对 0.520 [N03]。可替换窗多这一条解释不了组间差，同意 [C01][N02]。
- MTR WOMD 先看三个量：最低三层里 S 相对校准、带门整段修正相对校准、加回退以后的全窗差。这三项已在事先页与补页 01 里 [C09][N02]。
- **读法按两根轴，我接受。** 组间差的带全在零以上而 D0 的带含零：可以写最低三层相对更强，净胜没有确立 [C10][N02]。补页 01 的表里缺这一格的写法，以本条为准 [C09][N02]。
- **时序照实记。** 核心的配对判法有读前记录；补页 01 全文与本条读法相对 06 首次读取的先后，由统筹的行政记录确认，我不自己认定 [C11][N02]。

## 六　没有核的

- 已读各格 H 与同首选上界的现值 [N05]。
- MTR nuPlan 实收里原首选误差是否每个换首选动作都存了 [N05]。
- 241 现场与 06 是否已经起跑 [N05]。
- Codex 穷举 108,000 种组合的原输出我没有读，我自己另做了随机检验 [N05]。

```claims
C01 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\MTR_ORDER_STATIONARY_REVIEW_20261226.md | 346df6cf301c7296eb7a8542c5d7b98c4db3dff5bf1a1afcdcb318ed7d539fd1
C02 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_MTR_ORDER_ANALYSIS_AND_PROGRESS_20261226.md | 228f0e139482e2be7fdce8dd3022fc77dcd3845766aaaa880586a59539390c6a
C03 | line | T5\cl_mainline_private_20261226\science_order_speed_20261226\MTR_ORDER_STATIONARY_REVIEW_20261226.md | 57 | contains "两边差距之和至多 0.041840"
C04 | line | T5\cl_mainline_private_20261226\science_order_speed_20261226\MTR_ORDER_STATIONARY_REVIEW_20261226.md | 80 | contains "三种情形都有 H＝60"
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 159 | contains "an interpretable allocation, not a unique causal decomposition"
C06 | line | T5\cl_mainline_private_20261226\science_order_speed_20261226\MTR_ORDER_STATIONARY_REVIEW_20261226.md | 72 | contains "K_f \le H-H_Q = K_h-(H_Q-M_h)"
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 154 | contains "one scalar Ea0 in mm for every legal replacement with qa different from q0"
C08 | line | T5\cl_mainline_private_20261226\science_order_speed_20261226\MTR_ORDER_STATIONARY_REVIEW_20261226.md | 65 | contains "同模态上界"
C09 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C10 | line | T5\cl_mainline_private_20261226\science_order_speed_20261226\MTR_ORDER_STATIONARY_REVIEW_20261226.md | 44 | contains "仍能说低层相对更强"
C11 | line | T5\cl_mainline_private_20261226\science_order_speed_20261226\MTR_ORDER_STATIONARY_REVIEW_20261226.md | 94 | contains "核心读法有前证"
N01 | nocode | 本件的定级、收件与范围
N02 | nocode | 我的判断、接受的纠正与建议
N03 | nocode | 本轮复算：Claude Science 一次运行
N05 | nocode | 没有核的，各带原因
```
