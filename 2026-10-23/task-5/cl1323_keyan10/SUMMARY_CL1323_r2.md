# CL1323 · AutoBot 旧表补算与 118 服务器接续 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-18 00:50 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

## 1　新增论文结果

AutoBot WOMD 旧表的事后分解已完成。三颗等权 W2 为 +1.208618 mm，点估计中净少损失 +1.010906 mm 大于净多改善 +0.197712 mm。原 95% 区间 [−0.573425, 3.070297] mm 跨零。不能确立总体优势或作用机制，原科学判据不变。本轮没有第二个模型的正式首读数。[C005][C006][C007][C008][C009]

三秒首选 ADE 差，单位 mm，正值有利于 S。每颗各 5,858 场景，先在同颗同窗同折同支持取正负部再汇总。X＝C-eval−S，Y＝C-eval−N6，D＝X−Y，负部为非负幅度。h_S、h_N 分别为 X、Y 的负部均值，p、q 分别为 X⁺−Y⁺、Y⁻−X⁻ 的正部均值。[C007][C010][C011][C002]
    
|种子|原 W2|净多改善|净少损失|h_S|h_N|p|q|改善反向代价|避损反向代价|R|据|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
|06|1.968|0.281|1.687|15.353|17.040|13.973|10.250|13.691|8.563|−15.071|[C012][C005]|
|07|−0.070|−1.662|1.593|16.401|17.994|13.944|10.997|15.606|9.405|−18.063|[C012][C005]|
|08|1.727|1.974|−0.247|23.385|23.138|20.255|14.039|18.281|14.286|−21.411|[C012][C005]|
|等权|1.209|0.198|1.011|18.380|19.390|16.057|11.762|15.859|10.751|−18.182|[C012][C005]|

净少损失＝h_N−h_S，净多改善＝W2−净少损失。两项反向代价分别用 p、q 减对应净量。R＝W2−h_N，对照逐窗事后选 C-eval 与 N6 中误差较小者。三颗 R 都为负。07 的净少损失不足以抵消负的净多改善，08 的净少损失反向。原未舍入 W2 等权 1.20861750134694，与原表一致。全精度见 AUTOBOT_WOMD.tsv 第 2–5 行，表中各列独立四舍五入。[C013][C005][C012][C006][C007][C008]

## 2　各线交接，时间均为台北

|模型与原端|实收及位置|条件与下一步|
|---|---|---|
|AutoBot WOMD · 241|授权后 00:37:42.948 子进程 2085847 实退 0。父进程 2085846 核三张原表逐件一次预记、摘要及结果。[C009][C014][C015][C012]|原端沿 tables21.arm 只消费同一份内存，逐颗核场景顺序、折、可替换性与全精度点。未读真值或其他结果，未重开 CL989、多对象或 Q6。[C010][C011][C016][C017][C018]|
|DenseTNT WOMD · 118|00:38:21 独立 tmux 启动，00:38:25 核控制进程 1778037 与 07 原壳均在，08 未签发。状态见 cl1323_ack01。[C019][C020][C021][C022]|原端唯一签发，等 07 双路、全量独算、原壳实退和 B2 一致后择机签 08。本机 02:44 只查状态。07 原推算约 02:43 加验收，08 约 5.9 小时加检查，密封分批另计。[C023][C024][C021][C025]|
|Wayformer WOMD · 241|WF9、正控、训练六件和封写证据沿用。O 未发，首读未开。[C026][C027][C028]|06 实收放卡后原端按优先次序做三颗 ORDER 和独立回读，净前向约 11 分钟，另计装载与核验。三颗 O 齐立即交卡，同时合送甲乙。[C002][C028][C029]|
|AutoBot nuPlan 留出 · 241、CL253|HP07 逐件取字节替代已批。外层 server_call 和 Q6 两个披露分支静态已核，未开 H。[C030][C031][C032][C008]|仍缺原受理方服务器侧 P、PA 实签、唯一持久锁与独立收货。原端确认连续时段才逐件预记，先三颗 CPU，再权重与全菜单 O/U。Q6 另批。[C033][C030][C002]|
|MTR WOMD · 241、139|00:30 的 241 第 9677 号 06 C 为 4,365/5,858 窗、2,378,428 动作。139 第 c1312012 号 07 C 为 1,589 窗、923,379 动作。[C034][C035][C036]|241 按约 6.94 动作/秒估 12/19 07:24 完算再计收尾。139 保留 A 单次终收、科学核验、共同风险放行和新鲜 06 事实，接续候选静态复核通过，尚未启用。[C034][C036][C037][C038][C039]|
|NDPNet WOMD · 243|沿旧交接，N1 三颗，N2 仅 06，未取得新回执。[C026]|原端保留缺格，T1 单独准备，不等噪声。未定首读日。[C002][C026]|
|Wayformer nuPlan · 241、142|原三令暂停，新制表仅静态。[C026][C040]|原端仍须绑定真实 K31 唯一连接与授权，不能替用 K14，日期未定。[C040]|
|MTR nuPlan · 142|07 保持自然完训安排，未新核终态。08 保持停。[C026]|原端留出连接仍无实际正式绑定，未定读数日。[C041][C042][C036]|

## 3　118 唯一发令与再次中断预案 [C019][C043][C039]

原失败号、06、两路原件与 3151 残件不变。恢复号只补 2,809 窗，合并旧 3,049 窗后须覆盖 5,858 窗、3,299,254 行。独立收货、两路及外层均成功且无异常才接续。桌面关闭或 VPN 中断均不参与这段判断。本机没有后备发令权。[C023][C044][C045][C019][C024][C025]

同一规则先选 D1 整颗，最低 36,808,333,824 B。否则按两盘扣 32/17 GB、各 512 MB 和 5,858×4,095 B 后除以 5,845 向下取整，均为正且合计至少 3,364,790 行才整窗分盘。不能本地落齐再按 D1 至少 24.124 或 19.124 GB 选标准或小批，本地窗和封包分别至多 3.0＋3.1 或 0.5＋0.6 GB。私人盘对应至少 1,093.72 或 1,099.62 GB，仍核原卡、负载及竞争。承诺前等资源，承诺后不切分支。[C046][C024][C022]

若再断，保留号、退出、两盘、批次和密钥，核原绑定、双卡有序前缀与完整日志行。残行、孤件和可能已前向的首缺窗逐卡隔离。整窗须另按权限核原位身份、完整长度与摘要。已验未释放、已写释放意图、已释放三类分开对账，重合仅计一次，不确定就保留。recovery23 只做原端已核对象的离线清点，不能据此补发。仅回读或外层失败也不重算已验窗。[C043][C044][C045][C023][C039]

B3 四种实际来源与 34 项清单独审通过。旧 06、混合 07、实际选定 08 各绑真实出处。密封路径仅 118 持钥，原 B3 次数内一遍核到 EOF，保留 60 帧，241 仅收前 30 帧，每颗 9,676,711,982 B。须待真实验收、两端签发、配额与有效期覆盖解密后执行。三颗到齐再做 B4，均不等放卡。本次 tmux 不替代跨机签收，未启动 B3、B4 或后续私表与评分。[C047][C048][C002][C019]

## 4　Wayformer 的共卡结论和甲乙待签稿

科学上必保输入和槽位、原卡与构建、精度及对照。v0.6 未查到独占本身是科学判据。现许可和入口仍要空卡，run 第 118、135、148 行及 parent 第 123–128 行检查。第 9677 号显示 GPU0 仍有两进程，利用率 97%，余 24,134 MiB。历史 F 进程最高采样 22,676 MiB。O 每窗最多 31 行，不能按 31/128 折算峰值。无 O 独立峰值、共卡数值一致及连续资源保证，不与 MTR 或 HP 共卡。[C028][C034][C049][C050][C002]

MTR06 原退出、回读、32 窗及全量验收后才认放卡。若两项均就绪且 WF 只差 O 与签署，先 O，实收即交 HP07。若 WF 另有实质阻塞且 HP07 已齐，先 HP07。仅 O 就绪也须完整时段。原端 event23、server23 和 cpu23 静态差异已过，未部署。还须真实调度凭据及唯一服务器签发权、停用旧 PC 写入，核原域隔离、内存、负载、描述符、配额及有效期。[C002][C028][C051][C029][C052]

甲拟按 WF_AB_DRAFT 的布局更新原稿第 23 行。已在本机核 78 运行件、3 管理件和另 7 件仅复核，外层引导独立。历史 P7 共 39 件，候选包回验通过。冻结时另签绝对误差，毫米结果及 S 分数 1e−7，N6 阈值同数值按原生投影单位，36 特征按原单位 1e−10，第 7 项配对前缀无量纲 eps 为 1e−9。相对容差为零，离散选择严格一致。合成许可不外推。尚缺实际 O、正式冻结和要求的时间戳。[C053][C054][C027][C029][C055][C056][C057]

乙须独立生效。甲生效后 241 CPU 原号逐颗一次，仅 1–8 和 11–15。同流核 5,867 件、九例外与 5,858 窗，CV 配对带上端严格负才用对应训练表和 12b。保留原生 ADE/FDE、空集、弃权、双基线与独算。零颗无结果，一颗仅逐颗，至少两颗依原规合并。只交获准汇总。草稿不能启动首读。[C053][C052][C057][C002]

## 5　五模型制表

AutoBot WOMD 已实接。留出在 MAIN_SEAL 与供体核验后由 Q6 补丁在原流写 gain21_tables。WF WOMD 先保护 CORE，再接 F0-36 补表。DenseTNT 与 NDPNet 只在原 T1 的 F0-29 由主表确认后接 side21。Dense 用六参数，NDPNet 由 ndp_finish 绑定原接收实例和三参数回调。原主表与区间不变，补充量缺失时留空。[C013][C058][C005][C059][C060][C061][C062][C063][C008][C064]

WF nuPlan 接冻结 C-med 的原注册项。MTR nuPlan 在 join_mtr 的 statistics 后接 gain23，WOMD 只接 F 正式定选后的原向量，证书不能代替。后两线仍分别缺真实连接及正式 F 拟合调用。除 AutoBot WOMD，均无本轮实读，未增实验。[C040][C065][C041][C042][C036][C058][C064]

PC 初次核请求副本时未区分 Windows 换行，已在原行政记录上核 CRLF 和发出脚本的摘要，未重读旧表。HP 原交接稿因复核文件同名前缀被拒，保留原拒，以上仅据实际源码、原端说明与独审。早期文档拒收记录保留。[C018][C017][C015][C012][C033][C066][C031][C008]
SUPERSEDED-OK rhp23.txt 初次复核记录，NDPNet 接收修正以第二次为准。[C008][C064]

当前无需负责人重复裁定。按原要求只交负责人，文件索引列原件路径和摘要。[C001][C002][C067]


```claims
C001 | sha | T5\cl1323_keyan10\OWNER_CL1323.txt | 68e35102bbe03686a1a1f65547908ad7f3c674613713f0a3be27f6d5cc38c3a0
C002 | sha | T5\cl_mainline_next_after1320_20261217\NEXT_KEYAN10_AFTER_CL1320.md | 28662f469929ba47fc1938f5de26fb1745323492c7fb5f93879f24895b894d67
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1323_keyan10\AUTOBOT_WOMD.tsv | 4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701
C006 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C007 | sha | T5\cl1320_keyan10\RECORD_CL1320.md | e6a3a4876757d332b40d30d588b7fed81555041869a8d77de346c561394398bc
C008 | sha | T5\cl1323_keyan10\work\rhp23.txt | 2d63b097e20098d0a887e50fa837490cdd6070aa7fe1abc2cd5fc9431b1ce043
C009 | sha | T5\cl1323_keyan10\OWNER_ARM.txt | 908810fe571e4e2416ab1df1e58f99417f547a9738c9295f8cdc973983b60adc
C010 | sha | T5\cl1321_keyan10\candidate\arm\arm20.py | 95d10e3864fa365003d22150c5adaea0a83b5abf5b522b36d9dc663ce2cf82a7
C011 | sha | T5\cl1321_keyan10\candidate\arm\tables21.py | 98d4b8e88a85a7cbc216953d9be293e037420a1843c9576b4b931e3eb2933604
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9679_10.4.42.241\stdout.txt | 8e51269dd83a9954aef57864e54cfb7671c70f9a96a9a7baa45be9d734ac0b94
C013 | sha | T5\cl1323_keyan10\paper23.py | 7494b89d6367200de35b0c48620ae596f7eacdc001d3b33dddb8dbf66ff3df78
C014 | sha | T5\cl1323_keyan10\ARM_CL1323_r3.md | 028cbfdc9c8900d6503c9c9469e0098cb44335bc9ec1841c61f117909046e449
C015 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9678_10.4.42.241\stdout.txt | 321d339e1d544a65332a145635135ba5197e6ab623a5de30b43083aa6a0fcfb0
C016 | sha | T5\cl1323_arm241\arm241.py | 2078759b26bace560eb5fb3649d7f7d69149cd59ab7232287b4a58d43a1b1df0
C017 | sha | T5\cl1323_arm241\REQUEST_PINS.json | db7b96e497a4d15f7db86f979c5a9e4f36281e97261af4e1fc57f7adf97a9bce
C018 | sha | T5\cl1323_keyan10\work\accept_arm_r2.py | af83fabac210fd4057705d1f5c6f02a55116acc582c054e2992c5f97c682949e
C019 | sha | T5\cl1323_keyan10\ISSUE_CL1323.md | e71b0f07700b0a10eda158d98ffa6e23b85b718354333ab2a4e8372e887c58ab
C020 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1323_arm01 | f64d426cae4c2cb9473e5196eaabc73a422e36dc11499bbd0cf8cfb479fec04a
C021 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1323_ack01 | 27837195d41335d496f78f35f53453ae0667bb69eda75c6a9e439e8b787c02eb
C022 | sha | T5\cl1323_keyan10\work\rv23.txt | 4f39d194623615e9a8559084295a04e895c133853eb9eb65592be8e9149fd90b
C023 | sha | T5\cl1322_keyan10\SUMMARY_CL1322.md | 085591c47758221bb9a7812bc0affd02e3f6b4aea09f52c51c5df4bf4278efd4
C024 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1323_dense\relay23.py | 4c2602af6e3df0cee0b018197db196780330c152386ea27aaa33adee790bed6a
C025 | sha | T5\cl1323_keyan10\work\read_only.toml | eed2df44cf295799808ac29fa7075739eded2e061961dbfa00a79032e4575769
C026 | sha | T5\cl1321_keyan10\SUMMARY_CL1321_r2.md | 917dcf405f93924d9a480b1370c2211642fbef3fd807907fbf7f6c20cfca5a11
C027 | sha | T5\cl1323_keyan10\work\WF21_static.json | 8d712f54a7374e8310ccd25416daa1a5da66ceec3d13d3b33ad6a9a30869e57c
C028 | sha | T5\cl1323_wf_origin\HANDOFF23.txt | 5398246ffbb47500d265d98836be6f7f05e72939e265ae8c3f59c8e3f95d41a8
C029 | sha | T5\cl1323_keyan10\work\rvwf23.txt | 6e48805cce16e9e19f8ed61f06ff57461fca48c12f74bec0c8be07012b6ed10a
C030 | sha | T5\cl1321_keyan10\OWNER_HP_BYTES_CL1321.txt | 2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c
C031 | sha | T5\cl1323_hp_origin\server_call.py | b3db8c799479d9800b7cdab9df2b122247ff5ec359673ddcb549fa88de1125de
C032 | sha | T5\cl1323_hp_origin\records\trace.txt | 5a72c2b93d13f2a3c792abdf411d28c626c6a93ecf14faacdf11f70cb9ea840e
C033 | sha | T5\cl1323_keyan10\work\hpFinal23.txt | 83ce0b5264c9965f4aa11f5bd156d26897e1b2790929b500b6ded002fa4bc991
C034 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9677_10.4.42.241\stdout.txt | deeccc0ce54b0104e8f3c7190d0437abbc664a567b43fd03f61bce23a121ff23
C035 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312012_139.out | dbe9b93005b81af0e4ad3a03da3312fde9c1e9b000a5b069d1c50fed8adf8e1a
C036 | sha | T5\cl1323_keyan10\work\mtFinal23.txt | 762d8495763c0e30d24c5b1ba20a19cf4a8d4663ee90807f3411daca15cc1924
C037 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1323_mt\auto139\FILES.tsv | 6e048ddbf5243580e4632063606aef62d11f044f883ccda87ec046c0e5ecce67
C038 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1323_mt\auto139\CONTRACT.md | 41b4d68f4e89ce7bdd60bb299af38d18dee367f6ef4026c5896debb1a936f57f
C039 | sha | T5\cl1323_keyan10\work\rvmt23.txt | 74174924d72256f20230eece7245467973a17a2212f16d7290c1b10d833c56db
C040 | sha | T5\cl1323_wn\REPORT_CL1323_WN_r3.md | b8e7d3da58aa133fd4b621b9934e5a9466b82472c61324d7b49093d728b8c815
C041 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1323_mt\r2\join_mtr.py | a0a589e06b8f03bbe291fe3a6761458ed45e02395a4c70aeccf075ec14f25417
C042 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1323_mt\r2\hook23.py | 0a2c857e7cb7fdfa751ef169f7cf71410c2b57565633f3d421c0addefec00a58
C043 | sha | T5\cl1323_keyan10\recovery23.py | 68c524cb2b3138ae7eb9a76174a37b33adb501a10662d1ffc570cbbd18834508
C044 | sha | T5\cl1322_keyan10\plan07.py | c632f934654941521dd3d8ba9ffeac75cffaeb92bf567501da73d164a97fcd59
C045 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\link22.py | af60a941d3f2da83652c811d29b9ba07965a11ee5b8611d0f036af837cd3b2ef
C046 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1323_dense\choose23.py | 00c573e86faab44d0d8bdeaff162fdd163d6574a7633883d446e6d19908a9646
C047 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1323_dense\b3\REVIEW_INPUTS.json | 1e9c60dc73c5497304f8900249ffab7b2b7be41d4700c1d7165126953a9f6173
C048 | sha | T5\cl1323_keyan10\work\rvb323.txt | 404dd3b5939820852b5b757b8a531ef2c8096c1ede0be9635735e38173b9df11
C049 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C050 | sha | T5\cl1314_wfo\entry\parent.py | e4c5303ddad13462dd62de06bb786867f1010eb80ce962991a077b36b5504869
C051 | sha | T5\cl1323_wf_origin\SHA23.txt | b06804b02c51d816980094f01c8b75a5fe1dd597f1bb6c6a9db2498f4cac522e
C052 | sha | T5\cl1323_wf_origin\cpu23.py | e5c003ed5955d10746e05a227adbfd524db96bbdb8c9b35477cf9a26bbbe2093
C053 | sha | T5\cl1323_keyan10\WF_AB_DRAFT.json | 49d456613a9303dee8f4ff5c944643bd8eb82fe5414c9e55b6124afbe6e283fc
C054 | sha | T5\cl1323_keyan10\work\build_wf.py | 952311b3af216f8ab8ba09f341f72eaa1e06764508724b717945cd0ab0ac30ec
C055 | sha | T5\cl1313_keyan10\wf\readers39\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C056 | sha | T5\cl1313_keyan10\wf\readers39\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C057 | sha | T5\cl1320_keyan10\NEXT_USE_CL1320_r2.md | d89023db9503eacb1ddb91d6071e9c684028504ccf57fcf967292e0830f468d2
C058 | sha | T5\cl1323_keyan10\paper_routes23.py | 69aa79a3c1a34a0d64b944d6147c48939dd30968f35cb423d8ba78cfadbffbec
C059 | sha | T5\cl1321_keyan10\candidate\q6\Q6_21.diff | df8c42b094270d905dfb2630e1ad819c2682be5ac6862b2952d3737e705a2528
C060 | sha | T5\cl1321_keyan10\candidate\wf\output.py | b751679c2d5ff1103c8806f0f44b38723061ddbec10ea46a3d017c963985d7a0
C061 | sha | T5\cl1321_keyan10\candidate\t1\link18.py | f55427cad701e7d9a90b786d3ebefd15a17af8a20967bd8c204acea330ab1c48
C062 | sha | T5\cl1321_keyan10\candidate\t1\main.py | bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893
C063 | sha | T5\cl1315_wf_first\same_pass.py | 1199a72318da33c320eed41b9e497df0d5d7f3b73b6fd6bdfbbb49b0135b6de6
C064 | sha | T5\cl1323_keyan10\work\rhp232.txt | 5f53161248f8251a80be0570916b48359f0f898d9808f725199f6ccf6a291236
C065 | sha | T5\cl1323_wn\paper_wn.py | 98cd32df7d1079dd18155a6e6fddfb1090ef437a0f7eeea06e7da037f554e501
C066 | sha | T5\cl1323_hp_origin\records\gate.txt | bd134f46da149bdaec23c0735949e28ac14840a324035dada407f22f23fead93
C067 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
```
