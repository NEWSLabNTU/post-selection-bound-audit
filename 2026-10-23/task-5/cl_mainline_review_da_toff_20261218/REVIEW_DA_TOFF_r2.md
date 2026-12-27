# CL1329 第二次交付独立复核｜第三个模型如何提前出数

Tier 1 - 排期可由原进度及观测时刻重算，收益拆分可由合成反例和已获准汇总复核。
Action: none

**截至台北时间 2026 年 12 月 18 日 23:10，正式收益仍为两个模型、三个组合。** 最有机会提前的是 DenseTNT。建议把精简版计时移出 241 的等待队列，同步补 MTR 训练校正和 139 交接。补充统计保留在同一次读取，任何一张补表都不作为主表交付条件。本文只给复核意见，未签发、转任、联系执行端或增设定时任务。[C01] 9–19、154–179 [C13] 15–27、84–90 [C07] 128–143 [C08] 14–22

## 一　对四项请求的建议

| 请求 | 建议负责人怎样答复 |
|---|---|
| Linux 合成计时 | **建议同意，首选 118，立即并行。** 限合成输入、单进程 CPU，按请求控制在 50 GB 内，不读研究件。23:04 可用主存约 106.50 GiB，短时平均负载 2.09。243 约 42.43 GiB，241 正在跑原正控。三机 CPU 不同，118 的秒数仅作工程估计。开跑前按当时可用资源选择，不等 241。[C01] 83–92 [C09] 4–20 [C10] 4–17 [C07] 145–157 [C06] 12–15 |
| HP07 受理 | **先用甲。** 请科研（10）一次回答能否在 12/19 08:30 前后实际承接、谁能把现场凭据送进已装的调用入口、原执行端和 CL253 能否同时接手。可提前到达的合格时段也可用。不再让负责人清晨临时叫人。明确不能承接或仍缺执行方时，立即合并提乙及唯一切换时点，未确认不代签。[C01] 23–71 [C13] 11–15 [C17] 52–87 [C18] 10–41 [C22] 1–4 |
| AutoBot WOMD 旧表 | **建议同意第 168–175 行的一次用途。** 原 CL298 在 241 原域 CPU 各顺读一份，单遍取字节，核原摘要后在内存解析。核 5,858 窗、顺序、折、可替换性和旧全精度 W2、D_A。只回逐颗与等权 T_off、复现状态及行政回执。不开原账、真值或其他结果，不输出行，不自动重读。原端未到位就后置，不等它出主表。[C01] 168–179 [C44] 1–4 [C45] 1 [C46] 71–86、174–192 [C47] 13–42 |
| 本机清晨只读提醒 | **仅作一次性辅助。** 若能把结果交给已确认的接手人，可同意在 12/19 约 05:20 查一次，查后失效，不签发。若没有接手人就省去这一步。电脑或 VPN 离线不影响原服务器作业，08:30 仍须复测。[C01] 62、193–200 [C06] 7–8、25–27 [C22] 1–4 |

建议把人员衔接合成一次询问，优先落实 HP07 和 MTR 241 原执行端，顺带确认 CL298。请回报具体承接人、能开始的时段、未接手时的替代安排，无需另写三份方案。[C01] 96–109、168–175、200 [C13] 11–27

## 二　第三个模型的时间和可提前的部分

**工作预期仍取 12/23–25，争取 12/22 让 DenseTNT 具备送 T1 的条件。** 以下是推算，不承诺当天有正式数字。只有原正控通过、正式读取获准、主读和独算收齐，才能记为第三个模型。两条路线谁先完成谁先报告。[C01] 9–19 [C13] 17–27、40 [C05] 14–72 [C06] 1–27

| 路线 | 我读到的进度与推算 | 现在能省下的等待 |
|---|---|---|
| DenseTNT | 23:10 的 a02 仍在算，缓存后经过 11.48 小时，未见首组预算决定、外层退出或交还。原号仍按 48 小时。12/20 11:31 是预算时点，不能据此认定已交还。[C07] 128 [C14] 1–5 [C26] 69–115 [C66] 1 | **今晚接好精简计时和 T1 收表。** 原号若为 full107 则继续。若因预算停止，收完真实 G、退出和交还后，把精简新号、必要私表、有效期及服务器自主停续合送一次。原号异常另判，不能把预算停止算成科学通过。[C13] 17–21 [C01] 83–92、158 |
| MTR WOMD 06 | 241 连续提交 5,663 窗，按原锚换算约 3,036,484 / 3,150,786 动作。近 50、200 窗估 12/19 02:49–02:52 完算。把末次提交后约 6.5 分钟也计入则为 02:57–03:18。假设收尾两小时，交卡机会约 04:49–05:18。[C07] 133–144 [C24] 65 [C48] 14 [C06] 5–8、25–27 | 提前安排 F/C 回读和退出、全窗与原 32 窗验收。不要等验收完才找训练校正执行人。[C13] 15、25 [C23] 60–81 |
| MTR WOMD 07、08 | 139 的 07 C 已到 3,272 窗、1,818,908 动作。按两个历史段及累计速度，07 推至 12/20 04:05–10:32，08 同速顺排另加历史开销 6.605 小时，推至 12/23 07:07–12/24 04:49。按本机台北采样时刻作锚，速度取同机差分，另计交接等待。[C08] 1、6、14–24 [C49] 27 [C50] 27 [C51] 98 [C06] 9–11 | 约好 139 原认证执行方。07 的新事件产生后，先核人工验收与 06 事实，再核共性和资源，按原入口顺序一次回送。等待进程在场不保证 08 自动签发，勿预填事件摘要。[C01] 100–109 [C29] 158–189 [C30] 10–37 [C31] 7–9 |

**DenseTNT 还没有精简后的实测总耗时。** 原初始化 I 为 615.42 秒。按同一 I，原号首组 G 上限 1,235.84 秒，精简新号 64 小时条件下为 1,667.30 秒。已有 1,211.58–1,267.11 秒是分段估计。取高端时，未计部分超过约 400.19 秒就超出新号公式。首组每多 100 秒，预算推算增加约 3.71 小时。原号经过时间不能代替 G，更不能当成精简版耗时。[C06] 1–6 [C25] 20–29 [C26] 69–115 [C13] 17–21

建议一次跑完整同规模合成零档，报总墙钟、峰值和最慢步骤。计入供体、基线与先验、阈值、安慰剂、宽菜单、独算及封装，保留原四格交叉评分和 107 组判据。旧缓存约 29.06 GB，旧进程历史峰值与其机械相加约 50.18 GB，不能当作同时实占。合成版避免重复缓存，若只能部分测量，明列缺项。最终 241 仍按实测 I、G 与有效期执行。[C15] 4 [C06] 24 [C01] 83–90 [C13] 19–21

**同机排序的实际代价。** 若 12/19 08:30 两线都已就绪，沿原顺序先 HP07，取 30.48 或 56.88 小时，再接新 K6 的部分估计 47.10 小时或条件预算 64 小时，相加落在 12/22 14:04 至 12/24 09:22，未计交接、装载、T1 和独算。走 30.48 小时情景，若希望 12/22 内覆盖正控报价，只剩 57.02 小时，按旧 I 折算 G 约须在 1,479 秒以内，未计项只容约 212 秒。这个数只用于排期，不能改写科学或预算标准。[C05] 57–65 [C06] 16–22 [C13] 21、40 [C24] 64

若 HP07 缺受理人或不具备连续时段，而新 K6 已可执行，优先用不冲突的空档。若会挤占 HP07，仅提交一次明确的排序选择。K6 若能在上述时点先行，其报价对应 12/21 07:36 至 12/22 00:30，代价是 HP07 后移。新号还未就绪，不预先换序。[C01] 73–75 [C06] 16–21 [C13] 15、40

## 三　两处容易导致空等的误判

**HP07 的时段会过期。** r2 第 73 行说“条件不会过期”，与入口不符。程序检查现场和 K6 状态有效期、订单到期时间，以及从当前时刻到结束能否容纳整次运行。12/19 08:30 只能约承接人，错过时段后须刷新现场和承诺，不重跑 H0。23:10 的 241 可用主存从约 63.38 变为 62.14 GiB，相比 99.69 GiB 下限，末次仍差约 37.55 GiB。GPU0 还有两个进程。K6 退后重测，不能预支内存。HP07 要看 K6 真退及交还，不必等正控科学通过。[C01] 73 [C16] 124–132、245–256 [C20] 139–147 [C07] 128–132、150 [C06] 2、15 [C13] 15

我上一轮只计了协调端三件，漏计执行端两件。乙案确实至少牵动五份程序、两份记录。现有入口只返回待调用函数，科研（10）身份固定。22:51 未见四项登记标志；查过安装清单、现场回执和本机调用代码，未查到已承诺接手的受理人或完整在等的调用进程。更换名字也不会自动受理。[C01] 50–71 [C15] 9 [C16] 21–24 [C17] 10–11、52–87 [C18] 29–41 [C19] 12–14、53–70 [C20] 18–29 [C21] 1–4 [C22] 1–4 [C54] 1–7 [C63] 1–32

**MTR 的训练名单不等于训练校正表。** 核到 CPU 起源 407 项、36,854 条名单，解释器历史身份有记录。当前快照与 START 对照、隔离及实载、逐颗预测和独立配对尚无收货。请原端在已有许可内立即准备无需 GPU 的部分，07 保留 a0008。预测约 56 分钟仅作代理，能完整跑完且不挤占 HP07 才插空，否则接在其后。主读用正式 F，C 只做敏感性对照。[C27] 13–19 [C28] 5–12 [C60] 18–26 [C61] 1–4 [C62] 30 [C13] 25–27

另有可提前排除的读前风险。MTR 的 64 路首选若不在实际 NMS 六路内，且该原窗可替换，原 N4 拟合会停。请从既有获准无标签核验中确认 `S0_replaceable_outside`。未查到实测计数时沿原核验顺带确认，不新增扫描，不把缺值当零，也不预设已经发生。[C38] 13–25 [C39] 16–25 [C41] 48–57、87–89、139–142

## 四　补充分析做到哪一步，为什么值得保留

**D_A 原校验缺陷已经在候选代码中修复。** 按全体分母，A 表示实际换对象，D 表示 S 相对 N6 的改善。直接累加 `D_A=E[A·D]` 与 `T_off=E[(1−A)·|D|]`，核出手标志与动作、同窗两臂、弃权回退、出手数和直接补集，并从 N6 收益另算未出手正负部。交换两窗标志但保持动作不变会被拒，缺标志留空。标志与动作若一起错位仍可能漏过，须保留原拟合与菜单核对。[C32] 67–145 [C37] 200–207 [C38] 59–78 [C04] 16–20

**接入达到本机合成收表，未达到生产实读。** 我独立按原合成行和分数算术核了三表共 144 格，全部相符。科研（11）的 172 项和父端 14 项是原记录，不能重复算成我的实测。DenseTNT 到原接收器，NDPNet 走自己的 side21 分支；两者真实评分和部署尚未验收。补充字段缺失时留空并保留原主表，不改变原过门集合。[C03] 32–63 [C04] 3–8 [C55] 173 [C56] 15 [C57][C58][C59] 1–5 [C33] 14–67 [C34] 29–109 [C35] 11–30 [C01] 154–162

**另补通了 r2 称未测的 MTR 函数传递。** 本机核对 31 项源码，用合成样例替代解码、拟合及独算输入，实际调用 `three.collect → summarize_one → executed_share → attach_executed → 父端 close`。原八项主表先收，补表后收，48 格与独立计算相符。Python 3.9 对一模块延迟求注解，接收端使用内存替身。没有验证真实流、C 证书、拟合正确性、正式权限或服务器传输。无需为这一跳另读一次。[C03] 64–122 [C04] 5、9–15 [C38] 33–81 [C39] 58–101 [C40] 28–90 [C53] 1–31

**旧表补算确有价值。** 两组六窗例的 D_A 同为 1/6，T_off 分别为 2/3 和 5/3，实际出手部分的净少损失 b_A 却从 +1/3 变为 −1/6。未出手的净差很小，仍可能同时错过大改善和避开大损失。仅凭 W2 与 D_A 无法区分。[C04] 8 [C34] 29–53 [C58] 1–5

AutoBot WOMD 本轮未重开旧表。既有 W2 为 +1.209 mm，原两项均为丁，方向未定。D_A 为 +1.141 mm，描述带跨零，未出手净贡献约 +0.068 mm。由旧汇总可得，等权 T_off 低于约 0.813194 mm 时，出手部分净少损失才大于净多改善；高于约 1.953927 mm 时，出手部分反而净多损失。两点之间净少损失为正但居次，两个等号分别表示贡献相等和净少损失为零。分界只解释点值，不能识别对象身份和择时各自的因果效应。Wayformer WOMD 首读保持关闭，AutoBot 留出只搭 Q6 原次，HP07 不承担收益读取。[C42] 5–9、25–29 [C43] 2–5 [C52] 2–9 [C13] 72–78、86–90

**核查范围。** 总报 r2、相邻回执和 71 项原件摘要相符。只读服务器行政记录，118 首次默认主机校验未通过，随后经项目原有固定主机身份通道读到资源。原件索引中的 T5 指 `D:\Codex\2026-10-23\task-5`。未读真值、标签、私表或逐窗研究件，也未运行正式实验。下一次优先报告完整零档实测、承接人是否到位、MTR 训练与 139 的实际交接。新数字先报主表，补表随有随附。[C01] 9–19 [C02][C04] 1–4 [C09] 1–22 [C12] 1–7

SUPERSEDED-OK SITE118.txt 单独保存首次身份校验失败，SITE118_PIN.txt 保存随后经项目既有通道成功的独立查询。资源结论只采用后者。[C12] 1–7 [C09] 1–22

## 证据索引

```claims
C01 | sha | T5\cl1329_keyan11\REPORT_DA_TOFF_KEYAN11_20261218_r2.md | 051478771324f7d95f6233606d0c764780ee4446cd327756efa532f9cf834d5d
C02 | sha | T5\cl1329_keyan11\CLAIMS_REPORT_DA_TOFF_KEYAN11_20261218_r2.txt | 169c027734ed9a25e908cb3133e480c2a61286ab8a00a0c836e30ddc4ff1065c
C03 | sha | T5\cl_mainline_review_da_toff_20261218\check_local.py | 545d1847afc8d2253591732c7ac6d307c1286a9ba19802d070f6750d32c2b2cd
C04 | sha | T5\cl_mainline_review_da_toff_20261218\check_local.txt | 19bb08cd4232e9ca707c0ecc62a90227c82969b0218b3d21c92df8401b17191a
C05 | sha | T5\cl_mainline_review_da_toff_20261218\estimates.py | cf29bf8e2b130bdb20e5bcaea3327a8c1494043422591d4c63ed4d7e9184a305
C06 | sha | T5\cl_mainline_review_da_toff_20261218\estimates.txt | 707e73e05a9558b3a3cf08768b1c4bdac69e793bdfbbc50c6267ef6b78f4bc31
C07 | sha | T5\cl_mainline_review_da_toff_20261218\FINAL241.txt | 5663dd1ba8e5107489376913aa7d6a2a5438cab42da83ba69c75d3b9392cba50
C08 | sha | T5\cl_mainline_review_da_toff_20261218\FINAL139.txt | c6c1ff2073f368ca4b92a7e594a336540c6c3ba6e7ef107eb8911699458f476e
C09 | sha | T5\cl_mainline_review_da_toff_20261218\SITE118_PIN.txt | 8e4ad258f867a551b2379baf7bd0eac436922f17cd54ac14629acabe81bad1da
C10 | sha | T5\cl_mainline_review_da_toff_20261218\SITE243.txt | 0d8933f5377dbe7574e447210a9cb328e35cc0faf2e59164add09b0feabc2952
C11 | sha | T5\cl_mainline_review_da_toff_20261218\SITE241.txt | b1fbd89f36285207e38bb92a41d0caf0c256535e607cc238cbf5efb45a32ae1e
C12 | sha | T5\cl_mainline_review_da_toff_20261218\SITE118.txt | 8d4159d31d286a090e86a40d7190a071f3c8cba032d7b0a9b2426d1f2d5d283d
C13 | sha | T5\cl_mainline_next_keyan11_active_20261218\NEXT_KEYAN11_DA_TOFF_r2.md | d6520e8cd7fa22d976a62c8cb487c05d0938c106f10afe140f6beeb476be923d
C14 | sha | T5\cl1329_keyan11\next29\DERIVED_r3.txt | 848dcc46639a4c6472249b5c51325155be33b75050fb352fd9184eeb6190f1d1
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9791_10.4.42.241\stdout.txt | c4e9f518cf803be03bdee0444b27bd0454e4da7bd8802444979794c848a9ca7c
C16 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C17 | sha | T5\cl1326_keyan10\hp\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C18 | sha | T5\cl1326_keyan10\hp\disk26.py | 9713d3dd26d2b7c9a24e115d38045a7b78b2a9058f9fae1236108cc34955c01a
C19 | sha | T5\cl1324_hp_origin\handoff24\registrar24.py | 640a0a84491844713d081d960223031d837d249b001f16e18be357fcce94d8fb
C20 | sha | T5\cl1324_hp_origin\handoff24\custody24.py | aeda7f37bd2ef2566d69ddc34892ca735edb6b7ae5ec3d91d29fa76b31da500f
C21 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C22 | sha | T5\cl1324_keyan10\PC_OFF_241.txt | cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49
C23 | sha | T5\cl1326_keyan10\hp\supply25.py | d5893c678e3f2217601e8dc20bdd5c5a8c2b393de38ad1a3aad3cf59c548e07a
C24 | sha | T5\cl1328_keyan10\SUMMARY_CL1328_r2.md | 7e6dcb725b5c65bccd6939ac3ee5f1585a5c73164bed599b5a06023110f8aec1
C25 | sha | T5\cl1328_keyan10\work\more.txt | 0155ba88580c24095f94621829632d9ccca09fa48eb7a43ce33149fddabb1913
C26 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\REPORT_MT241_CL1312_r2.md | 2afea4be7c1c50013aa944d4a4a26287f5e395221998d9f4f51343c1f218d4b5
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\parent.py | b4c376c5d1b5c4ed56a32078f307fdd111eca9d4290c5ac9c05918d15f3103fe
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\custody.py | 51d1a944e4f4a2a670ca68e61d78f15f58fbb1915604f16fd147e3d47abf86c8
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\CUSTODY_R2.md | 34b8dbc01659fb205aa99997ac175cafe7b92ab1d636a2f0cab4d8e9a18d51f3
C32 | sha | T5\cl1329_keyan11\da29\r2\executed29.py | c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278
C33 | sha | T5\cl1329_keyan11\da29\r2\tables29.py | 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827
C34 | sha | T5\cl1329_keyan11\da29\r2\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C35 | sha | T5\cl1329_keyan11\da29\r2\t1_receiver29.py | 4c64a8b16f2793af9dbf48840b85fbb2142c95d9ad32ef77f4928e4a8531ef6f
C36 | sha | T5\cl1329_keyan11\da29\r2\run_e2e_r3.py | 436dca31d96f32c4863643250d28a16a0c17a43dfcb0b3eeeb032aefd4473aec
C37 | sha | T5\cl1329_keyan11\da29\r2\cand\t1\main.py | 6f69193c185fe40ba164e1ce499a09d71a6da85acc1b644e21bfca9cdb247659
C38 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
C39 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\three.py | 15cf2fb29227097c4f6fd5262216238165016e89d2202029e4cdf3d96b3de052
C40 | sha | T5\cl1329_keyan11\da29\r2\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C41 | sha | T5\cl1329_keyan11\da29\r2\e2e_03\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C42 | sha | T5\cl_mainline_next_keyan11_active_20261218\verify_active.txt | 660aea2121180148daf50cc67d37eca34e4fe26a08e2539a8f6892ee6fa96cfe
C43 | sha | T5\cl1329_keyan11\supp_w2\r2\DA_EXISTING.tsv | 6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32
C44 | sha | T5\cl1323_keyan10\OWNER_ARM.txt | 908810fe571e4e2416ab1df1e58f99417f547a9738c9295f8cdc973983b60adc
C45 | sha | T5\cl1323_arm241\RECEIPT_9679.json | 55aff196c1efce8552e0afa0de245e4b57facd5cc0e606a9c3c34f5e7001e7ea
C46 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C47 | sha | T5\cl1321_keyan10\candidate\arm\arm20.py | 95d10e3864fa365003d22150c5adaea0a83b5abf5b522b36d9dc663ce2cf82a7
C48 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9769_10.4.42.241\stdout.txt | c42e62fd68e9d64d19dad6a6bef6963b1ef31b1d3153f568f777cbf959bf940e
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c001_139.out | 3346095da340ee4999522b398637aff1fb0f4d0f0fc8b8b1bf338f3520f87d50
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312018_139.out | adf2a94c9cb56a6226d47a13e8c9eacc731320e983bb981280d02dc070427a6e
C51 | sha | T5\cl1324_keyan10\DELIVERY_CL1324_r1.md | db8a99ff6946eb34e55c04a48b788265ecc71b5939c3566b2ddfbc28fd11dc24
C52 | sha | T5\cl1329_keyan11\supp_w2\r2\W2_ORDERING_WOMD.tsv | a2bc417767747ba67415bd414e914ffc032ffb516993c8b98243325bf5094166
C53 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\OVERLAY.tsv | c86546a039e43436fd64cae5f1ab503fcfb0cfa73d0bff5f1f1f6f418f842ffd
C54 | sha | T5\cl1324_hp_origin\handoff24\FILES.tsv | ae1b5766fc0490014f4874e0973b61859b9cd7100f2aba59df54d715f097682a
C55 | sha | T5\cl1329_keyan11\da29\r2\e2e_03\E2E_CHECKS.txt | 96b52f78136d2fe01218a830e3b1557286aeff50644e224cbda143415e2b508e
C56 | sha | T5\cl1329_keyan11\da29\r2\parent_02\PARENT_CHECKS.txt | b79c093029f65bd2bb8b5a47d0a524ffd9688b0b40eb45f0bea6a88192542650
C57 | sha | T5\cl1329_keyan11\da29\r2\e2e_03\E2E_T1.tsv | 6b59291ca29e18ceecdc05a570df5b857efe77a54fa147c4ec53277723596a0c
C58 | sha | T5\cl1329_keyan11\da29\r2\e2e_03\E2E_TOY.tsv | c9dc72c70cf3e45b84517f70f369000c7985cd91e054ce4779c42800080f9b58
C59 | sha | T5\cl1329_keyan11\da29\r2\e2e_03\E2E_MTR.tsv | e99c0addaa87547bd5cbd82e8c02b04698ad0dee98551cf39df93fda1f7ca1db
C60 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C61 | sha | T5\cl1309_keyan10\OWNER_MT_A02_CL1309.txt | 0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b
C62 | sha | T5\cl1312_keyan10\SUMMARY_CL1312.md | 10bc55b0c0bc2359d951ba19ac0b08382fcdc0dbf6032cce48efd37e86c8d3d6
C63 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9792_10.4.42.241\stdout.txt | cc9f25152fd9dbc82b8fba83d7df6c7b00164ef92c4bc4329f5ed67e09dc190f
C64 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9790_10.4.42.241\stdout.txt | dd2c284cb159842dcbc8461a63d8a7011b0d97cc41122b8384f7234e82580944
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c004_139.out | 911313e7a448ad5f3badacd9d4653f39ac8de3bb9e6435032ed5f9b046498560
C66 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9789_10.4.42.241\stdout.txt | 41773980e3ffb0f74ac2b9a111e4bdb610c51d0e6fc604e463f898b64407187e
```
