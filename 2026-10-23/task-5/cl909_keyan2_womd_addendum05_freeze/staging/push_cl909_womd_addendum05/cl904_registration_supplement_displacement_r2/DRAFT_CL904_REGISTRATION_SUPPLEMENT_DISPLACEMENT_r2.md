# 草稿 CL904（r2）：WOMD 登记补充文本——位移分组的描述性次要量

级别 1 - 一份未冻结的草稿；写错的代价是统筹按错的定义并入登记，冻结前由统筹的终审与跨家族复核改正。本件不冻结任何文本，不放行真值读取。
Action: none
写于 2026-12-04 21:05（UTC+08:00），审查会话「模态翻转做强」。收件方：统筹会话「科研（2）」。本件替换草稿 CL901 [C01]，CL901 作废。[N01]

## 0 与 CL901 的差别，以及这次读了什么

负责人 12-04 21:02 对统筹答复 [C02] 第 2 节建议的裁定：“同意”。据此改三处：位移改为所选动作到原生输出的距离；并列报两个增量；删去“打开真值之前算出并落盘”。另按统筹答复第 1.3、1.5 节写明跨种子的合法、帧范围与出手集合的绑定。范围收窄为 WOMD：保留集的登记我没有读，不把这里的写法搬过去。[N01]

CL901 的两处错是我没有读读取器规格、也没有把自己的定义与所引依据对照造成的。这次写之前读了：读取器规格 v0.3 的第 48 至 64、81 至 88、436 至 455 行 [C03]；已签修订 r5 的第 50 至 62、92 至 97 行 [C04]；内核里兑现选择收益与 N6 修正量的两段 [C05][C06]。没有读：WOMD 登记补充 04 的冻结文本，条款编号由统筹并入时套。[N01]

## 1 服务的句子与性质

句子：选择的收益是否比位移本身所占的份额更集中在选择移动得远的场景；超出最好的同信息修正的那部分是否也如此。描述性次要量：不设状态，不参与任何终点的判定，不改任何已登记的定义，不改读取器。全部由读取后留在 241 的量算出。[N02]

## 2 定义

对每颗通过可用性闸的种子、每个最终场景：[N02]

1. 两个逐场景增量，取自该种子的 `ARM_GAINS.csv` [C07]：x′ 等于 `S_F0_increment_mm`（选择相对 C-eval）；x 等于 `S_F0_increment_mm` 减 `N6_F0_increment_mm`（选择相对 N6）。[C07][N02] 增量列是相对 C-eval 的增量，这一点我由内核里 N6 的增量在 C-eval 之后的残差上兑现 [C06] 推得，没有逐行读 `arms.py` 的写出段，请统筹并入时核对。[N02]
2. 出手集合 A：`S_F0_action_row` 不小于零的场景 [C07]。[N02]
3. 位移 D′：该行号在该种子原账本里所指动作的 Top-1 输出，与 S0 的 Top-1 输出之间的 ADE，取规格登记的 30 个评分帧，单位 mm。最终场景的这 30 帧全部有效 [C08]，不需要掩码。D′ 由行号与预测账本算出，不用真值坐标。[N02]
4. 约束：每个出手场景 x′ 的绝对值不超过 D′。依据是选择的收益在内核里按“所选输出相对 S0 输出的位移加在同一残差上”兑现 [C05]。读取后逐场景检查并报违反数（容差 1e-6 mm）；违反数不为零说明行号、账本与收益没有配对上，本节的量不报。对 x 这条约束不严格成立，不检查。[N02]
5. 组 G：A 内 D′ 最大的五分之一，在该种子的 A 上取 D′ 的线性 80% 分点，等于分点的归较低组。[N02]
6. 份额：σ 等于 G 内 D′ 之和除以 A 内 D′ 之和；π 等于 G 的场景数除以 A 的场景数。场景等权，与登记的场景级聚合一致。[N02]
7. 逐场景的量：z′ 等于 x′ 乘（是否在 G 内，减 σ 乘是否在 A 内）；z 把 x′ 换成 x，其余相同。G、A、σ 各颗种子各自取值。[N02]
8. 合种子与带：照已登记的做法，场景内对通过的种子取平均，再重抽场景 [C09]；用共用的场景索引矩阵，95% 水平，与 W2 相同 [C10]。σ 在重抽里是常数，与登记的“重抽里不重新拟合” [C03] 一致。超比例量 V′ 与 V 分别是 z′ 与 z 的这个池化均值。出手部分的贡献 C′_A 与 C_A 同法（把括号换成“是否在 A 内”）。[N02]

说明一处事实：选择与 N6 的修正量都要在真值进内存、用别的折拟合之后才有 [C03]，所以 G 与 σ 不是“读取之前”的量。成立的是：它们不用本场景自己的真值。[N02]

## 3 报什么，怎么读

报（池化与每颗种子，后者只作描述）：A 的场景数、π、σ、G 与 A 各自的贡献、V′ 与 V 的点值和带、G 与 A 各自每毫米位移的收益、约束的违反数。[N02]

对 x′（约束严格成立）：C′_A 的带下端不大于零时只打印表。否则按 V′ 的带：[N02]

- 在零之上：“选择的收益在它移动得远的场景里更集中，超过位移份额所能解释的部分。”
- 含零：“选择的收益落在位移所在之处，与按位移成比例分不开”，给出 V′ 与半宽。
- 在零之下：“大位移的效率较低，收益不成比例地来自小幅调整。”

对 x（句子落在它上面，约束不严格）：C_A 的带下端不大于零时只打印表，写“出手场景里没有可供定位的超出修正的收益”。否则按 V 的带，三种写法同上，但把“超过位移份额所能解释的部分”一律写成“超过按选择位移成比例的参照”，不写“超过几何必然”。[N02]

## 4 核对与对照（读取后的脚本里做，先在演练产物上跑通）

1. 锚点：x′ 与 x 在全部最终场景上的池化均值与带，分别重现已登记的 W1 与 W2 的点值与带。W1 等于 W2 加 W4 是规格已有的校验 [C09]。应失败的情形：种子平均与重抽的次序颠倒。[N02]
2. 第 2 节第 4 项的违反数为零。应失败的情形：行号错一位。[N02]
3. 安慰剂：在 A 内等概率抽 200 个同样大小的假组，各自算 σ 与 V′，报带不含零的比例。它应与 5% 相容；明显偏高说明带或份额的算法有误。[N02]

## 5 描述性附表与不登记的量

附表（只给点值）：按已签修订第 1.5 节的两个无标签指标 [C04] 分成的四格，各格的场景数、π、σ、对 x′ 与 x 的贡献、每毫米位移的收益。[N02]

不登记：过半量；按收益幅度造的参照；按场景数份额的富集量（可由打印的分量算出）；选择输出与 N6 输出之间的位移（要改读取器，负责人已裁定不为它改）；S_proj。[N02]

## 6 开发集上的依据（探索性，未修正基线，同一种位移）

S-PI-med，三系统平均，名义 98.75% 日级带：位移最高的五分之一占位移质量 60.7%、承载收益 71.6%，超出部分 0.946 mm，带 0.111 至 1.781；S-PI-mean 为 0.986 mm，带 −0.332 至 2.303。约束在 14,021 个出手窗口上违反数为零 [C11]。修正后基线上没有对应读数，负责人裁定开发集不为此读真值 [C12]。[N03]

设计页随本件另附 [C13]。[N01]

```claims
C01 | sha | T5\cl901_registration_supplement_displacement_draft\DRAFT_CL901_REGISTRATION_SUPPLEMENT_DISPLACEMENT.md | 399b6c1042a4c09937fe4454379d856339aedfe339683ff13daad4432c4d47c8
C02 | sha | T5\cl902_keyan2_reply_displacement_draft\REPLY_CL902_DISPLACEMENT_DRAFT_FACTS.md | 01647040079fd3d1a12e90673eac4756b189a698ccf2921b63d43ed544f3a9b1
C03 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 54 | contains "choose without the recipient truth/residual"
C04 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 55 | contains "S(F0) original-ledger action association"
C05 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\cl298\cl259_core.py | 216 | contains "C.gains(Y, s0, np.stack([Y[s0] - res5[a]"
C06 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\cl298\cl298_core.py | 374 | contains "c6_out[te] = np.where"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 57 | contains "S_F0_action_row"
C08 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 50 | contains "check all ego frames 21–50 inclusive"
C09 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 63 | contains "then average passing seeds within scene and only then resample scenes"
C10 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 87 | contains "Only the pool receives official marginal 95% endpoint states"
C11 | sha | T5\cl903_gate_cl900_delivery\GATE_CL903_CL900_DELIVERY.md | eda455c2262f3cf04fdacba5b9ee89f3e8ee7f21f8bbe25a286fa61c54807635
C12 | sha | T5\cl899_dev_read_review_comparison\COMPARISON_CL899_DEV_READ_REVIEWS.md | d20e2618678b346460fd9814cac488c9246f3f8a7515fc93624cf403ad822619
C13 | sha | T5\cl904_registration_supplement_displacement_r2\DESIGN_CL904_DISPLACEMENT_SHARE_20261204.md | a3f0c4affae88573e55267ada652924c191d65201c633c395e777702d5a3c912
N01 | nocode | 草稿的状态、依据的裁定原话、与 CL901 的差别、已读与未读的文件；不是对代码行为的断言
N02 | nocode | 建议登记的量的定义、报告项、读法与核对；草稿，未冻结；所引的规格行与代码行各有 C 声明
N03 | nocode | 开发集依据，数字取自已验收交付的把关记录
```
