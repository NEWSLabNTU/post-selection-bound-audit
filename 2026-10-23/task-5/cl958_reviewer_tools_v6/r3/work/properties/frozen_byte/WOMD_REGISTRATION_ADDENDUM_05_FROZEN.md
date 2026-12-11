# WOMD 训练与评估登记稿 v1.0 补充说明 05（冻结版）

**冻结于 2026-12-04 22:09（UTC+08:00）**，依据负责人 22:08 的裁定（`cl909_keyan2_womd_addendum05_freeze\RULINGS_2026-12-04_2208_womd_addendum05_freeze.md`）。正文与候选稿 r3（`cl908_keyan2_womd_addendum05_candidate_r3\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE_r3.md`，SHA-256 `3087d01e943f7f8071d51feddbc487565277abd29fe58ec5c06114e7d16a8c98`）相同，只有三处改动：本标题；本段；下面“候选稿原文的抬头”一行（原为一级标题，去掉了行首的井号）。自该行之后，以下全文与 r3 第 2 行以后逐字节相同。正文里“冻结候选稿”“未冻结”“冻结要等负责人的冻结裁定”等字样是写 r3 时的状态，以本段为准：本补充说明已冻结，随 CL909 的推送打时间戳。跨家族终审记录与统筹的逐条处置随同一次推送。[N01]

候选稿原文的抬头：WOMD 训练与评估登记稿 v1.0 补充说明 05（冻结候选稿 r3；未冻结） [N01]

级别 3 - 本件冻结之后是一份不可撤回的事先登记；写错的代价是 WOMD 读取之后一组描述量的定义或读法有误且不能再改。本件自身不冻结任何文本：冻结要等负责人的冻结裁定。
Action: none
写于 2026-12-04 22:07（UTC+08:00），统筹会话「科研（2）」。本件替换候选稿 CL905 [C01] 与 r2 [C20]，按跨家族终审 [C02] 的意见修订，逐条处置见把关记录 CL907 [C21]。r3 相对 r2 改两处：第 2 节第 1 项的两个增量改按读取器自己算 W1、W2 的式子取；第 4 节第 1 项写明容差。底稿是审查会话「模态翻转做强」的草稿 CL904 r2 [C03]。在 skills 发布 `T5\cl635_skills_release_active` 下写成。[N01]

## 0 范围与不动的东西

本补充说明给补充说明 04 [C04] 增加一组描述性次要量。它不改冻结版登记与补充说明 01 至 04 的任何文字，不改任何臂、终点、状态判据与带的水平，不改读取器及其放行所绑定的文件，不增加真值访问。本稿的量全部在三颗种子的读取与联合步骤完成之后，由留在 241 上的已登记产物与原预测账本算出。本稿须在读取器放行之前冻结、打时间戳并推送；时间戳单独记，读取器原有的放行绑定不动。[N02]

依据的负责人裁定（12-04，由「模态翻转做强」转述 [C03]，冻结裁定时一并确认）：19:13 分组以位移大小为主、四格作描述；20:34 开发集不为这条线读真值，统计量取超出位移份额的部分；21:02 位移取所选动作到原生输出的距离，并列报两个增量。[N01]

## 1 服务的句子

选择的净收益贡献在它移动得远的场景里，是否高于按位移份额分配的参照；相对最好的同信息修正的那部分是否也如此。[N02]

## 2 定义

对每颗通过可用性闸的种子、每个最终场景：[N02]

1. 两个逐场景增量，取自该种子的 `ARM_GAINS.csv`。x′ 等于 `S_F0_total_mm` 减 `C_eval_minus_S0_mm`，即 S(F0) 相对 C-eval 的增量；x 等于 `S_F0_total_mm` 减 `N6_F0_total_mm`，即 S(F0) 相对 N6 的差。这就是读取器联合步骤算 W1 与 W2 所用的逐场景式子 [C06][C07]，与同文件的增量列 [C05] 只差浮点舍入。[N02]
2. 出手集合 A：`S_F0_action_row` 不小于零的场景 [C08]。出手由行号决定，兑现增量为零的场景也算出手。[N02]
3. 位移 D′：该行号在该种子原账本里所指动作的 Top-1 输出（第一个最高概率模态），与 S0 的 Top-1 输出之间的 ADE；取 30 个评分帧的欧氏距离的平均，乘 1000，单位 mm。最终场景的这 30 帧全部有效 [C09]。D′ 由行号与预测账本算出，不用真值坐标。[N02]
4. 约束：每个出手场景 x′ 的绝对值不超过 D′（容差 1e-6 mm）。依据是内核里选择的收益按“所选输出相对 S0 输出的位移加在同一残差上”兑现 [C10]，逐帧反三角不等式再取平均。对 x 这条约束不成立，不检查。[N02]
5. 组 G：A 内 D′ 严格高于线性 80% 分点（`numpy.quantile` 线性插值，在该种子的 A 上取）的场景；等于分点者全部排除，G 可为空。[N02]
6. 份额：σ 等于 G 内 D′ 之和除以 A 内 D′ 之和；π 等于 G 的场景数除以 A 的场景数。场景等权。[N02]
7. 逐场景的量：z′ 等于 x′ 乘（是否在 G 内，减 σ 乘是否在 A 内）；z 把 x′ 换成 x。a′ 等于 x′ 乘是否在 A 内；a 把 x′ 换成 x。G、A、分点、σ 各颗种子各自取值。[N02]
8. 合种子与带：场景内对通过的种子取平均，再重抽场景 [C11]；用补充说明 04 的 20,000 行场景重抽索引矩阵与百分位区间 [C12]；水平为固定的 95%，标为描述性的 [C13]。σ 与分点在重抽里是常数，与读取器“重抽里不重新拟合” [C14] 的口径一致。超比例量 V′ 与 V 是 z′ 与 z 在全体最终场景上的池化均值；出手部分的贡献 C′_A 与 C_A 是 a′ 与 a 的池化均值。每颗种子的同名量与带一并给出，只作描述。[N02]
9. 边界情形。零颗通过时不报估计；一颗通过只给该颗描述，不给池化、联合锚点或读法；两颗以上才池化，使用原通过集合，标明通过颗数。A 为空时出手贡献为零，分点、份额与 V 类量无定义；A 的位移和为零时 σ 与 V 类量无定义；不得剔除这种种子后重算池。G 为空且 σ 有定义时其贡献及 V、V′ 为零，报告分组无区分力，不给方向读法。每毫米收益的分母为零时记 NA。小格子规则始终优先。[N02]

每个场景的选择由折外策略给出 [C14]；在所选行号已固定后，A、D′、分点、G 与 σ 可由行号和无标签账本算出。分点与 σ 汇总全体场景，这里不主张它们与某一场景的真值统计独立。[N02]

一个恒等关系（每颗种子、两个位移和都为正时）：V′ 大于零，等价于 G 内每毫米位移的 x′ 收益高于 A 整体的每毫米收益；V 与 x 同理。[N02]

## 3 报什么，怎么读

逐颗列出分点、π、σ、A 与 G 的不同场景数和违反数。池化列出通过颗数、A 与 G 各自并集的不同场景数、违反的种子－场景对数；分点、π、σ 保留逐颗值。对 x′ 和 x，组贡献均为该组带指示量的全体最终场景均值（含组外零），各报点值，A 的贡献及 V 类量另给带。每毫米收益为组内有符号增量之和除以同组位移和，池化时先分别合计分子分母再相除。[N02]

所有内外报告均按格实际支持的不同场景计数，跨种子同一场景只计一次；支持数不超过 4 的格只留标识、抑制标记和个数 [C15]，优先于其他打印要求。逐场景的派生收益、分组与假组成员、逐抽样结果只在内存中计算，不落盘。[N02]

带的端点恰为 0 算含 0 [C16]。带缺失或非有限时依赖带的读法记 NA，点值照报。带以这几颗 checkpoint 为条件，假定场景彼此独立 [C17]。[N02]

对 x′：C′_A 的带下端不大于零时不设读法，只打印表，写“出手场景的选择净贡献尚未确立为正”。否则按 V′ 的带：[N02]

- 下端大于零：“按所登记的种子合并方式，大位移组的选择净收益贡献高于按其位移份额分配的参照。”
- 含零：“数据不能区分高于或低于该比例参照。”报 V′ 与带半宽。
- 上端小于零：“大位移组的选择净收益贡献低于该比例参照。”

对 x：C_A 的带下端不大于零时不设读法，只打印表，写“出手场景的超出修正净贡献尚未确立为正”。否则按 V 的带：[N02]

- 下端大于零：“在选择出手的场景内，大位移组相对 N6 的净收益贡献高于按选择位移份额分配的参照。”
- 含零：“相对 N6 的净收益贡献与该比例参照的差异方向未定。”
- 上端小于零：“大位移组相对 N6 的净收益贡献低于该比例参照。”

比例参照是一个比较参照，不是几何定律：约束给的是上界，不给分配比例。任何一句都不写“几何必然”或“位移所能解释”。这些读法不设状态，不参与 W1 至 W4 的判定，不说模态跳变是原因；池化的方向不必在每颗种子里都出现。[N02]

## 4 读取后的核对

计算由一个读取后的脚本在 241 上完成。脚本在读取器放行之前定稿并记下摘要，先在演练产物上跑通下面四项。[N02]

1. 锚点：x′ 与 x 在全部最终场景上的池化均值与 95% 带，重现联合步骤已算出的 W1 与 W2 的点值与带 [C06][C07]，容差 1e-9 mm，与读取器自己的 W 恒等校验相同 [C22]。全体场景的 W 锚点可发现部分配对、符号或重抽矩阵错误；在各颗共用同一重抽行时，线性的种子平均与场景均值可交换，这一项分不出两者的次序。[N02]
2. 约束的违反数为零。错配使位移短于实际收益绝对值时本项会失败；零违反不能单独证明行号正确。不为零时本稿的量不报。[N02]
3. 分组方向：每颗种子 G 非空时，G 内 D′ 的最小值严格大于分点，A 内其余场景的 D′ 都不大于分点，且 σ 不小于 π。把大位移组错取成同样大小的小位移组时，前两项与下面的安慰剂都照常通过，这一项不过。[N02]
4. 安慰剂：按最终名单次序排列 A；每次在颗内无放回等概率抽取与 G 同样大小的假组（`Generator(PCG64(SeedSequence([20261204, 905, 种子号])))`），共 200 次，各次之间允许重复，同一假组在全部场景重抽中固定；每次重算该假组的位移份额，用本颗全体最终场景计算 V′ 和带。报可报告且带有限的次数与其中不含零的比例；无可用次数记 NA。该比例只作描述，不设通过阈值。[N02]

## 5 描述性附表

按已签读取器修订里的两个无标签指标 [C18] 分成的四格：所选动作自己的最高概率模态编号是否不同于 S0 的；所选动作的 Top-1 输出最近的 S0 原生模态是否不同于 S0 的最高概率模态。四格限定于 A，逐颗报告；个数份额与位移份额各以本颗 A 的相应总数与总位移为分母；另报对 x′ 与 x 的贡献、每毫米位移的收益，只给点值。小格子规则同第 3 节。[N02]

## 6 不登记的量

过半量；按收益幅度造的参照；按场景数份额的富集量；S(F0) 输出与 N6 输出之间的位移（读取后不能重建，负责人已裁定不为它改读取器）；S_proj。[N02]

## 7 披露

1. 五分之一这个分组、位移 D′ 与超比例量这个统计量，是看过 nuPlan 开发集的探索性结果之后选的：未修正基线、S-PI-med、三系统平均，位移最高的五分之一占位移份额 60.7%，超出部分 0.946 mm，名义 98.75% 日级带 0.111 至 1.781；S-PI-mean 的带含零；第三个系统的点值为零 [C19]。WOMD 的评估真值在本稿冻结时没有被读过。[N03]
2. 对 x，N6 的收益被减去，x 可以在 D′ 为零的出手场景里不为零；S(F0) 出手而 N6 修正量大的场景，本稿不另作区分。[N02]
3. WOMD 上的分辨力在读取前算不出来，因为选择要等真值进内存才有。[N02]
4. 起草方与统筹各有一份封存的概率：起草方的在其设计页；统筹的另存一份，摘要记在假设与推理台账 12-04 的条目里，读取结果回来之后公开。本稿不设计分的预测。[N01]

```claims
C01 | sha | T5\cl905_keyan2_womd_addendum05_candidate\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE.md | db147a939268c186a48763c152dad0400c4b750220a129f0d8806146a71f34d5
C02 | sha | T5\cl906_autobot_independent_review\REVIEW_ADDENDUM_05.md | 8f9f8e34ab4925206d3dd2b2978a306b5ac7630698fb3c938453be4d50482f2f
C03 | sha | T5\cl904_registration_supplement_displacement_r2\DRAFT_CL904_REGISTRATION_SUPPLEMENT_DISPLACEMENT_r2.md | 18e0d1e854a231502a38c01f2d3815e8bd36c32f46c60578b012692c9205f8a9
C04 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 183 | contains "'%s_increment_mm' % nm"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\readings.py | 178 | contains "'W1': ('S_F0_total_mm', 'C_eval_minus_S0_mm')"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\readings.py | 177 | contains "'W2': ('S_F0_total_mm', 'N6_F0_total_mm')"
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 57 | contains "S_F0_action_row"
C09 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 50 | contains "check all ego frames 21–50 inclusive"
C10 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\cl298\cl259_core.py | 216 | contains "C.gains(Y, s0, np.stack([Y[s0] - res5[a]"
C11 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 63 | contains "then average passing seeds within scene and only then resample scenes"
C12 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 400 | contains "20,000 行的场景重抽索引矩阵"
C13 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 405 | contains "本稿的描述量的带用 95%"
C14 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 54 | contains "No refits within bootstrap draws"
C15 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 409 | contains "单位数 ≤ 4"
C16 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 462 | contains "带的端点恰为 0 算含 0"
C17 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 411 | contains "假定场景彼此独立"
C18 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 61 | contains "two label-free indicators"
C19 | sha | T5\cl903_gate_cl900_delivery\GATE_CL903_CL900_DELIVERY.md | eda455c2262f3cf04fdacba5b9ee89f3e8ee7f21f8bbe25a286fa61c54807635
C20 | sha | T5\cl907_keyan2_womd_addendum05_candidate_r2\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE_r2.md | 4ce733253ff252b814d49a8cf2e52c944727bae2be3718a99f05f1ee5996b8b9
C21 | sha | T5\cl907_keyan2_womd_addendum05_candidate_r2\GATE_CL907_REVIEW_ADDENDUM_05.md | 2d36bae2680335311a6c3bab3dbb7e424d7be989d0478631d8472c5575b8252e
C22 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\readings.py | 203 | contains "<= 1e-9"
N01 | nocode | 本件的状态、底稿、依据的裁定与封存件；不是对代码行为的断言
N02 | nocode | 登记的量的定义、报告项、读法、核对与披露；所引的规格行、登记行与代码行各有 C 声明
N03 | nocode | 开发集依据的披露，数字取自已验收交付的把关记录
```