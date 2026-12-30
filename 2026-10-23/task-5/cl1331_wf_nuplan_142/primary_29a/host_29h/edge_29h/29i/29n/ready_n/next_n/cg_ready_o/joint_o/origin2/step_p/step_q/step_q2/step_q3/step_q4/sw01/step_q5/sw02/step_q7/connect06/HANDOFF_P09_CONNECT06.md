# P09 开发 06 的宿主与独立启动接入 [C8051][C8120][C8131][C8132]
Tier 1 - 角色或启动顺序接错会影响后续可信归属。本机另存两个程序，原软件和首证保留 [C8051][C8130][C8137]。
Action: none
台北 2026-12-30 10:38。**补充分析，非登记终点。** 本次只交开发首颗 20261006 的装载接点和静态证据。没有现场发令、开读、拟合、评分或签发。留出仍等 CG(F0)。额度中断不作为业务退出证据，原时窗不沿用 [C8051][C8120][C8130][C8141][N01]。

## 0　第零步及原证 [C8050][C8051][C8120][C8121][C8135]
续办原单第一项，复用前次已核的原单十三条、填时摘要、末行 PASS 和本岗最近交接的七十二条通过记录。本轮沿用第四版纪律与第七版两技能。核现用普通代码的接口和摘要，未见与恢复范围矛盾的原证。没有复开原拒、复跑替身或重复安装。原单、最近交接、清单和技能清单的当前引用由交接工具按摘要核对 [C6978][C6979][C7012][C7013][C8050][C8051][C8097][C8120][C8121][C8135][C8137][C8140]。

## 1　最小接法 [C7972][C8092][C8131][C8132]
原受信宿主负责在域内独立核定 mount06.py 字节，作为模块装入。entry_bytes 是同目录 p09_load06.py 的原字节。mount 先核定摘要，再把该程序按 p09_load06 的固定模块名登记在该解释器内，一次一角色。没有新增服务、命令行开关或签发口 [C8131][C8132][C8138]。

### 1.1　现有读口与来源 [C8092][C8097][C8131]
各角色各在自己的受信进程调用 mount06.mount(entry_bytes) 一次，取下文的 api。若使用第 1.2 节的 supervisor_entry 则由它内部调用 mount，不要重复装入 [C8131][C8132]。
- 程序持有人沿用已核原软件交付。需要本次受托读回时，调用 api.read_program(installation=installation, index=index, host_bytes=host_bytes, link_bytes=link_bytes)。它直通 link_q5.read_program 和 host_q2.read_image，只返回原程序树字节。独立树仍由原独立方提供。已在同次有效交接中取得的内容直接复用 [C7972][C7949][C7932][C8120][C8131]。
- 原源端用 api.source06(image=image, batch=batch, custody=custody, witness=witness, lease=lease) 得到同一常驻对象。沿原 prepare、独立复核和 accept 顺序保留该对象。实际首颗交源事件才用 api.deliver06(source, **transfer_fields)，逐项承接 pid、proof、entry、token、key、root、child_ids、seconds、publish。未重建批次或为下一颗授权 [C8092][C8120][C8131]。
- 原持有方用 api.holder06(image=image, control=control, lease=lease) 取得原受托对象。只有原服务按 admit、acquire、groups 调用。lease 按原 seed、event、key、path、pin 交原域借用目录描述符和已认证父目录、文件代次。保留授权、整件见证、组表和原限读顺序。不得从路径或本机清单自授读取权 [C8092][C8097][C8120][C8131]。

### 1.2　独立父子入口 [C7945][C8122][C8123][C8131][C8132]
现行 linux_q 的 supervise 以原 bounded_q.Member 传入目标，派生参数只含活动种子。原父端使用 partial 绑定独立模块的 _boot 和可按模块名解析的顶层函数，子端在 _boot 中才调用该函数。因此需要在子进程解析派生对象前装好 bounded_q、cl812_live_q2 和 p09_load06。若把这次装载推迟到 loader06 函数体才进行，调用者本身就可能无法解析 [C7932][C7945][C8122][C8123][C8124][C8131][N01]。
- 若原受信文件入口在本解释器和子进程恢复阶段均可执行，在该入口中调用 mount06.supervisor_entry(__name__, role=role, entry_bytes=entry_bytes, image=image, supply=supply)。role 取自当次受信服务。只有 __main__ 与 parent 配对进入原监督器，只有 __mp_main__ 与 child 配对预装模块。子分支返回后继续原恢复流程。入口名称本身没有认证效力。该现场前提未在本轮验证 [C8131][C8132][N01]。
- 若原服务已有解析目标前的受信调用位置，可直接在各自进程用 api.parent06(image=image, supply=supply) 和 api.arm_child06(image=image, supply=supply)。两种接法取其一。父端只委托原 peer.parent，子端只预装，均不另起监督器。仅有普通命令串、事后导入或已存在安装目录，不能证明该位置已实接 [C7945][C8092][C8131][C8132][N01]。
- supply 是原服务对本角色既有字段的取用函数。父端在核完当次模块后调用 supply(20261006)，取 plan、watch、lifetime、grace、prepared、prior、accepted。子端只在原 _boot 调用 loader06 时，经本进程、首颗和单次消费检查后，取本进程 plan、binding_bytes、proof、provider、witness、take、journal、authority、receive_seconds。按现有已装类型在各自进程取 plan。子端原 child_fields 的返回值直接交回原 _boot。不要通过派生参数转交这些对象、目录描述符或连接 [C7932][C7945][C8092][C8122][C8131][C8138]。

### 1.3　已有身份核对与尚未核实的现场供给 [C7949][C7950][C7972][C8092]
image 使用原 activate 除 role 外的具名参数，加已核 program_bytes。原件为 link_bytes、catalog、installation、peer_receipt、index、files、route_bytes、independent、original_code、review_bytes。目录证据为 identities、approved、actual。真实运行参数为 runtime、attest_loaded、attest_origins 和 process。程序树和独立树字节按原角色区分，holder 不接独立树。目录身份由原交付方实测，批准位置和实际位置分交 [C7932][C7972][C8092][C8097][C8131]。
host_q2.activate 在当前进程把角色、PID、UID、运行标识和实载来源交原 attest_loaded。routes_q3.bind 在同一进程将角色、PID、模块原址和身份交原 attest_origins。两处原见证回调照传，不签新凭据，不要求预报未来子进程号 [C7949][C7932][C7972][C8092][C8131]。
父子各自的 process 沿原 operator、supervisor、pins、sockets 四元组。原 custody2 按本进程 UID、五个独立 UID、三位对端进程及内核凭据核控制、保管与观察三条本地连接。source 和 holder 保持 process 为 None。现场若已有相符的正规服务可直接沿用。当前普通证据不能证明本次受信预装位置、独立主体和连接、文件借用及许可事件已经交付。须由原宿主、独立监督岗及各原持有方按事件提供，不能用软件安装者身份替代 [C7950][C7972][C8092][C8120][C8131][N01]。

## 2　验收计划和边界 [C8130][C8133][C8134][C8138][C8139]
先定 PLAN06.tsv、检查脚本与程序摘要。P01 至 P12 逐项对照受信字节绑定、读口、原见证和进程参数、源与持有端、首颗交接、父子分支、加载器以及取件时点。静态检查读取源代码语法树，每例只改内存中一项语法对应值，核验能检出该差异。十二项原结构一致，十二个差异均检出，实退零，运行后各摘要保持。仅说明静态接口和声明相符，不证明实际派生成功、现场身份成立或真实读取口就绪。未执行目标、模拟服务或重跑旧验收 [C8092][C7972][C8131][C8132][C8133][C8134][C8138][C8139][C8141]。

## 3　前提文件和破坏性命令扫描 [C8136][C8137][C8140][C8141][C8142]
本岗原 Codex 会话从本次恢复至新增静态检查摘录十二条本机命令、四批新增文件，扫描生成前提底单二十八行。已有证据与本轮新核项分列，所需本机文件未见缺项。未发服务器命令，未读任务日志、研究实物、标签、留出或私件。本岗没有已知在途操作，不推断现场作业状态 [C8135][C8137][C8140][C8141][N01]。
原扫描输出见 audit06.txt。程序第 35 行和装载件第 23 至 24 行是未来受信宿主使用的编译和模块登记，本机未调用。静态检查第 24 行只读计划、程序与当前接口源文件。扫描不展开系统库、工具内部与后段文证。后段仅新增命令记录、扫描脚本和底单、扫描输出、本交接及第六版工具的回执与记录，并核相应摘要。未发现删除、覆盖或远端命令 [C7943][C8131][C8132][C8133][C8136][C8137][C8140][C8141][C8142]。

SUPERSEDED-OK P09_ENGINEERING_29Q7.md 沿用原单第一项及共同界限 [C8051]。
SUPERSEDED-OK CLAIMS_P09_ENGINEERING_29Q7.txt 原单相邻通过记录 [C8050]。
SUPERSEDED-OK HANDOFF_P09_PROGRAM_29Q7.md 本岗最近交接，复用已核阶段和读数口径 [C8120]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_PROGRAM_29Q7.txt 最近交接相邻回执 [C8121]。
SUPERSEDED-OK CATALOG_Q7.json 继续使用已经核定的静态来源清单 [C8097]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 第四版纪律仍管辖本项 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版技能原发布表 [C7013]。
SUPERSEDED-OK program_q7.py 现用角色和既有读口签名 [C8092]。
SUPERSEDED-OK link_q5.py 原软件读回及真实连接输入 [C7972]。
SUPERSEDED-OK host_q2.py 受信装载和本次实际运行证明 [C7949]。
SUPERSEDED-OK routes_q3.py 原模块出处和别名 [C7932]。
SUPERSEDED-OK live_q2.py 独立树现用父子接口与真正调用位置 [C7945]。
SUPERSEDED-OK linux_q.py 原监督器单次派生方式 [C8122]。
SUPERSEDED-OK bounded_q.py 原子进程类及启动语句 [C8123]。
SUPERSEDED-OK local29p.py 原派生依赖，仅读接口声明 [C8124]。
SUPERSEDED-OK custody2.py 原独立身份和内核连接核验 [C7950]。
SUPERSEDED-OK gate_all.py 本机第六版交接工具 [C7943]。
SUPERSEDED-OK SCOPE06.txt 原单接续范围及本次限制 [C8130]。
SUPERSEDED-OK p09_load06.py 本次由原服务使用的首颗入口 [C8131]。
SUPERSEDED-OK mount06.py 同名载入的定版及两个分支 [C8132]。
SUPERSEDED-OK check_ports06.py 仅静态比较的本次脚本 [C8133]。
SUPERSEDED-OK PLAN06.tsv 先定的逐例检查范围和判据 [C8134]。
SUPERSEDED-OK basis06.txt 前次本岗实证与本次普通软件摘要摘录 [C8135]。
SUPERSEDED-OK scan06.py 本次命令扫描程序 [C8136]。
SUPERSEDED-OK commands06.json 本轮本机命令底单和新增批次 [C8137]。
SUPERSEDED-OK static06.txt 新接口静态观察及预期 [C8138]。
SUPERSEDED-OK static06_rc.txt 静态检查实退与检查后摘要，补充观察记录 [C8139]。
SUPERSEDED-OK premises06.tsv 扫描生成的前提底单 [C8140]。
SUPERSEDED-OK audit06.txt 破坏性命令扫描原文 [C8141]。
SUPERSEDED-OK audit06_rc.txt 扫描实退和摘要，补充原始扫描输出 [C8142]。

```claims
C8051 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ENGINEERING_29Q7.md | d7ead3dae4308415cd5a2a042ce7d5f64dbbfad7efb61ba059cbad63527c6fbc
C8050 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ENGINEERING_29Q7.txt | 6b4802e2aedcab0fcff6f26c11917f84060ebccbd66b7343f9ce4d9f41d0a646
C8120 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\HANDOFF_P09_PROGRAM_29Q7.md | a34397aae6972ed16d5cbc989b9a94e4e4a93b01cb51f63bcbaff03566a40f14
C8121 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\CLAIMS_HANDOFF_P09_PROGRAM_29Q7.txt | c4c1a305497d791d78e9ae2b88dee9ec75954cee33b128b3151f7e642422d534
C8097 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\CATALOG_Q7.json | ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C8092 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\program_q7.py | 4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068
C7972 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\link_q5.py | 4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a
C7949 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C7932 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C7945 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C8122 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C8123 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C8124 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C7950 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C8130 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\SCOPE06.txt | 191e8b692b4114af89895cb6b3011f4d48ec6cf2ba9ec6e40d3bdcf366575d43
C8131 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\p09_load06.py | 5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80
C8132 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\mount06.py | 26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656
C8133 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\check_ports06.py | 3f8d3b8b045f81dfae0aa512c0977caa8e3cd2c978a50724705acd91c7803683
C8134 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\PLAN06.tsv | bb0ce6056972c80f02198dfb859f605584174793985306e5d1136c8a58356da4
C8135 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\records\basis06.txt | fd344f0bb61d7771cf4aa5eec35c3d4e38c449d4e5252bb7a27eaa8196f443f1
C8136 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\scan06.py | 49bfae5b537cc4109d417af7c12f73cc0aa2f21287073365cc904e07447b4907
C8137 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\records\commands06.json | d7b8bf12b67655df14f4f3fd6b1dec5221807062dcae766bb4969bfbfad5b7bf
C8138 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\records\static06.txt | ec26fb4b4755cb54f10d0f4f23978313704089d5019b0c555be376cdd41ac98d
C8139 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\records\static06_rc.txt | 38b24c9585b59d0db3e276c3e1c38b683edd7ab00fe9681b8e35b56e9da80550
C8140 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\records\premises06.tsv | 7aee33eb6a9b40cf8bdc20c06ec2508114916685320056e55f75cc4ee4370c2b
C8141 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\records\audit06.txt | 3c6776cf7e5476c8dd9dbf11ea600434bb6b9937515d58347cfaa87623b20e95
C8142 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\records\audit06_rc.txt | ad214a9be8d5f920227cf26d954c22f0f1a5afc8bf43ae97e6c428bfc8f89f68
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗静态判断、范围和未证现场条件。
```
