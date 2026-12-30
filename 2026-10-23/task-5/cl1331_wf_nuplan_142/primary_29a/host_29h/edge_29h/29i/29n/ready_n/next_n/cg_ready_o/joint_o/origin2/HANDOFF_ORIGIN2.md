# Wayformer nuPlan 开发 CG(F0) 三票来源端和交源约定 [C6819][C6838]
Tier 1 - 仅交本机来源时序实现、虚构材料验收和单入口调用约定 [C6389][C6391][C6819][C6838]。
Action: none
台北 2026-12-29 15:08。**补充分析，非登记终点。** 原保管人见[真实接入所需方法](CONTRACT_ORIGIN.md)，独立岗见[单入口对接](../junction_o/PORT_TO_ORDER2.md)。本次没有现场或实物操作 [C6830][C6842][C6846]。

## 0　第零步与逆核 [C6822][C6843]
原时序单与本轮单入口单分别核对正文、相邻旁证、填时摘要和末行 RESULT: PASS，均相合。前者 28 项、后者 27 项，均零标记。原分工、两技能第七版和纪律全文沿用。独立岗三票原交件、前一单和相邻回执相合。三份源端程序及草案与本次所指定的版本相合 [C13][C27][C1800][C4038][C6818][C6819][C6822][C6837][C6838][C6839][C6840][C6841][C6726][C6843][C6978][C6979]。
原草案与独立岗均有退出调用，二者并用会重复。按本次第一项明确停用草案中的 child_exit 接法，保留原字节。未见与本轮处置理由相反的普通证据。既有环境原口只作当时勘验，不能证明当次保管、实权或隔离。保护拒件不复取，既有勘验文证单独留原状态 [C6245][C6624][C6633][C6634][C6637][C6638][C6821][C6825][C6710][C6728][C6838][C6842][N01]。

## 1　来源和缺项 [C6830]
原 C6181 第 223 至 232 行和原账程序定来源。C6411 的 EXPECTED 与 C6402 原表只解常量和逐颗对应。三颗共用六项与七件特征成员，另各有独立的检查点、账首、索引。程序与软件核对依据沿原件。旧桌面保管记录不能转成本次的原域持有权 [C6181][C6182][C6185][C6402][C6404][C6407][C6410][C6411][C6444][C6508][C6513][C6527][C6644][C6830]。
原 241 开发准入和组表来源见 C6181 第 251 至 271 行及 C6512 第 56 至 77 行。原登记持有人尚须提供当前解锁与独占凭据。原开发持有人须交同一只读流、核过的原组表与逐键不透明映射、限读句柄。底层只选前 30 帧 XY 和有效位。独立方另证实际流、尝试和完成、关闭和原始账。三颗成功预算各一次整件核验、各 2915 次取窗，合计 8745 次，去重 2915 窗。未实际读取开发源 [C6245][C6389][C6391][C6392][C6426][C6472][C6512][C6630][C6654][C6800][C6801][C6802][C6803][C6830][N01]。

## 2　实际交接约定 [C6823][C6842]
原保管服务独立核全部软件、来源与防护，按批预记并独核原始授权与占用。06、07、08 各自先在受托内存完成一次无标签捕获。逐颗见证与整批独立核准后，才首次构造三份完整绑定。授权与占用不依赖最终绑定，实际无循环和事件先后须由双方原账证明。三份原始三元组经核颗号、issue、凭证和 accept(plan) 后，监督只收按序的三份绑定原字节。快照由原域保管，父进程不持有 [C6343][C6444][C6470][C6644][C6819][C6823][C6824][C6830][C6726][C6728][C6730]。
每颗另令须核前序首锁、撤读、真退、两账、归档与核收。当前回调 receive_one(seed,entry) 先独核原占用、实际进程和专用端点。target 未含 entry，必须由受托端关联同一份独立放行，不能仅凭进程号接受。子端只取 child_o.receive_one，再以 access2 的 holder_o.bind 返回同一个 Port。唯一退出从 order2.worker 到 custody2.worker 再到 joint_o.worker_exit。原十一项先核、八项持久化不变。独立接合验收归 CL812。未交实际隔离端点、原始两方历史及首锁归档能力，禁止以再取源或合并角色补足 [C6473][C6552][C6554][C6627][C6631][C6654][C6710][C6728][C6730][C6800][C6823][C6824][C6825][C6838][C6842][N01]。

## 3　验收计划、首跑和例外 [C6820][C6827]
[脚本](test_origin.py) SHA-256 9ea3d44169eaddcfaeeeeb911e1c7a6e15329e9e6e603fbd71458d53e4e12380，[冻结计划](PLAN_ORIGIN.tsv) 31f915c87fb124150bb6d7e01a2eeb0d31432b92547125847e76c84d3c2333c5，逐行列性质、来源、通过例和单项拒例，首跑前后相同。只在本岗纯造例核至交付 Port 的边界。原核账、环境与独立监督不复跑 [C6531][C6820][C6826][C6827][C6828][C6829]。
两窗手例先行。虚构源以无替换候选的结构覆盖每颗 2915 个键，每颗共用同一份本颗虚构分片内容。十件共享原字节另逐代核证，每颗两件专属，16 件只取一次。分片接口合计 8745 次，交接后未增加。三份绑定均通过原结构校验。每颗 14 帧，核同一 Port，43 次预期拒绝，脚本退出 0。未测新监督接合、进程隔离、真实通道、正式拟合或评分。原始[合成观察](records/test_origin.txt)和[退出记录](records/test_origin_rc.txt)并列 [C6343][C6644][C6654][C6823][C6824][C6825][C6826][C6828][C6829][N01]。
E 条单列。草稿编辑表达式的替换项误多一对引号，解析失败时尚未写入验收脚本。原式、[首次输出](records/draft_edit_first.txt)、[原值诊断](records/draft_edit_raw.json)、[差异与原因](records/draft_edit_resolution.diff)、另版与唯一更正结果均保留。未改程序、比较或预期，验收仅执行一次 [C6831][C6832][C6833][C6834][C6835][C6836][C6845][C6846]。

## 4　前提与破坏性命令扫描 [C6844][C6848]
[逐件用途](records/premises.tsv)及[本会话命令底单](records/commands.json)随附。限本项 27 条本机命令、17 个增建文件及四件本岗程序的直接调用。所列危险命令或未说明写入为零。动态编译只载钉住的普通模块。旧环境记录只作本机历史对照。无新增服务器读数、跨任务检索或目录缺件主张。命令扫描原样见[原输出](records/scan_origin.txt)和[退码](records/scan_origin_rc.txt)。扫描器自身、工具库、交接整理、原门按设计核件及摘要回读不递归自扫 [C6405][C6826][C6844][C6845][C6846][C6847][C6848][N01]。

SUPERSEDED-OK CLAIMS_CG_DEV_SOURCE_ORDER_29O.txt 三票时序原派单通过回执 [C6818]。
SUPERSEDED-OK CG_DEV_SOURCE_ORDER_29O.md 只办共同条款和来源端第二项 [C6819]。
SUPERSEDED-OK OWNER_1308_20261226.txt 原统筹职责 [C13]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 两技能版次 [C27]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 核对纪律全文 [C1800]。
SUPERSEDED-OK owner_primary29h.json 原岗分工沿用 [C4038]。
SUPERSEDED-OK worker.py 原开发游标调用位置 [C6181]。
SUPERSEDED-OK inputs.py 原无标签投影与菜单规则 [C6182]。
SUPERSEDED-OK WF241_RECEIPT_r2.md 原三颗开发终收仅作历史定位 [C6185]。
SUPERSEDED-OK CLAIMS_HANDOFF_WF_CG_DEV_29N.txt 旧拒仅证尚未核过 [C6245]。
SUPERSEDED-OK cg_single.py 唯一单臂拟合程序 [C6343]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 本次批准精准对应第三版 [C6389]。
SUPERSEDED-OK owner_CG_real_29o.json 本次条件批准原答 [C6391]。
SUPERSEDED-OK CG_DEV_PREP_AFTER_DECISION_29O.md 早期开发工程接入范围 [C6392]。
SUPERSEDED-OK origin_ready.py 原身份常量解析和源摘要 [C6444]。
SUPERSEDED-OK cg_supervisor_o.py 监督三票及共同编码 [C6470]。
SUPERSEDED-OK PORT_READY.md 原读取接口说明 [C6472]。
SUPERSEDED-OK launch_ready.py 原程序准备和候选入口 [C6473]。
SUPERSEDED-OK HANDOFF_CG_JOINT_29O.md 原监督交接范围 [C6552]。
SUPERSEDED-OK joint_o.py 只保留此处实际子端退出 [C6554]。
SUPERSEDED-OK CG_DEV_ENV_ONCE_29O_r4.md 既有观察单限一次环境核对 [C6624]。
SUPERSEDED-OK PRIMARY_PREP_LIVE_LINKS_29O.md 此前工程分工 [C6627]。
SUPERSEDED-OK PORT_JOINT_O.md 旧说明只沿限读和角色，取账以十一项为准 [C6800] [C6630]。
SUPERSEDED-OK CG_DEV_JOURNAL_JOIN_29O.md 取账字段修订单 [C6631]。
SUPERSEDED-OK meta.json 原观察元记录仅供历史定位 [C6633]。
SUPERSEDED-OK stdout.txt 原观察标准输出只作时点依据 [C6634]。
SUPERSEDED-OK check_env_12849.py 原统筹独核程序不重跑 [C6637]。
SUPERSEDED-OK check_env_12849.txt 独核环境原输出与对应程序并列 [C6637] [C6638]。
SUPERSEDED-OK native_s0.py 本版原域无标签提取 [C6644]。
SUPERSEDED-OK holder_o.py 装载 access2 同一模块，旧八项不采用 [C6800] [C6654]。
SUPERSEDED-OK SCOPE.tsv 验收边界首记 [C6820]。
SUPERSEDED-OK INTERFACE_ORIGIN.md 草案仅供溯源，子端接法按本次定稿 [C6842] [C6821]。
SUPERSEDED-OK zero.txt 原时序派单和首检原值 [C6822]。
SUPERSEDED-OK source_batch.py 三份先证后核的来源保管人接口 [C6823]。
SUPERSEDED-OK transfer_o.py 本颗原字节格式 [C6824]。
SUPERSEDED-OK child_o.py 只取 receive_one，不调并列退出 [C6825]。
SUPERSEDED-OK sign.json 原软件表位置 [C6508]。
SUPERSEDED-OK common.py 开发登记守卫 [C6512]。
SUPERSEDED-OK ledger.py 原开发账接口 [C6513]。
SUPERSEDED-OK REVIEW.tsv 旧开发三颗逐行对应 [C6402]。
SUPERSEDED-OK gate_all.py 原委托回执程序 [C6405]。
SUPERSEDED-OK project.py 普通来源对应原表 [C6407]。
SUPERSEDED-OK sources.txt 原普通源码清单 [C6410]。
SUPERSEDED-OK realbind.py 只解析固定来源声明 [C6411]。
SUPERSEDED-OK projection_ready.py 本岗投影 [C6425]。
SUPERSEDED-OK reader_ready.py 本岗读取器接点 [C6426]。
SUPERSEDED-OK basis_pc.txt 旧机软件基线原核对记录 [C6527]。
SUPERSEDED-OK exercise_holder.py 首版本机装载方式只读不复跑 [C6531]。
SUPERSEDED-OK REQUEST_WF241_CUDA.md 旧申请界限 [C6404]。
SUPERSEDED-OK HANDOFF_PORT_ACCESS2.md 十一项见证接法 [C6800]。
SUPERSEDED-OK CLAIMS_HANDOFF_PORT_ACCESS2.txt 十一项交接回执 [C6801]。
SUPERSEDED-OK HANDOFF_CG_HOLDER_O.md 原保管端接合交件，取账以十一项为准 [C6800] [C6802]。
SUPERSEDED-OK CLAIMS_HANDOFF_CG_HOLDER_O.txt 原保管交接旁证 [C6803]。
SUPERSEDED-OK test_origin.py 本次来源端专验程序 [C6826]。
SUPERSEDED-OK PLAN_ORIGIN.tsv 本次首次运行前冻结的验收计划 [C6827]。
SUPERSEDED-OK test_origin.txt 原合成控制台输出，与同次退出互补 [C6829] [C6828]。
SUPERSEDED-OK test_origin_rc.txt 原合成外退及摘要 [C6829]。
SUPERSEDED-OK CONTRACT_ORIGIN.md 本岗三票来源和实需凭证 [C6830]。
SUPERSEDED-OK draft_edit_original.txt 草稿编辑表达式原文 [C6831]。
SUPERSEDED-OK draft_edit_first.txt 草稿编辑首次解析错误记录 [C6832]。
SUPERSEDED-OK draft_edit_raw.json 仅原值诊断内容 [C6833]。
SUPERSEDED-OK draft_edit_resolution.diff 仅草稿编辑的原因和差异 [C6834]。
SUPERSEDED-OK draft_edit_fixed.txt 草稿表达式一次修正 [C6835]。
SUPERSEDED-OK draft_edit_second.txt 修正后同一编辑动作的结果 [C6836]。
SUPERSEDED-OK CLAIMS_PRIMARY_LANDING_PORT_29O.txt 新交界派单相邻旁证 [C6837]。
SUPERSEDED-OK PRIMARY_LANDING_PORT_29O.md 原岗只确认第一项的交源约定 [C6838]。
SUPERSEDED-OK CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt 上单独立方职责确认旁证 [C6839]。
SUPERSEDED-OK PRIMARY_HANDOFF_BOUNDARIES_29O.md 上单分工和保护边界 [C6840]。
SUPERSEDED-OK CLAIMS_HANDOFF_CG_ORDER2.txt 独立监督三票交接回执 [C6841]。
SUPERSEDED-OK HANDOFF_CG_ORDER2.md 独立方本次三票交接全文 [C6726]。
SUPERSEDED-OK order2.py 独立监督唯一外层入口 [C6728]。
SUPERSEDED-OK PORT_ORDER2.txt 原核时序和交接签名 [C6730]。
SUPERSEDED-OK custody2.py 独立岗单出口调用位置 [C6710]。
SUPERSEDED-OK PORT_TO_ORDER2.md 现行交给独立方的源端接法，取代草案并列退出写法 [C6821] [C6842]。
SUPERSEDED-OK zero_landing.txt 交界派单原值及当前版本摘要 [C6843]。
SUPERSEDED-OK scan_origin.py 原岗本机命令与源码扫描脚本 [C6844]。
SUPERSEDED-OK commands.json 本次会话调用的命令底单 [C6845]。
SUPERSEDED-OK scan_origin.txt 本次扫描输出与外退并列 [C6847] [C6846]。
SUPERSEDED-OK scan_origin_rc.txt 扫描外退和摘要 [C6847]。
SUPERSEDED-OK premises.tsv 本次前提和用途明细 [C6848]。

```claims
C6818 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CG_DEV_SOURCE_ORDER_29O.txt | a874d62b8f46aa51a927f1c28e835ef7fbead9516950dc4ef74a5a918d256bf8
C6819 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_SOURCE_ORDER_29O.md | ba8a9efdb53f55c45d7f5d88a6fe45aad05c4d59e4b8a371c1ae79e207090988
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6181 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C6182 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C6185 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C6245 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\CLAIMS_HANDOFF_WF_CG_DEV_29N.txt | 4630df4ad35ec7815301ba1f71376a069b357eb4cf8813f90230753b2d70e40d
C6343 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\cg_single.py | 7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6
C6389 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C6391 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C6392 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_PREP_AFTER_DECISION_29O.md | bb1cd75d1f713700acc92fcbd15bbfad0d10fc0116d24a8a607e86f068305833
C6444 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C6470 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C6472 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\PORT_READY.md | 7d25bad04fd1e2730c98405872277ebcfeea556f13f7f95938ec6a832d90a1d5
C6473 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\launch_ready.py | 391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e
C6552 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\HANDOFF_CG_JOINT_29O.md | 045352bb7cff2fcbd2b7068070868c2ca0ffd9a526bfd2aadccc83d99e6e68a8
C6554 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C6624 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_ENV_ONCE_29O_r4.md | b26f6ee319734dfcc19023b23a02346df6cd9422f547c8ebbc5e8f7ed46f9330
C6627 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d
C6630 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\PORT_JOINT_O.md | ccd767276a81b19602d633fe224529cbddf1fc76985e9608fcfb5facea746f59
C6631 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_JOURNAL_JOIN_29O.md | 6ad74ad5ae4f1d1db8cd37c671e12a6b6aa87b0e2901d76f41c0c6fe1cd6506f
C6633 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12849_10.4.42.241\meta.json | 08d68d4687a7712ff5f71562597bb9dcc247a746e7eeca7e424b16b61858936c
C6634 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12849_10.4.42.241\stdout.txt | a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47
C6637 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_env_12849.py | 1ce31004d86eb83036430f08f6cbca6ee597b743a680f6c7f753a40bef1d9df9
C6638 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_env_12849.txt | 7b0bee5861fe50e06c6e1daa572f68e4fbe9b03863c803cce2281b4585fd7461
C6644 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\native_s0.py | a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094
C6654 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C6820 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\SCOPE.tsv | 98f058ff183e66ba8ee9087c1b077fac8ee8a7e24d57caaa709fbeeebca449a1
C6821 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\INTERFACE_ORIGIN.md | 5765f98ac5ab07b1f450e26e6a25a802aace4b495b78282fb8e912690ff9bdf6
C6822 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\zero.txt | 24664dfefc652f82982ee763633126900ff90267442d4b95ed41bc3b4417bdbf
C6823 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\source_batch.py | 11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60
C6824 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C6825 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\child_o.py | 3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29
C6508 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\sign.json | 9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9
C6512 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C6513 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\wfledger\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C6402 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C6405 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C6407 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\project.py | c0baa99343468fad7086dd5bc248d2720fcfa4233864960313f0bd5554913e8c
C6410 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\sources.txt | 592fd193d3c3d0641730f4c6c05595197d09d93b44ac251cecff520ca29f6775
C6411 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\cl449\realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C6425 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\projection_ready.py | fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49
C6426 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C6527 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\records\basis_pc.txt | ca52671d661d64cfecc0105b9b0e45f69ac53a024eae8e880ce06fc1b0f1ef21
C6531 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\exercise_holder.py | 40c7e8f8523269d47ad5cfba1fec72d913539f8177d19148fe227b97031d6613
C6404 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C6800 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\HANDOFF_PORT_ACCESS2.md | 59e90265967c9699161ea97a292ee322ba28261a0a6fb94d147892fc88c84356
C6801 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\CLAIMS_HANDOFF_PORT_ACCESS2.txt | 2b8eceb59702ebca536a5b5ac4a685b2ad60c71576417266131fea645423993e
C6802 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\HANDOFF_CG_HOLDER_O.md | a7a286604784cb2d693f8b4f260969f8b184d1f679936ec0d6d5ffaeb6a85cb5
C6803 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\CLAIMS_HANDOFF_CG_HOLDER_O.txt | 80e289cd8d45ce2d18d0dcfcce50a056201f9ea4911adfc9631ff7187c16556f
C6826 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\test_origin.py | 9ea3d44169eaddcfaeeeeb911e1c7a6e15329e9e6e603fbd71458d53e4e12380
C6827 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\PLAN_ORIGIN.tsv | 31f915c87fb124150bb6d7e01a2eeb0d31432b92547125847e76c84d3c2333c5
C6828 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\test_origin.txt | e0037197725fc4c5619751936137b19fddab354e6eb0e7b3021d735b34957bfc
C6829 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\test_origin_rc.txt | f44f6de5a9ceeba3c2b1c9fb432db57685439b9bbbfc41af33e6173b8905d325
C6830 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\CONTRACT_ORIGIN.md | d2c2c9a79c56cdc0e6ae835e60f09870c6067912909d2d20a8f82f532efa0e7d
C6831 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\draft_edit_original.txt | 6a49b3fa3ad008f869e64bb6962e32bf6fb428c63d2cfdb2c9b204cc30f45e00
C6832 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\draft_edit_first.txt | 0c6a793b6b6e675d3909cf941a857777fd0ffc265d1bc97743a338b67280d0bb
C6833 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\draft_edit_raw.json | efc775638e115d7a0d54e4b80cce4aee47e4166865f4ae840fc598f03c976d9c
C6834 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\draft_edit_resolution.diff | 1c2fee39465f64b6e861be9a218172e7ba2ecea0efa3e69fcc74089526769501
C6835 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\draft_edit_fixed.txt | 624037fc77795a4019b7fc6ca18334b943fba5133e80d0068403776cf9fa5cff
C6836 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\draft_edit_second.txt | 295de1d7d0f854814cae07225a6bb4906675fd828a8ef737d6847eedd59c0ecf
C6837 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_LANDING_PORT_29O.txt | 47c183e670a46a58fadd64a25cf0156cd554f4673e1ffa50b6c4a026749384ad
C6838 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_LANDING_PORT_29O.md | e05909e8759366dbe0ce07905695242b4da26950921ca11a80ec93a71226db6f
C6839 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C6840 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C6841 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\CLAIMS_HANDOFF_CG_ORDER2.txt | 397fbc00ebcdf4bd73f2df23b01def639e1c15a1eee96d19794ace15f70f39e7
C6726 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\HANDOFF_CG_ORDER2.md | f9ef3aea457c0b5660bc361ebd2304184e9544c94a536be546159f86827526c6
C6728 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C6730 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\PORT_ORDER2.txt | 61cb3a52fb2c8c482d9e25db7eef3204ed8b1919466351f1048b45425d6cb77b
C6710 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\ready2\custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C6842 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\junction_o\PORT_TO_ORDER2.md | bbead285bd32abc50733d833849fdb4d1119cb2cc896e5bbfbedf9316ff9e7d9
C6843 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\junction_o\records\zero_landing.txt | 3964dafbb8df53f712c474ffffd5a3ca366d8db7704fc21823a6fe24a248d68e
C6844 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\scan_origin.py | 7064232518509f01f4dad99bcb9783352882a4db328909ab6e70917c34a1cac4
C6845 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\commands.json | 1e7e86eb4148b72b40dbd9975446cc72b8e9a9ae1be750babac465c24f629482
C6846 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\scan_origin.txt | edd12a56956c4c4de131422f9e456180c603138b30f68b042a6d4d6770ad5b6d
C6847 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\scan_origin_rc.txt | 5a00b19f7c9452442a815482330410f364e6e7c52061b9aa6e751df5c7cf1979
C6848 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\records\premises.tsv | 2f9c9cb1f1ccb9ec398fd9d5052fefec2a48f3417d5b06344fb162377076281b
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗职责边界、未验证部分与审查建议。
```
