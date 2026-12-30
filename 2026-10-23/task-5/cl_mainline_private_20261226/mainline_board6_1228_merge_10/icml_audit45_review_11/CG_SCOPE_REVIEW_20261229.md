# nuPlan 留出补入两条整段修正的审阅意见

Tier 1 - 供负责人决定口径。读法如需更正可另补，原登记和原封存结果不改。〔[N01]〕
Action: none

## 一　建议签署的范围

我赞成 MTR 口径页、CG 补页和 Wayformer 的一次性例外。MTR 第五节那对多未来策略也值得做。主终点 N6 减 C-med 与关键次要终点 S 减 N6 沿原登记。两格各加的比较只作描述。AutoBot 留出维持原比较，三格共享录制。〔[C01][C04][C05][C16][C18][C100][C134][N01]〕

**论文问换对象能否胜过带门的整段修正，按 S 减 CG(F0) 回答。** CG_S 只回答沿用 S 已选参数时换成直接修正会怎样。若只胜 CG_S，不能说胜过独立选参的直接修正。若只胜 CG(F0)，只写胜过这条独立调参的策略。即使都领先，也不得外推为胜过整族修正或在另一批独立场景复现。此限定针对补页第四节的判读。〔[C101][C100][C124][C18][C89][N01]〕

两格均以全体合格窗、原录制和车日权重比较三秒首选轨迹误差。无合法替换，两臂都回到 C-med。缺臂记缺。两种名义带都在零的同侧才按这一侧描述，否则写没有分出。不得用点值判赢或把名义带写成显著性检验。〔[C21][C77][C104][C105][C119][C128][C134][N01]〕

## 二　同参为何仍会反向

设直接修正位移 a = −λe，S 的最佳合法位移为 d，距离取逐帧欧氏长度的平均。记 b 为 a 的长度，q 为 d 到 a 的距离。在可换、可评分的同一窗，S 的分数为 b−q，CG_S 为 b，两者严格超过 S 原数值门槛才出手。因此 S 出手蕴含 CG_S 出手，反向不成立。〔[C100][C116][C117][C118][C120][C123][C143][N01]〕

同窗 S 减 CG_S 恰等于两部分之和。双方都动时是直接修正的误差减 S 的误差。仅 CG_S 动时是直接修正的误差减 C-med 的误差。其余窗贡献为零。前者绝对值不超过 q，后者不超过 b。只报合计就不能区分是换得好还是恰好少做了有害的修正。〔[C21][C150][C151][C166][N01]〕

合成手例中，沿同一轴拟走 10 毫米，唯一替换只能走 3 毫米，门槛 6 毫米。S 不动，CG_S 走 10 毫米。目标在原点时 S 领先 10 毫米，目标在修正落点时 S 落后 10 毫米。另一个同窗损失例里，S 减独立修正为负，S 减同参修正却为正。均为手例。〔[C150][C161][C162][C163][C168][N01]〕

## 三　程序验收最容易漏掉的两件事

- **不能复制 S 的开关。** 若 CG_S 照抄 S 的出手标记，单查包含关系和精准命中的正例仍会通过。上例必须看到 CG_S 单独出手。另查分数等于门槛时关门，无合法替换时两臂都关。〔[C125][C150][C151][C168][N01]〕
- **等式不能独立认列。** F1 = (S − CG) + F2 − F3。若首差和 F3 同时误接 CG_S，错误会相消。验收应用两条修正输出不同的样例，独立核每个比较所用的原臂、参数来源和误差。限制 κ 为零之后再选参，应与独立 CG(F0) 核齐。不能把多未来胜者的 κ 强改成零。〔[C24][C25][C26][C115][C126][C132][C142][C150][C164][C169][N01]〕

## 四　冻结与实际授权分开

**MTR。** 在留出输入前封好拟合和规则。比较时保留原开发五折的排除关系和数值阈值，不在留出重取分位数。两套多未来方案各自重选，分档冲突不写谁胜。证书账沿正式账冻结位移。新的一对来不及则整对记未做，CG(F0) 若未齐由负责人决定等或舍，若舍则连同 F3 和主对照差记缺。第七节按本人实际知情登记，次序、装批和精度查因与开发正式评分分列。〔[C01][C19][C20][C22][C27][C28][C69][C127][C128][C129][C135][C136][C140][C141][N01]〕

**Wayformer。** 原末页已记构建启动并封口。只给这两条臂及相应比较破例，如实登记构建、套用、追加和首次评分的先后。拟合首份成功锁不动。原取件入口逐颗只取一次，未证能在原权限内构造的量先列缺，不重开。新拟合先由统筹报入口、输入与估时，等负责人另批。原主件先保存，新标量留存与新比较的带须在后续许可中明确，原随机流不动。〔[C102][C103][C105][C106][C107][C108][C109][C110][C111][C121][C122][C133][C138][C139][C145][N01]〕

性质 50② 按补全的输入复验并保存早先结果。压缩率搭另已获准的搬账步骤量取，按卷核实际余量，删除另批。这里没有批准开发判定、真实拟合、构建、前向、评分、接标签、取封存件或删除。〔[C02][C50][C51][C57][C91][C137][N01]〕

## 五　核对范围和证据

**第零步。** 三份正文和各自对应回执按摘要核符。首个自用脚本误取 CG 旧稿无编号的回执。旧脚本及输出仅作首次失败记录，诊断和差异保留。修正版按正文摘要唯一匹配，CG 使用第三份回执，判据未变。〔[C01][C02][C100][C154][C155][C156][C157][C158][C159][C160][C172]〕

**验算。** 本机以 python -B -u 运行 cg_pair.py，使用标准库，确定性手例及 22500 种两帧同轴合成组合，检查包含、分账、上界及命中时相等，合计 20 项检查。脚本与原输出见同目录和 records 子目录。本次没有实测模型、现场或运行时长。〔[C150][C151][C165][C166][C167][N02]〕

**前提与背景。** 第七版总表是背景。MTR 参照实现生成位移，既有两版接入程序列出参与评分的臂。Wayformer 套用入口、映射与误差差值的消费程序只用来确认接口边界。这些源文件不能证明实际已部署、已取件或已产生新增结果。〔[C07][C29][C31][C109][C111][C112][C113][C114][C117][C130][C131][C144][N02]〕

**本次工具记录。** 本会话第 38744 至 39062 行扫描见 scan85.py 和 records/scan85.txt。词法扫描只覆盖工具输入。辅助函数调用按本机原文阅读、版本绑定、合成验算和同目录记录归类。截点以后补读上述记录和上次审阅格式，生成本意见并核文证。若有转达，以独立的会话回执为准。〔[C152][C153][C170][C171][N02]〕

SUPERSEDED-OK intake.py 保留初次误配回执的自查脚本，建议依据修正版。〔[C154][C159]〕
SUPERSEDED-OK intake.txt 保留误配旧回执的首次输出，建议依据修正版。〔[C155][C160]〕

```claims
C01 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C02 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md | 2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5
C04 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C05 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C07 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C08 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C16 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 199 | contains "Keep primary N6 minus C-med, key secondary S minus N6"
C18 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 71 | contains "count as one shared sample"
C19 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 407 | contains "including partial or indirect knowledge"
C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 66 | contains "之后才可读留出输入"
C21 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "合格车日等权"
C22 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 224 | contains "留出集不重取门槛分位数"
C24 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 67 | contains "修正臂就是 CG(F0)"
C25 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 79 | contains "修正臂 − CG(F0)"
C26 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 65 | contains "用内折真实未来上的效用"
C27 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 48 | contains "K′ = K 加上 f"
C28 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 183 | contains "两份都报，不写谁胜"
C29 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 41 | contains "TRAJECTORY_ARMS = ('S0', 'C-med', 'N6', 'n6u', 'M1', 'M2', 'N6-1se')"
C31 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 370 | contains "for arm in (*j2.TRAJECTORY_ARMS"
C50 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\verify_scope.py | d47ce3abc720ef66c9beec0a99158993bbffd7d7d1031d9d9b78462c792733b9
C51 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 91b95399c6c5fa5909644703fde690ed537bd75c69b58c6016dfff6ec5e2f70e
C57 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 54 | contains "520.07910413"
C69 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 122 | contains "fit each on MTR's development data, freeze before held-out inputs"
C77 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 201 | contains "neither confidence intervals nor significance tests"
C89 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 111 | contains "只比策略，不谈信息"
C91 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 42 | contains "obs 0.0913 expected 0.0913"
C100 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C101 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 3 | contains "主对照换成带门的整段修正"
C102 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 20 | contains "每颗每窗的 C-med、N6、N6 去门、S、M1、M2 各留"
C103 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 15 | contains "仅在接标签批准明确替代原范围第八项中的长期标量限制后执行"
C104 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 53 | contains "所有带均为描述性名义 98.75%"
C105 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 55 | contains "绝不消耗或更改原主件及共同出手分析的随机流"
C106 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 3 | contains "构建已启动"
C107 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 33 | contains "本页登记后，本格不再新增分析项"
C108 | line | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | 48 | contains "三颗原盲拟合物到正式套用时才在受托环境内各取一次"
C109 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\verify22\apply_session.py | 135 | contains "take_once=self.fits.pop(seed)"
C110 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\verify22\apply_session.py | 138 | contains "blob=take_once(**query)"
C111 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\verify22\apply_session.py | 154 | contains "ack=sink.stage_pair(pair,private,displacement)"
C112 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\adapter.py | 90 | contains "arms = {k:k for k in ('S0','C-med','N6','M1','M2')}"
C113 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\adapter.py | 91 | contains "arms['S'] = 'b:%d'%b if act else 'C-med'"
C114 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\postlabel_analysis.py | 94 | contains "contribution = arm_loss(row, entry, baseline) - arm_loss(row, entry, treatment)"
C115 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | 121 | contains "c['lam'], -c['alpha'], c['rate'], c['grid']"
C116 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | 133 | contains "sc = W.gate_score(p)"
C117 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\check_dev_chain.py | 115 | contains "gain = size_of(ebar) - size_of(Y[swaps] - Y[0] + ebar)"
C118 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\check_dev_chain.py | 117 | contains "gain[j] > h['s.tau'][0]"
C119 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\check_dev_chain.py | 84 | contains "if not x['L']:"
C120 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 150 | contains "独立重拟 F0 岭及 α、λ、τ"
C121 | line | T5\cl1330_keyan10\wf\approval22\service_pc01\FIT_TIMING.md | 15 | contains "逐颗只取一次不可变交接字节"
C122 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 11 | contains "按原序先生成并私存登记主件"
C123 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | 134 | contains "Q.corr_gain(R, p), sc, tau"
C124 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 60 | contains "若为正"
C125 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 68 | contains "S 出手的窗，CG_S 都出手"
C126 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 71 | contains "CG 误接成 CG_S"
C127 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 45 | contains "照搬正式账冻结的位移"
C128 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 46 | contains "不拿 N6、M1、C-med 顶替"
C129 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 41 | contains "201 份与 101 份两套动作都冻"
C130 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\check_dev_chain.py | 119 | contains "o['C_med'] + Y[swaps[j]] - Y[0]"
C131 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 18 | contains "保持 C + (V − P) 的运算顺序"
C132 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 233 | contains "动作、出手标记、增益都逐位相同"
C133 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 56 | contains "要负责人单批"
C134 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 43 | contains "都是描述量"
C135 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 66 | contains "不等它"
C136 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 88 | contains "MTR nuPlan 开发集的任何评分"
C137 | line | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md | 46 | contains "删除副本属于永久删除"
C138 | line | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | 19 | contains "不新增两项配对区间"
C139 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 9 | contains "不增加前向、训练、调参"
C140 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 223 | contains "合并五折留出贡献"
C141 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 222 | contains "训练折 j ≠ k 的残差行"
C142 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 83 | contains "F1 =（S − CG(F0)）+ I"
C143 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\check_dev_chain.py | 112 | contains "ebar = h['s.lam'][0] * ridge('s')"
C144 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\postlabel_analysis.py | 20 | contains "PRIMARY_AND_INCREMENT"
C145 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 22 | contains "按标签同级防护"
C150 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\cg_pair.py | e183102a8cf3e665b2a63e1b2ca4dff4520e07f0c544469fcdfe576e30d39af0
C151 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | e9d288eba0dbb25c65b43cbd6a48d1840c58e60e5fed6576b87c034927b8a002
C152 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\scan85.py | ff8e99b6e90ac386c0b9f3dd234b1ad9e10131d11fe7f2f318bde393a2a8c455
C153 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\scan85.txt | 78982df6faae96da914eb7bc7bebc2f2890681649c8955f466ae98ce9d94249c
C154 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\intake.py | 5147e4e2b9c6d8e7e19417625770889324dc64ae1c62cf9bdfbaf3c25e1ba172
C155 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\intake.txt | a59f366afd5fb0e37231d9b282fdc15d14944bd62cafdd53ac78f5e6468527dd
C156 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\receipt_inventory.py | 9dd5d52cc697c51f380e210b1a6b48eec55e8724161aeec1e5c8b8d3fc7fd052
C157 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\receipt_inventory.txt | 37c3c67c0307ca51e075e4f8cf4e9ac2378cb21a6bc4c7cb62dade497e89463b
C158 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\intake_cause.diff | 73f630494851f656297fe1e28534e6abeead684ea5456dd8867349028dd307fe
C159 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\intake_by_digest.py | 71bb1d1f9f9f466fbaf45424f4f9171a620a60e7f7f2fc47da324411eeb14bd9
C160 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\intake_by_digest.txt | 8832cd9fb970d55329d1311f354aee52475223bdbc502c8cb7a9c4a407e9155c
C161 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | 4 | contains "observed 10 expected 10"
C162 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | 5 | contains "observed -10 expected -10"
C163 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | 12 | contains "(-2, 3)"
C164 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | 16 | contains "dual wrong substitution still cancels observed 2 expected 2"
C165 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | 20 | contains "22500 expected 22500"
C166 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | 21 | contains "observed [0, 0, 0, 0]"
C167 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | 22 | contains "checks 20 expected 20"
C168 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | 3 | contains "observed (False, True, 0, 10)"
C169 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\cg_pair.txt | 19 | contains "kappa selection"
C170 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\scan85.txt | 3 | contains "38744 39062"
C171 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\scan85.txt | 52 | contains "hits []"
C172 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_11\records\receipt_inventory.txt | 12 | contains "CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt"
N01 | nocode | 科学意见、代数推演及解释范围。本人作签署与授权决定。
N02 | nocode | 本次本机工具、扫描边界和未覆盖项。
```
