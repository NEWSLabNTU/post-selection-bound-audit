# P09 29Q7 开发首颗的主机装配与受托调用 [C8051][C8092][C8097]
Tier 1 - 本机工程。错配来源或运行身份会影响下一次授权的归属 [C8051][C7941]。
Action: none
台北 2026-12-29 23:55。**补充分析，非登记终点。** 开发首颗 20261006 的调用与静态来源已在本机装配，尚无本轮现场启用或开发开读。留出继续等待 CG(F0)，主比较仍为 S 减 CG(F0)，CG_S 只作同参诊断 [C8051][C7234][C7939][C8092][C8097][C8098][N01]。

## 0　第零步与任务边界 [C8050][C8051][C8090]
已核派发与相邻回执原字节、填时摘要及末行 PASS，核派发所列十三件、技能第七版及第四版纪律。原批准第三稿、主机与独立软件安装、主机接口和独立岗本机核收的五组正文与旁证相符，未见与本项理由矛盾的实证 [C6978][C6979][C7012][C7013][C7014][C7234][C7235][C7693][C7694][C7875][C7876][C7877][C7878][C7879][C7880][C8090]。
本岗只做第一项。两次实装的既有普通行政帧分别来自 #12863 和 #12868。原交接所记台北时段分别为 2026-12-29 23:03:48 至 23:03:53 和 23:26:45 至 23:26:48，本轮没有刷新现场观察。安装、监督身份、开发开读分别取证，独立监督结论由原独立岗交 [C7676][C7693][C7875][C7877][C7879][C8003][C8051][C8100]。

## 1　首颗接法与实际还缺什么 [C8092][C8097]
### 1.1　原件和程序的绑定 [C7957][C8060][C8061][C8097]
主机接口为 program_q7.py 的 activate。先由原受信装载者在进程外固定该件与 CATALOG_Q7.json，再按原软件持有人分别供应两个程序树和来源声明。清单是可核对的普通静态对照，未装到原站。原开发程序 realbind.py 只取 EXPECTED 的字面值，配合 REVIEW.tsv 和 origin_ready 的 references、basis，未导入旧入口，未借旧票。清单中 original、review、program、plan、link、host_receipt、peer_receipt 分别对应这两件、单臂程序、登记、接入件和两份安装帧。启用时对同一两份来源字节重建清单，与核准的规范字节逐字相等才返回角色接口 [C7957][C7972][C8060][C8061][C8063][C8075][C8076][C8092][C8097]。
- 首颗逐件绝对原路径及对应摘要在清单 shared、members 的首条和 per_release。shared 的十项为七份 features 成员加原清单、折分、缓存索引。全批只装入一次，后两颗按原程序复用已核不可变字节并各自见证。成员行把种子、来源基准、检查点身份、该颗账头、索引和分片路径模板分开。分片名由原 window_id 加 .npz 组成，具体摘要只取同颗已核索引 windows 内的 shard_sha256，未伪造逐窗表，未开检查点 [C7957][C7959][C8060][C8062][C8072][C8073][C8074][C8092][C8097]。
- per_release 中 dev_store 和 group_map 各有原位置和摘要。原同一开发库与原组表的身份可以一致，许可、事件、打开和核读须逐颗独立。后两颗 20261007、20261008 沿同一程序按原顺序办理，不继承首颗许可、文件描述符或读数 [C7234][C7954][C7960][C7963][C8065][C8079][C8080][C8092][C8097]。

### 1.2　进程和调用顺序 [C7930][C7937][C7975][C8092]
1. 原主机软件方用既有 read_program 取实载程序。独立软件方按原清单交独立字节。每个独立新解释器在启用时用原始两帧 installation、peer_receipt，按根、软件、监督顺序提供同次实测的设备号、文件号、属主三元组 identities。approved 取已批双目录，actual 独立实测。原 index、files、route_bytes、independent 以及 attest_loaded、attest_origins、process 走 link_q5.connect。两份同名程序分别按原目录和别名绑定。holder 无独立模块或监督通道，source 不收监督通道，parent 与 child 各收自身的真实连接 [C7676][C7931][C7932][C7944][C7945][C7949][C7954][C7972][C7975][C8003][C8092]。
2. 源保管方在 source 角色调用 source，提供 batch、custody、witness、lease。prepare 在原独立预检和批占用后，按每颗新占用装入固定成员，核三套无标签投影，再形成三份绑定。accept 只接独立核过的完整计划，常驻保留原 Batch。首颗实际交接时 transfer 携同次进程、来源证明、事件和独立通道参数，把同一对象与该颗原字节交原 peer.source。次颗仍受原前序见证约束，不能另造一个批对象代替 [C7945][C7954][C7955][C7956][C7958][C7959][C8064][C8068][C8069][C8072][C8092]。
3. 原持有方在 holder 角色用该颗 seed、control、lease 建一个受托对象。按 admit、acquire、groups 顺序核原请求、独立许可、原解锁与开发范围、排他占用、同次文件身份及整文件见证。适配层只交单次只读描述符，交付前不读取或移动 H5 游标。原程序沿同一描述符核整件一次并回卷，有见证后才交原组表。下层仍只取前 30 帧 XY 和有效位，沿原签定组序。每颗 2915 个窗，三颗合计 8745 次窗级调用、2915 个唯一窗均为原定范围，本轮实读取数为零 [C7234][C7954][C7960][C7963][C8065][C8077][C8079][C8080][C8092][C8093][C8101]。
4. 原保护父端的 parent 只委托既有 peer.parent。子解释器仍须在解析派生目标前装载原模块图。其原 loader 取得 child_fields 的返回值，保持同一通道、原程序和接收口。没有第二套启动、发票或重试入口 [C7932][C7937][C7945][C7950][C7952][C7972][C8092]。

### 1.3　最短未证项 [C8051][N01]
- 本机新增适配和清单、原接入及路由字节仍需原受信装载方核实投递和启用。安装帧只锚定当时的目录与软件，不能证明当前解释器或监督身份 [C7676][C7877][C7879][C7972][C8003][C8092][N01]。
- 源保管方与开发库持有方须在各自原域提供真实 lease(seed, event, key, path, pin)。返回不可继承的借用父目录描述符、父目录设备号与文件号、目标文件的设备号、文件号、大小、修改及状态变更纳秒时点。由原服务独立验证根至父目录的归属、当次事件和不可变代次，不能靠调用者自填。适配层只按已绑定的末级文件名在该目录下打开，核开前与描述符身份。父目录仍由持有人负责，角色间不传目录句柄。现有本机材料未证实两个真实服务已经提供这些能力 [C7941][C7954][C7959][C8092][N01]。
- 原控制与独立监督岗须分别交真实占用、独立核权和保管通道。各角色的实际进程号、运行身份、内核对端凭据及加载见证随同次启用取，实际授权、撤读、退出和终收按各自事件取。未要求先有未来的进程或退出记录，未将安装属主当独立身份。本岗没有签发、重装、启动、评分或接触真实输入 [C7941][C7950][C7951][C7952][C7954][C7959][C7975][C8051][C8101][N01]。

## 2　验收计划及原输出 [C8091][C8093][C8094][C8098][C8099]
新增范围和 PLAN_Q7.tsv 已在首次运行前固定。A01 至 A24 逐项列出脚本绑定、依据、正例、单项更改与指定拒绝。已核固定声明和两份普通安装帧、六处调用参数、原相对文件名和代次、账与分片、单取和组表事件、角色、同批对象及父子入口。共二十四个正例和二十四个预定拒绝均相符，实退零。脚本、计划、适配和范围运行前后摘要相同，清单独占写入后读回相同 [C7676][C8003][C8091][C8092][C8093][C8094][C8097][C8098][C8099]。
只在本机解析普通声明、静态对照调用形状，并以虚构目录、文件、事件和角色试验适配。未运行 activate、原装载程序、实际服务、完整旧例或拟合。未测现场目录、文件身份、并发排他、实际读取、派生和独立监督，不能据此认定实跑就绪 [C8091][C8093][C8098][C8101][N01]。

## 3　前提文件及破坏性命令扫描 [C8095][C8096][C8100][C8101][C8102]
本岗 Codex 本轮从第零步至增量验收共二十三条 PowerShell 命令和四批新增文件，底单七十三行，命令与路径变量合读。服务器命令为零，既有两号各仅用普通标准输出第一行。本项所需本机文件未发现缺件，未探查旧拒位置 [C7676][C8003][C8095][C8100][C8101][N01]。
扫描原文见 scan_q7.txt。两处命名命中分别是第 151 行从内存集合移除已用键，以及第 362 行的本机装配方法。第 101 行打开文件在验收中仅走虚构对象，第 361 行启用分支未执行。验收第 96 行只编译已核的普通声明模块和新增模块，第 356 行只新建本机清单。未见破坏性或远端命令 [C7972][C8092][C8093][C8095][C8096][C8101][C8102]。
扫描未展开库内部、工具内部、扫描自身和文证尾段。补列后段为新增命令记录与扫描程序、扫描输出和底单，核本机摘要，新增本交接并以原第六版工具生成相邻回执及本机门记录。原件不改 [C7943][C8095][C8096][C8100][C8101][C8102][N01]。

SUPERSEDED-OK CLAIMS_P09_ENGINEERING_29Q7.txt 本机装配单相邻回执 [C8050]。
SUPERSEDED-OK P09_ENGINEERING_29Q7.md 本轮第一项唯一工程范围 [C8051]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本次沿用第四版纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本轮技能发布清单 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本次派发所用授权记录 [C7014]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 原批准开发范围第三稿 [C7234]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 原范围相邻回执 [C7235]。
SUPERSEDED-OK HANDOFF_SW01.md 首装原交接作为前序 [C7693]。
SUPERSEDED-OK CLAIMS_HANDOFF_SW01.txt 首装已核相邻回执 [C7694]。
SUPERSEDED-OK HANDOFF_SW02.md 独立树实装交接 [C7875]。
SUPERSEDED-OK CLAIMS_HANDOFF_SW02.txt 独立树实装旁证 [C7876]。
SUPERSEDED-OK HANDOFF_P09_LINK_29Q5.md 本次直接接用的主机装配版本 [C7877]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_LINK_29Q5.txt 主机装配审查回执 [C7878]。
SUPERSEDED-OK HANDOFF_CL812_PC_12868.md 独立岗对同一台机器和原号的本机收件说明 [C7879]。
SUPERSEDED-OK CLAIMS_HANDOFF_CL812_PC_12868.txt 独立岗收件旁证 [C7880]。
SUPERSEDED-OK stdout.txt 第一份取主机软件安装的原始字节，第二份为独立软件安装的原始字节，两份分号使用 [C7676][C8003]。
SUPERSEDED-OK PORT_HOST_Q3.txt 原受托接口与阶段边界 [C7930]。
SUPERSEDED-OK MANIFEST_Q2.json 已安装程序清单 [C7931]。
SUPERSEDED-OK routes_q3.py 两树原核验及装载实现 [C7932]。
SUPERSEDED-OK PORT_LIVE_Q2.md 独立入口原调用约定 [C7937]。
SUPERSEDED-OK owner_CG_real_29o.json 开发范围原答 [C7939]。
SUPERSEDED-OK PRIMARY_HANDOFF_BOUNDARIES_29O.md 角色分离的原定边界 [C7941]。
SUPERSEDED-OK gate_all.py 第六版交接门 [C7943]。
SUPERSEDED-OK MODULES_Q2.sha256 独立目录所用清单 [C7944]。
SUPERSEDED-OK live_q2.py 独立入口按原别名载入，主机版独立核原身份 [C7945][C7954]。
SUPERSEDED-OK host_q2.py 程序树原装加载器 [C7949]。
SUPERSEDED-OK custody2.py 原凭据与身份核对器 [C7950]。
SUPERSEDED-OK joint_o.py 原两目录身份检查 [C7951]。
SUPERSEDED-OK cg_supervisor_o.py 原监督流程入口 [C7952]。
SUPERSEDED-OK junction_o.py 原先后顺序接口 [C7955]。
SUPERSEDED-OK order2.py 原监督对象同一性检查 [C7956]。
SUPERSEDED-OK origin_ready.py 原来源凭据对照 [C7957]。
SUPERSEDED-OK transfer_o.py 原来源交接入口 [C7958]。
SUPERSEDED-OK source_batch.py 原同批对象接口 [C7959]。
SUPERSEDED-OK native_dev_q.py 原开发受托入口 [C7960]。
SUPERSEDED-OK holder_o.py 原持有端目录和角色要求 [C7963]。
SUPERSEDED-OK link_q5.py 选用本轮明确沿用的主机接入件 [C7972]。
SUPERSEDED-OK PORT_LINK_Q5.txt 保留原连接和角色约定 [C7975]。
SUPERSEDED-OK realbind.py 仅取原来硬绑定的三颗开发声明，未调用旧入口 [C8060]。
SUPERSEDED-OK REVIEW.tsv 与同一历史开发入口绑定的登记索引 [C8061]。
SUPERSEDED-OK inputs.py 原路径组成证据 [C8062]。
SUPERSEDED-OK HANDOFF_CG_READY_O.md 原准备阶段的软件凭据 [C8063]。
SUPERSEDED-OK HANDOFF_ORIGIN2.md 原源端交接记录 [C8064]。
SUPERSEDED-OK HANDOFF_CG_HOLDER_O.md 原保管边界说明 [C8065]。
SUPERSEDED-OK PORT_READY.md 原开发读取口约定 [C8068]。
SUPERSEDED-OK CONTRACT_ORIGIN.md 原单批对象约定 [C8069]。
SUPERSEDED-OK native_s0.py 程序树原无标签装载 [C8072]。
SUPERSEDED-OK ledger.py 原账分片命名和索引规则 [C8073]。
SUPERSEDED-OK worker.py 历史工作入口作路径说明 [C8074]。
SUPERSEDED-OK HANDOFF_SINGLE_CG_29O.md 原批准单臂拟合实现的交接 [C8075]。
SUPERSEDED-OK HANDOFF_WF_CG_DEV_29N.md 仅取历史开发调查说明，原拒保留 [C8076]。
SUPERSEDED-OK guard131_q2.py 现行装载中的开发范围校验 [C8077]。
SUPERSEDED-OK native_dev_p.py 现行读取链的下层实现 [C8079]。
SUPERSEDED-OK reader_ready.py 现行文件身份与限读实现 [C8080]。
SUPERSEDED-OK zero.txt 本次原始受理和本机材料摘要摘录 [C8090]。
SUPERSEDED-OK SCOPE_Q7.txt 本次新增范围先定 [C8091]。
SUPERSEDED-OK program_q7.py 本次新增受托宿主调用适配 [C8092]。
SUPERSEDED-OK run_q7.py 本次增量验收脚本 [C8093]。
SUPERSEDED-OK PLAN_Q7.tsv 本次运行前定下的逐例计划 [C8094]。
SUPERSEDED-OK commands_q7.json 本岗本轮命令及新增批次 [C8095]。
SUPERSEDED-OK scan_q7.py 本轮命令与方法名扫描脚本 [C8096]。
SUPERSEDED-OK CATALOG_Q7.json 本机静态来源与首颗映射 [C8097]。
SUPERSEDED-OK delta7.txt 增量验收观察值与预期值 [C8098]。
SUPERSEDED-OK delta7_rc.txt 同次实退和运行后摘要，补充观察输出 [C8099]。
SUPERSEDED-OK premises_q7.tsv 本次调用生成的前提文件底单 [C8100]。
SUPERSEDED-OK scan_q7.txt 本机扫描原输出 [C8101]。
SUPERSEDED-OK scan_q7_rc.txt 同次扫描实退及摘要，补充扫描输出 [C8102]。

```claims
C8050 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ENGINEERING_29Q7.txt | 6b4802e2aedcab0fcff6f26c11917f84060ebccbd66b7343f9ce4d9f41d0a646
C8051 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ENGINEERING_29Q7.md | d7ead3dae4308415cd5a2a042ce7d5f64dbbfad7efb61ba059cbad63527c6fbc
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7234 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C7235 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C7693 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\HANDOFF_SW01.md | ba6aea5b50ad4e725fd14f463e5fbb363ccc0c19f06f5f700e5aab43a9a49d1b
C7694 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\CLAIMS_HANDOFF_SW01.txt | dcd75fbffbbab0ef17054be4aeff8cfb455f7e0511e9afc40674e644d13a2da7
C7875 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\HANDOFF_SW02.md | 7c788a306aa1608c460e3a2634feca07019085caa9ba92ef75e7394db72bffce
C7876 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\CLAIMS_HANDOFF_SW02.txt | 6b3a5764155b7f2b216adc08fd490fa9f843bced6571d69cc03a8f94a9f01522
C7877 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\HANDOFF_P09_LINK_29Q5.md | 2ba7e8f51a08fd078f677b4a1299e1f54f5cde826ac1c3fd97352d06905beec6
C7878 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\CLAIMS_HANDOFF_P09_LINK_29Q5.txt | f59b0366d3c7a1e18131981b6081ad374f2130f0bf6b4e30d2942b76e30af2b3
C7879 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\HANDOFF_CL812_PC_12868.md | fbaedea88ff96fa2f2cd747acbc0e1f5723ccf3e5de444e2dc06e3f166ff9843
C7880 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\CLAIMS_HANDOFF_CL812_PC_12868.txt | c8ec3d87c67e128dc48ccc8f8d3074db8b95872deb5af2c47358834b67cc9bf0
C7676 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\stdout.txt | 077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38
C7930 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\PORT_HOST_Q3.txt | dc213393ad1c680ddebfecedfba3343befcf550cc55e7b5b791c1dfc108a8828
C7931 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C7932 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C7937 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\PORT_LIVE_Q2.md | e76e36c4f77d0cf640b9c2f0ec7b2b41cb50b779c76c8eae09748d81c388d56c
C7939 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C7941 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C7944 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C7945 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C7949 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C7950 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C7951 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C7952 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C7954 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\live_q2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C7955 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C7956 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C7957 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C7958 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C7959 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\source_batch.py | 11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60
C7960 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\native_dev_q.py | 98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1
C7963 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C7972 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\link_q5.py | 4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a
C7975 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\PORT_LINK_Q5.txt | 4b69c987a88afc370c2f09f93d9540ba862f9e1ed6e30cf8e8c5f207cf8e5814
C8003 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12868_10.4.42.241\stdout.txt | 193075c968d7e5adfbdfbfadd7d0078296e4d743494d2f5a9c9d54a3d4033d88
C8060 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\cl449\realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C8061 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C8062 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C8063 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\HANDOFF_CG_READY_O.md | 607be209c5925f008a3129c68496cd4aa1fc8b9349858e09751e9aae0f07cef2
C8064 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\HANDOFF_ORIGIN2.md | 10058159ec3e6d35c0b8f2537734b23073d0e0df31600bd29d7fe0a46f05bb4c
C8065 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\HANDOFF_CG_HOLDER_O.md | a7a286604784cb2d693f8b4f260969f8b184d1f679936ec0d6d5ffaeb6a85cb5
C8068 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\PORT_READY.md | 7d25bad04fd1e2730c98405872277ebcfeea556f13f7f95938ec6a832d90a1d5
C8069 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\CONTRACT_ORIGIN.md | d2c2c9a79c56cdc0e6ae835e60f09870c6067912909d2d20a8f82f532efa0e7d
C8072 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\native_s0.py | a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094
C8073 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\wfledger\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C8074 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C8075 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\HANDOFF_SINGLE_CG_29O.md | 481efadb0ba842457d12934630960777c94cb25ede7067f3945809ef8f5772e1
C8076 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\HANDOFF_WF_CG_DEV_29N.md | 4517b2331b94b92eeae3d13c7bbf6b0c8210749d0f94048c8281af456306a897
C8077 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\guard131_q2.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C8079 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\native_dev_p.py | 04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45
C8080 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C8090 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\records\zero.txt | 5337e7a5a50db78e110acbde407eff32b9ba64ddfa67cafaa186656dbe673839
C8091 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\SCOPE_Q7.txt | 83ee10928d54a21190599a5ad0b563ce23df7d64b677077049d1ca933db26ade
C8092 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\program_q7.py | 4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068
C8093 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\run_q7.py | 9293a193cda66413a6985b10a7d797dea3b3a676c13c93ab492023042c0ae180
C8094 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\PLAN_Q7.tsv | 4aeb41dd88a0d90bdaa54c44379e6ce4302c1ef7746e725bb358e27b87113e9f
C8095 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\records\commands_q7.json | 36f610c5492b9efc03829de43a83c69764249bac2e7babbe75e47b9e66a3c92f
C8096 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\scan_q7.py | 2b2de713d73bb2a4a99c3c4c1f025ce539de72d046bc735c815a5c73263e0a7d
C8097 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\CATALOG_Q7.json | ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55
C8098 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\records\delta7.txt | 302edd35dd39fc56fdd351c5f9bb83ca648158d2c4e8ab66c5598573e8fef413
C8099 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\records\delta7_rc.txt | e867752b19dd7331c5847b47381da32d46cafefd9a557f881e9dfa7d755c4fe1
C8100 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\records\premises_q7.tsv | e505c056fd850ec89ad8a207d22e66c67e8b1d9025070f4b059543ab0351c25e
C8101 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\records\scan_q7.txt | 9a0352d500a53db6380daf3cfc0f896d509fe975b31d803a9038c815150189e1
C8102 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\records\scan_q7_rc.txt | b737e272207ccf8564ec366aa346a1f2a168ef7e1697b23b657ec09cecfde60a
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗职责边界、未验证部分与审查建议。
```
