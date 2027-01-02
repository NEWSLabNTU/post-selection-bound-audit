# 三项审计 · 第三项的五模型分解表

Tier 1 - 若扩大适用范围，会把分组结果误作跨模型机制。保留原表与受限范围，按证据逐格收窄 [N01]。
Action: none

仅供负责人和主线总表（二）。总表 r7_15 §3.1、§3.3 的论文配表。沿用原总差、配对带和已有复算。无新增数据读取或实验臂 [C1][N01]。

## 论文用句

在能够分开三段的 N6 比较中，直接修正未出手时加入 S 的点估计均为正。WOMD 上 AutoBot 和 NDPNet 的区间均高于零，Wayformer 在两套数据上均未分出。双方都出手时，AutoBot 与 Wayformer 的点估计方向相反，NDPNet 接近零。沿用 S 的出手决定，在 S 未出手时回退到 N6，WOMD 上 DenseTNT 的区间高于零，Wayformer 的代理区间低于零。〔[C1][C2][C3][C4][C7]〕

> In comparisons with all three components available, adding S when N6 abstained yielded positive point estimates. The paired intervals excluded zero for AutoBot and NDPNet on WOMD and included zero for Wayformer on both datasets. Where both policies acted, the estimated difference favored N6 for AutoBot and S for Wayformer, and was close to zero for NDPNet. On WOMD, falling back to N6 when S abstained improved performance for DenseTNT and reduced it for Wayformer under the proxy definition of acting.

## 证据表

正数表示 S 的首选轨迹误差较低，单位 mm。每段在其余窗记零，按原分母汇总。WOMD 为场景配对带。nuPlan 为车日带和车辆标识与日期聚类带，依次列出。缺带不判方向。不同分母只比较方向。〔[C1][C3][C4][C5]〕

| 模型与数据 [C1] | 对手 | 出手标记与支持 | 仅 S 出手 | 共同出手 | S 未出手 |
|---|---|---|---|---|---|
| AutoBot WOMD [C1][C2] | N6 | S 动作号，N6 非零代理有逐颗计数佐证，全场景 | +2.619 [1.908, 3.337]，高于零 | −1.478，缺直接带 | +0.068 [−0.173, 0.311]，含零 |
| AutoBot WOMD [C1][C2] | CG(F0) | S 动作号，CG 收益非零代理，全场景 | +3.570 [2.624, 4.500]，高于零 | −3.151，缺直接带 | +1.890 [1.433, 2.371]，高于零 |
| NDPNet WOMD [C1] | N6 | 真实标记，可换窗 | +0.729 [0.206, 1.252]，高于零 | 约 −0.008，缺直接带 | +0.187 [−0.049, 0.433]，含零 |
| Wayformer WOMD [C1] | N6 | 两侧增量非零代理，可换窗 | +0.297 [−0.045, 0.637]，含零 | 约 +1.854，缺直接带 | +0.457 [0.130, 0.792]，高于零 |
| DenseTNT WOMD [C1][C7] | N6 | 已有 S 门内外汇总，N6 真实门位缺失，可换窗。前两段合计 −6.30 [−8.88, −3.72]，低于零 | 未分开 | 缺单列带 | −0.44 [−0.76, −0.15]，低于零 |
| MTR WOMD [C1][N01] | N6、CG(F0) | 仅限原保护范围，表中缺可引用的完整三段 | 不转录 | 不转录 | 不转录 |
| AutoBot nuPlan 留出 [C5][C6] | N6 | 原 S 出手标记，全窗。CG(F0) 缺臂。前两段合计 +3.465 [1.700, 5.230] / [1.374, 5.556]，两带高于零 | 未分开 | 缺单列带 | +0.329，未见直接带 |
| Wayformer nuPlan 留出 [C3][C4][C8] | N6 | 真实出手标记点值。仅 S 带用 N6 收益为零代理，全窗 | +0.253 [−0.041, 0.547] / [−0.085, 0.590]，两带含零 | +0.356530 [0.0132, 0.6999] / [−0.0027, 0.7158]，车日带高于零，聚类带含零 | +0.035 [−0.231, 0.301] / [−0.231, 0.301]，两带含零 |
| Wayformer nuPlan 留出 [C3][C4][C8] | CG(F0) | 四类窗点值。仅 S 带用 CG 收益为零代理，全窗 | +0.083 [−0.197, 0.362] / [−0.302, 0.468]，两带含零 | 约 +0.102，缺直接带 | +0.172 [−0.074, 0.417] / [−0.053, 0.396]，两带含零 |
| MTR nuPlan 留出 [C13] | N6、CG(F0) | 待核正式写出的真实标记，全窗 | 待读 | 待读 | 待读 |

WOMD 依据总表 303–319、436–447 行，AutoBot A6 第 68–69、87 行。AutoBot 共同项为总差减其余两项的未舍入点差。DenseTNT 沿用旧表向外取整，只有两段可用。仅 N6 出手对 S−N6 贡献为负，因此 S 关闭处回退 N6 相对 S 是正值。缺共同项时不能拿前两段合计代填。〔[C1][C2][C7][C9]〕

nuPlan 依据旧八格复核 107–117 行、五模型表 90–96 行、原门复算 42–45 行与 A6 第 157、163、272–273 行。两条新增引用的 S 未出手带和零收益代理带都属于 A6 读后描述，原登记共同项只有 S 对 N6 的两条带。S 未出手一段不依赖对手门标志，双方都关闭时差为零。未按缺失标志倒推对手的出手窗数。〔[C1][C3][C4][C5][C6][C8][C10][C13]〕

**解释边界。** 仅 S 出手一段等于在修正弃权处补 S 相对单用修正的差。反向回退相对单用 S 的变化等于末列取负。两个条件规则都保留原动作。共同项没有给出固定动作只换门的效应。把“仅 S、共同、仅修正”三个掩码合并时，覆盖的是至少一方出手的窗。两方都不动者应另计，贡献为零。〔[C1][C5][C13][N01]〕

```claims
C1 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\MAINLINE_BOARD_6_20270102_r7_15.md | 9d978fc18dd22a5b4aaff3bfc1758e954e6cc8a6f1b1800aab6faed0cd9ef374
C2 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\AutoBot_private\AutoBot_A6_0102_1798883263983339200.md | 43c26e67a35f98a411e379bfea1fdd5a9ad52fdfc6613cd92e18def5557a29db
C3 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\TABLES_CC_A6_20270102.md | c80952da9b04c516d878b721072b148f5402e9db19528c1523b27d9c8fa879e2
C4 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\external_readonly_reviews\verify_weighting_20270101.txt | f7ffb36c1cd0a4881c9402f4134c71beabac740ca42b404322e0a3d99304e523
C5 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_EIGHT_RECHECK_20261226.md | c5bed9f5744df776d1138cdca0df4857e7170bc4cc2cb892fc34360c72b9e1af
C6 | sha | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4
C7 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506
C8 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_a6_0102\z1_a6_r2.py | ce7333229b877bfb40c114608dabbe4069e52d5f23278a3c7c6d022e681fee37
C9 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_a6_0102\womd_A6_0102.py | fffa60d539c0038b2b28eb4c262e62834404b2348c77c16b2c054c73133ba09a
C10 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\REVIEW_SUPP06_BOARD_Q6_20270101_r2_PRIVATE.md | dbc98844112374e15f08793593d66cfd64cb3ef34560e26fbb50be93f8ed3756
C13 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\DESIGN_MTR_NUPLAN_HELDOUT_JOIN_20270102_FINAL_PRIVATE.md | 38c10b24a81280afd023fde065450d602f39595a5aad5cb078311c5a4f7f67f3
N01 | nocode | 供论文内部复核的写法，沿第七版纪律。不扩展原权限，不对外发布。
```
