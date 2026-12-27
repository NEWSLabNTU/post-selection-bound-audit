# 判断件：Codex 对补充 03 第四版的复核（A\* 的判法）

Tier 1 - 判错会把噪声写成“还有方向”，或把量得出的方向丢掉；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 13:33，主线总表（二）（Claude 对话）。对象：Codex 审稿与它引的咨询答复 [C01][C02]。不含 DenseTNT 与 MTR 的数 [N01]。

## 结论

**他说第四版的判法不行，对。他给的替换判法，也不行。** [N01]

- 两个反例我都重算过，成立：300 批里分位带分别误判 299 与 300 批 [N02]。
- 他建议撤掉重抽判方向，改用“这批窗上的改善下界为正” [C03]。**这一条在没有信号时约一半批次为正；放进他引的那个反例世界里，300 批有 300 批为正** [N02]。它在数学上没错，只是回答“多少”，不回答“有没有” [N01]。
- 我的修法：对手的权重放开符号；判方向要分位带与反射带都过 [N01]。六个没有新方向的世界里，误判 0 到 7 批，名义 7.5 批；弱信号的分辨力没有掉，仍是 8 个里 7 个 [N02]。
- 补充 03 出第五版 [N01]。

## 逐条

| Codex 说的 | 核对 | 我的处理 | 否掉的另一种做法 |
|---|---|---|---|
| 有误差为零的帧时，斜率要取全部最优方向里最小的 [C04] | 推导对。真实窗里一帧误差恰为零几乎碰不到 [N01] | 收成性质 26：用真实误差方向重算，差超过 0.001 毫米就记没分清 [N01] | 把“取最小”写进主定义：多一层算法，换不来东西 [N01] |
| 求解误差很小，方向仍可能读反 [C05] | 重算 +0.1335 对 −0.1667 [N02] | 同上。误差两三百毫米的造数里，两种算法只差 1e-9 毫米量级 [N02] | — |
| 权重停在边上，重抽误判 [C06] | 成立。换到更像真实窗的世界，300 批误判 90 批 [N02] | **对手权重放开符号，从根上去掉边界**；同一世界降到 7 批 [N02] | 保留不小于零、把带降成描述：丢掉最灵敏的读数 [N01] |
| 权重在内部也会误判 [C07] | 成立。它要求 S 自己的部分恰好全被直接修正解释掉；S 加 30% 自己的成分，仍有 229 批 [N02] | **加反射带，两条都过才判**；三种掺入量下误判 0、0、1 批 [N02] | 看重抽均值偏离点值多少：也有效，但要另定一条线 [N01] |
| 有限步的上下界 [C08] | 对。它的余项就是我们投影—符号那一节冻结的那一条，还少了“不超过两倍位移”的封顶 [C09][N01] | 收，用冻结的那一条；三处同用一条界 [N01] | 当新定理写：我们自己已经有了 [N01] |
| 按折最优减“底加本窗” [C10] | 对，不多花求解 [N01] | 收。同时写明它很不灵敏：甲到 3.8 毫米，8 个世界里它一个都没分出 [N02] | 拿它顶替 A\*：多半会读成“没有分出” [N01] |
| R_F ≤ R_P ≤ B，逐抽成立 [C11] | 对。放开符号后仍成立 [N01] | 收进性质 24 [N01] | — |

## 放开符号还带来一处

第四版里，正余量能不能归给 S，要看直接修正那几列的内积是正是负 [N01]。放开符号后，最优点上每列内积都是零，这个归属就干净了 [N01]。

## 我的错

1. 第四版说“一列权重落在零、又与 S 重叠时没有误判”。我当时只试了 S 顺着那一列走，没试逆着走；逆着走就是 Codex 的反例 [N01]。
2. 第四版的标题写“为什么 A\* 站得住”，而那时只试了三个造数世界，说早了 [N01]。

## 没核的

- 真实模型上这些量都没有数 [N01]。
- 两条带没有无条件的保证；我试了六个世界，不等于所有世界 [N01]。
- 咨询答复里关于总体推断的渐近条件，我读了，没有逐式重推 [N01]。

SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 冻结件，文件名保留候选字样 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 64cd6798ceb6c3745d35354ef1a9a814618209300bd0155ab19978b5da17b0e4
C02 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ANSWER.md | 1 | contains "retain the foldwise cone audit"
C03 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 135 | contains "原始损失的有限步下界严格为正"
C04 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 33 | contains "当且仅当某个共同正步能严格改善"
C05 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 39 | contains "平滑投影为"
C06 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 92 | contains "297 批点值与下端都正"
C07 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 97 | contains "任一不均衡的样本都严格为正"
C08 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 63 | contains "用平方根的切线上界"
C09 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 27 | contains "Identity and bound."
C10 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 150 | contains "若同批窗的"
C11 | line | T5\cl_mainline_private_20261226\astar_review_1227_01\ASTAR_REVIEW_20261227.md | 111 | contains "逐抽在同一支持有"
N01 | nocode | 我的判断、处理与自认的错
N02 | nocode | Claude Science：run_npsn488e8cgavyewp6yhcdavgn、run_tng7xh1vkjmdqf28nsqsc2jpnc、run_9xsq1k3jx4skytz2r86y2vfqcv；都是造数或手例，不是实测
```
