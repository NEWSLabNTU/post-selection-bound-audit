# P06 首颗与后颗　两套入口实件、请批参照与同号核销 [C1210][C1261][C1263][C1295]
Tier 1 - 本机增量交统筹，原环境岗保管，逐笔实权另核 [C7014][C7015][C1210]。
Action: none

**当前交接用第 6 节的两套目录和 CALL_30I.txt。** 两颗各自已有软件参考件和实际程序。只缺逐笔实权及临发材料。首笔文件预期所缺的独立来源见第 1 节。原有请批件和中间草稿保留，不作第二次提交。两颗判定与两颗评分均无实发授权，本轮没有发站、取业务实物、打开标签、发令、运行判定或评分 [C1210][C1211][C1261][C1263][C1295][C1307][C1308][C1309][C1312][C1293][C1324][C1326]。

## 0　生效依据 [C1210][C1211]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。已先核原派发、首笔交接以及两篇增补各自的相邻回执、末行、填后摘要、原件身份。首笔请批已交的状态沿统筹本次答复，未据此填写本人答复。第三项允许分颗准备，原先后顺序只约束签发与实办。两篇各列两颗绑定，允许软件审核，明确留现场和本人逐笔许可。与本次工作未见有原件支撑的矛盾 [C7012][C7014][C7015][C1210][C1211][C1249][C1250][C1252][C1253][C1261][C1262][C1263][C1264][C1265][C1266][C1271][C1279]。
后到 Wayformer 页及其相邻回执单独核回。指定主机和三个版本与原文第 4 行一致，原文第 13 行仅给本次独立参照。与原受托软件逐项比较、历史未独证的处理一致，未见新的实证矛盾。未沿该页追读引用 [C1295][C1296][C1297][C1298][C881][C890][C1300]。

## 1　首颗六个请求实参按何时、由谁给 [C1215][C1216][C281]
**文件预期仍缺。** 在本次核过的原交接、走查、两个请求模板、对应替换表和普通程序里，未定位到能独立固定首颗两份实文件的完整字节摘要的已存行政出处。原走查第 24 行记全量名单检查通过。原交接第 11、36 行和 prepare.py 第 51、104、115 至 125 行表明 S03 顶层 a1 只给 identities_sha256。795 是判定须核的不同窗数，既不是文件摘要，也不限定 groups 只覆盖这些窗。原始定位见 records/origins_06_07h.txt 第 82、406 至 407 行及 records/sources_30i.txt 第 46、50 行。此结论只及底单所列材料，未打开引用指向的实物、旧演练记录或原日志 [C234][C281][C913][C1215][C1216][C1254][C1255][C1271][C1276][C1260][C1268][C1270][C1294]。
- **最终请求冻结前**　由原环境岗在获准的同一次前核内出具同颗 r3_full 两份原文件的身份与 SHA-256，以及名单对 S03 和分组逐键对 manifest、provenance、正式账及缓存身份的核证。原 rehearse_mtr.py 第 64 至 80 行只解释映射产生方式，不能作实证。scoring_entries.py 第 80 至 91 行在正式访问前用 access_io.pinned 核已填两项、比身份、全账键覆盖和值唯一，不能独立产生事前摘要，也未单凭这些判断证明每个映射正确。无合法出具就保持空位，不另探站、不提前做业务、不反填 [C234][C280][C281][C23][C24][C1215][C1216][C1260][C1268]。
- **同批临发**　原保管人先交现用日志对应本、原路径、完整前缀、长度、最大显式号、设备及文件身份、写权和独占。admin_link.project 第 81 至 109 行对行政输入、两端头及元数据，volumes 核两卷承诺和并写扣量。desk.volumes 第 18 至 31 行按异设备、家目录门槛和净余选可行的低写入主卷，另一卷作备。主备目录与 log 据此在定稿前填，临发再验原件、余量、历史属性、前缀、时段、未用无在途和冲突。project 只验交入的信息，不自行取日志或鉴权。交接号与原日志内号分开，无权建替代日志 [C3323][C4110][C5046][C916][C6011][C234][C1216][C1260][C1270]。
- **正式批准引用**　本人单笔原批经统筹核同颗、登记、用途、时效和有效原件。GATE 整位填 path 与 sha256，原 desk.review 第 60 至 79 行核所有前件、独立见证、三件回读和本次 gate_pin。access_io.unlocks 第 37 至 54 行在打开前重核正式登记、种子、非草稿、dev 与用途。原 B10、RANK 与顺序裁定保持原引用，preconditions.py 第 35 至 59 行仍核正式账、窗口和生产绑定。未据软件批准代填任何一项 [C1215][C1216][C234][C916][C23][C26][C281][C1260][C1261][C1263]。

## 2　两篇原字节和两颗引用 [C1261][C1262][C1263][C1264]
部署原文 1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f 对应 custody/deployment.doc，导入原文 2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660 对应 custody/imports.doc。每颗均保留原始正文，不转编码或截段。对应部署包 binding 分别为 06 的 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b 和 07 的 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a。每颗独立从 scope、runtime、alias、native 复原本颗绑定。仅变更 documents.deployment、documents.imports 和 imports.reviewed_before_entry，末项按原批置真，范围 SOFTWARE_ONLY_NO_DATA [C1261][C1263][C1181][C1182][C1183][C1184][C1278][C1285]。
首段以 review_30i.six_delta(fetch) 取得增量，ATTACH_06_I.json 只叠加到未改的 ASK_06_H.json。REFERENCE_06_I.in.json、REFERENCE_07_I.in.json 记两篇到位而对照尚空时的状态，仅作版本证据。后到的对照原文由 pack_30i 按第 6 节绑定，实际软件改用对应目录里的 reference.json [C1235][C1249][C1278][C1285][C1288][C1289][C1290][C1295][C1301][C1310][C1311]。
统筹独核本颗参考原文后，原保管人也可用 review_30i.complete(step, fetch, wayformer_doc=原文, wayformer_pin=原文摘要, peer=统筹核定主机及三版本, reviewed_reference_pin=最终独核摘要) 在内存比回，禁止把自算摘要充当独核。先有当次独立 issue_pin，再由 route_7.site 和原审核完成本颗 site [C1278][C881][C890][C870][C1185][C1219][C1257][C1263][C1295][C1301]。

## 3　后颗独立申请与实版入口 [C1254][C1255][C1256][C1257][C1258][C1279][C1286]
**拟请批**　请单独批准 MTR nuPlan 开发集 20261007 的 03_s07_f3 一次最低可用性判定，限原登记的 795 个不同窗口和 minimum_usability_gate，原环境岗在两笔 06 均闭合、独占及原条件核齐后办理。按原行政出口交还。此次未申请评分、再取、其他颗或开发 08，也未占号 [C1210][C7015][C6011][C916][C3322][C1254][C1255][C1286]。
本目录 ASK_07_I.json f47cbd241676b5e9a3cbbdef75b3a90bbdc24f311e7d9bb03500bf9a66c125ec，SPEC_07_I.in 0ade680cefa25edc8d3e29a60d32c2f6718bfe90bad9b2f74fb2884211d9acdf，worker07_i.py 43ffc74df9224eff1994f8ad83f24e48c4f45e040ffe9d999805daaf1f4c539f。调用 packet, material = worker07_i.prepare(fetch)。fetch 只按 T5 相对名供已绑定普通件原字节。可直接取 material 中的 request_template、worker_order、probe、spec_template、deployment、reference_draft、documents 和 freeze_kwargs。start_probe.py 取 outer.in 中 UNISSUED_ADAPTER 解码体，校原解码摘要。保管工单只代入 keeper_pin，现场原组装仍取 WORKER_07B.in.json。后颗原工作模板基准是原 review 的 worker，扩展文件另核，未沿用首颗模板 [C1286][C1287][C1279][C1256][C1257][C1258][C997][C3205][C3322][C1184][C1285]。
此处不会核发授权。首颗判定与首颗评分按原顺序各自退出对账后，原岗将两笔受托记录依序给 prior，每笔须有独立 desk_receipt。各核原号递增、签发、请求、启动、工作文本、参照和当次现场身份分开。保管入口在真实 START 后仍按 route_7.lineage07 核本次启动身份。申请留 prior 和当笔实号为空，未用首颗的号或凭据填后颗 [C870][C1257][C1279][C995][C3322][C1285][C1286]。
第 6 节由本颗入口衔接。需逐件比回时由原授权岗取 kw = material['freeze_kwargs'].copy()，仅在本次受理核齐后填 admission_bytes、admission_pin 和 request_sha256。admission_pin 为独立核过的 admission.json 原字节摘要，即程序所需 issue，与先行签发的 issue_pin 区分。调用 worker07_i.freeze(fetch, **kw) 形成规格和工作文本，统筹用 worker07_i.compare(fetch, worker_bytes=原工作文本, spec_bytes=原规格, expected_worker_sha256=独核摘要, **kw) 逐字比回。启动器与新绑定仍按原程序另核。现场入口沿 link07_b.py 的 connect、enter 和 keeper07.py，未执行本段或新开演练 [C1257][C1258][C1279][C995][C997][C3201][C3322][C1281][C1285]。

## 4　首笔原访问的核销界线 [C1219][C994][C23][C24][C916][C1280]
独占一直保留到同号对账结束。保管方按已核原日志头确定本次应接的下一显式号，临发变动即停。原 keeper06.checkout 独占落 KEEPER_CLAIM，入原入口前核 ENTRY 和记录、上下文回签 KEEPER_CONFIRM。access_io.log_row 第 67 至 84 行只在追加时加锁和刷盘，open_access 第 109 至 142 行预约后一次打开，用同一描述符核整件、记 ACCESS 和 READ_COUNTS，最终同号收尾。保管受理、锁内预约、真实打开和收尾分开，不预领第二次访问 [C1219][C994][C23][C5046][C6011][C1260]。
实际退出后才由原保管人核外层见证、全前缀、同号预约与打开收尾、不同窗数、完整支持、真实判定、比较、失败标志和两份落件。原 persist_json 只有两份都失败才抛出该写入异常，退出零仍须逐份核。desk.reconcile 第 35 至 59 行为原判据。任何失败或不明保留原号和原证，不补取、不解已耗、不开始后笔。只按原 projection 交准许的行政投影 [C23][C24][C916][C1271][C6011][C1260]。
新增 close06_i.settle 供原保管进程接入。只收原 desk、prepare 模块及 ref、r、受托 admission 和独核摘要、claim、entry、confirm、record、context 原字节，已核的前后日志头、独立真退三元组、原保管收尾证据引用及其现有独享目录。鉴真、前缀逐字连续性和原证归属由原岗独立负责，程序核同次身份与原核销条件。只在原核对通过后独占创建、刷盘和回读待发件，在同一文件系统以不覆盖的硬链接一次公布完整核销回执，回读后返回原域内的前序记录及 desk_receipt。只允许在能保证原岗独写、同卷原子落名的保管位置使用；暂存与已落名均保留，状态不明不重发。此处原子性仅及核销回执发布，不涵盖既有跨卷写入与日志。它不产生评分所需的装批 settled.json。本次只做静核，没有接触真实目录、实证或核销 [C1280][C1281][C1285][C916][C1219][C281][C870][C1210]。

## 5　验收及前提文件 [C7012][C1282][C1283][C1284]
原计划 PLAN_LINK_30I.md ba567b52da95229891c9943b9f93d0b2730bb223191f01d7eb33a3e6b1dbb418，检查程序 check_30i.py 6f52e9eb2698d789d75a0d4d492a503ba7ed3c1f722f980713157f0ef001818e。原门先过，运行前后摘要不变。records/check_30i.txt 共 112 组观察与预期，含版本和重复的前后摘要核验，实核两颗各自引用和原字节、后颗未签组装及申请空位、首颗核销静态调用顺序和五件落件回读。单字段反例按计划列明，仅静核分支，没有造试件。未经实测的部分包括实际前序、冻结与最终比回、业务、文件系统原子语义和核销。原验收没有复跑 [C1282][C1281][C1283][C1284][C1285][C1293]。
原样附 records/events_30i.json、trace_30i.py、records/trace_30i.txt 与 records/premises_30i.tsv。Codex 自扫本会话原记录第 49879 至 50247 行内 51 次调用，展开操作第 193 至 245 项，含 10 次新增和 43 条本机命令。命中七次 Tee-Object 均为本任务新记录，远端命令头为空。114 行底单按前提与所支撑节号、工具或背景逐行标注，未分类为空。无本轮服务器读数、命令或 SSH 行范围 [C1291][C1292][C1293][C1294]。
原样附续段 records/events_peer_i.json、trace_peer_fix_i.py、records/peer2/trace_peer_i.txt 及 records/peer2/premises_peer_i.tsv。第 50255 至 50428 行内 23 次本会话调用，展开操作第 246 至 278 项，共 33 项，含 9 次新增和 24 条本机命令，五次命中均为本任务 Tee-Object，无远端命令头。161 行底单逐笔列原件、目录、实件、回读及前提节，未分类为空。两段均未列出、打开或查找受限件。原门程序按其自身设计读所列普通件，未追各软件内部字符串指向的实物 [C1313][C1320][C1324][C1325][C1293][C1294][C05][C1117]。
**纪律 E 的本机工具修正。** 续段首扫工具 trace_peer_i.py 在登记第 250 项时因 R 表漏列第 482 行引用的 C1284 出现 KeyError。原件与首错在 records/trace_peer_i.txt，原始诊断 records/whytrace_i.txt。改前原因、差异和有效输出在 records/peer2 下的 cause.txt、trace_i.diff 和 trace_peer_i.txt。只补原门记录的定位及另存目录，命令表、比较项及预期全部保留，只再跑一次自扫。没有重做验收和软件生成 [C1284][C1314][C1315][C1317][C1318][C1319][C1320][C1321][C1322][C1323][C1324][C1325]。
手补第 279 至 298 项见 records/peer2/tail_i.json。工具项为续段展开表、两版扫描、扫描输出、诊断源码与输出、改前说明、差异工具与两份差异记录、所引用的前段门记录和底单。第 283 项为上述首错。其后尾单自身与摘要、本次交接正文、门调用器、门、相邻回执与门运行记录归工具与交付。系统库与门内部解析不逐列。没有经列目录确认应到而不存在的文件，未证明的现场来源为待补项，不作不存在断言 [C05][C1117][C1284][C1313][C1314][C1315][C1317][C1318][C1319][C1320][C1321][C1322][C1323][C1324][C1325][C1326]。
后到对照验收计划 PLAN_PEER_30I.md d0baf1c8f59a10e9a6cc8c9be77438acbd321ed4db8212748afe5d7fdef79bf2，程序 build_30i.py a6416c385eb15930d21d3ec8042028b389ec4df85528f6c26e910afb82f3c863。原门先过，实际生成命令退出零，程序前后摘要不变。records/build_30i.txt 共 168 组观察和预期，含源锁、自身摘要及写后回读。原 current_706、current_707 分别用新参考的七件原文作本机投影，按其原设计装载已绑定的 admin_link 软件。只核新接入、原件版本及静态分支，两套保管程序、现场路径、临发组装与实发未执行，无新演练 [C1303][C1304][C1305][C1306][C1307][C1324][C1313][C881][C890][C5046][C1295]。

## 6　当前可交原岗的成套软件和命令 [C1301][C1302][C1303][C1307][C1312]
两颗各二十七件直接按所需文件名落在本目录下，原字节逐件回读。各自的 custody/wayformer.doc 取本次指定正文 4a232a2943ce605068a7ddef2e53863a5a6807436af0a0bbf638da52dd6bf52e，peer 主机 newslab-server-241，Python 3.10.22、NumPy 2.2.6、h5py 3.16.0。保留单独部署和导入绑定，运行时仍须由本颗实际进程另核，不能据此认定站端现况 [C1295][C1296][C1298][C1300][C1301][C1307][C1308][C1309][C1310][C1311]。
- 06 用 c06 及 link06_b.py、keeper06.py。READY_06_I.json dd7876efcda30d2ce124f2cb8600397086e1f4a1d04db677099cad7d62c8c987，c06/custody/reference.json ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef。原首笔参照仍是仅 20261006、01_s06_f3、dev、minimum_usability_gate、795 个不同窗、一次。保管初始对账先行，原本人单笔回执仍须独立取得 [C1308][C1310][C1307][C1235][C1249][C916][C6011][C994][C1219]。
- 07 用 c07 及 link07_b.py、keeper07.py。READY_07_I.json 76515961ff9744425dbc85153327794ee1269a610aef05fe20924e467589e2fd，c07/custody/reference.json 7aee01f697fa82b74c613bbcdff5edc39f3cb56b637d717ecccbfaf3e4ddc7ad。请批文字见第 3 节。两颗正式参考件摘要供统筹独核，原软件核内以本机摘要比对一致性，没有自签 [C1309][C1311][C1307][C1286][C870][C995][C1257][C1301]。
- **本机实际生成命令**完整原文在 CALL_30I.txt 第一节及续段命令记录第 275 项。已落件，勿在原目录再跑。原域受托生成调用在同件第二节。按本颗单独传 which 与 fetch，先核本人原批的正式引用、同颗双文件、两卷和原日志，再调用 material_30i.request。原签发与独立审核体就绪才调用 site。由统筹及原保管人完成受理原文独核后，materialize 只用原颗软件与原冻结程序生成临发字节，未包含实际发出动作 [C1312][C1313][C1301][C1302][C1303][C1307][C8631][C1279][C1216][C1255][C870]。
- **临发五件**为 custody/site.json、request.json、custody/admission.json、start.spec.json、worker.sh。启动原文及核对清单另在返回值里，仍须独立核三件、最终绑定、原口交接、时窗、原权和实前件。未签发任何一笔。真实 START、ENTRY、回签、实际访问、双份结果、退出和核销只在相应后段产生，不作为申请或装配条件 [C1302][C1307][C1308][C1309][C1312][C916][C1219][C1257][C3322][C1210]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK access_io.py 原最低可用性判定程序中的访问与日志函数 [C23]。
SUPERSEDED-OK scoring_entries.py 原判定入口的打开前与双写行为 [C24]。
SUPERSEDED-OK preconditions.py 原前件门定义 [C26]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 历史填值原则与原边界 [C234]。
SUPERSEDED-OK rehearse_mtr.py 历史构造程序仅说明映射出处，绝不作实证 [C280]。
SUPERSEDED-OK prepare.py 原填值顺序，实际字节沿本次锁 [C281]。
SUPERSEDED-OK route_7.py 原现场映射及前序核对 [C870]。
SUPERSEDED-OK current_706.py 首颗原字段定义 [C881]。
SUPERSEDED-OK current_707.py 另一颗原字段定义 [C890]。
SUPERSEDED-OK extract_schema.py 既有名单身份出处解析方法，不执行 [C913]。
SUPERSEDED-OK desk.py 同次前置和退出后原核对条件 [C916]。
SUPERSEDED-OK link06_b.py 原首颗受托入口 [C994]。
SUPERSEDED-OK link07_b.py 另一颗未发接点 [C995]。
SUPERSEDED-OK WORKER_07B.in.json 另一颗空授权模板 [C997]。
SUPERSEDED-OK ticket_f.py 原文证门调用器原字节另存 [C1117]。
SUPERSEDED-OK IMPORT_06_G.in.json 新首颗未签投影 [C1181]。
SUPERSEDED-OK DEPLOY_06_G.json 首颗部署内容，供独核 [C1182]。
SUPERSEDED-OK IMPORT_07_G.in.json 后颗未签投影 [C1183]。
SUPERSEDED-OK DEPLOY_07_G.json 后颗部署内容，供独核 [C1184]。
SUPERSEDED-OK F3_LINK_G.json 已接合的两个独立入口 [C1185]。
SUPERSEDED-OK MTR_WF_ENGINEERING_30H.md 原第三项与本机边界 [C1210]。
SUPERSEDED-OK CLAIMS_MTR_WF_ENGINEERING_30H.txt 本单相邻回执 [C1211]。
SUPERSEDED-OK 01_s06_f3.request.in 首颗请求模板 [C1215]。
SUPERSEDED-OK 01_s06_f3.bindings.in 首颗请求填位原表 [C1216]。
SUPERSEDED-OK keeper06.py 环境岗点名的首项保管程序，只核原文 [C1219]。
SUPERSEDED-OK ASK_06_H.json 仅供本人核批的首笔申请 [C1235]。
SUPERSEDED-OK HANDOFF_FIRST_06H_r2.md 已提交的首笔申请交接，软件审核以两篇新原件补充 [C1249]。
SUPERSEDED-OK CLAIMS_HANDOFF_FIRST_06H_r2.txt 首笔交接有效回执 [C1250]。
SUPERSEDED-OK zero_07h.py 本次接续第零步 [C1252]。
SUPERSEDED-OK zero_07h.txt 本次接续原始回核 [C1253]。
SUPERSEDED-OK 03_s07_f3.request.in 后颗原申请模板 [C1254]。
SUPERSEDED-OK 03_s07_f3.bindings.in 后颗原替换表 [C1255]。
SUPERSEDED-OK 03_s07_f3.in 后颗原见证扩展 [C1256]。
SUPERSEDED-OK keeper07.py 同版后颗保管源，只核普通程序字节 [C1257]。
SUPERSEDED-OK WORKER_07G.in.json 同版后颗保管工单 [C1258]。
SUPERSEDED-OK origins_06_07h.txt 原行政及程序观察 [C1260]。
SUPERSEDED-OK P06_DEPLOYMENT_30I.md 当次部署原文 [C1261]。
SUPERSEDED-OK CLAIMS_P06_DEPLOYMENT_30I.txt 部署原文回执 [C1262]。
SUPERSEDED-OK P06_IMPORTS_30I.md 当次导入原文 [C1263]。
SUPERSEDED-OK CLAIMS_P06_IMPORTS_30I.txt 导入原文回执 [C1264]。
SUPERSEDED-OK zero_30i.py 两件增补的独立第零步 [C1265]。
SUPERSEDED-OK zero_30i.txt 两件增补的原始回核 [C1266]。
SUPERSEDED-OK sources_30i.txt 两颗草稿结构和历史依据 [C1268]。
SUPERSEDED-OK bindings_diag_i.txt 原字段和分工观察 [C1270]。
SUPERSEDED-OK DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md 历史办理顺序 [C1271]。
SUPERSEDED-OK WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md 只引原名单检查记载 [C1276]。
SUPERSEDED-OK review_30i.py 两篇原文分角色接入 [C1278]。
SUPERSEDED-OK worker07_i.py 只用后颗自身工单 [C1279]。
SUPERSEDED-OK close06_i.py 只供原保管人退出后独立归结 [C1280]。
SUPERSEDED-OK check_30i.py 本次新增字节及静态检查 [C1281]。
SUPERSEDED-OK PLAN_LINK_30I.md 本次验收范围 [C1282]。
SUPERSEDED-OK CLAIMS_PLAN_LINK_30I.txt 本次计划原门 [C1283]。
SUPERSEDED-OK gate_plan30i.txt 计划门运行原证 [C1284]。
SUPERSEDED-OK check_30i.txt 本次新增静核原证 [C1285]。
SUPERSEDED-OK ASK_07_I.json 后颗待签申请 [C1286]。
SUPERSEDED-OK SPEC_07_I.in 后颗未签规格 [C1287]。
SUPERSEDED-OK REFERENCE_06_I.in.json 首颗待补参照原件 [C1288]。
SUPERSEDED-OK REFERENCE_07_I.in.json 后颗待补参照原件 [C1289]。
SUPERSEDED-OK ATTACH_06_I.json 首颗申请的另附增量 [C1290]。
SUPERSEDED-OK events_30i.json 本会话本次展开操作原文 [C1291]。
SUPERSEDED-OK trace_30i.py 本次本机扫描来源 [C1292]。
SUPERSEDED-OK trace_30i.txt 原样扫描和逐件输出计数 [C1293]。
SUPERSEDED-OK premises_30i.tsv 本次逐行标注的前提文件底单 [C1294]。
SUPERSEDED-OK REF_WF_241.md 本次指定的独立对照基准，历史实载未证 [C1295]。
SUPERSEDED-OK CLAIMS_REF_WF_241.txt 对照基准有效回执 [C1296]。
SUPERSEDED-OK zero_peer_i.py 后到对照第零步 [C1297]。
SUPERSEDED-OK zero_peer_i.txt 对照原文摘要核回 [C1298]。
SUPERSEDED-OK roles_peer_i.txt 原入口逐个文件的来源 [C1300]。
SUPERSEDED-OK pack_30i.py 两颗独立的软件装配 [C1301]。
SUPERSEDED-OK material_30i.py 仅保管人获批后适用的组装函数 [C1302]。
SUPERSEDED-OK build_30i.py 仅本次新增软件目录和引用验收 [C1303]。
SUPERSEDED-OK PLAN_PEER_30I.md 新增对照和实件生成验收计划 [C1304]。
SUPERSEDED-OK CLAIMS_PLAN_PEER_30I.txt 新增计划回执 [C1305]。
SUPERSEDED-OK gate_peer_i.txt 新增计划原门输出 [C1306]。
SUPERSEDED-OK build_30i.txt 新增软件装配和逐件回读原始输出 [C1307]。
SUPERSEDED-OK READY_06_I.json 首颗实件清单 [C1308]。
SUPERSEDED-OK READY_07_I.json 后颗实件清单 [C1309]。
SUPERSEDED-OK reference.json 首颗软件参考原文 [C1310]。
SUPERSEDED-OK reference.json 后颗软件参考原文 [C1311]。
SUPERSEDED-OK CALL_30I.txt 已用的本机生成命令及原域待实批调用 [C1312]。
SUPERSEDED-OK events_peer_i.json 续段本机会话展开记录 [C1313]。
SUPERSEDED-OK trace_peer_i.py 只留首错工具源码 [C1314]。
SUPERSEDED-OK trace_peer_i.txt 只留扫描初次键错误，非验收依据 [C1315]。
SUPERSEDED-OK whytrace_i.py 只打印原引用与错误的诊断 [C1317]。
SUPERSEDED-OK whytrace_i.txt 首错工具原始诊断 [C1318]。
SUPERSEDED-OK cause.txt 补键前的原因和范围记录 [C1319]。
SUPERSEDED-OK trace_peer_fix_i.py 续段同范围自扫有效版 [C1320]。
SUPERSEDED-OK trace_diff_i.py 本机工具差异输出器 [C1321]。
SUPERSEDED-OK diff.txt 差异及原件校验凭据 [C1322]。
SUPERSEDED-OK trace_i.diff 逐字节差异 [C1323]。
SUPERSEDED-OK trace_peer_i.txt 仅本次自扫有效输出，独立新目录 [C1324]。
SUPERSEDED-OK premises_peer_i.tsv 续段前提底单 [C1325]。
SUPERSEDED-OK tail_i.json 扫描及诊断尾段原会话命令 [C1326]。
SUPERSEDED-OK witness.py 原两颗共用见证接口 [C3201]。
SUPERSEDED-OK outer.in 原包仅认内层字节 [C3205]。
SUPERSEDED-OK BINDINGS_0607.in.json 本次仅取两颗对应行，前序以原行和原保管链为准 [C3322]。
SUPERSEDED-OK PREFLIGHT_241.in.json 区分现场行政记录与程序摘要 [C3323]。
SUPERSEDED-OK HANDOFF_ADMIN28.md 既有保管与计费边界 [C4110]。
SUPERSEDED-OK admin_link.py 原行政接点的输入约束 [C5046]。
SUPERSEDED-OK HANDOFF_P06_29A_r2.md 历史分工和同号口径，以新软件证据更新软件部分 [C6011]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 原委托与授权边界 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本人保留逐笔审批 [C7015]。
SUPERSEDED-OK worker06_g.py 只沿用原组装器 [C8631]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C26 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C234 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C280 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\rehearse_mtr.py | f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7
C281 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C881 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592
C890 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868
C913 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\extract_schema.py | 02a8df1fd9bb14122d7f955892de1ceca578d9500cfa6325a517147b562cad75
C916 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C994 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a
C995 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59
C997 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_07B.in.json | 0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd
C1117 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ticket_f.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C1181 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\IMPORT_06_G.in.json | 35a1a875ec4f4c0d1f132a962cc99eeaafb924e7418b35487e6755056a10a9d2
C1182 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\DEPLOY_06_G.json | 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b
C1183 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\IMPORT_07_G.in.json | 78dce10acc114e67b3f846ebefdfe07d1e0b223b290d5dd8ae50bb8042e046d8
C1184 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\DEPLOY_07_G.json | 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a
C1185 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\F3_LINK_G.json | 962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897
C1210 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70
C1211 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WF_ENGINEERING_30H.txt | a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc
C1215 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.request.in | 2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6
C1216 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.bindings.in | 9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff
C1219 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a
C1235 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ASK_06_H.json | 69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb
C1249 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_FIRST_06H_r2.md | cd3d9c8aeb01176872daa35d165f2289e9d16ebbeabacb462642d30851ed0af2
C1250 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_FIRST_06H_r2.txt | 9267e9002fe2c74c818c8141e44f8980a47f8c5300f5951155cb4f13f813670e
C1252 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\zero_07h.py | 0c1dcfda476d9838af044bb56b053a1674d399b265f48cc1371862d566c294e5
C1253 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\zero_07h.txt | 11a0818d77e5b14b728e71b6704b177ce7a6da7460299f3e2e21343a7795664c
C1254 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\03_s07_f3.request.in | a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e
C1255 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\03_s07_f3.bindings.in | 37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a
C1256 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\03_s07_f3.in | 0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f
C1257 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1
C1258 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\WORKER_07G.in.json | 281f955f256c446be8a1dda43d9d4e1f28e672ded8e4b896bd3ab16a02df338e
C1260 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\origins_06_07h.txt | b4792f94abe965ec2772d1aac4c33780bdceea56361043ff8123769d76a840db
C1261 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f
C1262 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DEPLOYMENT_30I.txt | a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2
C1263 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660
C1264 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_IMPORTS_30I.txt | 9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0
C1265 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\zero_30i.py | a1c3c0952c8829af36f7a892bab658bef819d49864490aaeec8c9b1d181b8542
C1266 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\zero_30i.txt | 54e5529852420879669860fcc64322a8854231e9684b55320b90376b8bfe47e6
C1268 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\sources_30i.txt | c1fb29b4a33640ae450dc24c862b4be630fcc80c85a04460366c315e285e9803
C1270 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\bindings_diag_i.txt | d1867c8babcc304fee82e393fb65fb404381a4a5268e4e8f1024f2f384b69cce
C1271 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md | 271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7
C1276 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C1278 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\review_30i.py | e4e38027c25d123eb6c961b7ff3ebe9c8531a3bec55e68aeb24d3c2385e58154
C1279 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker07_i.py | 43ffc74df9224eff1994f8ad83f24e48c4f45e040ffe9d999805daaf1f4c539f
C1280 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\close06_i.py | 5d53bd106245d087bcea4fb540fb1370386e82d5f2c53e1b9c013b7903676c65
C1281 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\check_30i.py | 6f52e9eb2698d789d75a0d4d492a503ba7ed3c1f722f980713157f0ef001818e
C1282 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\PLAN_LINK_30I.md | ba567b52da95229891c9943b9f93d0b2730bb223191f01d7eb33a3e6b1dbb418
C1283 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_PLAN_LINK_30I.txt | b24c0a744c3c751ebf1532e10108cbbf3d2c9ec54070cb6faaf9e495495cfdd9
C1284 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\gate_plan30i.txt | 1a829cac4e4650b32226d3787fa75224e357cad26f13d03bbe77ad9ccbc0f828
C1285 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\check_30i.txt | eeb4e397cfafb5912aec9b8253f69d25d2425265523817818e672dd4408ecbbe
C1286 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ASK_07_I.json | f47cbd241676b5e9a3cbbdef75b3a90bbdc24f311e7d9bb03500bf9a66c125ec
C1287 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\SPEC_07_I.in | 0ade680cefa25edc8d3e29a60d32c2f6718bfe90bad9b2f74fb2884211d9acdf
C1288 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\REFERENCE_06_I.in.json | 6d3f1e3d7b539fbf63c7072e1cf80976786270cd6bbdec00dac07ba0d8c6ab20
C1289 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\REFERENCE_07_I.in.json | 0420d1860c87c45684682ebc44a7e5b3501a28b8ad8280f2bab89b5e37b94eb6
C1290 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ATTACH_06_I.json | eb01b7f01df8384f9d12db1e62c8b01cd47c4b454cbb2a0404a03b8f3769e12a
C1291 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\events_30i.json | c38ed8acea0f8cd5a788689768fd8f1a740a37e2ee722a6eaed2389641211615
C1292 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_30i.py | 8049070de80506a2f3dc7f31f68703dd19768eb4b73c2d4f8d3f45120a6d27cf
C1293 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\trace_30i.txt | ae5164fe3d15a8f8c0e3b807bee96ed6b2d118c3acc590454b55cf0aa7d6ac2d
C1294 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\premises_30i.tsv | 9b127711087396b090755b040e03f8101e770e2c2207fdcfea9da6f3235a0df8
C1295 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\REF_WF_241.md | 4a232a2943ce605068a7ddef2e53863a5a6807436af0a0bbf638da52dd6bf52e
C1296 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\CLAIMS_REF_WF_241.txt | 60cb1190e0f15d6382125fdbed6d5adf2605da126f3ec1f31002fa521b8453b7
C1297 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\zero_peer_i.py | e4427fb709e7a3c39652026c6d5cf2f22c0f8376b4f9e526ebc5052d41eb1994
C1298 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\zero_peer_i.txt | 695f55e668cdc87af2a5244f19c3620cc1c6706930c65b31d4a4bdeed840d1d6
C1300 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\roles_peer_i.txt | 2f32a05207e9e3b3180b69fd5a1269e24f9773b7dc2dc55cb789044519d1a804
C1301 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\pack_30i.py | 1427f064b03ce303bc0ccfb1ce5714cc7d46be961ee5b793f286b33b6ada53c0
C1302 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\material_30i.py | 8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18
C1303 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\build_30i.py | a6416c385eb15930d21d3ec8042028b389ec4df85528f6c26e910afb82f3c863
C1304 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\PLAN_PEER_30I.md | d0baf1c8f59a10e9a6cc8c9be77438acbd321ed4db8212748afe5d7fdef79bf2
C1305 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_PLAN_PEER_30I.txt | b76fde61a4b1284c818b3a9e2fa10a0900a7d2bea6d7d815017370abdaa0ccbb
C1306 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\gate_peer_i.txt | e2a98dd2ede7aea1df236a62a83de92d2063b25beac72ba729584ff68456a0bc
C1307 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\build_30i.txt | b8e925353f7d291ea7ca74eada2478d7db863684ff5c942bbf52696884f5282f
C1308 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\READY_06_I.json | dd7876efcda30d2ce124f2cb8600397086e1f4a1d04db677099cad7d62c8c987
C1309 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\READY_07_I.json | 76515961ff9744425dbc85153327794ee1269a610aef05fe20924e467589e2fd
C1310 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\c06\custody\reference.json | ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef
C1311 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\c07\custody\reference.json | 7aee01f697fa82b74c613bbcdff5edc39f3cb56b637d717ecccbfaf3e4ddc7ad
C1312 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CALL_30I.txt | 262c570a0a9ebaea1726b3057d6c1caa62ba6135baaf687a82174c0260db7e1d
C1313 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\events_peer_i.json | cda18e8bb0fdf6cab9ea200696e219714636568e004bd1033d4a469a417cc37c
C1314 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_peer_i.py | 282f025d901607a85176a01fd6e793558a9946d69a9370d0712162ec87a49743
C1315 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\trace_peer_i.txt | e1fe77992ea723fc9df4ff7a072d305ffe4dd64f5fe716195ed3befbcf3a1372
C1317 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\whytrace_i.py | 76c2abdbd6d4f91aa6325b20723d6b2d63e77005629280eeab75a687c7be8fc3
C1318 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\whytrace_i.txt | 116766f4ed4698c48d765192ff2cc35073e615a2f45eeec32ef21a0c1379d11a
C1319 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\peer2\cause.txt | d31dc19f9e21fb2ec2ab3e41b6f219024c24619fc5e6163c94afe4798743ed54
C1320 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_peer_fix_i.py | fcb6447d0d389e306d65cba7c90b99cfa0737f6369176f2b4588b0fc9e78e52b
C1321 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_diff_i.py | 98c6a6f721e81ebf405e59dc5a8358f6eb2841c069dbceef69a92a22b8676068
C1322 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\peer2\diff.txt | cab130243800f28e134bb6ec4613f17db7f1086748a8618049b2fb1b9f182f19
C1323 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\peer2\trace_i.diff | e8e6bfd254c55fcb3534370951fcfe6239227078569cc3c43e81dfdb60d0bd66
C1324 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\peer2\trace_peer_i.txt | 9f02e179d21fb7354ae3da6b81dbe723e122c12f4e6cc0bed7ff8a44368e61ce
C1325 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\peer2\premises_peer_i.tsv | 35bc34b443a57a74ed0851db13f68b6b90624a00e39728e8f3825995b12269f2
C1326 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\peer2\tail_i.json | 62e33c14b74e9dc10a6297f8b478f6590e565a524139cb6e08329334a7fb497f
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3205 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\outer.in | bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C4110 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\HANDOFF_ADMIN28.md | e3a4c3a4d44e72c4387a8ab37543b59dcb6086598f4eb5f80bf6a4123f0af1c0
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C6011 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8631 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef
```
