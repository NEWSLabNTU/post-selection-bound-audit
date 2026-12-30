# P09 主机及写端　29J 第 1 项　生产方首窗交接 [C1401][C1403]
Tier 1 - 用应用切片或事后副本冒充本窗原预测会错接输入，本机只交未应用差异，保留原程序可复核 [C1401][C1406][C1423]。
Action: none
台北 2026-12-29 11:00。**补充分析，非登记终点。** 本轮找到原写端的准确接收点，未在点名软件中定位有权提供整窗的生产锁持有人。生产方可在原同步 take 返回前使用 live29j.py 第 4–41 行。需要原预测引用和独立同窗目标来源同时在场。未触发服务、改原件、读标签、评分或取得现场权限 [C1354][C1401][C1420][C1422][N01]。

## 0　前提与第零步 [C1401][C1402][C1404]

派单相邻旁证记载的填时后正文摘要与原单相合，末行为 RESULT: PASS。本岗收到的七件逐一核符。原任命把主机及写端归本岗，独立保管不移交。前件部署候选、原 29I 第 2 项及核回表明本机交接已做，首证只证明人工调用次序。本次未见与这几项派单理由相反的原证。按第 07 版 research-core 与 research-analysis、核对纪律 v4 办。未重做原装载、接头生命周期、四回执或撤回验收 [C1306][C1309][C1361][C1401][C1402][C1403][C1404][C1405][C1406][C1407][C1411][C1417][C1431][C1490][C1491]。

**前次辅助命令及处置。** 首次 PowerShell 在给辅助变量 host 赋值时返回 1，未执行后面的比对。first_stop_29j.json 保留原命令及首次输出。Get-Variable 显示 Host 为 Constant, AllScope。统筹在本会话解除该项后，先留原因和范围，只把变量定义和同一引用改为 p09HostSource。两版文本、逐行差异、原值诊断、新输出及返回分列于 records。新版只执行一次，返回 0。审计将首版与原命令逐字比，核改名两处、名单与正文未变，29 个摘要逐项相合。最后的目录存在值仅反映首错留痕目录已经建好 [C1404][C1411][C1412][C1413][C1414][C1415][C1416][C1417][C1418][C1431]。

## 1　能定位的首窗边界和确缺的源端 [C1315][C1354][C1420]

原清单的 48 份 Python 软件加 13 份普通关联源码，按固定文件逐一核摘要并静查定义与直接调用。locations_29j.txt 逐一列出来源、摘要和位置。未导入其业务模块。查找覆盖所列名称和参数特征，无法解析动态注入的外部调用或证明现场有无某个文件 [C1316][C1419][C1420][C1421][C1431]。

|时点|原件及行|结论|
|---|---|---|
|首窗还未取|host29h.py 130–153、writer29i.py 184–206、producer29i.py 82–112、114–126|原 current 对 before_attempt 放行才调用 acquire(order)。原物理租约独立进入，Capture、Host 装好后才向持有人 install(order)。第一次取前 _at(0) 核同代与零位，此时调用者不持有首窗内容 [C1315][C1320][C1321][C1322][C1354]。|
|已取回，尚未送给主机|producer29i.py 125–128、49–63|第一个 take 返回时 item 已含目标、掩码、原因和三颗结果。第 127 行核位置为一，第 128 行调用 _deliver。其第 63 行调用 push 之前，完整字典及同窗字段同时可见。它是可核的首个接收位置。更早的取数和原子推进在注入的 take 内，没有该实现的原证 [C1354][C1420]。|
|消费及交还|service_link.py 131–154、162–187，connect29.py 79–99，producer29i.py 133–137、147–170|第 140–145 行把本窗交 Capture，原 Host 消费。第 162 行的 acquire 在整批之后，只管已捕获对象。正常已借两端时先还物理租约，后由原 finally 还生产锁，未明不得认定完成 [C1315][C1321][C1322][C1324][C1354]。|

**为什么现件不能补出上游。** control04.py 第 224–247 行核账，ledger.py 第 73–114 行的 Ledger 保存索引，read_predictions 会开独立分片。过去的前向第 27–70 行逐窗按批写单账，adapter.py 第 74–93 行以零填充未来占位。ref22/bridge.py 第 33–39 行在单颗应用中只返回动作类别、截取的二维模式及概率，未交原 Top-1。pairs241.py 第 82–125 行保留窗口行和私域选择引用，未提供整批的同窗目标投递器 [C1347][C1348][C1349][C1351][C1352][C1353][C1408][C1420]。

host13.py 第 38–41 行和 join22.py 第 91–103 行已经在消费。same_pass.py 第 47–71 行复制切片，post.py 第 49–85 行先调用主机，后留副本和系统原因。下游 system_reasons 依赖本窗处理，首投前只能原样传输入的 reason、mask_accepted、mask30 和各颗缺失 None。不得提前算出每颗事后原因。链路示例 chain.py 第 49–51 行、integration.py 第 67–72 行和 roundtrip_r3.py 第 43–47 行是人工目标或人工掩码，均未执行 [C1324][C1328][C1330][C1336][C1340][C1345][C1346][C1409][C1420]。

## 2　最小源码增量及生产方责任 [C1354][C1422][C1423]

producer29i_live.diff 只在原 producer29i.py 的 from_staging 与 _deliver 之间加一个纯函数。live29j.py 给出同一函数的独立源码。只选一种装载形式，由受托方在使用前核准新软件身份。差异未落原件，原 49 件清单不覆盖本增量。没有新增入口去取账、查标签、建锁或自签 [C1309][C1316][C1354][C1422][C1423][C1427]。

生产方在**原有**同步 take 内，本窗三颗结果与目标都已按原授权取得、尚未调用任何主机 push 时，使用以下返回表达式。真实持有人继续负责锁内每窗一次的位置推进，返回前须完成。禁止先投递再返回。本例仅给接口，未替缺失的生产方虚构文件名、锁或授权 [C1315][C1354][C1422][N01]。

```python
return from_live(key, predictions_by_seed, target_xy, mask_accepted,
                 mask30=mask30, reason=reason, window_id=window_id,
                 slot=slot, sources=sources)
```

- 原生产方按本代真实位置给出 slot，含义是本窗取前的零基序号。按原序交三组 (seed, ledger, row, result) 构成的元组 sources。row 为当次实际使用的行，result 为该行真实结果三元组或明确缺失的 None。predictions_by_seed 是本窗原序字典。新函数要求两处结果引用相同、行与原索引同一对象。原 _deliver 再与原包、登记顺序及每颗摘要相核。不得从预期包反填来源 [C1322][C1348][C1351][C1354][C1422]。
- 目标方独立交 key、window_id、target_xy、mask_accepted、mask30 和显式 reason，正常时 reason 为 None。新函数按原三元键和窗号核对，不从轨迹推断真值或从掩码重判失败。非缺失预测只核动作轴、六模式、完整 60 帧五通道、概率轴和原 Top-1 轴，拒绝应用切片。原数值、有效性与失败判定仍归原程序 [C1326][C1328][C1330][C1333][C1348][C1353][C1408][C1409][C1422]。
- 实接仍须原生产方指认 acquire 的实际持有人、binding、valid、position、install 返回的 take 及 release 的实现和有效期，说明哪个原回调保留了这些来源引用。原持有人还须保证同代排他、输入在借用期内不变、取前位置与投递不可交错。形状与引用相同无法证明来源经过认证，亦无法查出在传入两处前已一起被替换的对象。只有切片、事后副本或账后读取入口时，不能接此返回表达式。独立核回仍属原读岗 [C1316][C1354][C1401][C1403][C1420][C1422][N01]。

## 3　增量验收、前提底单与命令扫描 [C1424][C1425][C1429]

PLAN_29J.tsv 逐项列脚本摘要、来源、正例及单字段反例。只在本机内存将增量与固定前件对齐，运行新增函数和原 _deliver 至人工观察函数。两例分别为正常窗和带原缺失及掩码原因的失败窗，均仅送达一次。11 个反例覆盖错引用、错绑定、错误轴、漏传原因及负位置。均在转换处按计划拒绝。没有实体数组内容，未实例化真实保管者或主机。首轮程序退出 0，五件运行前后摘要一致。原证见 records/first_live.txt 第 1–24 行 [C1354][C1422][C1423][C1424][C1425][C1426][C1427][C1428][C1431]。

前提底单为本会话受理 29J 至静态定位记录读回的 records/commands_29j.json，含 30 次本机命令、六组新增及 94 个逐项分类的文件。依据原调用前缀及正文、直接新增和静查输出生成。没有应交而缺的本机文件，缺失现场证明列在第 2 节。无远程命令、服务器观察、SSH 记录。audit_29j.py 的原样扫描附在 records/audit_29j.txt，核了命令头、辅助程序、三份新源码调用、脚本差异及原始结果。已知首错单列，未命中所列破坏性或远程操作 [C1404][C1411][C1416][C1429][C1430][C1431]。

手工补齐动态处。locations_29j.py 第 72、111 行只读具名软件并独占写新记录。check_live29j.py 第 33 行仅在内存编译已核旧源码与新增函数，第 77、95 行仅转人工引用和观察送达，第 109 行独占写首证。扫描不展开解释器和 v6 内部，不含快照后的底单、审计、本文、门核回执及其读回。原门工具按原设计检查绑定及相邻版本名。没有接站、安装、申请、读取真实输入或推送 [C1317][C1419][C1424][C1429][C1430][C1431][N01]。

SUPERSEDED-OK REVIEW_RELEASE_07.tsv 沿本次第 07 版发布表核技能身份。 [C1306]
SUPERSEDED-OK HANDOFF_P09_NEXT_29I_r2.md 只沿上轮有效修订稿核 49 件构成。 [C1309]
SUPERSEDED-OK writer29i.py 沿原写端装载器核实际调用顺序，不重新装载。 [C1315]
SUPERSEDED-OK DEPLOY29I.json 沿原装载清单核源文件范围，本轮未改。 [C1316]
SUPERSEDED-OK gate_all.py 沿前件同一 v6 总入口，仅核本文。 [C1317]
SUPERSEDED-OK host29h.py 按原清单选 edge_29h 版。 [C1320]
SUPERSEDED-OK connect29.py 取原装载的物理租约交还程序。 [C1321]
SUPERSEDED-OK service_link.py 保留消费端原授权时序。 [C1322]
SUPERSEDED-OK host13.py 原清单的主机入口，限定消费时点。 [C1324]
SUPERSEDED-OK join_pc.py 取原装载的独立键和窗号定义。 [C1326]
SUPERSEDED-OK join22.py 原清单固定的掩码处理顺序。 [C1328]
SUPERSEDED-OK fullpass.py 沿用原失败窗及原原因的处理。 [C1330]
SUPERSEDED-OK flow.py 取原清单内的有序键核对。 [C1333]
SUPERSEDED-OK chain.py 只查先前人工调用位置。 [C1336]
SUPERSEDED-OK post.py 只取原清单内 Capture 版本。 [C1340]
SUPERSEDED-OK roundtrip_r3.py 只查原人工调用参数。 [C1345]
SUPERSEDED-OK integration.py 只查原人工目标来源。 [C1346]
SUPERSEDED-OK TREE.tsv 仅用原索引对应的普通软件。 [C1347]
SUPERSEDED-OK pairs241.py 沿 ref22 的原包行引用。 [C1348]
SUPERSEDED-OK bridge.py 只核原单颗应用切片。 [C1349]
SUPERSEDED-OK ledger.py 取原索引指定的 Ledger 实现。 [C1351]
SUPERSEDED-OK control04.py 取账本构造处的原代码。 [C1352]
SUPERSEDED-OK adapter.py 只取索引中 wfledger 版的原轴定义。 [C1353]
SUPERSEDED-OK producer29i.py 前件提交的接头保持原字节，本次差异未应用。 [C1354]
SUPERSEDED-OK first.txt 只作 29I 已过边界的首证。 [C1361]
SUPERSEDED-OK NEXT_RUNTIME_PRIMARY_29I.md 只查前轮授予的生产接头范围。 [C1405]
SUPERSEDED-OK HANDOFF_P09_RUNTIME_29I.md 仅作既有生产接头及缺口依据。 [C1406]
SUPERSEDED-OK CLAIMS_HANDOFF_P09_RUNTIME_29I.txt 只取与前件填时后正文相合的原旁证。 [C1407]
SUPERSEDED-OK history.py 仅取同版 wfledger 的维度原常量。 [C1408]
SUPERSEDED-OK same_pass.py 沿原清单中 S3 的复制位置。 [C1409]
SUPERSEDED-OK first_stop_29j.json 原命令首次失败的原据，保留不替换。 [C1411]
SUPERSEDED-OK source_lookup_v1.ps1 首次错误命令仅留证，不再执行。 [C1414]
SUPERSEDED-OK source_lookup_v2.ps1 仅修变量名后的同范围单次核对。 [C1415]
SUPERSEDED-OK lookup.diff 只对原辅助命令与修订命令做差异。 [C1416]
SUPERSEDED-OK lookup_v2.txt 本机修名后的原样输出，与退出记录配套。 [C1417]
SUPERSEDED-OK lookup_run.txt 修名后调用的前后摘要及退出，与输出互补。 [C1418]
SUPERSEDED-OK locations_29j.txt 本轮静态源定位原始输出，与退出记录配套。 [C1420]
SUPERSEDED-OK locations_rc.txt 定位程序返回与原始输出互补。 [C1421]

```claims
C1306 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1309 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\HANDOFF_P09_NEXT_29I_r2.md | 48d4bda2ec370cd14d9c6c8a0e8ca37af84760a70c9251db8ae49989dc565181
C1315 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\writer29i.py | a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e
C1316 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\DEPLOY29I.json | 34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7
C1317 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C1320 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\host29h.py | 6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65
C1321 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C1322 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1324 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C1326 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\join_pc.py | 3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38
C1328 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\join22.py | 3e40f3ea5bba16c36e2b84372a09f62f7bd69947ccd4d07fe67fed5028379c78
C1330 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\fullpass.py | 35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b
C1333 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C1336 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\chain.py | 1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f
C1340 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\post.py | be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7
C1345 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\roundtrip_r3.py | 08a2719f05dd2ac7867adcd3517a78f3878faff71e1bec94c32ceb656f46d848
C1346 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\integration.py | 9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311
C1347 | sha | T5\cl1306_keyan10\nuplan\TREE.tsv | 0b50e750647e09514b75fc96e7b72148fa2321239f4a8d7790bb797fbd350c83
C1348 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\pairs241.py | 52212af5484f08a172b1dd1340ee6c4beb495a17620840484246d6efa23db776
C1349 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\bridge.py | 40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d
C1351 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C1352 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C1353 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C1354 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\producer29i.py | ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4
C1361 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\records\first.txt | dc7eb27bf8d22ccc3aa3654db63602799e380d1ab9b02e1f4be8cfbb2c3de5b1
C1401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ENDPOINTS_29J.md | 7bd627ae2da17daa26db511337fbb61b826ecf4fcffaf33a59906204adcaf936
C1402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ENDPOINTS_29J.txt | 8c9b7983911cf169a6bb74345d6bda5525eb14ab0ece56b9e07807f8de58f276
C1403 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1404 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1405 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96
C1406 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\HANDOFF_P09_RUNTIME_29I.md | 20b56cc00f09ea078dff0d6190fc393af8783d766bfb1fb1a2c83537fbe2652a
C1407 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\CLAIMS_HANDOFF_P09_RUNTIME_29I.txt | a2e1542063c8c6bc1a5999acc821a87d9163aec0e81d3b18b59142c197e22dce
C1408 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C1409 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\same_pass.py | 0ad630ae77707e0c5f335529980bc46bd7364c89400c7f46062609b863aecb7c
C1411 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\first_stop_29j.json | 32a5e677bf7242d2e326ba793eea852bf50125714b28b2e494e976ea910dc972
C1412 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\diagnosis_29j.txt | 0e6a945edac5dcb60bc5ac661485cce612dfb926a63d768a1fa9c16a1220b396
C1413 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\e_before.md | 798776e0581ee5d950743a03a8fb06a4e7e6b6199a207c19ed9590e4b0eb3977
C1414 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\source_lookup_v1.ps1 | 1a6fcce460fc0b70de0867f8b8d9c7b648af851e0ba78fd1ecf02a5f65efe5ea
C1415 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\source_lookup_v2.ps1 | fa39b83a170201a9dc925ee8d82d499cce9560b093631318b98f0081c5b7e91d
C1416 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\lookup.diff | ea9628a133eeeeb98a8f00851ade469d4316a4054da67313e4b24ebc3050d83f
C1417 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\lookup_v2.txt | efb59c0d6d116a3ed862faca6b9422ba0fd6db40e4038ef9b78c53442a702451
C1418 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\lookup_run.txt | 66768ef34f12065feefd9930906b3c16a44212e63b73ae02ce7c640594b498d0
C1419 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\locations_29j.py | 981c3469dcbe175408609ce2a063ccde40a101bbea9b3691c934d113c704942b
C1420 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\locations_29j.txt | ef272e6b3ba664e7aadff44329aa2294cadbb729b223745196e70e4ed3fbd52e
C1421 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\locations_rc.txt | 3f8703408176cdfe07642e8afb7076f7ba3b2ecb09adcbfcb3522556e684edfd
C1422 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\live29j.py | 3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8
C1423 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\producer29i_live.diff | da3b5aae7edc92fb1a1988cf63f1ac549908c73e48977c026429071d954a2bd6
C1424 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\check_live29j.py | 646bf7aa462f4fb9945e9738c84ab66fe486658f524e2288b40be63e7a953907
C1425 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\PLAN_29J.tsv | b6b7b3192a2692a292403a68a6dd78358acf02f318ebd33eb58c063073d95645
C1426 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\before_live.txt | dd5dcec04888200c1c59c5754f2087d1f4ab76973c18c1574e0036279596582c
C1427 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\first_live.txt | 7d3d5dd86ca403df8f3d515bea18d089ecd72b08cbdccab013630597310fd779
C1428 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\after_live.txt | 956ea08d00b898d103fab46e7e491c71ab75e0b1ad6cbdd13ce21fc370173625
C1429 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\commands_29j.json | fc0c939ce3f8e7952ca2e15c56153c0244ca2559fec2eaa6cfaab793c875e818
C1430 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\audit_29j.py | 07c3e201b21789e826d413cedd680bf7aab556bbff2f3028dd5250b511d4e904
C1431 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\audit_29j.txt | 729a666688d0bf16fed30dc9b8a532201e9ab83e287614500be14ad72f7b8c5f
C1490 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C1491 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 仅本机工程范围及现场尚未核实事项。未进入现场、未读真实输入或日志正文、未取得权限、未运行原服务及评分。
```
