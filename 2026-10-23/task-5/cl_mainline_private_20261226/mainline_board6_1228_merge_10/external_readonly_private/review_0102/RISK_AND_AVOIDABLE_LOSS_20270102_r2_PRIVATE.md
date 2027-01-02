# S 的损失在决策时能否避免 · 甲部交付后第二稿
Tier 1 - 把看过未来才能定的规则当作实际成绩，会误判审计三。可从原汇总更正。
Action: none

2027 年 1 月 2 日。仅供负责人和主线总表（二）在原保护范围审阅。本文为方法讨论，未派发新分析。计量首选轨迹平均距离误差，单位 mm，正值表示改善。只用已印汇总，未读逐窗文件、标签或目标。第一稿讨论用旧表得到的反事实。第四、五节承接补充 07 甲部新交付的只读复算。〔[C10][C11][C21][C27][C28][C31][N01]〕

## 一　能判定什么

拿一个在出手前就能执行的替代动作 B，记相对 S 的收益差为 d = G(B) − G(S)。冻结一条决定是否改用 B 的规则 h，取值在 0 和 1 之间，可以表示切换概率。该规则的净收益恰好等于 Σ w h d，权重沿原分母。把它拆成 Σ w h max(d,0) 减 Σ w h max(−d,0)，就得到避掉的损失与放弃的收益。**不能只在没命中的窗里结算。** 若同时有几种候选对照，按规则实际选中的那个计一次，不能把几条对照分别能省的数加起来。两种具体加权方式见复算。〔[C10][C11] 89–96 [N02]〕

若只许用可见分组 Z，在每组固定选 S 或 B，令 P_z、L_z 分别为该组正部和负部的加权金额。样本里知道各组结果之后，最好能拿 Σ max(P_z−L_z,0)。逐窗看答案能拿 Σ P_z。两者相差 Σ min(P_z,L_z)。这是在该样本和这套切法下被组内正负抵消的金额。换细分变量可以改变差额，不能把它当成不可约的随机性。若按颗、外折或训练集另定一张切换表，上限也必须按相同单位计算。〔[C16][N02]〕

对于给定的 B 和所有可用 X 决定的切换规则，总体最优增益是 E[max(E[d | X],0)]，X 只含当时可见的信息。S 如果已按 X 最大化条件期望，则任何同信息、同动作集的 h 都不能净赚。反向检验时，一条不借该场景结果的规则若在合适的独立评价上可靠净赚，就找到了可避免的**平均**损失。几条规则没赢，只说明在已试范围内没找到。一个窗一个未来足以比较预先给定策略的平均表现，通常不足以判每个具体失败是否本来可避免。〔[N02]〕

## 二　先把“知道押错”与“知道怎么办”分开

**旧量。** 取 S 的原出手窗，保持选定动作，A 是同窗全部合法替换的均匀平均。四项依次是整对同、只槽位同、只换入同、都不同对 S−A 的贡献。WOMD 用各模型可换窗，nuPlan 用原全窗录制及车日权重，未出手记零，三颗等权。下表不跨格相加。〔[C01] §4.2.3–4.2.6 [C02] 109–115 [C03] 69、77、85、93 [C04] 15 [C05] 226–230、245–249〕

**本次算术。** 如果有一个能告诉我们某种未中事件的完美信号，该事件发生时把 S 改为 A，其他窗保持 S。全菜单包括 S 自己及赢家，每次只换一个动作。替换收益等于该事件原有 S−A 贡献取负。下表用旧印数计算，无新增区间。三种信号都需要知道未来。〔[C10][C11] 9–88 [N02]〕

|菜单|整对未中即改|换出槽位未中即改|两侧都未中才改|
|---|---:|---:|---:|
|AutoBot WOMD 原生|−1.525|+9.167|+11.027|
|NDPNet WOMD 原生|−0.091|+1.227|+1.602|
|Wayformer nuPlan 留出原生|约 +0.208|约 +1.446|约 +1.808|
|同一留出格，校准起点|约 +0.183|约 +1.430|约 +1.772|

例如 AutoBot，知道整对没中就换会把“只槽位同”的 +10.693 一起丢掉。按换出槽位未中才换，仍会丢掉“只换入同”的 +1.860。两侧都不同时才换，才保住这两笔。NDPNet 整对未中一列分颗有反号，不能给每颗下同一个结论。留出原生的四个显示项与总数相差 0.001，整对一列按整对命中贡献减已印总数算。〔[C01] §4.2.5 [C11] 33–88〕

这与补充 07 的甲0 参照不同。甲0 的 M 会依事后最佳行或列而变。上表只有是否替换的信号看过答案，替代动作 A 本身在事前就能做。理想信号的收益也不约束另一个能在同类里选出少数窗的策略。若只许全体共用一张“中与不中”的表，允许不用信号，两个样本组的正向收益分别取正部后相加。它不是所有可见特征的上限。〔[C12][C13][C14][C15][C19][N02]〕

## 三　实际可以怎么判

**已有量换一种读法。** Wayformer nuPlan 留出的 S 出手且 N6 不出手组，原全窗权重，S 相对 C-med 的净额 0.252632，绝对额 3.754549。按两者半和、半差，盈利 2.003590，亏损 1.750959。正负部此前已算。若该组放弃 S 回到 C-med，避掉亏损金额的 a，错失盈利金额的 b，净额为 1.750959a−2.003590b。保本需要 a 约等于 1.14428b。放掉一成盈利时，至少要避掉约 11.44% 的亏损金额才保本。随机按固定比例放弃在期望上亏，准确猜中多少窗不能替代这笔账。此处是金额算术，未对组内净额增设检验。〔[C06] 44–46 [C07] 15–19 [C11] 89–91〕

**能在样本上排除的一类改法。** 只在 S 和 CG(F0) 间切换，三颗共用规则，输入只含两边出手与否。按原四块表，两边都开、只开 S、只开 CG 三组，S−CG 分别贡献 +0.102、+0.083、+0.172。另一组同为零。于是各组以任意概率换到 CG，净改善都是这些数的非正加权和，最高为零。若不同种子可各自一张表，07 颗的两格能追回约 0.142，折入三颗约 0.047。只说明所报四块上的经验界。部署需用实际门位，不能据误差是否等于零作决定。〔[C08] 196–203 [C11] 92–96 [C17][N02]〕

**对照已有的四臂结果。** C-med、N6、CG(F0)、S 各颗可分别选，比较对象为始终用 S。逐窗看答案多 7.831。按两档速度同集择优多 0.135，留掉当日再选得到 +0.017，车日带 [−0.303, 0.338]，双向聚类带 [−0.278, 0.312]。用 S 和 CG 的开关分组，同集多 0.152，留日多 0.032，两带含零。这些是补充 06 的读后估计，重抽按决定已固定处理，留日不等于在开发集预先冻结。四臂与上段两臂的选择权限不同。〔[C09] 1–20、89–113 [C11] 97–106〕

## 四　收到 Wayformer 甲部后，哪些说法要改

**换分母会改解释。** Wayformer nuPlan 留出校准菜单的“都不同”类，抽到同窗同类均匀对手时，S 胜、平、负的加权占比分别为 38.7%、0.2%、61.1%。这三个百分数对应窗内动作对比较。它们不表示输给类均值的窗口比例。全窗的正、负部分别为 3.582 和 4.829。〔[C21] 143–151、163–168 [C22] 260–266、292–295、330–331〕

**本次显示值换算。** 负部大于正部是总金额的比较。设平均输一次的差为 a，平均赢一次的差为 b，则 a/b = (4.829 × 0.387)/(3.582 × 0.611) ≈ 0.854。全窗中该类的权重在比值中约掉。原生口径同一比值为 (4.895 × 0.384)/(3.610 × 0.614) ≈ 0.848。这一格两套口径都呈现输得更频繁、条件平均输幅较小。点值无配对带，不能解释成单次代价更重，亦不能据此排除少数大额损失。〔[C21] 149、163–164、291、303–304 [C22] 292–295 [N02]〕

**“交互没贡献”要收窄。** 校准菜单两侧都未中时，去掉最佳行列后的子表中，换出、换入、交互分别为 −0.752、−0.425、−0.071 mm。前两项各有两带低于零。交互未分出，不能说交互为零。这不构成决策时换一个对象就能赚钱的证据。〔[C21] 123–131〕

**乙部的停点。** CC 报告没有重复轨迹，额外核对没有适用对象。其余键核对的错位例在 3,854 个出手窗都被抓到。我建议将重复轨迹项记为不适用并保留原停点。原评分在同索引和同动作编号下对重建轨迹做过逐元素相等核对，条件允许相同位置的缺测值。可接受原证据链对数值一致性的间接证明，不能转述成本次重新核对输出字节。无需打开封存动作包。没有把这一建议作为续跑指令。〔[C21] 22–40 [C23][C24] 26–52 [C25] 26–43、82 [C26][N01]〕

## 五　两格甲部收齐后，对同一问题再核

**旧表与补充 07 能否对齐。** 三格按相同的原生定义，甲1 的四类 S−A 贡献复现前述反事实所用的行。AutoBot 的整对未中时，S 与排除最优对后的同类均匀相比为 +1.858380 [−0.128164, 3.919921]。若改用全体合法动作均匀替换，前文给的是另一个方向和参照，均匀减 S 为 −1.525238。两者差别来自参照里有没有事后标记，不能混报。三格的整对未中类内项均未分出。槽位未中项三格点值都负，AutoBot、Wayformer 两格分出。〔[C21] 187–194、219–222 [C27] 199–220 [C28] 38–71 [C31] §4.2.6〕

**本次算术，按原生菜单。** 先依各格原权重抽一颗和一个窗，限“两侧都不同”，再在本窗的同类格子均匀抽一个对手，包括 S 自己。和表中正、负部配套的份额须用相同权重，不能把分颗条件均值简单平均。比值按显示数先算，未增加检验或成对带。〔[C21] 285–305 [C27] 239–247 [C28] 109–139 [C29][C30]〕

|评估格|S 胜 / 平 / 负，约 %|平均输幅 / 平均赢幅，约|两侧都不同的换出、换入、交互，mm|
|---|---|---:|---|
|AutoBot WOMD|27.54 / 0.61 / 71.85|0.808|−6.821，−2.310，+0.433|
|NDPNet WOMD|38.91 / 0.31 / 60.78|0.766|−1.059，−0.226，+0.414|
|Wayformer nuPlan 留出|38.4 / 0.2 / 61.4|0.848|−0.755，−0.460，−0.070|

**能解释到哪。** 三格出现净负值，都是因为输得更频繁，足以抵消平均赢幅较大的优势。这里用原权重比较动作，不能说大部分窗都亏，也不能说大额损失不存在。AutoBot 整对未中类里，S 输的比率约 57.39%，但有符号均值为正，直接说明频率与金额可能给出不同方向。〔[C27] 245–247 [C29][C30]〕

在删掉事后赢家所在行列的子表里，三格的换出项各自的带都在零下。换入项在 NDPNet 的带含零。交互在 NDPNet 为正、另两格未分出。不能将换出、换入的点值排序看成两项差异已经分出，亦不能由子表生成一种可实施的改法。这个子表和全菜单上的决策时消融回答不同问题。〔[C21] 265–273 [C27] 229–237 [C28] 101–107 [C31] §4.2.3 [N02]〕

**用总账判断可避免损失的建议，未派发。** 沿用原 S 分类和同门对照定义。〔[C14][C22] 241–251 [C31] §4.2.3〕 对同门的事前替代 B，用不看当前结果的 h 决定是否切换。先算全体净收益，再按原 S 的事后类别把这一笔分回去，换了动作也不重贴类别。若总账可靠为正且原“两侧都不同”的窗有正贡献，才有证据表明某条规则在付清其他窗代价后还挽回了这类损失。若只在这些窗为正，合计并不提高，只能报告权衡。若总账为正、这些窗没有正贡献，改进来自别处。这里不按净收益是否为正倒选规则。〔[N02]〕

## 六　放进论文的分寸

- **审计一**保留逐窗最佳的上界。**审计二**允许不换对象。DenseTNT 的直接修正对原生菜单上界已有强反例，沿用原保护与 K6 注记。它说明动作范围可以限制表现，不能据此认定 S 能在同一菜单里选得更好。Wayformer WOMD 在已列固定修正里方向相反。〔[C01] §1、§2.2–2.3〕
- **审计三**先用原有的同窗均匀、保留一侧、固定 S 和实际回退，再用事后命中分解解释损益。AutoBot、NDPNet WOMD 的两档速度规则允许加入 S 后有优势，和固定 S 比均未分出。AutoBot nuPlan 有同门均匀比较，缺完整逐动作表。Wayformer WOMD 首读不存选中编号。MTR WOMD 在不同直接对照上的判定不同，原岗受限行不代填。MTR nuPlan 等本格正式读数。共享场景不能当作独立重复。〔[C01] §2.5、§3.1.3、§4.2.3 [C18]〕
- **先看签定的比较。** 补充 04 的 F2 比选择臂与 S，直接检验一条可执行的替代策略。F1 才回答它与同样利用未来分布的修正臂谁强。F2 包含重新调参、评分和门的变化。第四之二第一问固定新选择臂的门和中心看排序，不能改称旧 S 的门内改进。补充 02 的丙已比较修正底与固定 S。〔[C01] §4.4、§5.3–5.5 [C20] 77–83、115–136〕
- **若只讨论怎样继续用评分。** 入选条件必须是预测当时能取得的量。先固定 S 的门，再比较整对与事先可执行的同槽随机、同候选随机或全菜单随机。另列关门或改修正的结果。新规则须在原评估单位之外定下。WOMD 不可把其他外折合并当作训练集，它们的基础预测器可能用过被评场景的结果。已有折外表只能按已核实现用本外折其余独立场景作参考，并交代这是能取得同折参考分的场景。nuPlan 用开发集冻结最清晰，已有留日行只作探索。各颗共用同一未来，不可互相定规则。〔[C01] §3.1.3 [C09][C16][N02]〕

**讨论用论文句。** An action that missed the hindsight optimum could still beat a feasible fallback. We therefore evaluate switches on all eligible windows, counting both the losses avoided and the gains forgone. We use hindsight classes to describe where the differences occurred.〔[N02]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\MAINLINE_BOARD_6_20270102_r7_13.md | 6481ca230273a17ebc289749e41f518156960829f212c2c4a134d315106aee98
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\AutoBot_private\AUTOBOT_WOMD_HIT_COMPOSITION_r2.md | 235231435f20a4e6abe9daf84ff9c35b2a27acad09ce7e9d7fb7c182d14aeffa
C03 | sha | WITHHELD_INPUTS/record_040 | c4a1ed029c27d6aa72a70f6ae139f66517ea1bdcb9e7285aa44943c875dd2d4f
C04 | sha | WITHHELD_INPUTS/record_009 | 2c6708ecbc2a9a8eeb75ff06296268d71e3ae1eb72807c0e98b17a716715c5d3
C05 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\DELIVERY_CC_SUPP02_SUPP03_SUPP04_20270101_PRIVATE.md | fda84f9dc6076765afe8905904c1c71f414f487a1a2e0fe8f7627c0830ad7bde
C06 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\external_readonly_reviews\verify_weighting_20270101.txt | f7ffb36c1cd0a4881c9402f4134c71beabac740ca42b404322e0a3d99304e523
C07 | sha | T5\cl_mainline_operations_20261222\WF7B_JOINT_SCOPE_20261222_r3.md | cad1b8dc8b11f4f572ae22c510b63c23d4ced43f4f868c371a479abe51513464
C08 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\external_readonly_reviews\CC_WF_READBACK_AND_MTR_PREFLIGHT_20270101_PRIVATE.txt | e710d2dba0f8bd74df065ecd3b2974ae4490c5b409b0fd92cff334d15de16627
C09 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\DELIVERY_CC_SUPP06_20270102_PRIVATE.md | bb3738eee34a1ba916aa0efdf56780cc8cdbd211457830939a2ca8187ea4bc16
C10 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\risk_from_printed_contributions.py | b4d17880bec5686ae00c09d177e568dda9b52f6aa6ef11eaeec7cddc14134c65
C11 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\risk_from_printed_contributions.txt | 62bbbd94aa3502c2bb60718605694b702ffe0c3e661b1187c677bc14ea1ae10e
C12 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\REQUEST_CODEX_MISS_COST_ROWS_AND_BOARD_NOTES_20270102_r2.md | 3c37e96e0fc3c8f655a30db543361e5796cb5b6d0f22c4b2ac61cdb16edef746
C13 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\REVIEW_CODEX_0147_MISS_CLASS_REPLY_20270102_PRIVATE.md | 6155acfb14f0eea5caa9776c99d2314cdb58305c1156a2714743b4cbcbd8ae46
C14 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\SUPP07_r2_DISPATCH_CC_MISS_COST_SPLIT_20270102.md | 1d3b012aa6c9d68ea13383e34210b723fb12cc77bfb453768620455a05f2bfc6
C15 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\REVIEW_MISS_CLASS_AND_MATCHING_20270102_PRIVATE.md | 8693d0ff162fc170ca97ec3a9de55ac0d7b0965cb286d3ddb54c5a9852ea2728
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\OOF_SWITCH_AUDIT_20270101_r4_PRIVATE.md | 847129b3f6d07c3c930ad2677a9f7e39c7f6c4048b8bfdb8248c1778f2e2d2a5
C17 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\REVIEW_SUPP06_BOARD_Q6_20270101_r2_PRIVATE.md | dbc98844112374e15f08793593d66cfd64cb3ef34560e26fbb50be93f8ed3756
C18 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\DELIVERY_CC_SUPP05_20270101_PRIVATE.md | 7682019c67dd0b779fefb74f4b4a366ff9be522210c957164b64c4d7555edab3
C19 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\hit_class_aggregate_bounds_0102.txt | 428db3b95029c6bfdd1b62888e57a15ab1ba027ef29256d2be8c42ad18860a06
C20 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C21 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\DELIVERY_CC_SUPP07_PART1_20270102_PRIVATE.md | 96ee6a077ac3d1c667c7ee5c98e4ba4be57414c8df45a921f085218ad2b786df
C22 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\out_in_split_r5.py | f84b3d4e77ecf24258c9c58b5bf54a79b2bb455855cb1c7884b97a33ff75f2a6
C23 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\STATUS_CC_SUPP07_20270102.md | be241003192ccb3f41f7f3fc998f4959514b984321805f5747390edd3722db40
C24 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\inpass.py | de4ac471220c13b910f17b1290ea96c2709f9be1188131a184289676a16fd5ae
C25 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\six_r2.py | 55c90a77fc40c3920b670b7c9a49da847bd6126cd75862193c4e50bad3695eb2
C26 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\PLAN_CC_SUPP07_ACCEPTANCE_20270102.md | 68d8466699f7f29abb4e108537750d2b4f7b5a7b756b90e590fe04c7046455de
C27 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\AutoBot_private\AUTOBOT_WOMD_MISS_COST_20270102.md | 1fd801a4bd2c1806d514f09f1062a7b93c94ee7f641c500298db2e4ba1c1208f
C28 | sha | WITHHELD_INPUTS/record_v2_739d1f43c4529a3a817226cd | 18ad912b987815da24b3e3ed8a091d1f7e36b529661f8d117953fcbbf6150481
C29 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\risk_frequency_from_reported_rows.py | 45feec64dca0b09c6526045ed198797539c1f01f0f3504d80d85d6705f4e870a
C30 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\risk_frequency_from_reported_rows.txt | 3f6b3699b424c5cb349be0f67cb3d1bef350157e721bcd68db11f536d3092f3a
C31 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\MAINLINE_BOARD_6_20270102_r7_14.md | f3c0b79928edfcba7df943c9c4c1381be078d9e4528da0682686fd3662473e98
N01 | nocode | 私阅范围和本次工作方式。
N02 | nocode | 对已印汇总的代数解释、比较条件与拟议措辞。无新增正式终点。
```
