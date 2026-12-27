# 论文主线总表（二）更新依据与本轮结论

Tier 1 - 误把描述当成正式结论会改变写作判断，可按原冻结件、原汇总与下列定位更正。
Action: none

依据 cl635_skills_release_active，research-core 2C40CE9E8DF2A7F6EA437966BB872462DB6B0BCCA6A79527168D98C9852230E2，research-analysis C1A08D440BC3A196D2A8FC91361377F59E5AF593EF616A17E4979A174955681F。[C189]

**负责人本轮要求**　至此结束围绕旧汇总的连续讨论与外审。将各轮已确认的结果、纠正、仍有争议的假设和可推翻条件，合并为一份新的论文主线总表。按论文问题排序，计算、运维和审批只服务于结果。原委托与六专题见旧范围。用于本机 Markdown 写作，不代签、不开件、不发令、不更改任何登记或实验。[C184][C150][C213][C214]

## 一、先处理本轮的四个判断

**原生上界的适用范围早已冻结。** 我上轮将设计规则说成新发现，这一定位应撤回。R3 标题与 E1 在第 1、55 行，适用于 DenseTNT 和 NDPNet WOMD。原生单换只与同一原生菜单界比较。不能用这个界限定连续修正或校准后动作。R3 的 H_nat 专指原生多模态空间，以下用 $H_0$ 表示原生**替换**上界。MTR 另追其注册与移植依据，不能凭模型同在 WOMD 就写成三者签了同一份 R3。MTR 设计第 10 节、第 10.4 节及后续装批文件另有适用范围。[C270][C444][C190][C203][C204]

**AutoBot nuPlan 留出有明确的同类条款。** v1.0 第 149、274–284 行，§6.9 与 §11.13 的 O13 规定 H 只作尺度参照，不作 N6 或 S 的增量界。不列收益除 H，也未定义相对 C-med 的事后最优动作。v1.1 版本页第 13–25 行明确只是增补。原历史策略同域兑现比见 v1.0 第 36 行，不能把 O13 的限制倒推成全面禁报。按格 $\bar H/\bar J$ 是另作的事后描述，只在登记表外列明，分母是原生误差，禁止充当策略兑现率。[C546][C191][C192][C520][C539][C543][C544]

**数据例证有价值，不能用于选择策略。** 从同一格未舍入汇总计算 S 总改善 B＋W4＋W2 与 N6 总改善 B＋W4。逐格核对支持、全精度及先前表。只作跨基准误读的反例，不命名为兑现率、剩余空间或新终点。预测难度表两臂各 0/45，实际原生误差表各 2/45，合起来是三个不同格。两表是相同样本的不同划分。分组次数不等于逐窗发生率。[C258][C207][C211][C212][C564]

|实际误差档与 L|臂|窗／车日|原生替换 H|该臂对原生总改善|超过 H 的量，mm [C212]|
|---|---|---:|---:|---:|---:|
|07 Q1，1–26|S|233／131|0.861908|1.056465|0.194557|
|07 Q5，1–26|S|265／144|111.211446|122.238776|11.027330|
|同一格|N6|265／144|111.211446|129.918357|18.706911|
|08 Q1，≥53|N6|359／149|0.661612|0.663217|0.001605|

07 Q5 低 L 格中即使一次也不换对象，N6 的总改善也超过原生菜单界，且 S 比 N6 少 7.680 mm。此格最能说明比较起点为何重要。08 Q1 的 N6 超出量极小，不能拿显示精度做判断。以上只核既有汇总，不补算新的真实 H。[C167][C211][C212]

### 校准偏移包络取决于起点

设同一个动作集合（含零）所有输出都平移相同偏移 $b$，$\delta=\rho(b)$。原生与校准基线的误差为 $J_0,J_C$，各自菜单最小误差为 $m_0,m_C$。取 $B=J_0-J_C$、$H_0=J_0-m_0$、$H_C=J_C-m_C$。以下 $H_C$ 仅为推导中的量。校准对相同动作平移的前提见实际构造，不能转用到另行选模型、改菜单或重拟合的比较。[C539][C543][C211]

每个动作的误差至多变 $\delta$，取最小值也至多变 $\delta$。因此 $|B|\le\delta$，且

$$
|B+H_C-H_0|\le\delta,\qquad
-\delta-B\le H_C-H_0\le\delta-B,\qquad
|H_C-H_0|\le2\delta .
$$

固定原生起点的**总改善**满足用户提出的一倍界。两个菜单各自相对自身起点的**增量**一般需要两倍。取一维预测 0，真值 2，合法位移 0 或 2，校准向右移 1。原生界 2，校准增量界 0，总改善 1。一倍增量界失效，两倍正好取等。可把该例逐帧重复。分组均值 B 只能给同权平均偏移的下限，不能由此判断哪些组的偏移最大。程序同时验了反向取等。[C211][C212]

### 压缩检验保留，但尚无实测 ΔR

CL155 第 93–94 行固定 1,445 窗、40 日。按展示值相减，从 32 名到全菜单的改善多 12.669 mm，最坏损失多 11.582 mm。逐级 $W\le R$ 不推出 $\Delta W\approx\Delta R$。举一维几何示例，目标 100，旧位移为 0、66.328、−92.863，新增 78.997 和 −104.445，半径增加 11.582。若再同时新增 304.445，最佳、最坏均不变，半径却比原来多 211.582。示例只复现两端量级，不声称重建抽样过程。待同窗、同权、同弃权、同抽样的半径可用再看 $[\Delta U-\Delta R]_+$。不得用损失代替半径宣布已有正下界。[C200][C167][C211][C212]

### 缺口界是充分保证

若 $r(z_C)\le 2\rho(z_C-p)+r(p)$，小的目标误差和小的门代价足以保证小缺口。反向推论不成立。菜单仅含 0、1，伪目标为 1，真值为 100，策略仍选中最优，缺口为零，目标误差却为 99。没有证据支持“只有直接修正准时才可接近最优”。同参数伪目标与独立调参的 CG(F0) 也必须区分。[C167][C166][C211][C212]

## 二、总表必须保留的科学主张与反证

- 先列双基线和同支持八列。AutoBot WOMD 的 W2 方向未定、两项丁；Wayformer WOMD 正且低于自身 Δ；AutoBot nuPlan 留出两带在零上、均容许 Δ。两个 WOMD 点值接近，一正一未定，不进行跨架构显著性推断。Q6 已正式收货，k 为 2、3 对 N6 达到原判阳性，相对 S 三档均负且带跨零。按相应登记分别讲预算和单换，不能沿用旧表“Q6 未出”。[C151][C130][C154][C180]
- 第一问并列同窗计数、扰动幅度全曲线、异场景残差和输出位移、镜像与旋转、赢家跨颗迁移、同资格原生模态、跨窗 H/J 与半径。各自的菜单、基准和是否重选不同。明确何者来自单颗早期探针，何者已在正式程序中、尚不能假定获准导出。逐帧可加、条件边际对称、非识别、有限菜单界与反例必须可追溯。[C152][C153][C158][C161][C162][C165][C166][C167]
- 第二问写 W4、W2、W1 与训练校准敏感性，保留正负部、双向金额、逐窗强参照、出手与弃权分账、位移效率界和精度条件。Q、Q_D、η 和胜率分开。分位带推相关只是代理，D_A 与 W2 的分母及随机变量不得混搭。相关不决定赢家可否转用。[C141][C154][C158][C159][C161][C162]
- 第三问先放留出登记的均匀动作、整批和录制内难度门、分配差别。再讲共同出手、Z、Jₓ、跨日或粗分组上界、位移与两标志四格、速度和幅度。保留门×动作、匹配配额、同幅径向、反射等候选，区分现成读数和未执行方案。不得把全体优势归给换对象、门失效或对象身份。最后比较允许多换的边际增量。[C153][C154][C155][C156][C157][C158][C163][C164]
- 先前多轮的已知误读和完整反例索引在 [逐轮定位表](INDEX_r2.md)，含每轮标题、报告行号、原台账位置、三份读前记录及早期设计沿革。每项预测按原条件保留，分母不齐、描述臂或配对带未获交付就记不可核。禁止为让预测可评分改主读。[C210][C213][C168][C170][C171]

## 三、交接边界

目标为有证据位置、写作边界、待证伪条件、唯一下一步及关键依赖的五模型八格总表。附六专题、数值环境、7b 与六机资源说明；旧时间不可当作现状。技术证据和论文证据分层。当前有变化的主要节点如下。[C184][C172][C213]

1. DenseTNT r4 已条件获准，沿用原实际交接与正控验收；不加字段。MTR 06 双顺序件均已返回，139 的 07 O 在库映射处停下，与原 08 C 分开，不改科学锁。MTR 三颗训练校正另已收齐。[C193][C187][C185][C208]
2. NDPNet 无噪声主读与 V 分开，S5 首组已实际计时，用人工背景。核现场日期及最近可用回执。Wayformer 241 开发拟合已完成三颗，不能代表留出启动。拟议两条新对照未作为已登记读数。MTR nuPlan 跟踪新号，勿照抄旧的“08 不恢复”。[C186][C199][C188][C164][C145]
3. 用现有获准原件和已返回的公开回执。禁止新外审、新真值用途或任何实验操作。工程问题由科研（10）及执行端在原授权内处理。写作交接不授予任何新增执行、读取和外发权限。[C184][C171]

[复算程序](check.py) 与 [结果](findings.txt) 核了两个分层视角的全部格子和文内构造。此次未重算逐窗读流、未接站、未开真实账本。原条款与反例按本件更正，旧报告原文不改。[C211][C212]

```claims
C130 | sha | T5\cl_mainline_next_after1328_20261218\WAYFORMER_WOMD_FIRST_READ.md | 5f42b7040c21f25bc80d2d760c801eabd0b330f185c0b79b3f25084a6d3d8761
C141 | sha | T5\cl_mainline_review_k6_20261219\REVIEW_CL1329_K6_MTR.md | df81612410924ead6c0506216ca2db8971b873d60160923690a0545a3dccf75b
C145 | sha | T5\cl_mainline_mtr_nuplan08_gpu1_release_20261219\RELEASE_MTR08_GPU1_A0002_20261219.md | f56e04dcc850b6e21c02235303d4dc2e98941a3e4927192d0fb06fb4bee6075d
C150 | sha | T5\cl_mainline_restart_20261220\HANDOFF_MAINLINE_II_20261220_r2.md | 923507d751c483e7d133109665de3c39046440a1716279e6744316455a4dd543
C151 | sha | T5\cl_mainline_review_board2_20261220\REVIEW_MAINLINE_BOARD_II_20261220_r2.md | 2d6ff840b943f7094c0dfa2a112cba31594ccd9bb89535a7b21d7c5f24a3b7a4
C152 | sha | T5\cl_mainline_fable_three_questions_20261220\REVIEW_r2.md | e67ba6acb8a32a1da449b15727e9c18e1c25988190c198b09ca0ed875032de04
C153 | sha | T5\cl_mainline_native_review_20261220\REVIEW_r3.md | 1d5163f9a77b503dcfe439dd5c1660ad7e7784a380058da46ef3bd957d0e1321
C154 | sha | T5\cl_mainline_q6_seed_review_20261220\REVIEW_r2.md | d262f99e7c6405d8b1a03294e5fc547f9f8de8869b38e7de09f9e1d18d9bda00
C155 | sha | T5\cl_mainline_gate_action_20261220\REVIEW_r4.md | 9661f4557733b202be3745d754fdd04803b81f3272c9cc08888551ec0ec28c71
C156 | sha | T5\cl_mainline_gate_signals_20261220\REVIEW_r2.md | 943c999d724ccd3eac7fb1123f1c280808dc59148d7fe2555646318339a42769
C157 | sha | T5\cl_mainline_speed_menu_20261220\REVIEW_r2.md | 3f480816c654a8f863412c41bb45d88e41f2b5e8bc272897ce502278df65d4a1
C158 | sha | T5\cl_mainline_geometry_audit_20261220\REVIEW_r2.md | 6587efd24394db036610dd7af0d06733b681954b6d558fb5e7ab0fdf4f38e72d
C159 | sha | T5\cl_mainline_q_geometry_20261220\REPORT.md | 0e0f6afbf49f465fd09b67ed9d0b6f551c297727b109d25496367c71c12285cf
C161 | sha | T5\cl_mainline_precision_20261220\REPORT_r3.md | f0495c2a6d3b46e62b9fd9171d7c2714ca800ea1e2d868774ae7eb7c6f7e5ee9
C162 | sha | T5\cl_mainline_reproducibility_20261220\REPORT.md | 954257010812b39fd224df86e3603dd24671e7ca2e129685481b07afae0a452b
C163 | sha | T5\cl_mainline_registered_controls_20261220\REPORT_r3.md | b3bc8d8ca1b615be47a5ea5e871a4cf832ada9454cb5ee3049824f35e0566f12
C164 | sha | T5\cl_mainline_mtr_scope_20261221\REPORT_r2.md | 7b6d361e3336dd685f6d0b5a53a73536ae6aa33bd9638c88d19db79a1bb16119
C165 | sha | T5\cl_mainline_k2_20261221\REPORT_r2.md | 442cc2dda737ac522ba2322d06c84e98464da190b2036b9f0e072dff88d872db
C166 | sha | T5\cl_mainline_menu_target_20261221\REPORT_r2.md | 09a8f5926ec2f1dedd5ab5f85fe8c2820f570485703937f04831f0b997bd7e43
C167 | sha | T5\cl_mainline_radius_20261221\REPORT_r2.md | 5d4aacbb8cea2b32dc59da484e7c2f16b67b1b45af55cabe87f3b7c8b1f05137
C168 | sha | T5\cl_mainline_fable_three_questions_20261220\DENSE_PRIOR.md | e05be98560c0e28da0efdc94e77cde727141aab20302d7b00cac7aba9207e765
C170 | sha | T5\cl_mainline_registered_controls_20261220\READ_AHEAD.md | e6978fb701347e6564ccaaf95660a33251f3d02e93f4f0d73948c0a0816b03fd
C171 | sha | T5\cl_mainline_radius_20261221\READ_AHEAD_r2.md | cc1d2c95845edeab912a5f31d5275cdf672b0e50c26a45325cdd43ba37824bde
C172 | sha | T5\cl_mainline_board_20261220\MAINLINE_BOARD_20261220.md | 6087c16e1e8b13b7de14dcb8652696c076187cc2b5511a26d34363ea62171593
C180 | sha | T5\cl1330_keyan10\REPORT_CL1330_r5.md | 70701c301a9fe94ac3a9972fcf486f6ba1c0fb281db979ed7174850e7734062c
C184 | sha | T5\cl_mainline_restart_20261220\SCOPE_USER.txt | 2c06f92209fb98260cdfc9effbd7873cd5339ba5d48039fbc3d895203e183c83
C185 | sha | T5\cl1330_keyan10\mt\primary30\CURRENT.md | b61db446067bd67bca9b01e4c2df1552ca20eb0df78ea0b2d04c558ecfc273f8
C186 | sha | T5\cl1330_keyan10\ndp\START_S5.md | 1c3424dfbaed3a9141aff290a99da850dac4219927540a44f9582835c28879d4
C187 | sha | T5\cl1330_keyan10\t1\HANDOFF_r4.md | b9c116e2ac5e58658474dfa1f9d00d3685a88f19517add75ff6f300b7a864f61
C188 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C189 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C190 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C191 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C192 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C193 | sha | T5\cl1330_keyan10\t1\DECISION_T1_r4.md | d5f47d3f3a8ef842fcabbf8168880eba4224caa28b9988e4f7fdb936488e7979
C199 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10312_10.4.42.241\stdout.txt | d892b17c8e2da61bd65bd8304168385cdbe258d699eb33d024bab8d6607e55c7
C200 | sha | T5\cl155_seed2_posthoc_analyses\REPORT_CL155.md | 1b710607672e920479a2f2bdd5637547f17d20bb4b91327fdd10fd7521c39a93
C203 | sha | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | f4e4b1ed9ef2bd89ec843ec25834cfe4a2369ca366e84acd9e4aefdcf3359b7b
C204 | sha | T5\cl783_mtr_design_r10\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
C207 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5
C208 | sha | T5\cl1330_keyan10\mt\CLOSED_241_MT_CL1308_a02.md | c47448c2ca4428649eae307738f921503b080d92d7d7f5f1e115765a536da4b4
C210 | sha | T5\cl_mainline_synthesis_20261221\ledger_positions.tsv | d65060b74490305ece463d961469a1619bf2e6483bf0ed37b67c9b7e16ee982b
C211 | sha | T5\cl_mainline_synthesis_20261221\check.py | 2e0de7a465bb7bbba488a3551ac47e90119f1e48a4fa8e1844011c9f944644f9
C212 | sha | T5\cl_mainline_synthesis_20261221\findings.txt | 8daaced8dad09699bce696c1d37f58ac7675757c9230a4f35fe82d440339a5b4
C213 | sha | T5\cl_mainline_synthesis_20261221\INDEX_r2.md | 1365e51899f4b0072f4e70810927b592577f45cef763f631e9567cb632437930
C214 | sha | T5\cl_mainline_synthesis_20261221\CLAIMS_INDEX_r2.txt | 325cc294025c04c107921ac38307d9a3b3e2fbc93dc3bbe10e6e5582a4676561
C258 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
C270 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C444 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C520 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C539 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C543 | sha | T5\cl162_policy_pipeline_code\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C544 | sha | T5\cl162_policy_pipeline_code\code\cl162\core.py | 44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca
C546 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C564 | sha | T5\cl_mainline_radius_20261221\STRATA.tsv | 1e4de436d876f07a827f7ef3d3bb4eff4119b02eb4257757cd0790c5cc14908a
```
