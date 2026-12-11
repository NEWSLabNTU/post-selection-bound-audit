# 把关：Codex 对修订 02 r7 的差异确认（REVISE，3 条）

Tier 3 - if this is wrong, Amendment 02 is registered with an internal contradiction, a wrong structural-zero rule for AutoBot, or an overstated policy sentence; recovered before the owner signs.
Action: none
Written 2026-11-30 02:35 by the CL779 reviewer. Confirmation [C01]; r7 [C02]; r8 [C03]. Nothing runs.

| # | 意见 | 原文 | 判断 | 处置（r8） |
|---|---|---|---|---|
| 1 | [C02] 第 1 节末句仍说四个成分都对 Δ 读，与第 4 节冲突 | [C02] 第 7 行对第 53 行 | 成立；登记条文自相矛盾，必须改 | 改为“各按自己登记的参照读，其中两项对本模型的 Δ” |
| 2 | “N ≤ 31 时 H_w = 0”套到了两个模型；AutoBot 的 K 是 14 | [C02] 第 55 行；登记修订第 269 行“N_w ≤ K”[C04] | 成立，有实质：照写会把 AutoBot 一部分窗口的正 H 记成 0，第 1 成分在 AutoBot 一侧就算错了 | 改为 N ≤ K，AutoBot 取 14、Wayformer 取 31 |
| 3 | “所有登记的第一轮策略”说宽了，判据只覆盖四项 | [C02] 第 67 行 | 成立；命题的范围要与判据一致 | 标题、命题和附加句都点名 R_swap、调阈 H_cv、G_direct、P_del |

第 2 条是我上一轮按 Wayformer 写死 31、没有想到命题也读 AutoBot 一侧（把一个模型的常数搬到另一个模型），TALLY +1。r8 相对 r7 只改这三处、共五句。我建议直接签 r8，复审已经三轮，这三处是机械修正；如果你仍要确认，派发也已写好。

```claims
C01 | sha | T5\cl785_wayformer_amendment_02_r4\CONFIRM_CL785_CODEX.md | 5fc56b2ebdb0cfddfb2c61ed864e684b597634d102b3cb58241bf597b2932b03
C02 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r7.md | ab661a524f07ebed3fd1c58f6c15f4d7a73b90bbb46b4ec216b44e43ceb33103
C03 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c
C04 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 269 | contains "N_w ≤ K 时 H_w = 0"
```
