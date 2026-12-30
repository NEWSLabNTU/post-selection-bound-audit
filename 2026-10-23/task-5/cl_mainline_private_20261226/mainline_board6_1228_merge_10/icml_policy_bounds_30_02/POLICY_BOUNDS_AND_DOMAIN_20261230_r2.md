# 界能指导哪个决策，留出结果要区分哪两种解释

Tier 1 - 把模拟分布上的最优写成真实收益，或把对照变化写成选择改善，会改变论文解释。可从旧表和已签方法逐项回查。[C01][C07][C08]
Action: none

供负责人讨论。保留第七版原表、既有抽号、终点和所有签件。下文的读前设想没有登记、没有派发。本文未查询逐窗记录、标签、留出输入或未公开的事前判断。[C01][C19][C20]

## 一　先把最值得检验的区别说清楚

**新算术，未作跨域检验。** 下表用三颗合并、全部窗，改善单位 mm。WOMD 场景等权，nuPlan 按原三级车日权。各域的 C 是各自的校准起点。H 是原生单换事后改善。这里只用 H 作量尺，列的是均值之比。[C01][C03][C19][C20]

| AutoBot | S 对 C | N6 对 C | S 对 N6 | 原生 H | (S 对 N6) / H |
|---|---:|---:|---:|---:|---:|
| WOMD | 16.615 | 15.406 | 1.209 | 75.106 | 1.61% |
| nuPlan 留出 | 6.324 | 2.530 | 3.794 | 64.377 | 5.89% |
| 后一行减前一行 | −10.291 | −12.876 | +2.585 | — | +4.28 个百分点 |

在两份已交汇总的点值上，S 在 nuPlan 相对 N6 领先更多，S 自己相对校准的改善却更小。两者同时成立，因为 N6 相对校准的改善减少得更多。换用同一个 H 作分母，差的方向仍然相同。两条边际带作外端投影，日级为 [−1.090, 6.182]，聚类为 [−1.316, 6.408]。这两段只说明凭现成区间还排不掉反方向，不能当成跨域直接差的置信区间。[C01][C03][C20]

**旧结果。** 11 月 18 日 CL253 的 S 对 CG 在 CL259 第 209 行复现。CL259 第 188、196 行给出另外两项。AutoBot nuPlan 开发集，S 对 CG、N6 对 CG、S 对 N6 为 5.916、3.415、2.501 mm。N6 的设计与筛选看过开发集，开发集承担探索。留出没有 CG。+0.757 mm 来自 AutoBot WOMD 可换窗的内折选臂，见总表 §2.4。[C01][C02][C09][C14]

**新算术。** CL182、CL152、CL167 三份开发集报告的 H 均值约 63.899 mm。相对于 H，开发集 S 对 CG 和 S 对 N6 的增量为 9.26% 和 3.91%。WOMD 对应的两项为 3.08% 和 1.61%。换对手就会改变落差。原分子区间端点除以 H 点值只做单位换算。[C01][C02][C03][C04][C05][C06][C19][C20]

## 二　给 Jerry 的回答

**旧结果与换写法。** 单次动作余项已有 CL486 投影符号补页，条件方向与事后择优的区别见 12 月 27 日讨论稿及第七版 §4.5。补充 03 第十六版和附页中的对手可按评价真值重调，逐抽下界核求解质量。直接把这个最优解或其对偶方向交给本窗会泄漏评价信息。几何差额的最小化还会奖励保守动作，例如不动的单次上下界重合，改善为零。[C01][C07][C18][C21][C22]

**本轮推导，只是待检验的方法。** 设一帧的残差为 e，当前输出已含所选起点。设 r 为残差长度，h 是待加的位移。固定决策信息和一个条件分布。按真实条件分布计算时，下界约束真实条件均值。换成补充 04 的模拟分布 Q 时，只约束 Q。两者必须分开。[C01][C08]

先取任意正数 $\tau$，不把它当作新的实验门槛。令

$$
 b=E[1_{\{r\ge\tau\}}e/r],\qquad p=P(r<\tau),\qquad
 c=E[1_{\{r\ge\tau\}}/r].
$$

指示函数之外的项直接置零。在较大残差帧上用二次余项，较小残差帧上用反三角不等式。单帧期望改善因此满足 [C01][C22]

$$
 b^\top h-p\|h\|-\tfrac{c}{2}\|h\|^2
 \le E[\|e\|-\|e-h\|]\le b^\top h+p\|h\|.
$$

- **直接修正。** 固定长度后对准 b 最优，再最大化关于长度的一元凹二次式。若 $c>0$ 且 $\|b\|>p$，取 $h=(\|b\|-p)b/(c\|b\|)$。否则不动。向量抵消会缩短步子，接近命中的质量也会缩短步子。这里的 p 是概率，不是总表的先验位移。[C22][N01]
- **选择动作。** 在同一分布下逐帧算下界，再按 ADE 平均，只能从合法整条轨迹中选。若从校准出发，把不动纳入。若从 CG 出发，比较一条替换和现有 CG 时，h 是两条输出之差。允许保留 CG 就形成混合策略，不能当作纯替换策略。
- **界如何用于计算。** 已经精算若干动作后，候选上界严格低于当前最好值即可排除。最大剩余上界与当前最好值之差的正部给出尚可能多赚的上限。若上界还很宽，继续精算。相同 Q、参数、菜单、出手条件与破并列规则下，精确筛选只能复现穷举最优。省时与否要实测，完整菜单输出仍需可见。
- **界如何用于学习。** 可在训练折预测以上三个量，用相同训练侧信息比较成对策略。直接把拟合值代入不会自动给真实条件均值的下界。此方向的价值在泛化或计算成本，只把同一份 Q 再优化一次，无法超过它的精确最优。没有验证前不把下界当安全保证。

**重要限制。** 上述连续解允许每帧独立修正，适用于逐帧欧氏距离平均。若有动力学、共享权重等约束，须按原可行集求解。对固定 Q，补充 04 的逐帧几何中位数已最小化无约束距离，选择臂已在合法集合穷举。这条推导不主张数学首创，不替换任何签定动作。[C08]

## 三　实验已经排除了哪些捷径

- **旧结果。** CL259 的纯方向 S_dir 对 S 为 −5.317 [−8.737, −1.898] mm，放宽尺度网格的 S⁺ 对 S 为 +0.021 [−1.205, 1.247] mm。前者是预测方向的投影代理，门槛也重选，不能单独归因于排序。定义见规格 61–62 行、核心程序 134–148 行和计算入口 433–435、546 行。[C02][C14][C15][C16]
- **旧结果。** 同日 CL290 第一部分在 N6 加预存供窗偏移库之后允许本窗覆盖，T2 对 T1 为 +1.36 [−0.03, 2.76] mm。曾经试过混合，不能把提出混合这件事当成发现。两份开发实验都限 AutoBot nuPlan。[C13]
- **方法分工。** 补充 02 的甲问折外实得，补充 03 问给定对手重配后还能否追上，补充 04 的 F2、F3 分别判选择和修正有没有改善，F1 判新两臂谁领先，I 判相对位置变化。若 F2 提升而 F3 提升更多，选择器有进步仍可相对落后。I 要看直接配对带。原四格与 MTR 的适用范围分别依原文。[C01][C07][C08][C09][C17][C18]

## 四　半页读前预测草案，供讨论

**动机来自已见的 AutoBot，不能让它再作新预测的验证格。** 既有留出终点和双带不动。Wayformer、MTR 的 nuPlan 留出使用同一批录制。WOMD 折外与 nuPlan 开发拟合后冻结还同时改变了训练、聚合和场景构成，故下述预测限于已测配置。[C01][C09][C10]

1. **预测。** 在 Wayformer 和 MTR 上分别预期 nuPlan 留出的 S 对 N6 平均优势大于各自 WOMD 的全窗值 1.445 和 0.591 mm。此处沿用 AutoBot 有共同读数的 N6。论文主对照仍用独立选参 CG(F0)，另看对应的 0.983 和 0.122 mm。CG_S 只诊断同参。[C01][C09][C20]
2. **区分解释。** 另列 S 对校准、N6 对校准、CG 对校准。若 S 自己没有多赚而相对差变大，对手的改善必然减少。反过来，若 nuPlan 对手相对校准的改善非负，且 S 对它的优势超过 WOMD 上 S 的全部校准后改善，Wayformer 为 2.033、MTR 为 0.905 mm，则 S 自己相对校准也必然多赚。这里是点值恒等式的推论，不是另设达标线。[C01][C20]
3. **判读。** 两格同向先写方向复现，若只对 N6 成立，限于该对手。任一格反向则两格一致的点预测落空。带含零时留作未分出。不能从另一格结果不显著推出 AutoBot 独有。若要写跨域差异，须直接估计两域差的差，保留各域配对、原聚合与同域模型间的共同抽样，不能用各格分别过线替代。
4. **表格。** 先给原单位配对差，再并列两个均值之比。在每一组合法抽号中同时重算分子与分母，分母不正的处理要在读前说清，保留原主结果。未核齐逐窗联结、抽号或权限的格只给已核点值。没有为此开启任何读取。[C01][C09][C20]

**写作建议。** 可以写实测中相对优势和自身改善的方向可能不同。暂不写跨域的因果机制、普遍的微小效应或新算法已经胜出。新科学发现待真实结果。无需因此改变 06 判定与评分分开的原顺序。[C11][C12]

### 范围与出处

原始显示值、输入摘要和复算算式见 [复算输出](records/scales.txt) 和 [程序](policy_scales.py)。旧稿仅提供已转录的 H 一列，唯一总表仍是 r7_4。来源列出本轮实际核到的记录，不主张整个项目中首次出现的日期。核对止于汇总精度。未算新抽样区间、功效、用时或真实标签。[C01][C03][C19][C20]

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r5.md 仅追溯全窗原生事后上界一行，论文读法从第七版。[C01][C03]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 机制第五版主体与已签补充合读。[C07][C08][C17][C18]
SUPERSEDED-OK WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md 仅说明走查时演练过的步骤，不作现行执行依据。[C12]
SUPERSEDED-OK P06_F3_30N01_r2.md 仅核原执行单范围，不作新执行依据。[C11]

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C02 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C03 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506
C04 | sha | T5\cl182_seed1_scoring_store_b6\REPORT_CL182.md | 9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79
C05 | sha | T5\cl152_seed2_oracle_descriptives\REPORT_CL152.md | dafd75a5535648be0eb5f9871ffb3fbb3d3c6e927de3e6db7add677fd2ceeebd
C06 | sha | T5\cl167_seed3_scoring_and_descriptives\REPORT_CL167.md | 206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C08 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C09 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C10 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_F3_30N01_r2.md | 92ed724f88e97a1b11d28072514b8cbe5fffee9a001fa9eb16c6aa1e4d656ff5
C12 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C13 | sha | T5\cl290_own_swap_override\part1\REPORT_CL290_PART1.md | 16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0
C14 | sha | T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md | bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254
C15 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C16 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291
C17 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C18 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C19 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_policy_bounds_30_02\policy_scales.py | d4322c4d760d8da5eb455d464ab8e165801af2a1bd6dec2cd0aac677522548dc
C20 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_policy_bounds_30_02\records\scales.txt | f0cd5821740cdc03af94255e575849855ea2968842a6a2f6e334d2ae9c7fbac3
C21 | sha | T5\cl_mainline_second_use_20261226\MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md | a573d4e6cb272e1b732be09bd9fecb303ab7ba806b7e8d70d26bf582d921dd7d
C22 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 32 | contains "g − B ≤ D ≤ g"
N01 | nocode | 此行只对已写出的下界作解析极大化，不涉及程序实现。修订稿接替初稿，仅为第 44 行补注，保留原核验记录。
```
