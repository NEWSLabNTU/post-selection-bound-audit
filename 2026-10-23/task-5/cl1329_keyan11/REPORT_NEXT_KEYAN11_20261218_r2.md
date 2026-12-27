# 科研（11）回报｜CL1329 后主线指令的首轮执行
Tier 3 - 涉及 HP07 一次性读取的受理人安排，接错会出现两端同时受理或无人受理。本件不发令、不登记、不改原号，候选代码都放在本机。
Action: none

科研（11），Claude Code。2026-12-18 21:53，台北时间。CL635，v6。给负责人，由负责人转主线总表。本件为 r2，取代同目录同名无后缀的一稿。那一稿没有交付，提交门拒收了它，原因是方案乙的一条代价说明没有带出处标记。两稿的数字和结论相同。指令 r2 的摘要与负责人给的值相符，相邻回执列 77 项，结尾为 RESULT: PASS。[C01][C02]

**没有新的正式数字。** 本轮的实际运行证据有三类。241 只读查询 #9779 至 #9784 共六次，139 只读查询一次。两条线的 D_A 候选代码各做了一次合成数的离线贯通，共 47 项核对，0 项失败。没有发令、登记、开件，没有读真值、标签、私表或逐窗研究件。[C03][C04][C05][C06][C07][C08][C29]

**需要负责人现在定的事有一件：HP07 由谁受理。** 首个合格时段最早在 12 月 19 日清晨，现在没有人能在那时受理。详见第一节，方案甲和方案乙各一段，可直接确认其一。

## 一、HP07 受理：入口已装，受理没有落实，没有开件

**入口已装。** 241 上 `KEYAN10_CL1324_coord_hp_33b11c2d7ee13271` 目录有 coordinator24.py，12,528 字节，12 月 18 日 11:18 装入。`KEYAN10_CL1327_HP_9713d3dd26d2b7c9` 目录有 disk26.py、hp25.py、quota26.py、supply25.py 四件，15:47 装入，权限均为 0400。五件的字节数与本机原件相同。本轮没有在服务器上重算摘要。[C05][C12][C13][C14]

**受理没有落实。** 我查了三处，都指向同一结论。[C05][C10][C12][C13][C14]

- 241 上没有等着受理的进程。本账户的 tmux 里有 MTR 06 的 cl1310_shared_c06、Wayformer O 的原受理进程 503574、K6 的两个进程，此外没有别的。[C05]
- 入口代码按设计不轮询、不设服务。受理人要在合格时段进到 241 的一个 tmux 进程里，先调 disk26.prepare，再调 hp25.on_slot，并提供经认证的 MTR 06 验收决定、现场对象、排程对象和订单字节。[C12][C13]
- 交接件第 27 行写明尚无已生效租约，本机也没有会唤醒的定时项。第 5 行写明科研（10）在我接手后停止例查。已装的 coordinator24.py 第 24 行和第 235 行把订单的签发人固定为科研（10）的线程号 01a279ce。所以在不改字节的前提下，能出这张订单的是科研（10）一方。[C10][C14]

**没有开件。** 21:36 的 #9781 里，.code、.coord、.slot24、pair 四个行政冲突标记都是 false。[C04]

**执行端和供核端的真实身份。** H0 回执记的执行端是 AutoBot 留出线，Codex 线程 01a26fb4。供核端是 CL253，Codex 线程 01a27480。原批文把受理限定为科研（10）在 241 办。[C16][C17][C11][C15]

**为什么今晚要定。** K6 最早今晚到凌晨退出，MTR 06 的 C 估 12 月 19 日 02:17 算完，都是外推，依据见第三、四节。加上回读和验收，首个合格时段最早在清晨。[C36]

### 请负责人确认其一

**方案甲，我建议用这个。** HP07-a01 的受理与对账仍由科研（10）办，它只做这一步。科研（11）在 K6 实退、MTR 06 验收放卡、现场复测达标后，把复测回执的路径和摘要交给负责人。负责人唤起科研（10）的 Codex 线程 01a279ce 上 241 受理。受理人、已装字节、执行端和供核端都不变。代价是合格时段到来时要负责人转一次话。时段若落在凌晨，就等到早上再接，中间的空卡可以先给 MTR 训练校正的预测段用，不占 HP07。[C11][C14][C40][C41]

**方案乙，备选。** 本号的受理与对账改由科研（11）办。拟接人是本 Claude Code 会话 1d76c98f-eaa2-463f-aa7b-74c5e904136f，用本机同一 Windows 账户和 241 的同一 thsxw 账户，走原 ssh_log.py。执行端仍是 Codex 线程 01a26fb4，供核端仍是 Codex 线程 01a27480，科研（11）不执行、不供核。分界是负责人书面确认的时刻。从那一刻起科研（10）对 HP07-a01 停止受理，不再调 on_slot，不再出订单。新端的字节冷装并独审通过后才生效。241 上本号的四个排他标记保证同一号登记一次后不能再登记。范围限于本号的受理与对账。[C12][C13][C14][C16][C17]

方案乙有三处代价，请一并知悉。[C12][C13][C14]

- 要改字节。coordinator24.py 第 24 行的线程号要换成科研（11）的标识，hp25.py 里钉的摘要、disk26.py 里钉的摘要和目录名都要跟着重算。三件新字节要独审和冷装。工时没有实测，我估不出比半天更准的数，赶不上明早的首个时段。[C12][C13][C14]
- 证据强度与原批相同。两端共用 241 的同一账户，无法从技术上排除改写。
- 一处披露。本项目目录下更早的 Claude Code 会话做过留出线的工程准备，例如 CL999 和 CL1183，它们留下的笔记我读得到。HP07 的执行端是 Codex 线程。本会话没有执行过 HP07 的任何一步，也不持有它的凭据。

未获确认前原分工不变。我继续核原状态，备交卡资料，不代办受理。

## 二、D_A 已从原出手标志接到最终表，两条线都是已接通未实读

两条线各自独立。每条线新增一个有符号加权和，放在独立字段里，没有进原四个非负汇总，也没有进原定长元组。最终表在原 18 列之后追加六列：D_A_mm、D_off_mm、N_A_vs_C_mm、S_acted、windows、D_A_status。D_off 等于 W2 减 D_A，N_A 相对 C 等于 W1 减 D_A，两项各另做一次同窗直接求和来核，不靠相减自证。[C18][C20][C29]

| 入口 | 标志从哪里取 | 在哪里累计 | 怎样到最终表 | 要重绑的字节 |
|---|---|---|---|---|
| DenseTNT、NDPNet 的 T1 | 原 main.py 第 204 至 206 行的 S_abstain，写入前已与 acted 核过一致，第 362 行读回 [C32] | 新件 tables29.t1 先原样调 tables21.t1，再从同一批 F0-29 行按全体窗等权累计，逐颗先配后合 [C19][C49] | link18 第 83 行原样转交。新件 t1_receiver29 包住原 t1_receiver24，最后一步交给 paper29 追加六列 [C21][C20][C46][C51] | main.py 改一处调用，新摘要 6f69193c，link18 的钉值随之更换。登记端改绑 t1_receiver29。新增四件 [C24][C25] |
| MTR 正式 F | cl1327_mt 的 main.py 第 55 行 on，与 z.W2 同序 [C33] | 第 73 行后加一行调 executed_share，用原独算的 W2 向量再算一遍，并核对既有出手计数。结果单独放，不进 native27 [C26][C28] | three.py 在丢弃逐颗对象前取走标量，合颗后绑到原 W1、W2 点值，写进 gain24 的独立键。paper29.mtr_f 追加六列 [C27][C28][C20][C50] | OVERLAY 里 main.py 和 three.py 两条换摘要，新增 executed29.py 一条，其余 28 条不变 [C35][C26][C27][C18] |

**合成贯通的结果。** 下表是合成数，不是实验结果，用来证明代码行为。每颗 10 个窗，含空菜单、有菜单弃权、出手、出手但收益为零四类。[C30][C31][C23]

| 合成颗 | W2 | D_A | D_off | 出手窗 | 说明 |
|---|---:|---:|---:|---:|---|
| 06 | +0.525 | +0.675 | −0.150 | 5 / 10 | 若把有菜单当成出手，会得 +0.525，与 +0.675 不同 |
| 07 | +0.625 | −0.375 | +1.000 | 5 / 10 | W2 为正而 D_A 为负，负值原样保留 |
| 08 | +0.100 | 0 | +0.100 | 0 / 10 | 全体弃权记 0 |
| 均值 | +0.417 | +0.100 | +0.317 | 10 / 30 | 三颗等权 |

另外核了四种出错情形：缺标志、标志与动作不一致、独算向量不符、出手计数不符。四种都是把本字段留空并写明原因，原 18 列逐字节不变。一颗未过门时，表里是过门两颗和它们的均值。[C29]

**没有验证到的部分。** 原 main.py 的评分段和 MTR 的 summarize_one、collect 整段没有在本机跑，它们要真实读流和服务器环境。本机跑的是新插入的函数，以及从已对齐产物到最终表的整条链。本机解释器是 3.9，MTR 原包的 analysis_core.py 第 47 行要 3.10，核对脚本对这一个模块按原字节延迟求注解后加载，候选件和原件的字节都没动。MTR 主读的父端收表件目前还没有人写，接的时候要改用 paper29.mtr_f，并把独立键列进报告投影。[C23][C29][C33][C34]

**各格现在的标注。** [C52][C29]

| 组合 | D_A 的状态 |
|---|---|
| AutoBot WOMD、AutoBot nuPlan 留出 | 旧值，沿用 |
| Wayformer WOMD | 缺值，保留代数界，不重开 |
| DenseTNT、NDPNet WOMD | 已接通未实读，字节差异随 T1 申请合送 |
| MTR WOMD | 已接通未实读，字节差异随主读申请合送 |
| Wayformer nuPlan、MTR nuPlan | 未接，到原定读取时再接 |

## 三、DenseTNT 正控计时

**实测。** 21:48:23 原进程 531296 状态 R，decision-time、budget-close、returned、outer、terminal-fault-a02 五件都没有出现。缓存在 11:41:41 就绪，初始化 615.42 秒。到这次读数已过 36,401 秒，即 10.11 小时，这段时间不是 G。两次读数之间平均占 7.77 个核。[C06][C03][C36]

**外推。** 旧规则容许的 G 至多 1,235.84 秒。CL1328 的合成表里，原实现一列已覆盖的各项合计 38,738 至 54,357 秒，即 10.76 至 15.10 小时。若首组从缓存就绪起算并按这个量级算完，首组回执落在 12 月 18 日 22:27 到 12 月 19 日 02:48 之间，决定会是 stop，随后退出交还。现场已过的 10.11 小时与这个量级相符。[C36][C38][C43]

**未知。** 合成表没有覆盖的项会让首组更晚。到 02:48 之后仍无回执时，照原 48 小时规则等到 12 月 20 日 11:31，不抢停。[C36][C43]

**对精简新号的含义。** 真实 G 一到，可以用它除以合成表的原实现合计，校准合成秒数到服务器秒数的比例。精简再优化的已测小计是 1,212 至 1,267 秒，按旧 I 的准入上限约 1,667 秒，留给缺项约 400 秒。[C38][C01]

**缺项本轮没有补测。** 供体构造、基线与先验、阈值、安慰剂、宽菜单校验和投影包装都还没有计时。原计时是在 WSL2 里做的，cost01.txt 首行记了内核。本会话不用 WSL，这是具体的工具缺口。我改用 Windows 原生解释器重测，同机不同环境的绝对秒数不能直接对比，可看相对降幅。也可以等 K6 退出后在 241 的空闲 CPU 上跑同一脚本，不与 HP07 抢。这是我的下一项工作。[C44][C38]

T1 收表端已备好，见第二节。原号交还并拿到真实 G 之前，不送新号申请。[C21]

## 四、MTR 的下一次可执行时点

**241 的 06。** 21:48:28 连续提交到第 5,581 窗，目标 5,858 窗，动作 2,995,017 / 3,150,786。近 50 窗每秒 9.64 个动作，C 估 12 月 19 日 02:17 算完，这是外推。之后要核 F 和 C 的回读、真实退出、全窗和原 32 窗，科学验收通过才交卡。终态出现后我按原合同核。[C07][C36]

**139 的 07。** 139 主机时刻 21:44:49 已提交 3,170 窗、1,758,077 个动作。我前后两次取样相隔约 80 分钟，其间每秒 13.22 个动作，C 估 12 月 20 日 03:00 算完，这是外推，比主线推算的 06:03 略早。08 由 MT139_CL1324_custody 在服务器上接，不从桌面发。[C08][C36][C01]

**训练校正 MT-CL1308-a02 的现状。** [C39][C40][C41][C42]

- 已办结：CPU 起源段 12 月 16 日 15:23:56 在 241 验收，核过 407 项输入，名单 36,854 条。同日 22:18 的 #9630 补齐了解释器凭据和 165 份源码的身份。
- 还没有：当前 407 项元数据快照与 START 的对照、隔离导入和分发检查、逐颗运行与模型凭据、现场隔离和容量、逐颗预测、独立配对和制表。GPU 段和配对段都没有登记。训练校正表还不存在，核过名单不等于表已收。
- 许可：CL1308 申请的第一至六项连同 CL1309 的替换号已经批准，执行人是原 MTR WOMD 241 会话，逐段签发和收货。这一范围不用再问。
- 本机能查到的最新记录就是 CL1312 这份。MTR 执行目录里 12 月 17 日的 cl1314 至 cl1319 各目录我按名称看过，没有逐个打开。

**训练校正预测段的可执行时点。** 最早是 MTR 06 验收放卡之后、HP07 开件之前的空档。三颗纯前向按原申请是 0.16 至 1.24 卡时，原记录给的预测代理约 56 分钟。HP07 若一早就能接，这一段排到 HP07 关闭之后。它要原 MTR 241 执行会话在线办。该会话现在是否还在，我没有核实。[C41][C42]

**主读。** 用正式批 F 的冻结选择，C 只做数值敏感性对照。出数时间取三账、训练校正、冻结、读权四者中最晚的一个。按 139 现在的速度，三账收齐仍在 12 月 23 日至 24 日，主线的 12 月 23 至 25 日工作预期不用改。[C01][C36]

## 五、需要负责人裁定的只有一项

**HP07 的受理人，方案甲或方案乙。** 其余事项都在已批范围内，不再问。

两处只需知悉，不用裁定。MTR 训练校正的预测段要原 MTR 241 执行会话来办，空档可能出现在 12 月 19 日凌晨到早上。D_A 的字节差异分别随 T1 申请和 MTR 主读申请合送，不单独送审。[C24][C26][C27]

## 六、接下来

1. K6 的决定与退出、MTR 06 的 C 完算，哪个先到就先只读核原状态，随后复测 HP07 的主存、显存、净盘条件，把回执交给负责人。按 #9781 的读数，K6 的匿名页和三块缓存若全部归还，241 可用主存约 107.81 GiB，比下限多 8.12 GiB，这是情景估计，要以实退后的实测为准。这两个事件都可能落在凌晨，本会话没有自动唤醒，负责人下次来消息时我先核这两项。[C04][C36]
2. 补测 DenseTNT 精简版的成本缺项，拿到真实 G 后校准比例，备好精简新号的合送件。
3. 给 MTR 主读写父端收表件，接 paper29.mtr_f。准备训练校正 407 项映射的核对脚本，供原执行端用。

```claims
C01 | sha | T5\cl_mainline_next_keyan11_20261218\NEXT_KEYAN11_AFTER_CL1329_r2.md | 02f5f544782159cacdafae71238a08888fdf7d04d63b5e7e00863ce3c30b56e1
C02 | sha | T5\cl_mainline_next_keyan11_20261218\CLAIMS_NEXT_KEYAN11_AFTER_CL1329_r2.txt | 94c6d1700bb01da108b84c507a0f753733529be59bac55ff168176f551ea48d2
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9779_10.4.42.241\stdout.txt | b2426c2ebe11c8103369215e11c23f822f6afd103951439e7c3769d2da8fff0e
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9781_10.4.42.241\stdout.txt | 8f27ad7b0192be7c2f873036509f385e991e61304f18c031ca20392f8a923427
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9782_10.4.42.241\stdout.txt | 482d6b99c351e613f660751d04ceac50a5fe86351e741b9f67685b3cfba567ba
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9783_10.4.42.241\stdout.txt | 54a2df615804f8b49f8d9983acbfa08bead316df1e522c5a29cb54e2bd897488
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9784_10.4.42.241\stdout.txt | b31439761ec0274835664d1c0c68578c2668425bd95876a3607bf2b987be6961
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c002_139.out | b55ca1533861c5139063a171f63fcfd3617a683d0c63bffd4dc8d4ee84d54188
C09 | sha | T5\cl1329_keyan11\status\s241_hp07_acceptor_01.sh | f920b5b4aa08cfe88419ea25dc57395b90c1079423c821835b99b8eb0d6ce735
C10 | sha | T5\cl_handoff_keyan11\HANDOFF_KEYAN11_r2.md | c490a93556ff765ebb77a92f0cbfb1c734f8f5845c8ac60cfb7078278ce34985
C11 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C12 | sha | T5\cl1326_keyan10\hp\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C13 | sha | T5\cl1326_keyan10\hp\disk26.py | 9713d3dd26d2b7c9a24e115d38045a7b78b2a9058f9fae1236108cc34955c01a
C14 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C15 | sha | T5\cl1324_keyan10\PC_OFF_241.txt | cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49
C16 | sha | T5\cl1307_keyan10\RECEIPT_H0_heldout_CL1307.json | e055465b5c41601ff88b8a3edd127a7ea5ff79533878b5fd54f8998e08f45645
C17 | sha | T5\cl1307_keyan10\RECEIPT_H0_COMBO_CL253.txt | afccb78791759482bb9150225226ba52af8dc9220d637f463d9ea0491f1c786e
C18 | sha | T5\cl1329_keyan11\da29\executed29.py | 53669d72700dfe3c5dd95ea0ef6ef48b0907ce6747c51f0ca0a902c188a95a70
C19 | sha | T5\cl1329_keyan11\da29\tables29.py | 5dcc7c9ec90aea3c6d13fca414d48ef1104537d168b1ab5848737862df0e3782
C20 | sha | T5\cl1329_keyan11\da29\paper29.py | 2907827f111e6bfe326106c24d75eed7cc53a356ecb33a36b2fb841d237b47e3
C21 | sha | T5\cl1329_keyan11\da29\t1_receiver29.py | 25cd911ead9316e9fec0e5c51d288a00c807781e2f5b16ce798f0ff95f3593a2
C22 | sha | T5\cl1329_keyan11\da29\make_candidates.py | 714d3ce1c824640744a9453e2222c5d48a03d61d4693282d35a595ca5a02934e
C23 | sha | T5\cl1329_keyan11\da29\run_e2e_r2.py | 537f0415585fee957b4b3d819f07642ea7e25f8fd82e30e0b5f28bd8b75282d7
C24 | sha | T5\cl1329_keyan11\da29\cand\t1\main.py | 6f69193c185fe40ba164e1ce499a09d71a6da85acc1b644e21bfca9cdb247659
C25 | sha | T5\cl1329_keyan11\da29\cand\t1\call29.diff | 15b7f188f74c4af7163b3ce78865ee040b40a7df5f0a992a93a9e92208b4098f
C26 | sha | T5\cl1329_keyan11\da29\cand\mtr\main.py | 8ba944feeb8d18e8397cc5576eebbb828e2fc2f027bdbdde0cd7dac407f17d1d
C27 | sha | T5\cl1329_keyan11\da29\cand\mtr\three.py | a740b010eb906c46611c542cdc5ce4c1fb1ad8b335f3be353462249a08ac693a
C28 | sha | T5\cl1329_keyan11\da29\cand\mtr\mtr29.diff | 392248e98fb3ef7a9e629cb974009d448e771f7873a4410bcadcb398704d27c4
C29 | sha | T5\cl1329_keyan11\da29\e2e_02\E2E_CHECKS.txt | 67e483446c7c6953245dadcfe951d4b707469aba3d056bdc9e58c6d8d8cf6938
C30 | sha | T5\cl1329_keyan11\da29\e2e_02\E2E_T1.tsv | 594cbc18524de54a70afbc12f72e7c09dff70aed4febcdd432de0fd1b6d40100
C31 | sha | T5\cl1329_keyan11\da29\e2e_02\E2E_MTR.tsv | 6e519ed66b6493aa48b447d6e9a5a3ddcd5223d7e4f1b178dc81af2b401ab593
C32 | sha | T5\cl1321_keyan10\candidate\t1\main.py | bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\main.py | f05d723efd0b2a14948c38abc7befefafead5feaab3373e2dce2c1e67fc1733e
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\three.py | 3980904011fd071c1afdbbff5d710a01f958a276ccc037749bb7e0817b1a481a
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\OVERLAY.tsv | 23c72c5b700a86541079bcc6f6e62f8924063827f61db0122e1a8ad0e2092a6a
C36 | sha | T5\cl1329_keyan11\next29\DERIVED.txt | 1d2d95e288d85b95d5dabfa0556184d89284fea9bdb5a39be70ca8c90372dcc7
C37 | sha | T5\cl1329_keyan11\next29\derive.py | 7ab18f216707d0433a1e3a0548ba2534ab2af5d5c553da2ee970d7ae74fe4b3d
C38 | sha | T5\cl1328_keyan10\SUMMARY_CL1328_r2.md | 7e6dcb725b5c65bccd6939ac3ee5f1585a5c73164bed599b5a06023110f8aec1
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\REPORT_MT241_CL1312_r2.md | 2afea4be7c1c50013aa944d4a4a26287f5e395221998d9f4f51343c1f218d4b5
C41 | sha | T5\cl1312_keyan10\SUMMARY_CL1312.md | 10bc55b0c0bc2359d951ba19ac0b08382fcdc0dbf6032cce48efd37e86c8d3d6
C42 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C43 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1328_mt\cost01.txt | da179f963a0f2e585159f93cbcdc35adab89dea35a479845840a235cb5906f8f
C45 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C46 | sha | T5\cl1324_keyan10\dense\t1_receiver24.py | 568a65e62f73173024f55c4e686633624af1eff03d63cb34fc6c8d9c067fcc97
C47 | sha | T5\cl1323_keyan10\paper23.py | 7494b89d6367200de35b0c48620ae596f7eacdc001d3b33dddb8dbf66ff3df78
C48 | sha | T5\cl1324_keyan10\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
C49 | sha | T5\cl1321_keyan10\candidate\t1\tables21.py | 385bcae506d5f0a514497d125aa2468da15040a17acbd6963615f1a7209c40b0
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\fitted24.py | a5d22349b62871b0d085281a4fcff4ee5de6f77c84988df2afc53640fece50a8
C51 | sha | T5\cl1321_keyan10\candidate\t1\link18.py | f55427cad701e7d9a90b786d3ebefd15a17af8a20967bd8c204acea330ab1c48
C52 | sha | T5\cl1329_keyan11\supp_w2\r2\DA_EXISTING.tsv | 6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32
```
