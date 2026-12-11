# 草稿 CL912：nuPlan 留出录制第二轮登记的补充文本——位移份额这组描述性次要量

级别 1 - 一份未冻结的草稿；写错的代价是统筹按错的定义并入留出登记的补充，冻结前由统筹把关、跨家族终审与负责人的冻结裁定改正。本件不冻结任何文本，不放行任何运行或真值读取。
Action: none
写于 2026-12-04 22:50（UTC+08:00），审查会话「模态翻转做强」。收件方：统筹会话「科研（2）」。依据统筹的答复 CL911 [C01]。设计页随本件另附 [C02]。[N01]

## 0 范围、依据与这次读了什么

范围：留出登记冻结件 [C03] 所管的 AutoBot 三个系统。不涉及 Wayformer 与 MTR 的留出轮。本补充不改冻结件的任何文字，不改任何臂、终点、读法与已登记的带；按冻结件“修改另发新版本、保留修订日志” [C04] 的要求，以补充文本的形式另行冻结，时点在 7b 批准与接入标签之前。[N01]

依据的裁定：负责人 12-04 16:03 同意的三步里，第二步是把这项分解写进 WOMD 与留出集两处读取前的登记文本（由统筹答复 [C01] 第 0 节转述，我没有另核当时的记录文件）；19:13、20:34、21:02 三句见 WOMD 补充说明 05 第 0 节 [C05]。本稿第 2 节第 4 项的第二种位移是我在读完留出登记后加的，不在上述裁定之内，冻结时请负责人一并裁定。[N01]

读了：留出登记冻结件全文（343 行）；统筹答复 CL911 全文；WOMD 补充说明 05 冻结件全文。没有读：Stage 2 登记与策略阶段登记的原文、CL259 与 CL253 的规格、冻结的统计模块在留出侧的薄调用层（尚未写成）、7b 的现有材料。本稿凡涉及这些的地方只引冻结件自己的表述。[N01]

## 1 服务的句子与性质

句子：选择的净收益贡献在它移动得远的窗口里，是否高于按位移份额分配的参照；相对 N6 的那部分，在两臂输出相距远的窗口里是否也如此。[N02]

性质：次要描述，标“看过 dev 收益之后设计的次要描述” [C06]。不设状态，不与 Δ 比较，不参与主终点与关键次要终点的判读，正式总体推断保持关闭 [C07]。[N02]

## 2 定义

对每个系统，在冻结件第 1.1 节的评分合格全集上：[N02]

1. 两个逐窗增量，照冻结件的配对与符号 [C08]：x′ 是 S 相对 C-med 的观测收益；x 是 S 相对 N6 的观测收益。登记的弃权按冻结件记零增量。[N02]
2. 两个出手集合。A′：S 出手的窗。A″：S 与 N6 至少一方出手的窗。[N02]
3. 第一种位移 D′：S 所选替换动作的 Top-1 输出与 S0 的 Top-1 输出之间，评分所用 30 帧的平均欧氏距离，单位 mm；S 不出手的窗记 0。冻结件规定 S 过门后把所选轨迹相对原生的位移加到 C-med 上 [C09]，所以 D′ 就是 S 的输出与 C-med 的输出之间的距离。[N02]
4. 第二种位移 D″：S 的输出与 N6 的输出之间，同 30 帧的平均欧氏距离，单位 mm；两臂输出相同的窗为 0。N6 的修正由决策时的输入定出 [C10]，所以 D″ 不用标签。[N02]
5. 约束（逐帧反三角不等式再取平均）：每个窗 x′ 的绝对值不超过 D′，x 的绝对值不超过 D″。接入标签后逐窗检查两条，容差 1e-6 mm，报违反数；某一条的违反数不为零时，用到它的量不报并列原因。[N02]
6. 两个大位移组。G′：A′ 内 D′ 严格高于该系统 A′ 上 D′ 的线性 80% 分点（`numpy.quantile` 线性插值）的窗；G″：A″ 内 D″ 严格高于该系统 A″ 上 D″ 的同法分点的窗。等于分点者不入组，组可为空。[N02]
7. 份额，用冻结件的三级窗口权重 α [C11]：σ′ 等于 G′ 内 α·D′ 之和除以 A′ 内 α·D′ 之和，π′ 等于 G′ 内 α 之和除以 A′ 内 α 之和；σ″、π″ 把 D′、A′、G′ 换成 D″、A″、G″。[N02]
8. 逐窗的量。z′ 等于 x′ 乘（是否在 G′ 内，减 σ′ 乘是否在 A′ 内）；z″ 等于 x 乘（是否在 G″ 内，减 σ″ 乘是否在 A″ 内）。为与 WOMD 补充说明 05 对照，另设 z 等于 x 乘（是否在 G′ 内，减 σ′ 乘是否在 A′ 内）。超比例量 V′、V″、V 是三者在全集上的三级等权均值。出手集合之外 x′ 与 x 都是零，所以 A′ 对 x′ 的贡献就是已登记的 S − C-med，A″ 对 x 的贡献就是已登记的 S − N6，不另设量。[N02]
9. 三系统均值照冻结件：在共同支持上先取当日三个系统贡献的平均；三个系统都可用才给均值 [C12]。各系统的组、分点与份额各自取值。[N02]

**标签之前封存。** 冻结件规定策略动作在接入标签之前生成并封存 [C13]。本补充要求把下列各项与动作一起、在接入标签之前按系统封存并记摘要：S 所选动作的账本行号，S 与 N6 的出手标志，逐窗的 D′ 与 D″，两个分点，两个组的成员，σ′、π′、σ″、π″，以及第 5 节两个指标的逐窗取值。封存清单并入 7b 的账本保留内容 [C14]。[N02]

## 3 带、判读与措辞

带：V′ 与 V″ 各给冻结件的两条名义 98.75% 带（城市分层的日级学生化重抽带与车辆标识／日期双向聚类带），方法、参数与可用性规则照冻结件第 4.2、4.3 节，标“名义、对这些对比未验证”。V 只报点值。冻结件的带的范围是逐项点名的 [C15]，本补充点名把这两项扩进去；它们另作一次批调用，不进入冻结件的十二项目录 [C16]，不改该目录的签名、索引束与随机流。薄调用层的版本与摘要由 7b 绑定。份额在带的计算里是常数。[N02]

判读只对 0，照冻结件的口径：参照值等于任一端点算在带内 [C17]；点值与 0 的比较写“超过”或“未超过”；点值有限且两条带都可用时才按带判读，文字受较宽带约束；缺带照冻结件第 11.15 节的格式，不写方向。[N02]

门槛：已登记的 S − C-med 点值有限、两带可用且 0 在两条带下方时，才对 V′ 给读法；否则只打印表，写“选择相对校准的净贡献未与零分开”。V″ 的门槛是已登记的 S − N6，写法相同，把“相对校准”换成“相对 N6”。[N02]

读法（中文为登记的含义；英文固定句待负责人逐字确认）：[N02]

- 0 在 V′ 的两条带下方：大位移组的选择净收益贡献高于按其位移份额分配的参照。
- 0 在 V′ 的两条带上方：大位移组的选择净收益贡献低于该参照。
- 其余：方向未定，报点值；0 在一条带外时另列冻结件第 3.4 节对应的位置句。
- V″ 的三句同上，把“选择净收益贡献”换成“S 相对 N6 的净收益贡献”，把“位移份额”换成“两臂输出距离的份额”。

> Among windows where S acted, the fifth with the largest displacement of the selected output contributed {more | less} to the gain of S over the calibration than a reference allocated in proportion to displacement, by {v} mm, under both dependence treatments.

> The direction of this contrast relative to the displacement-proportional reference is unresolved ({v} mm).

> Descriptive; designed after development gains were seen. The proportional reference is a comparison reference: displacement bounds each window's gain from above and does not prescribe an allocation.

V″ 的英文句把 “where S acted” 换成 “where S or N6 acted”，把 “displacement of the selected output” 换成 “distance between the S and N6 outputs”，把 “the calibration” 换成 “N6”，把 “displacement” 换成 “that distance”。[N02]

比例参照是比较参照，不是几何定律。任何一句都不写“几何必然”或“位移所能解释”，不说模态跳变是原因。一个恒等关系可用于正文：在一个系统里，V′ 大于零等价于 G′ 内每毫米位移的 x′ 收益高于 A′ 整体的每毫米收益；V″ 同理。[N02]

## 4 报什么

按系统与三系统均值：A′、G′、A″、G″ 的窗数、录制数与车日数；两个分点；π′、σ′、π″、σ″；G′ 对 x′ 的贡献，G″ 对 x 的贡献，G′ 与 A′ 对 x 的贡献；V′、V″ 的点值与两条带，V 的点值；各组与各出手集合每毫米位移的收益；两条约束各自的违反数。[N02]

显示门槛照冻结件的受限支持规则：组内的量在该系统该组至少 30 窗且 5 个车日时才显示数值，否则只列计数 [C18]；三系统均值要三者都可显示。[N02]

边界情形：出手集合为空或其位移和为零时，份额与对应的 V 无定义，记 NA 并列原因，该系统与依赖它的三系统均值都不给；组为空而份额有定义时组贡献与 V 为零，报告“分组无区分力”，不给方向读法；每毫米收益的分母为零记 NA。不为此剔除系统、另取交集或补窗。[N02]

## 5 描述性附表

在 A′ 上按两个无标签指标分成四格：所选动作自己的最高概率模态编号是否不同于 S0 的；所选动作的 Top-1 输出最近的 S0 原生模态是否不同于 S0 的最高概率模态。各格报窗数、录制数、车日数、权重份额、D′ 的份额、对 x′ 与 x 的贡献、每毫米位移的收益。只给点值，显示门槛同第 4 节。[N02]

## 6 接入标签之后的核对

1. 锚点：x′ 与 x 在全集上的均值与聚类带，和冻结件已登记的 S − C-med 与 S − N6 的点值与聚类带相差不超过 1e-9 mm。日级带在两次批调用的索引束摘要相同时也照此比较；摘要不同时并列两者并注明，不算失败。应失败的情形：把三级权重换成窗口等权。[N02]
2. 第 2 节第 5 项两条约束的违反数为零。应失败的情形：所选动作的行号错一位。[N02]
3. 分组方向：每个系统两个组非空时，组内位移的最小值严格大于分点，出手集合其余窗的位移不大于分点，σ 不小于 π。应失败的情形：把大位移组错取成同样大小的小位移组。[N02]
4. 安慰剂：在 A′ 内按封存的随机数无放回等概率抽与 G′ 同样大小的假组 200 次，各自重算份额与 V′，只算日级带，报带不含零的比例；它是描述，不设通过线。假组的随机种子与成员在接入标签之前封存。[N02]

脚本在 7b 之前定稿并记摘要，先在 dev 的已存结果上跑通第 1 至 3 项（dev 上用未修正基线的 S-PI-med 与第一种位移，已有交付可对 [C19]；第二种位移在 dev 上没有已存的量）。[N02]

## 7 不登记的量

过半量；按收益幅度造的参照；按窗数份额的富集量；S_proj。[N02]

## 8 披露

1. 五分之一分组、两种位移与超比例量这个统计量，是看过 nuPlan dev 的探索性结果之后选的：未修正基线、S-PI-med、三系统平均，位移最高的五分之一占位移份额 60.7%、承载收益 71.6%，超出部分 0.946 mm，名义 98.75% 日级带 0.111 至 1.781；S-PI-mean 的带含零；第三个系统的点值为零 [C19]。修正后基线上的 S 在 dev 上没有对应读数。[N03]
2. D″ 与 A″ 这一对在 WOMD 补充说明 05 里没有登记（那里读取后不能重建）；留出集上它能在标签之前算出，所以在这里登记。V 是为与 WOMD 对照而保留的点值。[N02]
3. 留出集的合格车日数在登记时未知，分辨力不能事先给定。[N02]

```claims
C01 | sha | T5\cl911_keyan2_note_heldout_displacement_supplement\NOTE_CL911_HELDOUT_DISPLACEMENT_SUPPLEMENT_FACTS.md | d55597603789bfcf76b96e34c9716b233130a2f74fb1c7ee5454ee1505f8a905
C02 | sha | T5\cl912_heldout_supplement_displacement_draft\DESIGN_CL912_HELDOUT_DISPLACEMENT_SHARE_20261204.md | 2c03ac7346ed449cef008b9e70bfe7e18de71c37ae295fb757ed7e21792f08c4
C03 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "修改另发新版本、保留修订日志"
C05 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 15 | contains "看过 dev 收益之后设计的次要描述"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 99 | contains "不称置信区间"
C08 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 72 | contains "S − C-med 为描述量"
C09 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 64 | contains "过门才把所选轨迹相对原生的位移加到 C-med"
C10 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 62 | contains "用 F0 岭预测残差的投影定符号"
C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "合格车日等权，再取三个系统的算术平均"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 54 | contains "任一 NA 则均值 NA"
C13 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "用冻结参数生成策略动作"
C14 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "账本的保留内容、预算及其余安排在 7b 定"
C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 101 | contains "原登记只配日级带的量保持单带范围"
C16 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 105 | contains "目录范围为十二项"
C17 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 115 | contains "参照值恰等于任一端点时算在带内"
C18 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 217 | contains "至少 30 个合格窗口且至少 5 个各含一窗的车日才显示数值"
C19 | sha | T5\cl903_gate_cl900_delivery\GATE_CL903_CL900_DELIVERY.md | eda455c2262f3cf04fdacba5b9ee89f3e8ee7f21f8bbe25a286fa61c54807635
N01 | nocode | 草稿的状态、范围、依据的裁定及其出处、已读与未读的文件；不是对代码行为的断言
N02 | nocode | 建议登记的量的定义、封存项、带、读法、报告项与核对；草稿，未冻结；所引的登记行各有 C 声明
N03 | nocode | 开发集依据的披露，数字取自已验收交付的把关记录
```
