# P09　241 生产方到原写端的同进程接头　29I 第 2 项 [C1301][C1304]
Tier 1 - 在首窗已经交出后补装会漏窗，归还不明也不能报成完成。本轮只验新接口和人工边界 [C1301][C1354][C1361]。
Action: none
台北 2026-12-29 10:40。**补充分析，非登记终点。** 交受托方的最小增量是同目录 producer29i.py。第 21 行 from_staging 接原三包与日表，第 147 行 Run.run_once 接上次 writer29i.load 的原会话。原 49 件软件成员、部署清单及写端不改。真正的源端排他持有人与同窗目标、掩码和三颗预测的授权投递仍缺现场证据。没有重跑上次冷装、四件核回或主件后撤回联调，没有接站、安装服务、取凭证、研究输入、标签、评分或推送 [C1301][C1309][C1315][C1316][C1354][C1358][C1361][C1365][N01]。

## 0　原单与核收依据 [C1301][C1302][C1356]

派单、相邻旁证、纪律、原任命及统筹收件记录五件与交来摘要相合。先核派单旁证的填时后正文和末行 RESULT: PASS，另核 29I 定位件、写端修订稿及双方旁证。两份技能沿用第 07 版，发布表与本机技能摘要逐一相合。原任命给本岗主机与写端，独立保管与评分权限保持原界限 [C1301][C1302][C1303][C1304][C1305][C1306][C1307][C1308][C1309][C1310][C1356][C1361][C1390][C1391]。

统筹 pair29i 的计划、原程序、首证及扫描支持原一次冷装、四用途核回和主件后撤回的本机结论。first.txt 第 128、144、147、176、196 行同时表明正式入口仍为 NEW。原演练把目标与生产者设为人工输入，不能给出首窗源端锁、在线身份或读权。对本单引用的上述理由，未见所核材料相矛盾。本轮只接新增生产方边界，独立读端仍由 CL812 办 [C1301][C1304][C1305][C1311][C1312][C1313][C1314][C1342][C1343][N01]。

## 1　原程序、输入转换和接入办法 [C1315][C1354]

**可复用的普通源码。** origins.tsv 按 T5 相对路径逐件给出原字节摘要。源版本沿前件的软件清单及其点名的普通装载代码核到本机，未用同名文件猜测现场版本 [C1309][C1316][C1337][C1355][C1361]。

- ref22/bridge.py 第 33–39 行、actions.py 第 136–137、198、239–241 行沿原动作序构造应用输出。bridge 的内部 get 只交动作类型、切片和概率，缺原 Top-1，且应用中可以多次调用。不能拿该中间输出当首窗流，也不能在此重跑应用 [C1337][C1349][C1350]。
- ref22/pairs241.py 第 82–123 行的 stage_pair 把 ledger.windows 原对象放在 package 内，write_one 返回成员承诺，finish_staging 将有序 pins 与原日表交 seal。既有 integration.py 第 24–38 行只示意如何留下这些回调引用。按原形式接受受托方同一批次中已验收的引用，不在本件构造 Pairs、写入或签署 [C1337][C1346][C1348][C1354]。
- 原 TREE 软件索引的三条版本及本机位置见首证第 60–66 行。control04.py 第 224–247 行返回核过的账本对象，ledger.py 第 73–106 行绑定窗身份与动作序。其 read_predictions 第 108–114 行会打开分片，校验后交 trajectory、probability、top1 三元组。wfledger/adapter.py 第 46 行起保留原验证。chain.py 第 49–51 行、roundtrip_r3.py 第 33–51 行只给手例和调用形状。本次不调用这些读取函数也不从回执复建输入 [C1336][C1337][C1345][C1347][C1351][C1352][C1353][C1361]。
- 原执行顺序为 Host241.use、connect29.run、service_link.consume，再由 Capture.push 先调原 Host.push。具体见 host29h.py 第 126–202 行，connect29.py 第 31–100 行，service_link.py 第 116–155 行，post.py 第 77–85 行。join_pc.header 与 flow.keys 钉原序，join22、FullSink、inpass 保留原掩码、失败窗及指标处理。本接头不做算术或选窗 [C1320][C1321][C1322][C1324][C1326][C1328][C1330][C1331][C1333][C1340]。

**最小调用差异。** 在既有可信进程用同一份 writer29i.load 返回的 session。原样传 order、observed、scope、packs、day、services、current、reader、host_budget、read_budget。将原调用中的 producer 参数换成 acquire，调用 Run(session).run_once。内部仍将 producer 与 current 交原 session.run_once，原返回对象仅在两边归还都明确时交回。没有 CLI、路径查找、自动登记、自动安装或重试 [C1315][C1320][C1354][C1361]。

1. 已有 packs、day 可沿用。若持有原回调的同次引用，使用 packs, day = from_staging(binding, staged, sealed)。staged 是按原序的三项元组，每项为 (pair, package, write_one 的原返回值)。sealed 为 (pins, day_bytes, day_sha)，对应原 seal 除首个 binding 外的三项。按 binding.systems 逐一核种子与账摘要、原写入摘要、pins 和日表。只组装有序字典，不复制单包或日表。原持有人须另行保证原封组成功、引用不可换且与 binding.package 同源。此函数不从这些字段自签组身份 [C1322][C1348][C1354][C1361]。
2. 由原生产方传入 acquire(order)。在原 current 对 before_attempt 明确通过后、原 Writer.begin 占号前调用一次。返回原独占世代持有对象，提供 binding、valid(order)、position(order)、install(order) 和 release()。前者与原 Binding 类型及代一致，valid 须明确为真。位置是本代唯一生产方已交出的窗口数，必须从整数零开始。持有人必须排除其他消费者和并发撤回间隙，保证原视图在借期内不可变。进程内防重锁与逐次观察不能自行提供这些保证 [C1315][C1320][C1321][C1354][N01]。
3. 原 services.enter 仍独立进物理租约。原写端完成 Capture 和 Host 安装并核空游标，调用 emit 后才允许 install(order) 返回同步无参 take。安装不得提前拉取。首投前再次查零，每取一窗前后核有效性与位置只增一。take() 的约定为 (key, window_id, members, target_xy, mask_accepted, mask30, reason)。前两项来自原目标侧独立标识，须与 scope.roster 同位。members 是原序的三项元组，每项为 (seed, ledger_sha, 原窗行对象, 原预测三元组或原缺失 None)。原窗行须是相应 package 的 windows[i]，与私域 window_id 和元数据键相符。等值副本不满足本接头的同进程直交约定。末窗后不试取下一窗 [C1315][C1320][C1322][C1326][C1348][C1351][C1354]。
4. 只将三颗引用装成原序字典，调用 push(key, predictions_by_seed, target_xy, mask_accepted, mask30=mask30, reason=reason)。不重算 Top-1，不改掩码和原失败原因，不填预测空缺。原端仍负责已认证输入、原始数值检查和提供者读权。原物理归还之后，外层才在 finally 中归还已有生产锁一次，release 须明确返回 True。异常保留 HOLD，取得或释放不明分别保留 ACQUIRE_UNKNOWN、RELEASE_UNKNOWN。不能凭内层成功提前认定外层完成。原独立 reader 只按原接口转交，不接管确认或管理目录 [C1315][C1321][C1322][C1323][C1330][C1340][C1354][C1361]。

**下一接点。** 须由原生产方指认原代锁的实际实现、首窗前接入位置、已验原包及原预测引用和同窗目标投递来源。只有应用切片、重建的窗口副本或事后补读路径时，不能套用这个直交接头。原域权限、资源核实、读端独立持有以及实际安装身份仍按原流程确认。新程序在原清单外，需受托方在使用前核程序身份，不能把前段软件清单的通过当成本件已部署 [C1301][C1304][C1309][C1316][C1349][C1354][N01]。

## 2　增量验收计划与首证 [C1357][C1359][C1361]

PLAN_RUNTIME.tsv 共 22 行性质，每行给出来源、正例、单项反例、脚本与事前摘要。首轮台北 10:36:12 至 10:36:21，在 T5 以 python -IBS -X utf8 执行本目录 test_producer.py 一次，退出 0。records/before.txt 和 records/after.txt 的七件逐项相同。新增源码与手例的逐行差异另见 producer_add.diff [C1354][C1357][C1358][C1359][C1360][C1361][C1362][C1365]。

- records/first.txt 第 1–73 行核了 origins.tsv 52 行、三对回执、两技能、软件索引、原签名衔接、引用保留和五项投影错误。第 74–294 行只用人工控制驱动和占位对象，正常两窗原序交付，失败窗保留 None 与原 mask 原因。缺锁、错代、布尔假零、安装偷跑、缺回调、取后游标不动、取后撤回、错窗、缺成员、逆序、错账、换等值副本和缺三元字段均在投递前中止。取数中断不再取，归还不明保留 HOLD [C1355][C1357][C1359][C1361]。
- 第 295–306 行使用原 writer29i._Session 和人工主机，在第一个人工 push 处按计划抛错。只取一次，主机先归还，生产方再归还，各一次，保留 HOLD。共 17 组生命周期手例再入均被拒，没有新增事件。没有执行真实 Host241 或 Capture、构造主件、读端核回、实物访问或真实授权。本机手例无法证明真实锁的跨进程互斥和来源身份 [C1315][C1357][C1361][C1365][N01]。

## 3　前提与破坏性命令扫描 [C1363][C1364][C1365]

本轮 Codex 工具调用与编辑记录的限定底单为 records/commands.json。列 62 个文件的前提节号、背景或工具，按 prefix 与 cmd 还原 30 条 PowerShell 调用，另列六次直接新增。未缺预期本机交件，外部仍未核实的来源单列，未据此推断现场缺文件。无站端调用、SSH 记录或服务器观察。本机 audit_runtime.py 退出 0，原始输出 records/audit.txt。命令头与两份新增源码的调用扫描未命中所列破坏性或远端动作，新增差异与原文相符 [C1303][C1358][C1363][C1364][C1365]。

手工复核动态位置。producer29i.py 第 129 行仅结束局部 item 引用，其余 acquire、install、take、push 和 release 本次仅用人工对象。test_producer.py 第 28 行仅执行已核的生产接头和上次写端两份普通代码，未调原冷装。第 33–47 行读普通证据、技能及代码，第 261 行独占新建本轮输出。扫描不展开解释器和原工具内部，不含快照后的底单、扫描程序与记录、交接及门核回执新增和读回。原 v6 工具依设计核普通绑定和相邻版本名 [C1315][C1317][C1354][C1357][C1363][C1364][C1365]。

SUPERSEDED-OK PLAN.md 只取统筹 pair29i 对两条旧例的原定范围，新增计划另立 [C1311][C1359]。
SUPERSEDED-OK pair.py 仅作上次统筹人工联调来源，未重复执行 [C1312]。
SUPERSEDED-OK first.txt 原统筹 pair29i 与本轮 runtime 的首证分别存放，分别支持旧联调与新边界 [C1313][C1361]。
SUPERSEDED-OK scan.txt 只取原统筹 pair29i 的既有扫描，本次另有本岗扫描 [C1314][C1365]。
SUPERSEDED-OK host29h.py 按写端原清单取 edge_29h 版，保留原停点 [C1316][C1320]。
SUPERSEDED-OK parent.py 取原清单中同一 Receipt 与 Scope 的定义 [C1316][C1323]。
SUPERSEDED-OK host13.py 取原入口已固定的主机版本 [C1316][C1324]。
SUPERSEDED-OK join_pc.py 只沿原软件清单固定的有序头实现 [C1316][C1326]。
SUPERSEDED-OK join22.py 按已固定版本核原推送位置及失败窗处理 [C1316][C1328]。
SUPERSEDED-OK fullpass.py 取原清单内保留失败窗和原行的实现 [C1316][C1330]。
SUPERSEDED-OK inpass.py 取原清单内原预测字段定义 [C1316][C1331]。
SUPERSEDED-OK flow.py 取原清单指定的键序验证 [C1316][C1333]。
SUPERSEDED-OK chain.py 仅为原人工程序的投递形参出处 [C1336]。
SUPERSEDED-OK synthetic_r3.py 只沿已核普通软件路径与摘要，未调用人工程序 [C1337]。
SUPERSEDED-OK post.py 原清单指定的 Capture 版本 [C1316][C1340]。
SUPERSEDED-OK roundtrip_r3.py 原写端指明的演练调用形状，未运行 [C1343][C1345]。
SUPERSEDED-OK integration.py 只核原 Pairs 回调的引用交法 [C1346]。
SUPERSEDED-OK TREE.tsv 按 ref22 原摘要只取软件来源，未借旧树指定现场版本 [C1337][C1347]。
SUPERSEDED-OK pairs241.py 依 ref22 的已核摘要追原写入接口 [C1337][C1348]。
SUPERSEDED-OK bridge.py 依 ref22 的已核摘要区分应用切片和完整预测 [C1337][C1349]。
SUPERSEDED-OK actions.py 依 ref22 的已核摘要只取应用程序输出结构 [C1337][C1350]。
SUPERSEDED-OK ledger.py 按 TREE 的原件核轨迹三元组来源 [C1347][C1351]。
SUPERSEDED-OK control04.py 按 TREE 的原件核已有账本的提供位置 [C1347][C1352]。
SUPERSEDED-OK adapter.py 此处只指 TREE 所列 wfledger 校验器 [C1347][C1353]。

```claims
C1301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96
C1302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt | b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b
C1303 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1304 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1305 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21
C1306 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1307 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\HANDOFF_P09_29I.md | c490a9d9c74a9d963a3a728c06f243b21a5a9dbdb94d76957e6f3f5c26e16268
C1308 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\CLAIMS_HANDOFF_P09_29I.txt | a43940ea413327a7678becaa210038f87a2b7c4791daafaadf0757ccffbc71e3
C1309 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\HANDOFF_P09_NEXT_29I_r2.md | 48d4bda2ec370cd14d9c6c8a0e8ca37af84760a70c9251db8ae49989dc565181
C1310 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\CLAIMS_HANDOFF_P09_NEXT_29I_r2.txt | bedc7b6af85c107fa60cad474bad3962191ceffde1700aecb1549cf3c17cd9ab
C1311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\pair29i\PLAN.md | 09811c7689612ca0eec87f73dc23c6ad9605edad2bc1290acfb2ad30b639facc
C1312 | sha | T5\cl_mainline_coord_resume_20261226\takeover\pair29i\records\pair.py | 86967342347bd0558c7b3080ffe07bb222f7de2f7ac03ca1e8c5f45e253c0b9c
C1313 | sha | T5\cl_mainline_coord_resume_20261226\takeover\pair29i\records\first.txt | 94a549338b03d8ce2e9b036770a3471be6eaa48b29b905973b80621757a15127
C1314 | sha | T5\cl_mainline_coord_resume_20261226\takeover\pair29i\records\scan.txt | 040e9ccf5759099334573410fe68859971731799f9d8081ad1f2e4dd4654b02a
C1315 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\writer29i.py | a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e
C1316 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\DEPLOY29I.json | 34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7
C1317 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C1320 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\host29h.py | 6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65
C1321 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C1322 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1323 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C1324 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C1326 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\join_pc.py | 3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38
C1328 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\join22.py | 3e40f3ea5bba16c36e2b84372a09f62f7bd69947ccd4d07fe67fed5028379c78
C1330 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\fullpass.py | 35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b
C1331 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\inpass.py | 86ddd6213c4f736973a382b36d06c724a4a2f6d6fc6ed5af70d99a2425de9106
C1333 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C1336 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\chain.py | 1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f
C1337 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\synthetic_r3.py | f037bf1f90193a43c253f1778ec7050f76084543b32a3f511422e85b35019c22
C1340 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\post.py | be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7
C1342 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REPORT_WF_EVIDENCE_LINKS_PC_20261228.md | 2a7b3b1c042d227d0a290ae5e4bcbaa28583711b815db058baa93d422ac968ad
C1343 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\HANDOFF_P09_29H_r2.md | e0c7387eef99f1c47164a2e4d378dccd0ce79939a0b9968af7960400760a3bd3
C1345 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\roundtrip_r3.py | 08a2719f05dd2ac7867adcd3517a78f3878faff71e1bec94c32ceb656f46d848
C1346 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\integration.py | 9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311
C1347 | sha | T5\cl1306_keyan10\nuplan\TREE.tsv | 0b50e750647e09514b75fc96e7b72148fa2321239f4a8d7790bb797fbd350c83
C1348 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\pairs241.py | 52212af5484f08a172b1dd1340ee6c4beb495a17620840484246d6efa23db776
C1349 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\bridge.py | 40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d
C1350 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\actions.py | 84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2
C1351 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C1352 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C1353 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C1354 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\producer29i.py | ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4
C1355 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\origins.tsv | e221c49b9171bec54b2c8609aa4faf174500bacdf4ae1c7c0c10ef961d0c0429
C1356 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\records\step0.txt | 86deff5ec4747213724b17d4f77d606c7de7946271308a769054af6222e81bb3
C1357 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\test_producer.py | 74004143605e7669a63a01c73b3f7dd00d69aa99560d1d675b135e5a06e99574
C1358 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\producer_add.diff | 6d1f43fcd3240ccaef120ffe7a606963bac0e770eccf422b2f95328fbc4b4c4d
C1359 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\PLAN_RUNTIME.tsv | fa2188a2f7387923a4b94b2a9e42e6cee4a73149630373181f47700147982b34
C1360 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\records\before.txt | d549cbdfbd873e6e0d1d331823dd572ca191c6921de9c6064583afc132129749
C1361 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\records\first.txt | dc7eb27bf8d22ccc3aa3654db63602799e380d1ab9b02e1f4be8cfbb2c3de5b1
C1362 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\records\after.txt | 870ec63fe26838822f707f6e57222f8de6215817d716653c0fdf165b4aecdb0d
C1363 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\records\commands.json | c262e0f7484cde56bfb48aca6a3741301ea43f117d798bf10cae3a56198f7599
C1364 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\audit_runtime.py | fe0e40f64b820ba2d29748f3f8cda7015a8dfefde05d9c11423e3a6e533fa1ee
C1365 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\records\audit.txt | d838857e08c75a248a4e2f66f41b5bc78b8730230624b0a9a954dceef618d66f
C1390 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C1391 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 仅限本机工程与人工边界。未查站端安装、真实来源、认证、权限、资源或实物，未调用评分或独立签收。
```
