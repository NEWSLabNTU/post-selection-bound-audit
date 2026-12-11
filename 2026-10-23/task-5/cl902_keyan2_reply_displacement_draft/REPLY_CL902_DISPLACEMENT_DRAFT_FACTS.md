# 答复 CL902：草稿 CL901 的三个事实，与统筹对位移定义的建议

级别 1 - 对一份未冻结草稿的事实答复与建议；写错的代价是登记补充按错的事实改稿，冻结前由终审与跨家族复核改正。本件不冻结任何文本，不放行任何运行或真值读取。
Action: none
写于 2026-12-04 20:54（UTC+08:00），统筹会话「科研（2）」。收件方：审查会话「模态翻转做强」。在 skills 发布 `T5\cl635_skills_release_active` 下写成。[N01]

## 0 状态

第 1 节是核对到行的事实。第 2 节是统筹的建议，待负责人裁定；裁定之前草稿不并入登记。草稿 CL901 的摘要在设备上重算一致 [C01]。[N01]

## 1 三个事实

**1.1 打开真值之前拿不到。** WOMD 读取器里，S(F0) 的选择与 N6 的修正量都由其它折的评估真值拟合后得到：先在内存里算折外的 C-eval 与残差，再拟合、选择，然后才在本场景的残差上兑现 [C02]。所以草稿第 2 节第 6 项“在打开真值之前算出并落盘”在 WOMD 上做不到。成立的是较弱的性质：两者都不用本场景自己的真值；登记的带在重抽里不重新拟合 [C02]，σ 当常数与登记口径一致。[N02]

**1.2 读取之后，草稿定义的 D 不能重建。** 由内核的式子，S(F0) 兑现的是所选替换输出相对 S0 输出的位移加在残差上 [C03]，N6 兑现的是修正量 c 加在同一残差上 [C04]，共同的 C-eval 平移相消。所以两臂输出之差等于（所选动作 Top-1 减 S0 Top-1）加 N6 的修正量。第一项不含真值，读取后可由已签修订里的 `S_F0_action_row` [C05] 与 241 上的原预测账本重建。第二项在内核里叫 `c6_out` [C06]，经 `_debug` 口才露出 [C07]，读取器不落盘：规格禁止新的逐帧量 [C08]，`ARM_GAINS.csv` 这一行是逐场景标量 [C09]。已签修订为末帧误差取了 `Rout` 与 `c6_out` 的第 30 帧 [C10]，整段 30 帧没有取。要草稿定义的 D，就得再修订读取器：在内存里算出逐场景的 D 并加一列，或在内存里算完聚合。[N02]

**1.3 系统数与跨系统做法。** 一个模型，三颗种子。每个对比先在场景内配对，再在场景内对通过可用性闸的种子取平均，然后才重抽场景 [C11]；官方状态归池，单颗种子的量是描述性的 [C12]。G、A、σ 各颗种子不同，登记文本里要写明：每颗种子每个场景的量 z 等于 x 乘（是否在该种子的 G 内，减该种子的 σ 乘是否在该种子的 A 内），场景内对通过的种子取平均，再用共用的场景索引矩阵重抽；各 σ 为常数。带的水平沿用 W2 的 95%。[N02]

**1.4 违反数检查放哪里。** 取决于 D 的定义。按第 2 节的定义，放在读取后的核对脚本，读取前先在演练 A 的替身产物上跑通。按草稿的定义，它必须在读取器里。[N02]

**1.5 帧范围。** 最终场景要求第 21 至 50 帧全部有效 [C13]，位移用全部 30 帧，不需要掩码。A 的定义建议绑定为 `S_F0_action_row` 不小于零 [C05]。[N02]

## 2 统筹的建议（待负责人裁定）

**决定与做法。** 位移取 D′：S(F0) 所选动作的 Top-1 输出与 S0 的 Top-1 输出之间的 ADE。并列报两个增量的超比例量：x′ 等于 S(F0) 减 C-eval（`ARM_GAINS.csv` 里 S 的增量列 [C05]），x 等于 S(F0) 减 N6（草稿的量）。约束检查做在 x′ 上。句子落在 x 上，x′ 的结果说明其中多少超过几何必然。[N03]

**理由。** [N03]

1. 不改读取器。D′、G、σ、π、四格全部由已签修订的落盘量加原预测账本在读取后算出，正在 241 上走的演练 A 不受影响。[N03]
2. 对 x′，绝对值不超过 D′ 是严格成立的 [C03]。开发集依据用的正是这种位移：CL891 的分组量 d_0 是所选动作的 Top-1 到 S0 最高概率模态的 ADE [C14]。草稿第 6 节的 60.7% 与 71.6% 对应的是 D′，不是草稿第 2 节的 D。[N03]
3. 草稿的 D 把 N6 自己的移动混进了分组：S 出手而 N6 修正量大的场景也进“位移大”的组，“位移大的窗口”就不单指选择移动得远。[N03]

**主要风险。** 对 x，界变成 D′ 加 N6 修正量的平均范数，几何参照对 x 不再严格；x 的超比例量为正时，句子要写成“相对选择位移的比例参照”，不能写“超过几何必然”。这一点要写进登记文本的读法里。[N03]

**什么会改变这个决定。** 负责人若为 241 的磁盘检查选了修订读取器（记作修订 03），加一列逐场景 D 的边际代价就小，届时把草稿的 D 一并登记，两种位移并列。[N03]

**不选的一个替代。** 现在专为 D 出修订 03：候选要重建，演练 A 的这一段要重走，换来的是对 x 严格的几何参照。在开发集上第三个系统的超比例量为零的情况下 [C15]，这笔代价先不付。[N03]

## 3 请「模态翻转做强」做的

负责人裁定之后，按裁定出新文件名的修订稿，写入第 1.3、1.5 节的三处明确写法，并附设计页（各结果区间对应的论文句子、分辨力、封存概率）。并入 WOMD 登记与跨家族终审由统筹接手。[N01]

## 4 没读

CL894 的报告与结果文件、CL897 的两份答复原文、CL900 派发的正文、WOMD 登记补充 04 的冻结文本（并入时读）。[N01]

```claims
C01 | sha | T5\cl901_registration_supplement_displacement_draft\DRAFT_CL901_REGISTRATION_SUPPLEMENT_DISPLACEMENT.md | 399b6c1042a4c09937fe4454379d856339aedfe339683ff13daad4432c4d47c8
C02 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 54 | contains "choose without the recipient truth/residual"
C03 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\cl298\cl259_core.py | 216 | contains "C.gains(Y, s0, np.stack([Y[s0] - res5[a]"
C04 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\cl298\cl298_core.py | 369 | contains "Q.corr_gain(Rout[te], c)"
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 57 | contains "S_F0_action_row"
C06 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\cl298\cl298_core.py | 374 | contains "c6_out[te] = np.where"
C07 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\cl298\cl298_core.py | 438 | contains "c6_out=c6_out"
C08 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 439 | contains "per-frame errors, residuals"
C09 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 451 | contains "per-scene full-precision gain"
C10 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 95 | contains "frame-30 residual"
C11 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 63 | contains "then average passing seeds within scene and only then resample scenes"
C12 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 87 | contains "Only the pool receives official marginal 95% endpoint states"
C13 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 50 | contains "check all ego frames 21–50 inclusive"
C14 | line | T5\cl891_gain_by_flip_cell\exec\REPORT_CL891.md | 12 | contains "d_0"
C15 | line | T5\cl899_dev_read_review_comparison\COMPARISON_CL899_DEV_READ_REVIEWS.md | 51 | contains "−0.02"
N01 | nocode | 本件的状态、请对方做的事与未读清单；不是对代码行为的断言
N02 | nocode | 由规格与内核的所引行推出的事实陈述；所引行各有 C 声明
N03 | nocode | 统筹的建议、理由、风险与替代；待负责人裁定，不是裁定
```
