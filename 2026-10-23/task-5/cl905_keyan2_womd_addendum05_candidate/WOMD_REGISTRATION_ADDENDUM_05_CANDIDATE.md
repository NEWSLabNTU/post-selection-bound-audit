# WOMD 训练与评估登记稿 v1.0 补充说明 05（冻结候选稿；未冻结）

级别 3 - 本件冻结之后是一份不可撤回的事先登记；写错的代价是 WOMD 读取之后一组描述量的定义或读法有误且不能再改。本件自身不冻结任何文本：冻结要等跨家族终审与负责人的冻结裁定。
Action: none
写于 2026-12-04 21:11（UTC+08:00），统筹会话「科研（2）」。底稿是审查会话「模态翻转做强」的草稿 CL904 r2 [C01] 与设计页 [C02]。在 skills 发布 `T5\cl635_skills_release_active` 下写成。[N01]

## 0 范围与不动的东西

本补充说明给补充说明 04 [C03] 增加一组描述性次要量。它不改冻结版登记与补充说明 01 至 04 的任何文字，不改任何臂、终点、状态判据与带的水平，不改读取器及其放行所绑定的文件，不增加真值访问。本稿的量全部在三颗种子的读取与联合步骤完成之后，由留在 241 上的已登记产物与原预测账本算出。本稿须在读取器放行之前冻结、打时间戳并推送。[N02]

依据的负责人裁定（12-04，由「模态翻转做强」转述 [C01]，冻结裁定时一并确认）：19:13 分组以位移大小为主、四格作描述；20:34 开发集不为这条线读真值，统计量取超出位移份额的部分；21:02 位移取所选动作到原生输出的距离，并列报两个增量。[N01]

## 1 服务的句子

选择的收益是否比位移本身所占的份额更集中在选择移动得远的场景；超出最好的同信息修正的那部分是否也如此。[N02]

## 2 定义

对每颗通过可用性闸的种子、每个最终场景：[N02]

1. 两个逐场景增量，取自该种子的 `ARM_GAINS.csv`。x′ 等于 `S_F0_increment_mm`，即 S(F0) 相对 C-eval 的增量；x 等于 `S_F0_increment_mm` 减 `N6_F0_increment_mm`，即 S(F0) 相对 N6 的差 [C04]。两者在全部最终场景上分别就是 W1 与 W2 的逐场景量 [C05][C06]。[N02]
2. 出手集合 A：`S_F0_action_row` 不小于零的场景 [C07]。[N02]
3. 位移 D′：该行号在该种子原账本里所指动作的 Top-1 输出，与 S0 的 Top-1 输出之间的 ADE；取 30 个评分帧的欧氏距离的平均，乘 1000，单位 mm。最终场景的这 30 帧全部有效 [C08]。D′ 由行号与预测账本算出，不用真值坐标。[N02]
4. 约束：每个出手场景 x′ 的绝对值不超过 D′（容差 1e-6 mm）。依据是内核里选择的收益按“所选输出相对 S0 输出的位移加在同一残差上”兑现 [C09]，逐帧反三角不等式再取平均。对 x 这条约束不严格成立，不检查。[N02]
5. 组 G：A 内 D′ 最大的五分之一。在该种子的 A 上取 D′ 的线性 80% 分点（`numpy.quantile` 线性插值），D′ 严格大于分点的场景属于 G。[N02]
6. 份额：σ 等于 G 内 D′ 之和除以 A 内 D′ 之和；π 等于 G 的场景数除以 A 的场景数。场景等权。[N02]
7. 逐场景的量：z′ 等于 x′ 乘（是否在 G 内，减 σ 乘是否在 A 内）；z 把 x′ 换成 x。a′ 等于 x′ 乘是否在 A 内；a 把 x′ 换成 x。G、A、σ 各颗种子各自取值。[N02]
8. 合种子与带：场景内对通过的种子取平均，再重抽场景 [C10]；用补充说明 04 的 20,000 行场景重抽索引矩阵与百分位区间 [C11]；水平为固定的 95%，标为描述性的 [C12]。σ 与分点在重抽里是常数，与读取器“重抽里不重新拟合” [C13] 的口径一致。超比例量 V′ 与 V 是 z′ 与 z 的池化均值；出手部分的贡献 C′_A 与 C_A 是 a′ 与 a 的池化均值。每颗种子的同名量与带一并给出，只作描述。[N02]

一处事实：S(F0) 的选择要在真值进内存、用别的折拟合之后才有 [C13]，所以 A、G 与 σ 不是读取之前的量。成立的是：它们不用本场景自己的真值坐标。[N02]

## 3 报什么，怎么读

报（池化与每颗种子）：A 的场景数、π、σ、分点、G 与 A 各自的贡献、V′ 与 V 的点值和带、G 与 A 各自每毫米位移的收益、约束的违反数。[N02]

带的端点恰为 0 算含 0 [C14]。带缺失或非有限时依赖带的读法记 NA，点值照报。带以这几颗 checkpoint 为条件，假定场景彼此独立 [C15]。[N02]

对 x′：C′_A 的带下端不大于零时不设读法，只打印表。否则按 V′ 的带：[N02]

- 下端大于零：“选择的收益在它移动得远的场景里更集中，超过位移份额所能解释的部分。”
- 含零：“选择的收益落在位移所在之处，与按位移成比例分不开。”给出 V′ 与半宽。
- 上端小于零：“大位移的效率较低，收益不成比例地来自小幅调整。”

对 x：C_A 的带下端不大于零时不设读法，只打印表，写“出手场景里没有可供定位的超出修正的收益”。否则按 V 的带：[N02]

- 下端大于零：“超出修正的收益在选择移动得远的场景里更集中，超过按选择位移成比例的参照。”
- 含零：“超出修正的收益与按选择位移成比例分不开。”
- 上端小于零：“超出修正的收益不成比例地来自小幅调整。”

对 x 的任何一句都不写“几何必然”或“位移所能解释”。这些读法不设状态，不参与 W1 至 W4 的判定，不说模态跳变是原因。[N02]

## 4 读取后的核对

计算由一个读取后的脚本在 241 上完成。脚本在读取器放行之前定稿并记下摘要，先在演练产物上跑通下面三项。[N02]

1. 锚点：x′ 与 x 在全部最终场景上的池化均值与 95% 带，重现联合步骤已算出的 W1 与 W2 的点值与带 [C05][C06]。这一项在种子平均与重抽的次序颠倒时会不过。[N02]
2. 约束的违反数为零。不为零说明行号、账本与收益没有配对上，本稿的量不报。这一项在行号错一位时会不过。[N02]
3. 安慰剂：在每颗种子的 A 内等概率抽 200 个与 G 同样大小的假组（`Generator(PCG64(SeedSequence([20261204, 905, 种子号])))`），各自算 σ 与 V′ 及其带，报带不含零的比例。[N02]

## 5 描述性附表

按已签读取器修订里的两个无标签指标 [C16] 分成的四格：所选动作自己的最高概率模态编号是否不同于 S0 的；所选动作的 Top-1 输出最近的 S0 原生模态是否不同于 S0 的最高概率模态。各格报场景数、场景数份额、位移份额、对 x′ 与 x 的贡献、每毫米位移的收益，只给点值。场景数不大于 4 的格子只报个数 [C17]。[N02]

## 6 不登记的量

过半量；按收益幅度造的参照；按场景数份额的富集量；S(F0) 输出与 N6 输出之间的位移（读取后不能重建，负责人已裁定不为它改读取器）；S_proj。[N02]

## 7 披露

1. 五分之一这个分组、位移 D′ 与超比例量这个统计量，是看过 nuPlan 开发集的探索性结果之后选的：未修正基线、S-PI-med、三系统平均，位移最高的五分之一占位移份额 60.7%，超出部分 0.946 mm，名义 98.75% 日级带 0.111 至 1.781；S-PI-mean 的带含零；第三个系统的点值为零 [C18]。WOMD 的评估真值在本稿冻结时没有被读过。[N03]
2. 对 x 的参照不是界。S(F0) 出手而 N6 修正量大的场景里，x 可以超过 D′；本稿不区分这种情形。[N02]
3. WOMD 上的分辨力在读取前算不出来，因为选择要等真值进内存才有。[N02]
4. 起草方与统筹各有一份封存的概率：起草方的在设计页 [C02]；统筹的另存一份，摘要记在假设与推理台账 12-04 的条目里，读取结果回来之后公开。本稿不设计分的预测。[N01]

```claims
C01 | sha | T5\cl904_registration_supplement_displacement_r2\DRAFT_CL904_REGISTRATION_SUPPLEMENT_DISPLACEMENT_r2.md | 18e0d1e854a231502a38c01f2d3815e8bd36c32f46c60578b012692c9205f8a9
C02 | sha | T5\cl904_registration_supplement_displacement_r2\DESIGN_CL904_DISPLACEMENT_SHARE_20261204.md | a3f0c4affae88573e55267ada652924c191d65201c633c395e777702d5a3c912
C03 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C04 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 183 | contains "'%s_increment_mm' % nm"
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 200 | contains "series['W1:S-C-eval']"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 201 | contains "series['W2:S-N6']"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 57 | contains "S_F0_action_row"
C08 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 50 | contains "check all ego frames 21–50 inclusive"
C09 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\cl298\cl259_core.py | 216 | contains "C.gains(Y, s0, np.stack([Y[s0] - res5[a]"
C10 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 63 | contains "then average passing seeds within scene and only then resample scenes"
C11 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 400 | contains "20,000 行的场景重抽索引矩阵"
C12 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 405 | contains "本稿的描述量的带用 95%"
C13 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 54 | contains "No refits within bootstrap draws"
C14 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 462 | contains "带的端点恰为 0 算含 0"
C15 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 411 | contains "假定场景彼此独立"
C16 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 61 | contains "two label-free indicators"
C17 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 409 | contains "单位数 ≤ 4"
C18 | sha | T5\cl903_gate_cl900_delivery\GATE_CL903_CL900_DELIVERY.md | eda455c2262f3cf04fdacba5b9ee89f3e8ee7f21f8bbe25a286fa61c54807635
N01 | nocode | 本件的状态、底稿、依据的裁定与封存件；不是对代码行为的断言
N02 | nocode | 登记的量的定义、报告项、读法、核对与披露；所引的规格行、登记行与代码行各有 C 声明
N03 | nocode | 开发集依据的披露，数字取自已验收交付的把关记录
```
