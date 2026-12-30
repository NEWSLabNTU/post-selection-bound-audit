# Wayformer nuPlan P09 评分主件与独立回读交接　29A [C501][C504][C505]
Tier 1 - 接口误配会影响后续接入判断。保留原版和全部本机证据，可按原证退回审查 [C501][C503][C546]。
Action: none
台北 2026-12-29 00:22。**补充分析，非登记终点。** 现有 241 通道可证明传输回执的保存逻辑。正式评分的同号提交和独立核回仍缺两岗的部署及权限证据。本轮交可接代码、文件替身和缩量峰值，未接站，未触及研究实物，未发任何现场指令 [C501][C523][C531][C532][C533][C544][C545][C549][N01]。

## 0　第零步与验收计划 [C501][C502][C503][C540]

本次只接 29A 第 2 项。派单及其旁证、纪律全文和父端报告的四项指定摘要相合。派单、父端报告及后续服务报告三对均核填时后正文摘要及末行 PASS。release 07 的 research-core、research-analysis 两件与原核定值一致。原父端只交主件回读接口，后续服务以短样本验证跨进程读，失去确认后的拒绝仍在同一进程。未发现与本项派发理由相反的原据。其他主线、辅助项及旧例均不重复 [C501][C502][C503][C504][C505][C506][C507][C508][C509][C522][C524][C528][C529][C530][C541][C549][C550][C551]。

先列 PROPERTIES.md，再以 PLAN29.tsv 六行固定新增两项的验收脚本、摘要、预期来源与单错反例。记录见 records/before.txt、after.txt，首跑前后所列 13 件逐件同版。文件交接与缩量捕获在本机各调用一次，命令为 python -IB -X utf8 加各自脚本。两次实退 0，保留原输出和临时样本。差异 interfaces29.diff 只含新建两件接入代码和三件夹具，旧码不改 [C534][C535][C536][C537][C538][C539][C540][C542][C543][C544][C545][C546][C547][C549]。

## 1　可直接对接处和缺件 [C511][C513][C523][C534][C535]

**241 现状。** 142 原报告第 10 行仅能确认三账曾交 241。bootstrap241.py 构造 Station241。bind241_r4.py 第 87–114 行检查会话后保存并读回 ack 与 transport，phase.py 第 177–190 行分开处理通信和应用，末尾的 exchange_from_verified_bootstrap 仅接指定传输阶段。这些证据不能确认已有评分主件写端、按批独立读端或评分权。旧 roundtrip_r3.py 的提交函数只返回摘要 [C525][C531][C532][C533][C527][C505]。

**实际入口。** 将 file29 与 connect29 作为新接点单独核源，原 23 件及 service_link 原样保留。调用 connect29.run(service, lib, scope, packs, day, versions, observed, site, emit, authority=独立授权绑定, directory=原号指定私目录, writer_id=写端身份, reader=独立读端)。经原 service_link.consume 在首窗前安装 Capture，原 parent.run 进入修订 Batch，原 after_host22.complete 先取主件。输入只借用同一代，外层在 consume 退出后归还实际租约。不提供生产读入口或部署脚本 [C511][C513][C516][C517][C518][C519][C520][C521][C534][C535]。

**文件约定。** 在外部已独立授权、固定且独占的本号目录内，先以排他创建占用 attempt，再由 site.enter 取真实租约。占用后任何失败均留原号。原编码得到完整字节，各用途排他创建 body，刷新并同步后才写 commit。后者含整份绑定的摘要、用途、正文摘要和长度。回读只接受原号约束与用途，独立读端自行取得预期绑定与位置，调用 file29.observe，返回绑定、用途、标记摘要、体摘要和原字节。原父端逐一核回，主件确认后才进其他用途。单号永久排他依赖外部保证同号只分配一处且不被替换 [C511][C513][C534][C535][C544][N01]。

**两个提供者可分别给已有行政原证。** 以下只描述未接点，未执行任何查询。原 REQUESTS.json 的 S 项第 33–42 行列有十项外部服务 [C523][C505][N01]。

- **原 241 Wayformer 7b 评分主机保管岗**须指认首窗前真实进程、构造位置、已装版本与原三颗顺序和包身份的核验来源。提供原 Host、P7、编码、预测核验、保留与均值写端及前序回执核验，明确同号目录只能分配一次、真实占用和撤回、底层无可写别名与归还。已装原写端须能承接一次提交，若沿用既有写端，不能同时再写一份 [C504][C505][C511][C513][C523][C535][N01]。
- **原域独立主件核回保管岗**须独立给出批次、世代、用途、软件和成员等预期身份的取得位置、独立查址和授权读端版本、认证回执形式及未知提交的对账办法。写端的返回值不能兼作读端的来源。来证后先对照原绑定与十项外部身份，实际安装、接入和评分另循原令 [C513][C523][C534][N01]。

## 2　原始验收结果及适用边界 [C540][C544][C545]

**文件交接。** records/exercise29.txt 第 1–86 行。沿原加载器按清单核 23 件，只取既有虚构样本构造前段。十窗、三颗、每窗每颗 63 个动作。主件 primary 和后续 prior、forced、bilateral 各写一次完整合成编码，四个独立子进程分别按预置目录表核回，实退 0 且错误流为空。原父端通过身份、引用、体摘要和逐字节比对，保留同一主件引用。四体分别 316、106678、891、3498 字节，连预置目录表及管理件共 114817 逻辑字节。父端追踪分配峰值 8504549 字节，不含子进程 [C511][C512][C513][C514][C515][C516][C536][C537][C544]。

**一次性和故障。** 同一原输出第 81–153 行。正常完成和故意丢失主件核回两例中，新解释器均在再次占号时收到 occupied，文件大小、修改时点及身份不变。失去确认后没有后续操作和其他三份正文。另三例分别只缺完成标记、改变目录表世代或改变正文末字节，独立读端依次返回 incomplete、wrong attempt、commit binding，均未交正文。模拟端点为同一账户下的不同进程，只使用虚构身份和独立预置的同源手例，未证明生产权限隔离、真实读端认证、断电恢复或跨机原子性。夹具的完整编码只作字节比对，没有反序列化 [C534][C536][C537][C544][C549][N01]。

**首窗寿命。** 原生产者替身逐窗复用并改写输入。对首窗目标、掩码、三颗各三份预测和三份指标共 14 个对象保留弱引用及形状、类型、内容指纹。交接、主件提交前、主件确认、原列表清空后、归约返回和最后核回六处都可见且不变，成功归还后存活 0 个。只通过可写底层改首窗一项指标，视图仍只读，在主件前即拒绝。此证限首窗及六处检查，不能排除两次检查之间先改后还。真实持有人仍须保证全程不可变 [C511][C520][C535][C537][C544][N01]。

**缩量峰值。** records/scale29.txt 第 4–10 行。沿公开的 4817 窗，每窗每颗仅造一个动作，原 Capture 接到 14451 行指标。每窗按 3 × (6 × 30 × 2 × 4 + 6 × 4 + 2 + 3 × 8) + 30 × 2 × 8 字节核载荷，合计 23988660 字节。首窗至末窗保持可见，解除持有后拒绝借用。本机 tracemalloc 捕获段峰值 39557899 字节。这里未做全动作评分，也未测整个进程常驻量或现场文件分配。正式预算还要计原数组、归约、同时存在的编码与回读、外部服务和并发增量，不能由这两个分开测得的峰值相加或按窗数外推 [C505][C520][C525][C538][C545][N01]。

## 3　前提文件和破坏性命令扫描 [C547][C548][C549]

本会话按 29A 接单至服务原码与文稿工具末次静读逐次保留 40 条 PowerShell 调用、退出码及 11 件新增文件记录。records/commands_29a.json 按前提、背景、工具和节号列 46 项。另按 VERSIONS.json 逐件核 23 个原加载来源，有交集。旧父端和旧回读原证只读，旧故障专项沿交付所绑修订版，未执行旧验收。审计脚本 audit29.py 首跑实退 0。原始输出 records/audit29.txt 逐行列期望与观察、命令头扫描、五件新增程序的调用扫描及六个本机样本目录清单，指定的破坏性或网络调用未命中 [C503][C505][C514][C515][C516][C524][C526][C547][C548][C549]。

扫描只含本次直接调用和五件新增程序所列调用。动态装载限按摘要核过的普通程序与样本构造前段。子进程只运行 reader29.py。解释器和第三方库内部未扫描。快照后新增扫描底单、审计程序与输出、本文与回执和文稿工具输出，只核摘要、静读点名说明与原接口、运行本机审计及文稿工具。工具按原设计检查绑定及同源。未核现场、未运行 142 前向，无服务器调用与读数。第 1 节所列缺项均为当前证据未覆盖，未据此声称原端缺文件 [C501][C510][C536][C537][C547][C548][C549][N01]。

SUPERSEDED-OK after_host22.py 取原 23 项版本清单指定的主件边界 [C516][C521]。
SUPERSEDED-OK post.py 取原版本清单指定的捕获器 [C516][C520]。
SUPERSEDED-OK roundtrip_r3.py 仅作前一交付所引的历史接口证据 [C505][C527]。
SUPERSEDED-OK bind241_r4.py 仅核原通道 r2 的绑定和传输回执，未迁移到评分 [C532]。
SUPERSEDED-OK phase.py 仅核原通道 r2 的阶段逻辑 [C533]。

```claims
C501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C502 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C503 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C504 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\REPORT_WF_PARENT_PC_20261228.md | 9ec598bc33369953dca7e44c250b29b06a5a0c4b3be149fd63d782e0a51a5544
C505 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REPORT_WF_EVIDENCE_LINKS_PC_20261228.md | 2a7b3b1c042d227d0a290ae5e4bcbaa28583711b815db058baa93d422ac968ad
C506 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\CLAIMS_REPORT_WF_EVIDENCE_LINKS_PC_20261228.txt | 247c5e947547a9846c2a08fdd0ca7e43175500b55936517b598e5f8705d0e6de
C507 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C508 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C509 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C510 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C511 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C512 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\sample.py | 988e1e4f21558b590ca29d49a65b7328121e42dc5a90a26d899e317cfcb01a41
C513 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C514 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\prove_service.py | 422e5c2ca168cebd6a65f0984dad3300e37c05389dafe79126d17d90476d0246
C515 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\toy_read.py | d88b33a1597c37c611050128cb2ba8b10c52b624ebb453e79ed12c7c0a5c6736
C516 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\VERSIONS.json | 4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8
C517 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\join_pc.py | 3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38
C518 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\three_join.py | 089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea
C519 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\final_join.py | f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e
C520 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\post.py | be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7
C521 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C522 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\CLAIMS_REPORT_WF_PARENT_PC_20261228.txt | 277109fb9aaa86e30040bdf4ff69e3fa4ea89c8875ffae0dc6b2d51f190e8cea
C523 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REQUESTS.json | 4ae4701eb877e493c89fd344908e1849752d4248bb20abbbacf742ca2b7a14b7
C524 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\records\service.txt | ce828e11af11548de07178f26dfe2c57b047fb6970171b6c50ec8145606a4be6
C525 | sha | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_20261225.md | 39c07f8c25881fa5c70d2f232b4733930af3eacb32e8ff38b1db67c7860aa012
C526 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
C527 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\roundtrip_r3.py | 08a2719f05dd2ac7867adcd3517a78f3878faff71e1bec94c32ceb656f46d848
C528 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WF142_PARENT_JOIN_PC_20261228.md | 19676a421e7bc3483a40d5be5501b23331bc669e9bdc7ddcc52beeee790b44f6
C529 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_ROLES_20261226_2030.md | 5b9ba0f91ea9ee891d52cb8e6b730a9d8fbcf0e9332acff142e4dc23bd15ce4b
C530 | sha | T5\cl_mainline_coord_resume_20261226\takeover\BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md | 71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4
C531 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service241\bootstrap241.py | e595d37c1807cc93af81d646da1c5d3ab43f557ac2618e38afabecb26b96adf0
C532 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\bind241_r4.py | 6cb0ceb9c8ac2d0ada718e6bcf5d824376ac6125af9aaf874143d5100bdefa7e
C533 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C534 | sha | T5\cl1331_wf_nuplan_142\primary_29a\file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C535 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C536 | sha | T5\cl1331_wf_nuplan_142\primary_29a\reader29.py | 39dc00b46e41c3830265c53e66bc8772dee5cfd513790c08c1c7db5ad094876a
C537 | sha | T5\cl1331_wf_nuplan_142\primary_29a\exercise29.py | 4b8d26888c1dfe0f5e289edc5821a31c4ae059caffcfa21be5cd3528f4545e33
C538 | sha | T5\cl1331_wf_nuplan_142\primary_29a\scale29.py | 8ded64f19f0bc5e8b09c088da92b246fd8ec558a247b882032d39436fc7b62a2
C539 | sha | T5\cl1331_wf_nuplan_142\primary_29a\PROPERTIES.md | 0523ac587f6f2c10ce8fc7eb68bfb889ff3254a47b72dcc234f657d0b794fbe2
C540 | sha | T5\cl1331_wf_nuplan_142\primary_29a\PLAN29.tsv | 02f5d66d09aa5fac4c2fda83f595c18e3483eee6fd806c3cda41fa07f4667314
C541 | sha | T5\cl1331_wf_nuplan_142\primary_29a\records\step0.txt | b069a00fcfd9b08be37bdc337199119d36febf2e11ceb22eab9b2426b6b8a449
C542 | sha | T5\cl1331_wf_nuplan_142\primary_29a\records\before.txt | 236993b739c3d19d12b737d941629a90d1a405150086bbc7a60e6116563ca245
C543 | sha | T5\cl1331_wf_nuplan_142\primary_29a\records\after.txt | 236993b739c3d19d12b737d941629a90d1a405150086bbc7a60e6116563ca245
C544 | sha | T5\cl1331_wf_nuplan_142\primary_29a\records\exercise29.txt | a6630f5b9b66fe361361c659be5ce6f29dfbdab5e4651877da532a905d2255df
C545 | sha | T5\cl1331_wf_nuplan_142\primary_29a\records\scale29.txt | 7b36921058f94ce365801f0501a96500f7bf7503b1cd5e72b2eb59e967db4621
C546 | sha | T5\cl1331_wf_nuplan_142\primary_29a\interfaces29.diff | 2c732e5948fc91fbe97139b29f30d2aca45fb0882523c6f439e70aef984b9d87
C547 | sha | T5\cl1331_wf_nuplan_142\primary_29a\records\commands_29a.json | a97d6487feccd8b1f1b69a1be9ea4c5287e1ddb01cee1f458c95f2ab3455829a
C548 | sha | T5\cl1331_wf_nuplan_142\primary_29a\audit29.py | 613127f087c3930414e1dcdd52b0193bf57b74e6d046260d68c918620a43ca3d
C549 | sha | T5\cl1331_wf_nuplan_142\primary_29a\records\audit29.txt | 91fd44c91e8fb884c5972c46a1cacfa92348d73e39cd94811eda721455c24265
C550 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C551 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本机文件制接入的适用边界与建议。真实安装、授权、介质、独立身份、有效时限与正式预算均待原保管端举证。
```
