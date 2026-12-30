# MTR nuPlan 留出口径页审阅意见

Tier 1 - 这份意见若有误，可在负责人签署或放行前另行更正。〔[N01]〕
Action: none

2026 年 12 月 29 日，主线总表（二），research-core 与 research-analysis，CL635，核对纪律 v4，文证 v6。本件供负责人讨论，未签发运行入口。〔[C03][C59][N01]〕

## 一　建议与科学范围

**第一至四节及第六节可以签。第五节建议做，签字时写清 CG(F0) 的来源。** 其他前件齐时不等这项。第七节需本人按签字当时确认。〔[C01][C04][C19][N01]〕

12 月 3 日签字所定的主终点 N6 减 C-med、关键次要终点 S 减 N6、描述量 S 减 C-med 不改。三颗正式开发原生误差确定 Δ，任何正式或证书策略增益计算前锁定。原登记的两种带和对照语句仍按原范围使用。〔[C04][C05][C16][C17][C77][C83]〕

保留第六节开标签前的条件。上位文件还有更早的时点，开发拟合、参数选择和数值门槛须在首次读留出输入前冻结，实际动作待有账后生成并在标签接入前封存。构建、前向及接标签分别另批，开发 08 的判定、评分也分别另批。〔[C01][C09][C20][C22][C69][C76][C82]〕

## 二　第五节怎样写才算得出来

Q 表示新选择臂，R 表示逐帧几何中位数修正。J 是三秒首选 ADE，差值正号有利于先写的策略。各臂按同一规则获得模拟未来，独立选参，实际选中的未来分布可以不同。〔[C06][C26][C84]〕

| 描述量 | 配对算式 | 能回答的问题 | 依据 |
|---|---|---|---|
| F1 | J(R) − J(Q) | 留出上这对具体策略谁的误差更低 | [C62] |
| F2 | J(S) − J(Q) | 选择侧相对原 S 增加了多少收益 | [C63] |
| 补充 04 的 F3 | J(CG(F0)) − J(R) | 修正侧相对单点整段修正增加了多少收益 | [C24][C25] |

**缺的是第三行的参照。** 当前终拟合交接列了 C-med、N6、S。原评分程序列出 S0、C-med、N6、n6u、M1、M2、N6-1se，新程序沿用并另加 S。M1 沿用 N6 的门和步长。WOMD 附录列有 CG，不能据此推定 nuPlan 留出已有它。〔[C11][C23][C29][C30][C31][C79][C80][C51]〕

建议在 R 已遍历的 κ=0 候选中用开发折外效用独立择优，冻结这条单点策略的原参数和门槛，随同次接入计分。直接把 R 胜出的 κ 改成 0 而保留其余选参，可能得到另一条策略。若这项未就绪，F3 记缺；保留已验收的 F1 和 F2，不以 N6、M1 或 C-med 代填。新臂中任何一条不能及时冻结或未通过验收，整对记未做。〔[C01][C24][C25][C26][C54][N01]〕

开发调参按整车日分折。验证折不得进入先验、校准或供窗，供窗自己的折外预测也须排除自身折。终拟合才使用全部开发集的可替换供窗，速度最近 201 份。与第三节按误差名次重选的供体分开，后者不得参与决策。〔[C01][C22][C27][C45][C66][C67][C90][N01]〕

建议报告全体合格窗，弃权和无合法替换相对校准增量记零，按窗、录制、车日、三颗沿 nuPlan 原权重配对。必需评分缺失单列。点差用于描述，保留分母与三颗各自读数；不直接套 WOMD 场景重抽。补充 04 原有份数敏感性对胜负措辞的限制不因迁移而消失。〔[C01][C08][C21][C28][C66][C75][C77][N01]〕

论文回答的是在这批录制上允许两侧使用多份模拟未来后，比较结果如何。F2 增益若被 R 追平，不能把改进全归给换对象。F1 有利也只支持这两条策略的比较，不证明选择器已最优或菜单有先验外信息。AutoBot 用过同批留出录制，MTR 属于看本模型留出结果前确定的追加描述，不能多算一批独立样本。〔[C07][C18][C25][C62][C63][C89][N01]〕

## 三　第七节的时点

第七版总表第 1 节已有 AutoBot nuPlan 留出与五个 WOMD 首读。台账摘记载有 Wayformer nuPlan 开发的正式读取，三颗盲拟合回执不能证明本人已看过全部结果。台北 12 月 29 日 12 时 52 分统筹记录显示 Wayformer 留出和 MTR 开发真实评分尚待对应手续。MTR 次序、装批、精度查因及模拟演练应单独说明。〔[C07][C10][C15][C40][C41][C64]〕

建议保留预填五项，末项写清“未知的是 MTR nuPlan 开发集真实标签评分，已知无标签查因”。本人若有部分或间接知情，按真实情况更正。此处不回填 12 月 3 日的声明。〔[C01][C04][C09][C19][C81][N01]〕

## 四　口径、合成手例和空间

- 第三节的速度用 F0 第 21 列。正式策略的选择、门槛、支持及位移固定，证书用自身预测。N6 菜单参考点单列，取正式起点及正式原生首选。证书留出范围依本次决定，不能只靠开发装批条文推定。〔[C01][C12][C32][C33][C34][C39][C47][C73][C74]〕
- 供体重选比值在三颗都有供体的可换窗上作同支持比较。全体口径的结构零与缺供体分开。两份源码的抽样流起点相符，取池等价留给同输入对照，不据此宣告程序验收。〔[C01][C45][C46][C67][C68][C86][C87]〕
- 性质 50② 强制出手。两组各 201 个点，只有横组的局部选择与共用选择不同。打分为 0，形状按两组等权得到 0.0912934716。把共用误差换成本组则形状归零。保留原失败和原目标，按完整输入验同一性质。原程序其他输入的输出与本次手例不能混作一次验收。〔[C02][C42][C49][C52][C53][C91][C93]〕
- 六账未压缩正文估计 466392012930 字节，比两卷旧快照多 105373567106 字节。另加每套随件及临时预留后约 520 GB，未计逐卷安全余量。08 先占后释放不能重复计入。压缩率可搭已另批的搬账量取。回收开发副本后的总量是估算，各卷放置和原件完整性仍要核实。删除另批。〔[C02][C10][C14][C44][C55][C56][C57][C58][C85][N01]〕

## 五　核对范围

第零步先核两份交付的相邻回执、末行和摘要。前提为签字与注册对应条文、12 月 25 日决定、统筹主线表、终拟合和接标签源码相关段落。旧三策与可选新增项分别核对，所有权与资格仍归原岗。〔[C03][C04][C05][C08][C09][C10][C11][C12][C13][C35][C36][C37][C38][C48][C65][C70][C71][C72]〕

本机工具 verify_scope.py 与 records/verify_scope.txt 对应完整输入、反例和容量算术。独立计算采用逐点距离和解析式，两次结果吻合。早期盲拟合及计时交接仅作背景。未核全部部署或真实取池，未接站、读原账或真实标签、重训或删除。〔[C41][C43][C50][C51][C93][N02]〕

本会话扫描从 38420 至 38666 行，33 条工具输入。唯一词法命中是查询跨会话工具说明。辅助函数另含本机文件读取和新稿写入，统筹线程限行政状态。扫描不覆盖截点后的本稿生成、文证及后续沟通。〔[C59][C60][C61][N02]〕

SUPERSEDED-OK PRIMARY_STATUS_29M_r4.md 限定为台北 12 时 52 分的状态快照。〔[C10]〕
SUPERSEDED-OK HANDOFF_29J_B3_CLOCK.md 为原 50② 输入不符的历史记录。〔[C42]〕

```claims
C01 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C02 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md | 2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5
C03 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\intake.txt | 3b0760c4e6f5a1184d3fca939996246e9d6e5ed7ecea05d49593e2d611c4edfe
C04 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C05 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C07 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C08 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29M_r4.md | fb994603e3e911a436180c41ae14961eed08ecfa5bfcb4c74a088a36c4c6c68e
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_fit_29m\HANDOFF_MTR_FIT_29M_r2.md | 31bc01c0a3d71969f6fd83881c215805537a96c952f2f08257c1bde1612f55a1
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\HANDOFF_JOIN3_r2.md | c5d526550d352789aebb02a11d8ad0872990096c9e7bd953bfe3020bf3bf7de1
C13 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ledger_locations_aux28.txt | 25f5ee7b09fed74ff846486928fad45d8a6aeb369e6c71692da6b3e8268748d3
C16 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 199 | contains "Keep primary N6 minus C-med, key secondary S minus N6"
C17 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 167 | contains "before computing or seeing any formal or certificate policy gain"
C18 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 71 | contains "count as one shared sample"
C19 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 407 | contains "including partial or indirect knowledge"
C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 66 | contains "之后才可读留出输入"
C21 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "合格车日等权"
C22 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 224 | contains "留出集不重取门槛分位数"
C23 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 121 | contains "M1 固定 N6 的出手窗口和步长"
C24 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 67 | contains "修正臂就是 CG(F0)"
C25 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 79 | contains "修正臂 − CG(F0)"
C26 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 65 | contains "用内折真实未来上的效用"
C27 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 48 | contains "K′ = K 加上 f"
C28 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 183 | contains "两份都报，不写谁胜"
C29 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 41 | contains "TRAJECTORY_ARMS = ('S0', 'C-med', 'N6', 'n6u', 'M1', 'M2', 'N6-1se')"
C30 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | 249 | contains "arms = {name: ade(value, y)"
C31 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 370 | contains "for arm in (*j2.TRAJECTORY_ARMS"
C32 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 186 | contains "moved = t[row].astype(np.float64) - shift"
C33 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 204 | contains "base-j2.ade(raw[j]-(P-start), y)"
C34 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 87 | contains "They are decided at the 7b step"
C35 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 8 | contains "同意"
C36 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 3 | contains "不一致就停，不自行取交集"
C37 | line | T5\cl_mainline_owner_20261225\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt | 10 | contains "留"
C38 | line | T5\cl1345_ndp_t1_cl176_coordinator_20261225\OWNER_MTR_NUPLAN_FOUR_ITEMS_20261225.txt | 3 | contains "我同意照新写法"
C39 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 366 | contains "Held-out certificate scope decided there"
C40 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\ledger_locations_aux28.txt | 10 | contains "Wayformer nuPlan D2-B 正式读取"
C41 | line | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 21 | contains "本次无法据此判断留出集收益"
C42 | line | T5\cl_supp04_paired_futures_20261229\HANDOFF_29J_B3_CLOCK.md | 20 | contains "50(ii) remains failed and on hold"
C43 | line | T5\cl_supp04_paired_futures_20261229\HANDOFF_29J_B3_FIXED_R2.md | 13 | contains "The cost of a selected nonzero Q at full size remains unmeasured"
C44 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 22 | contains "四套都与 118 的摘要相同"
C45 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 221 | contains "pool = [d for d in order if valid[d]"
C46 | line | T5\cl1331_wf_nuplan_142\pc_join_1226\three_join.py | 44 | contains "sub=core.donor_pools"
C47 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 62 | contains "21=cached anchor speed"
C48 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 23 | contains "同一份单窗程序和绑定包"
C49 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 245 | contains "形状 +0.0913"
C50 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\verify_scope.py | d47ce3abc720ef66c9beec0a99158993bbffd7d7d1031d9d9b78462c792733b9
C51 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 91b95399c6c5fa5909644703fde690ed537bd75c69b58c6016dfff6ec5e2f70e
C52 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 40 | contains "obs 0.0912934716 expected 0.0912934716"
C53 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 43 | contains "altered only shared donor set obs 0E-55"
C54 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 50 | contains "F3 sign change obs True expected True"
C55 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 52 | contains "466392012930"
C56 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 53 | contains "105373567106"
C57 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 54 | contains "520.07910413"
C58 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 55 | contains "543.2184458240001"
C59 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\scan84.txt | 5d0bf516d2fd45da31aedcf84cc98a7bf51a30a71ced903136b4376e994f6977
C60 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\scan84.txt | 3 | contains "38420 38666"
C61 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\scan84.txt | 39 | contains "Calls count 33"
C62 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 77 | contains "选择臂 − 修正臂"
C63 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 78 | contains "选择臂 − S"
C64 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 29 | contains "真值是造的"
C65 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "另 631 段未选录制不构建"
C66 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 223 | contains "全部评估窗零扩展"
C67 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 229 | contains "np.random.SeedSequence([20261208,7"
C68 | line | T5\cl1331_wf_nuplan_142\pc_join_1226\three_join.py | 16 | contains "np.random.SeedSequence([20261208,7"
C69 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 122 | contains "fit each on MTR's development data, freeze before held-out inputs"
C70 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 11 | contains "同意"
C71 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 5 | contains "做"
C72 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 11 | contains "同意"
C73 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 61 | contains "every support and membership"
C74 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 112 | contains "原生首选也取正式账的"
C75 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 73 | contains "场景配对重抽"
C76 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "留出集不用于拟合、调参或选策略"
C77 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 201 | contains "neither confidence intervals nor significance tests"
C78 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 62 | contains "36 columns"
C79 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_fit_29m\HANDOFF_MTR_FIT_29M_r2.md | 20 | contains "Fit C-med, N6 and S on MTR development"
C80 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 288 | contains "CG/C"
C81 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 18 | contains "at signing"
C82 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 130 | contains "由正式启动器跑一遍全量"
C83 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 197 | contains "Held-out primary and key secondary"
C84 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 13 | contains "three-second Top-1 ADE in mm"
C85 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | 34 | contains "每套随件预估 3 GiB"
C86 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 110 | contains "没有合法替换的窗记零"
C87 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 230 | contains "stream.choice(near,size=N,replace=True)"
C88 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 103 | contains "实际余项的平均"
C89 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 111 | contains "只比策略，不谈信息"
C90 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 52 | contains "不足 201 个就报缺失"
C91 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 42 | contains "obs 0.0913 expected 0.0913"
C92 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 44 | contains "0 of 2"
C93 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_10\records\verify_scope.txt | 41 | contains "expression for 1 changing group obs True expected True"
N01 | nocode | 本岗科学建议、取舍和读法。决策归本人。
N02 | nocode | 本次非执行审阅所用工具及本机扫描的覆盖说明。
```