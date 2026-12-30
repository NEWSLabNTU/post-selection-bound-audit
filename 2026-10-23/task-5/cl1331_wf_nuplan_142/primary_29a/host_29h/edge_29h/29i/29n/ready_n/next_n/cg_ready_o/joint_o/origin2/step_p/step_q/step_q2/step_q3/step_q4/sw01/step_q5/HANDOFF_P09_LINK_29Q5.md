# P09　29Q5 主机与独立监督程序的本机接入 [C7921][C7972][C7975]
Tier 1 - 错把安装者当成运行身份会破坏独立监督 [C7941][C7950]。
Action: none
台北 2026-12-29 23:33。**补充分析，非登记终点。** 已接两版普通程序，当前凭据只证明程序树安装者，尚不能按现行接口认证独立监督与撤读。后续独立软件安装另按其专单回执，本件只用首装原号作验收输入 [C7676][C7921][C7950][C7972][C7975][C7978][N01]。

## 0　第零步及原口 [C7920][C7921][C7971]
核本单与相邻回执、填时摘要和末行 PASS，核第七版两技能、v4 全文和原分工。原开发批准范围、两版交接与原分工无已见证据矛盾。只办主机一侧，不改原服务、身份守卫或软件 [C6978][C6979][C7012][C7013][C7014][C7234][C7235][C7933][C7934][C7935][C7936][C7938][C7939][C7940][C7941][C7942][C7970][C7971]。
只核已获准本机 #12863 的三件。台北 2026-12-29 23:03:48 至 23:03:53，主机 newslab-server-241，rc 零，错误流空，唯一 SOFTWARE_ONLY。UID 1000090，根 [2065,36447877]，software [2065,36447878]。本项未开请求副本或索引正文，未发现场命令 [C7676][C7677][C7678][C7693][C7694][C7976][C7978][C7981]。

## 1　实接位置与仍缺的凭据 [C7930][C7937][C7972][C7975]
本机接入件 link_q5.py 及说明 PORT_LINK_Q5.txt 提供 read_program 和 connect 两个入口，均未部署。前者由获准软件所有者拿原帧完整字节、清单和主机程序调用原 read_image。后者在每个已核的新解释器调用一次，受信装载方分别提供原批准位置与现场观测位置、实际软件、运行身份和两次独立见证。安装清单不能充当运行身份 [C7676][C7930][C7931][C7932][C7949][C7972][C7975][N01]。
独立树交清单和独有四件。十六个共用项取自程序树，另交的共用件必须逐字相同。两份 live_q2 独立核对，以 live_q2 与 cl812_live_q2 分开。holder 不接独立软件或通道，source 沿原同一批对象按既定顺序交源。parent 与 child 各自从受保护的真实提供方取身份和连接。父进程只在路径与唯一预期追加项完全相符时撤去该项。子进程仍需在恢复目标前完成加载和别名绑定，保留原 loader 及 child_fields，不能再起一套监督 [C7930][C7932][C7937][C7944][C7945][C7949][C7952][C7953][C7954][C7955][C7956][C7957][C7958][C7959][C7960][C7963][C7964][C7972][C7975]。

- 241 访问管理员和原服务控制方仍须提供真实角色表、进程来源和隔离证明。custody2 第 24 至 53 行所用实现要求操作、监督、control、vault、observer 五个不同正 UID，三个对端 PID 各异。父子各须符合监督 UID，并经各自预连、有限超时、不可继承的 Linux 本地分组套接字核内核凭据。身份预期由外部独立交付，不能取自待验端 [C7941][C7942][C7945][C7950][C7952][C7975]。
- 原保管人与访问管理员仍须证明可核读、同卷撤读、阻断再授和独立归档。原目录属主及 0700 约束下，普通属主权限不能同时证明不同监督和保管 UID 都有必要的路径权限。账号数量属于当前实现，仅凭单个安装 UID 无法判断现场有几个账号。替代隔离方案仍须有实证和单独审查 [C7941][C7946][C7947][C7948][C7951][C7963][C7975][N01]。
- 原软件所有者、CL812 和运行见证方须分开交当前两树受控实载、进程及受信启动器证明。原持有人和控制方另交真实占用、授权和三份绑定。实际撤读、退出、逐账核对、归档及终收只能随相应事件形成。这些现场凭据本件未验，未授实读或拟合 [C7234][C7930][C7937][C7955][C7958][C7959][C7975][N01]。

## 2　验收计划及覆盖 [C7970][C7973][C7974]
原装载与角色试验沿用原记录。执行前的 PLAN_Q5.tsv 对 Q51 至 Q60 各列依据、脚本与接入件摘要、正例、单字段反例和拒绝原文。核首装帧、共用字节、缺件、多件、位置、持有端隔离、路径、权限冲突、通道分配和类型同一性。实退零，十个正例及十个指定拒绝均与计划相同，检查程序、计划和接入件运行前后摘要一致 [C7961][C7962][C7972][C7973][C7974][C7978][C7979]。
使用原两份清单、原程序字节、原 routes_q3 的目录与清单校验及 custody2 的 Peer 和 check_roles。软件所有者读回、环境加载、实际绑定与通道构造使用内存替身。没有实际连接、进程派生、数据读取、受托撤读、运行或评分证据 [C7931][C7932][C7944][C7950][C7970][C7973][C7978][C7981][N01]。

## 3　前提文件与破坏性命令扫描 [C7976][C7977][C7980][C7981][C7982]
本岗 Codex 原会话从本项第零步至验收摘录，19 条系统命令和五批新增文件。底单 66 行。第 18 条为本机增量验收。既存行政件范围为 #12863 元记录第 1 至 10 行、标准输出第 1 行及空错误流。三件齐备，未为此查询站点。后续另一单的记录单列 [C7676][C7677][C7678][C7976][C7979][C7980][C7981][C7982]。
扫描唯一命名命中为 exercise_q5.py 第 147 行 api.connect。第 71 行载入的是本次本地模块。第 38 行与 link_q5.py 第 33 行编译已核普通程序字节，测试的通道构造为替身，未调用网络。扫描未递归展开导入、系统库和本机文证尾段，原调用与所有新增文件按前提底单和文末绑定补列。未见其他破坏性操作 [C7943][C7972][C7973][C7976][C7977][C7980][C7981][N01]。

SUPERSEDED-OK CLAIMS_P12_SIDE_AND_P09_LINK_29Q5.txt 本次主机接入单相邻回执 [C7920]。
SUPERSEDED-OK P12_SIDE_AND_P09_LINK_29Q5.md 第二项主机岗生效版本 [C7921]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本次沿用第四版纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本轮技能发布清单 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本次派发所用授权记录 [C7014]。
SUPERSEDED-OK HANDOFF_SW01.md 首装原交接作为前序 [C7693]。
SUPERSEDED-OK CLAIMS_HANDOFF_SW01.txt 首装已核相邻回执 [C7694]。
SUPERSEDED-OK stdout.txt 主机软件树原始帧 [C7676]。
SUPERSEDED-OK meta.json 原号 12863 时间和退出 [C7677]。
SUPERSEDED-OK stderr.txt 首装空错误流 [C7678]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 原批准开发范围第三稿 [C7234]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 原范围相邻回执 [C7235]。
SUPERSEDED-OK PORT_HOST_Q3.txt 原受托接口与阶段边界 [C7930]。
SUPERSEDED-OK MANIFEST_Q2.json 已安装程序清单 [C7931]。
SUPERSEDED-OK routes_q3.py 两树原核验及装载实现 [C7932]。
SUPERSEDED-OK HANDOFF_HOST_29Q3.md 主机软件原交接 [C7933]。
SUPERSEDED-OK CLAIMS_HANDOFF_HOST_29Q3.txt 主机软件相邻回执 [C7934]。
SUPERSEDED-OK HANDOFF_LIVE_CL812_29Q.md 独立岗原工程交接 [C7935]。
SUPERSEDED-OK CLAIMS_HANDOFF_LIVE_CL812_29Q.txt 独立岗此前有效回执 [C7936]。
SUPERSEDED-OK PORT_LIVE_Q2.md 独立入口原调用约定 [C7937]。
SUPERSEDED-OK owner_primary29h.json 原任命所据本人答复 [C7938]。
SUPERSEDED-OK owner_CG_real_29o.json 开发范围原答 [C7939]。
SUPERSEDED-OK owner_primary_29n.json 原主线范围和工程依据 [C7940]。
SUPERSEDED-OK PRIMARY_HANDOFF_BOUNDARIES_29O.md 角色分离的原定边界 [C7941]。
SUPERSEDED-OK CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt 角色边界回执 [C7942]。
SUPERSEDED-OK gate_all.py 第六版交接门 [C7943]。
SUPERSEDED-OK MODULES_Q2.sha256 独立目录所用清单 [C7944]。
SUPERSEDED-OK live_q2.py 独立版由别名载入，程序版在另一个目录且分别锁定 [C7945][C7954]。
SUPERSEDED-OK linux_q.py 原独立侧本机系统接点 [C7946]。
SUPERSEDED-OK local29p.py 原同卷撤读接口 [C7947]。
SUPERSEDED-OK bounded_q.py 原独立侧时限约束 [C7948]。
SUPERSEDED-OK host_q2.py 程序树原装加载器 [C7949]。
SUPERSEDED-OK custody2.py 原凭据与身份核对器 [C7950]。
SUPERSEDED-OK joint_o.py 原两目录身份检查 [C7951]。
SUPERSEDED-OK cg_supervisor_o.py 原监督流程入口 [C7952]。
SUPERSEDED-OK launch_ready.py 原启动接口 [C7953]。
SUPERSEDED-OK junction_o.py 原先后顺序接口 [C7955]。
SUPERSEDED-OK order2.py 原监督对象同一性检查 [C7956]。
SUPERSEDED-OK origin_ready.py 原来源凭据对照 [C7957]。
SUPERSEDED-OK transfer_o.py 原来源交接入口 [C7958]。
SUPERSEDED-OK source_batch.py 原同批对象接口 [C7959]。
SUPERSEDED-OK native_dev_q.py 原开发受托入口 [C7960]。
SUPERSEDED-OK stage3.txt 此前装载替身记录仅作复用 [C7961]。
SUPERSEDED-OK roles3.txt 此前角色核对替身记录仅作复用 [C7962]。
SUPERSEDED-OK holder_o.py 原持有端目录和角色要求 [C7963]。
SUPERSEDED-OK live_q2_r2.py 与程序树所用版本字节相同的修订源 [C7964]。
SUPERSEDED-OK SCOPE_Q5.md 本机增量范围和预设边界 [C7970]。
SUPERSEDED-OK first_q5.txt 本岗第零步及既有版本摘录 [C7971]。
SUPERSEDED-OK link_q5.py 本次软件衔接增量 [C7972]。
SUPERSEDED-OK exercise_q5.py 只验新增边界的检查程序 [C7973]。
SUPERSEDED-OK PLAN_Q5.tsv 执行前逐项接受和拒绝清单 [C7974]。
SUPERSEDED-OK PORT_LINK_Q5.txt 本次主机调用签名与实缺 [C7975]。
SUPERSEDED-OK commands_q5.json 本会话对应原命令和新增文件 [C7976]。
SUPERSEDED-OK scan_q5.py 此段命令扫描器 [C7977]。
SUPERSEDED-OK delta_q5.txt 本次逐项正反例结果 [C7978]。
SUPERSEDED-OK delta_q5_rc.txt 当次退出和脚本摘要 [C7979]。
SUPERSEDED-OK premises_q5.tsv 对应本次前提底单 [C7980]。
SUPERSEDED-OK scan_q5.txt 本段扫描原文 [C7981]。
SUPERSEDED-OK scan_q5_rc.txt 本段扫描退出与摘要 [C7982]。

```claims
C7920 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_SIDE_AND_P09_LINK_29Q5.txt | 367f6e037a84d9c840b3f7fc3669f03ac1e791f1a45a61ee51744abfd8ecf727
C7921 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_SIDE_AND_P09_LINK_29Q5.md | d4b199c562217ef1bc6b746a920f2a5afad3018560e81b9be93b96baaa6b1fcd
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7693 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\HANDOFF_SW01.md | ba6aea5b50ad4e725fd14f463e5fbb363ccc0c19f06f5f700e5aab43a9a49d1b
C7694 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\CLAIMS_HANDOFF_SW01.txt | dcd75fbffbbab0ef17054be4aeff8cfb455f7e0511e9afc40674e644d13a2da7
C7676 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\stdout.txt | 077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38
C7677 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\meta.json | 48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e
C7678 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7234 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C7235 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C7930 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\PORT_HOST_Q3.txt | dc213393ad1c680ddebfecedfba3343befcf550cc55e7b5b791c1dfc108a8828
C7931 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C7932 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C7933 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\HANDOFF_HOST_29Q3.md | 85ff0816fe7a3cadd4bbf56a72e2385cdd6120afcd073210e7fb5c7c7f28ba71
C7934 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\CLAIMS_HANDOFF_HOST_29Q3.txt | 4ad5ebde3820ce5f607130c5237240e7c7f8cbcda5f4e1b1e0ad6e50651fba68
C7935 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\HANDOFF_LIVE_CL812_29Q.md | 38e32b3a6031b9cd3a58e3f43c6947e0ddc07584bee20665b1a0921d5617c29b
C7936 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\CLAIMS_HANDOFF_LIVE_CL812_29Q.txt | 7f1e12420b103de9a8e3d1e916be6a90c845ff36a78e4da42042670d51498301
C7937 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\PORT_LIVE_Q2.md | e76e36c4f77d0cf640b9c2f0ec7b2b41cb50b779c76c8eae09748d81c388d56c
C7938 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7939 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C7940 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C7941 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C7942 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C7944 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C7945 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C7946 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C7947 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C7948 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C7949 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C7950 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C7951 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C7952 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C7953 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\launch_ready.py | 391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e
C7954 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\live_q2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C7955 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C7956 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C7957 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C7958 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C7959 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\source_batch.py | 11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60
C7960 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\native_dev_q.py | 98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1
C7961 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\records\stage3.txt | 2abffaccba43577d9bc92d095aadf7231a0ccb40427e82007570033abc400850
C7962 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\records\roles3.txt | d1a395708198c5f18712dabcca302326a4b9490537c51fc3a8c3a0c90affeffb
C7963 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C7964 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\live_q2_r2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C7970 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\SCOPE_Q5.md | 5ff0c8b1d3aaa42c9e7a2df92b13d6e34cbaf1b03b7377f5f861daae50460c83
C7971 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\records\first_q5.txt | e9f570e6e4f42a5f6b14361fc968cd440387505207b4d8266cf060e0f9cf2767
C7972 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\link_q5.py | 4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a
C7973 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\exercise_q5.py | 7e040c050fa47b76a001db5fe3dd3d5a3329e0f1d102dcf0fe32bd437e0cb90f
C7974 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\PLAN_Q5.tsv | 4ec606c0e105349cc1e50c6223539dc0ff1122274d3bef21a1c11a13a6278979
C7975 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\PORT_LINK_Q5.txt | 4b69c987a88afc370c2f09f93d9540ba862f9e1ed6e30cf8e8c5f207cf8e5814
C7976 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\records\commands_q5.json | fcefb0918bb8a4436e9b7dff1f0aeadb75fe470495a656a3db0438d9acba43c0
C7977 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\scan_q5.py | 1a1616c1bf2e9ea14b47fc98cd7f24a59f8834923f6f882d83414a43c1a3c160
C7978 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\records\delta_q5.txt | 91de282b198e0a2d5874716a09b9c0745909be497796645a57ef3b0e8dd6f6d8
C7979 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\records\delta_q5_rc.txt | 591da4e7e2a1b83fdbbd8cf0c4a803ab661901ee3419b900066e48a9386f6900
C7980 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\records\premises_q5.tsv | 044e299dbcd49ea5aebaea9f90e572ab5acee0f759be17122d5fa4ff1414f2df
C7981 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\records\scan_q5.txt | 9c041ccb883648f36d694636b6761d5c516f3b3eec9def96a5c8384a86633445
C7982 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\records\scan_q5_rc.txt | f83be3742ea54b3753628a3796940928935632a90eb25ce7fe6e23481c275894
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗职责边界、未验证部分与审查建议。
```
