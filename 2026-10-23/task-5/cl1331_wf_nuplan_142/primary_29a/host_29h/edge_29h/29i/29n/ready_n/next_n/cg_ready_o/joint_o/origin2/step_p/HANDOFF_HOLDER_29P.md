# P09 开发读取器与原持有人交接，29P 第二项 [C7100][C7111]
Tier 1 - 接错源会使部署候选失效，可退回原 29O 接口。本次只用本机虚构源 [C7100][C7002][C7003]。
Action: none
台北 2026-12-29 21:48。**补充分析，非登记终点。** 本机新增同流原生 HDF5 接线，程序和正反例可供独立复核。原持有人的真实组表语义、当班来源、许可及监督证据仍待交，实际读取保持关闭 [C7100][C7111][C7115][C7116][C7117][N01]。

## 0　派单与依据 [C7100][C7101]
首先核相邻回执、末行、填时摘要与正文，派单 29 项零标记。复核 24 件摘要和含本单在内的 5 对正文、回执，全部相符。按第七版两技能及 v4 办本岗第二项，不接替监督岗 [C7012][C7013][C6978][C6979][C7014][C7118][C7119][C7120][C7121]。
负责人第三版范围只在前提齐后逐颗生效。原交源与单入口已有软件可复用。原拒件继续有效，未见推翻该范围或证明真实组表入口已经签收的凭据。环境原拒仅涉及字段引证。本次不取拒绝目标，不换路径，不开实物，不发令，不安装，不做真实拟合或评分 [C7060][C7022][C7040][C7002][C7027][C7003][C7028][C7025][C7043][C6245][C7125][N01]。

## 1　可接件和实际缺口 [C7117][C7111]
[程序](native_dev_p.py) SHA-256 04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45。按[交接说明](PORT_P.md)仅在当颗已核新进程把 Development 实例交给 junction_o.worker 的 dev 参数。保持同代模块对象、原三份绑定顺序、快照交付、原 Port、原单出口。子进程一次占用，程序内锁不承担跨进程准入 [C7111][C7117][C2034][C6825][C6554][C6654][C7003]。
原 worker 第 251–271 行和 common 第 56–77 行可证开发解锁、当颗身份和排他预记先于整件核验，原组表按原字节核过后以 JSON 和原窗键交接。原普通程序没有给本岗可证明的组名推导规则。原模板能提供共同及逐颗的来源预期，旧预期不证明本次持有 [C6181][C6512][C6444][C6245][C6830][N01]。
实际打开者须为原获准持有人。仅在本颗开发准入和独立占用核准后，经原 admit、acquire 交只读普通描述符。新增 _Lease 于第 59 行起接同一描述符，原游标核整件一次并回零。组表原缓冲经原 groups、resolve_groups 与独立 mapping 确认。逐键引用只接原解析器明确给出的原生组名，不能由窗口编号补造。未解引用、映射错位、重复或多义即停 [C6426][C6425][C6654][C6830][C7111][C7117]。
第 120 行起只在原 OPEN_ONCE 后把同一流交给 HDF5 文件对象驱动。只沿本文件硬链接逐层取当窗两目标句柄，原 Limited 在底层选前 30 帧平面两列和对应有效位。原生关闭后先核 ID 失效，再释放描述符。任一关闭异常都阻断成功记账。若原生句柄仍活，不先关底层，沿原失败出口交独立方确认真实退出与撤读 [C7111][C6654][C6426][C6554][C7117]。
最短接续先由原持有人交开发登记、当颗排他凭据、原解析规则与实际同代只读交付。原保管与监督方另核当班软件装载、隔离、三票、独立观察和归档能力。按原批先完成三颗无标签捕获和独立见证，再完成整批绑定和一次接收，逐颗放行。下一颗核上颗真退、首锁、撤读、两账和归档核收。现未实证。普通只读描述符本身不能证明操作者无越权能力 [C7060][C7022][C7025][C6644][C6824][C6830][C7002][C7003][C7117][N01]。

## 2　验收计划及实际范围 [C7114][C7113][C7112]
[设计](ACCEPTANCE_P.md)和[逐项计划](PLAN_P.tsv)只覆盖新增交界。首次运行前计划 SHA-256 a4bdd48e47f862b9a6d8cc0721300ea730e541ecd2cb49f3ee0cae830cfcf3c8，脚本 ce3c647a23ae837774a7b14efd5689be521f8065830d333aa35cbb392f276c55，运行后两件及原程序均同。Windows 默认解释器无 h5py，用本机已有 WSL 的 Python 3.10.12、h5py 3.6.0、HDF5 1.10.7、NumPy 1.21.5。预装能力查询带 WSL 本地代理提示，原输出保留，退 0。这些版本仅属本轮本机合成 [C7112][C7113][C7114][C7115][C7116][C7120][C7122][C7123][C7124][C7129]。
[验收原输出](records/cases_p.txt)和[退出](records/cases_p_rc.txt)显示本机总退 0。三颗按 06、07、08 在三个新进程依次走虚构源，同一颗一次启用、一次整件校验、2915 次逻辑取窗、5830 次底层限定选择。三颗正例合计 8745 窗次，去重 2915。逐键核选择、内容、时序和关闭。未以逻辑次数推断物理读盘次数 [C7112][C7113][C7115][C7116]。
25 个单变异均在计划位置拒绝，未形成成功终账。包含换颗、重复准入、可写流、核验前索组表、错源、换组表缓冲、键序错配、扩大字段、重复开启、软链、外链、同对象别名、提前释放和两级关闭报错。关闭报错在真实关闭虚构对象之后注入，未模拟库崩溃。假持有人、假凭据与进程内观察只验证软件调用，未验证真实组表编码、实际打开者、授权、三方隔离、跨进程监督、进程退后撤读或归档，不计科学进度 [C7112][C7113][C7115][C7116][C7117][N01]。

## 3　既有行政观察 [C7125][C7126]
[ENV01 修订三](HANDOFF_CGDEV29O_ENV01_r3.md)仅补包表字段值的观察、原预期与比对三项行绑定，保留旧稿和旧拒。原 v6 共 50 项、零标记、无延期，实退 0。原观察和原验收均未重复，不作当前输入、部署或评分环境证明 [C7125][C7126][C7127][C6405]。

## 4　前提和命令底单 [C7128][C7129][C7130][C7131][C7132]
原样附[本轮命令](records/commands_p.json)、[前提逐件分类](records/premises_p.tsv)、[扫描输出](records/scan_p.txt)与[返回](records/scan_p_rc.txt)。本会话第零步至合成及说明的 33 条本机命令、9 批新增及 28 个本机虚构子进程，前提等 110 行。破坏及远端命令候选为零。人工补核仅按已核同缓冲加载六件普通模块，独占建立虚构样本，子进程只调同一验收程序，底单独占创建 [C7112][C7128][C7129][C7130][C7131][C7132]。
扫描不递归自身、解释器和既有工具内部。其后只增命令底单、扫描回执、本交接文稿、原门输出和摘要核读。原门按自身设计读绑定文件。本轮无新服务器命令和 SSH 号，旧行政观察范围见原交接。待交项指尚无有效证据，未断言远端文件不存在 [C7125][C7128][C7129][C7130][C7131][C7132][C6405][N01]。

SUPERSEDED-OK PRIMARY_CONTACT_29P.md 仅本次第二项与共用条款 [C7100]。
SUPERSEDED-OK CLAIMS_PRIMARY_CONTACT_29P.txt 派单填时后回执 [C7101]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 当班纪律全文 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本轮指定第七版索引 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 统筹分工来源 [C7014]。
SUPERSEDED-OK owner_CG_real_29o.json 负责人附条件决定 [C7060]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 当次开发范围以第三版为准 [C7022]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 第三版原回执 [C7040]。
SUPERSEDED-OK HANDOFF_ORIGIN2.md 保留三颗来源端原交接 [C7002]。
SUPERSEDED-OK CLAIMS_HANDOFF_ORIGIN2.txt 来源端原回执 [C7027]。
SUPERSEDED-OK HANDOFF_CG_JUNCTION_O.md 保留单入口交接 [C7003]。
SUPERSEDED-OK CLAIMS_HANDOFF_CG_JUNCTION_O.txt 单入口原回执 [C7028]。
SUPERSEDED-OK PRIMARY_HANDOFF_BOUNDARIES_29O.md 保留监督和原保管人边界 [C7025]。
SUPERSEDED-OK CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt 分工原回执 [C7043]。
SUPERSEDED-OK worker.py 只取原公开交接次序 [C6181]。
SUPERSEDED-OK joint_o.py 原监督退出程序不替换 [C6554]。
SUPERSEDED-OK holder_o.py 只用 access2 版本的持有人端 [C6654]。
SUPERSEDED-OK child_o.py 原收端只消费一次快照 [C6825]。
SUPERSEDED-OK common.py 原开发登记守卫 [C6512]。
SUPERSEDED-OK gate_all.py 本次指定原门 [C6405]。
SUPERSEDED-OK projection_ready.py 原组表原缓冲交接 [C6425]。
SUPERSEDED-OK reader_ready.py 保留原整件校验与游标 [C6426]。
SUPERSEDED-OK CONTRACT_ORIGIN.md 原授权调用契约 [C6830]。
SUPERSEDED-OK junction_o.py 原单一进程入口 [C2034]。
SUPERSEDED-OK CLAIMS_HANDOFF_WF_CG_DEV_29N.txt 仅保留既有拒件的行政证据 [C6245]。
SUPERSEDED-OK origin_ready.py 原六项共同与三项逐颗声明 [C6444]。
SUPERSEDED-OK native_s0.py 原快照和键序 [C6644]。
SUPERSEDED-OK transfer_o.py 原规范绑定与排序依据 [C6824]。
SUPERSEDED-OK native_dev_p.py 新读取接线 [C7111]。
SUPERSEDED-OK exercise_p.py 只试新增接点的纯造程序 [C7112]。
SUPERSEDED-OK PLAN_P.tsv 本轮第一次运行前验收表 [C7113]。
SUPERSEDED-OK ACCEPTANCE_P.md 本轮验收设计 [C7114]。
SUPERSEDED-OK cases_p.txt 本轮原始模拟结果 [C7115]。
SUPERSEDED-OK cases_p_rc.txt 本轮退出与运行后摘要 [C7116]。
SUPERSEDED-OK PORT_P.md 受托调用位置与外部缺口 [C7117]。
SUPERSEDED-OK zero.txt 第零步原输出抄录 [C7118]。
SUPERSEDED-OK scope_p.py 本轮本机绑定核对 [C7119]。
SUPERSEDED-OK scope_p.txt 派单前据观察与预期 [C7120]。
SUPERSEDED-OK scope_p_rc.txt 绑定核对实退与摘要 [C7121]。
SUPERSEDED-OK pc_capability.py 确认可用的本机预装库 [C7122]。
SUPERSEDED-OK pc_cap.txt 原始库探测及启动提示 [C7123]。
SUPERSEDED-OK pc_cap_rc.txt 探测返回与摘要 [C7124]。
SUPERSEDED-OK HANDOFF_CGDEV29O_ENV01_r3.md 只补环境字段的引文 [C7125]。
SUPERSEDED-OK CLAIMS_HANDOFF_CGDEV29O_ENV01_r3.txt 环境引文修订后原回执 [C7126]。
SUPERSEDED-OK gate_env_p.txt 本次环境文证完整门记录 [C7127]。
SUPERSEDED-OK scan_p.py 本岗本轮命令扫描器 [C7128]。
SUPERSEDED-OK commands_p.json 本会话实际命令和增件 [C7129]。
SUPERSEDED-OK scan_p.txt 完整扫描原输出 [C7130]。
SUPERSEDED-OK scan_p_rc.txt 扫描退出与摘要 [C7131]。
SUPERSEDED-OK premises_p.tsv 本轮前提及背景逐项分类 [C7132]。

```claims
C7100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C7101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_CONTACT_29P.txt | 1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7060 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C7022 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C7040 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C7002 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\HANDOFF_ORIGIN2.md | 10058159ec3e6d35c0b8f2537734b23073d0e0df31600bd29d7fe0a46f05bb4c
C7027 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\CLAIMS_HANDOFF_ORIGIN2.txt | 91f592d9f355c0314575db5bc31ea2791dd7d430b47716b69532d1d73965b247
C7003 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\HANDOFF_CG_JUNCTION_O.md | 8d074f7e534090369da13bd4ad30952e3a3538b447c51cc1f48255b100dfe2ec
C7028 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\CLAIMS_HANDOFF_CG_JUNCTION_O.txt | 4da5eed5719d8e52dadfb495688acf4a35e00418b90c815584d31578de42cee0
C7025 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C7043 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C6181 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C6554 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C6654 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C6825 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\child_o.py | 3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29
C6512 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C6405 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C6425 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\projection_ready.py | fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49
C6426 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C6830 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\CONTRACT_ORIGIN.md | d2c2c9a79c56cdc0e6ae835e60f09870c6067912909d2d20a8f82f532efa0e7d
C2034 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C6245 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\CLAIMS_HANDOFF_WF_CG_DEV_29N.txt | 4630df4ad35ec7815301ba1f71376a069b357eb4cf8813f90230753b2d70e40d
C6444 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C6644 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\native_s0.py | a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094
C6824 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C7111 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\native_dev_p.py | 04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45
C7112 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\exercise_p.py | ce3c647a23ae837774a7b14efd5689be521f8065830d333aa35cbb392f276c55
C7113 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\PLAN_P.tsv | a4bdd48e47f862b9a6d8cc0721300ea730e541ecd2cb49f3ee0cae830cfcf3c8
C7114 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\ACCEPTANCE_P.md | b079d5eaeedcadaa77df249a855ac913cce80b439c48fb616b5c3a3a5c4b6bab
C7115 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\cases_p.txt | da9e1c59aa936dadc2070e70f44bcdcb822647a3277a687454b98218a443fa85
C7116 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\cases_p_rc.txt | 473a6dafb32de06d6ad460755d851540c77d7ef3be4fdd40f65a07ba94815ef1
C7117 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\PORT_P.md | 38c960c6216ae7f173a154d8c939a2c3acd2ba624296082e55fcefa52228f013
C7118 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\zero.txt | 5e7ee5e8a6471dc2edc3e268e33cb7d3a2e49faf2afe57b0f648bae4c8dd0007
C7119 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\scope_p.py | 4176d5ee0b9df471fc5c53ab08414e67c7becec312465e5bab76e57fcd7ce5cb
C7120 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\scope_p.txt | ef3c743405f1067e502868ef818768762c45c2747de90cd73fc318be1e6e9336
C7121 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\scope_p_rc.txt | 06a55598b1d36210fcb170b71e598deb9ce49b99061435fb0ff63fac232a06ba
C7122 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\pc_capability.py | a4741790b05b35b8803db654c0702239ca30d5ae0fb2451eabb8d4e9c299193a
C7123 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\pc_cap.txt | b403690fa5830044c09b3283a20c9e8f66560bbc424ca3a53dbb956381c10066
C7124 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\pc_cap_rc.txt | 57b26999fba1b909f06aef1847b47bf13d175b77d4146e7ef5b88cbc617c32da
C7125 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\HANDOFF_CGDEV29O_ENV01_r3.md | 4286154174a7fcc4ba986dfd0dd5c1367499ca534ac0533e563b6eef651aaa10
C7126 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\CLAIMS_HANDOFF_CGDEV29O_ENV01_r3.txt | be49b5fecd2836a90c9577e04c1a18b52b14af287607b93591f9a7888f01f31b
C7127 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\gate_env_p.txt | 6033e7379e20146eb59897302637ba4a17f318c2aef59bed6beef69586af1502
C7128 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\scan_p.py | 03f624701c3d24bf3b356a87741389356f00b7502191fb864447902509cdf07f
C7129 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\commands_p.json | e5de12709afcc4198d43c70e74db781458f7b48c788c8bd9cf2821e6e1e30470
C7130 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\scan_p.txt | 68da1bec23f17b3f8a0c7ed84f50dc72f0fbd17f9d4252cdcf395b55e65a4496
C7131 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\scan_p_rc.txt | c3f79af79bcb6a9b9134869a6943aeb69d1f491a4dc27ec5cae6cde88b932e4e
C7132 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\records\premises_p.tsv | c5b076933417e9bfe1208a00eaa17572430cc5a3a08fc93af1c804f39202ef80
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗职责边界、未验证部分与审查建议。
```
