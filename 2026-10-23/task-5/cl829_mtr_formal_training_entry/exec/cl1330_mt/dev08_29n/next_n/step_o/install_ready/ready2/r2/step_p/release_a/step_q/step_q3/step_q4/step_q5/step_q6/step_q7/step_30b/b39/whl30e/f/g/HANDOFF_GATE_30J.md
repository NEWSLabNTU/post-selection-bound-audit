# 首笔判定的正式许可出处与域内请求入口交接 [C1350][C1419]
Tier 1 - 仅本机工程。只验新增接入，保留首拒，不签发、不接站 [C1350][C1401][C1418][C1422]。
Action: none

## 0　批复与核对范围 [C1350][C1351]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。本岗沿原分工核首笔批复、上次交接、发行说明和原签定位。各相邻回执、末行及填时摘要见原输出，未见与本岗分工冲突的材料。原批只限 20261006 的 01_s06_f3 开发判定一次。统筹管日志和时段，现场另令。原批不扩为评分、另一颗或重读 [C1330][C1331][C1350][C1351][C1235][C8922][C1365][C1366][C1370][C1371][C1372][C1373][C1381][C1382][C1383][C1384][C7012][C7014]。

## 1　正式许可的出具与核验 [C1380][C1391][C1396]
本人已作本笔决定。统筹可按原答登记、独核当笔原件与用途。原入口的 review_06 在行政复核处比本人原答的 owner_pin，不能据此把原答摘要填入请求的许可引用。实际正式许可另由受托域提供，原岗应先核本人原批、用途、种子、有效期、非草稿、登记和原门。交接只报行政结论，原文与凭据留原域 [C1350][C8922][C234][C3323][C6129][C6110][C8855][C1391]。
现有原签流程中，两句签字的登记人是主线总表（二），执行岗的填签程序和核收程序只处理次序与装批处置。原签署 A 的另存身份沿原定位页和第二份回执。两者都不能据以再签本笔正式许可。历史阶段的评分解锁说明只解释其原用途 [C1375][C1385][C1386][C1387][C1381][C7073][C1390][C1391][C1392][C5823][C1395][C1396]。
已查软件的 prepare.py 第 117、126 行把 GATE 列为外部输入。原组装程序只收 path 与 sha256 的整项引用。点名证据未指认谁有权把该决定写成正式许可文件，也未给出该文件的原生成命令。请原 118 执行岗在原域指出此用途原出具岗位和既有生成程序或正式人工手续、原件版本和复核依据。若已有当笔正式件，仅在域内确认身份、时效、原登记可读位置和经核引用，无须重复请批或重签。不能从消费函数倒造许可，不能以旧授权或草稿代入 [C281][C1215][C1216][C234][C1271][C1302][C1375][C1391][C1396][C7014][C1350]。
原登记固定为 MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md，SHA-256 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d。登记原字节与种子绑定、组装常量及本步绑定一致。原签另存，登记原文件不改。实际登记位置须能按同版字节复核，未推定现场路径 [C158][C169][C281][C1216][C1381][C7073][C1380][C1391]。
cl131.common 的 common.py 为原发行 A 的 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa。原发行表、独立软件清单及角色表一致。另核种子、绑定和访问程序版本及三处登记约束，共九项版本比较。仅核本机原件和给定上游清单，未声称现场装载 [C5822][C7143][C7696][C7697][C1338][C169][C23][C1379][C1380]。
复核次序为原请求按摘要解析，access_io.unlocks 第 37 至 54 行核许可原件引用、同颗、登记绑定和草稿标志，再交 check_split 第 56 至 77 行核开发分割、用途、原门条件和登记实文件摘要。第 109 至 110 行在打开前再核。原门不独证出具人和时效。第 71 至 76 行还要求登记摘要符合小写十六进制格式、用途与原固定条件一致，登记指向可读的普通文件，实读整件摘要须一致。本次只核代码，不传口令，不调用业务门 [C24][C23][C5822][C169][C234][C1380][C1391][C1396]。

## 2　原域一次请求的实际入口 [C1354][C1397][C1419]
同目录 CALL_GATE_ENTRY_J.txt 第二区段给出完整的进程内启动语句，读同目录 enter_request06_j.py，逐字核 c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2 后以 __p06_request__ 进入。前段 CALL_JOIN_30J.txt 仅沿用 buf 七项格式，同次不另调。原批和许可引用、原有源文件读取函数及本批同源核实缓冲均由原保管进程掌握，独立核定原域取件权与有效性后才可调用。没有在命令行传凭据的选项 [C1397][C1419][C1354][C1360][C1365][C1366][C234][C1350]。
prepare 核版本及引用形状，调用 join_30j.join06 一次，沿原 material_30i.request 的首颗分支生成字节，readback 另按原模板、固定种子、登记和主备顺序回核。返回 owner_pin、slots、request_bytes 留原进程独核，原始字节含行尾。该接口不鉴定许可文件真实性，不核保管人身份。原域未核实正式许可前不调用。随后仍依原程序处理同行材料、独立受理、核销和现场令。临发条件与退出证据各在原时点核定，无预填 [C1397][C1419][C1354][C1302][C1215][C1216][C3323][C8855][C1350]。

## 3　验收计划、首拒与订正 [C7012][C1399][C1400][C1401][C1415][C1416]
原 PLAN_GATE_ENTRY_J.md dc0e46f9c3779f63193ab726954fefed23063f806c472ad0c79917052f64077c 第 11 行表头漏同行依据，原门退出实见 1、预期 0。只列这一项，已停报并保留原计划、回执和记录第 43 至 49 行，未在该稿下运行验收。统筹在原会话限批另稿补引。原注记、编辑程序、逆向比对和逐行差异随附 [C1399][C1400][C1401][C1406][C1408][C1409][C1410][C1411]。
因原程序按相邻文件名读取，在 cj 另存同名计划，只补原表头同行引证。新计划 ab47244551e06238e1f6b0c0f304f1efcfa356b24ed02ca696e665e01a8eebf7 取代被拒稿用于验收。原调用器、接入程序及检查程序逐字未变，原门退出 0，新回执末行通过且填时绑定相等。引用、文件名和目录均按下方完整路径区分 [C1117][C1397][C1398][C1408][C1410][C1411][C1412][C1413][C1414][C1415][C1416][C1417]。
本次首次运行 cj/check_entry06_j.py 6a43c9438e9780428c4a2ce7ba2331099ca053bf42515c957e3aad16c3282397，计划内五项均按原预期，程序退出 0。原输出 cj/records/check_entry06_j.txt 共 53 对观察与预期，含首尾版本检查。核原定义与唯一调用、引用格式、行政件错代、五项填位和同颗回读、主备与编码。原答误填会在取件前被拒。正例仅检内存结构与原程序定义，未把真实输入送进请求生成或原访问门，未重跑原演练 [C1398][C1414][C1415][C1416][C1418][C1422]。

## 4　前提文件与破坏性命令扫描 [C7012][C1404][C1405][C1406][C1407]
本次 Codex 自扫对照本会话原生记录第 50947 至 51336 行内的 52 次调用，展开本段第 361 至 408 项共 48 项本机操作，逐行前提、背景和工具在 records/premises_entry_j.tsv。原始输出 records/trace_entry_j.txt 与展开底单 records/events_entry_j.json 随附。六个管道写入均为本机记录，仅第 406 项实退非零。扫描未识别远端执行，无 SSH 记录或服务器观察时刻。未查实物、原许可、现场登记副本或原域权限，不断言缺失文件，无待补列目录的缺失判断 [C1404][C1405][C1406][C1407][C1401]。
续段原生记录第 51342 至 51461 行内的 17 次调用对应另附展开底单第 409 至 425 项。两段按各自范围保留，共覆盖 65 项展开操作，原生行号和展开序号各自独立。续段四项管道写本机记录，未识别远端执行。两段前提表各 98、57 行，按所支撑章节标注，有重复引用，不合算为独立件数。两次扫描均无未分类项，未查研究原件或日志 [C1404][C1405][C1406][C1407][C1420][C1421][C1422][C1423]。
手补尾段。第 426 至 431 项为续段工具底单、扫描程序、扫描原输出和前提表的新增、执行与摘要。后续仅本交接、原文证门及相邻回执和本机原输出，按下方列件核摘要。门依既定程序读取列出的依据，门内部和通用库不作业务前提。两段原生扫描间由展开记录补齐，未从其他会话追取。无服务器命令或观察时刻 [C1420][C1421][C1422][C1423][C1117][C05][C7012]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK access_io.py 原最低可用性判定程序中的访问与日志函数 [C23]。
SUPERSEDED-OK scoring_entries.py 原判定入口的打开前与双写行为 [C24]。
SUPERSEDED-OK MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 原签所附 v2 登记正文，按绑定原字节核身份 [C158]。
SUPERSEDED-OK mtr_binding.py 06 原种子绑定 [C169]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 历史填值原则与原边界 [C234]。
SUPERSEDED-OK prepare.py 原填值顺序，实际字节沿本次锁 [C281]。
SUPERSEDED-OK ticket_f.py 原文证门调用器原字节另存 [C1117]。
SUPERSEDED-OK 01_s06_f3.request.in 首颗请求模板 [C1215]。
SUPERSEDED-OK 01_s06_f3.bindings.in 首颗请求填位原表 [C1216]。
SUPERSEDED-OK ASK_06_H.json 仅供本人核批的首笔申请 [C1235]。
SUPERSEDED-OK DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md 历史办理顺序 [C1271]。
SUPERSEDED-OK material_30i.py 仅保管人获批后适用的组装函数 [C1302]。
SUPERSEDED-OK P06_JOIN_30J.md 本岗只承办第二项 [C1330]。
SUPERSEDED-OK CLAIMS_P06_JOIN_30J.txt 原派发填时凭据 [C1331]。
SUPERSEDED-OK candidate_manifest.json 首颗原程序目录发布清单 [C1338]。
SUPERSEDED-OK P06_AUTH_30J.md 首笔原答登记决定后续范围 [C1350]。
SUPERSEDED-OK CLAIMS_P06_AUTH_30J.txt 首笔登记的原文凭据 [C1351]。
SUPERSEDED-OK join_30j.py 原岗既有前段，保持原字节 [C1354]。
SUPERSEDED-OK CALL_JOIN_30J.txt 前段同域缓冲格式，第二次调用禁止 [C1360]。
SUPERSEDED-OK HANDOFF_JOIN_30J.md 前段已交原件，只衔接新增调用 [C1365]。
SUPERSEDED-OK CLAIMS_HANDOFF_JOIN_30J.txt 前段交接回执 [C1366]。
SUPERSEDED-OK MTR_CL131_A_RELEASE_29P.md 原发行说明，限核软件版本 [C1370]。
SUPERSEDED-OK CLAIMS_MTR_CL131_A_RELEASE_29P.txt 原发行说明回执 [C1371]。
SUPERSEDED-OK origin_gate_j.py 本次第零步程序 [C1372]。
SUPERSEDED-OK origin_gate_j.txt 本次第零步原证 [C1373]。
SUPERSEDED-OK SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md 仅核两句签字所指的范围 [C1375]。
SUPERSEDED-OK formal_gate_sources_j.py 核软件及登记原件的程序 [C1379]。
SUPERSEDED-OK formal_gate_sources_j.txt 原件与软件核对原证 [C1380]。
SUPERSEDED-OK MTR_NUPLAN_EXISTING_A_29P.md 仅作既存签署身份依据 [C1381]。
SUPERSEDED-OK CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt 原定位回执 [C1382]。
SUPERSEDED-OK a_source_gate_j.py 既有签署定位依据的核对程序 [C1383]。
SUPERSEDED-OK a_source_gate_j.txt 既有签署定位的核对原证 [C1384]。
SUPERSEDED-OK d13_sign_real.sh 历史填签命令仅作职责定位 [C1385]。
SUPERSEDED-OK fill_signatures.py 历史次序与装批写入程序，仅说明职责 [C1386]。
SUPERSEDED-OK check_receipts_r2.py 签字回执的复核边界 [C1387]。
SUPERSEDED-OK gate_producers_j.py 原登记签署与消费路径核对 [C1390]。
SUPERSEDED-OK gate_producers_j.txt 原文引用与程序职责的观察 [C1391]。
SUPERSEDED-OK PLAN_PHASE_B.md 历史阶段说明，只分辨另项授权 [C1392]。
SUPERSEDED-OK boundary_gate_j.py 核历史解锁范围及程序边界 [C1395]。
SUPERSEDED-OK boundary_gate_j.txt 历史范围与原接口观察 [C1396]。
SUPERSEDED-OK enter_request06_j.py 新增域内请求接口，核定原字节，未发业务 [C1397]。
SUPERSEDED-OK check_entry06_j.py 本机五项增量检查原稿，采用同字节版本 [C1398]。
SUPERSEDED-OK PLAN_GATE_ENTRY_J.md 第十一行漏引的原计划，只存首拒证据，未生效 [C1399]。
SUPERSEDED-OK CLAIMS_PLAN_GATE_ENTRY_J.txt 原计划的拒绝回执，只作首证 [C1400]。
SUPERSEDED-OK gate_plan_entry_j.txt 原计划门首拒输出，未重试 [C1401]。
SUPERSEDED-OK events_entry_j.json 本段展开工具调用底单 [C1404]。
SUPERSEDED-OK trace_entry_j.py 本次 Codex 会话扫描器 [C1405]。
SUPERSEDED-OK trace_entry_j.txt 本次会话扫描原样输出 [C1406]。
SUPERSEDED-OK premises_entry_j.tsv 本次分项前提表 [C1407]。
SUPERSEDED-OK reason_header_j.txt 本次引证更正原因和范围 [C1408]。
SUPERSEDED-OK cite_header_j.py 引证更正与原件比对程序 [C1409]。
SUPERSEDED-OK cite_header_j.txt 原件及仅第十一行的校核输出 [C1410]。
SUPERSEDED-OK header_entry_j.diff 计划表头引证逐行差异 [C1411]。
SUPERSEDED-OK ticket_f.py 文证调用器原字节，服务订正版相邻回执 [C1412]。
SUPERSEDED-OK enter_request06_j.py 同字节接入程序，供验收结束比对 [C1413]。
SUPERSEDED-OK check_entry06_j.py 原检查同字节，按相邻订正计划首次运行 [C1414]。
SUPERSEDED-OK PLAN_GATE_ENTRY_J.md 只补表头同行原据，取代原拒稿用于本次首次新增验收 [C1415]。
SUPERSEDED-OK CLAIMS_PLAN_GATE_ENTRY_J.txt 仅 cj 目录下的原门通过凭据有效 [C1416]。
SUPERSEDED-OK gate_plan_cj.txt 订正计划原门及回执比对输出 [C1417]。
SUPERSEDED-OK check_entry06_j.txt 五项新增检查首次原始输出 [C1418]。
SUPERSEDED-OK CALL_GATE_ENTRY_J.txt 前段增量调用示例，只在原进程中执行一次，未发站 [C1419]。
SUPERSEDED-OK events_cited_j.json 续段展开的工具底单 [C1420]。
SUPERSEDED-OK trace_cited_j.py 续段 Codex 扫描脚本 [C1421]。
SUPERSEDED-OK trace_cited_j.txt 续段原样扫描结果 [C1422]。
SUPERSEDED-OK premises_cited_j.tsv 续段前提分类表 [C1423]。
SUPERSEDED-OK PREFLIGHT_241.in.json 区分现场行政记录与程序摘要 [C3323]。
SUPERSEDED-OK common.py A 版原分割与用途守卫 [C5822]。
SUPERSEDED-OK scoring.py 只辨析评分用途的消费端 [C5823]。
SUPERSEDED-OK desk29j.py 同笔独核的既有行政字段 [C6110]。
SUPERSEDED-OK entry29.py 首颗受理前的原答核对接口 [C6129]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 原委托与授权边界 [C7014]。
SUPERSEDED-OK CLAIMS_SIGNATURE_A_NUPLAN_2.txt 只核原签另存身份及其生效回执 [C7073]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 原发行 A 软件清单 [C7143]。
SUPERSEDED-OK RELEASE_4.json 独立八件的既有版本表 [C7696]。
SUPERSEDED-OK THREE_4.txt 八件进入主映射的原三件 [C7697]。
SUPERSEDED-OK HANDOFF_P06_CONTROL_I.md 原环境岗控制根与分工依据 [C8855]。
SUPERSEDED-OK OWNER_06_F3_30J.json 仅首笔本人问答原件 [C8922]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C158 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C169 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\mtr_binding.py | e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde
C234 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C281 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C1117 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ticket_f.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C1215 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.request.in | 2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6
C1216 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.bindings.in | 9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff
C1235 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ASK_06_H.json | 69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb
C1271 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md | 271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7
C1302 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\material_30i.py | 8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18
C1330 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_JOIN_30J.md | 8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5
C1331 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_JOIN_30J.txt | 3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec
C1338 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\candidate_manifest.json | 06ba8b10a989ac8b6b627cfbfb9c5b4058e3d365dce281c426b276caac3596cc
C1350 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_AUTH_30J.md | f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672
C1351 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_AUTH_30J.txt | 2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a
C1354 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\join_30j.py | 1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c
C1360 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CALL_JOIN_30J.txt | d7af335e913ec3761422e406c4c662fe85ac4566cd08948b31e34c146c9991c5
C1365 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_JOIN_30J.md | d6782bb96e6a0aeb64b1069f4af5b2a807df7e4e2acaa8f5760caf80ae7016d8
C1366 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_JOIN_30J.txt | b430f3b7571a692cac5b1a4d1fe4952cbe13680d8d6ec653805382b924cf26fb
C1370 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_CL131_A_RELEASE_29P.md | de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e
C1371 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_CL131_A_RELEASE_29P.txt | 625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313
C1372 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\origin_gate_j.py | 79d15c37e8a25a998f2075c5cb3268f900f2c5c94399ba903a526e177ebf6521
C1373 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\origin_gate_j.txt | 59049fefcafc333fc1e9ff1853a8249b47cb7d42538cdffd2371b8ae5bfd4293
C1375 | sha | T5\cl_mainline_mtr_nuplan_sign_20261226\SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md | 3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775
C1379 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\formal_gate_sources_j.py | 327ca6a15881db6edfaa4e83d0432649af484003b47ea6e20230ef3c42ad85a7
C1380 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\formal_gate_sources_j.txt | 3a5688e60d8787878ead423b813666d9c89fba2fb5b487bb3d78594b909bc11f
C1381 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_NUPLAN_EXISTING_A_29P.md | bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0
C1382 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt | f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d
C1383 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\a_source_gate_j.py | 7ef358407b656ab3b4ddafa03f2713c5f1d1907e4e4f7aec098a9dafbe2d2553
C1384 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\a_source_gate_j.txt | 671beab66486818bbecdbc5c1e0d7b252660f0f0ce562d9c286fc9ff6f68e720
C1385 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d13_sign_real.sh | 0cd8cefedce1c9765436c7dbfdfae28fd2e1fb28e89b7d062bbd25c82eaab940
C1386 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 4b7fa869250958343acc70f6176a6745ecea713a4752555b8eb7a6bd1e136327
C1387 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_receipts_r2.py | 8940a66901ae02893ba7ce79bbf25bf008d992012a53095dbb9dadaefcc35876
C1390 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\gate_producers_j.py | d97a4b124e6cdac2be58056579c9b2c073bf33fe0faada2a868757b0f7286921
C1391 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\gate_producers_j.txt | 10709b55497ab59ecf9bceee68dd2fb19e730214dec2e62c53bec90509157a63
C1392 | sha | T5\cl131_post_seed2_tools\PLAN_PHASE_B.md | ab1848294c3d481d48d21c6228a96a7445c7f667b88b8e5a90cb420eb77c8058
C1395 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\boundary_gate_j.py | e1547103692bef41b76ccebe48588ef9d9a4514d2d9c4cb3c3bfb29c7a78ffe9
C1396 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\boundary_gate_j.txt | 7f6da5139bb255c497491abd592d4f91715d0d4ce7672955f5e18dbd60b1742b
C1397 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\enter_request06_j.py | c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2
C1398 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\check_entry06_j.py | 6a43c9438e9780428c4a2ce7ba2331099ca053bf42515c957e3aad16c3282397
C1399 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\PLAN_GATE_ENTRY_J.md | dc0e46f9c3779f63193ab726954fefed23063f806c472ad0c79917052f64077c
C1400 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_PLAN_GATE_ENTRY_J.txt | eaf254c11a39b0ad13ce976b26f6333425388f0ac378368daef380e669f3680b
C1401 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\gate_plan_entry_j.txt | 8db567c46a230e3f45a7a6b161492033b009b589d71b43b0a87d5606883016ad
C1404 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\events_entry_j.json | 1a9d882d5cb427c81bddfc27b9c2eb8445a7444b9691de34c213f8070506fac9
C1405 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_entry_j.py | 4114c6cb2bf44500d97548b98f305d58442541e61a414f5515866d3cbb6a5c8d
C1406 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\trace_entry_j.txt | 0cc453d30fa29eb817f55aaa3746ec48137fdcd9cfbc787162f1bc7fa0bea7f5
C1407 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\premises_entry_j.tsv | 3b5f54f80a335bde24787064f2267a74165ebd1e0cb4caba9c67e64d3cbab5d5
C1408 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\reason_header_j.txt | 96e99f739813271ea96c97c5cab16ef1712683a7379d4f1e1ccc679adf85d7bb
C1409 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\cite_header_j.py | b6142a5fa9e355fc68e29532b5cb19e114b08d0610d116604cb88ba277ea978d
C1410 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\cite_header_j.txt | d43869d405b5894d9a4438e268c7aba7ba25a83b4ec89a07488bf8ccb61cd48f
C1411 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\header_entry_j.diff | ed6dc56a169912dfa05ef20f84bf4475b81ba7acb0169e0c164be454bdbfe7ef
C1412 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\cj\ticket_f.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C1413 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\cj\enter_request06_j.py | c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2
C1414 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\cj\check_entry06_j.py | 6a43c9438e9780428c4a2ce7ba2331099ca053bf42515c957e3aad16c3282397
C1415 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\cj\PLAN_GATE_ENTRY_J.md | ab47244551e06238e1f6b0c0f304f1efcfa356b24ed02ca696e665e01a8eebf7
C1416 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\cj\CLAIMS_PLAN_GATE_ENTRY_J.txt | 259d6e351ff2e63b64901fc458f8d2e823fa4e7a64894ce456aade2de2121fdf
C1417 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\gate_plan_cj.txt | b4d6a662005c1c663c8f276ae8bbdabd0a0d6e06e9ccd295466b39a5623b6e9b
C1418 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\cj\records\check_entry06_j.txt | 3212e73418579237f56051942d53abd91fdac7244046ecd72a1f73a65f40f5eb
C1419 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CALL_GATE_ENTRY_J.txt | 2ec153bce20bf2f95cf3196830b77f27ec384fb36b3f7fc8c1e7e65cb1395b6d
C1420 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\events_cited_j.json | 990e2eafbb3fe971657a77eb593a2949c1c5c74f6f12588f8d7bfc0de192bb43
C1421 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_cited_j.py | b08eaced7a93c9fd3aa9185f7735eb577326696ed0e9db5f0c6ee1f9b8a1d826
C1422 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\trace_cited_j.txt | bd5a47664d74e80568b383e579159711f4e844d40293fc5a61f6f47805a22452
C1423 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\premises_cited_j.tsv | 5938cd7b524d49262634f440d742eaad747749f7778a8d5c717257faf1a2a207
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C5822 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C5823 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C6110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C6129 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7073 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\CLAIMS_SIGNATURE_A_NUPLAN_2.txt | bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f
C7143 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C7696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C7697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C8855 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673
C8922 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\OWNER_06_F3_30J.json | 78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67
```
