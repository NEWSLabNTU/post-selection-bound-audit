# 换出、换入与只删能解释多少 S 的收益

Tier 1 - 本文供负责人内部讨论。误读会改变论文对选择器的解释，可由原登记、留存结构和旧汇总纠正。[N01]
Action: none

**结论。** 保留五个模型、两个数据集的原有主比较。在有完整证据的格上，用这一拆分回答第三项审计里的追问。原生菜单和校准菜单分开。AutoBot 留出本轮止于存量，无新增留出读数。当前结果还不能决定换出和换入谁更重要。[N01][C14]

## 一　哪些差已经量到

AutoBot、Wayformer 的 nuPlan 留出均有 S 胜过自身同窗均匀替换的证据。两者共用录制，各用自己的门。θ3 衡量 G_direct 选中的替换相对同一换出位均匀补入的差，θ4 把参照换成只删这个位置。AutoBot 两个点值为负，两种带均含零。Wayformer 两个点值为正，两带均在零以上。按冻结读法写“结论依赖模型”。这没有检验模型间的差，更没有替 S 测过换入。[C12][C13][C14]

H_cv 选择所补对象的对比在其门下为正，G_direct 未分出，不等于两策略有显著差异。删除项的点值在审查方列出的策略里都不为正，未包括 S 自己选择的删除。两种删除分布不能互代。H_cv 的 1.959 是相对该槽随机补入的 F_excess，2.348 才是相对单删的 F，单位均为 mm。[N01][N02]

**已有 WOMD 点值的换写。** 在每格本身的可替换场景上，原生首选轨迹 ADE 改善，单位 mm。沿用 S 的动作与门，未开门贡献零。每窗三颗等权，窗等权。相对于本窗全部合法替换的均匀平均 A，先固定 S 换出的对象，得行均值 R，再恢复 S 的整对选择 P。[C15][C16][C17]

| 模型 | 场景 | A | R | P | R−A | P−R | P−A | 先定换出所占份额 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AutoBot | 4,972 | −1.511 | 12.707 | 21.784 | 14.218 | 9.077 | 23.295 | 61.0% [C15][C31] |
| NDPNet | 3,247 | −0.899 | −0.030 | 1.117 | 0.868 | 1.148 | 2.016 | 43.1% [C15][C31] |

以原输出第 315–317、435–437 行未取整点值相减，每格都和全窗口径乘回窗数的结果相符。NDPNet 第一步减轻了均匀替换的损失，做到这一步仍比原生差 0.030 mm。不能把 0.868 mm 当成对原生的改善。两格分母、槽位和外部候选数不同。份额按这一顺序分配，尚无份额差的配对带。[C15][C30][C31][C46][C47][C48][C49]

原表的 20,000 次场景重抽里，AutoBot 的 P 下端高于 R 上端，R 下端也高于 A 上端。对任意一笔，原边际分位数各留约 2.5% 的尾部，即使两个坏尾部不重叠，也至多约 5% 的抽次落在保证之外。这支持两步各自的方向。它不给两步差的正式区间，也不给它们的相对大小排序。NDPNet 两组相邻带都重叠，此法无法判两步的方向。[C15][C17][C31][N03]

## 二　怎样分清三种问题

同一窗、同一颗、同一起点，S 的门不动。P 是所选单换的收益。R 固定所选换出槽位，C 固定所选换入对象，在另一维均匀平均。C 在这里是列均值。D 是只删所选槽位的收益，D̄ 是所有可删槽位的删除收益均值。未出手各项归零。均匀包含原选动作，不含不动和删除。按原规矩在窗内算完再合并。nuPlan 沿用窗到录制、录制到车日、车日等权和原有配对。WOMD 用格内同场景配对。两种不确定性口径不同。[C12][C13][C16][C17][N02]

**相对不换，收益怎样形成。** P = D + (R−D) + (P−R)。依次是只删、用随机对象补回、用 S 选的对象代替随机补入。P−R 对应 S 上的 F_excess 构造，P−D 对应 F。正的补入效果可以仅仅修复删后损失。检验“只删就够”要直接看 P−D。[C12][N03]

**相对同窗均匀，S 选的槽位为什么好。** 由同一组数可得下式。[N03]

> R−A = (D−D̄) + [(R−D)−(A−D̄)]。[N03]

第一项问删该槽是否比随机删更有利。第二项问在该位置随机补入的好处，是否超出随机位置的平均补入好处。D 为负与 D−D̄ 为正可以同时成立。若缺同一起点的删除分，保留整体 R−A，两个细项留空。[N03]

**相对同窗均匀，保留哪一侧更有用。** 直接比较 R−C，并列配对剩余项 J = P−R−C+A。两条顺序给出 P−A = (R−A)+(P−R) = (C−A)+(P−C)。先定换出的两笔相差 R−C−J，反过来按“换出贡献减换入贡献”算是 R−C+J。只有 R−C 大于 |J| 时，两种顺序都给换出更大的份额。反向同理。这个代数条件可用于读点值，统计主张要从同批配对差判断。J 描述选中格子偏离行列相加的程度，不识别对象因果重要性。[N03][C30][C31]

**手例。** 两张表的第一行都是 (3,1)，第二行分别为 (−6,2)、(2,−6)。选左上角，P、R、A 都是 3、2、0，所有候选的收益分布也相同。固定换入的 C 却从 −1.5 变成 2.5，R−C 从正变负。即便均匀对照和全部加减恒等式通过，行内候选错序仍会改变答案。应沿原有动作表的窗键、原槽位和候选身份对应，不能仅靠汇总相等判断顺序正确。[C30][C31][N03]

## 三　最有论文价值的读法

保留 S 的门，按窗计算 H出 = 最大行均值、H入 = 最大列均值。两者均强制在开门窗替换，不能给其中一边额外放弃权。若 P 的均值分别可靠地超过这两个均值，即使事后挑出最好的一侧、另一侧均匀抽，该固定单侧策略仍追不上 S。若某上界较大，只说明这条解释尚未被排除。若要排除每窗自选保留哪一侧，需与逐窗两上界的较大值比较，前两笔不够。即便两笔都过，也不能单凭它们断言有正配对交互。[C12][N02][N03]

P 胜过两个单侧上界，也可能来自两边各自有效且彼此独立相加。例如四个格子分别为 (2,1)、(1,0)，选左上时 P 为 2，两个单侧上界都是 1.5，J 为零。[N03]

这项描述只回答给定出手窗的选择。S 对 CG(F0)、N6 的直接配对差仍决定是否胜过直接修正。已有分量和行列参照有项目内先例。这次新增的是在 S 自己的门上如何读这些量。保留补充 03 和 04 原问题，补充 04 的多未来选择臂有自己的门和动作，不能挪作 S 的落点。[C12][C13][C26][C27][C28][C29]

## 四　八个评估格的证据范围

下表按程序与交付记录判断可重算范围。说明“有字段”不等于这一轮已逐窗核对或已获准执行。原生在同一真实门上把 S 的动作放回原生候选。校准使用实际执行策略的校准起点，不能拿原生删除分接到校准替换上。[N01][N03]

| 数据与模型 | 原生菜单 | 校准菜单 |
|---|---|---|
| WOMD AutoBot | 旧评分含动作误差、偏移及 S 行。配原身份表可取列和删除。[C16][C18][C19] | 旧臂汇总不能恢复全菜单。[C16][C26] |
| WOMD NDPNet、DenseTNT | T1 在原域保留 S_action、门、D 和 R 动作误差，原生两项都有计算路径。后者沿用原保护。[C16] | 未据原生标量推算校准 ADE。[N03] |
| WOMD Wayformer | 早期菜单有误差，旧表没有 S 确切动作。缩减菜单的 pick 与全菜单的执行位置不同。[C14][C16][C27] | 机制输出中逐窗的 H 和几个策略损失无法替代整份评分。[C26][C27][C44][C45] |
| WOMD MTR | F 日志的原生菜单含删除和替换。F_statistics 给 S 选择，按替换子序映回。[C21][C25] | 三颗封存回执都有 F_gain，能支持替换部分，未见其中存校准单删分。[C20][C42][C43][C22][C23][C24] |
| nuPlan AutoBot 留出 | 7b 未写全菜单评分。后续 Q6 的七臂误差不够。[C01][C02][C03][C04][C05][C06][C07][C08] | 同一缺口。仅作存量核对。[N01] |
| nuPlan Wayformer 留出 | action_ade_mm 覆盖原生各动作，可对齐删除与替换。[C09][C10][C38][C39] | calibrated_R_top1_mm 仅含替换，能做六行，涉及删除的三行按现有格式缺失。整轴编号和替换序号须区分。[C09][C10] |
| nuPlan MTR 留出 | 原版写出原生各动作标量。[C11] | 原版对每个动作做平移后计分，设有统计模式。以最终实际封存为准，尚无本项真实读数。[C11][C40][C41][N01] |

边界情况有两种。只有一个外部候选时，P=R、C=A、J=0，换入端没有选择余地。另一个是仅有原生 ADE 时，残差 +1 和 −1 都给误差 1，同向平移 0.5 后的误差分别为 1.5 和 0.5。已存原生标量一般不能补校准单删。[C31][N03]

## 五　AutoBot 留出第一步

原登记结果在 cl999_ho7b_decision 下的 7b 正式 R2 私域。A1 原包为 private_ho7b_a1/common.npz 的 alpha、分组和顺序，以及 system_20261006.npz、system_20261007.npz、system_20261008.npz 内的 actions.S.acted 与 actions.S.ungated_row。后者是门前的整条动作行号，须和门一起用。逐动作分数不在这三件中。[C01][C02][C03][C04][C33][C34][C35]

Q6 写出的 WINDOW_ERRORS_MAIN.npz 每颗只存 S0、C-med、N6、S、S_2、S_3、S_5。无完整的槽位乘候选轴。不能用无标签轨迹顶替评分，也不能用登记表里的其他策略均值补齐。[C05][C06][C07][C08][C36][C37][N03]

**原岗现存核对。** 本人明确授权转原岗查文件名、表头。NODE_A 的回执 [private receipt] 和 [private receipt] 已由本会话复核。A1 中三颗系统包及权重包在场，另三份是 PUBLIC、driver_evidence、package。正式 R2 的 registered 和 supplementary 与已交汇总清单相符，在所查目录未见另存原生或校准的逐替换、逐删除评分。A1 字段按原读写程序确认，未解码封存数组。Q6 依据原结案凭据与序列化程序，未重开现存件。[C50][C51][C52][C53][C54][C55][C01][C03][C04][C05][C08][N01]

因此 AutoBot nuPlan 保留登记的同窗优势，拆分列按“未存”列缺。若以后确有同一批的另存完整评分，仍待获准的共用脚本交付及核回再判断。不因这项补充重读目标。[N01][N02]

**复算范围。** 本目录 native_check.py 只取两格 WOMD 既有汇总及手例；调用写在脚本文件头，输出在 native_check.txt，未做新重抽。外部方法咨询一次，接口返回 403，无答案。[C30][C31][C32]


## 材料与核对记录

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\REPORT_CL999F_APPLY_FORMAL_RUN.md | 81ff46cc8762f8fe03199aff9299feebbbe69e750f99c65ad51e438d3ca61f13
C02 | sha | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 13136af33eab9c2005087f5bbcc08b74c91e3bbf7e434b8988e1efd581b828b7
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\join_entry.COVERAGE_RECEIPT_CANDIDATE.py | 41673659348855d8de38ca2d8163356d43a6151aca23df337224f87b753bec70
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C05 | sha | T5\cl1330_hp_origin\ac2\scene.py | feab9ad2913ce5915a27b06993fb5bcd91fb299f12054dbbf458cb85db084477
C06 | sha | T5\cl1330_hp_origin\ac2\ho_label.py | 2858a84b03aa127899aa8ee63365c0897e27a824e37fbc05a322e8e2bc76fb1f
C07 | sha | T5\cl1330_hp_origin\ac2\q6.py | c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9
C08 | sha | T5\cl1330_keyan10\q6\station\Q6-CL1330-a01-resume\DONE.json | f3ae50829524a98cd90db0e0c3cfbb8f0d14ce7bbdb3ae801b09a83d321a218f
C09 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\retain_r2.py | e8a5d8579900649a059c847a32b35d6cb93682d0ed9b454dcedc249ff0046d50
C10 | sha | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\six_r2.py | 55c90a77fc40c3920b670b7c9a49da847bd6126cd75862193c4e50bad3695eb2
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_mtr.py | a25d0f06ce256ef23069ec752168ee5f766b553e2796f1e9e554522fe799750f
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fitNODE_A\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C13 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C14 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\MAINLINE_BOARD_6_20270101_r7_8.md | f8afe9be7e2889f07db57764f5a083d9c6e705b04a7c3f23608308990fb1c182
C15 | sha | T5\cl1329_keyan11\b2_1226\look_item4_03_done.txt | 99aba69998f8237f10df7fe2fa059f3ce5e57e204dba579ffd846605359b0715
C16 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C17 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C18 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\preflight.py | 91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f
C19 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\scoring.py | 2b121c92a1979045b66646522fa6f2170fd6d62a777d334ac5ed7e196c850ea3
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\s06end_readback.txt | 4072e5bb9f05267a48ecdd56902d688e5227f46c4c1c9975016e1bc70c65e29e
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\a06end07_readback.txt | d5162b28638065b7a1bead44cd8c422d2adfe981b82279b1ea4f991064f39bc4
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\a06end08_readback.txt | b0680adef495a54eb07cc359b8229f683e2856facec8b188acdcf2f0e6eb11ca
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C26 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 2566e525fea340c2e40d15edd4802ee840f90ebc6e9e39a05e1e14377bfb7e0c
C27 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\menu_fields_j.py | 29bfaaef1c2b4bb186205f17c43f033e545ddd74e90d6ba48cb74e87d2116d02
C28 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C29 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C30 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\native_check.py | 600be89553f466902983c82e574e14368b03cb87efe3d0679385d4d58ab3c45f
C31 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\native_check.txt | 1723377ecf8a45b24e24634c55c6eb1714904215bc4ed8e68d57eb3cc1fba475
C32 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\receipt.json | b5e42dcab659b2f3305bb06126e040177c9b2f8e401b409f865c3d012899bf6f
C33 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 105 | contains "sealed_alpha = np.asarray(common['alpha'], dtype=np.float64)"
C34 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 215 | contains "j = int(S['ungated_row'][e])"
C35 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\join_entry.COVERAGE_RECEIPT_CANDIDATE.py | 500 | contains "receipt = seal_registered(priv, outputs, HOOKS['partial_write_after'])"
C36 | line | T5\cl1330_hp_origin\ac2\scene.py | 10 | contains "ARMS = ('S0','C-med','N6','S','S_2','S_3','S_5')"
C37 | line | T5\cl1330_hp_origin\ac2\provider.py | 38 | contains "data=serialize(loss,n)"
C38 | line | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\retain_r2.py | 50 | contains "shape=((n,3),(r,),(),(len(ARMS),4))[g]"
C39 | line | T5\cl1331_wf_nuplan_NODE_B\primary_29a\score_31h\release_31h\six_r2.py | 77 | contains "r_c = 1000.0*np.linalg.norm(cm + (raw[start:] - native) - y, axis=-1).sum(-1)/30"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_mtr.py | 313 | contains "out[4, i] = ade(Y - corr, y)"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_mtr.py | 573 | contains "files[rel] = priv.arrays(rel, dict(offsets=offsets, scalars=scalars, scalar_names=np.array(SCALARS), **fields))"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | 66 | contains "parts.append(cl259_core.window_realized(Y, int(np.flatnonzero(kind == C.A_S0)[0]), kind == C.A_REP, (E[i] - shift[i])[None])[0])"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 199 | contains "return head,dict({k:t[k] for k in t},S_choice=z.fit.s_choice,Sdonor_choice=z.fit.donor_choice)"
C44 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\menu_fields_j.py | 59 | contains "first=first,second=second,hit=int(executed in keys),closed=int(alt==0),pick=alt)"
C45 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 391 | contains "scalar['loss_mm']={k:float(t) for k,t in v.loss.items()}"
C46 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 167 | contains "io_c=float(g[p]), io_o=float(np.mean(g[same_out])), io_a=float(g.mean()))"
C47 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\native_check.txt | 7 | contains "NDPNet 3247 native only. P R A 1.1174208766128393 -0.030450306773930624 -0.8985287980023894"
C48 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 350 | contains "same = np.array([q for q, j in enumerate(R) if acts[j][1] == acts[srow][1]])"
C49 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 230 | contains "need(acts[0][0] == 'S0' and all(a[0] == 'D' for a in acts[1:1 + n]), 'T1 action kinds')"
C50 | line | WITHHELD_INPUTS/record_018 | 4 | contains "private_ho7b_a1 matched common.npz system_20261006.npz system_20261007.npz system_20261008.npz"
C51 | line | WITHHELD_INPUTS/record_018 | 5 | contains "registered matched action_rates.json b1_adjusted.json b1_cells.json b2_auc.json b3_marginal.json contrasts_theta.json coverage.json difficulty.json displacement_v11.json m2_diagnostics.json matching_rates.json o10.json o11_totals.json o16.json o18_joint.json o18_marginal.json o3_pairs.json o3_selection.json policy.json q9.json speed.json theta_descriptors.json"
C52 | line | WITHHELD_INPUTS/record_018 | 6 | contains "supplementary matched a.json b.json c.json"
C53 | line | WITHHELD_INPUTS/record_019 | 1 | contains "PUBLIC.json present"
C54 | line | WITHHELD_INPUTS/record_019 | 2 | contains "driver_evidence.json present"
C55 | line | WITHHELD_INPUTS/record_019 | 3 | contains "package.json present"
N01 | nocode | Owner-only discussion. Direct request and reply on original-role inventory only. No dispatch of research or approval of access to true labels.
N02 | nocode | User-supplied review and Drive 17:11 note. Read as reviewer statements. Not a re-analysis of AutoBot nuPlan scores.
N03 | nocode | Conditional mathematical identities, finite examples, assumptions and suggested interpretations only. Not observed effects.
```
