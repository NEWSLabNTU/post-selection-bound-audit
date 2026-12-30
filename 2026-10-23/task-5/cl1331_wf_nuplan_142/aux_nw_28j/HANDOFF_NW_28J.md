# 28J NW　Wayformer nuPlan 开发集五项原出口与交接 [C301][C310][C337][C338]

Tier 1 - 用普通评分文件补认专项终收会掩盖来源中断。逐项保留原交接凭据，只有本次给定的行政字段参与对应检查 [C301][C315][C326][C331]。
Action: none
台北 2026-12-28 23:00。本机新增接线的手例通过。可先接任一项，无须等全部材料。已定位两张特征表的写出列和 B4 的两项行政状态。噪声专项只接到已知成员、方法、幅位和入向。五项均未取得新增的实际签收证明 [C301][C306][C310][C321][C324][C337][C338][C342][N01]。

## 0　第零步 [C301][C302][C304]

本轮点名的十一件已按来件摘要核对。派单、上轮核收、四项决定及本岗上轮交接的相邻回执都与填时后正文相合，末行通过。另核本岗早先的目次派单及回执。沿第 07 版 research-core、research-analysis 和核对纪律 v4。原答与上轮第 15 行的核收范围相合，四项决定第 5 行未扩大本格权限。未见与本单理由相抵触的原据 [C301][C302][C303][C304][C305][C306][C307][C308][C309][C310][C311][C316][C317][C346][C347][C348]。

## 1　各项最后证据与下一笔 [C301][C306][C310]

**普通评分的追溯边界。** 行政索引第 6、10 行分别定位 CL807 与普通转换、D2-B。CL1015 旁证只沿原普通程序追溯。score_store_r4 第 18–38 行核原回执及其成员。native_scores_r4 第 12–67 行写 actions.csv、windows.csv 和 store.npz，在后者的头中保留 source_receipt_sha256。convert 第 230–255、271–289 行保留源文件身份，但选入切片头 sources.store_header 的字段不含该回执摘要。assemble 第 91–121 行再按三颗切片拼表，继承各切片 sources。只凭拼表头不能直接读出原评分回执号，另须沿原持件交接核对。普通数组为 D、Gdel、JS0、switch，仅见 real 标记也不足以认定正式来源 [C322][C323][C326][C327][C329][C330][C331]。

| 项 | 已追到的证据 | 需统筹向原岗接查的第一件 |
|---|---|---|
| N04 | 索引第 6 行对 06 正幅两序和 08 有生产完成记录，07 只见放行。原令列零幅全核和正幅逐件封存。放行、完成和逐件保管分列 | 先取 07 正幅终收的行政定位。06、07、08 零幅核对和正幅逐件保管覆盖各自接收。原 CL807 停点保留 [C310][C322][C332][C333] |
| N05 | 原计划第 261–264、272 行列 N1、N1b 各四档及固定 U32。普通四数组无法指明噪声方法、原抽次前缀或固定支持 | 可先接任一颗任一方法任一幅位的评分出具版本、列位置和签收号。U32 仍需同支持、原前缀和复用来源的独立原据 [C310][C315][C326][C327][C332][C333] |
| N06 | 原计划第 265–268 行分两幅重测、原赢家兑现和两入向。普通 windows.csv 的 best_swap 在弃权时仍可记录原始最大替换，原 best 另按是否弃权核验 | 各目标颗、各幅分别接重测原签收。另接原赢家实际兑现及两原来源到同一扰动目标同键的原交接。不能拿 best_swap 当成兑现证明 [C310][C331][C332][C333] |
| N12 | REQUEST5 中 B4_SAME_FIRST 和 B4_PAIRED_DIFFERENCE 是行政字段。对象和操作授权未填。普通 mode_switch 列不能证明原同首选上界或原配对差带已存 | 原纯汇总保管人先给可用的原签收、权限及列映射。差带还须原方向和同一次车日配对。两列各留未知，不重选、不取值、不补算 [C313][C314][C320][C321][C331] |
| A04 | features_v1 第 396–405 行列出 eval_windows.csv 的全窗标识、车日、录制、可换标志、索引和原锚速，以及 windows_index.csv 的原索引与偏移。第 424–430 行先写清单再判机械检查 | 同批原持有人交清单成员与特征绑定、原列序及其独立签收。原主视图、截断前对象池、纯历史、资格和三颗菜单仍分别核。清单本身不能证明通过 [C312][C318][C324][C326][C327][C328] |

本岗只确认上述普通生成规范和行政定位。既有普通目次没有给出可据以接入的噪声专项终收目录规范、实装版本及逐列签收对应。后续从原出具岗已交的行政出处接查，不能推定专项未生产。未打开旧拒件、真实表、目录或日志 [C301][C316][C322][C333][C334][C335][C345][N01]。

## 2　原程序接点与适用边界 [C314][C315][C337][C338]

[噪声对应](noise_axes_28j.py) 与[列对应](join_28j.py) 共用原 nw_receipts.reconcile。expected 由独立预期给出，收到的 Receipt 必须由原域认证。每次限本格本行同批。ADMIN_MATCH 只表示已交的行政字段对应。没有凭据的项为 UNVERIFIED。没有新增证书或实读入口 [C310][C315][C337][C338]。

- N04 用 production_member 将原 SYSTEMS 成员号对应到原收件位，零幅或正幅及其终态仍由原签收证明。逐件保管直接沿用原 item_custody [C315][C327][C338]。
- N05 和 N06 用 amplitude 将登记实验号、目标颗与十进制米制幅位对应至原槽。槽号只按计划所列顺序索引，不据此生成随机流。固定 U32 的符号一致性沿用原核对器，不据此确认真实抽取前缀 [C315][C332][C338]。
- N06 的 inward 每次固定一个原扰动批和目标颗。两个原入向以来源颗号作 subject，允许单向先到。双向同核时拒绝重复来源、自入或错目标。两向都匹配仍不补记 C.original_winner，原赢家走原核对器 [C315][C332][C338][C342]。
- N12 的 existing_summary 在同一次调用中将 status5.compare 的返回按原字段接至各自的收件位。核持有人、原号、版本、支持和权重，拒绝预填状态。原具名汇总明确不含某列与尚未核实分开。无权时原保管人沿既有口径回报，不入此口 [C313][C314][C315][C321][C337][C342]。
- A04 的 feature_columns 接 write_manifest 的成员项、feature_binding 的同名摘要和原表头。覆盖对应全窗序、可换索引、含缺失原速、录制与车日四项。分别核原列顺序、成员字节数字段及摘要对应。表头不能自证实际排序、缺失处理或资格。既有 nw28h.adapt 仍管原窗口和菜单对应，不重复实现 [C312][C315][C319][C324][C327][C337][C342]。

## 3　验收计划及首份结果 [C339][C340][C342]

[五项计划](plan_28j.tsv)逐项列程序依据、检查脚本及摘要、手造正例与单错预期。[运行前记录](records/before_28j.txt)在第 21 条取得。第 24 条仅在本机以 python -IBS -X utf8 运行新增 verify_28j.py 一次，实际退出 0。[首份输出](records/verify_28j.txt)共四十六项，其中十二项为程序身份与来源，十三项为手例对应与保留缺项，二十一项为预期拒绝。[运行后记录](records/after_28j.txt)与前件中计划及五个脚本摘要相合。未重跑旧验收，未拿手例结果代替实际接收 [C337][C338][C339][C340][C341][C342][C343][C345]。

## 4　前提文件与命令底单 [C304][C344][C345][C346]

[本会话底单](records/commands_28j.json)列各件所支撑的节次、背景、工具、命令和新增文件。[扫描原文](records/audit_28j.txt)核四十三件、五对文证和两项技能，核截点前二十九条本机命令、六次新增补丁及三个新增 Python 文件。列明的破坏性和远端命令头均未命中。扫描不覆盖解释器或依赖内部。截点后人工补列本底单、扫描脚本及输出、交接正文及相邻回执、原文证程序的 records/gate_28j.txt 和摘要读回。无现场命令或服务器读数。第 1 节所列缺口限于交接证据，未查实物存否。未启正式作业或变动旧件 [C301][C304][C336][C344][C345][C346][N01]。

```claims
C301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8
C302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PARALLEL_28J.txt | e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408
C303 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C304 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C305 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_and_pre_28j.json | 6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7
C306 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28I.md | b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed
C307 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28I.txt | dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c
C308 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_DECISIONS_28I_r3.md | 6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77
C309 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_FOUR_DECISIONS_28I_r3.txt | 7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6
C310 | sha | T5\cl1331_wf_nuplan_142\aux_28i\HANDOFF_NW_AUX_28I.md | fc0b119010f41c7bbb6fc9f058cb8180b3baaea71e0b0a5ab85b26b906d60ac5
C311 | sha | T5\cl1331_wf_nuplan_142\aux_28i\CLAIMS_HANDOFF_NW_AUX_28I.txt | ecc6c724932203b19dc0ecb55456db4abf7ac2451c18be0a7d204549914449e3
C312 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\HANDOFF_NW_A04_28H.md | 32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837
C313 | sha | T5\cl1331_wf_nuplan_142\dev_summary5_pc_1228\REPORT_WF_DEV_EXISTING_SUMMARY5_PC_20261228.md | bcbc8d8d6ac57811f800dbb98fc698be21eb247d55d384d027224ebe9a7a757f
C314 | sha | T5\cl1331_wf_nuplan_142\dev_summary5_pc_1228\status5.py | c71d8a408abdfc9a11cf230d0976acda51a8aa8bdeac33dacc629c1c1f92b47f
C315 | sha | T5\cl1331_wf_nuplan_142\aux_28i\nw_receipts.py | 45f756061cf1c8eb056d0f8bfdafad1290b16caf921daaa3a2f3ad7214acc5c6
C316 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_AUX_NUPLAN_DEV_INDEX_20261228.md | 9a54bd49a04d012526c36e33b6114721ef1e7b29d10de4c9ce230d22b0f045c7
C317 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_AUX_NUPLAN_DEV_INDEX_20261228.txt | 07e029c1c37a874dc38e6870f77377f180153b5b509731c28062e78ef1d8a389
C318 | sha | T5\cl1331_wf_nuplan_142\range_a04_28d\NW_A04_DEV_28D.md | a6786d8d2c7f6bb06157af9fc6a8eb93b0fe04bc03b08682cfc81bebc0cc371c
C319 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\nw28h.py | e8aa04a768156abd9a469680e262db57670abe0f7e74d5f87a269b2338afd5cc
C320 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REPORT_WF_EVIDENCE_LINKS_PC_20261228.md | 2a7b3b1c042d227d0a290ae5e4bcbaa28583711b815db058baa93d422ac968ad
C321 | sha | T5\cl1331_wf_nuplan_142\dev_summary5_pc_1228\REQUEST5.json | e4a8546dfcb2eeab99c7489b928a04eeb10dd10e1214da2e89e63eaab77ed5cb
C322 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ledger_locations_aux28.txt | 25f5ee7b09fed74ff846486928fad45d8a6aeb369e6c71692da6b3e8268748d3
C323 | sha | T5\wayformer_posttraining_ports\policy31\cl1015_convert\CLAIMS_REPORT_CL1015_WF31_CONVERT_r2.txt | 969f9b6c6c44a627dfc9f3f7debdbf20c69fd2b363d57d8891faadb98e681f7f
C324 | sha | T5\wayformer_posttraining_ports\policy31\features_v1.py | c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3
C325 | sha | T5\wayformer_posttraining_ports\policy31\contract.py | f3abcc321cd2749ce61c7ec45a743916cbd60dedbced1aed65f4b84093aaa5b2
C326 | sha | T5\wayformer_posttraining_ports\policy31\convert.py | 031c4bd5cc435553be85546567f43679e14f4a9260bd789d2df0196ee20544ce
C327 | sha | T5\wayformer_posttraining_ports\policy31\common.py | 9d29275ec4eb41a03832110871870c0d26f5584f977cc8c3ce0dd4fc57528881
C328 | sha | T5\wayformer_posttraining_ports\policy31\core.py | f8c4fcd6e4c10e4a1bdd8719660ca3ab8b6c180f178ea001e369d7f690abfc50
C329 | sha | T5\wayformer_posttraining_ports\policy31\assemble.py | abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1
C330 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\score_store_r4.py | b9abfa665e7d39a7fa382e19e0b282649d277546b6305242048d23e6938bf6fd
C331 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\native_scores_r4.py | 93d6981dd738cc4baf7a4795c3d45fd66f73d7a5603611d10b7262b39a37a639
C332 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C333 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_nw28.json | 71fc001bdf779014edf99d4b50f34352cd37961db5bbefdbf722e09e1d3d04da
C334 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_nuplandev_28.json | 5562c7e7e2cbe9c93b16fa361c6cc2091de366af24289682cfb9545ed9beee38
C335 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_ledger_add28.txt | 62ac2c5b6c4a237a1d4e2d7100615f66fd256d4be8966f8eb1af77d3429f0d0f
C336 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C337 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\join_28j.py | 9254b5c90abf976fd56f3f24be878a869046eeb36d9d6ed2b1339d5399efc0e1
C338 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\noise_axes_28j.py | 41f04d93f4bf393dc4f3b7bfaacce57166540adf534c196844084daab7f96209
C339 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\verify_28j.py | 302185893d71d54da5243b1dc1699d0bc74d5bade4285914927f59516a371a54
C340 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\plan_28j.tsv | 0bc1d1377d121cf6d170d4b6116ef395bc7667c588d4323c2023fc953a319d8b
C341 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\records\before_28j.txt | 0f457de99a055efc7f575fb9e33eb706e507fa9a6e5685a38accb14903db0cc2
C342 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\records\verify_28j.txt | 8a4373122cef3db21d159c0b2a45de4c4e3e1f84a231198edafef1dc5d4ee9f8
C343 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\records\after_28j.txt | dccefc3537a84db2c99f24880d7248e658925998cc88b682a9e8223104e721d6
C344 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\audit_28j.py | 958d96b9ab532f8a584c05ce03c68eafe0fd55622442de355885e41664a0116e
C345 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\records\commands_28j.json | 6c1395c15c3ef36a970ceafeb5dab4d8966cb6828f4c15f82c2123ad1374aaf5
C346 | sha | T5\cl1331_wf_nuplan_142\aux_nw_28j\records\audit_28j.txt | 28df48c879b5724543f923c04bb965693071fc2a74d5f1578b95bbffc79d4ba7
C347 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C348 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 未证范围仅限本次已准普通材料。不能据此断言未生产或原域没有签收。
```
