# DenseTNT P12 29O　两次余量检查与原岗退出对账 [C01][C03]
Tier 1 - 本机可交核发端复核，首错与业务停点保留，不能据此发出现场请求 [C01][C03][C07]。
Action: none

**当次只记一笔新增开支。写控制前和工作者进场时都须留足实余。原父进程实退后，原岗还须把本号独享回执与六件行政记录在域内对齐** [C01][C03][C12][C14][C32][C43]。

## 1　第零步与范围 [C01][C02][C03][C04]
前单和本单均只接第二项。派单、原交接和各自相邻回执已核位置、填后摘要、末行通过及共 27 件普通依据。沿第七版两技能及纪律第四版。原失败与新裁定相符，未发现本岗前件反证 [C05][C06][C07][C08][C09][C22][C26][C27][C28][C29][C30][C31][C73][C74]。
原软件安装序号 1 已实退交还。业务没有签发。本件补上控制交接的两处工程边界，未改原件，未登录现场、接触业务材料或重跑已核测试 [C20][C26][C27][C64][C65][C66][C67][C85]。

## 2　余量如何记到本格 [C01][C03][C10]
在本格安装已经反映于采样的前提下，以同卷核实的分配单位和未反映的新增开支报价。取 b 为 4096 与 frsize 中较大者，R 为按 b 向上取整，E 和 N 为本格另需的同卷字节和节点。含临时件、管理、收尾和目录额外元数据，已在别项扣除的不得再列 [C12][C14][C21][C23][C24][C25]。
- 净报价为 R(1048576) 加八份 R(1048575) 加目录一块及 E，节点 10 加 N。八个名字已含两种失败标记和工作者写出的件。用 dt.increment 的返回值填本格 Offer 的 scratch 和 inodes。若已有审定的更大承诺则沿用其实额。首档上限 67108864 字节和 64 节点适用于本格新增写入，超额保留差额、按需重核 [C03][C11][C12][C23][C32][C36][C49][C78]。
- 在原调度锁内，现有在位项用 commitments 的上限、已反映内存、尚欠盘量及节点。booked 仅标记已在其中的同案在位格。本次候选只经 ready 报一次。先按原选择投影扣在位未反映部分，再扣同批其他格的承诺。本格只用该次分配的 resources，保留 quota 和 free_bytes 两个独立数及有效 free_inodes。不得把本格又放入在位项。只提交所选组合一次，不同时提交备选单格 [C21][C48][C49][C97][C98]。
- 设 S、I 为本格实际承诺，F、L 为投影后的可用字节、节点，C 为本次批准控制原字节长度。要求额度至少为 S。写前余量为 F 减 S 减 R(C)，L 减 I 减 1。工作者复查下界在字节一项再减 b、R(1048575) 和 E，节点一项再减 2 加 N。两处均须非负，毛量比较不增加承诺。站上原写前检查及父子两次硬查保持不变 [C11][C12][C14][C32][C55]。
- 原手例 10493952 字节和 13 节点在第二次复查差 4096 字节，原脚本仍记退出 1。新例沿冻结公式，示例块 4096、控制一块、额外费用为零，净额 9441280 字节和 10 节点，恰足需要 10498048 字节和 13 节点。控制占满 1 MiB 时为 11542528 字节和 13 节点。另加 8192 字节和 2 节点时，一块控制的净额为 9449472 字节和 12 节点，毛量门槛为 10514432 字节和 17 节点 [C13][C14][C15][C16][C17][C34][C36][C75][C76][C77][C78][C79][C80]。
- 新计划先定后跑，少一字节、一个节点、跨一块、额度不足、有空间却未承诺均拒绝。若净承诺取满首档，同一示例下需可用 68165632 字节及 67 节点，直接拿首档当可用量会失败。金额与节点分别超限均保留。以上为工程手例，现场量尚无本次采样 [C32][C33][C34][C35][C36][C81][C82][C83]。

## 3　供核发端使用的原调用与限额 [C03][C10][C21]
1. 从 junction_o 载入经核的 fit_junction 作 k，取 dt=k.dt、d=dt.desk。只用这一组模块对象。下列为顺序调用约定，所有实参由原授权端供给。price=dt.increment(frsize=frsize, other_bytes=E, other_inodes=N)。按上节将 price 两项以 `**price` 传入 d.p.Offer。同代另外给 cell、generation、placement、ref、cpu、threads、admitted_ns、last_check_ns、expires_ns、roles=d.p.ROLES[d.DT]、coverage=d.p.PROOFS[d.DT]、work_bound_bytes=32212254720 及独立证实的 owner_costs_checked、deployment_bound、observer_bound。选择入口为 choice=d.choose(frame,control,now_ns,ready)。缺少可行行或未选本格即不发 [C12][C21][C32][C48][C49][C59]。
2. 原分配方提交前可用 k.compare(frsize=frsize, extra_bytes=E, extra_nodes=N, ceiling_bytes=67108864, ceiling_nodes=64, resources=choice[2]['DenseTNT']['resources'], control_bytes=1048576) 预估最满控制时的余量。已知控制长度时按实长复核，满额示例不替代实际判定。仅当 cost 在 reserved 内、reserved 在当次批准额内且各项余量非负方可按实承接。选择、提交、独立回执分别办理，原调度方互核当次占用，单格先齐即可接 [C03][C21][C32][C36][C48][C49]。
3. 原独立回执 echo 逐项对本格分配。域内候选为 dt.canonical(choice=choice, echo=echo, now_ns=now_ns, python_pin=python_pin, grant=grant)。实签后用 k.check_and_render(ceiling_bytes=67108864, ceiling_nodes=64, prior=prior, choice=choice, echo=echo, now_ns=handoff_ns, python_pin=python_pin, grant=grant, approved=approved, control_pin=control_pin, frsize=frsize, other_bytes=E, other_inodes=N)。prior 只用原审计的 issued、registration、wait、retained、receipt 五组原字节。该调用按实际批准长度核余量，再逐字对控制，沿 C57、C54 和原五参 render 构造同一请求。原独立授权与当班签收均不能用构造结果代替 [C12][C18][C19][C26][C32][C54][C55][C57][C60][C84][C100]。
4. 保留原单父监督、单 CPU 单线程、禁卡，任务位含原父、工作者及采样，至少三位，额外助手照实计。树内预算 32 GiB，工作集上界 30 GiB，含其余输入上界 2224194978 字节，内部余量 2 GiB。系统另留 8 GiB，其他增长只算未反映部分。每格墙钟 86400 秒，准入上界不含终点，独立签发须覆盖最晚启动核验加完整墙钟。前台超时严格大于 86400 秒且须够启动与收尾 [C10][C11][C12][C21][C26][C49][C50][C61]。
5. 实发另需当班业务授权。原岗在 custody_o.locked 保持保护和互斥，用 before(root,user,number=2,purpose='control-supervise',attempt=attempt,authorized_key=authorized_key,release_pin=release_pin,request=request,expected_pin=expected_pin,timeout=timeout) 的原参数仅交一次原包装器。预期请求摘要指 LF 原字节。原软件号与软件时窗不可复用，独享序号 2 仅为本计划候选，未占用。保留唯一原 exec 和实际退出，不另启监督 [C11][C18][C20][C26][C53][C54][C61][C86]。

## 4　原岗实退核对和剩余条件 [C03][C20][C21]
原父已等待工作者并留存 wait，原标准输出只含行政报告。原安装清单不含这次新增的收尾模块。不能在原 exec 后另接尾命令，也不能用标准输出代替六件。为此选用可由原受托端在内存加载的独立标准库模块，未改原安装树或原调用 [C11][C18][C21][C37][C42][C43][C52][C54][C99]。
- 原包装器真实退出后，保管岗以 a=custody_o.after(root,user,number=2,outer=wrapper_exit) 接回原审计。核两笔完整命令、双流、元记录、索引及真实退出。a 是原五元关联的字典与第二笔核收记录构成的二元组。占用与观察证据须独立认证。request_log_pin 取已核 LF 请求按 journal_o.win 换为日志 CRLF 后的原字节摘要。日志使用的表示与实发请求分开 [C20][C53][C61][C87]。
- 在原受托域内核准加载 C43 后，唯一调用为 held_exit.after_wait(t5_fd=t5_fd, t5_identity=t5_identity, expected=expected, after=a, wrapper_exit=wrapper_exit, request_log_pin=request_log_pin, lease=control_pin, generation=generation, row=echo['row'], parent_pid=parent_pid, child_pid=child_pid)。只传同次已认证的参数。expected 顺序是 DenseTNT、control-supervise、独立新尝试、P12_DT_29O_AUDIT01、整数 2。t5_fd 是原端已持目录句柄，t5_identity 来自受验安装回执 t5 的二元组。父子身份来自原独立观察。须符合原主机、账户、原解释器的隔离、禁写字节码、禁站点加载、禁卡和禁核心转储条件 [C21][C37][C39][C40][C43][C55][C56][C90][C101]。
- 同卷逐层核目录及独占身份，只读固定 start、claim、opened、returned、wait、administrative。前后只判 failed 和 incomplete 存在性。持柄核原文件与名称的身份和状态，核实际租约、代次、父子关系、12 个角色、行政计数、供给计数与原返回。核原报告加换行与已签收标准输出吻合，六字段、十九段、零漏测及退出逐一对账。沿原 wait 的 KiB 乘 1024 与 total 树峰取大，按原耗时和原额度分别留超额标志。原父还会独立守墙钟，已拒的任务不能借此转成成功 [C11][C12][C40][C43][C48][C49][C50][C51][C53][C56][C99][C102]。
- 原岗只在完整核符且两项均未超限时接回五元关联。两个标志只在域内，超额无核销键。异常、缺证或失败保留原锁，不补发。只向统筹交原准关联和行政状态，释放由原分配端另核。没有第二次等待、查询或新增共享口 [C03][C20][C21][C43][C48][C92][C96]。
- 新包装计划与原接点清单先定。八份已核普通源码中取 58 个定义，输出 17246 字节，独占写后读回。虚构文件系统只走内部对账，未调用现场入口。验正常六件、改一字节的软件、序号、尝试、请求表示、安装身份、硬链接、起始及迟到失败标志、缺件、状态漂移、输出差异与合并超额。原测试不重跑。新增包装的计算、句柄和错误分支已有本机证据，独立观察、原域传接和真实时峰均未实测 [C37][C38][C39][C40][C41][C42][C43][C44][C45][C46][C47][C58][C88][C89][C91][C92][C93]。

**须补的实际条件** [C03][C20][C21]。
1. 临发由统筹交同范围同卷同代测量、有效额度依据、未体现承诺、实际任务和核位、批准额度、所选单行与独立回执。没有外部额度凭据时不代填无限。落点、承诺或时窗变化即不得沿旧投影受理 [C10][C21][C32][C48][C49]。
2. 由原签发端交当班业务号与权源、受理与覆盖区间、核定解释器、独立控制及命令绑定。由本岗核独享业务访问页、保护与未用、原软件回执、原观察与计数、未撤回和无冲突。软件安装的核发只覆盖原用途 [C12][C19][C20][C21][C26][C55][C57][C61]。
3. 发前须落实同一原保管域如何受控加载 C43 并接合原端目录句柄及本机已核 a。当前两地独立，无权把 PC 句柄直接交给站端，也未证有现成实装可在原域给齐两侧实参。本件只交可嵌入的核对函数，未新增跨端传输、实装或权限。原等待、时峰、退出、六件、双流和实际父子关联在实退时核，不提前索取 [C03][C11][C20][C21][C43][C52][C53][C61]。

## 5　前提、命令与未覆盖项 [C07][C62][C63]
本会话 Codex 原命令记录承接第 145 项。保留第 146 至 182 项的命令与退出，写件正文由同名件承接。第 146 至 161 项含上次底单及交接收口，第 162 至 177 项含两处新增本机工作，第 178 至 182 项为续接的点名读回。前提、背景及工具逐行列在 C68、C69，编号对应本文各节。C70 只扫描本次七个源码及本段命令，原样输出在 C72。未重跑前次扫描 [C62][C63][C64][C65][C66][C67][C68][C69][C70][C71][C72][C94][C95]。
第 179 至 182 项的尖括号为分隔字符串，非重定向。第 178 项只列两个新目录及其记录层。脚本写入为排他生成新软件，文件打开为新接点和虚构句柄，动态加载仅核定内存代码。执行工具按绑定加载普通依赖。续接时两次临时会话文本显示报错均在内存，一次旧缓存未带回，一次将记录对象当成数组，仅用本会话原命令记录补齐。均未触发现场或更改原件。未作操作系统跟踪。尾段另含这份底单、扫描和输出、本文及分段、原文证工具和相邻回执回读。没有新增站端请求或依靠未见文件推断缺失的结论 [C07][C37][C40][C43][C44][C64][C65][C66][C67][C70][C71][C72]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_LANDING_PORT_29O.md | e05909e8759366dbe0ce07905695242b4da26950921ca11a80ec93a71226db6f
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_LANDING_PORT_29O.txt | 47c183e670a46a58fadd64a25cf0156cd554f4673e1ffa50b6c4a026749384ad
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C06 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\dense_ready.py | 05b0d25469c296946cae5fe9c308bcff2a0499226ef15a056025a76b7ad2e60d
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\records\room_pc.post | 9b143d9d740df06f47adea876ea171c0d9ad35115f27d7f64e2488a6ea577ee0
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\startup_room.py | 9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\verify_room.py | f455d82347c533b778e357b6237fd248bb2165b1dcbc184e0210ff138818e55d
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\room.plan | a994394f5ce8ffaa519bc11eae83e7d4b8353e3079f0882f51ebc68d6cd7351e
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\edge_check29o.txt | e4ef61e36b1e0fc4efb5945570c48f9560f7243decdaaac6a939dd3bdbaae429
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\render_n.py | 0cf906934ac7600696f2c0e66e3ae026d6e80deb363e34ddd862000024821790
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\REQUEST_DENSE_ENTRY_29N.json | 4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C21 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PRIVATE_CONTROL_READY_29O.md | 2671b80d67d47afe6bd5e5c4cb4b59d8f718ad99d54d5a11cdb08cdd67cdb283
C23 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\LOAD_AND_CHARGE.txt | 35f1bf07dd6d1cbfd602e56b137d3e55d1314d3070322946ef0ac0296e813986
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dual_install_control_o.py | 46593c9579bf1389f211c2677177d4e520cd24bc2d935530bda6ab538c047241
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dual_install_control_o.txt | 706702174550b3991a779dc90e8f6c3952a1e18031a1ad257a2a889ee1e3a74d
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\CONTROL_READY_DT_29O.md | 05dccc0cb5237c920d19cb45b875ee04ead8d36a1bd838d73e5f0a0827792f80
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\CLAIMS_CONTROL_READY_DT_29O.txt | 13eef6a8da47ae1a5765f852a87ba8a1a0d24dae5c107850cfd76fa0fa783ae8
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\boundary_inputs.json | 9966821e8ccdd4dd2c80f5f3fa43bd5b0fbff1d31c6aa2f20832647181be2bdd
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\boundary_zero.py | 8598e392a1c83b1e708da88e23973f0b88e7dbe6668ab181aa0aaa914b4f7413
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\boundary_zero.pre | ccd89e3cd48b58a62226cf14822a7e84e5f35cae2393cfe74d2fb640420555e7
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\boundary_zero.post | 305a53ef3f866f4ca0bf349d6deb052b03da39e4550a4ae8f8811a8701031443
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\fit_junction.py | 184a66d38dc1a09debd706f4c3963c54a681be95fade2e70a4b4722d91c0b548
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\verify_junction.py | 6d4b02feedf78063bd7e65a1669dce9ec04f15e9b6f970adbb9bddf16c22a374
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\junction.plan | cdc786db305c7a39dce7c58cc8a119291f99276a88654acd0a0bc67b3cf9d206
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.pre | 656cc2dd04de68200015262a18fbd37495077cbbe922965716bdfa48b835aeb7
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.post | 640931d21fa6542da57c642c046a5e710413d6a9ef62fa29cd899a2536858193
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\pack_exit.py | 05c769a635b383e4ee6bba5fdfe6ca6c4d1a6295c8713cae0768b78648186296
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\pack_exit.plan | c650dca4f62d79fc79da5e3e24b24cb4c5408038882ba4768e195fbec65c9560
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\roles_landing.json | e7e8ac42648e9e2055d05e6f10f35b2ce4c195a17785acfe872bc4651113cb1c
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\join_body.py.in | f1e95e9a1c658d1a5fe245a6cfb2ee8bfbb00c36745a8c69b70c31494c2419d8
C41 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\package_exit.pre | 485612e72e8148420a8662389caec09f0a859374cd645926849227a774dce1bd
C42 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\package_exit.post | 0e00e563d06f86eedd7b604d3f98993af019381e30ec8b3efec53f6bc24324a3
C43 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\held_exit.py | d1a4dac071d1f58b8e204eef25faff0e671a536bcc9c7a4c9b4624a50b7a630d
C44 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\verify_landing.py | f5f519b035222498ac1426a9b8d8eda03b6bffdc6a82bb4e23884c27a541033c
C45 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\landing.plan | eb53ff868c4bfa969ac186866907fb77ee3c011e2ceea84098311f253cc19312
C46 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\virtual_exit.pre | 9950fc62b4df86bf53737ab58f3e11fc323c9ab435ebbea2fc635ed5faeccbff
C47 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\virtual_exit.post | 56e643cea0bd4ef885be56dd7d467bbd14f71b725bfce75133c46369608ece56
C48 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926
C49 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\preflight_o.py | 83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8
C50 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py | 4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66
C51 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py | ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\SOFTWARE.tsv | 739bc5174f019ff98cec82db701df716cb0fc18f7b8794310046a7271d745231
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\journal_o.py | fec5087ba37ac9f7708d9480d4bfbb34eb30748d8aff65c06eec4a6eb72748dc
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\build_clean.py | 35a34cd9e59418dc29ec47af1164df66fd25114ef6848b485cfef9798aa99c79
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\control_clean.py.in | ea0cb3483091aa88843ee9072bb1e82fa4ffe74f2b2cee6ab42554c7845482ab
C56 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\tree_o.py | 66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\handoff_control_o.py | ee901361e691100edd0d123e46b36c27ed4b637f42783d56f38faeb440d76319
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\fixture_o.py | b5f7e1b5bd8dc2ca33397923a97650cf0c58f0822a630f7cc6ba641e3a523118
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\ready_sources.json | fc56fb5a52dde27d698470bacdfa3702ef2359b84029ca2543c5d22bd8c190af
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\records\delta_pc.post | 297a0fcafc09b7949f0d0022d0b9c9909516737272f447024718ea354ea61af9
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\custody_o.py | 9ab63a5cd959a02bfe53b51bde48b7f648ac83f4e69ee9f598c37ac3da375514
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\scope_audit.py | 3ff73c7d40867811bdf723261a01a10623a22441441b59d5fe7a5fce386c9e7c
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\records\scope_pc.post | 55a9a4c19913bb2e01cdf787351a17e33a79e1caf3eab1259ae4baab05ca8aa4
C64 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\session_1.json | 9d5852281d5950eb7a4730f701a6352e9573e48dfaff596f4ae2b593c4ebb958
C65 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\session_2.json | 1d49ed1667ffb1b01bfaafec43f05410e0d5b2a4c1d9412bbccab30649f4b480
C66 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\session_3.json | 0703888b6325f519d1b63d37200724bd336979f7a3dfa90bc466ed89a5cdf41f
C67 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\session_4.json | d2143d971bee9f67c4f5795cec8d25fdc0c957aa4c8842ff234d39f3fc4df3b4
C68 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\roles_1.json | 137b0d3ef8fe08ccd0589fb76d515ee5995e51f21b7c194be4b253c3e1538305
C69 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\roles_2.json | b678035fd57f691372ae42e3b42a0e1efa0e93d40a0c07e9ad435925ce2b8a69
C70 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\scan_landing.py | 4df5de64b273b19203cebdd8481a61620dad04bfff43ecff32ede673dddc8316
C71 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\scan_landing.pre | de5dd4fc98c4ec4dda4053d05ced565e643b3102fc4bae12586e1f9dbc7c5967
C72 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\scan_landing.post | 1b299e55dd5789ccf54e1a9b12349dec4373e76e17b325d62dd585bacaf463f1
C73 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\boundary_zero.post | 37 | contains "ordinary references observed 27 expected 27"
C74 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\boundary_zero.post | 41 | contains "STEP ZERO BOTH ITEM TWO ORDERS PASS"
C75 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\records\room_pc.post | 13 | contains "exit observed=1 expected=0"
C76 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.post | 2 | contains "old numbers stay negative observed (0, (1048576, 2), (-4096, 0), False)"
C77 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.post | 4 | contains "exact two checks observed (0, (1052672, 2), (0, 0), True)"
C78 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.post | 5 | contains "single debit observed ((9441280, 10), (9441280, 10), (0, 0))"
C79 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.post | 17 | contains "full control enough observed"
C80 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.post | 19 | contains "same-volume two checks observed"
C81 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.post | 24 | contains "full reserved allowance observed"
C82 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.post | 26 | contains "ceiling alone observed"
C83 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\records\second_margin.post | 32 | contains "exit observed=0 expected=0"
C84 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\junction_o\fit_junction.py | 38 | contains "def check_and_render(*,ceiling_bytes,ceiling_nodes,**inputs)"
C85 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\CONTROL_READY_DT_29O.md | 9 | contains "软件独享序号 1 实际退出与包装器均为零"
C86 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\custody_o.py | 100 | contains "def before(root,user,*,number,purpose,attempt,authorized_key,release_pin,request,expected_pin,timeout)"
C87 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\custody_o.py | 129 | contains "return rec['key'],bound[-1]"
C88 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\package_exit.post | 20 | contains "definitions observed 58 expected 58"
C89 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\package_exit.post | 24 | contains "IMAGE 17246"
C90 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\held_exit.py | 320 | contains "def after_wait(**authenticated):"
C91 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\virtual_exit.post | 6 | contains "accepted observed"
C92 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\virtual_exit.post | 45 | contains "preserve both overruns without closure observed"
C93 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\virtual_exit.post | 47 | contains "VIRTUAL HELD JOIN PASS"
C94 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\scan_landing.post | 9 | contains "file and context rows observed 85 expected 85"
C95 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\records\scan_landing.post | 56 | contains "scanned source count observed 7 expected 7"
C96 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 149 | contains "One tuple per original instance"
C97 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\preflight_o.py | 182 | contains "scratch=o.scratch,quota=q-spend,free_bytes=disk-spend,inodes=o.inodes"
C98 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 64 | contains "disk-accounting"
C99 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | 324 | contains "put('wait',dict(lease=self.digest,exit=code,elapsed_ns=elapsed_ns,"
C100 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\render_n.py | 21 | contains "def render(root,approval,expected_digest,approved_python_digest,at_ns)"
C101 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\held_exit.py | 330 | contains "tree.host()"
C102 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\held_exit.py | 315 | contains "need(j.sha(stdout)==fields['stdout.txt'],'report-origin')"
```
