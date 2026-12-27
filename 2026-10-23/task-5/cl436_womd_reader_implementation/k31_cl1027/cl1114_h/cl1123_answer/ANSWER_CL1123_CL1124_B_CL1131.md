# CL1123、CL1124 乙节与 CL1131｜MTR WOMD 读取答复
Tier 1 - 误判会多派一轮前向或漏一项登记对照。仅作条文与程序走读，供统筹决定后续处理。[C01][C02][C03][N01]
Action: none
Kind: disclosure

**顺序对照是否必须另算单动作证书，三选一为「原文没有写到」。** 顺序对照本身必须做。附录 W 第 265、279、399 行写明逐颗报告和签字范围。第 266 行及 CL779 第 60 行没有给独立补制的顺序动作作双算归类。本答复不据此派发证书，也不据此豁免。[C21][C22][C24][C26][C32][C50][C55][N01]

## 一、CL1131 的原文核对

下表的 W、D、A、S-D、S-A 是文件代称，路径及完整 SHA-256 见文末 C04 至 C08。补充件指定的四件与签字所绑版本相符。收到补充前曾按负责人单独许可看过两节。收到后先重核两份正文摘要，再核签字摘要，再对照原文。没有打开两个目录里的其他版本。[C03][C04][C05][C06][C07][C08][C20]

|依据|原文所定及其边界|
|---|---|
|W · MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 第 265、279、399 行，WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md 第 70 行，PROMPT_CL197_womd_probe_stage1.md 第 38 行|逐窗逐占用槽取出、压紧、原对象放回末位。场景等权报告有符号均值、绝对值均值、窗内最大再平均。没有逐项写 O 要配证书。[C04][C09][C10][C21][C24][C26][C35][C36]|
|W 第 266–267 行|双算以主自车账本的规定读数为对象，含 descriptive。排除句为 “Noise and non-ego separate ledgers remain outside dual scoring.” 正式原语先于证书原语，分别留回执。[C22][C23][C50]|
|D · DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md 第 283、288、297、302 行|移用 §5A 的范围、次序和正式优先。噪声与非自车臂在比较之外。第 297 行区分精确比较与事先界。第 302 行把装批条款带到 WOMD 登记，未新增 O 的分类。[C05][C27][C28][C29][C53]|
|A · AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md 第 60 行，§5A 第 4 项|正面条件是由 “the scores of the main development ego ledger” 与已许可的保存输入算出。反面是 “It does not cover readings that rest on separate ledgers”，后列噪声与非自车。第 57–58、61、64 行规定同次访问、正式先签收、固定选择和正式优先，均未给 O 定类。[C06][C30][C31][C32][C33][C34][C55]|
|S-D · SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md 第 13–14 行，S-A · SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md 第 13 行|仅确认签字字节。A 文件名中的 DRAFT 是所签文件名的一部分，未引用其他轮稿。[C07][C08][C51][C52]|

**顺序对照算不算豁免句所指的那类账本？原文没有写到。** W 第 265 行操作的是上下文次序。第 266 行没有把它叫作噪声或非自车。CL1118 交付第 82 行及 adapter.py 第 20–28 行证明现有主分片没有 O。这个存储事实不能决定补制的 O 是否算主自车账本的扩展。反过来，描述性读数这一名称也不能单独满足 A 第 60 行的来源条件。我先前建议直接补证书，由此收回。交统筹判断是否提请负责人裁定。[C21][C22][C32][C37][C49][C50][C55][N01]

## 二、CL1123 乙节三问

**1．缺一颗噪声件，能否先读主线？** 可以独立读该颗主分片并在给定合法目标后算原语。现有适配和合成检查没有噪声齐备门。它们尚不能单独完成一次正式主读取。把 CL1114 的适配测试表述为已核过合并访问会扩大证据范围。[C11][C12][C13][C38][C39][C40][C41][C42][C43]

- adapter.py 第 53–73 行的 noise_window_index 属名单对齐字段，缺字段会失败，缺噪声分片不影响这个字段。第 80–112 行核头、运行身份、输入、名单和逐片摘要。第 114–130 行由调用者传入目标，按装批角色算原语。没有标签提供器或访问控制器。[C11][C38][C39][C40]
- check.py 第 100–118 行分别喂正式和证书合成分片，目标为合成值。第 129–144 行核角色和动作等反例。没有测试正式访问次数。实际欠的是主读取的资格、拟合、汇总和签收，以及 O 的独立键接入。08 本颗另需证书合并读回。[C02][C12][C13][C14][C17][C41][C42][C43]

**2．如何同时支持，增加多少人日？** 估在已有完整主线和噪声计分核的假定下，增加一至两人日。当前只有适配件，若连噪声与双入口接入一起做，估两至四人日，不含主线共同开发、服务器计算、等外部件和签发。按下列三块工作量估算，未实测。两档有包含关系，不能相加。[C11][C13][C14][C17][N01]

- 发布配置逐颗预定合并或分读，主输入与噪声输入拆开。主读核本颗正式、证书、顺序及其他主读条件。噪声支路才核正幅、曲线、V、R、K 和适用条件。合并同一进程先正式、后证书，噪声复用同次获准输入。未齐时按已签分读方案先做主线，不在访问后临时切换。入口与记账估半至一人日。[C01][C02][C15][C16][C23][C44][C46][N01]
- CL1118 第 51 行的噪声段无正式 HEADER.json 和 kept_traj。adapter.py 第 30–51、88–91 行不能直接复用。另按段回执、键、角度与抽次接入，按实际保留编号取六路，N1 与 N1b 用适用子集，N2 与原菜单同键连接。估一至两人日，属共同噪声接入。[C04][C11][C14][C48][N01]
- 分读只从签收的主结果取场景与动作键、允许的 ADE 标量、赢家及支持，另行获准后读噪声，不重开主读取，不留逐帧误差。合成比对两条路，查重复进入、错键、缺段、证书失败和小格处置。估半至一人日。[C23][C25][C31][C33][C44][C45][N01]

**3．访问记录多少条？** W 第 267、289、355 行和 A 第 57–58 行的合并方案每颗一条，三颗均执行共三条。同一条点名正式和证书，分开的结果回执不增加访问。CL1018 第 27–32、36–39 行的分读方案每颗主线一条、噪声另一次一条，三颗均执行完共六条。只完成主线先记该次，不给未发生的访问记完成。若最终许可允许按颗混用，总数为实际主访问数加实际另开的噪声访问数。[C15][C23][C25][C30][C31][C44][C45][C46][C54][N01]

CL1018 第 17、27–32 行将负责人“不拖主线”与记录者提出的两次执行区分开。CL1122 第 59–61 行的合并倾向仍要写进放行件由负责人签。噪声齐全不自动改变已记的分读方式，零幅与曲线也不因此取消。[C15][C16][C44][C45][C46][C47][N01]

## 三、收件和复核范围

[M6 更新清单](M6_MTR_INPUTS_r2.md) 已区分正式单机 08 与两部证书、输入根、真实分片头和噪声差异。甲节两项均由原执行方办理，本线没有改 MTR 代码、运行 MTR、连服务器或打开数据与真值。K31 合成开发是独立工作。[C01][C02][C17][C20][N01]

两份派发和补充件均先核了相邻 PASS 与正文摘要。文本核验用既有 v6 和人工逐句对照。缺行号与错摘要在纸面反例中均判拒，未以错误摘要打开其他稿件。底单 PC_SCOPE.jsonl 取本线程本次派发至 PC 合成计时的命令与新增文件。第 1–5、16–21、27–31 条为两节文本和签字核验主要依据，其他为背景、工具及另项 K31 试验。此后只存核对材料、文档及回执。未运行甲节，也没有向其他会话转发。[C18][C19][C20][N01]


```claims
C01 | sha | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k\DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r3.md | adcd14c2fea31f726d7403788d1ac932c4407e510456b43f82394c43b341c04d
C02 | sha | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | e62b1c882cf96021f816c4b3c93c1b052aef2b381f952457f1502e730800ff6c
C03 | sha | T5\cl1131_supp_cl1124_read_two_registered_texts\SUPP01_CL1124_READ_TWO_REGISTERED_TEXTS.md | 42402134f4276e38422ab9bef6f62fc99480f2dce0d6b27ced8039aa9852f06e
C04 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C05 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C06 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C07 | sha | T5\cl783_mtr_design_r10\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
C08 | sha | T5\cl779_wayformer_amendment_03_packing\SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md | f2dd26e597e79203137666ad1dbd42e22b918b61ef6ba938b73c63de90e7b39d
C09 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C10 | sha | T5\cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md | 2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\check.py | 9f4eced096ed0f2f99afce9b23d5ac1afd3c8c21444009ba92cac4d3d506bd51
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 4362ca9a7fd56a29bdbd0c2530b8118adf6f6aa3825737b6a823aa9d3d3176ed
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M1_M5_MTR_INPUTS_20261213.md | 4ad07f918261de968d1251d17cef4b91278ccb24f8f50c42e0e4cc1199182c29
C15 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
C16 | sha | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction\GATE_CL1122_MTR_M0_NOISE_LEDGERS_AND_CL1117_CORRECTION.md | b1fe68337446d301a5e1752b9710678447f0a445d0c746e600daff8b764edb1b
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\M6_MTR_INPUTS_r2.md | 51f80c8395c69ecf45265ece64b395e8c85946b85572bf1ab42c20bc45427243
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\PLAN_B_TEXT.txt | a6a7517b3d58438a9bb0e9cc1de28dbbc2c3dcb70224aaf8e5aa49aa9b2b37d8
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\TEXT_REVIEW.txt | aa6774c0f2fc336c4e5e464824c64eebc6dc527a78491aaafd4eb7d5699963dc
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\PC_SCOPE.jsonl | 40d91d6952211765d43d6df7e7cea35383b405e82ebfb0acb8127ec42aa98a33
C21 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 265 | contains "WOMD order comparison"
C22 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "main ego-ledger oracle"
C23 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "formal primitives precede certificate primitives"
C24 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 279 | contains "order controls"
C25 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 355 | contains "one evaluation-label process per seed"
C26 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 399 | contains "own order comparison, packing, covered readings"
C27 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 283 | contains "including its scope"
C28 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 288 | contains "after MTR's formal outputs"
C29 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 302 | contains "these clauses carry over"
C30 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 57 | contains "The access-log entry names both ledgers."
C31 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "A certificate-side failure never blocks the formal receipt."
C32 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 60 | contains "from the scores of the main development ego ledger"
C33 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 61 | contains "No policy is refit"
C34 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 64 | contains "The formal ledger remains the registered reading"
C35 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 70 | contains "顺序对照"
C36 | line | T5\cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md | 38 | contains "最后一个占用槽"
C37 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | 27 | contains "return [(0,-1,-1)"
C38 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | 68 | contains "selected['noise_window_index']==meta['noise_window_index']"
C39 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | 80 | contains "def stream("
C40 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | 114 | contains "def primitives("
C41 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\check.py | 100 | contains "for packing,size"
C42 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\check.py | 112 | contains "A.stream("
C43 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\check.py | 118 | contains "A.primitives("
C44 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 29 | contains "不等噪声产物"
C45 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 31 | contains "两次都计入访问记录"
C46 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 37 | contains "主线一次，噪声一次"
C47 | line | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction\GATE_CL1122_MTR_M0_NOISE_LEDGERS_AND_CL1117_CORRECTION.md | 61 | contains "由负责人在放行件上签"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M1_M5_MTR_INPUTS_20261213.md | 51 | contains "没有 `kept_traj`"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M1_M5_MTR_INPUTS_20261213.md | 82 | contains "三类之和"
C50 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "Noise and non-ego separate ledgers remain outside dual scoring."
C51 | line | T5\cl783_mtr_design_r10\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 14 | contains "第 10 节 MTR 评估装批条款"
C52 | line | T5\cl779_wayformer_amendment_03_packing\SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md | 13 | contains "修订 03 r10"
C53 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 297 | contains "no a-priori bound"
C54 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 289 | contains "preserve one authorized evaluation read per seed"
C55 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 60 | contains "It does not cover readings that rest on separate ledgers"
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
