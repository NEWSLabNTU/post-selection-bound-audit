# MTR WOMD 同源速度及两段附录同次接入　原岗本机交接第二版 [C700][C720]

Tier 1 - 错位或先取正式记录会破坏配对或越过原授权。只交受托只读候选和合成证据 [C700]。
Action: none
台北 2026-12-27 01:40。两项本机首跑通过。未接站、未读原造数或实物、未预记。目录接法不符，禁止使用此候选实取 [C700][C713][C716][C720]。

## 本次交班结论与目录差异 [C708][C720]

本版单独出具交班，取代未填时、未发的 HANDOFF_JOIN_PC.md 的交班用途。初稿、已定候选、计划、报告及首跑原始输出原样保留，补记只按统筹后到的点名行静核。没有改程序、重跑、另测或实取 [C719][C720][C713]。
**候选不可现场使用。** 我把种子目录当作文件所在的末级目录，替身第 99、108 行也照此布置，未覆盖真实的记录子目录。两项首跑只支持替身存取下的内存接入及顺序结论 [C708][C709][C713][C720]。
原 common41.py 第 85–86 行只给主根或备用根下的 records_种子。seed41.py 第 164–185 行用 fresh 再建 stage_XX 或 finish_XX，完成较后阶段时还有 _of_YY 后缀，实际子目录列入 folders。store41.py 第 81–88、201–205、218–231 行把 Sink 和最终成员名置于该子目录 [C19][C721][C722][C720]。
当前 join27.py 第 126–135 行要求 folder 的末级恰为 records_种子，第 217 行先作投影。传原真实子目录会在 identity 阶段停止，尚未请求该批记录。若传种子目录则拼出的文件路径少一层，不得以改投影、移动文件、试探目录或另找副本来适配 [C708][C720]。
后续若另派，须按已认证的原 folders 逐件绑定主根或已准备用根、种子、阶段子目录与末版名，核归属、唯一性及原摘要。不能假定三件在同一子目录。此处只列差异，未修复，未核实物或认证现地路径 [C17][C18][C721][C722][C700]。


## 0　第零步与适用边界 [C700][C701]
先验派发相邻旁证存在、摘要、末行通过及填时后绑定，再核正文。原交接与相邻回执的绑定也相符 [C702][C703][C660][C661][C704][C705]。
原 Flow 把 review 和 confirm 留给宿主，旧归约只交汇总，旧附录单收逐窗列。同额不保序及只凭身份放行两项风险均有接口依据，未见派发理由与原证冲突 [C630][C505][C640][C700]。
新目录只补两项接入，旧合成未重跑。分段仍为描述性附录，低速原判据与原不可用项不变。未用本例替代两份指定造数 [C660][C700][C711][C713]。

## 1　同批同列与验收 [C711][C712]
本机替身调用本目录 join27.py 的 once(holder)，不提供命令行、发票器、扫描目录或自行放行入口。其 SHA-256 为 ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13 [C708]。
并列接点 reduce_join.py 的 SHA-256 为 1deacf02b8945df96654d2b7e52a79e94a626953beb49937bdaa8d1780b8a29f。仅在已核原模块的独立命名空间替入 low_speed、analyse 和行序核对函数。生成脚本、输出及与原两个函数的逐行差异原样保留 [C706][C704][C705][C707][C505]。
程序按相对位置引用原 speed27.py、segments01/segments.py、post27.py 和原补位内核。核摘要后按原字节装入，正式三颗步骤才接原补位函数。固定位置与各件摘要见本件末尾及首跑原证 [C630][C640][C505][C216][C708][C713]。
接点第 12–17、41–47、59–77 行取同一份原序、层号、外折、九切点、通过颗及配对抽号。原核行通过后，原低层计算的等权逐窗矩阵固定为只读，直接用其第五列 S 减 CG，先核列字节，再按已验各颗逐窗独立核同。附录不接受外来差列或自行抽号 [C706][C505][C640]。
附录只替代原 middle_high 待定说明，不改 P10、固定组、借菜单差或补位。每折报第七切点，原第 3 至 6 层及第 7 至 9 层分别报窗数、均值、配对百分之九十五带、全窗分母带符号贡献和缺项原因 [C640][C660][C706]。
两行计划在首次运行前已通过文证并固定填时后摘要，核验脚本为 records/check_join.py，SHA-256 51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97。实跑前后脚本、宿主和所用数值源码摘要相同，首次原始记录为 records/check_join.txt [C709][C710][C711][C712][C713][C714]。
新例共五十窗，每折十窗。三颗替身中、高段各二十、十五窗，均值负六、八毫米，贡献负十二除五及十二除五。两带与同一矩阵按抽逐次取窗的计算相符。核同原两种低速、I、R、两种借菜单支持及五项补位点和各颗折数。只换同段两行，和不变，仍按计划拒绝 [C709][C711][C713]。
本例全窗都可换，两种支持恰好相同。新接点验证了两个出口，未用本例重验旧支持差异或全部旧数值。所有数值都只属于本机小例 [C709][C713][C700]。

## 2　读取清单与顺序 [C700][C708]
一个进程串行办理。以下仅为本机候选的次数和接口，目录差异未解决，未获实用记录 [C700][C708]。

|接点 [C708]|唯一来源与最大次数 [C700][C660]|核验及接收 [C708]|
|---|---|---|
|acquire [C708]|原保管端按另批单号一次排他取得，独立限制程序字节、时效、用途、接收人、前态及跨进程消耗。预给三组已有投影摘要和 Case 指纹，不得为生成它们预取正式件 [C700][C630]|须先独立认证作用域、原根、原许可、清单和原序绑定。acquire 接 scope 及代码摘要组，返回固定的许可字节。不得让待取记录给自己背书 [C708][C660]|
|admin [C708]|按 planted、blank、formal 各至多一次，从已验原口交角色对应的只读行政投影。原 b01 两个根各限 06，最后是 run1 原三颗 [C331][C630][C660]|按第 99–144 行把退出和 HANDED 的交接字段、末版记录及原批身份接回 Case。批序、整份投影摘要、独立 Case 指纹与同一 Parent 全符才取本批数据 [C74][C18][C630][C708]|
|无标签输入流 [C401][C630]|首批核通过后，取原 inputs.input.path 对应清单至多一次。按 windows 顺序由原 npz_root 和成员名定位，每窗至多一个成员。后两批不给源 [C401][C708]|整件先核摘要，清单只留 meta.window_id、file、sha256。成员只解当前帧有效位与自车第 20 帧第 35、36 列，提升双精度求速。共享键序、外折、可换位和速度。不开其他清单、账或场景 [C630][C660]|
|原汇总记录流 [C17][C18]|每颗次只收末版 F_acted、F_statistics、F_product 各一次，共五颗次至多十五件。F 仅用指针摘要。当前候选直接按种子目录拼接，遗漏阶段层，见开头差异。实取暂停 [C19][C505][C708][C720]|按原 receipts 的最高合法后缀对齐末版，核整件及源、index、门、原序、单位和抽号。支持与分析共用同一份 F_acted，跨批也核支持同位 [C630][C708][C505]|
|confirm [C708]|各批实际归约后，由原域独立核者各确认至多一次。核者仅收票据关联、检查点及本批聚合字节。两份单颗均无三颗补位，须先各自计算成功并确认，方能请求正式行政投影 [C700][C708]|确认绑定同号、代码、角色、行政与 Case 摘要、模式、颗次及聚合摘要。正式批确认后，once 只交原域已准接收者该批汇总。单颗确认不能替代正式验收 [C708][C713]|

行政核验须先有真实结束与最新 EXIT、CHECK 身份，三次免标签退出成功、无未结 HOLD。每颗最终退出和检查均为零，首行 gate passed，末行 F ACCEPTED, C accepted，交接 acceptance 为零、judged 为 none、open 为空 [C74][C331][C630][C708]。
open 仅指交接缺项，历史开标签次数另列，未知可留空，不能据此填零。合并原尝试 joint/a01 真退零、验收二按已收行政保留态处理，HELD 具体栏目仍未知，不查内容，不把保留当未结 HOLD 或验收全过 [C660][C700][C708]。
按原记录布局只选统计中的 baseline、C、CG、S、Sdonor、N6 对应 F0 总量及两选择行，命中件用这五臂和 replaceable，产品用 W1、W4、W2。核门、原计数、原生计数与同批产品容差，W2 是 S 减 N6。首颗产品头给本批容差，任一颗不一致即停 [C17][C18][C505][C708]。
小例走同一进程，正路一次清单、五十个成员和十五份末版记录共六十六个不同取件，五份支持缓冲分别原样复用。只生成一个分析矩阵，十五处观察均同一对象。原程序核抽序的独立复比只作核对 [C709][C713][C505][C216]。
第二批只改一个 W2 并同步生成替身摘要，身份核过仍停在计算。另只去掉第二批独立确认，停在确认。两例各五十七次替身取件，均未请求正式身份或正式成员，无错误正文外返 [C709][C713]。

## 3　实用前缺口与停止条件 [C700][C660]
原已签许可可供保管端认证输入路径、清单摘要、原根与版本。各批原序、index、窗数、设计证明、程序与放行身份、同号前态、真实退出和受托交接可由已验原口按授权投影。须另有可信的最终 receipts 与目录对应、各末版完整性及唯一性证明，不能从普通状态摘要推得，不能用拟读取件现算替代 [C19][C18][C331][C401][C660][C700]。
外部尚需核准的单号和独占计次、三批独立绑定、实际属主与原根、受托确认和汇总接收端。若现有行政材料不能给出，先停在 acquire 或对应 admin，报所缺来源，不查原表、HELD、标签、其他卷或受限记录 [C700][C708]。
第 63–97 行 ReadOnly.take 只为将来原域的受托实现。原保管端需在每个精确路径前核权、计次并给属主，逐目录无链接只读，限普通单链接文件，前后核身份及整件摘要。此端和真实身份、时效、确认均未在现场验证。本机只用替身内存取件，未生成可用票据 [C708][C709][C700]。
原域仅留各批审核所需汇总，正式返回含模式、颗次、单位、两种低速与 I、R、两段附录、两支持借菜单差及其单臂均值、原五项补位及每颗计数与折合计。独立原表比对均留 not_evidenced，独立逐折计数核验名单为空。不输出逐窗列、原记录、键、路径、任意报错正文或原始流 [C505][C216][C706][C708]。
沿前件按 5858 窗估算，原抽号占 234320000 字节，速度、折与支持共 99586 字节，按批保有当批缓冲，另计清单、路径集合、最大单成员及库。沿原估算在整件开销之外留二 GiB 主存，单进程无需显卡，不新增逐窗落盘，实峰和时长未知 [C660][C708]。
任一错批、缺独立凭据、核权失败、缓冲身份或计算不符、确认不全即终止本次，不再请求后批，不重试。失败只给 STOP、角色、阶段。实用真退另由外层收同号子进程退出码、标准输出和错误流完整性及唯一汇总验收回执，缺一不报成功。外层须把 STOP 记为失败，不能以函数返回推定真退 [C700][C708]。

## 4　前提文件与破坏性命令扫描 [C715][C716][C717][C718]
前提底单为 records/premises_join.tsv，分列前提、背景和工具及支持章节。原始命令和扫描分别附 records/calls_join.tsv 与 records/scan_join.txt，不改原输出 [C715][C716][C717][C718]。
仅本 Codex 会话本派发起第 29562 行至快照第 29790 行，含三十二条工具输入及本地包装函数。词法命中两处均在第 29703 行候选源码，一处为长度比较，一处为释放内存引用。扫描中另一个标记是生成扫描程序时的标记文字。没有文件删除或现场命令，无服务器采样和 SSH 编号 [C708][C715][C716][C718]。
扫描不解释任意脚本或追踪绑定程序内部每项依赖。扫描底单原样保留，快照后实际范围按下段手工补记 [C710][C715][C716][C717]。

快照后补记。工具为本会话原包装函数、records/layout_note.py 以及原文证助手。原 HANDOFF_JOIN_PC.md 仅存初稿，摘要在静核输出末尾。新到目录问题只摘录三份点名源码和候选、手例片段，读取初稿核摘要，不执行所摘代码。另从生成手例的同一会话文本定位第 99、108 行 [C719][C720][C709]。
前提为 common41.py、seed41.py、store41.py、join27.py、records/check_join.py 及 records/layout_note.txt，支撑开头目录差异和第二、三节现场限制。新点名两份软件只记录本机原文摘要，未另核现场版本 [C19][C721][C722][C708][C709][C720]。
工具另含本版 HANDOFF_JOIN_PC_r2.md、相邻回执及 records/doc_join_HANDOFF_JOIN_PC_r2.txt，按文证实际生成。快照后无站点命令、删除、覆盖已交件或研究读取。实际缺口如开头和第三节，本机未列查实物目录 [C710][C719][C720][C700]。

```claims
C700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CONNECT_MTR_SPEED_ONCE_PC_20261227.md | dea9a3319bc809e2917ab40de0411301b61ed22a3f1cdc640517c535de49e3d2
C720 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\layout_note.txt | 50ddd3f390e9d6dfcf8e54068e1ddce1a8465fd8d250c170aa525030a08a4f32
C713 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\check_join.txt | dbf73e828e36ef826123724b5ceb0d9f4cd0831ef092d57bd2cab9188f65c441
C716 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\scan_join.txt | 731428d4909b5510d0c1614ea301f6fb06d5fe773fd6636b54fce72433f8de97
C708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\join27.py | ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13
C719 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\layout_note.py | 53909489be2c6b00e4e372d9870a546c8fd89d89b28e0067564cef719f1b646b
C709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\check_join.py | 51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C721 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76
C722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\store41.py | a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CONNECT_MTR_SPEED_ONCE_PC_20261227.txt | 9becf7b14cabcdae3668eaea9c77bf6458a31f0264951f8f0106abc3029e5d78
C702 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\step0_join.py | d8142f12017be573c5e26c55dfe352928a32227db323762930ce4664ae538ed7
C703 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\step0_join.txt | 17a5b668e640608ccb83a694644cd4e87548de9bbbc333b63ed45adcea810d73
C660 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\HANDOFF_SPEED_PC.md | 9e71edefb059f3b14dc43c20dff0269d4ce8702d527f74e5d660e857b8c63830
C661 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\CLAIMS_HANDOFF_SPEED_PC.txt | 5d02f7b30202da974cf48876f7e46faeca14b52377f583d85acdeaf7bfed4126
C704 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\build_join.py | d25f76c5f5737255ccaefc95095ccc06f826338d165687630cef3f4bf988351f
C705 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\build_join.txt | f4e7dbfdd3b786e4991fe9f61fc42a2d343cee4c838964e822569026e17deeb6
C630 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\speed27.py | 40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C640 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
C711 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\PLAN_JOIN_PC.md | 31936c26003913b10f21997c4e9610c2703f665bcc4d794db53eead7aa831b4f
C712 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\CLAIMS_PLAN_JOIN_PC.txt | b53e0b721faaec1f138fbc3fce35efcc39f49190cf91851fe656f451c2298a42
C706 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\reduce_join.py | 1deacf02b8945df96654d2b7e52a79e94a626953beb49937bdaa8d1780b8a29f
C707 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\reduction.diff | 6d88dcadc0fcbf53b0cf13b1b2a8103b9e049b7ce863112a3d28da2874769414
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C710 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\doc_join.py | 47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c
C714 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\doc_join_PLAN_JOIN_PC.txt | 2cfa92f8731f1eb34e7e71d83a9b0da3043645ca5dce008b54bb79de44c84c78
C331 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C401 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\ledger41.py | 94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24
C715 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\scan_join.py | 1e3648587611c5c49dae2e4e7254e5468ac872393736849d460f434df902683c
C717 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\premises_join.tsv | 9ea882ec1bb2f7fdb5e1c3839d1feeef3e58be285b64233f7b17cb683c392088
C718 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\records\calls_join.tsv | c71b497a27615686d56be14e181e533365edc0f0753f1df118823ac63d5a70fb
```
