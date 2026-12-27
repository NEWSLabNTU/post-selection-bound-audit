# CL1316 · 五模型主线进展与交接 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-17 18:49 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**新增正式论文数字为零。** [C005][C001][C006][C007][C008][C009][C010] 目前能写到 AutoBot 单次替换，匹配供体保留了大半事后空间，同信息修正有收益，换对象再增加的收益在 nuPlan 留出两带高于零、在 WOMD 带含零，尚不能推广到其他架构。[C011][C012] **最急的是 118 的 /home，预计今晚 20:20–20:23 完算 06，按 18:44:44 台北盘面，07 仍差 735,497,216 B。** [C006][C013]

## 八组合进度，日期均为台北时间，空缺不补零 [C001][C005][C014]
|组合、主机及接手人|实际启动、收货及论文证据|下一个依赖及可读时间|
|---|---|---|
|AutoBot nuPlan，241 留出原端、CL253、科研（10）|旧单动作供体比 0.771，修正 +2.530 mm，换对象再增 +3.794 mm，多对象 HP-M 已核 14,451 件，H 未开、未预记。[C011][C005][C009]|确认连续时段、排写隔离与资源后执行 HP07，连 O 中速约 12/20 18:26–18:32、慢速 12/21 20:56，另计 H 等开销，正式 Q6 另签。[C015][C001][C009]|
|AutoBot WOMD，原端归档|旧单动作供体比 0.791，W4 +15.406 mm，W2 +1.209 mm，多对象未定已结。[C011]|保留原读数，无重开或新增用卡。[C001][C011]|
|Wayformer WOMD，241 GPU0 原端与 CPU 读取端|原生产、WF9、人工正控、六件训练表交接已结，首读实际调用链独审静态通过，O 和首读未启，三项论文问题均缺正式值。[C005][C001][C008][C007]|原端核准现场并收 O，若先接卡约 12/19 12:03 完成净前向，另计读写、回读、签署和首读，CPU 时长未测。[C015][C001][C016][C017]|
|DenseTNT WOMD，118 双卡原端、241 接收端|B2 a01 首工退出 5 保留，获准替代 a02 于 14:08:04 外层 0，六退出三独算已对账，B1 14:29:59 启三颗同批，06 已登记 4,144 窗、2,380,371 / 3,299,254 动作，未见分路退出或后两颗收货，三项均待新源。[C005][C013][C006]|盘位通过才可能 12/18 07:48–08:09 算完，叠加历史转运代理约 11:47–12:07，另加三次回读、换颗、对账、B4、私表、切源及首读，不能承诺读数日期。[C006][C018][C019]|
|MTR WOMD，241 与 139 GPU0 原端|241 06 C 连续 4,035 / 5,858 窗、2,204,773 / 3,150,786 动作，139 07 F 全读两退出 0、C 1,162 窗 678,956 动作，08 未启，未作全窗科学验收，三项均缺。[C010][C005]|06 续跑累计推 12/19 09:52 完算，07 C 累计推 12/20 17:48、顺排 08 收齐 12/24 19:20，较慢情景见下，另等训练配对、独算、验收及主读。[C010][C015][C020]|
|MTR nuPlan，142 GPU1 训练原端|沿用复核第 56 行 18:13 第 20 轮记录，07 未收，08 不恢复，未新增三项比较。[C014][C001]|自然完训推 12/20 02:31 或 07:24，留出读数未定。[C014][C001]|
|Wayformer nuPlan，241 与 142 原端|7b 首次公开成功锁号，三令暂缓，本轮未启，三项未读。[C014][C001]|保持原签署顺序，未查到可执行日期。[C005][C014][C001]|
|NDPNet WOMD，243 原端与读取端|复核第 57 行 18:13 标记 N1 的 06、07 为 48、28 片，N2 的 06 为 41 片，原队列继续，三项无新增验收。[C014][C001]|保留原 V、噪声暂停，无噪声主读单办，时间未定，133 仍按 18:13 三进程记录，不拆同环境比较。[C014][C001]|

## 118 盘位与后续接收 [C001][C018][C013]
原端 c05_16.sh 于 18:30:15、18:44:44 取行政回执，按 control.py 第 29–40、118–139 行和 storage.py 第 61–68、104–119 行复算，每窗 5,845 B 乘动作数上取整至 4,096 B，逐盘取可用低值加本批已登记块再减整批预算，不再扣 B2。[C021][C013][C018][C022][C023][C024] 第一盘 49,580,724,224 加 6,529,544,192 减 57,357,765,632，含 512,000,000 暂存仍差 1,247,497,216 B，比前次差额多 8,835,072 B，第二盘 46,510,272,512 加 7,392,354,304 减 46,555,235,840，余 7,347,390,976 B，不能跨盘抵扣。[C013][C006][C018] 

若其他占用不变，07 预计可用 47,161,679,872 / 43,554,881,536 B，需 47,897,177,088 / 35,695,490,560 B，08 预计 38,213,091,328 / 33,207,136,256 B，需 38,948,588,544 / 25,347,745,280 B。[C006] 两盘 ext4，块长 4,096，UID/GID 配额查询 ESRCH，剩余 inode 226,485,699 / 111,487,124，换颗前由原入口再核有效配额、盘根、剩余窗 inode 与保留量及 STOP/YIELD，合格直接续，不足留原退出，不换分盘、不降底线、不重发。[C013][C025][C022][C001] 06 累计与最近两次间隔分别 155.72、159.88 动作每秒，整批按 9,897,762 动作外推。[C024][C006]

实际释放 0 B。[C018][C026] 第 28–33 行所核 /home/thsxw/dense_x118_20261211 历史 1,589,305,344 B 包含 N1 和 S0pre 比较依赖，两件历史 PC 匹配合计仅 539,085,210 B，未证现时可恢复，dense_s0pre118_20261213 和 cl1147_118_abd 仍作原生核验。[C018] 同根 mtr_formal_118 的约 6.39 GB 含演练及故障原证，mtr_eval_118_20261212 的作废目录只改名，tree.tar 暂存仅 2,529,280 B 且未复核现副本，无可计入量，旧单件许可已用。[C026][C018][C027] 

B1 三颗独立全读、九退出、B2 同颗实载核齐后沿已批 A 和 B，118 留六路 60 帧原账和原始对数分数，私人 Lab Drive 加密交 30 帧，241 逐颗隔离全读、双端验签和核退出，三颗齐再无标签 B4，无 GPU 依赖。[C018][C028][C019][C001] 入口按 DELTA15 与第 35–41 行，241 目标 womd_recv_v1/densetnt_b_cl1308，18:29:46 /home 总可用 1,319,546,109,952 B，需有效 29,030,141,952 B 加索引、峰值、保留量及额外九个 inode，私人盘初始需 51.42 GB 加竞争和开销、每颗前 32 GB，三颗同一有效期最长 86,400 秒，旧两段速率折 14,291 秒，现有样本未证明有效配额和持续速度。[C018][C029][C030] 

新增 dense/link16.py 第 14–85 行接私域供表、原 ReaderLink 和同遍 PaperSummary，九个切点、十组值和支持数只走受限内存，保留原执行器预记与接纳，未在 B3 携带。[C031][C032] 目前仅本机源码核对，待私域通道与独审，C 私表、D 的 B5 证据核验与切源决定、E 的 E9 和 T1 分项合送，正控、冻结和接收范围按原决定，旧账和 CL1205 不动。[C019][C018][C031][C032]

## 241 接卡、Wayformer 首读与留出 [C001][C029][C010]
status241.sh 第 9659 次 18:28:23–25 仍见两进程，site.sh 第 9660 次 18:29:46 仅见 1002362，1372328 未再列出，原调度及行政记录未见保证时段，不能从一次列表推断放卡。[C010][C033][C029][C034][C007][C009][C035] 06 续跑 6.665 动作每秒，假设收尾两小时约 12/19 11:52，近 200、50 窗分别推至 08:58、16:32。[C010] 原回读、双臂退出、科学验收、实际释放和连续时段均实证后，任一预记前按指令第 30–39 行重判，O 外层和逐颗、HP 预记前均查空卡。[C001][C036][C037]

两项都就绪且首读仅余 O 依赖时先 O，三颗各新解释器和独立回读，核空窗与末槽输入、实际批摆放及同输入数值参照，445,404 动作净约 0.182 卡时，交卡即接 HP07。[C001][C038][C039][C015] HP 就绪而 O 或首读另有实质阻塞则 HP 先行，只有 O 就绪须空档覆盖完整交接，均未就绪不预记。[C001] HP 中速 30.38–30.48 或慢速 56.88 卡时，两者都清场后 MT-a02 训练预测代理 0.94 小时，约 12/20 19:22–19:28 或 12/21 21:52，均另加 H、装载、读写和交接，实际核 407 映射、库、隔离、朝向和容量，训练预测闭合再配对。[C005][C015][C020][C001]

**Wayformer 尚不能报只差 O。** [C017][C008] 新接 bootstrap.enter 第 7–27 行 → original_release.dispatch → launch.main → supervisor.supervise 第 124–270 行 → output.execute，operator_main 第 167–244 行办理原事务和预记，独审核 83 项、运行 76 项、七项仅供复核，外部引导另核。[C040][C041][C042][C043][C044][C008][C045] 解释器和 P5 已对，仍需原端在实际部署核受控根、独立外层授权来源、资源隔离和真实退出，O 收货核根后按原申请第 11–35 行将三读代码与判句冻结、正式首读一起提交，分别生效。[C007][C017][C008][C016]

五个独立解释器先验三颗非标签 F/O，再逐颗唯一扫描，等待真实退出后汇总，受限核心和补充件分存，失败留号。[C042][C043][C044][C008][C046][C047] 原申请第 21–27 行及冻结第 17–19、84–98、164–170 行规定逐颗预记后核 5,867 候选自车第 21–50 帧，九例只核身份和有效位，核排除前分母、5,858 窗及标注覆盖，主独算同遍，不符不补扫。[C016][C039][C001] 原生减 CV 配对 95% 带上端严格小于零才同次用该颗训练表与 12b，两颗以上才合并，一颗只报本颗，零颗留门和缺失，minADE6、Top1 FDE、minFDE6 仅描述，按 ADE 选择、弃权沿 S0，FDE 不重选。[C039][C016][C001]

**HP07 未开 H。** [C009][C005] 18:29:46 可用主存 121,977,995,264 B，扣 HP 已知 74,987,715,475 和 WF 单颗 7,144,328,420 后严格余量最多 39,845,951,368 B，若组合缓冲仍驻留，第二、三颗增量 18,654,918 / 42,229,316 B，第三颗后余 39,803,722,052 B，已释放可复用或重复计入的部分不重扣。[C029][C009][C048][C015] WF 三颗 O 缓冲另核 213,864,216 B，2,000 行与 20,000 行随机索引若整存分别 93,728,000 和 937,280,000 B，按重叠时段只计净增量，获准 CPU 读取容不下就错峰。[C009][C015][C039][C049] 

原端及 CL253 核父端增量描述符至少 13、15、17，外层 10、子端 7，软限 1,024 不代表可用数，尚缺有效配额、全程无写者及别名替换控制、模型解包、库、通信和 GPU 工作区峰值。[C009][C048] 确认连续后逐件预记一次开 H，三颗 CPU 全过 56 项、17 键、23 投影才逐颗交权重，O 和 U 各 9,446,433 行，重选最多加 36,729，分列 H→O 复原、O→U 摆放和 H→U 合计，分开固定数值、首选、出手与组合重选。[C001][C050] 只给 k＝2、3、5 的 S_k−N6 与描述性 S_k−S 点值偏移界，不推出双带或真实收益。[C001][C050]

## 139 降速与接续 [C010][C051]
c1312005 到 c1312006 台北 17:34:18–18:27:54，父 2496744 与 C 4126006 身份连续，3,212.55 秒增加 29 窗 17,151 动作，每秒 5.339，窗均 591 对全程约 538。[C010][C052] 自身 CPU 增 3,120.43 秒，等待读数增零但未证记账开启，读写增 370,065,408 / 299,569,152 B，NVMe 与 home 忙 595.091 / 3,210.272 秒，整卡两端 97% / 96%、进程六变五，自身 SM 12% 仅一个样点。[C010][C052][C035] 缺同段逐进程 GPU 服务、有效等待计数和同工作量不同共享对照，不能定位到磁盘或同卡，不干预、不用 08 试速。[C010][C035][C001]

07 验收后排除共性问题即接 08，不等 06，热输入优先 NVMe，保留 07 原件。[C051][C001] 以累计 9.625 或同段 5.339 动作每秒，07 C 分别于 12/20 17:48 或 12/23 03:05 完算，按各收尾两小时、交接 0.25、F 1.855 和回读 0.5 小时，08 分别于 12/24 19:20 或 12/30 05:37 收齐。[C010] 累计情景并发各保留六成可早 25.70 小时、四成半反晚 12.55 小时，未证完整主表提前，仍顺排。[C015][C049][C053][C001]

07 用 a0008、08 用 a0004，均 epoch 40，F 128 加真实尾批、C 单行，同机同构建 highest、两处 TF32 关、确定性开、benchmark 关。[C001][C051] 按原 A 收 07，报首选、六路按位、64 同号严格超 1 mm 的边际与并集、首选次序集合变化及 A/W，无证交集不靠 event 补，06 核原 32 窗，medium 同机 718 与混机 5,140 分开且不补算。[C001][C005][C012]

## 论文解释和记录限制 [C011][C001]
主表 r2 第 6、12、31、39、51–55 行，事后 H 与匹配供体比用于判断场景特异性，不能拿供体比约束决策收益。[C011] nuPlan 留出 S−N6 两条名义 98.75% 带为 [1.981, 5.608]、[1.755, 5.834] mm，均含 Δ＝3.185，S−C-med 为 +6.324 mm，WOMD 的 W4、W2 对应 A95 为 [13.006, 17.788]、[−0.574, 3.071] mm，多对象三项 +1.671、+1.984、+1.560 mm 保留未定。[C011] 

同颗同窗同折同支持，ADE 减少为正，按 B、W3、B−W3、W4、B＋W4、W2、W1、B＋W1 报 mm，核 W1＝W4＋W2，训练 W3 不代替 B，WF 与 MTR 用 F0-36、K31 用 F0-29。[C012][C039][C044] 逐颗及合格合并共用重采样索引求差，保留负值、带、Δ、未定和缺格，位移与收益分开，集中性和同窗均匀替换只沿用许可结果。[C001][C012]

指令及相邻回执已核，32 项和独立复核 68 项均对齐。[C054][C001][C002][C014][C055] 118 初次投影误把 UUID 当数值而退出，后用原 C05，文稿首拒保留，HP 原端本机误路径后延迟九次调用才停报，WF 原端两次本机查询错误保留，独审在补充范围前核过本机旧保管回执摘要与退出字段，均未据此放行。[C018][C009][C007][C008] 总报首版因引用旧主表被拦，所引八行与 r2 一致，原拒绝保留。[C011][C056] 本机首次时间计算失败保留，改用含时区的原记录，未重发真实作业。[C015][C049][C006][C024]

## 现在需要负责人决定的事项 [C001][C018][C006]
仅请协调 118 第一盘 /home 在 20:20 前由有权方腾出约 3 GB 无关闲置空间，或指定确有可恢复副本且无依赖的具体文件供原端核实，3 GB 只作缓冲目标。[C001][C026][C018][C006] 本轮未新增删除、重试、评分或切源，首读未到签发条件，交负责人转总表。[C001][C019][C016][C008]

```claims
C001 | sha | T5\cl_mainline_next_after1315_20261217\NEXT_KEYAN10_AFTER_CL1315_r3.md | 4beef19cd963e7143df066746afe76fb41d43602fda7c0d788a8b0c252592148
C002 | sha | T5\cl_mainline_next_after1315_20261217\CLAIMS_NEXT_KEYAN10_AFTER_CL1315_r3.txt | 1c330bcb808e59985fbd5569a56d2a18898e23c01be8c277ac1499663a9ba55b
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1315_keyan10\SUMMARY_CL1315_r2.md | 01fd1fb5ae40ac2e47bac9f49d2f05233b2a7af2149c2133cf58a3dd8ddaf8bc
C006 | sha | T5\cl1316_keyan10\records\last16.txt | 062b807ec81e9b82ceb3c94cebf3c0f84f3a9570bd5f9b37d30595674f6314cf
C007 | sha | T5\cl1316_keyan10\work\wf16.txt | 36aabd9ae6a8b1a4827e1157f4f09ec8756e162ef8bdd163d7c45b592bff9f89
C008 | sha | T5\cl1316_keyan10\work\rv16b.txt | 6964dc1826bb83a060a43802a00ca5c8f9f2e9c95a1dac7c6c381b032c47a9c6
C009 | sha | T5\cl1316_hp_origin\STATUS_CL1316.md | 17cc5e36d2d48e8c18c384d038f5e086b0d30f8d845eafe326480836c413aaf8
C010 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1316_mt\records\interval.txt | 1e6d169139c295c42a51a244f5d5a06047f8f92e169fc79d27a1e612c019f3f3
C011 | sha | T5\cl_mainline_board_20261215\MAINLINE_BOARD_20261215_r2.md | c3e166f65a6f26a6ad73b55e95e1f0c5dfce6b8f64927e8f6177abe5d14defed
C012 | sha | T5\cl_mainline_next_after1314_20261217\NEXT_KEYAN10_AFTER_CL1314_r2.md | 8c6c41d8527382fff80a29263613c3fc462ad0a21f686fef0d2806302e445d36
C013 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1316_c05_02 | a75d4d6d0e17d8e3e24c1f1150757d9af124a561f0b0d3950711f4c0ad149753
C014 | sha | T5\cl_mainline_review_1315_20261217\REVIEW_CL1315.md | 1d519b7b9f38295cb1a7e5c7d98fdda7cf7819ff3a2b08d7b74e6a6ac556936a
C015 | sha | T5\cl1316_keyan10\records\time16r2.txt | 1c13e10499957119f3661f55b5e531d9a56012760488fcb274855f824a3a8d29
C016 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C017 | sha | T5\cl1316_wf_main\ADMISSION.txt | a5614d0dda008ff58569d064852d341a3896bf164d867516163f9633f9d785b7
C018 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1316_dense\CAPACITY_CL1316_DENSE_r2.md | 0c72343947db2a8a13a939034826f54e55269d73d25a236de37dc62da9d0da77
C019 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C020 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local\HANDOFF_MT241_CL1311_r2.md | 9d597e388a64fb875dc9dc9eb4411a540fe4f8974b3f6db70cffd8e56e54a783
C021 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1316_dense\c05_16.sh | 1befa1c142f049b83ad490eef532826981bb03d82099aff178209dbfa5320b67
C022 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\control.py | b916b20cc4ea3081c828b5d3d6d58d5fd2d83413ba14d12e82bb50af49368a3e
C023 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C024 | sha | T5\cl1316_keyan10\work\last16.py | eaebd4453188cc1405d6aa85cac46d9a7ab729559c24303174031c434c671ec3
C025 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\boot.py | fb49f14c84153a04b06906e67c94ed550ae15a5130ff0131941187748aac32d5
C026 | sha | T5\cl1316_keyan10\work\mt118.txt | 98bcda5f81fd54e4dd3232df9f3481991fd46c2957bf629d22c56c85f4dba1fe
C027 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\OWNER_COPY_SCOPE.txt | 19916caba89aaf5f0b6180c4d825492ac9a75e2ada169e42cc7336b9e167c53d
C028 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C029 | sha | T5\cl1316_wf_main\records\site.txt | 01f7e8b894517ecfd835ea60a73986e62e3d78c17f5b043c10844d229e2c2388
C030 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\DELTA15.txt | d29fe48d9aef551a43a6b9c6bff2fe318c5881c1f20af91cc687458c624b845d
C031 | sha | T5\cl1316_keyan10\dense\link16.py | b798beee0ae9766362e61ac932cc25f7a507c796ecf916b3a7b92a343da00bbb
C032 | sha | T5\cl1316_keyan10\records\join16.txt | 12aa5497f3042d2b0002aa580f63aa92fc318a377f41787a853cbfbfe5a9aa6f
C033 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1316_mt\status241.sh | 5a6f4025ce2d81c0b279048d619dc2f5775ea818722f414fea3ad8f815bbd279
C034 | sha | T5\cl1316_wf_main\site.sh | 718efd221b77d3ab513fe750bf379bb85cb7b03f34595a4fdc06f704fd8cec9c
C035 | sha | T5\cl_mainline_next_after1315_20261217\OBS_AFTER_CL1315.txt | 6729e40947207a725101f328f13537bb01fa1eafc94bd368ddf5474befaafb73
C036 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C037 | sha | T5\cl1313_hp_origin\operator_inputs.py | f6c2dcc1f3bb6fdcac564b5caaeafefbd7b0a4d6e362445282d53f9f3dba05e7
C038 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C039 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C040 | sha | T5\cl1316_wf_main\bootstrap.py | f4d7bd1827cc2abd29dbfa29a02feb608ca85cd00a0da999b54572ef14aa353c
C041 | sha | T5\cl1316_keyan10\wf\launch.py | 3798264a9a081f9e2b73e83b6bc24e36ab9c8d64c8c6432c347c02bcc53ce3a1
C042 | sha | T5\cl1316_wf_main\supervisor.py | 08c9097ea852528709ceee7a5db224bcfd5120a5017a8a7fab400047e872a7f0
C043 | sha | T5\cl1316_wf_main\operator_main.py | b56c9e1d3b8c8cf8884a094a17e688fef6f16dadb4681a8fec7f2edb9f0574d8
C044 | sha | T5\cl1316_keyan10\wf\output.py | c872efe1f891842742a557fccac8f83fe975c91adbf977297f0471d0d0f2d500
C045 | sha | T5\cl1316_keyan10\wf\LAYOUT.tsv | b5978e57804682fe8ac268ae8d6d4b293501f5bcca6d1b6387ad2c3791e1779d
C046 | sha | T5\cl1315_keyan10\wf2\caller.py | 6b3fc6f6da5ebd804d36b12b4a95cb579656122a0e6c013a2900fc835538e4b4
C047 | sha | T5\cl1315_keyan10\wf2\intake.py | de8c697ca07d7a45f261053d8ce80b4fa32cc8abaac19281b154a381749eda95
C048 | sha | T5\cl1316_keyan10\work\combo16.txt | 0593811b5f4e3c0ec8ee0983ba191e1498fbb8ccef504f536d9ce03412c15eed
C049 | sha | T5\cl1316_keyan10\work\time16r2.py | 9c7c1b00d5729cfde0d106b34d1ee3ee2258ba5fe95e06e41658c1a9bfb98f31
C050 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C051 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C052 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1316_mt\interval.py | 3283e4ee1265e3e86e63cd9d81b2fc55cc2fbc3be2acdca1792f6b111e6e236e
C053 | sha | T5\cl1312_keyan10\mt\compare.py | d4e258cafecd4eca33ddc0d07438cebb11f20a75b4da295060d3d9e2bc9672a0
C054 | sha | T5\cl1316_keyan10\records\start16.txt | df7871f48e0e73006255764a701233db1106f7dda75871baf12162474295286c
C055 | sha | T5\cl_mainline_review_1315_20261217\CLAIMS_REVIEW_CL1315.txt | f6dced7f387ee767c17df3f46723682d8917067d03110fc1d77c2ded341b9983
C056 | sha | T5\cl1316_keyan10\work\SUMMARY_CL1316.log | 6181093b002a3964a2a6f0e12261ab4507a876ad20c093a8666ffcc152536bee
```
