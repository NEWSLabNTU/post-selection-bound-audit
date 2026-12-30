# 补充 03 第十六版与附页　独立复核及签署记录

Tier 1 - 内部科学复核。认错了对手的集合，或者在没有供窗处多记一笔，会改变论文结论。两份文件的正文均未修改。〔[C02][C04][N01]〕
Action: none

**台北时间 2026 年 12 月 28 日 10:26:55，负责人确认两件一起签。** 第十六版和附页冲突时以附页为准。负责人原答“同意签这两件，只定方法和读法”“同意，签后代转并安排本机全合成演练”。10:27:06 收到转达统筹的工具回执。只涉及四格共用程序的本机开发与演练。未转私人判断件，未授权接站、读真实账本或第二次读真值。〔[C01][C02][C03][C04][C48][N01]〕

## 一　十进制倍率决定了对手能否按折改变动作

我上次说精确交叉相乘，漏说先把网格值还原成十进制刻度。网格 8 种尺度给出 64 种尺度对。两两比较 2,016 次，按登记值等比的有 46 对，其中 8 对按双精度存值的精确有理比不再相等。此处没有取近似容差。〔[C04] 11–22，[C08][C21] 19，[C36][C37]〕

一个可任意重复的反例。五折等大，一轴公共先验为 1，目标为 2/5。前三折的 CG 与 S 尺度为 (0.5, 0.1)，后两折为 (1.5, 0.3)。按十进制，两列只有一个自由方向，最小平均绝对误差为 minₜ (3|2/5−t/2|+2|2/5−3t/2|)/5 = 4/25。按存入的二进制数，行列式为 −2⁻⁵⁶，两组目标可以同时精确命中。复制全部窗任意次，差仍为 4/25。原因是可用极大正负系数把折间尾差变成一条可用的方向。这个例子只说明定义的区别。〔[C36][C37][N02]〕

**另写求解器复算 3,200 窗的两组造数。** 沿用对方抽号，用整数对齐尾数形成等价基，再迭代加权求解。存数两列相对解析合并多降的误差，跨折异尺度 10 批平均 1.19184 mm，固定尺度 20 批平均 0.00111 mm。复现了报告的显示精度。两组生成过程也不同，别把两数之差当作单因素效应。这是数值验算，正式结论仍需原列可行下界。〔[C05][C06][C26][C27][C38][C39][N02]〕

**执行时逐块判。** 先按颗、速度组、直接修正出手状态划块，再按块内实际出现的折逐轴核岭参数、十进制倍率和 CG 关闭处的条件。抽次沿用原块决定。AutoBot 三颗跨五折各有 3、2、4 个倍率，只能否定跨全五折的单一倍率；某块若少了几折，仍须就地判定。原 S 逐位保留，补充 02 的训练并列规则照旧。〔[C04] 11–24，[C10][C11][C16][C17][C28][C29][C30][C37][N02]〕

## 二　同一笔缺供窗贡献只能加一次

令 I 为有供窗的标记，W、W₁、W₂、W₃、V 表示各方案逐窗误差。E 采用原全体可替换窗分母，分截时把该截指示也放在期望内。令 M = E[(1−I)(W−V)]。正反两条路分别核〔[C02] 63–72、320–324，[C04] 26–36，[C36][C37][N02]〕

$$
E[W-V]=E[I(W-W_1)]+E[I(W_1-W_2)]+E[I(W_2-V)]+M
       =E[I(W-W_3)]+E[I(W_3-V)]+M .
$$

若只给纯菜单项乘 I，其余项照抄全部窗，再加 M，就会重复计入缺供窗处直接修正重配的差。给第三步作上界时，仍用整截 W₂−V，缺供窗处只把借来的部分置零。两窗手例中，纯菜单差为 0，第三步仍落后 0.5 mm。〔[C04][C08][C26][C37][N02]〕

NDPNet 既有汇总明确 3,247 个可替换窗全有供窗。AutoBot 三颗各自的五折供窗分数计数都是 19,888，等于 4×4,972。按每窗进入四个训练折、无供窗无有效分数的原逻辑，可推出全覆盖。后者由计数推得。未查 Wayformer、DenseTNT 逐窗覆盖，也没有据此替第五格预设。〔[C16][C17][C28] 140–161、252，[C32][C37][N02]〕

## 三　论文读法与下一步

支持不加近邻。5.65 至 5.76 mm 是随件程序用抽样估计二阶矩得到的模拟范围，本次未重跑这一批。上次独立保守计算的 4.64 至 6.51 mm 同样在 3.06 mm 以上。两者都不足以排除学生本身学得不够好。不能把前者当作真实模型上的置信区间。〔[C06][C08][C20][C24][C25][C26][C27] 42–44、71，[N02]〕

若甲通过且对应比较确实证出正下界，建议写“在这批可替换窗上，加入本窗替换后的组合，比允许按评价结果重调权重、补出手的指定直接修正族，仍少至少 z 毫米误差”。z 从原样本同一截取。重抽的结论另核。与借法之差、指定对手无法追回的差、先验之外的信息，三种判断分开。跨模型也不从各自过零与否推断模型间差异。〔[C02] 259–279，[C04][C08][C13][C14][C15][N02]〕

**开发与补证可并行。** 本机用全合成账本、四类模拟真值、独立小账本穷举，跑通训练、出表、配对抽次与异常分支。先定学生恢复标准再看硬门正控。原设计的四格各自账本配模拟真值、逐窗对回首读、实际运行的批准都另行办理。MTR WOMD 按负责人此前决定另案。清点回执只说明当次证据，不能用它判断当前谁在写程序。〔[C02] 311–328，[C10][C11][C12] 88–91、146–168，[C31][C48][N01]〕

## 四　范围与复查

第零步核三件来文、上次审阅、相邻回执及指定背景件。本轮验算两处补充定义，未用真实数据运行机制程序。所附运行输出与源文件分开，核对脚本先取摘要再跑。未新增验收性质。〔[C01][C03][C05][C07][C18][C34][C35][C36][C37][C38][C39][N01]〕

本机自扫覆盖本会话 27316–27517、27518–27587 行，共 30 加 10 次工具输入。首次词法命中是查询发送工具，续段中实际转达一次，有负责人两项原答及转达回执。续扫初稿在长中文字面量附近解码失败，未进入脚本主体。字节诊断确认整件 UTF-8 往返一致。另存短转义字面量版，重跑一次，保留首次输出、诊断和差异。未重复发送。截点后另有本机读回、统筹状态查看、撰稿与文证核验。无本人发出的服务器命令或破坏性操作。〔[C40][C41][C42][C43][C44][C45][C46][C47][C48][N01]〕

## 前提、背景与工具逐件索引

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt 前提·一，主文收据〔[C01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提·一至三，方法正文〔[C02]〕

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt 前提·一，附页收据〔[C03]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 前提·一二，生效定义〔[C04]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_CODEX_R16_REVIEW_20261228.txt 前提·一，来文的相邻回执〔[C05]〕

SUPERSEDED-OK JUDGEMENT_CODEX_R16_REVIEW_20261228.md 前提·一三，待复核的主张〔[C06]〕

SUPERSEDED-OK CLAIMS_REVIEW_R16_20261228.txt 背景·上轮审阅回执〔[C07]〕

SUPERSEDED-OK REVIEW_R16_20261228.md 前提·一二三，上轮推导及独立界〔[C08]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md 背景·已由第十六版替代，只用作版本沿革〔[C09]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提·一三，现行训练与学生定义〔[C10]〕

SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提·一三，补充二签署记录〔[C11]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提·三，共同主件与原域验收〔[C12]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 背景·三，主线范围〔[C13]〕

SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景·三，台账历史快照〔[C14]〕

SUPERSEDED-OK READING_MTR_S_CG_20261227.md 背景·三，第五格原读定位〔[C15]〕

SUPERSEDED-OK cl298_core.py 前提·一二，原拟合与打分逻辑〔[C16]〕

SUPERSEDED-OK cl259_core.py 前提·一二，供窗选择与位移〔[C17]〕

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 工具·四，核对纪律〔[C18]〕

SUPERSEDED-OK gate_all.py 工具·四，本机文证核对入口〔[C19]〕

SUPERSEDED-OK prior_share.py 背景·三，原模拟条件〔[C20]〕

SUPERSEDED-OK cl253_core.py 前提·一，尺度网格〔[C21]〕

SUPERSEDED-OK cl240_core.py 背景·原程序接口〔[C22]〕

SUPERSEDED-OK review_axis_r2.txt 背景·一，早期小例〔[C23]〕

SUPERSEDED-OK mc_direction.py 前提·三，前次独立模拟脚本〔[C24]〕

SUPERSEDED-OK mc_direction.txt 前提·三，前次保守模拟区间〔[C25]〕

SUPERSEDED-OK two_clauses_check.txt 前提·一二三，来文模拟输出〔[C26]〕

SUPERSEDED-OK two_clauses_check.py 前提·一三，原模拟构造与估计方法〔[C27]〕

SUPERSEDED-OK look_item4b_02_done.txt 前提·一二，获准历史表中相应汇总行〔[C28]〕

SUPERSEDED-OK PRIOR_AND_MENU_20261228.md 背景·一，跨折参数来源〔[C29]〕

SUPERSEDED-OK B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md 背景·一，参数存留情况〔[C30]〕

SUPERSEDED-OK RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md 前提·三，四格本机清点历史回执〔[C31]〕

SUPERSEDED-OK cl245_core.py 前提·二，分数计数逻辑〔[C32]〕

SUPERSEDED-OK menu_worlds.py 背景·三，造数世界〔[C33]〕

SUPERSEDED-OK first.py 工具·四，摘要核对〔[C34]〕

SUPERSEDED-OK first.txt 前提·四，文件身份回执〔[C35]〕

SUPERSEDED-OK verify_page.py 工具·一二，精确比及手例〔[C36]〕

SUPERSEDED-OK verify_page.txt 前提·一二，精确比、计数与手例〔[C37]〕

SUPERSEDED-OK replay_grid.py 工具·一，独立折间算例〔[C38]〕

SUPERSEDED-OK replay_grid.txt 前提·一，独立数值结果〔[C39]〕

SUPERSEDED-OK scan_review.py 工具·四，首段扫描〔[C40]〕

SUPERSEDED-OK scan_review.txt 前提·四，扫描原始输出〔[C41]〕

SUPERSEDED-OK scan_signing.py 工具·四，旧版仅为失败留证，由 scan_signing_r2.py 接替〔[C42]〕

SUPERSEDED-OK scan_signing.txt 前提·四，首份错误输出仅作失败留证，后续以 scan_signing_r2.txt 为准〔[C43]〕

SUPERSEDED-OK scan_diag_raw.py 工具·四，只打印源文件字节诊断〔[C44]〕

SUPERSEDED-OK scan_diag_raw.txt 前提·四，原始诊断〔[C45]〕

SUPERSEDED-OK scan_change.txt 前提·四，续扫修正原因及差异〔[C46]〕

SUPERSEDED-OK scan_signing_r2.py 工具·四，现行续扫脚本〔[C47]〕

SUPERSEDED-OK scan_signing_r2.txt 前提·签署原答、转达回执与续扫〔[C48]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt | 67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C03 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt | e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C05 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_CODEX_R16_REVIEW_20261228.txt | 7c2a9bf31f57a7d0c5e6cd52ffae34a10a475734151107f157280d179da03b7d
C06 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_R16_REVIEW_20261228.md | 9af1c44bdd1af84865f470964bb14d7b5af6a1948136c5f6e3f5264f7ec281e2
C07 | sha | T5\cl_mainline_private_20261226\r16_review_1228_01\CLAIMS_REVIEW_R16_20261228.txt | 8d875d6c214ce8d3c1669281a9c0b27118b96cc87062e6bc72ce369bfc4dc65a
C08 | sha | T5\cl_mainline_private_20261226\r16_review_1228_01\REVIEW_R16_20261228.md | a75a68edb422ad6e56ca592d7abf08b2792c9420856135949f669a4ef1442a53
C09 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md | 8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2
C10 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C11 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C12 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C13 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C14 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C15 | sha | T5\cl_mainline_private_20261226\cl_mtr_womd_1227\READING_MTR_S_CG_20261227.md | e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17
C16 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C17 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C19 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C20 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\prior_share.py | 8aeea4cbc2e547be0352558ef03d806376a212edbcb1ce05a09b130c5cadb866
C21 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | b257d36d25b39739ec431b0573a8361c1cda4973c1afdbfe819011e1c58d44ed
C22 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl240_core.py | bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e
C23 | sha | T5\cl_mainline_private_20261226\r16_review_1228_01\records\review_axis_r2.txt | b618659e5133c4469e7fef5d632cbc01eac7ce4c70733ea79c0ee8bf9accbffb
C24 | sha | T5\cl_mainline_private_20261226\r16_review_1228_01\mc_direction.py | 11e611260f58456cd69c835b6197fbd84eb3b4205390f8dbafc485ecce6c9a33
C25 | sha | T5\cl_mainline_private_20261226\r16_review_1228_01\records\mc_direction.txt | a168308c25dd68dd39f79a9fc5f255e3efdd6baa593c76a130dca327dd94d09a
C26 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.txt | 1b213fbab0eb7f897169d7d1b255fd08751b942c668d05c23055fe072e82aa2c
C27 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\two_clauses_check.py | 448506bbbb7414a81d83afe6f5e0a06c70f3b316c377827ff2fd32961bd2dc68
C28 | sha | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b
C29 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 8c826fd93ad082d75c32e20207a2c8131bc3db6ef9862646b9b1cd8469b6327a
C30 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C31 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md | 7cafeb8f3f482e7512023d9fbb2fd59216c3f5cbf84438187e42350af17cadce
C32 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C33 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds.py | 79160a0b0346d3e4376ed6dedcd704b9588fa21dd7cd615c15093601f7a56c46
C34 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\first.py | f689b4cae90c069d13a0927fbd0c0d862e91ad976152204e50f9a7fd68fae2b2
C35 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\records\first.txt | 96b99241f5560bf960dee4889a746dd7472cdfc642c7ea8e3053ca46affcb963
C36 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\verify_page.py | 7f551b07b0c73a42cf1559bfc60febe445d2ad4116461e27a9136138a3f10727
C37 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\records\verify_page.txt | ac368bdd5334edaaca8d36b5a08272b614355fed0438bddcb4ee2787d9100f58
C38 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\replay_grid.py | d2fc0e78f1ae4f983828f563341d965788f8c3d0baa574b432a745870245024c
C39 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\records\replay_grid.txt | 573d1e417459fc3755de7e9c8317da3cfc6b0566fb66ba69168d14c6fc2fc1f1
C40 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\scan_review.py | 225e4917eed2717d492f49c1863f80ceeb865fa991421e3502328bb2c621de81
C41 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\records\scan_review.txt | 01443ee57f99f779e6607b74fa0ca1cc18be3db98f2d2ff641c98a6aca129060
C42 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\scan_signing.py | 5fcad3ac46f0a63f7384b3e651f7e25c1c9cd8111da505cc1c74e147af6ba4e7
C43 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\records\scan_signing.txt | d2b0215613a9f93ada65034861bdbd3db7d48d7e477d7254f70c6a28b6bce604
C44 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\scan_diag_raw.py | abfb5cd7d558db5ca134bda16b39fddbff3182b9e6c630426ecbdf1859e9a5ac
C45 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\records\scan_diag_raw.txt | 13895beb409b188502317d63c0d21fc7fbf0276f1e5a0031e6a20cbb71d83129
C46 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\scan_change.txt | 2f7e70d06efc2d5cbd8e48af9ab2b5db7c641fce44272c788e79335cd2ef0926
C47 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\scan_signing_r2.py | 69c6f411c243e3a9da4ab9eb243019c2d4d24955bea8e42f0d40f21490beb191
C48 | sha | T5\cl_mainline_private_20261226\r16_sign_review_1228_01\records\scan_signing_r2.txt | 7b053d4ddaa7030d347146cd7ffa1b9856394909a9a213d756b1ec40d01f3c30
N01 | nocode | 本轮内部审阅、范围、过程与程序安排。本文不批准读取。
N02 | nocode | 推导、手算、解释与科学建议。
```