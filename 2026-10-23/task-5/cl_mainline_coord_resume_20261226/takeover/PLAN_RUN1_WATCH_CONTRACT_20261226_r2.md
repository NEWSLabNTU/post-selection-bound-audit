# 241 MTR WOMD　分步受理与核收计划

Tier 3 - 开读以后不能靠另起进程挽回这一颗。先分清看守与执行，未见证据不推定通过 [C16][C20][C74]。
Action: none
台北 2026-12-26 15:03。原计划核对时发现载具原岗新稿，已停用原稿，连同新增的七份请求用新版重核，本稿取代该未发稿 [C46][C47][C67][C82][N01]。本机计划，用于审核原岗接线。它不授予现场权限。以本人原批示十三句为准。第 12682 号连接并未建立，第 12683 号只读状态连接亦超时。两次均无站端输出，安装与后续另看新号证据 [C16][C17][C27][C41][C48][C50][C56][C57][C58][C61][C62][C81][C92][N01]。

## 工程验收

原岗先做本机替身，实站阶段不为证明反例而运行反例。以下每项复用既有实证与同版本机核验，按原适用分工办理。统筹静核 18 份请求及 PC 载具，已比脚本入口、绑定和关键函数，增加三颗各自的进程与退出检查、整串即时查看。原岗做了对应替身测试，未由此推断任何服务可用 [C44][C75][C76][C77][C78][C79][C80][C82][C83][C84][C46][C47][C67][N01]。

|项|核收依据及正例|反例及停止位置|
|---|---|---|
|R1.P3 装件|原请求、原件计数、旧更正件及备用目录、原机回读相同，SSH 真退 0、错误空 [C12][C20][C61][C70][C72]|预占或实际字节不符不得重复安装 [C70][C72]|
|R1.P4 资源与基线|原八核，两个盘各余 20 GB 以上，内存可用至少 24 GB。无重读写、编译占满或同号占用。每颗 F、C、O、O_CERT 各 5,858 个有效命名分片，字节和逐本大于零，首次只建立基线，开 06 和后续两颗前各自复比 [C03][C04][C52][C59][C74]|单改一臂分片数应拒基线。数目相同而总大小变化应拒复比。无覆盖实据不推断内容一致 [C03][C04][C74]|
|R1.P5 入口|同一摘要与原口，check 在 real 模式 accepted 并真退 0 才提交 prelabel，三子与父进程实号及八核逐一相符 [C05][C06][C07][C09][C31][C67][C92]|父端旧日志、错误模式或缺一子均不能作为正常启动的证据。只见 tmux 提交不算 [C05][C06][C09]|
|R1.P6 免标签|父子真退，三份 PRELABEL 同放行件、逐份覆盖、支持、回执和门限全符，六字段最大差不超过 1e−9，特征最大差不超过 1e−12 [C10][C16][C34][C65]|等号本身不超，任一项超出先报主线总表（二），不得起 06。N6 的投影阈值保留原米单位，不乘千，不用 below_a_hundredth 布尔代判 [C10][C16][C65]|
|R1.P7 06|批示期内且时间有余，确认持续值守、共用日志先记开始及资源与分片复比后，仅先给 P 20261006。开标签期限为台北 12 月 29 日 14:21 前 [C01][C16][C33][C68][C74]|访问已占用、前一阶段无凭或到期，不发。不得以 all 首起 [C16][C31][C68]|
|R1.P8 后续|06 最后 EXIT 的 rc 为 0，最后 CHECK 首行通过可用性，末行正式及证书均验收，HANDED 为 acceptance 0、judged none、open 空。另核时段、在岗与分片和资源。P all 才可接 07、08、合并 [C16][C29][C31][C40][C69][C74]|靠 accept 或缺一处，先报本人，禁止由数值决定是否续读。若 07 不齐而父进程已起 08，报本人并继续看守，不擅停 [C16][C74]|
|R1.P9 看守|原岗连续核看守事件、双流与真正退出，凭原行政件认定主结果 F_product 已封。其他旧名和日志不替代 [C11][C14][C15][C29][C74]|主结果未封且场景已扫完而停，任何检查均保持原进程，只报步骤和类别，不给 end，不报标签导出值。accept 与 end 归本人 [C16][C30][C74]|

## 调度边界

主线保留读盘时段，先不安排同盘重活。06 起至 F_product 封存连续看守，07 续至 08 的 F_product 封存连续看守。其余按原步开始、结束及中间最多半小时。正式看守用原 540 秒循环，事件即返；失联遵原节。原程序自行读取进程表作匹配，人员不另取别的作业内容。按原手册在共用日志只追加，不回写旧行。对停点按本人十三句优先，再按看守手册。有关接标签前置条件的纸面记录不代替实际值守 [C16][C20][C29][C30][C49][C74][N01]。

独核中曾将资源脚本按其他请求的目录拼接，系统报该处文件不存在。该次仅为本机阅读，不是运行。原件一直在 pc_prep_1226_b，按原绑定核 [C46][C47][C59][N01]。

SUPERSEDED-OK ssh_log.py 原 [C12] 用于本号。另项 [C13] 用于 CL447，未采纳。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\CONDITION_CHECK_MTR_WOMD_FIRST_READ_20261226.md | df0e08b99d719ec590dba8884f7035437ea868abd6ddb777b77a9e19c3bb56b0
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\shards.sh | fbbf78e4df21334efeb6adfe65211a2f5aa4e584b2258ba46b16b7edc9f9c74c
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\compare_shards.py | 8ae97d0377c3302071df9125674d1591d954711ce07b378c046d5114280cb3a6
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\check.sh | d4156eb7ced0e730e43e4a3be00efc32658b6150d75872986e6ea17f97c0784c
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\receipt_check.sh | 7c14c0d554f76f470a0d8dce0be74f452313442199a21eee72034341f67463b4
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\prelabel.sh | 073c7add0d7f42ab794fdb96438d614458c53e2eb39034a5674e92f3bfc2496b
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\started.sh | ff8f20cdf105aac36e83923c373735842c9d4fa7b4260f1f6c07d26ffa344930
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\receipt_prelabel.sh | 55c43e0bb787d72488dc295b20a6d9282048d4af77497db2981916853cfe7c47
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look0.sh | aaaae4aab781844ac75ac191d31ca22f9fa2df0c9c19e6df3b4b6895c7028049
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look540.sh | cca534bc02ba327e586475541b387c9d857443c1be0666fc1ed5b073ace676bd
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look_all540.sh | 5abd4fbeabe68a3e02abdd0f4f2ebd5725af7bf62b1bf32e9a4f1da544ff948c
C16 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C17 | sha | T5\cl_mainline_owner_mtr_womd_20261226\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt | c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a
C20 | sha | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\look41.py | 3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\answer41.py | c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\prelabel41.py | b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look_all0.sh | c24fc70fee5df3ed1fbaf8bab78809cbc94ddf906b7868b979d29b7a514adc59
C46 | sha | T5\cl_mainline_coord_resume_20261226\takeover\review_prel_and_carriers_26_r2.py | 178b14adb775d5e5afd38ca021ce5d7a618ace5df336a6f1fada33d6c20e3ac7
C47 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_carriers_02.txt | 7024caf23709fe3b2d4a69748fa6927a25cdc8cad2a8a43727cd290036682fbc
C48 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12683_10.4.42.241\meta.json | 81b352bee42ec551b85de6e095f44830f64874a658aa76af817cc42996f18964
C49 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C50 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12683_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C52 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C56 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12683_10.4.42.241\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\admin_connect_1.txt | 94cb0e3837ac3187dc21e8ba93f53dba1706c3f2fbade2d25ab0a916d5735d53
C58 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\inspect_connect_241_01.txt | 4775c1f8f2049eb598fc2181420a679f5ac15cd9f5d7192b83eea98239c263e2
C59 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_prep_1226_b\admin241.sh | b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99
C61 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_MTR_WOMD_241_CONNECT01_20261226.md | 4a0072cd4abfeb98e29ceed45f49b6167e2ec08c3fdb74776be6690451a89a1d
C62 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_MTR_WOMD_241_CONNECT01_20261226.txt | 29de8c8313e649e5c1a27c0b9ed1849fb2d4713bb6be952cca904df0059a09fe
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\measure41.py | 9d6cdfeff5df230b3380304bd2815e3de295148190ae4c50acb780f4103fce3f
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\carrier26_r2.py | f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\single06.sh | efba13291fa9da6932f22bb09f0eedcf745f92e67d3ede98dcddbf044f2d899d
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\after06.sh | 940a41ae501e946f9ee73a8c7383b84b7bb50049717ae952451b4d94e15e6f16
C70 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_241_INSTALL_20261226_r2.md | 0461f6c74a61c4f907029eec39bf87d0ce6024c5254d50ac8e48d744ed845b55
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\deploy.sh | c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\active06.sh | 476da6f311e6566e371d672ca3bc438ddde071814454becb6c4a4e5d7eb51b50
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\close06.sh | 7056b5b08df4c4af54b69c263926db282a6978917f5b09af6334384f359fd9e7
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\active07.sh | 4040209770bec8c5d2b6a8dcfa1baa5b2726d35b2984580761383b236c878163
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\close07.sh | 0548ac00f8a86a2050e955db4aed9873bd8cac6e5f2003fc8b0fd9c96408335c
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\active08.sh | 67fa0ac56aedce648e4bda58a99ca7653240ed946f750df97e2fd807ce9d8077
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\close08.sh | 37d625fb8a4b50df4bb96ba4c2f0e566a20295fcb400d768b45c1ba5015590d1
C81 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DESIGN_MTR_WOMD_EXECUTION_20261226.md | 3593c68dedc3adc9e217e3834de13b9cbf49d20848b80a381a5c68f702cc1034
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\plan_dry26.txt | aac6a942b7d7373d83996ae80f925fd78eca375022420734b06cf49547285dd8
C83 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\dry26.py | 61f4f8828ee694d0a8d0af1bf89d073cb83d546957d583449f13d94dea4ecc75
C84 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\dry26.txt | 24afdc910882d6934da44e226ea97c152e0a5fe5e8e52538eb0510f471649d5b
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json | c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9
N01 | nocode | 本机控制计划，实际动作与签核另行按证据记录
```
