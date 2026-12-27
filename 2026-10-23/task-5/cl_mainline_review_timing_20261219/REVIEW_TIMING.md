# CL1329 独立复核｜118 正控计时、241 受理与 139 接续

Tier 1 - 合成计时、状态和条件排期可由下列原始回执与独立复算核对。
Action: none

**本轮做成了完整规模的合成零档计时。第三个模型尚未出数。** 工程上值得保留的是复用 118，应该省掉的是让负责人逐个催办、重定已经交接的职责，以及在已有可行候选后继续把提速当成前置条件。原报告摘要与所报一致，78 项来源摘要复核相符。本文只作复核和建议，没有联络、代签或更改任务，没有读取真值、标签、私表或逐窗实件。[C01] 92–115、198–229 [C02] [C03] 5–11 [C04] [C05] 1

## 一　先把人和服务器接上

| 事项 | 实际到达位置 | 建议的最短下一步 |
|---|---|---|
| HP07 | 科研（10）具名受理及对账。现场装有待调用入口，未查到承接确认。12/19 00:29 四项标志均无，241 可用主存 59.72 GiB，比下限少 39.98 GiB。H 未开。[C38] 2–4 [C35] 124–132、245–256 [C36] 40–87 [C37] 10–41 [C31] 1–11 [C05] 17 | 现在就确认科研（10）手上的对象、能否受理及响应时间。接不了才一次转任。等 K6 真退交还、06 验收并放卡，按现场复测主存、显存、净盘、隔离和连续时段。K6 按预算停且交清也可进入复测，无须等正控科学通过。[C03] 5 [C14] 19–22、27、29 [C01] 150–177 |
| MTR 训练校正 | 旧 CPU 起源、36,854 条名单有据。本轮未见新的 407 项现场映射、实载、隔离、预测或独立配对收货。科研（11）可以做准备件，原端办执行。[C39] 16–22 [C40] 13–19 [C41] 7–12 [C65] 30 [C15] 20–25 [C01] 181–187 | 立即整理映射、核对名单和 07 的 a0008、备妥隔离及资源检查。现场实载与预测据实留证。约 56 分钟仅为预测代理，已有许可内能完整插空且不影响 HP07 才排。同步准备正式 F 主读。[C42] 1–4 [C43] 14–20 [C67] 1–3 [C57] 43 [C14] 20 |
| MTR 139 | 接续端已交接，07 的真实终态、挑战值和人工判定仍是必要条件。协调文件生成器已写。[C44] 7–9 [C45] 20–66 [C46] 158–189 [C47] 47–62 [C48] 1–4 | 科研（11）已接日常协调，可准备 facts06、common。核实共性风险后由原认证操作端按 science07、common、facts06、resource 一次提交。终收及 08 唯一发令保留在 139。按原文无需再请负责人指定材料编写人。[C15] 7、20–25 [C14] 21 [C44] 7–9 |
| AutoBot WOMD | 旧表用途已批。发令件、原三表摘要、W2 和 D_A 核对一致，本机 18 项及 118 合成 11 项通过。没有真实 T_off。[C03] 7 [C05] 22 [C50] 174–202 [C52] 13–25 [C53] 5–9 [C54] 1 [C55] 1 [C56] 2–5 [C68] | 最短是原 CL298 在 241 原域按批示一次完成。桌面脚本先落一次性标记才调 SSH，连接不稳时避免代理发令。结果未知先核原状态。此项与第三模型并行。[C51] 33–53 [C01] 133–146 |

**139 有一处实质风险。** 我用合成事件对接原校验，两种 06 状态均能在声明共性已排除时通过，旧挑战会被拒。生成器两处写死 COMMON_CLEAR，程序只确认文件互相吻合。06 未验收本身不自动叫停 08，同样不能自动排除共性问题。只需沿用原有的人工作出共性判断，未核清前不生成放行件。[C04] [C05] 23–24 [C44] 7–9 [C45] 20–42 [C47] 47–62

**补表的价值保留。** T_off 将没出手窗的 |S−N6| 累加后除以全体 5,858 窗。它和有符号的 W2−D_A 一起能看出弃权时正反变化抵消多少。它本身不能把出手收益归因为对象挑选。保持同一支持、逐颗复现后等权，未取到就保留空格。[C49] 14–41 [C56] 2–5

## 二　DenseTNT 现在可以选 E 做差异复核

12/19 01:23、01:27 我在 118 核到三次退出 0、原程序及合成结果。三颗各覆盖 5,858 窗，三份结果格字节相同。沿用 NumPy 2.2.6 与 Torch 2.11.0+cu128，CPU 和真实输入不同。合成三颗共用一库，E 的三库 41.62 GB 是外推。首组为零档，不能证明非零植入后的恢复或全组验收。[C06] 22–51 [C07] 21–50 [C16] 200–238、249–307 [C27] 1–18 [C28] 3 [C01] 17–29、85–107

| 118 方案 | 零档计算秒 | 含合成准备等的总秒 | 用旧初始化折算预算小时 |
|---|---:|---:|---:|
| C | 1,755.30 | 1,915.76 | 67.26 |
| D | 1,310.31 | 1,481.02 | 50.76 |
| E | 1,116.82 | 1,276.64 | 43.59 |

原始计时与复算见 [C17] 6–45 [C18] 13–19 [C19] 13–20 [C20] 18–24 [C05] 3–9。按 ceil(I + 133.5G) + 7200 秒及旧 I＝615.42 秒，E 比 118 实测慢 25% 折 53.94 小时，慢 50% 折 64.29 小时。D、E 两次相差 193.48 秒，其中优化函数少 100.61 秒，其余 92.87 秒无法从单次对照归因给同机负载。[C05] 8–13 [C01] 87–92

**计时口径需更正。** 合成脚本在计算返回时停表，此后才做内存封装。E 这一步约 0.004 秒，正式 G 还包括受限回执写入。无需为此重跑。原 B 的全尺寸复跑可自然收尾，直接比对现有结果。不要等待再做一轮全面优化才审 E。查等价性时优先核变更影响的非零路径。[C16] 268–279 [C22] 155–170 [C23] 95–103 [C05] 6 [C21] 17–20 [C61] [C62] [C63] [C64] 1–7 [C06] 44–51

**原号和新号分开。** 241 的 a02 在 00:29 缓存后经过 12.80 小时，未见 G、决定或交还。原号照 48 小时规则自行判定。只有预算停并交清后才按原条件合送新号、三私表、内存、有效期和自动停续。64 小时是新号预算方向，候选仍留有停用入口和 48 小时常量，送审时一次核清实际绑定。正控验收后才能办 T1。无需把 241 同规模重复试跑额外列为条件。[C29] 1 [C26] 69–115 [C24] 19–32、48–56 [C25] 11–26、53–58、81–115 [C14] 19、29

## 三　离线时能做什么，第三模型何时出数

我在 01:22–01:28 两轮连 241、139 均超时，同段 118 可达。没有据此判定作业停机。05:07 在原批示中仅为辅助查询，我未独立核到唤醒状态，也未设置或取消。建议以后不把任何交接绑在本机闹钟。原服务器计算、回读、预算决定及留证自行完成，恢复连接只取终态。仍需人判的环节提前约到人，缺证就保持原等待状态。不要重发或增加常驻服务。[C08] 1、241–243 [C09] 1、7–9 [C10] 241–243 [C11] 7–9 [C12] 1–10 [C03] 8 [C01] 224–229 [C58] 72–76 [C59] 165–181 [C60] 9–13 [C26] 69–115

- 241 的 06 用 00:29 的 5,750 窗、余 65,808 动作外推，约 12/19 02:07–02:26 完算。假设收尾两小时，04:07–04:26 有交卡机会。139 的 07 依主机钟 00:26 的 3,357 窗，估 12/20 05:41–10:07 完算。按同速顺接及历史开销，08 约 12/23 12:38 至 12/24 04:01 收齐，另计交接。原报把 07 写成最晚一环，遗漏了 08、校正表和主读。[C30] 1–14 [C33] 2–4、27、31–32 [C34] 4 [C05] 18–21 [C66] 98 [C01] 210
- 第三模型争取 12/23，暂按 12/23–25 规划。DenseTNT 仍较有机会。假设 12/19 08:30 已能先跑 HP07，按 30.48 小时并接 E 的预算折算至 64 小时，约到 12/22 10:34 至 12/23 06:59。若 HP07 用 56.88 小时，约到 12/23 12:58 至 12/24 09:23。以上仅为串行排期情景，未计装载、授权、正控收货及正式首读。现在可并行做好 T1 和 MTR 收表，优先消除执行人等待。[C05] 14–16 [C57] 32 [C14] 19–22、29 [C03] 10–11

**减少转话。** 本机能定位科研（10）、MTR WOMD 241 和 CL298 的历史会话，MTR 原端曾同时核两机。历史记录不能证明此刻有人接手。建议由有通道的一方集中对接一次，MTR 两机合问，确认受理、校正与 139 交接后按事件推进。只有确实需要转任、扩大访问或变更科学口径时再报负责人，既有分项许可照原范围办理。[C13] 1–4 [C01] 181–194、212–222 [C15] 20–25

## 证据索引

```claims
C01 | sha | T5\cl1329_keyan11\REPORT_TIMING_SUCCESSION_KEYAN11_20261219.md | 88a5d3e5a6c9682ef7102de5816ef3af18b0139047dbe834b2a2e6ef6ae18920
C02 | sha | T5\cl1329_keyan11\CLAIMS_REPORT_TIMING_SUCCESSION_KEYAN11_20261219.txt | e8292a532d01e2bf1a8149539e4600b65e4dac6e4616bb08e3f853a4fb0e5651
C03 | sha | T5\cl1329_keyan11\OWNER_20261218_2315.txt | 6b3fff5a196ff482cbab980d89391504683be7becb08bbb988473aabd0957e2c
C04 | sha | T5\cl_mainline_review_timing_20261219\verify.py | 875227c481bd36852dced84348fc44edeb5becb4049f6325786c67c8387a7635
C05 | sha | T5\cl_mainline_review_timing_20261219\verify.txt | 53c42ef4c933b49c2e72f2e289923c08827cc9d06882dd65d20c3e6c007418f1
C06 | sha | T5\cl_mainline_review_timing_20261219\live118.txt | 0da1ab5b03f2fe8257133437c41609a28ab5e889cdc40b84d5d5c1787ef9879a
C07 | sha | T5\cl_mainline_review_timing_20261219\proj118.txt | 9dde07ae4f4bd33241ac4175ffdb57c179e7a2ff24cbb9ef48d114bcabd8ed43
C08 | sha | T5\cl_mainline_review_timing_20261219\live241.txt | 6b6f402bdbb7796ba994e5b55667db96dbae517a21f1b88a5dfe8f6e2ceb7dd8
C09 | sha | T5\cl_mainline_review_timing_20261219\live139.txt | ad453242f6e1a7abc24a79d0b5b50644fcce4f9c09a18f2953990f890484b89a
C10 | sha | T5\cl_mainline_review_timing_20261219\repeat241.txt | b289150cf7580994f481b6779bee0459fda21cf12236e895ce6a202800dd0990
C11 | sha | T5\cl_mainline_review_timing_20261219\repeat139.txt | 7e242bf63ac9c8df23326c0e6401f0166ba01e28890ba57ec172c6d5b475a434
C12 | sha | T5\cl_mainline_review_timing_20261219\routes.txt | b1553e31652d17ebcf328bb5664491d7a41e0b7762554794bad0220fd882e971
C13 | sha | T5\cl_mainline_review_timing_20261219\roles.txt | d459d5138b70faaf54324f122f99b217801ecbd73d32a0dfdaca655fa47b5a77
C14 | sha | T5\cl_handoff_keyan11\HANDOFF_KEYAN11_r2.md | c490a93556ff765ebb77a92f0cbfb1c734f8f5845c8ac60cfb7078278ce34985
C15 | sha | T5\cl1329_keyan11\TAKEOVER_KEYAN11_20261218.md | 69743323c3251086b982fbc47141d38c36c0e10fa888fed0338f13a28e916c5c
C16 | sha | T5\cl1329_keyan11\k6sim\k6synth_01.py | e64452c3dde818a45b35b10df3e0cd8c792f255656cc7b155edcbe546e086080
C17 | sha | T5\cl1329_keyan11\k6sim\BUDGET_CDE_01.txt | 3753195db0259ad9c2e50ffbe151d70914537c77996d7238bd6a8be99533a134
C18 | sha | T5\cl1329_keyan11\k6sim\records\wait118_C01.out | f7f289073caa7e6778a7129464a2ed34f03fc70edeace8161a0b2e5171eb592e
C19 | sha | T5\cl1329_keyan11\k6sim\records\wait118_D01.out | d77524689eccc18062c7fc69be7fc4ec885057d6fdd9bd0928a51f1efa3aec14
C20 | sha | T5\cl1329_keyan11\k6sim\records\launch118_E01.out | 0f5289ad84331101426ff19d6857e07495a77ecc58056dfe2c7ee8c58787b816
C21 | sha | T5\cl1329_keyan11\k6sim\records\e_118_01.out | 1e6b076fa0317ede733aac08df5f8a35ff5cdece025c98a7c3fcaf4a3dc6ceeb
C22 | sha | T5\cl1327_keyan10\dense\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C23 | sha | T5\cl1327_keyan10\dense\runtime24.py | 317423118dbf1f84c4b077c879571263c223c86c207e4c590186ee72af7dbf2a
C24 | sha | T5\cl1327_keyan10\dense\authority24.py | 8794e667913cb0d9a7e02830b20781c35e4d8dda0c6e6bcbb106671da5bc1211
C25 | sha | T5\cl1327_keyan10\dense\budget21_r2.py | 0ea94553938f88a2fa7472746fd1f2a8dac0078709ea4ea6af9e5e61d12c3319
C26 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9796_10.4.42.241\stdout.txt | 5d07a6bd1ad5ca06cb29fa7566a8dcad24e49ada6d82c16f3c3c01acc5873a00
C28 | sha | T5\cl1329_keyan11\k6sim\records\site118_03b.out | 4a78de98325f468a22a91ef3b4e25cd874dec93580179ac345f2bb532aadc6cb
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9803_10.4.42.241\stdout.txt | 73788ac53f5f0d3b542f786296459f58f402f62e7d390d25f27839b5c3ac75a4
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9804_10.4.42.241\stdout.txt | 287d9d4935bfb66d8c03ccfbc5d180665119c13926f1a5ba2af04f971b9c00d2
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9805_10.4.42.241\stdout.txt | db60dbc6fa0bb7784867f6e1a4fb33aa4d7232b33eee85b01bcfb04421943749
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9806_10.4.42.241\stdout.txt | d34e6f4abd74aa8158f0589605002dc5922234238c4854f9a842e576cfb53539
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c006_139.out | 7e04498acb97e3b6617954d802bed3ac5c7799ee5ab58075b06acdc4cd69b693
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c004_139.out | 911313e7a448ad5f3badacd9d4653f39ac8de3bb9e6435032ed5f9b046498560
C35 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C36 | sha | T5\cl1326_keyan10\hp\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C37 | sha | T5\cl1326_keyan10\hp\disk26.py | 9713d3dd26d2b7c9a24e115d38045a7b78b2a9058f9fae1236108cc34955c01a
C38 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C39 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\REPORT_MT241_CL1312_r2.md | 2afea4be7c1c50013aa944d4a4a26287f5e395221998d9f4f51343c1f218d4b5
C42 | sha | T5\cl1309_keyan10\OWNER_MT_A02_CL1309.txt | 0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b
C43 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\CUSTODY_R2.md | 34b8dbc01659fb205aa99997ac175cafe7b92ab1d636a2f0cab4d8e9a18d51f3
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\custody.py | 51d1a944e4f4a2a670ca68e61d78f15f58fbb1915604f16fd147e3d47abf86c8
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\parent.py | b4c376c5d1b5c4ed56a32078f307fdd111eca9d4290c5ac9c05918d15f3103fe
C47 | sha | T5\cl1329_keyan11\mt139\docs139.py | c98e55a300d397bf60ec4e2f1c00717ef0fb08abe1e30cca84ec669034d41d74
C48 | sha | T5\cl1324_keyan10\PC_OFF_139.txt | 7639f749fd33b5b675a95daf12c958a4ece309bc41e30ce3c94120b26d171735
C49 | sha | T5\cl1329_keyan11\arm_toff\toff29_r2.py | 689f5c71c40b1a485e58d273f2423dc9fd54f95619f9b07f219ad90fce478020
C50 | sha | T5\cl1329_keyan11\arm_toff\arm241_toff_r2.py | ced0e16b7c1f7770d962d5ad4a6c0f1ebf7d6f0b397c481e4fd0c0974e5ad6bb
C51 | sha | T5\cl1329_keyan11\arm_toff\pc_toff_request.py | dc9fbb5b3537c94a36942bce5624699e29c4981af517dbd7db0c71178b901fa1
C52 | sha | T5\cl1329_keyan11\k6sim\records\toff_rehearse_02.out | 3fdfbea45997024a84bc61bb7df0838c6f4d2e79a39ceae528c919285292b953
C53 | sha | T5\cl1329_keyan11\arm_toff\launch_toff_241.sh | 6e595aceae158c298207330a557829311f47ea17c0e75d0410bff6512909966d
C54 | sha | T5\cl1329_keyan11\arm_toff\REQUEST_PINS_TOFF.json | 47a0f96df40afcd993bebf407d5e2fdace95aba42c413dae05f68afff7445774
C55 | sha | T5\cl1323_arm241\RECEIPT_9679.json | 55aff196c1efce8552e0afa0de245e4b57facd5cc0e606a9c3c34f5e7001e7ea
C56 | sha | T5\cl1329_keyan11\supp_w2\r2\DA_EXISTING.tsv | 6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32
C57 | sha | T5\cl_mainline_review_da_toff_20261218\REVIEW_DA_TOFF_r2.md | dd48338f6ce8558ccd974d17c14a532bec85760d29786ad6a6c8ab65e134fcee
C58 | sha | T5\cl1310_keyan10\run86_share.sh | 69f93b3457eade70d5f98a93401fe072d396dcaada5af5e27dab34efa20a8163
C59 | sha | T5\cl1310_keyan10\resume1842.sh | 777a78134ca390fbf648d42be8dbdacd80b53d2d24640709b07010c59aba05b5
C60 | sha | T5\cl1310_keyan10\SHARED_PROGRESS_CL1310.md | dde5674cce4ddecb1952584c2d4610f41203e0221d3065d9f28c935046905e87
C61 | sha | T5\cl1329_keyan11\k6sim\treeC\make_treeE_01.py | 97b8e649f04a516be5a14fe3d709976e1e8dd0109a8be0413206d22d643ae5dd
C62 | sha | T5\cl1329_keyan11\k6sim\treeC\files_E01\reader_r2.py | 54ec7b5fbdca31d224443836ac086b1bfdcd02e346e5e5b43e977aa4aea63a77
C63 | sha | T5\cl1329_keyan11\k6sim\treeC\files_01\main_candidate_CL1318.py | 516b670b6e14782f3091b91cc53d68f94a7714b998e9546fa475290cc64ba5f0
C64 | sha | T5\cl1329_keyan11\k6sim\records\launch118_B02.out | 622416975b165a10e21b2a20d19b1c01a0d9d2896de85373f020a9e1bec03506
C65 | sha | T5\cl1312_keyan10\SUMMARY_CL1312.md | 10bc55b0c0bc2359d951ba19ac0b08382fcdc0dbf6032cce48efd37e86c8d3d6
C66 | sha | T5\cl1324_keyan10\DELIVERY_CL1324_r1.md | db8a99ff6946eb34e55c04a48b788265ecc71b5939c3566b2ddfbc28fd11dc24
C67 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C68 | sha | T5\cl1329_keyan11\arm_toff\TEST_TOFF29_r2_01.txt | 325fd1307701121c80777ae1b4ec8c297b1f1d681dc9cffd2ce04fa66ba22380
```
