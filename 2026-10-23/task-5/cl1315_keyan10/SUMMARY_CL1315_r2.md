# CL1315 · 主线收货与论文读数进度｜12 月 17 日 r2 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-17 17:58 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**本轮新增正式论文数字为零。** 118 训练侧替代号已有正常退出与独算回执，主账三颗在同一作业中。Wayformer 资格与描述出口已接通静态版本。两边均未取得正式评估结果。现阶段不能写第二、第三模型的效应量或跨架构一致性。[C005][C006][C007][C008][C001]

## 作业与交接表　台北时间 [C001][C009][C005][C010]

| 线路与接手人 | 实际启动、收货与科学验收 | 最近的阻塞和下一步 | 预计可算与可读 |
|---|---|---|---|
| DenseTNT WOMD，118 原端与 241 接收端 | 原子集 13:19:08 结束，288 片、三总检、双路退出均齐。B2 a01 13:44:35–36 失败，06 首进程 rc5，无加载标记。已确认负责人原批 a02，13:47:36–14:08:04 外层 0，六退出和三颗独算行政对上。B1 14:29:59 启三颗，17:35:50 两路在 06。尚未全收。[C006][C011][C012][C005] | 两份登记原件摘要和原票据链已对齐。[C013][C014] 同号已确认。[C015]等同批九退出、三颗构建和独立全读。全收后按已批 A、B 做 B3、B4。[C005][C016][C017] | 仅按 28.009 卡时理想双卡均分，14:29:59 加 14.005 小时约 12/18 04:30。未计写盘、回读与交接，缺实测余量，不能承诺读数时间。[C018][C005][C011] |
| Wayformer WOMD，241 原端 | WF9 与六件行政收货已结。首读 76 件及参数修订经静态独审。WF-O 未接卡，未读评估。[C019][C020][C008][C007] | 真实预记、受限出件和运行证据须落实，当前不能报只差 O。待 O 原回读后核根，三读冻结和第一读分签。[C021][C022][C008][C007] | 06 过门实际放卡后，O 若先行，纯前向代理到 12/19 11:57。若 HP07 先行，中速约 12/20 18:20–18:26，慢速约 12/21 20:50。另计 H、装载、读写与验收。首读 CPU 工时未测。[C009][C023][C001][C008] |
| AutoBot 多对象留出，241 原端、CL253、科研（10） | HP-M 已核 14,451 件，未复扫。HP07-a01 停在预记前，H 未开，三颗 CPU 未验，前向未启动。[C024][C025][C026][C027] | 连续用卡、原域全程无写者和完整资源预算待证，达标后逐件预记，核三颗再逐颗交权重。[C025][C028][C026][C029] | 中速 30.38–30.48、慢速 56.88 卡时，另计 H 等开销。无标签核验不能出正式评分，Q6 仍另签。[C001][C030][C029] |
| MTR WOMD 06，241 GPU0 | 17:33:55–17:34:09，PID 1002362 存活。日志 4,000 窗 2,184,240 动作，按连续提交标记为 4,002 窗 2,184,279 动作。尚无本轮收尾验收。[C009][C031][C032][C033][C034][C035] | 原端收 C 原回读、双臂退出与科学核验，确认 GPU 实际释放。[C001][C036] | 续跑首新窗后 6.675 动作/秒，近 50 窗 6.374。纯算分别到 12/19 09:46、11:40。按累计并假设两小时收尾为 11:46。[C009][C031] |
| MTR WOMD 07、08，139 GPU0 | 07 F 全 5,858 窗、3,150,786 动作，生产及回读 0。17:34:18–25，C 1,133 窗、661,805 动作，未见退出。08 未启。[C009][C010][C037] | 07 完成按原 A 单次收货，排除共同错误再接 08，不等 06。当前盘面可选 NVMe 热、home 冷与审计，准入时再核。[C001][C038][C039][C010] | 累计 9.829 动作/秒，07 纯算约 12/20 15:55，计收尾约 17:54，顺排 08 约 12/24 15:33。只计生产验收情景，主读另签。[C009][C010] |
| MTR 训练校正，241 原端 | 训练 a02 配套父端已通过本机独审，后续 GPU 与配对未发。[C040][C010][C041][C042] | HP07 和 WF-O 均清场后核现场 407 映射、实载、配额、朝向和隔离，预测闭合后再配对。[C042][C001][C040] | 训练前向代理 0.94 小时，中速排队约 12/20 19:16 起可望完算，慢速约 12/21 21:46。配对、独算和验收另计。[C009][C031][C001] |
| 142、243、133 各原端 | 本轮沿用原观察，未作新验收。142 MTR nuPlan 07 按原令自然完训，08 不恢复。Wayformer nuPlan 7b 保持首次成功锁号及三令暂缓。[C001][C043][C036] | 243 NDPNet 保留原队列、V 与噪声暂停，无噪声主读分办。133 不跨机拆臂。[C001][C043] | 无新增可靠读数日期。辅助实验只用主线余卡。[C001][C044] |

## 会影响主线的证据 [C001]

**118 同批已实际启动，08 没有单独的盘位申请。** 当前是已审 CL1308 r2 整批版，维持 30/15 GB。签发时两盘净余 7,462,089,728 和 7,432,722,944 B，B2 未重复扣。17:35 若扣整批预算，须有至少 5,665,934,336 和 2,195,682,816 B 已写入才平衡。无逐盘实落统计，不能把这些数当缺口或余量。暂不迁删。[C005][C045][C011][C006]

17:48:36 复核定位到 06 两路相对于 B2 各有 98/99 同路径，唯一差异为不同根的 utils_cython。三件记录的模块和构建摘要一致，未重哈实库。07、08 收货仍须各自核实。B1 现场补证见下节。[C005][C046][C012][C006]

**118 登记补证，取代本轮首版关于缺件的描述。** 负责人提供 118 上的两份原件定位。17:55:55 核 reservation.json 与 binding.json，SHA-256 均与所给值一致，预登记与原票第 7 行同一摘要。最终绑定指回该预登记、实际票据、原命令、主机、清单和双根身份。原票据明确 DT-B1-CL1307-a01，解释器另由启动和程序清单核实。[C013][C014][C047]

文件修改时刻依次是 14:29:50.312061、.681064、.682064，分别对应预登记、票据及最终绑定，早于 14:29:59 发令和 14:29:59.589080 启动。文件时间只作旁证。初核用 B2 的字段名，直接比较未命中，原输出保留。[C013][C048]

17:57:34 原端仅核两份原件的字段。两件均用 id 表示 DT-B1-CL1307-a01，均无单数 attempt 和 status。首次直接比较为假的原因已明确，未见号冲突。预约含 attempts，未取值，勿据此声明已独立证实次数、状态或显式预约时刻。实际发令与截止时间 15:29:50 的关系可核。此补证解除定位和身份缺口，不能替代三颗原回读。[C015][C049][C013][C005]

两端清单 29 项仅 C07、C12、C14 改绑，独审通过。B3 使用原私人 Lab Drive，118 保留六路原分数和完整 60 帧，241 只收前 30 帧并独立全读。三颗全部验收才做 B4 同流核对。B3 的容量、有效时限及实际通道速度仍须核实。CL1205 和原账不动，私表、B5、切源和首读均未放行。[C016][C041][C035][C017][C001][C050]

**139 减速已改变关键时间。** 当时 GPU 利用率 97%，共六个计算进程，不能确定原因。若近 32 窗 3.597 动作/秒持续，07 纯算到 12/25 17:48，若恢复 28.81 则到 12/18 17:34。估算以 PC 时刻为基准，139 主机慢约 219 秒。顺排用 08 F 约 1.855 小时、臂间 0.5 小时、每颗收尾 2 小时、交接 0.25 小时。[C010][C037][C009][C031]

累计速度情景下，假设共卡各保留六成，连同训练前向的就绪代理可提前约 25.36 小时，各保留四成半则延后约 12.33 小时。六成未经实测，且共卡会失去 07 验收后排除共同故障的保护。已单报，保持顺排，不试启。07 用 a0008，08 用 a0004，均为第 40 轮，highest、两处 TF32 关、确定性开、benchmark 关。F 核 128 和尾批，C 单行。[C009][C031][C001][C051]

收货查首选、六路按位、64 同号严格超 1 mm 的边际与并集、首选和次序集合变化、A/W。event 遗漏仅 64 路超线。A 只替代一次终态采集，无证的七个互斥格留空。06 另核原 32 窗与明细缺口，medium 同机 718 窗和混机 5,140 窗分列，不补算。[C001][C036][C038][C052]

## 241 接续与论文口径 [C001]

放卡时重测。两项就绪且只差 O 才先 O，逐颗全新解释器并独立回读后交卡，不等首读。若 HP 就绪且首读仍有实质问题，先 HP。仅 O 就绪时须空档覆盖全程。O 三颗合计 445,404 动作，0.182 卡时仅前向代理。已开始的号不打断。[C001][C022][C018]

241 较低可用主存 121,046,720,512 B。原端串行解包，15 阶段已计部分最大为首颗配对 74,599,901,844 B。沿原更严准入式，扣 WF 单颗已知部分 7,068,709,556 B 后，其他成本严格最多 38,990,295,480 B。描述量最多另计 75,618,864 B，扣后余 38,914,676,616 B。独立抽样前缀 93,728,000 B 在前置核验，未假定与动作镜像同驻。组合读增量 9 个描述符，1,024 软限不等于可用数。模型、解包、共享缓存、解释器、通信、并发占用及显存按同阶段实测，充分才并行，否则错峰。[C025][C053][C026][C027][C035][C054][C008]

H 须过 56 项布局、17 键与 23 投影。原摆放和统一摆放各 9,446,433 行，重选最多另加 36,729 行。分报 H→O、O→U、H→U，核固定选择、首选、出手与组合重选。只给无标签敏感性及点值偏移界。k 为 2、3、5，主量同一 k 双带下端均正且点值至少 Δ 才阳性，六上端全低于 Δ 才阴性，其余未定。S_k−S 仅描述。[C001][C029]

五模型八组合分别解释事后上界、同信息修正和实际换对象增益。以同颗同窗同折同支持的 ADE 降低为正，mm。列 B、W3、B−W3，W4、N6−S0，W2、W1、S−S0，核 N6−S0＝B＋W4、W1＝W4＋W2、S−S0＝B＋W1。WF 与 MTR 用 F0-36，K31 用 F0-29。逐颗和合格合并分别报配对带。区分同窗均匀替换、S−N6、S−C-eval，位移大不推定收益大。AutoBot 多对象 WOMD 已结项。[C001][C055][C021]

## 复核位置和限制 [C001][C056]

第 0 步原件与 CLAIMS 50 项相符。12/17 01:00 是历史快照，118 已实际发令、139 降速，依本轮原证更新。协调端用 check241b.sh、limits241.sh、own241.sh 对应 9656–9658，139 用 Csample.sh 和 resources.sh，118 用原端行政投影。核验脚本 audit15.py、原始输出和时间脚本见逐句索引。未执行候选、重开私件、评分或新增作业。[C002][C057][C035][C032][C033][C034][C010][C011][C006][C005][C031]

原会话可见工具输入扫描覆盖 24578 起至 25353，98 次。含 SSH 管理调用、源码中的 del 和扫描表达式自身，非删除记录。扫描后文档、回执、索引及上传另按交付核对。原端游标初稿参数不符及修订见申请。申请初稿第 19 行标题缺引用，已仅补引用。HP 原报告显示件冲突与 118 首稿引用拒件均保留，以限域状态件与 r2 为准。实件及私有日志不随交付上传。[C058][C059][C008][C060][C061][C062][C025][C005][C045][C063]

## 现在需要负责人决定的事项 [C001]

本轮不重复请签。B1 定位已收，不补发或重开。[C013]Wayformer 真实条件齐后先送冻结及首读，Dense 后续和 MTR 按各自就绪度分签。12/19–22 与 12/21–22 仍作加速目标，优先兑现具备正式资格的一线。[C001][C012][C005][C008][C017]

```claims
C001 | sha | T5\cl_mainline_next_after1314_20261217\NEXT_KEYAN10_AFTER_CL1314_r2.md | 8c6c41d8527382fff80a29263613c3fc462ad0a21f686fef0d2806302e445d36
C002 | sha | T5\cl_mainline_next_after1314_20261217\CLAIMS_NEXT_KEYAN10_AFTER_CL1314_r2.txt | 1c0dbf0351b8c1333fafa80258357f5f18f754dc3b9012cd3c431c3eb07cef87
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\ADMISSION_CL1315_DENSE_r2.md | a8664739374e37af7cf938b73eedd8246f96f482120edf1e1adace77925dd150
C006 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\RECONCILE_CL1315_DENSE.md | e2c10d4ef23056b38c4c620e6f2dd5cbc060604b8eab086f712853133b8b27d0
C007 | sha | T5\cl1315_keyan10\work\rv3.txt | a54fb80223f4a2bbc75fae9a97f56dc72055befa9328848a2c0261b0986ca237
C008 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C009 | sha | T5\cl1315_keyan10\TIME.txt | 6c8140fb3f57ddd36ffe49d0bb9b283dc4f560e8eb4e81fe27b8798cc34d4ee1
C010 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1315_mt\records\observation.txt | 8acd4276ae25e19b08053a76bb4ff24307d49d78df127a516b60db788e85fa69
C011 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\STATUS_CL1315_DENSE.md | 9faec031098d61aa7a16386d3c9d936d4b53b5bcb10dbbfc04f11489e9d339f5
C012 | sha | T5\cl1315_keyan10\OWNER_CL1315.txt | 8b03bad8da497f493dfbd74bfc417b046aee474172db0ca0703046c7b4fad418
C013 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\REGISTRY_CL1315_DENSE.md | 81ff38024940adeaad783f0283eccf1d13fd969c14f852ea5ec0b4bebf089cad
C014 | sha | T5\cl1315_keyan10\records\tie15.txt | ace98caefcaed8b5ee1e6b0c5abc03427e5dcbd6195dbcb60c34157e240e8859
C015 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1315_schema01 | 0d32ae4021ae259debfddea814fb48450e3273bcb6a405f52c4bada3a6ff1830
C016 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\DELTA15.txt | d29fe48d9aef551a43a6b9c6bff2fe318c5881c1f20af91cc687458c624b845d
C017 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C018 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C019 | sha | T5\cl1314_wf9_parent\RECEIPT_WF9_9654.json | 7f8a85ef180ac5dd356d5bfae7390af2846a62f826a46cef043c407d4196ada5
C020 | sha | T5\cl1313_keyan10\work\WF_RECEIVED.txt | aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570
C021 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C022 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C023 | sha | T5\cl_mainline_review_1314_20261217\REVIEW_CL1314_r2.md | 43d9fa6d06a4b5554b9893947fe0d032b546a76bacd29da92971dfc0d33d80c7
C024 | sha | T5\cl1314_hp_origin\HP-M-CL1314-a01.exit.json | 4bddea4bfef7c05f218d85f6e6065c092368b984f1e9a2e3663fca541701636a
C025 | sha | T5\cl1315_hp_origin\STATUS_PHASE_CL1315.md | 56ff2731ccacf878560ce17dfe715d134bd874910a4940184636b651f3399ef6
C026 | sha | T5\cl1315_keyan10\work\rvhp.txt | 6c312f190ae4a8699c6d3dd7ae7d9a795addd4efbcc0d73d7727f7cf356314d1
C027 | sha | T5\cl1315_keyan10\work\combo.txt | a0f5e8c7a5f088a945c67e86c7e727a0d418875aa12042e7e42dda9816677c69
C028 | sha | T5\cl1315_hp_origin\phase_handoff.py | 14fcb7efbe1b24baa66a1056cefb7715080e2d62a9a6a88ed864271e56e95bba
C029 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C030 | sha | T5\cl1314_hp_origin\HANDOFF_CL1314.md | 0496ff1a0e3c19d32f6f3de2dec4079cd3d2c2b107213b7666704ab098d64b91
C031 | sha | T5\cl1315_keyan10\work\timing.py | 4f19f1bc4625a9c2e527ccd76d6b495d3c4bd566a9bd62d14b302bf732540c08
C032 | sha | T5\cl1312_keyan10\work\check241b.sh | 687df83c3e5e7f9e8f58d607aa9f3e22dd354135f6014a04f574d92490a0dcd7
C033 | sha | T5\cl1312_keyan10\work\limits241.sh | 1523d6a5167d94a8046e8b9bfddfb27d0c408ecdab57af88a9eab58adfdaf872
C034 | sha | T5\cl1312_keyan10\work\own241.sh | 9d93b6325fd7a330ee905dcfa77804289f53eb4cbdeb413c29092783a5162e88
C035 | sha | T5\cl1315_keyan10\records\audit15.txt | 1ac6a9896c292954acbfc891b1bc9f125ce737d9b6463dfab782a8c2f5b64d90
C036 | sha | T5\cl1314_keyan10\SUMMARY_CL1314.md | ac6768aafdd80241cebb27c033a00a238f33166a47aaa73093debafefe2b1389
C037 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312005_139.out | 0a6185035a02d00eb604970de6b9c2a6914b94c7cac497722a179f46efbf25e8
C038 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1314_mt\SELECTION_07_CL1314.json | 83133977701b558fcb9a7301005543ab920db6dcdead1d4a0267dbf74ab6c38b
C039 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\site131501_139.out | 687b63105b2a7266b0a61c6cc50556efaf4da6e4cbd71e887dac0db528e29309
C040 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1315_mt\bind_parent.py | ca066d53865b9184a697c8d011a4f579bd87565c5b480240b7a682173aafb8f0
C041 | sha | T5\cl1315_keyan10\work\rv2.txt | 1dc56d06491990e9c283b718e217b32830b6d1cc9feed505ef2d8665cfe69067
C042 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local\HANDOFF_MT241_CL1311_r2.md | 9d597e388a64fb875dc9dc9eb4411a540fe4f8974b3f6db70cffd8e56e54a783
C043 | sha | T5\cl_mainline_review_1314_20261217\OBS_CL1314.txt | 69ccfb64849065ac8a7b35980cadbdb80b3942d3e6168d46b57018b09ddb9501
C044 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C045 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\CLAIMS_ADMISSION_CL1315_DENSE_r2.txt | 8ac7a8270f6c76a9cb16c0eff28326fda94f30fe36802d56b99a66a4be5f3061
C046 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1315_library01 | 25bc2bc7a9fbf920794cf0e31f85c0d270165a03dc5a3b0aa8964b1fd47ceae7
C047 | sha | T5\cl1315_keyan10\records\OWNER_B1_LOCATORS.txt | 82b4f6d34d0f8e5fbc1a2eb3c83ddc530fd6511c6e0d30ad8957159f3dcc24d3
C048 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1315_registry01 | 514cb36d9571642d190add7d4463e5c3c89c43a6d8e390d1f1e4d8491c061bb5
C049 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\schema15.sh | 1340b0cf45956978699e165f4eb4d49fa8eb54721ba9a7eb430c64abecf3756d
C050 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\REPORT_CL1314_DENSE.md | 805ee2d2227588d8630822f617578836773c4febad6e675ccabe0c64766a8aaf
C051 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C052 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1314_mt\REPORT_CL1314_r2.md | 17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054
C053 | sha | T5\cl1315_hp_origin\records\audit.txt | c10a6c4249a00cbc15390104a8aab26a4c6cdbac1ca7ffaa33c69c02497fe9ac
C054 | sha | T5\cl_mainline_review_1314_20261217\recheck.py | 4e61aea1661dd780dc8cc340618e61f168672bc7918dc9ea5c1a13f4c0370c4b
C055 | sha | T5\cl_mainline_next_after1313_20261216\NEXT_KEYAN10_AFTER_CL1313.md | 0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be
C056 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C057 | sha | T5\cl1315_keyan10\work\audit15.py | 250ee180ca9b3dd2a3228ec76f25e5e6a84bf42d5cbfffdd2f228ec5808bc325
C058 | sha | T5\cl1315_keyan10\work\session15.py | 8e9d31f053727956994d08a2ec0778ee6a95c8b1b4c695e10bb5620ff283f579
C059 | sha | T5\cl1315_keyan10\records\session15.txt | c2f5db38c1ef19e6860b31942d087443a5653b2b25f4f0a7fa05b311ecee1e78
C060 | sha | T5\cl1315_keyan10\CLAIMS_REQUEST_WF_CL1315_r2.txt | 6b74cfe0b16808864d2b460abab3bfa72d8146a14349029461dc636dd9f9ea93
C061 | sha | T5\cl1315_hp_origin\records\gate.txt | 76e6bdc6176b9542e38ab23b7f52e3ec3c6facea5a4453527bbb4e37248ed4fd
C062 | sha | T5\cl1315_keyan10\CLAIMS_REQUEST_WF_CL1315.txt | aaef4570bc4b01ff25b1dcb0934c356a6c3123f73d272121e24d6fbfb5ec5c70
C063 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
```
