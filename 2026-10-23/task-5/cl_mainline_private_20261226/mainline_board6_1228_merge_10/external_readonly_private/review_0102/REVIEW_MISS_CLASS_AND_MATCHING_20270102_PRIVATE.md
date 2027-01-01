# 未命中时，S 比哪一种随机替换差？

Tier 1 - 读后分析。若把条件参照写成决策错误，会夸大论文结论。此稿只供负责人讨论，不改变任何已签读法。
Action: none

本稿沿用 [总表 r7_12 §4.2.4–6](../MAINLINE_BOARD_6_20270102_r7_12.md#L663) 和各格汇总。三格原始分解、事后同类参照的限制、位移假说及留组问题均已有记录。本次只重排汇总并推导两种改分法的界，给出手例及补充 07 的审阅意见。没有另取逐窗评分、预测或目标。没有改表或下发。〔[C604][C600][C601][C602][N01]〕

## 1　先固定比较对象

冻结 S 的原出手窗。每个窗用合法单换组成 m 行 n 列，行是换出槽位，列是换入对象，K=mn。G 是逐动作收益，g 是 S 所选一项，A 是全表均值，h 是按原并列规则指定的最佳替换，即使全表为负也指定一对。M 是与 S 具有相同命中状态的所有格子的均值，包含 S 自己。分组由是否与 h 同行、同列决定。尖括号表示按原分母和原种子权重加总，未出手记零，指标筛选后也不重新归一。〔[C573] 48–78、159–214 [C604] 691–733〕

**旧量。** g−A=(M−A)+(g−M)。两项分别量在什么类别上分配了权重、有了这一类别后挑得如何。构成项同时用到选择频率和各窗内各类相对 A 的价差。频率多并不保证贡献大。固定每个表时，均匀挑选的类内项在每个类的期望都为零；构成项在全部类别合起来后期望为零，逐类通常不为零。〔[C508][C509][C551][C573][N02]〕

|原生菜单，mm|原四类的类内合计，旧点值和原带|只分整对中与不中，未中贡献的界|只看换出没中，不限换入，贡献的上界|
|---|---|---|---|
|AutoBot WOMD|−10.851 [−12.331, −9.397]|> +1.52|< −4.63|
|NDPNet WOMD|−1.138 [−1.824, −0.465]|> +0.09|< −0.22|
|Wayformer nuPlan 留出|−1.596 [−2.328, −0.865]，聚类带 [−2.419, −0.774]|方向未定|< −0.79|

前两格用各自可换窗权重，区间为场景带。留出用原全窗车日权重，列出车日和双向聚类带。后两列是本次拿已印点值算出的界，向外留了取整余量，无配对带，无总体保证。留出校准菜单按同法得末列小于 −0.78，属于同一格的另一口径。具体代数与输入见[复算结果](hit_class_aggregate_bounds_0102.txt)与[取数行号](hit_class_aggregate_bounds_0102.py)。〔[C483][C485][C508][C509][C550][C551][C552][C553][C605][C606] 2–5〕

SUPERSEDED-OK AUTOBOT_WOMD_OUT_IN_SPLIT.md 第 285 行给同窗均匀 A，补表 SUPPLEMENT 第 484 行另给同一范围内的最佳行上界。沿用 r7_12 的两件并引，类内结果只取订正表 r2。〔[C483][C552][C508][C604]〕

### 同一批漏掉整对的窗，换分法就可能反号

令 I 表示没有选中 h。把三种未中合成一类，均匀参照为 B=(KA−G_h)/(K−1)。因 G_h≥A，B≤A。四类里精确命中的类内项为零，所以前两列实际针对同一批非命中选择。合并后得到下界。〔[C573][C605][N02]〕
     
    ⟨I(g−B)⟩ ≥ ⟨g−A⟩ − ⟨(1−I)(g−A)⟩。

用 H=max(0,G_h)，K≥m，又可在右侧加上 ⟨H−A−(1−I)(g−A)⟩/(m−1) 得到上界。Wayformer 原生上下界跨零。两格 WOMD 下界已为正，可见“所有没有选中最佳整对的动作，平均比同样没中者差”不成立。〔[C455] 80 [C467] 9 [C407] 305 [C573] 105–107、159–198 [C605][C606][N02]〕

### 漏掉最佳配对的换出槽位，去掉换入条件后仍有损失

令 J 表示 S 没有选中 h 所在行。R_h 为该行均值，U 为各行均值最大值与零取大。其余行均匀均值 B_o=A−(R_h−A)/(m−1)。由于 U≥R_h 且 U≥A，逐窗 J(R_h−A)≤U−A。加总得到下式。〔[C573][C605][N02]〕

    ⟨J(g−B_o)⟩ ≤ ⟨J(g−A)⟩ + ⟨U−A⟩/(m−1)。

第一项是“只中候选”和“都不同”两行的 g−A 之和。第二项用原来所有 S 出手窗的最好行上界，刻意放宽。这里没有假定赢家所在行的平均最好。三格右端仍负。这个结论去掉了换入是否命中的限制，但保留了换出漏中这一事后条件，未指认损失由哪一端造成。〔[C455][C467][C407][C552] 484、511、515 [C553] 59、85、93 [C550] 184、247–248 [C605][C606][N02]〕

## 2　从事后参照到决策质量，缺的是什么

给定表及原门，记 p_i 为选中动作 i 的概率。在任意只由表决定的非空类 c 内，类内贡献的期望等于

    ∑_{i∈c} p_i (G_i−M_c) = (1/|c|) ∑_{i<j∈c} (p_i−p_j)(G_i−G_j)。

所以类内选择概率按实现收益单调时，期望非负。真实收益加条件可交换噪声、按最大值挑选就是一个充分模型。可把高低两项的噪声交换来证明。若另有出手筛选，应固定门或保证交换后不破坏这个次序。样本出现负值与这一期望方向相反，不能逻辑排除所有带噪声的选择器。〔[N02]〕

**等方差不够。** 取两行三列收益，首行为 (1/5,−5,−5)，次行为 (−5,1/10,0)。前五个动作独立加噪，噪声以 4/5 概率为 −1/2、1/5 概率为 2。末项独立用相反分布。六项均值零、方差一。“都不同”的两个动作中，较好和较差者赢的无条件概率分别为 4/25 和 64/125。类内项总期望为 −11/625。〔[C605][C606] 8 [N02]〕

**即使同一步长，决策最优也可能类内为负。** 每帧原点不动，候选位移表为 (+x,+y,−y) 和 (+y,−y,−x)，x、y 是正交单位向量。未来以 3/5、2/5 概率落在 +x、−x。用距离降低量计分。选 +x 的期望收益为 1/5，选 −x 为 −1/5，其余为 1−√2，不动为零。决策时总选 +x 最优。若未来为 −x，所选落入“都不同”，同类另一个 +y 得 1−√2，所选得 −1。故四类内项总期望为 (2/5)(−1+√2/2)<0，而选 +x 比全菜单均匀替换好。知道哪个动作是赢家会重新筛选未来。仅凭每个窗一次实现，无法由负号判定决策错误。两个手例只说明逻辑，不预报实测。〔[C605][C606] 8–9 [N02]〕

## 3　补充 07 的取舍，只供讨论

**甲部值得做。** 以四类拆分为基准，用同一份评分逐窗算上面两个粗分参照的精确值及原配对带，把名次优先改为同类内胜、平、负的份额和幅度。对同窗同类的均匀动作 u，把每窗 g−G_u 的正部和负部各自平均再按原权重汇总，两者相减严格还原 g−M。这能区分输得勤与偶尔输得重，不用再随机抽一次。全菜单尾部排名只能说明绝对位置。若只留一种排名，优先回答同类内的问题。沿原赢家规则处理精确命中，并列的收益差为零。〔[C573][C602][N01][N02]〕

在“都不同”的子表里，R′、C′ 是所选行和列在子表内的均值。直接列 R′−M、C′−M、g−R′−C′+M 三项，可检查交互在两条路径中的位置。两条顺序分解是重排，只看后一笔会把交互算给后挑者。R′−M 反映在其他非赢家槽位中选到怎样的行，仍未给出“这个对象应删”的净效应。〔[C573][C604][N02]〕

**乙部值得做，建议先改参照。** 现有评分代码以每个动作自己的首选轨迹计分。校准动作是校准起点加原动作相对原生的位移，所以两套菜单步长相同，赢家和分组仍可能不同。收益绝对值不超过步长是三角不等式，无法保证一一对齐。把两个都大于所有收益绝对值的步长调换，检查仍成立。不宜把错位后一定违反当作数学性质。〔[C603] 31、45、50、52 [C601][N01][N02]〕

- 同长优先用除自己以外的同长动作，零只配零。只有一个动作的类无从比较。没有同长对手时才退到原两侧近邻，并报告两侧的实际步长差和对原损失的覆盖。若想使两侧的**平均步长**恰等于 s，低侧均长 l、高侧均长 h，则低侧权取 (h−s)/(h−l)，高侧权取 (s−l)/(h−l)。即使均长相同也不代表每帧步长、方向或风险相同。〔[N01][N02]〕
- 原文两侧各半有偏的手例。同类步长和实际收益都为 10、11、14，三个动作同方向且未过冲。原两侧规则仅让 11 入选，比较对象均值 12。连均匀随机在可比条件下也得到 −1。〔[C605][C606] 10 [N02]〕
- 建议用精确的均匀基准取代一次随机对照。每窗每类把每个可匹配动作 j 轮流当作所选，依同一规则算 d_j=G_j−B_j。用该类全部可匹配动作 E 的 d_j 均值 b 作基准。报告原差和 d_S−b。后者在同类均匀且给定可匹配时严格零均值，有 g−M=(d_S−b)+b+(B_S−M)。如果只有一个可匹配动作，校正后必为零，应说明此时没有辨别力。〔[N02]〕
- 同步长下差额缩小也不能单独验证 §4.5 的曲率解释。幅度上界、沿真实残差的一阶投影、实际收益之间仍有区别。既有登记若没有所需逐帧方向，就停在描述。〔[C604][C601][N02]〕

## 4　五个模型与两个数据集

AutoBot、NDPNet 的 WOMD 原生菜单和 Wayformer 的 nuPlan 留出已有同类拆分。两格 WOMD 场景有重合，Wayformer 的校准与原生共用相同场景。MTR WOMD 有校准替换收益和 S 选择记录，需核动作对应；不含删除不妨碍单换分析。DenseTNT 留在原域，尚未取得同口径交付。Wayformer WOMD 缺匹配首读的 S 选择，AutoBot nuPlan 留出缺全菜单评分，开发读数不能代填。MTR nuPlan 等真实交付，模拟不能填表。位移需要另有同轴的动作输出。〔[C451][C480][C604] 663–733 [N01]〕

**论文建议。** 五模型主表保留事后空间、决策收益和直接修正的比较。审计三中用三格解释一个限制。在固定出手窗上，S 的平均收益超过同窗均匀替换。按与事后最佳配对共享的槽位和候选分组后，类内差额为负。这个负号对未命中的定义敏感，至少两格在合并未命中类别后方向反转。较稳的定位是没有选中最佳配对的换出槽位时，相对其余槽位的均匀参照存在损失。这句还要标为点值推断，配对带出来前不作稳定性主张。〔[C604][C606][N02]〕

## 5　总表方法层的两处读法

[原表](AutoBot_private/AUTOBOT_WOMD_METHOD_LEVEL.md#L315)上，AutoBot 两个速度组下两套已定规则之差为 +1.994 [0.874, 3.128] mm，三颗点值 +0.793、+0.574、+4.614。08 占合并差约 77%。规则固定后的原带在零上；跨种子稳定改善没有确立。08 的含 S 规则相对始终 S 仍为 −0.348。08 的 D 第二组共有 4232 个场景，去掉该场景后仍选原赢家的有 4104 个。合并统计要按场景与种子的组合计。〔[C507] 36、129、212–222、260、315、353 [C606] 6〕

[总表原文](../MAINLINE_BOARD_6_20270102_r7_12.md#L344)已注明同集按颗和速度组定臂，留一按外折与速度组定臂。设 P 为同集跨折共用规则最优值，F 为同集允许分折的最优值，L 为实际留组得分，则 P−L=(F−L)−(F−P)。观察到的落差只是同单位留一损失 F−L 的下界。旧恒等式要用同一分组单位。两臂在同格严格换赢家且无并列时，留一分数会低于两臂；有并列时可能相等。此处比较的臂集分别含三和四个选择。两边同时扩充候选只会削弱同一单位下同集最优的加 S 差额，留组实际差额无此单调保证。不建议为此立即重跑。〔[C507][C600][C604][N02]〕

```claims
C407 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fitNODE_A\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C451 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\READING_SWAP_ROLES.md | fbcea3636e3101ae61edb21b9e684bf4d92a26461a889efb34eeb3694459f448
C455 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C467 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C480 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\source_1915\DISPATCH_WOMD_THREE_CELLS_OUT_IN_SPLIT_20270101.md | 2164d1ccf5e2abe5cb870fcf13e5ba64423051fddc3f625bca0f5219e2783b1b
C483 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\AUTOBOT_WOMD_OUT_IN_SPLIT.md | 1716d9f44c92877a70c41c157ff367681273d274243092741ee1d5cf89085034
C485 | sha | WITHHELD_INPUTS/record_009 | 2c6708ecbc2a9a8eeb75ff06296268d71e3ae1eb72807c0e98b17a716715c5d3
C507 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\AutoBot_private\AUTOBOT_WOMD_METHOD_LEVEL.md | 193d576c659fc28e8b1b2a3c4e8e84e87471c97b5b9c930b4d2feebdd74909ee
C508 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\AutoBot_private\AUTOBOT_WOMD_HIT_COMPOSITION_r2.md | 235231435f20a4e6abe9daf84ff9c35b2a27acad09ce7e9d7fb7c182d14aeffa
C509 | sha | WITHHELD_INPUTS/record_v2_e7773b8a7a58eaed6276bb12 | 9b76aa9048fc49ca60f7fdb81b1b8cac320419c24f3fed5bd64145f4041d375f
C550 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\DELIVERY_CC_SUPP02_SUPP03_SUPP04_20270101_PRIVATE.md | fda84f9dc6076765afe8905904c1c71f414f487a1a2e0fe8f7627c0830ad7bde
C551 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\DELIVERY_CC_SUPP05_20270101_PRIVATE.md | 7682019c67dd0b779fefb74f4b4a366ff9be522210c957164b64c4d7555edab3
C552 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\AUTOBOT_WOMD_OUT_IN_SPLIT_SUPPLEMENT.md | ab2e3230a1c1d4d2f3c28ef6d2b8a05d944ca93f169578c387f612286f847eb6
C553 | sha | WITHHELD_INPUTS/record_040 | c4a1ed029c27d6aa72a70f6ae139f66517ea1bdcb9e7285aa44943c875dd2d4f
C573 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\out_in_split_r4.py | 6a56fedb701aebc4034db4d620d6bbd28bc64dff3fc02c63188d29b0c0fb0707
C600 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\OOF_SWITCH_AUDIT_20270101_r4_PRIVATE.md | 847129b3f6d07c3c930ad2677a9f7e39c7f6c4048b8bfdb8248c1778f2e2d2a5
C601 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\REVIEW_SUPP06_BOARD_Q6_20270101_r2_PRIVATE.md | dbc98844112374e15f08793593d66cfd64cb3ef34560e26fbb50be93f8ed3756
C602 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\AUDIT_SWITCH_AND_RELATED_20270101_r3_PRIVATE.md | d7b74448b06074d64feb40bba95010f9b2a062a7b3df600d84517faab2b33e34
C603 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\inpass.py | de4ac471220c13b910f17b1290ea96c2709f9be1188131a184289676a16fd5ae
C604 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\MAINLINE_BOARD_6_20270102_r7_12.md | 55365fff447e243d78f0dceb717cfb8349d0cfb2599f2ce5597c8a5ae86e597a
C605 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\hit_class_aggregate_bounds_0102.py | 4eebcd1807ac2452e74c0ded51ed60ad670beeaaeb50625be43741ce2230f566
C606 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\hit_class_aggregate_bounds_0102.txt | 428db3b95029c6bfdd1b62888e57a15ab1ba027ef29256d2be8c42ad18860a06
N01 | nocode | 负责人提供的审阅和两份请求件用于讨论。未派发，未读取新的实验数据。
N02 | nocode | 文中由定义直接推导的恒等式、手例、假设边界和论文用语建议。算术另附复算表。
```
