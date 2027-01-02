# 三项审计 · 第三项的五模型分解表（第二版）

Tier 1 - 若扩大适用范围，会把分组结果误作跨模型机制。保留原表与受限范围，按证据逐格收窄 [N01]。
Action: none

仅供负责人和主线总表（二）。总表 r7_15 §3.1、§3.3 的论文配表。沿用原总差、配对带和已有复算。只读既有汇总和程序，未打开标签或逐窗实件，未增加实验臂 [C1][N01]。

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

## 修正在 S 门内、门外的收益

本行是审计三的读后补充。仅列定义和已有证据状态，等 MTR 留出完成后再按原权限核算。每格同列门内均值、门外均值、内减外及其配对带。N6 为跨格对照，CG(F0) 另列，绝不替代 N6。上表末列是对全体的贡献，取负后仍须除以门外权重才是门外均值 [C1][C22][C29][C39][N02]。

| 指标 [N02] | AutoBot | NDPNet | Wayformer | DenseTNT | MTR |
|---|---|---|---|---|---|
| **修正在 S 门内、门外的收益**，mm [C1][C5][C22][C23][C24][C29][N02] | WOMD 用 S 动作号。nuPlan 有原门汇总，条件差带待核，缺 CG(F0) | WOMD 两侧真实标记。nuPlan 无此格 | WOMD 用增量非零代理。nuPlan 有真实门联合统计，按原指标核可用字段 | WOMD 有真实 S 门，缺 N6 真实门。保留 K6 例外。nuPlan 无此格 | WOMD 保留原域。nuPlan 核正式写出的门位和可用动作，不用演练数 |

**两个分母。** A 和 F 分别指 S 和 N6 实际出手，Y 为 C-med 的首选误差减 N6 的首选误差，N6 弃权时为零。先按实际 S 门分组，比较 E[Y｜A=1] 与 E[Y｜A=0]，保留 N6 弃权窗。再限 F=1，比较双方都动与仅 N6 动的条件均值。后者需要 N6 门位，不能用非零收益替代真门。真实 S 门缺时只报代理。WOMD 用本格可替换窗，nuPlan 保留原登记全窗权重并标明无合法替换的结构零。判别选窗时另看可换支持，避免把空菜单当成挑窗能力 [C1][C22][C23][C29][N02]。

按实际组权重归一。WOMD 逐颗保留外折，确认是否由折间差异带动。nuPlan 沿用录制内、车日内、车日间的登记权重。合并贡献沿三颗等权，合并条件均值为加权贡献除以对应组权重，另列逐颗结果。两者之差按同一次场景或车日整群重抽同时更新分子与分母，nuPlan 另按原双向聚类口径处理比率差。空组与缺标记记缺，权重、正零负和分位数跟随对应支持。现有回退带不可当作新差的区间 [C1][C28][C29][N02]。

### 旧结果允许的推论

- **回退净值与筛选方向可以不同。** 记 μ=E[Y]、q=P(A=0)、B=−O。恒等式 B=qμ−Cov(A,Y)。两组均有支持时，Cov(A,Y)=q(1−q)×门内外均值差。B 是回退相对单用 S 的增量。qμ 是同样覆盖比例下按总体平均收益计算的参照。μ 仍含 N6 自己的门 [C1][C22][N02]。
- **原表的符号核算。** Wayformer WOMD 要对比同为可换窗的 +1.060 和 −0.457，门为代理。DenseTNT WOMD 的 +0.44 小于 (1−0.95165)×21.83。因此两格合并点值都与 S 门内的实际修正平均收益更高相符。这只比较保留 N6 弃权零值的两组，尚无这个差的直接带。原表已报告 DenseTNT 的 S 门覆盖 N6 正收益额的 97.83% 和亏损额的 97.48%，均超过出手率。这里不把大额变化集中解释为预见正负 [C1][C5][C7][C22][C24][C25][N02]。
- **已有的换门和换动作对照。** AutoBot nuPlan 原门对难度门，在整批、录制内两种同名额比较中，S 与 N6 各自的两带均高于零。Wayformer nuPlan 的两项 S 换门比较均未分出，N6 的整批比较仅聚类带高于零。固定 S 门对均匀动作的优势在两格各自的两带均高于零。这些已有对照可分别检验门和动作相对指定参照的收益。它们不把 S 的门施加给 N6。AutoBot 留出在 N6 已出手内的旧分层中，十二项有十一项仍未定 [C1][C5][C26][C27][C28][C30]。

### 四格交叉的可识别范围

**跨模型的两个来源。** 若两模型在相同场景和对应的独立评估单位上有可核的真实标记，固定一列 N6 收益，比较分别采用两模型的 S 弃权集合时保留的收益。再固定同一集合，比较两列 N6。只用各自的回退数，交叉的两格仍空。两模型出手率不同，筛选强弱宜与同覆盖率的平均参照对照。Wayformer WOMD 的非零代理依赖事后得分，不能据此宣布可部署的跨模型筛选。这里只说明识别限制，不合并原域记录 [C1][C5][C22][C23][N02]。

固定 N6 的去门动作，在同一批有动作的窗上用 S 门与 N6 门各算一次。两者的差只落在门位不一致的窗。再固定 S 的门前赢家比较同一对门。四格两条路径各能恢复同支持总差。若两种动作下的门差不同，结论要分动作报告。实际出手频率也会变，不能解释为等名额的纯筛选。P12 第五版第三节第 1 项已保留 S 与 CG(F0) 的门前假想量，第 4 项是几何分档，不能用作 S 与 N6 的完整交叉 [C28][C31][N02]。

MTR 的 r4 施加程序在 PACKAGE.json 的逐颗 tables 中保存 n6_pool 和 s_nonfinite。无轴、无有效投影或投影为零时，修正向量填零，有限性本身不表示可动作。逐窗须有有限的 x_N6_score 和有效的 S_best，另与已存的可评分范围取交集，S_best 为 −1 时不索引。接标签第三版保存 n6u、逐动作的校准误差和实际标记，S 关门时结果里的动作键为空。完整交叉还需原冻结数组的门前编号或等价的已有投影。只看评分汇总不能保证覆盖。以正式成件为准，缺失保持缺失 [C14][C16][C19][C20][C21][C32][C33][C34][C35][C38]。

Wayformer nuPlan 的八臂首选误差已有 n6u。C-med、N6、n6u 依次为 263.492、263.040、266.552 mm。去掉 N6 自己的门后，相对校准的合并点差约 −3.060 mm。仅为已显示点值的算术，未给该差的带。无资格窗沿用 C-med，该比较不能替代 S 的分组。逐窗动作编号及真实标记的可用范围按原记录 [C28][C29][C30][C36][C37][N02]。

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
C14 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_DIFF_r3_vs_r2_8c3caa77_20270101.patch | b53ea2724a39b8e83a5ae563089c58f0d75e63bfc5fd3b81bfedd730897c350c
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_REVIEW_AND_POLICY_r3_review2.md | 98be08fa5e2cae2e6b74576e9397968199f1d2207f9373ea7b8d6aa043060719
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\core_n.py | f1e2427a0702977caefd5c36726b02a6519c64313c4eb8dbb907205a8161feb0
C20 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_MTR_JOIN_DIFF_vs_repo_a25d0f06_20270101.patch | a2862739cba0c3237f3bbf6d5b0b49e9906aa79ccf39af42905dbb847e71b954
C21 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C22 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md | b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1
C23 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C24 | sha | T5\cl_mainline_board_dense_20261222\REVIEW.txt | dfc373ea50c0421697143503dce0f3c30aeee4fa0d0672d3f414fa4917dc8038
C25 | sha | T5\cl_mainline_board_dense_20261222\review.py | 0a46fa03cf205649efd53eb8adeb0ffc4a21406406e62f80ddcd93cd4f27d7d2
C26 | sha | T5\cl_mainline_difficulty_20261222\DIFFICULTY_20261222.md | 46c7e329d0baa4086dc932b0d701d9de43fb5d2a3aa1dfdb3cc9c17834ddb47e
C27 | sha | T5\cl_mainline_selection_note_20261221\SELECTION_NOTE_20261221.md | 69db356b40bea267a9f0865c30b8f81982b8eb37579390dfdbedd51420f64c33
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fitNODE_A\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C29 | sha | T5\cl_mainline_operations_20261222\WF7B_JOINT_SCOPE_20261222_r3.md | cad1b8dc8b11f4f572ae22c510b63c23d4ced43f4f868c371a479abe51513464
C30 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\external_readonly_reviews\CC_WF_READBACK_AND_MTR_PREFLIGHT_20270101_PRIVATE.txt | e710d2dba0f8bd74df065ecd3b2974ae4490c5b409b0fd92cff334d15de16627
C31 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r4\held31_release\code\actions.py | bf554395387df2f65eb33cc607c805a02fd87d1f27843e722ca05d314eb0e5a3
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r4\held31_release\code\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r4\held31_release\code\mtr_apply.py | 570a0fc67b6bf57fe455d110ccca50092986bd72885ab3a60b9ff75242267099
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join3.py | 1bb8497ba76ebdc725ca6b32c21d8013de5496086649937a8b9bc2ce10bc8b99
C36 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\six_r2.py | 55c90a77fc40c3920b670b7c9a49da847bd6126cd75862193c4e50bad3695eb2
C37 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\secondary_r2.py | daceae7f5732ab4181aa1846261e53fa96ef02ce16c60e59500cb423cde33424
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\postlabel_analysis_mtr.py | b74fd111929755a4e8b1aa2160e3f26a13900d728273002e82a30518bd020c1a
C39 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\THREE_PART_FIVE_MODELS_20270102_PRIVATE.md | 871e0981bcb4d2ec28639128350f25e6dbd358ec514b1f0e61700e1f8b22e40a
N02 | nocode | 负责人本轮只加门内外一行，数值等 MTR 完成后再算。正文判断由既有数值和恒等式给出，不代表逐窗统计已完成。只给负责人，不作派工。
N01 | nocode | 供论文内部复核的写法，沿第七版纪律。不扩展原权限，不对外发布。
```
