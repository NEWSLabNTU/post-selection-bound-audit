# CL1312 · 本轮完整交付与主线可读条件 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-16 22:32 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**本轮没有新增可写入正文的正式效应数字。** 现有实测支持更新计算进度、容量和通道判断。事后能挑到更好对象，不足以证明决策时换对象优于同信息输出修正。AutoBot 多对象 WOMD 沿用原结项。[C001][C005][C006][C007][C008]

**目前需要负责人协助的只有网络核实。** 142 到 241 的 TCP 43132、118 到 241 的 TCP 43133 在各自监听期间连接超时。请实验室确认这两对指定主机和端口能否直通，恢复后再核原通道。不要求管理员口令。不推断故障原因。两项均无实件传输、部署或正式预记。未改路、未用 PC 或网盘中转、未重试。原批准的甲乙和 A、B 不重送。[C009][C008][C010][C011][C012][C013][C014][C015][C016][C017][C018][C019]

## 运行与接手 · 12 月 16 日台北时间

| 主线与原端 | 实际运行、收货和验收 | 下一步与条件时间 |
|---|---|---|
| MTR WOMD · 241 GPU0 | 22:27:45 原进程 1002362 共卡在跑。C 的提交、证书和诊断均 3,095 窗，逐窗计 1,717,400 / 3,150,786 动作。末次整批日志只到 3,050 窗，未收货。[C020][C021][C022][C007] | 续跑首个新窗后 49,718 动作耗时约 8,568 秒，按此速度约 12/19 19:03 算完，原回读和验收另估 90–180 分钟。保留 12/17 06:00 状态核查。[C007][C023][C001] |
| MTR WOMD · 139 | 22:28:06，release.py 原收货 cl1312a03，07 F 为 4,773 / 5,858 窗，2,577,628 动作。原父子仍活，退出零仅属收集器。未见 F 闭合或 C 提交。[C024][C025][C026] | 按 20:58:32 和 22:06:12 以来增量约每秒 477 和 511 个动作，F 约 22:47–22:48 算完，另加回读。暂维持 07 完整收货后 08，详下。[C007][C027][C028] |
| Wayformer WOMD · 142、241 | 原 P7 全 39 项、WF-T、科学登记和乙制表行政收货保留，原顺序偏差及追认不变。六件留在 142。新甲未启动。[C005][C029][C030][C031][C032][C008] | 甲与三读定版可以并行，WF-O 按 241 原队列接卡。过门私表用途已批，正式第一读未批。无法据前向时间承诺出数。[C011][C033][C034] |
| DenseTNT WOMD · 118、241 | 21:52:44 原子集 190/288，06 总检成功，四个 GPU 进程。B1、B2 未见起止，B3、B4 无实件。[C035][C012][C019] | 近四和八片推算 12/17 12:57–13:00 算完。若立即交卡且无容量停顿，生产约到 12/18 03:21–24，再加实际 I/O、复核和交接。[C035][C033] |
| AutoBot 多对象留出 · 原端与 CL253 | H0 已闭合。HP07 本机 11 项接口与差异独审通过。H 尚未开，CPU 三颗均未实核，GPU 未启动。[C036][C037][C038][C039][C040][C041] | 等 06 验收、放卡和资源隔离齐备。H 与前向连排，不为等卡开件。Q6 独立暂停。[C042][C041][C001] |
| NDPNet WOMD · 243 | PC 21:57:43，主机 21:54:19，N1 三颗各 48、12、0 片，N2 仅 06 为 27 片，分母各 48。N2 s26 全长与前 30 帧峰值约 46 和 23 微米，首选无变化。[C043][C044][C045][C046] | 不抵销 s01、s14、s17 原反例。原队列继续，三账与缺格保留。V 不降，噪声暂停。无噪声主读仍需独立补足历史环境。[C005][C001] |
| MTR nuPlan · 142 GPU1 | 21:58:45 第 12 轮已存 33,096 步，日志 epoch 13 批号 848。[C047][C048] | 最近一轮和四轮推算 12/20 09:56–14:56 自然完训。08 不恢复，无留出读数。[C045][C046][C001] |
| Wayformer nuPlan · 241、142 | 7b 的真实根、父端、观察与签收仍缺，142 授权投影与物理摘要未齐。现有入口限原范围。[C005][C001] | 先核相应身份、隔离与前序，首次成功锁号，三令未发。133 于 21:57:33 另有三进程，不干预、不拆臂。[C049][C050][C005][C001] |

## 139 的决策依据

**当前不提共卡申请。** 07 用 a0008，08 用 a0004。139 原端 21:53 的 NVMe 扣 07 余量后，离 08 的 F 约差 53 GB，所有可疑似腾挪分支合计约 9 GB，未确认任何可释放。按该次容量，原选择器将 08 两臂置于 home，连同 07 留存预扣后仍约余 209 GB。可直接接续，等待清盘无已知完成时点。短采样 home 忙约 2,205 毫秒，整机 I/O 等待约百分之七，不能归给尚未启动的 C。保留 07 两臂、实载、诊断及原入口。[C051][C028][C052][C053]

- LATEST 第 25–55 行给出敏感性计算。顺序纯计算的原代理止于 12/19 09:12。每颗收尾假定两小时、08 F 回读半小时、交接 15 分钟，则 07、08 分别约 12/18 05:46、12/19 13:56 闭合。06 按本次续跑平均约 12/19 21:03 闭合，三颗取最晚。赶上原顺序计算需约每百秒 678 个动作。[C007][C054][C001]
- 假设改动及复核两小时与 07 重叠，先 07 C 与 08 F，后两臂 C。各保留单跑一半时纯算持平，靠重叠收尾，07、08 分别约 12/19 08:35 和 11:11 收齐。各留六成时分别约 12/18 23:39、12/19 02:15。计入 06，两例都提前零小时。等比例时仅 139 两路合计约达单跑的百分之九十五才打平含收尾路径。若只留四成半，139 反而慢约 192 分钟。共盘、返工和复核加时会吃掉余量。[C054][C007][C023]
- 06 近十窗只含 1,796 动作，若持续则约 12/18 11:30 算完，这时两例可使三账早 165 或约 701 分钟，但正式可读仍取三账、训练校正、冻结与读取许可的最晚时刻。a02 本轮 #9630 补齐 pyvenv 和 165 份源码等身份，36,854 名单沿用。尚缺当前 407 映射、实载与隔离、逐颗预测后独立配对和制表。HP07 与已排 O 之后，预测代理约 56 分钟。[C007][C055][C005][C056]
- 进入 C 后按原收货核 F 生产与回读零退出和四摘要，再取连续不同规模提交、累计和近段速度、显存、利用率、CPU 和磁盘等待，与同刻 241 重算。无实际共卡实测不声称净收益。按原合同逐颗核严格超 1 mm 的三类并集和明细、首选次序集合、A 及 W。06 原 32 窗逐字段对照，旧 medium 的 718 与 5,140 分列，不补算。[C001][C028][C051][C005]

## 能写入第一张正文表之前

**Wayformer 还有四步，前两步与 O 等卡重叠。** [C034][C057][C011][C006]
1. 甲受限收货。#3240 在 22:21:29 发起连接，#9632 在 22:21:25 至 43 确实监听，双端超时。原版就绪标记半写和退出竞态已修复。r2 的严格 zip 不支持本机解释器，r3 先核等长再配对。只用 r3 和对应技术复核件。无新鲜匹配的双端记录不得进入部署。[C014][C015][C058][C059][C060][C061][C062][C063][C064][C065]
2. 科学稿第 164–170 行要求三读一起定版。首读已接独算、36 列、两类供体、置换、原门及同流正文汇总。零通过参考与门输出已修正。正控修正元组和九切点，待确切运行绑定、容差、正控实做、三读全链及独算审定。搜索六带须齐，重测保留已知负上端见证。补写后两读判句和曲线摘要拼接，人工边界核对通过，仅覆盖判句和拼接，不证明实际噪声统计。[C006][C066][C034][C067][C068][C069][C070][C071][C072][C073][C074][C075]
3. 06 释放后 HP07 优先。若不影响 HP07，空档插入 O，三颗 445,404 动作、六个清洁解释器，纯前向约 11 分钟。当前尚缺甲和代码闭合，不提抢先。[C076][C033][C077][C001]
4. 另签正式首读。先核三颗非标签完整性和 O，受控核 5,867 至 5,858 的九项原生例外，逐颗通过门才用乙及 12b。未过门不打开，正文不等辅助结果。[C011][C034][C006]

**DenseTNT 还有四段。** [C012][C013][C019]
1. 放卡前核 288 唯一片、三颗成功总检、双路退出、实际释放。22:18:01 两盘 42,352,005,120 与 59,232,464,896 B，按最低开销三颗差 3,332,114,824 B，两颗余 16,000,001,826 B。若保持且 B2 独立合格，先 B2，收货后重测配额、块、inode、峰值和整窗，能三颗则同批，否则 06、07 后 08。[C078][C007][C079][C080][C081]
2. 三颗 B1、B2 全收后逐颗 B3。118 保留六路 60 帧和原分数，241 接前 30 帧，三颗按块至少 29,030,141,952 B，另计索引和峰值。241 #9629 可用约 1,333 GB，不等于保留。首次包装器在 SSH 前拒绝套接字半关闭写法，保留记录。未改守卫，正常关闭版本唯一一次现场连接于 22:26:28 超时，#9633 接收端也超时。[C019][C082][C081][C083][C016][C017][C018][C084][C007]
3. B3 三颗均独立回读和双端闭合后才进无标签 B4。七项入口独审通过，排除 profile_ab。[C085][C058][C012][C013]
4. C 私表单独受限接入，D 的 B5 核证与实际激活分开，E 的 T1 和 E9 分开，均未批。保留 CL1205，不拿 B3 传表。若上述条件先齐，DenseTNT 优先送读。[C086][C013][C034][C008]

**AutoBot 的直接障碍。** 241 #9634 可用内存 119,304,912,896 B，扣基底和三颗数值数组情景后余 37,563,375,881 B，未覆盖全部十项、CPU 私有峰值、GPU 开销和同时占用。无交换空间。仍核有效配额、隔离、无写者、只读描述符、原端认证和逐件计次。单父端 15 件与三颗 CPU 的 56 项、17 键、23 投影通过后才准逐颗开权重。[C087][C020][C007][C036][C037][C039]
- 原摆放和统一摆放各 9,446,433 行，重选至多再加 36,729 行。若按 06 续跑均速和两小时收尾且立即接卡，中速前向约到 12/21 03:26–03:32，慢速前向约到 12/22 05:56，另加 H、读写与收货。分报历史复现、摆放和总变化，固定选择、首选、出手、组合重选及两项点值偏移上界。无标签不能判收益符号或双带。[C007][C041][C001]
- 更正旧交接第 28 行。原父端构造时已在读者第 240–242 行开始摘要。候选改为 begin 首次内容前唯一外置登记，删除构造后重复调用。离线拒绝、回执丢失及不明均零内容，成功只登记一次，目录和文件分别计次。未接真实 Q6，不外推 HP07 例外。[C088][C089][C090][C091][C036][C092][C093][C094]

**正文口径。** 同颗同窗同折同支持，ADE 减少为正，单位毫米。按同一配对重抽索引核 B、W3、B−W3、W4、B＋W4、W2、W1、B＋W1。W4 对应 N6 相对 C-eval，W2 对应 S 相对 N6。保留逐颗和合并、负值、缺格与未定，不拼区间端点。F0 的 36 列和 K31 的 29 列分别标明。大位移与大收益分开，集中度不新增读数。本轮无法把 12/19–22 或 12/21–22 目标当作正式交付日期。[C001][C006][C095][C096][C034]

```claims
C001 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C002 | sha | T5\cl_mainline_next_after1311_20261216\CLAIMS_NEXT_KEYAN10_AFTER_CL1311_r2.txt | f4020fa32c2f8e0df1cd087a7e8ca9558fdd77f53cc5fe3809161210423a2d4e
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1311_keyan10\SUMMARY_CL1311_r4.md | 924cf7f53e31d0f0b0279ba8228449e054c23c99082dd94ca38eef04dd384ab8
C006 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C007 | sha | T5\cl1312_keyan10\LATEST_CL1312.txt | b0be35f24b91655bdcf08ec7c60aaeb3f42474a3dad9a55446e3fe9cd4620d4e
C008 | sha | T5\cl1312_keyan10\DECISION_CL1312.md | c2389587323b6bea80bdcbec6e45da70e004cf290940a094e4ede39710e5338a
C009 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C010 | sha | T5\cl1312_keyan10\CLAIMS_DECISION_CL1312.txt | f0c3e2bb8c83a3ae0666ba4b1ae5264cae83fa8dfe36953302bbf153eabb003f
C011 | sha | T5\cl1312_wf_restricted_handoff\REQUEST_WF_HANDOFF_CL1312.md | fada3b3a1552231d153454181ff7cfb802c73a838c78736ba0b5a56d0ffee7ac
C012 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\REQUEST_CL1312_118_r2.md | 64a76db4e64728e691f2e531276b641ecedfd84682e4634b2693efd72cbc9ece
C013 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C014 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3240_10.2.15.142\stdout.txt | 36b593e83f8654957e8f1a4c9a09bd755e15c20f1f1b16dd50b3411ba5bf4edb
C015 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9632_10.4.42.241\stdout.txt | 152a68576589325184e2087f0c096ae8064343fb1e45f19139be80a7ccb48a51
C016 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1312_tcp118_r2_01 | 60ea70c6ab54a4c1cb6462d7e91bbbadd11b766aae3a7277badba1bf7fe21749
C017 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9633_10.4.42.241\meta.json | c9f7121e15f1ef1b5b42d1a99c1e445ef9ee178a53e76af3d1de5ffd573dbac8
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9633_10.4.42.241\stderr.txt | 50e448d47213248c3a6569cf8887377ba2a535d1cd259102b72ceb49365f99aa
C019 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_AB\REPORT_CL1312_AB.md | ed491b3109ea460b36bba151f79c40fd205d1a5342f5de75df8efd5475b9257e
C020 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9634_10.4.42.241\stdout.txt | f1f9c2fe73665dc413615261efa5b4dfda9960a337f72c30932e1fa299656319
C021 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9634_10.4.42.241\meta.json | fa094ac6ee8b5e60c72e8c4fa30547f71f3681092d7351252aaade3126f4e778
C022 | sha | T5\cl1312_keyan10\work\check241b.sh | 687df83c3e5e7f9e8f58d607aa9f3e22dd354135f6014a04f574d92490a0dcd7
C023 | sha | T5\cl1312_keyan10\work\update.py | bb16e4778a2f9289e4447b7f29bafa3532427fcc0e99852526035102d61f2c01
C024 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\release.py | 36e4129b1851de910696fc3f5cc4bc4197505158b69ea4bd615f6b0acb6bded9
C025 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07cl1312a03.out | 090ed82c39ebfd01a2907563bc187ca48afcba7b605b5caca014f732bb157fda
C026 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07cl1312a03.status | 788ff393231a3869b9c8b0402898adb5be132451f0255fffe49745c078f58269
C027 | sha | T5\cl1311_keyan10\OWNER_139_CL1311.txt | 102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae
C028 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C029 | sha | T5\cl1311_keyan10\FREEZE_WF_CL1311.md | 1cb79c731bb68b36619530ca02a5e4e39025860b212bb6a5833ad3fa23a26fbb
C030 | sha | T5\cl1311_keyan10\WFTABLE_RECEIVED_CL1311.md | a5f8fe94c809ceac8b665f0002c72667b59f0c466eae5f79e4c0c0116f54d551
C031 | sha | T5\cl1312_keyan10\work\wf_direct.txt | 79a63765091e5a9a279ed936ed95a20a68efa90338f94ceccaa4885bab400214
C032 | sha | T5\cl1312_wf_a_site_r3\SITE.json | a19c19d0c401d63e7a18e4133583079d32f3fb69c243362dbe3c97f59c4644b8
C033 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C034 | sha | T5\cl1312_keyan10\READINESS_CL1312_r3.md | a74e3b9b81802e0f7a5815d769294b8a246f29e4177c05555144b7c9aa5ca346
C035 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\HANDOFF_118.txt | ca2e07c87b9634fa2ab9a4386f211ec465a475d528b2b7e80f5e7bc2baa6f196
C036 | sha | T5\cl1312_hp_origin\HANDOFF_CL1312.md | 5f19743942de33c762ba04c877f9a040cbc56b5957ad81d69005c4d67cc6d7aa
C037 | sha | T5\cl1312_hp_combo\HANDOFF_CL1312_r2.md | 25a4a56907db51b83beae4b2d581154a2a84b7ca517adaa98f14deb2b66f3ce9
C038 | sha | T5\cl1312_keyan10\hp\pins.tsv | 9eeb971c100f422f6cbb212e87e94eb395203db1ec9581a426610599c36347b8
C039 | sha | T5\cl1312_keyan10\work\hpv.txt | a417e0452d76fdd5feb5a7a2d8fd98e8a200a45a5005abebb5ae6452b17f8109
C040 | sha | T5\cl1312_keyan10\hp\desktop.py | c83ba17dca7151fa7cca6361ec283e8cb0b07ecebfd360d6dbda479def6d6eb8
C041 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C042 | sha | T5\cl1307_keyan10\OWNER_HP_CL1307.txt | 694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6
C043 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9616_10.4.42.243\stdout.txt | 3e08bb26c18883fff78ace9ec0375a6d51526f35bbaf9e8715c140c517cfe8bb
C044 | sha | T5\cl1309_keyan10\work\check243.sh | 01a876838e32f2fa00b4d586110eb3f588ed05e66028d1426d97295d1fe4b65c
C045 | sha | T5\cl1312_keyan10\VERIFIED_CL1312.txt | 5f5f18caf32f666661ef5aa3b7de219f6371fdec2416a27e8aa0430efba08c74
C046 | sha | T5\cl1312_keyan10\work\closed12.py | cf50340e74bbf43f33d595e3414ebd500f244031090c4c75ccb3fcf29fc808f6
C047 | sha | T5\cl1312_keyan10\work\obs142c.txt | ff26bdf8fe6a54429de0d85cc9abb81f207ab9f8e36ecff4ced2b38782659fdd
C048 | sha | T5\cl1312_keyan10\work\check142c.sh | cfe1d109c2e35d8ff9ab8b00a7028d3faa5a8f1e0bf18a264c36fe24f85763e4
C049 | sha | T5\cl1312_keyan10\work\obs133b.txt | 8a4f771fa88b37a1a443518ab0bb7bbf937f878d373b74a2c6f4c86791a3975e
C050 | sha | T5\cl1312_keyan10\work\check133b.sh | 43ce40836a515e9dd9508f04f780a42a0b2b15bfa683515c75f9652fd1d6cb51
C051 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\REPORT_139_CL1312_r2.md | bdc3e5ef20c21b12524fa7b88b2e95704ae8f4462949be68e3d0fe4660dba872
C052 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\control.py | 756da731da80f99d1e48e3ae1d21129e7f9fc70e8dffda58b23ba3901f747390
C053 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\site139.py | 63511c25f031363ba6bb3619e8465b4b9a2688982680198697808e316c052afd
C054 | sha | T5\cl1312_keyan10\mt\compare.py | d4e258cafecd4eca33ddc0d07438cebb11f20a75b4da295060d3d9e2bc9672a0
C055 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\REPORT_MT241_CL1312_r2.md | 2afea4be7c1c50013aa944d4a4a26287f5e395221998d9f4f51343c1f218d4b5
C056 | sha | T5\cl1308_keyan10\mtr\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C057 | sha | T5\cl1312_keyan10\CLAIMS_READINESS_CL1312_r3.txt | 6ce164943ebba4c685e0d896f8aa622409a2e5b0e9499c13c0478e59e71d0d1a
C058 | sha | T5\cl1312_keyan10\work\end_review.txt | 5ca70df02cae7e601f827769178cec23843f3a81309d325f3c3b0bb5529e1e29
C059 | sha | T5\cl1312_keyan10\work\wf_three.txt | 822833192219ebde0226750eed6ae154373fc55cfb754a98b6330a2ff9ae8e30
C060 | sha | T5\cl1312_wf_a_site_r3\CHAIN.json | d3e469e426a7ae328b9a6f1be47a8e40206a62f26893a4836e9cf9558a79d4e5
C061 | sha | T5\cl1312_wf_a_site_r3\DELTA_r3.diff | 0359d8c6afa472ad497f125e6c3a7bb9924de42736357e2cf4e2fae6a5cd04de
C062 | sha | T5\cl1312_wf_a_site_r3\pc.py | a8eee57d6227e362d441af92f0aac86e903fc8df557d7185d59b423391e79a2e
C063 | sha | T5\cl1312_wf_a_site_r3\link\DEPLOY.json | 11603ba287222d7efd972eabca32ef60deead630394cc27fa817f20bb8f5e3db
C064 | sha | T5\cl1312_keyan10\work\wf_review_three.txt | 4a4972d2c74c39a957db9242ebe5c21685ddf1325473619ebd4c4b1256d88bbd
C065 | sha | T5\cl1312_keyan10\work\WF_A_r3_static.json | 03eb2e67b908d6f7634eae9e2372da102c2f78980419788b19dcbe7959999ca5
C066 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C067 | sha | T5\cl1312_keyan10\wf\inputs.py | 9d8b81dc58efa02d2c655225d771a08e38bfc26b32a1c427b5322ed64cf2db67
C068 | sha | T5\cl1312_keyan10\wf\paper_r2.py | 72d57efd0f7ca7ae46f2aa7f3a90e31909523c0806fa82b3f42c87ab6b969858
C069 | sha | T5\cl1312_keyan10\wf\MASK.txt | f9c731defc8922461a87dced95a786cf40939b9dbebc94cfaf2cf9b887604546
C070 | sha | T5\cl1312_keyan10\work\rv3.txt | 8eb9789464fb3ca9cc9f6bb979bd1d4a9b93ae1fdefc6b2e13ed94673a62970a
C071 | sha | T5\cl1312_keyan10\work\rv4.txt | b404416cb2fd6138fcd4f1d82cb74c75bfbcd641693e2f533bd6b45368459d54
C072 | sha | T5\cl1312_keyan10\work\fixture_closed.txt | cacb5e3a4424f27a5a5f952b9f360edc014353a343a5af589de33108b4c23095
C073 | sha | T5\cl1312_keyan10\wf\auxiliary.py | d05ef82ea53666db22f522e1c7fe1167148bed93134e44e948b50da910b258cb
C074 | sha | T5\cl1312_keyan10\wf\check_auxiliary.py | 2be67efc47d82bda26b44e4fa72ba39af788d836e2032141f4aee7f4ddbea0bd
C075 | sha | T5\cl1312_keyan10\wf\AUX.txt | 6fa76a11492ea192dce1f7eecd2cc0eee48d5554a3585e3c0d435304a2f697da
C076 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C077 | sha | T5\cl1311_wf_origin\WFO_POSTBOOT_9609.json | 40d2cc2b01c36a2a7fa0a42ecb3f1477cd1159eb98c9479622e145fe542fd5af
C078 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1312_quota118_01 | 111058118c8110498c76bfa090e6a468045b867858f96c84b52a49cfee3fab13
C079 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1311_118\PLAN_CL1311_118.txt | 2bbd5c43e9d85c592c55efa10f32864ddd1b4e3706d397c3b81ad53ec2a05b6c
C080 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\parameters_r2.py | 6bc5807fb9673555c2012789be860d5ab25e339cbbcdcd99fd57cc30bd2f1f41
C081 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_AB\ENTRY_AB.txt | b3c16a629cef22de24de60075e03d48655215bf1992b92bb7a0b2e45d5d43d6a
C082 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_AB\CLAIMS_REPORT_CL1312_AB.txt | 77cd39e47e9b9bec1704309d3e99fde1fa58eed1997c3a2bff789fb13dbed07b
C083 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_AB\records\tcp_reason_r2.txt | 8660c0e237e4468c05f4d26de353602ca901f1dcbb392055af850a659e100b04
C084 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9629_10.4.42.241\stdout.txt | 751f9ece53cba8dba2c13c398fc99064217701b4a20f5763d21c8ea054767b8c
C085 | sha | T5\cl1312_keyan10\dense\transport.tsv | 91da3eecc33786657a667cbbbdcd22d1eba5792ddc4d5c2de7e91e1f1b06c43f
C086 | sha | T5\cl1312_keyan10\dense\next.py | 0cf80c295d9de4aa987deed9eb25363fd2d5285c666b61af37817744b0274098
C087 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9615_10.4.42.241\stdout.txt | 7e333634e01110622bc9ba76bdf5c5b97d9707c984f68c0244f24b7847f8c5d9
C088 | sha | T5\cl1311_hp_origin\HANDOFF.md | 110118ff5d8240bd4d4ebf4123476d40de121bad9a0547af61ea5d3440ab8ad8
C089 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ho_label.py | e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
C090 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_reader.py | 1c86cd8ef89e1339a6270cdb56910468db3ab55a8bf2268c280e699bb912d85f
C091 | sha | T5\cl1294_autobot_service\ENTRY_CL1294.diff | 20a13c89ef34296e31950bb57841da7100e3cc418a5658f1358d245ef59bbd99
C092 | sha | T5\cl1312_keyan10\q6\ORDER.diff | aa7100648bc10a2a811a293f0a2212612cc6f452faf360df5e030692a770fbdb
C093 | sha | T5\cl1312_keyan10\q6\OFFLINE.txt | 6d55dcf2e38269ac3ef8ac7ed879d445d565dbd7a461caa7ed5169834eef2b61
C094 | sha | T5\cl1312_keyan10\q6\offline_order.py | bf4303241e7870ed8ce03aaaa8f2e6694aaaf5a2d16551d4a835ccf18bc713f8
C095 | sha | T5\cl1311_keyan10\reading\r2\same_pass.py | ca6a1f34fb8b3013810d8f97f00fc6869f155dfa15fc606d237bd7f9b920cf21
C096 | sha | T5\cl1309_keyan10\k31\r2\paper1309.py | b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2
```
