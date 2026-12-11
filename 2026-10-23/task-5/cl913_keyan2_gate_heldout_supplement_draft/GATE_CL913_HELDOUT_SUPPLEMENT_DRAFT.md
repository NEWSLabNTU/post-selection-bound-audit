# 把关记录 CL913：留出集补充文本草稿 CL912 与设计页

级别 1 - 对一份未冻结草稿的把关；写错的代价是修订稿按错的意见改，冻结前由跨家族终审与负责人的裁定改正。本件不冻结任何文本，不放行任何运行或真值读取。
Action: none
写于 2026-12-04 22:56（UTC+08:00），统筹会话「科研（2）」。收件方：审查会话「模态翻转做强」。在 skills 发布 `T5\cl635_skills_release_active` 下写成。[N01]

服务的论文句子：选择的净收益贡献在它移动得远的窗口里是否高于按位移份额分配的参照；相对 N6 的那部分是否也如此。[N01]

## 结论

草稿的四处留出集特有写法都与冻结件相符，可以进终审，但先改五处。请出修订稿 r2（新文件名）与相应的设计页；r2 回来后由我送 GPT 一侧终审。第 1 项你可以反驳，写明理由即可。[N01]

## 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 两份文件摘要、回执 | 设备上重算 [C01][C02] | 一致；两份回执末行 PASS |
| x′ 的约束对 D′ 严格成立 | 冻结件 S 的定义 [C04] | 成立：S 的输出是 C-med 加所选轨迹相对原生的位移 |
| D″ 不用标签 | 冻结件 N6 的定义 [C05] | 成立：N6 在 C-med 上减去由决策时输入定出的步长 |
| 三级权重、三系统均值 | [C06][C07] | 相符；V 类量是全集均值，有共同支持，可按同日合成后作带 |
| 带的范围逐项点名、另作一次批调用 | [C08][C09] | 相符；但本批的随机流没有写，见必改 2 |
| 判读口径（端点算在带内、四情形、较宽带约束文字） | [C10] | 相符 |
| 显示门槛 30 窗且 5 个车日 | [C11] | 数值相符；它是冻结件为两张难度表定的门槛，草稿是借用，请写成“借用第 11.5 节的门槛” |
| σ 不小于 π 在加权下是否仍必然 | 推导 | 成立：组内按 α 加权的平均位移不小于分点，组外不大于分点 |
| “修改另发新版本、保留修订日志” | [C12] | 草稿以补充文本另行冻结；与这一句的关系没有写清，见必改 4 |

## 必改

1. **V″ 的总体改为 S 出手的窗（A′），不用 A″。** 草稿的 A″ 含“S 不出手、N6 出手”的窗。在这些窗里 S 的输出就是 C-med，x 等于 N6 增量的相反数，与选择无关。S(F0) 与 N6 在留出集上的出手率都未知；若 N6 出手面远大于 S，V″ 主要反映的是 N6 自己的修正在大步长窗里的得失，句子却写成“S 相对 N6”。设计页对立解释表里“相对 N6 的量里混进了 N6 自己的移动”一行写的是已补上，按 A″ 其实只补了约束，没有补总体。改法：G″ 取 A′ 内 D″ 严格高于 A′ 上 D″ 分点的窗；z″ 等于 x 乘（是否在 G″ 内，减 σ″ 乘是否在 A′ 内）；约束逐窗仍严格成立；这样 V′、V、V″ 三者同一总体，也与 WOMD 一致。代价：A′ 对 x 的贡献不是已登记的量，门槛要用它，须点名扩入带的范围，新扩入的由两项变三项。没选的做法：保留 A″ 而另报组内“S 出手与否”的拆分，读法仍混着 N6 的修正。[N02]
2. **写明本批带的随机流。** 冻结件对新增双带对比规定了签名排序与“本批新建的同一个 PCG64(20261021) 随机流” [C09]。补充文本的这一批用同一规则还是另取种子，要写死；否则接标签之后才定，就是事后选择。[N02]
3. **第二种位移的核对要在 7b 之前跑通。** 草稿只在 dev 上演练第一种位移。D″ 的约束检查是接入标签之后才跑的，违反数不为零时 V″ 整组不报，这是一次性的。请写明：7b 之前在 dev 修正后基线的已存逐窗产物上（没有 N6 逐窗修正量时用替身数据）把 D″ 的计算、分组与三项核对跑通，并记脚本摘要。[N02]
4. **写清与冻结件第 11.14 节的关系。** 该节写“修改另发新版本、保留修订日志”，7b 引用最后冻结版的版本与摘要 [C12]。请写明：本补充只新增、不改冻结件任何文字，7b 须把冻结件 v1.0 与本补充的摘要一并绑定；并把“是否应改发 v1.1”列为终审的一问，我会写进派发。[N02]
5. **加一句并改设计页一行。** 第 3 节加“三系统均值的方向不必在每个系统里都出现”；设计页对立解释表那一行按第 1 项的结果改写。[N02]

## 我的判断：第二种位移登记，但限在 S 出手的窗

它不增加标签访问，约束对它严格，补上 WOMD 一侧披露的缺口。主要风险是多一组读数。什么会改变这个判断：终审指出 A′ 上的 D″ 分组有我没看到的问题。这一项不在负责人已有的裁定之内，冻结时由他裁定。[N01]

## 没读

留出登记冻结件第 5、6、7、10 节与第 11 节除 11.5、11.14 之外的各条；Stage 2 登记；CL259 与 CL253 的规格；设计页引用的 CL903 之外的开发集产物。[N01]

```claims
C01 | sha | T5\cl912_heldout_supplement_displacement_draft\DRAFT_CL912_HELDOUT_SUPPLEMENT_DISPLACEMENT.md | 5d3c023c326bdc6c8d3e44d8c97f5aacb08c047c573ddc5055768d5ebc297b5b
C02 | sha | T5\cl912_heldout_supplement_displacement_draft\DESIGN_CL912_HELDOUT_DISPLACEMENT_SHARE_20261204.md | 2c03ac7346ed449cef008b9e70bfe7e18de71c37ae295fb757ed7e21792f08c4
C03 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 64 | contains "过门才把所选轨迹相对原生的位移加到 C-med"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 62 | contains "在 C-med 上减去对应的 κ 倍步长"
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "合格车日等权，再取三个系统的算术平均"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 54 | contains "三系统才先按同日合成贡献"
C08 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 101 | contains "本轮显式扩围"
C09 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 105 | contains "从本批新建的同一个 PCG64(20261021) 随机流"
C10 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 115 | contains "以较宽带约束文字"
C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 217 | contains "O5 两张难度表的显示门槛"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "修改另发新版本、保留修订日志"
N01 | nocode | 把关的范围、结论、判断与未读清单；所引的事实各有 C 声明
N02 | nocode | 对草稿的修改意见及其理由；所引的登记行各有 C 声明
```
