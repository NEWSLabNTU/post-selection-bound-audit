# 每窗只选一侧，能追上 S 吗？

Tier 1 - 仅供负责人内部讨论。若混淆了门、菜单或分母，论文解释会错，可用旧登记和汇总纠正。[C02][C07][C08][N01]
Action: none

**判断。** 数学上 S 可以胜，也可以输。已核的实际汇总没有给出同窗两侧事后收益的联合读数。最值得写入审计三的是一个能接回实际对手的问题。保留 S 的出手窗，随机化动作的一侧或两侧，S 对直接修正的点值优势还剩多少？两侧同时随机化，已经有两个留出格的答案。只随机化一侧，还没有足够的同口径结果。逐窗任选一侧的事后上界放在这项分析的最后，作强参照。[C01][C02][C07][C08][C31][N01][N02]

## 一　先核哪些已有先例

- **换出与换入。** 旧 Wayformer 计划第 103 行已有最佳行均值、最佳列均值。那里是原生菜单、最佳均值与零取大。第 159、171 行另列校准起点、固定 S 的门的均匀替换。两者的门、起点和放弃权不同。冻结的 θ3、θ4 属于 G_direct。它们不给 S 的换入效果。第一份台账关于行均值的讨论和这几行计划都早于本轮。[C07][C08][N03]
- **实际侧对照。** 12 月 20 日旧报告第 58–67 行已写 AutoBot 留出换成均匀动作后落后于 N6。12 月 26 日原汇总及第六版 §4.2 已给两格 WOMD 的 P、R、A。第七版工作稿 r7_8 §4.3、§6 已并列 Wayformer 的同门上界与两格留出的同门均匀对照。[C03][C18][C33][C02]
- **本轮与上轮的分界。** 台账（二） [private link omitted]中 1 月 1 日 17:11 条已记两格先定换出的拆法。读后补充 02 第二版 [private link omitted]甲节已列两个固定侧上界。上轮私稿第 43–45 行已区分逐窗取大与均值取大。本轮给出汇总能判定的范围、反例和对直接修正的打平条件。均属推导和复算。[C01][N02][N03]
- **查新范围。** 首份台账 [private link omitted]12 月 23–24 日两轮核的是同信息输入选择与输出修正。12 月 26 日补取索引仍有缺全文的候选。§4.5 专项问的是误差几何和成对修正。另核了 [Urano 等表 2](https://arxiv.org/pdf/2506.18291#page=4) 的逐人遮蔽事后择优、[Jost 等 §III](https://arxiv.org/pdf/2604.03463#page=3) 的逐对象归因和 [Liang 等 §5](https://proceedings.iclr.cc/paper_files/paper/2026/file/6f7d90b1198fec96defd80b5ebd5bc81-Paper-Conference.pdf#page=8) 的输入与输出调整。已有这些邻近先例。上述检索不支持宣称首次提出逐窗单侧检验，也不把取最大或行列分解称作新定理。[C28][C29][N03]

## 二　允许逐窗选边，如何判

同一颗、同一窗，固定 S 的出手标志。在有效的完整合法替换表里，每格是相对同一起点的首选轨迹 ADE 降幅，正为有利。开门必须换，关闭则各项贡献为零。每个窗先做下面运算，再依原权重合并。nuPlan 录制内窗等权、车日内录制等权、车日等权、三颗等权。WOMD 取格内原可替换场景及原颗权重。原生与校准各自独立计算。[C07][C08][C09][C10][C11][C17][N02]

- P 是 S 所选一格，A 是全表均值。R 固定 S 换出谁、均匀选换入，C 固定 S 换入谁、均匀选换出。这里的 C 专指列均值，校准基线写 C-med。均匀平均包含原选对象。[N02]
- r 为最佳行均值，c 为最佳列均值。令 B=max(r,c)，H 为全表最大单格收益。对手看真实未来后决定选哪边和选谁，另一边再均匀抽。对手看不到随机抽到的对象，若先看再挑，就换了问题。允许任意非均匀补法也超出了这个上界的范围。[N02]
- 对手每颗每窗分别选边。若要求三颗共用同一选边，先跨颗平均再取大只会让对手减弱。若只剩一个可换入对象，则 r=H，S 无法在该窗超过 B。模型间可选对象数不同，不能由胜负反推物理对象的重要性。[N02]

记原权重的均值为 E。有以下恒等式与界。[N02]

    E[B] = (E[r] + E[c] + E|r−c|) / 2
    max(E[r], E[c]) ≤ E[B] ≤ min(E[H], E[r] + E[c] − E[A])
    E[P−B] = E[H−B] − E[H−P]

第一条表明，还缺的联合量可以只是一项平均绝对差。第二条来自每窗 r、c 都不低于 A。若 S 连任一固定侧均值都没有超过，点值不可能胜过逐窗换边。若它严格高于右端，点值必胜。夹在中间时，两个均值一般不足。前述判断只判点值。要作带，就在每次原配对重抽中对逐窗 P−B 聚合，不能把两条边际带相减。第三条区分完整菜单比单侧多出的事后空间和 S 距完整事后最优的差。[N02]

**手例，非模型结果。** 两个等权窗，P=1，A=R=C=0，H=4。第一组两窗的 (r,c) 为 (1.2,1.2) 与 (0,0)，第二组为 (1.2,0) 与 (0,1.2)。两个单侧的边际分布完全一样，各自平均 0.6。S 对 B 的均差却分别为 +0.4 和 −0.2。复算用 5、14、31 行乘 5 列的手造矩形表和精确分数。另一个 2×2 表两行为 (2,1)、(1,0)，S 取左上，胜 B 0.5，行列交互为零。胜过 B 仍可能来自两项相加。[C30][C31][N02]

**Wayformer nuPlan 留出能算到哪里。** 全体合格窗权重下，固定 S 的门，开门必须替换。E[H]=30.037471、E[P]=1.096765、E[A]=0.026436 mm。按原回读以两条恒等式核 H，S 只有在 (E[B]−E[A]) / (E[H]−E[A]) 严格低于 **3.56645%**（显示值，比较按未舍入量）时才胜。这是打平位置。§4.3 的 3.65% 用 P/H，全窗 2.03% 又用允许不换的全窗上界，三个分母不能互换。尚未读到 B 的实值。[C02][C13][C14][C15][C31][C35]

## 三　即便不胜，也能回答两层问题

**第一层，S 实际挑的两端有没有用。** 令 U=max(R,C)。则 P−U=min(P−R,P−C)，且 P−B=(P−U)−(B−U)。如果 E[P−U] 为正而 E[P−B] 不为正，保留 S 自己选的一端、允许事后逐窗挑保留哪一端、另一端均匀化，仍会损失收益。再允许事后把保留的一端也改成最好的，损失就可能被抵消。即使 S 输给这个对手，也没有找出一个事前能追上的策略。若只见 E[P−R] 与 E[P−C] 两个正数，它们可以来自不同窗。若要说只删就够，还要同门、同起点的单删分数。[C01][N02]

**第二层，哪种简化会抹去对直接修正的领先。** 记原有直接修正为 D，保留 D 自己的门。以下为校准菜单、原全窗权重，mm。把 S 选的整对改为本窗所有合法替换的等概率均值 A。直接用已报的 S−D 减 S−A 得到 A−D。沿用两项原对比各自的名义描述带，新差值没有直接配对带。[C08][C10][C11][C13][C14][C15][C16][C31]

| nuPlan 留出 | S−A | S−D | A−D | 一侧相对 A 要多得多少才能打平 D | 占 S−A |
|---|---:|---:|---:|---:|---:|
| AutoBot 对 N6 | 7.076 | 3.794 | −3.282 | 3.282 | 46.38% |
| Wayformer 对 N6 | 1.070 | 0.644 | −0.426 | 0.426 | 39.83% |
| Wayformer 对 CG(F0) | 1.070 | 0.357 | −0.714 | 0.714 | 66.68% |

两格各三颗的点值都满足 S>N6>A。A−N6 在 AutoBot 依次为 −2.019、−3.609、−4.218，在 Wayformer 为 −0.207、−0.211、−0.861。不能当作六次独立重复。旧文 AutoBot 的 −3.611 只算 S 出手窗对全体的贡献，S 未出手处另有 +0.329。两数合回 −3.282。Wayformer 对主对照 CG(F0) 的两带含零，第 07 颗 S−CG(F0) 为负。AutoBot 留出缺这个对照。[C02][C03][C31][C34]

例如 Wayformer 只保留 S 的换出对象时，R−A 若在 0.426 与 0.714 mm 之间，就可能在点值上领先 N6 而仍落后 CG(F0)。同理可看 C−A。正式比较要用未舍入差值。若 S 对某对手本就未分出，不能说哪一侧保住了已证实的优势。[C31][N02]

**可从现有拆分反驳的说法。** 对同一格定义 J=P−R−C+A。若 R、C 两个简化的均值都不高于 D，则 E[J] 至少为 2E[P−D]−E[P−A]。两格对 N6 的下限分别为 0.512 和 0.218 mm。换言之，若选中格的平均交互为零，至少一项简化的点值就会高于 N6。Wayformer 换成 CG(F0)，下限变为 −0.357，两个简化都输也不要求正交互。这只是条件推断，J 的实值未由这些汇总识别。这个 J 描述所选格相对行列相加的偏差，不能据此给对象作因果归因。[C01][C31][N02]

## 四　五个模型怎样共同支撑论文

| 模型 | WOMD | nuPlan 留出 |
|---|---|---|
| AutoBot | 原生、可换窗。按先定换出的顺序，R−A=14.218、P−R=9.077 mm。因 B≥R，P 对 B 的平均优势最多 9.077 mm，实际可为负。 | 已有对均匀动作和 N6 的结果。原岗目录与交付记录核到动作、权重和汇总，未见完整逐替换分数。[C01][C03][C17][C18][C31] |
| NDPNet | 原生、可换窗。两步为 0.868、1.148 mm。R 仍比原生低 0.030 mm。P 对 B 的平均优势至多 1.148 mm。 | 不在本研究的 nuPlan 留出设计。[C01][C02][C17][C18][C31] |
| Wayformer | 首读 J 有动作分，旧表没有确切 S 动作，增量非零不能代替门。机制程序有实际门，压缩菜单的 pick 不能当成全菜单 S 编号。 | 已存校准替换分可支持 B，校准单删另缺。跳过不动、单删等前置行，须保留完整的槽位与候选对应。[C04][C12][C13][C17][C26][C27][C32] |
| DenseTNT | 原生单换含不动的更宽上界已低于 CG(F0)，因此 B 也追不上该直接修正。这不能判断 S 与 B 的顺序。沿用 K6 限定和原保护。 | 不在本研究的 nuPlan 留出设计。[C01][C02] |
| MTR | 三颗留存回执有 F_gain，程序定义为相对校准的全部替换收益。F_statistics 含 S_choice。沿原动作序对齐有计算路径。[C19][C20][C21][C22][C23] | 原接标签程序逐动作生成校准分。实际可用性以最终封存为准。原预测第 3、4 条分别检验 S−A 和对手差，不含两者的大小排序。[C24][C25] |

单独核 S 对 B 只需原门、同起点完整替换评分和同支持下的 S 收益。核 R、C、J 还需 S 选中的那一格。旧记录缺动作编号时，这两个问题要分开查。已签主件的逐窗最大值、补充 03 的代表压缩与修正族、补充 04 的同信息新臂各自保留原问题。不能从一个最大值倒推出全部行均值，亦不能拿新臂编号代替旧 S。[C04][C05][C06][C26][C27][N02]

**论文取舍。** 五个模型共同回答事后空间、同信息直接修正与实际选择之间的差距。两格 nuPlan 留出直接支持在给定出手窗时具体选哪对会影响首选轨迹收益。这一结果与 S 对主对照仍未分出可以同时成立。单侧拆分作为第三项审计的机制解释。若可用格先拿到完整结果，再按格报告哪些简化仍保留对照优势。保留主判据，按读后分析注明范围。[C02][C05][C06][C25][N01][N02]

## 复算与出处

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版是主件，后缀各文件是并存的补充。本文合读主件、补充 03 与补充 04。[C04][C05][C06]

本目录 switching_check.py 仅读已交四份汇总。switching_check.txt 列出输入摘要、原对比的两种带、逐颗与合并点值、两格 WOMD 算术和手例。未取逐窗记录、未重抽、未访问服务器、未改总表或登记。[C30][C31][N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\READING_SWAP_ROLES.md | fbcea3636e3101ae61edb21b9e684bf4d92a26461a889efb34eeb3694459f448
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\MAINLINE_BOARD_6_20270101_r7_8.md | f8afe9be7e2889f07db57764f5a083d9c6e705b04a7c3f23608308990fb1c182
C03 | sha | T5\cl_mainline_registered_controls_20261220\REPORT_r3.md | b3bc8d8ca1b615be47a5ea5e871a4cf832ada9454cb5ee3049824f35e0566f12
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fitNODE_A\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C08 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C09 | sha | T5\cl965_heldout7b_apply_entry\exec\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C11 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\postlabel_analysis.py | 4a79d9cb9ebe474508bd9b13113bbf4d137db841f17c59b6f6395e1cce6309c2
C12 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\retain_r2.py | e8a5d8579900649a059c847a32b35d6cb93682d0ed9b454dcedc249ff0046d50
C13 | sha | WITHHELD_INPUTS/record_020 | 929808c663585b032291bf3984215f0e09f863c40cb115f08138394689d29b7c
C14 | sha | WITHHELD_INPUTS/record_001 | 16b2f00eb7d6065d5336187bb9d13becf9c6e7689a380175a9fd1fa46a74265c
C15 | sha | WITHHELD_INPUTS/record_003 | 764c8bc3b692c71fc9a70216c031b28ea2ddced5751075ace144c318f125b134
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C17 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C18 | sha | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 99aba69998f8237f10df7fe2fa059f3ce5e57e204dba579ffd846605359b0715
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\s06end_readback.txt | 4072e5bb9f05267a48ecdd56902d688e5227f46c4c1c9975016e1bc70c65e29e
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\a06end07_readback.txt | d5162b28638065b7a1bead44cd8c422d2adfe981b82279b1ea4f991064f39bc4
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\a06end08_readback.txt | b0680adef495a54eb07cc359b8229f683e2856facec8b188acdcf2f0e6eb11ca
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_mtr.py | a25d0f06ce256ef23069ec752168ee5f766b553e2796f1e9e554522fe799750f
C25 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\REGISTRATION_MTR_NUPLAN_FOUR_PREDICTIONS_20270101_r2.md | 3fca8cb5891d1457a07282af65668bb0fcf8fb91eef934e49062b52a87c5aa67
C26 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 2566e525fea340c2e40d15edd4802ee840f90ebc6e9e39a05e1e14377bfb7e0c
C27 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\menu_fields_j.py | 29bfaaef1c2b4bb186205f17c43f033e545ddd74e90d6ba48cb74e87d2116d02
C28 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\ICML_AUDIT_AND_NOVELTY_S45_r3_3.md | 9931fbabbc856534caa337156d52ebda16d49471eaa663842e28117581f9c35f
C29 | sha | T5\novelty_crossref_20261226\INDEX_CROSSREF_20261226.md | 558fcaa7298a63c85466a0970ac960a9f8f25b1d3ec44376c7b3ffec39fc577e
C30 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\switching_check.py | 0e2ef9ad9420e42d6649185cbf56295985c65c147a39f169c5c05aeae4f920f2
C31 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\switching_check.txt | f471634e447ab8e8de089edcefbcbe47f23cd0012addf99d403ff5f844804044
C32 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\sections.py | a667971f30ae4d3358640b7393b736802bc1c737402c3e2841ac11ec0ed50c44
C33 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C34 | sha | T5\cl_mainline_operations_20261222\WF7B_JOINT_SCOPE_20261222_r3.md | cad1b8dc8b11f4f572ae22c510b63c23d4ced43f4f868c371a479abe51513464
C35 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\cal2.py | 256f509c1967742ffed7526c421146b25d7321b9e65ade997c888b3e839749c1
N01 | nocode | Owner-only discussion, no launch, registration, authorization, or dispatch. Private recommendations for paper framing.
N02 | nocode | Conditional algebra, contrived payoff tables, point thresholds and interpretations. No inferred effect sizes for unobserved menu components.
N03 | nocode | Project ledgers, reviewer dispatch and published source texts consulted for prior scope as linked in prose. No priority claim.
```
