# Wayformer nuPlan P09 评分写端与分阶段预算　29D [C601][C606]
Tier 1 - 误计会影响现场资源判断，保留原版、分项与原始输出供复核 [C601][C603]。
Action: none
台北 2026-12-29 00:37。**补充分析，非登记终点。** 已补同进程长度计量与分阶段预算。按每格掩码 1 字节、指针 8 字节这一条件，供体汇集时已列项目为 25974144144 至 26088779664 字节。尚缺工作区、主机原有驻留量与读端资源等，不能据此给出整机峰值或放行结论。本机未接站、未读研究件、未评分、未发前向 [C601][C632][C633][C641][C662][N01]。

## 0　第零步、版本和验收计划 [C601][C602][C603]

仅接 29D 第 2 项。派单与旁证、原纪律、29A 派单与旁证、29A 交付与旁证共七件摘要相符。三组均核对填时后正文及末行 PASS。第 07 版 research-core 和 research-analysis 两项相符。未见与本项派发依据矛盾的原件。原意与原边界沿用，其他主线及辅助均未动 [C601][C602][C603][C604][C605][C606][C607][C621][C622][C623][C638][C662][C663][C664]。

原缩量只覆盖每窗每颗一个动作的捕获。原文件制验收另证四用途逐件读回和失去确认后的拒绝。本次两者只引原输出，不重做，不把缩量追踪峰按比例放大。原装载依据为 VERSIONS.json 的 23 项和对应父端、服务适配，旧 pins.tsv 只作历史定位。实际计数取 142 报告第 10 行，不向下打开任何实物 [C606][C608][C609][C612][C613][C614][C615][C616][C617][C618][C620][C641]。

PROPERTIES.md 与 PLAN29D.tsv 八行先列正例、单错反例、预期来源和脚本摘要。实用文件为 budget29d_py39.py、writer29d_py39.py。因本机 Python 3.9 在首次执行前另存兼容版，原两草稿未执行，改动见 PY39_REASON.md 和 py39.diff。delta29d.diff 给出两件实用程序与两件夹具。两组验收独立运行，九件前后摘要一致 [C630][C631][C632][C633][C634][C635][C636][C637][C639][C640][C644][C645][C646][C662]。

## 1　评分写端的接法和未证边界 [C610][C611][C633]

在原接入位置构造一次 LengthMeter，调用 meter.run(connect29, service, lib, scope, packs, day, versions, observed, site, emit, authority=原授权, directory=原号位置, writer_id=写端身份, reader=独立读端)。沿用原返回。成功后才可在原域取 meter.lengths()。依次在 site.encode 与 reader.lookup 的既有返回上取正文长度，传回原对象，不重编、不补读、不留正文。固定向量有八个无符号长度，共 64 字节，另计对象开销。用途乱序、回体长度不同或缺一项时拒绝给出完整结果。等长内容仍由原身份、摘要和逐字节核验负责 [C610][C611][C614][C615][C633][C642]。

每次提交只计当前用途 k 的编码与核回体同时存在，按两个独立缓冲计 2B_k。主件确认后才能继续。先前用途在原 store 返回且无其他持有者时可释放，四对不同时相加。另计编码内部副本、读端进程、通道和旧结果。storage(lengths, allocation_unit) 另算一次占号、四体、四个提交标记。标记为 139 加用途名长度加体长十进制位数。按文件逐一向上取整，不含目录、预置目录表和旧存储。未知卷分配单元时不报分配量 [C610][C611][C614][C632][C633][C642][N01]。

**缺证分工沿 29A 第 1 节及 REQUESTS.json 的 S 项第 33–42 行。** 已有三账交付与通信核回仅作原背景 [C606][C618][C619][N01]。

- 原 241 Wayformer 7b 评分主机保管岗需指认首窗前真实进程、装载点与版本、三颗原包及顺序、原 Host 与 P7、预测核验、编码、保留与均值写端和前序回执核验。还需原号唯一分配、租约、撤回、不可写别名与归还机制，以及已计驻留与同卷承诺。已有写端如被采用只提交一次 [C606][C611][C615][C619][N01]。
- 原域独立主件核回保管岗需独立取得原批次、世代、用途、版本、成员及有序键预期，提供独立查址、读端身份与授权、同号认证回执和未知提交的对账办法。写端的自报、通信回执和软件安装都不能证明这些条件。两岗可以分别补已有行政凭据，当前未证实真实服务或读写权限 [C606][C610][C619][N01]。

## 2　按阶段估算内存 [C632][C641][C643]

以共享窗口数 W、每颗动作总数 A、每颗合法替换总数 R、全批掩码字节 M、指针字节 p 记。可用 Shape(W,A) 保留未知量，或由 dimensions 接收每窗动作数、额外候选列数和掩码元素字节数。profile 按成功路径列出 43 项的单位、系数、开始和末次共存阶段，15 个时点的已知字节、未定项与剩余项见 records/dimensions29d.json。local_terms 给出分处不同调用的临时项 [C632][C641][C643][C662]。

**捕获。** W 为 4817，A 为 4975485。每颗每动作轨迹按 6×30×2 个单精度数计 1440 字节，六概率 24，赢家索引 2，三指标 24。共享目标每窗 30×2 个双精度数计 480。三颗唯一逻辑载荷为 3×1490A + 480W + M，即 22242730110 + M 字节。掩码每窗 30 格，若每格 1 字节则为 22242874620 字节。此前已计入原驻留的同一份轨迹及概率或 P7 指标，可在 capture 中按逐颗动作分别抵 1464 或 24 字节一次。未证明共享时净增保留未知，较大底层分配另计 [C613][C614][C616][C618][C632][C641]。

**引用和主件。** 每窗持有 14 个数组引用，服务交接时另有两组，父端再持一组。正文核回时已列项为 22242730174 + M + 269752p + 2B_primary 字节，包含长度向量。检查点另有短时 14Wp 的引用槽。原数组跨过主件核回，直至后续最后使用且归还，不能按窗提前扣除。引用槽不重复计为数组副本 [C609][C611][C614][C615][C632][C641]。

**替换和供体。** 依清单中 three_join 第 134–178 行，额外列数 L 大于零时该窗有 32+31L 个动作，否则可为 1 至 32 个。R 为各窗 31L 之和。下界把 A−32W 向上取到 31 的倍数。若有替换，至少一窗含 32 个原动作，其余每窗至少一个，上界把 A−W−31 向下取到 31 的倍数。相应 R 在 4821368 至 4970633，系由总量推出的范围，未观测实际 R [C613][C632][C634][C641]。

供体三颗同时汇集替换轨迹 720R 字节，即 3471384960 至 3578855760 字节。此时校准和末点两组数组另占 48R。连同原动作、每窗六轨、目标、索引、可用标记及观察数组，已列小计为 22269030994 + M + 269752p + 768R。另留单颗双精度转换、供体池、当前菜单和最多 128 个动作与 21 个目标组成的局部块等工作区。供体聚合返回后可释放大菜单，不将其延算到写回 [C613][C632][C641][C643][C662]。

**后续与流式释放。** 原 transfer_join 另复制每颗替换指标一列，共 24R。传递构造阶段与前述 48R 共存，后续双边归约只剩这三列的 24R，另计当前两份菜单及全窗目标。选择、原抽号、新增抽号各按不同有序签名下日数之和 D0、D1、D2 计。选择单独占 40000D0，后续共存最多按 40000(D1+D2) 计，同签名不重复。当前签名的两份选中数组另计 160000d，城市残差单项另计 80000d_city。三个日数和、最大窗口动作数与菜单长均留符号，逐次工作区不跨调用相加 [C613][C632][C641][C643]。

**预算用法。** 每一阶段只加该时点的已列项、未重复的主机原驻留、对象和服务开销、旧结果、分配器滞留与本阶段工作区，再跨时点取最大值并另核同时任务。逻辑释放无法保证进程当即还页。现有材料不足以确定峰值、实际净增、卷上实占或开跑条件 [C632][C643][C662][N01]。

## 3　新增验收和原始输出 [C634][C635][C637]

两件均按 python -IB -X utf8 加脚本名在本机首跑，实退 0。count29d.py 核 23 件摘要，按清单只加载 post、six 和 transfer_join 三件旧模块。四个虚构窗口动作数依次 2、32、63、94，掩码元素宽度 1、1、2、4。每颗 A 为 191，R 为 93，M 为 240，捕获 855930 字节。用原函数返回与独立构造数组的 nbytes 核 35 个非正文项目，另手列六处共存、五个局部项，并穷举小例上下界 93、155。单改动作数、掩码宽度、复用量或 R 均如预期拒绝 [C613][C634][C637][C641][C660][C662]。

write_case29d.py 用原调用签名的纯造替身与原 file29.completion。四体分别 1、99、4096、4097 字节，核原对象透传、每个用途一次编码与一次核回。九个文件模型合计 8951 逻辑字节，按 4096 字节单元逐件取整为 40960 字节。分别改用途、回体长度、完整性或分配单元均如预期拒绝。此次只测新计量边界，未重跑 29A 的端到端替身，未做真实文件制评分 [C609][C610][C635][C637][C642][C660][C662]。

## 4　前提文件、扫描和异常留存 [C603][C660][C661][C662]

本会话 29D 的直接命令和新增路径底单为 records/commands29d.json，按前提、背景、工具及所支撑节号列项。审计核 49 项及同版程序清单 23 项，有交集。audit29d.py 首跑实退 0，原样输出 records/audit29d.txt，含 38 次直接命令退出、20 项本机新增路径、程序调用与破坏性命令扫描。所列命令头及六份新增 Python 源未命中指定破坏性或远端调用。动态加载只取核过的普通源。快照后只补本机扫描底单、审计与输出，静读点名件、取摘要、本文、文稿工具输出和回执。未扫描解释器、第三方库内部或快照后的操作。文稿工具按原设计核所引材料。无服务器命令、读数或现场查缺 [C603][C624][C638][C660][C661][C662][N01]。

**纪律 E。** 第 4 条本机函数名显示命令实退 1，输出为空，原记录与语句保留。诊断显示 PowerShell 嵌套插值解析有四处语法错误。先记原因，再以格式运算符替换显示语法，原范围仅补跑一次，实退 0。保留原语句、初次返回、诊断代码与输出、原因、修订件、差异和新输出。没有改变原程序、验收项、期望或检查范围 [C650][C651][C652][C653][C654][C655][C656][C657][C660][C662]。

SUPERSEDED-OK inspect01.ps1 仅存首条显示命令，修订已另存 [C651][C655]。
SUPERSEDED-OK inspect01.txt 仅存首次返回，另有修订后输出 [C650][C657]。
SUPERSEDED-OK budget29d.py 保留执行前初稿，验收用兼容版 [C630][C632]。
SUPERSEDED-OK writer29d.py 保留执行前初稿，验收用兼容版 [C631][C633]。

```claims
C601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8
C602 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_FOLLOW_ON_29D.txt | 995b87fc071b56f24b37029e44e51b660beede7225663a572f147649a5056e35
C603 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C604 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C605 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C606 | sha | T5\cl1331_wf_nuplan_142\primary_29a\HANDOFF_P09_29A.md | 9d28590e250b80f4eec0f9692a05fa2979a29b4aa8c1b6af6a9334655cf1839d
C607 | sha | T5\cl1331_wf_nuplan_142\primary_29a\CLAIMS_HANDOFF_P09_29A.txt | 84f52ecdb7efc51ea78e63100b828c0d605d3782ccb68f1540e1f8f369263445
C608 | sha | T5\cl1331_wf_nuplan_142\primary_29a\records\scale29.txt | 7b36921058f94ce365801f0501a96500f7bf7503b1cd5e72b2eb59e967db4621
C609 | sha | T5\cl1331_wf_nuplan_142\primary_29a\records\exercise29.txt | a6630f5b9b66fe361361c659be5ce6f29dfbdab5e4651877da532a905d2255df
C610 | sha | T5\cl1331_wf_nuplan_142\primary_29a\file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C611 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C612 | sha | T5\cl1331_wf_nuplan_142\primary_29a\scale29.py | 8ded64f19f0bc5e8b09c088da92b246fd8ec558a247b882032d39436fc7b62a2
C613 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\VERSIONS.json | 4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8
C614 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C615 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C616 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\REPORT_WF_PARENT_PC_20261228.md | 9ec598bc33369953dca7e44c250b29b06a5a0c4b3be149fd63d782e0a51a5544
C617 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REPORT_WF_EVIDENCE_LINKS_PC_20261228.md | 2a7b3b1c042d227d0a290ae5e4bcbaa28583711b815db058baa93d422ac968ad
C618 | sha | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_20261225.md | 39c07f8c25881fa5c70d2f232b4733930af3eacb32e8ff38b1db67c7860aa012
C619 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REQUESTS.json | 4ae4701eb877e493c89fd344908e1849752d4248bb20abbbacf742ca2b7a14b7
C620 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
C621 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C623 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C624 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C630 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\budget29d.py | e8487e433bd74959f5886b283a64670c328f533c9b28d15b8b265e406cc8c48e
C631 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\writer29d.py | c86a55edd2776749c32b62e668c25f3616e5fe2b45537fb7a9f203a36baf9c42
C632 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\budget29d_py39.py | 6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa
C633 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\writer29d_py39.py | e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300
C634 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\count29d.py | 03965357acde3734b29d2d87151d178024c5720c59c8770642b489e2a2e62f3d
C635 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\write_case29d.py | 0ad521c158558d5e09ff035b2a57965fe6d8a1a7d06036fd04f45274ef4e242f
C636 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\PROPERTIES.md | a6393c47c3e4231f32d7e74eb798ac258bea6f6fa4bd79063dc00e9a61478778
C637 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\PLAN29D.tsv | cc68e2b85319b3c5f97fcf46a0aad9abba759d059040ef71c53585af74272eed
C638 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\step0.txt | 10126540bfa7a8c2f371d73ea5444f8297ca70b5c0a81cb002f74a41c38f1eca
C639 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\before.txt | d99bef87d3154553053ccc904be6deae285ee26fdd01788a652cc0482ac291d5
C640 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\after.txt | d99bef87d3154553053ccc904be6deae285ee26fdd01788a652cc0482ac291d5
C641 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\count29d.txt | 86cab1be86d1895cf7e159505ff7600dd1ae98809148a66f63d3505b5604b53d
C642 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\write_case29d.txt | e900f86ea61c437ccfedab7d2e7f8ffe314c209a5c9cdfc21dbf90079ed1270c
C643 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\dimensions29d.json | 945b5b586e16fcfe81e7e9fc1c3afbc1c6fbcc174a7495f7f1d59cfc3c1fe3f4
C644 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\delta29d.diff | a050119bd375d3d49bbfa877e56760ef632923c430bc683948da42a9125dac08
C645 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\PY39_REASON.md | 948d97ab7aef2037c6be730f273985d538a48d10ac90ddd94166df8b04d4903b
C646 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\py39.diff | e0ede6acf130e7543ccf3299b93f42b90f82283c4f55f71450c5156d241c156d
C650 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\inspect01.txt | c9d487a93ea099219bbe7c178fd78a88a3629ce57529d47ead8919904712ff12
C651 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\inspect01.ps1 | 0ac4f0001175801b9f889f1018e4ff1d2ac525e3eab9cfa0be61e8644f87838f
C652 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\diagnose01.ps1 | 986c2fe7306808f1d1178d1d7f57b7584a312ca792a388708d090b1871ec90f5
C653 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\diagnose01.txt | 2c22e8e32d8693e9cf55325014f0964b954b1c22266845adde1cda0d7328528a
C654 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\REASON.md | b67c1a2077a30d64ed634c52a14ed012856100c71fe1734a2dfc398e2c74da14
C655 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\inspect02.ps1 | 7956241158da4e257410c452c3f52f4d204261b234ec39352805cfa345180f80
C656 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\inspect.diff | 18f3fbda2af5de12aefd3fecf6580def7431c319e3ca1d013d5cb135e5b22eb8
C657 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\inspect02.txt | 3173405a0f6dc4202aa0d3bb4ca1f8b436a1131cd70f3d428d3dda500c0baf7f
C660 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\commands29d.json | 67da79e22363e89d18c475733f7256c492b6399634e912bedfa52fae0a75d3d8
C661 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\audit29d.py | 356c2cb98c6b0f9af4b169f0c3908a726c04ea771f8f782d1a7dd1664e45ed5c
C662 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\records\audit29d.txt | 85a12a6670c3f577ab1d34506596ab3ed02dca95c0b57dcfbcb192b69f7b322b
C663 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C664 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本机估算的适用边界与原域尚需出具的凭据。实际部署、回执、可用资源与权限未证。
```
