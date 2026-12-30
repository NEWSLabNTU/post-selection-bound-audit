# 首颗 worker 字节与两颗受托入口交接 [C860][C1134][C1192]
Tier 1 - 实际启动依赖独立审核与逐次授权，本件只交本机软件 [C860][C1134][C9050]。
Action: none

## 0　接令依据与判断 [C860][C861][C1134][C1135]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。依核对纪律先核两单原回执存在、末行、原件与填后摘要。原版本岗负责同进程来源与入口，原环境岗执行，统筹独核。原工单及角色交接未提供签发权，本次补件不改变原分工、未核的历史或既有停点 [C7012][C1171][C1172][C1186][C1187][C1166][C1167][C1168][C8480][C9050][C9051]。
统筹原证第 4、7 行对应 #12887，台北 2026-12-30 12:01:47 至 12:01:48，退出零。沿其软件核准，Python 采用 APPROVED_SAME_BUILD_LOCK，投影 8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c，h5py 角色 6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700。原核对覆盖二十五项库装载；正式入口仍区分必需项、实际装载和只定位项。未把软件进程当作正式进程，也未从其他号推断本号。本岗只取行政文证和普通程序，未复读现场日志。对本次软件采纳、限定接入与独立保管的理由未见相反原证 [C1169][C1170][C1173][C1174][C1122][C884][C894][C1197]。

## 1　首颗的可用程序与装载来源 [C1192][C1198]
1. 先取同目录 SOURCE_06_G.json，摘要 e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8。组装器 worker06_g.py 摘要 4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef。提供 fetch(relative_name)，按 T5 相对文件名返回原 bytes。worker06_g.sources(fetch) 只读 FIXED 点名软件并逐一比摘要，固定首颗原控制、目录、模块、解释器和原入口。模板内层摘要只是未填字符串的身份，实际 worker_sha256 仍为空。现有交接未给本笔完整发行参数，不使用模板、生成器或探针摘要占位 [C1192][C1197][C1198][C994][C996][C3322]。
2. 受托方调用 v = worker06_g.freeze(fetch, issue=issue, request_sha256=request_sha256, keeper06=keeper_bytes, keeper_pin=keeper_pin, reviewed_runtime=reviewed_runtime)。issue 为首笔独立新标识，request_sha256 为最终请求原字节经独核的摘要。keeper_bytes 取环境原岗实际 keeper06.py 字节，keeper_pin 必须由其独立审核方给定，不能取保管行政记录摘要替代。reviewed_runtime 取已审首颗 DEPLOY_06_G.json 内的 runtime 对象，不传整个部署表或 env_pin。还须原持有人实核来源与未耗，调用者填入的摘要本身不证明身份 [C1192][C1182][C281][C994][C5046][C9050][C3323]。
3. 先按原首颗 spec_template 编码，核同版运行表，填 issue 与 request。规范 JSON 键排序、紧凑分隔并保留末尾换行。以规格实字节求摘要再填原 worker_template，三处请求、两处规格、各一处发行标识与保管程序摘要。取 v['spec_bytes']、v['worker_bytes']、v['probe_bytes'] 和对应摘要。统筹自持原件后调 worker06_g.compare(fetch, worker_bytes=worker_bytes, spec_bytes=spec_bytes, expected_worker_sha256=issued_worker_pin, **approved)，approved 为上述五个关键字实参。逐字、逐摘要核回。实值应在独立签发记录 issued.worker 中绑定，勿将结果反嵌入保管程序造成循环。本机只执行 sources 支路，未给参数造值，未运行实笔 freeze 或 compare，返回结构不授予权限 [C1192][C1193][C1197][C1188][C1189][C3202][C3206][C3220][C3221][C994][C996]。
4. 原探针由 outer.in 内 UNISSUED_ADAPTER 还原，和 witness.py 加原拼接尾段逐字相同。PROBE_06_G.in 摘要 d09a3a305a915f6a93e9040b8333e1060e41e9351fb445932b3ba176e8082092。原规格已接运行表，SPEC_06_G.in 摘要 9a95eafd51d98b9dd156e01fad515bfc6f1a871835149fad3fdcec9351400b24，仍留两处该笔专用输入。原记录第 25 行是同目录独立散件定位未命中，原绑定明确使用容器，未把散件列作必备原件。保留原定位及本会话出处，未在别处搜索同名件 [C1189][C1190][C1191][C6011][C3201][C3202][C3205][C3206][C3322][C1197][C1199][C1200]。
5. 同次原入口内，短进程核同请求、同父进程、清单和二十四件原字节，实取解释器与两个库，其他模块按查找来源登记。link06_b.bind 核 worker.sh、start.spec.json、attempt/START.json 实字节及授权记录。进入原解释器后，runtime_706 和 before_06_b 核主模块、已执行代码和原库对象，补充表由 keep_companion 留存。共用九件按本次 site 验，逐项区分仅定位与真实装载。attempt/ENTRY.json 独占写回并经 confirm 后才给原参数。这些实证由原岗在正式同次进程内取得，本件没有正式启动或入口回执 [C3201][C994][C992][C884][C870][C1198][C9050]。

## 2　两颗接合及除本人逐笔许可外的前件 [C1175][C1185]
- F3_LINK_G.json 摘要 962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897。各自调 feed_g.parts(step, fetch)，fetch 同上。返回 inputs、documents、proof、prior、release、installation、draft、deployment_bytes 和 env_pin。已接解释器、数值库、轮包与门源码及独立软件投影。原包与发行表分传，旧文档只取授权的软件角色。按本颗索引核相应原入口与软件，不能跨颗交换 [C1175][C1180][C1185][C8476][C4416][C1024][C7936][C7937][C952][C1154][C1155]。
- 06 用 01_s06_f3 的 link06_b.py、WORKER_06B.in.json 与首颗原底稿。IMPORT_06_G.in.json 和 DEPLOY_06_G.json 分别是待签投影和部署候选。首笔仍须原保管岗核独占日志与初始核销、原主备身份和已批准引用，持有真实请求及本笔独立号。无须等待后颗 [C994][C996][C879][C881][C882][C1181][C1182][C916][C281][C5046][C9050]。
- 07 用 03_s07_f3 的 link07_b.py、WORKER_07B.in.json、IMPORT_07_G.in.json 和 DEPLOY_07_G.json。还须 01_s06_f3 及 02_s06_score 原核销与保管端 lineage07 原子保留，逐笔递增、六类身份不复用。各自评分仍以本颗判定合格及原核销为前件，不提前发令 [C995][C997][C888][C890][C892][C894][C1183][C1184][C870][C916][C9050]。
- 两颗现有软件单均余 documents.deployment、documents.imports、documents.wayformer。部署候选需独核，须给已审核的部署与导入原文和独立 reference。原对照只要实际同口径 Wayformer 环境主机及三个版本的独立依据，用于比较，不要求相等。解释器锁不兼任对照。持有人按该笔 attempt 独核九件及审查原文，用 route_7.site(sw, package, three, installed, installed_pin, reviewed, review_pin, step=step, attempt=token)，独立给 site_pin。原保管程序仍负责 checkout、software、keep_companion、confirm，后颗另需 lineage07。旧静态交还不重办 [C1180][C881][C890][C870][C952][C884][C894][C994][C995][C9050][C9051]。
- 可并入原准同次的前置检查为资源与双卷余量、日志未占、无冲突和独立号未耗。实际组装时沿两颗原门核 S03 两列匹配封装、原场景八十一个绝对时刻和窗口摘要，未核不能预判。无须为此另加探针或预开实物。辅助格调用及缺项仍以独立件为准，不混接本单 [C916][C5046][C1007][C992][C993][C7936][C1159][C1160][C1161]。

## 3　验收计划、前提文件和命令扫描 [C7012][C1177][C1194]
- 接合计划 f3ab9ed2fc656496708bfed77c0017615e9102c88474cfb0eb0f5b21c3958ed5，检查程序 a842cd81b36fe0290ee2a4dc47a5fb2da6849016ea436106e03269eb496ea1d0。实跑退出零，原记录第 79、109 行列余项，第 86、116 行列两颗已核软件，合计一百四十三行观察及预期。发行原文、底稿、草稿还原、绑定和写出均按原计划，未验实权 [C1176][C1177][C1178][C1179][C1180][C1202][C1203]。
- 首颗来源计划 06c5d37dc3129e3e3466350ee4f2878ae4c073e1144a90de88ce281b80b5b5e8，检查程序 8d2c21cf34717fbd7063e300b01b94db7fc857f21d7a24b8f38e636c36f0f325。实跑退出零，原记录第 98、99 行为模板、运行表和原入口、探针出处，合计一百一十三行观察及预期。两次脚本及计划摘要前后不变，计数按比较记录行，未重复既有测试、另加演练或接业务 [C1193][C1194][C1195][C1196][C1197][C1202][C1203]。
- 本会话 Codex 首段第 1 至 44 项扫描用原附件。续段第 45 至 125 项用 events_fg.json 的展开命令，trace_fg.py 原样输出 trace_fg.txt，premises_fg.tsv 按前提、背景、工具逐行对应本件各节，共一百五十五条路径。十处命中均为本机新记录 Tee-Object。首个原生标识过滤仅查 function_call，计零；ids_fg.py 另列本会话两类调用标识，范围为原记录第 48677 至 49433 行，共一百零三条。两种统计不相加。本岗未发服务器命令，没有本岗 SSH 记录或读时。上文引用时间只取统筹交还 [C1162][C1163][C1164][C1165][C1201][C1202][C1203][C1204][C1205][C1206][C1169]。
- 扫描末段手补为第 126 项起保存两份扫描程序、操作表、相应摘要和原始输出，读取扫描命中、组装器和接收器文本，写本交接，核摘要并调用既有文证门写相邻凭据与本机记录。已绑定工具按自身设计只读所列软件和文证，未追踪系统库与门内解析。无本机应交未写文件，未签发项仍由原岗保管。旧件和原停点不改 [C05][C1117][C1175][C1192][C1201][C1202][C1203][C1204][C1205][C1206]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK prepare.py 原填值顺序，实际字节沿本次锁 [C281]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 本岗原分工 [C860]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 原分工回执 [C861]。
SUPERSEDED-OK route_7.py 原现场映射及前序核对 [C870]。
SUPERSEDED-OK BASE_706.in.json 首颗的原固定底稿 [C879]。
SUPERSEDED-OK current_706.py 首颗原字段定义 [C881]。
SUPERSEDED-OK release_706.py 首颗原发行核对 [C882]。
SUPERSEDED-OK runtime_706.py 首颗装载约束 [C884]。
SUPERSEDED-OK BASE_707.in.json 另一颗原固定底稿 [C888]。
SUPERSEDED-OK current_707.py 另一颗原字段定义 [C890]。
SUPERSEDED-OK release_707.py 另一颗原发行核对 [C892]。
SUPERSEDED-OK runtime_707.py 第二颗装载约束 [C894]。
SUPERSEDED-OK desk.py 逐步核销规则 [C916]。
SUPERSEDED-OK STATIC1_12874.json 仅本号回核的安装引用 [C952]。
SUPERSEDED-OK before_06_b.py 首颗独立候选 [C992]。
SUPERSEDED-OK before_07_b.py 另一颗独立候选 [C993]。
SUPERSEDED-OK link06_b.py 首颗未发接点 [C994]。
SUPERSEDED-OK link07_b.py 另一颗未发接点 [C995]。
SUPERSEDED-OK WORKER_06B.in.json 首颗空授权模板 [C996]。
SUPERSEDED-OK WORKER_07B.in.json 另一颗空授权模板 [C997]。
SUPERSEDED-OK HANDOFF_PREOPEN_30B.md 同次生产入口边界 [C1007]。
SUPERSEDED-OK official.whl 发布原字节，仅按摘要绑定不加载 [C1024]。
SUPERSEDED-OK ticket_f.py 原文证门调用器原字节另存 [C1117]。
SUPERSEDED-OK H5PY_F.in.json 采用已审发行映射独立导出的同字节投影 [C1122]。
SUPERSEDED-OK P06_LOAD_30G.md 本单固定第三十批的命令与范围，执行交环境原岗 [C1134]。
SUPERSEDED-OK CLAIMS_P06_LOAD_30G.txt 本单原回执 [C1135]。
SUPERSEDED-OK IMPORT_706_H5.in.json 首颗原模板的同源增量，未签发 [C1154]。
SUPERSEDED-OK IMPORT_707_H5.in.json 后颗原模板的同源增量，未签发 [C1155]。
SUPERSEDED-OK REQUEST_MT_A04_30G.md 本岗独立的辅助调用说明，权限与主线隔离 [C1159]。
SUPERSEDED-OK CLAIMS_REQUEST_MT_A04_30G.txt 本岗独立辅助交接回执 [C1160]。
SUPERSEDED-OK mt_gate30g.txt 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1161]。
SUPERSEDED-OK trace_30g.py 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1162]。
SUPERSEDED-OK calls_30g.json 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1163]。
SUPERSEDED-OK trace_30g.txt 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1164]。
SUPERSEDED-OK premises_30g.tsv 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1165]。
SUPERSEDED-OK HANDOFF_ROLE_30G.md 前段交接及角色范围 [C1166]。
SUPERSEDED-OK CLAIMS_HANDOFF_ROLE_30G.txt 前段交接原门回执 [C1167]。
SUPERSEDED-OK gate_role30g.txt 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1168]。
SUPERSEDED-OK live_30g.txt 仅取统筹软件裁定原证 [C1169]。
SUPERSEDED-OK live_30g.py 仅据统筹原程序定位普通软件，不执行 [C1170]。
SUPERSEDED-OK carry30g.py 本机接续依据核对 [C1171]。
SUPERSEDED-OK carry30g.txt 接续依据核对原证 [C1172]。
SUPERSEDED-OK PYTHON_30G.json 本次统筹采纳的解释器投影 [C1173]。
SUPERSEDED-OK CONTACT_30G.json 环境岗同版锁原身份 [C1174]。
SUPERSEDED-OK feed_g.py 受托方接收已定软件字节 [C1175]。
SUPERSEDED-OK bind_f3_g.py 本次增量核定程序 [C1176]。
SUPERSEDED-OK PLAN_F3_G.md 本次软件接合计划 [C1177]。
SUPERSEDED-OK CLAIMS_PLAN_F3_G.txt 本次软件接合回执 [C1178]。
SUPERSEDED-OK plan_fg.txt 原门输出 [C1179]。
SUPERSEDED-OK bind_f3_g.txt 本次接合原输出 [C1180]。
SUPERSEDED-OK IMPORT_06_G.in.json 新首颗未签投影 [C1181]。
SUPERSEDED-OK DEPLOY_06_G.json 首颗部署内容，供独核 [C1182]。
SUPERSEDED-OK IMPORT_07_G.in.json 后颗未签投影 [C1183]。
SUPERSEDED-OK DEPLOY_07_G.json 后颗部署内容，供独核 [C1184]。
SUPERSEDED-OK F3_LINK_G.json 已接合的两个独立入口 [C1185]。
SUPERSEDED-OK worker_basis_g.py 原始入口复核 [C1186]。
SUPERSEDED-OK worker_basis.txt 原始入口核对输出 [C1187]。
SUPERSEDED-OK slot06_g.py 原模板来源定位 [C1188]。
SUPERSEDED-OK slot06_g.txt 未签模板的确切需求 [C1189]。
SUPERSEDED-OK trace_probe.py 仅本会话源定位 [C1190]。
SUPERSEDED-OK trace_probe.txt 本会话原程序定位输出 [C1191]。
SUPERSEDED-OK worker06_g.py 原首项待受托进程取得最终字节 [C1192]。
SUPERSEDED-OK source_06_g.py 仅核原软件的新增接合 [C1193]。
SUPERSEDED-OK PLAN_SOURCE_06G.md 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1194]。
SUPERSEDED-OK CLAIMS_PLAN_SOURCE_06G.txt 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1195]。
SUPERSEDED-OK plan_source.txt 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1196]。
SUPERSEDED-OK source_06_g.txt 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1197]。
SUPERSEDED-OK SOURCE_06_G.json 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1198]。
SUPERSEDED-OK PROBE_06_G.in 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1199]。
SUPERSEDED-OK SPEC_06_G.in 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1200]。
SUPERSEDED-OK trace_fg.py 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1201]。
SUPERSEDED-OK events_fg.json 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1202]。
SUPERSEDED-OK trace_fg.txt 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1203]。
SUPERSEDED-OK premises_fg.tsv 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1204]。
SUPERSEDED-OK ids_fg.py 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1205]。
SUPERSEDED-OK ids_fg.txt 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1206]。
SUPERSEDED-OK witness.py 原两颗共用见证接口 [C3201]。
SUPERSEDED-OK compose.py 仅取首笔原规约的组装表达式 [C3202]。
SUPERSEDED-OK outer.in 原包仅认内层字节 [C3205]。
SUPERSEDED-OK 01_s06_f3.in 原首项规格及空位，工人程序使用新版 [C3206]。
SUPERSEDED-OK HANDOFF_START_RECORD_PC26.md 仅沿控制包和规格编码 [C3220]。
SUPERSEDED-OK CLAIMS_HANDOFF_START_RECORD_PC26.txt 原文证回执 [C3221]。
SUPERSEDED-OK BINDINGS_0607.in.json 原清单首行，未用作签发 [C3322]。
SUPERSEDED-OK PREFLIGHT_241.in.json 区分现场行政记录与程序摘要 [C3323]。
SUPERSEDED-OK request_r2.sh 仅取既有解释器及数值库软件原文，不执行 [C4416]。
SUPERSEDED-OK admin_link.py 原环境审核依赖 [C5046]。
SUPERSEDED-OK HANDOFF_P06_29A_r2.md 仅定位软件原件 [C6011]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK cl149_gate.py 本单指定待审源码，保留原字节 [C7936]。
SUPERSEDED-OK PUBLICATION_6.json 指定待审声明，不据此认定授权 [C7937]。
SUPERSEDED-OK host_q2.py 只作本次指定的软件同版锁，不执行 [C8476]。
SUPERSEDED-OK P06_P09_SOFTWARE_30G.md 上游同版软件工单，仅取本岗授权部分 [C8480]。
SUPERSEDED-OK HANDOFF_118_LINK_29OP.md 原保管程序职责和取值来源 [C9050]。
SUPERSEDED-OK CLAIMS_HANDOFF_118_LINK_29OP.txt 职责原回执 [C9051]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C281 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C860 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C861 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C879 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\BASE_706.in.json | 4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6
C881 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592
C882 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\release_706.py | f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d
C884 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6
C888 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\BASE_707.in.json | 13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73
C890 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868
C892 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\release_707.py | 9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f
C894 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_707.py | 2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f
C916 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C952 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\STATIC1_12874.json | 7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f
C992 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\before_06_b.py | a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a
C993 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\before_07_b.py | 96617badb8055d4f02940f646e013ac8cc630a665cd4a051a821ebec3b6ffa2a
C994 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a
C995 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59
C996 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_06B.in.json | f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71
C997 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_07B.in.json | 0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd
C1007 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f
C1024 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\official.whl | 8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d
C1117 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ticket_f.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C1122 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\H5PY_F.in.json | 6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700
C1134 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126
C1135 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_LOAD_30G.txt | a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9
C1154 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\IMPORT_706_H5.in.json | 7099e8c150634201eb4639d82cb2797ea3f9403b53b4474d03cf5a4f15dfed09
C1155 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\IMPORT_707_H5.in.json | d3e4a286738c74bd3cf7b5330ae14962c84593da81b94e16554760a601c0fa22
C1159 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\mt30g\REQUEST_MT_A04_30G.md | 44ed4b4d144c20741b4e09673270df7aa92bbc4bcda09f38bd1f3d2908881432
C1160 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\mt30g\CLAIMS_REQUEST_MT_A04_30G.txt | a089d5f332e70e5f99b3a643290880ec4b8ac76c5928fe346a59d59ffce9cec5
C1161 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\mt30g\records\mt_gate30g.txt | d6737312e7b19e620980d19459241f201a04520b2ae439e11d51ea175408cf0a
C1162 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_30g.py | 67e0b5f34f672ea88c33d8ebe2fc534cc17934d32249ad5c96696c3d9cdf4f40
C1163 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\calls_30g.json | 238cbd58064713fd4a34997d4938bf1bd6e4b1abd8018a3787e200c2f478f203
C1164 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\trace_30g.txt | 360c4c527fcbe3535074a06a4ffa7fdca1e71460814951b3c470e62993e3bb4c
C1165 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\premises_30g.tsv | 8762130ecfd610106bdf76c077e19f9daa04e5beb1c2bee0ed94e4e374d09cee
C1166 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_ROLE_30G.md | 732ca5fd0d5cd8cac9bbc8f196abe22c5ae89927cacb469122c0e61a9cd3dbf2
C1167 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_ROLE_30G.txt | 9dc2dfe0112ea18b762013c8cf460605bdacd2e009f684c10679022070a3114b
C1168 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\gate_role30g.txt | 688df10afd1b8f5dda30b7ad4c07c1428b73d2869d4bb641fbdb8521115cb7b1
C1169 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.txt | 94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce
C1170 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.py | 99274f9f4bd8eabaa900095ad9d4cae72a09cd00f9d593746dd4cfd43a017b32
C1171 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\carry30g.py | dac853963002a93e3a3b12a54eb446068e79a2068de90714c6e39c14330006a7
C1172 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\carry30g.txt | 0fb7ddcee1968d773073e61ae66d2c698d608341382b39a81636a0ab1f6aa58e
C1173 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\PYTHON_30G.json | 8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c
C1174 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\CONTACT_30G.json | d5df7d19671b44f2ba5396dc3a14f39bf08a05023d57c99b7745569bc9a5b7f3
C1175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\feed_g.py | f51ce79d1de2e7d0e3500c1107566f30095c27cf2ff4e34c6466ee761846b9ee
C1176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\bind_f3_g.py | a842cd81b36fe0290ee2a4dc47a5fb2da6849016ea436106e03269eb496ea1d0
C1177 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\PLAN_F3_G.md | f3ab9ed2fc656496708bfed77c0017615e9102c88474cfb0eb0f5b21c3958ed5
C1178 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_PLAN_F3_G.txt | 33c544aeb9f61aa0555d051eb72497b24bce2165abb6e4682dbb72e23d25f216
C1179 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\plan_fg.txt | 92a52ad64434f4a0252eaf3df724f87b8202b4f296ccc6fe272ad31a69177f39
C1180 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\bind_f3_g.txt | d98f59da4b3198ec70f945790000350ae2d0d06a260a35c8b8f78b54a904c496
C1181 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\IMPORT_06_G.in.json | 35a1a875ec4f4c0d1f132a962cc99eeaafb924e7418b35487e6755056a10a9d2
C1182 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\DEPLOY_06_G.json | 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b
C1183 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\IMPORT_07_G.in.json | 78dce10acc114e67b3f846ebefdfe07d1e0b223b290d5dd8ae50bb8042e046d8
C1184 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\DEPLOY_07_G.json | 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a
C1185 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\F3_LINK_G.json | 962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897
C1186 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker_basis_g.py | 3c543be3f3988e36bc0300850ab9470d76267891c5a139da075fd98ec5ee6a21
C1187 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\worker_basis.txt | 63f6286d9d054442e493068bb4d9809f90901d9dbf747d86ba65c540f1692083
C1188 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\slot06_g.py | fa0b68e5f0c755bbf856fc3b8c22006552d4cffe8bdf74bde46b23b41b5d7489
C1189 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\slot06_g.txt | 4085753365e555bcf3ee65a7b6999c597d9a490a937a8925cba1958343e209d6
C1190 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_probe.py | cdfb311e926a87df882eb140371ea7ad80708d1c70a236f7ac1c80b787a0b67b
C1191 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\trace_probe.txt | b17da3b31c03255f472daf5bab20e5ebb3ef1624ffd8b05d6ff4d71e36b73977
C1192 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef
C1193 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\source_06_g.py | 8d2c21cf34717fbd7063e300b01b94db7fc857f21d7a24b8f38e636c36f0f325
C1194 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\PLAN_SOURCE_06G.md | 06c5d37dc3129e3e3466350ee4f2878ae4c073e1144a90de88ce281b80b5b5e8
C1195 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_PLAN_SOURCE_06G.txt | 2ddb7fda32154c2c009c4c77da21bd48019d3f97f5a1f8c59aca5127533f1797
C1196 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\plan_source.txt | 08e21d77c4bec63758fbccd05ebdc2f6ca6b00c78fdba44758a6d5c33c674adb
C1197 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\source_06_g.txt | 1cbcffa22d5be701c92a250973303576bcac691c0e5a24bba663041ebe59e836
C1198 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\SOURCE_06_G.json | e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8
C1199 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\PROBE_06_G.in | d09a3a305a915f6a93e9040b8333e1060e41e9351fb445932b3ba176e8082092
C1200 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\SPEC_06_G.in | 9a95eafd51d98b9dd156e01fad515bfc6f1a871835149fad3fdcec9351400b24
C1201 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_fg.py | a35bf2c9f5f44271765c1ffc9bc5734515989c379be921ec3cd9f4b4736d9e69
C1202 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\events_fg.json | 6ae0fe1c14dea54df47c687968816aee0e1fd7926d130fc01582e65d3cc4d9f3
C1203 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\trace_fg.txt | 97d8dafef4dc22c856a686d1058b0519cfba43c815657aa63e52c1ef14143e8d
C1204 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\premises_fg.tsv | f8b91284e265277ead137be8543386ce5c03fb787d69b4552999c583db31f5e1
C1205 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ids_fg.py | d720311a2ba496e919dd3b3fd774d58c85f85b8be04906db895a9beed2df284d
C1206 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\ids_fg.txt | 9bb85bbc63c25f741064ec8ee98716d5ae3ea7a2a75c3f06284b9c88cced5b8b
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3202 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\compose.py | 1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd
C3205 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\outer.in | bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C3220 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\HANDOFF_START_RECORD_PC26.md | 1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3
C3221 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\CLAIMS_HANDOFF_START_RECORD_PC26.txt | e3633deaee11300427cc4242d811f757d0d0b61db82a9e9b13c9bac4673ed2b1
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C6011 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C7937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PUBLICATION_6.json | 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a
C8476 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C8480 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16
C9050 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\HANDOFF_118_LINK_29OP.md | 73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608
C9051 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\CLAIMS_HANDOFF_118_LINK_29OP.txt | cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614
```
