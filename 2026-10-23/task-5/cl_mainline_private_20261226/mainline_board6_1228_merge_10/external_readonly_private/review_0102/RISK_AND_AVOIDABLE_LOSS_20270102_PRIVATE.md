# S 的损失在决策时能否避免
Tier 1 - 把看过未来才能定的规则当作实际成绩，会误判审计三。可从原汇总更正。
Action: none

2027 年 1 月 2 日。仅供负责人和主线总表（二）在原保护范围审阅。本文为方法讨论，未派发新分析。计量首选轨迹平均距离误差，单位 mm，正值表示改善。只用已印汇总，未读逐窗文件、标签或目标。〔[C10][C11][N01]〕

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

## 四　放进论文的分寸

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
N01 | nocode | 私阅范围和本次工作方式。
N02 | nocode | 对已印汇总的代数解释、比较条件与拟议措辞。无新增正式终点。
```
