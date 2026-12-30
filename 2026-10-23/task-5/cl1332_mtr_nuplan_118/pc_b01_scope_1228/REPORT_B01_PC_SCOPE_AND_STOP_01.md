# MTR nuPlan 开发集 08　槽序原证接点与补单读稿停报 [C2907][C2930]

Tier 1 - 错用旧颗号或误报双回执会改变开发集判断。仅据本机已存行政记录和静态程序整理，未核部分留待补齐 [C2429][C2461][C2905]。
Action: none
台北 2026-12-28 01:10。本件交统筹。B01 留在 over_line，P01 留在 hold。原名单及旧差异有可定位的出处，原 B10 接口没有双精度查因子命令。两个检查各自的旧结论均不能推出本颗槽序差的原因。本件不给现场、查因、接标签、评分、签署或出证许可 [C2457][C2458][C2461][C2801][C2854][C2905][C2907][C2930]。

## 0 第零步与边界

按研究规范第 07 版 research-core、research-analysis 和核对纪律 v4。两单均先核相邻回执、填时摘要和末行。原单 24 项及五对原件与回执已核，补单 16 项中相同的 9 项沿用前证，新增 7 项核文件摘要。原口四笔均已交还，排期通知不增加读权。原单理由与这批行政记录相合。补单的两处换算文件身份已核，内容交叉审阅因第 3 节停下，不能据摘要确认语义 [C13][C27][C1800][C2400][C2401][C2591][C2592][C2650][C2651][C2700][C2903][C2904][C2905][C2906][C2907][C2908][C2930][C2931][C2940][C2941][C2946][C2947]。

## 1 一次交接候选、版本与身份

交付 B01_HANDOFF.in.json 及 READ_ONLY_PLAN.txt。仅供离线审阅。旧参数按原派发编号和程序行号定位，原输出已用。新号、授权、部署、资源、科学处置和出证均没有填作可用值。清单各行列预期来源和单改拒例，例子只作书面说明。执行前固定清单和静核脚本，静核只对候选、十件已核本机来源的文本及行政字段。脚本未载入被核程序，未构造批次，未作新实验 [C2907][C2942][C2943][C2944][C2945][C2952]。

| 项目 | 可接的依据 | 必须分开之处 |
|---|---|---|
| 历史入口 | 原合流第 3 行指向 C2621。该请求第 5–333 行逐行对应 C2620 第 1–329 行。程序表内的核对与出证源码摘要同本机原件 [C2801][C2621][C2620][C2457][C2458][C2945] | 核对命令仅 rank、b10、b10-worker。B01 原入口限定本阶段且独占建目录，不能把旧请求再发作查因 [C2457][C2620][C2960] |
| 颗号与版本 | C2620 第 12–39、86–104、126–156 行绑定 08 末轮、运行号、检查作业、专用账程序、两种账头、配置、权重来源、08 派生 A1、模型构建器及输入窗序。原正式、证书账头均要求 highest [C2620][C2942] | 账头要求不等于未来诊断的实测精度。检查作业取本颗证书方式单动作自然序。JOB_SHA、PROD、HEAD、TABLE、索引各有其对象，不能互填 [C2620][C2457][C2903] |
| 名单和次序 | C2457 第 175–178、193–208、221–250 行按 production 内 actions 的窗名排序、按工号步进，窗内照原动作表。每一动作先重建再按占用数核固定逆序和三次固定随机排列。自身位置和尾部保持，四组字段一起换。阳性对照另行只换单字段 [C2457][C2961][C2962] | window、q、order 是窗、编辑动作索引、当次排列序号。q 并非模型查询名次。按键核唯一性、原序及 informative，不能按分片拼接行号配对。保持恒等排列分支和原对照 [C2457][C2942][C2943] |
| 观测量 | C2457 第 188–190、227–252 行按原动作核证书分片，基线五字段按基线类型转换后逐字节比。全查询同号坐标最大欧氏差、首选相等、保留编号数组相等及概率最大绝对差分别记录 [C2457][C2963] | 换序的坐标差用输出转双精度后相减，不等于模型双精度前向。保留编号数组比较含顺序，不等于集合比较。编码器入口钩子核当次送入的四字段，未把逐次张量或折线轨迹写进结果行 [C2457] |

原 I01 第 24、27、28 行及其引证的完成报文支持原始 RANK 和双索引。RANK 独立重建正式账动作，检查占用前缀、有效锚优先和距离次序。它与对同一动作另换周围对象顺序的 B10 分工不同。B01 的开算前件有正式索引，计算取证书账和锁定输入，不消费 RANK。I01 的原结论保留。该次 B10 为非零，C2620 第 240 行先退出，第 241–251、272–296 行的 RANK_BOUND、父件复核和出证没有走到。原出证程序另需整账计数、两项通过、同颗同版、正式索引、明细摘要及窗序绑定。不能单补一个成功状态 [C2457][C2458][C2620][C2622][C2650][C2801][C2903][C2905][C2945][C2964][C2965]。

## 2 现有证据与缺项

原行政件所见为 12 月 28 日台北时间。B01 在 00:42:16 实退，工作者退出正常不抵消总体 over_line。工作步、末端和 SSH 退 3，包装器退 1。原判定是有效项中坐标差超过原线或首选改变，本次由坐标项触发。原合流第 12 行的 sha、detail 指向原端两件，并未在本机打开这两件。原程序只在明细内保留全行，汇总的 over 仅取前段。若后续另批，就原域核两件摘要及内层关联，以完整 rows 对照原名单，不能按节选重造 [C2457][C2801][C2905][C2943][C2945][C2966]。

原查因表第 1、5、9–15 行适用 06、07。若按相同问题审议 08，D1 需要同名单同键的单精度逐差复现，D2 需要双精度换序前后坐标、首选及保留六条，D3 需要两种精度的折线选择，D4 需要换前和换后分别做跨精度比较。现有汇总无法还原这些量。旧表将原因和是否可出证分列。旧表的解释、阈值和授权均不自行移给 08 [C2429][C2457][C2461][C2907][C2930]。

P01 在 00:57:21 正常实退。两份索引与原 I01 可对，原表核装批差，已按既有比较留 hold。原全量比较及其查因未复跑。两项共用本颗身份及证书账，装批比较换装批，槽序检查固定单动作并换周围对象次序。两项的对象和配对键不同，不能以装批解释销去槽序停点，反向亦然 [C2620][C2854][C2855][C2905][C2945]。

资源只列旧接点。118 原 GPU1、原解释器、八工、当时新增 9216 MiB 和两卷门槛在 C2620 第 12–15、57、190–202、213–233、307–310 行及合流第 8–9 行。它们不证明未来查因的显存或时长。后续若获批，按各实现、并发数、未体现承诺和实时余量核净增量，共卡不等空闲。真输入、原证书及逐项明细、诊断程序版本和新输出位置均须另有明确范围，现场不得复用旧号。本机交接不消费卡时 [C2591][C2620][C2650][C2801][C2905][C2942][C2943]。

## 3 补单停报、前提与命令底单

补单第零步之后，我的本机显示辅助函数用单引号替换双引号字典名，替换没有命中。仍查原单字典，两个键均无值。同一工具调用中原拟依次显示 C2921、C2920，两次各实际执行 Get-Content -LiteralPath undefined -Raw -Encoding utf8。两次范围都是 T5 下未点名的单路径 undefined，均退 1，仅返回路径不存在，未取得文件内容。第一次结果返回时两条已退出。两次错误原文、辅助函数和原值诊断各自保留，未改路径重试。待统筹确认按补单原映射继续。五件旧程序、最近邻验收表和旧说明本次只对文件身份，不报已审完、未裁定归因 [C1800][C2930][C2946][C2947][C2948][C2949][C2950]。

前提、背景、工具、读写映射与破坏性命令扫描附原样底单。范围为本 Codex 会话第 14250 至 14505 行的 32 次工具调用，含第 14453 行两次显示失败。第 14497 行命中扫描器自身的关键词。未发站点命令，未做删除、移动、改进程或研究写入。第零步、只读表和候选的来源及命令见底单。候选在首次核验前把父链分项改为 parent_chain，写明正式索引在开算前核。扫描后只有本机底单回读、文稿和原门禁。外层调用无法列出静态文本内所有依赖，底单按原脚本引用补注，不据此声称实际读了这些引用。缺的是后续许可、适用性与现场证明，未对未点名位置作文件存否判断 [C2940][C2941][C2942][C2943][C2944][C2945][C2946][C2947][C2951][C2952]。

```claims
C2907 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_DEV08_B01_SCOPE_PC_20261228.md | 56be63a2bae53a9d0469351d53eadcbf953b57747a007ffbe4a63e24d1bea45d
C2930 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ADD_DEV08_PC_SOURCE_20261228.md | d81858653b9d2af9b3a2770d1cdeb45b924570d738e7505cd5d247ccde204360
C2429 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_SCORE_GATES.md | 060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a
C2461 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_B10_CAUSE.md | 8b57812aff49ed1850e4bbde1c179a37f431f22d36a11d164a18a002f2b0f693
C2905 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7
C2457 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2458 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C2801 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_B01.txt | 10a6d1fa8c938fd14c5c3a8bb153c3009bbb0599992a9d6552267b134c0ea91c
C2854 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_P01.txt | 409561cd487063ce21c7d43425e38c814aceb7cc23f24de9dd7dc5047f34d316
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2650 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_118_PARALLEL_START_20261228_r2.md | aec2577ce1bfe591c4a56092c97bb9e17cef197a00c9d5fa5aca6d78d5e50690
C2651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_118_PARALLEL_START_20261228_r2.txt | b428233bbe7b9dd0c0a0da47546e2c27ae7e011df90dc20f88a3664620aaa795
C2700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_queue_28.json | 97ee7234824d7e0e130092009fd378acc71f1fa544e7b1f68221d925f20396ed
C2903 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_I01_r2.md | 25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77
C2904 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_I01_r2.txt | e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00
C2906 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_T01_P01_B01.txt | 69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d
C2908 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_DEV08_B01_SCOPE_PC_20261228.txt | 86f99aa36133653c8189300982d0494120d52f152141af1b3932935a6458d972
C2931 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ADD_DEV08_PC_SOURCE_20261228.txt | 112c14862516cbed4078021046518a91ff6d45cf0c3ea7e8eae5614e0f2d3a25
C2940 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\step0_scope.py | 88ef392adb1d91edb7d6fb38fc3a3fd621ac7bc8d7900741383445c524dd1b26
C2941 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\records\step0_scope.txt | f514b4d48d493604b6d9bce6ee32a954a4c22f897a7646a6bb373a0594d903e9
C2946 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\step0_add.py | ac3663d14c2bdb5a426839e692a46aa28c9f4e5aae9e950a6f8ceb617bdee48e
C2947 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\records\step0_add.txt | ac59eeb596bcebb28e315a98cd4903ba3de4fb6918d796754dd07f6559c8fbe7
C2942 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\B01_HANDOFF.in.json | b7362f3cb3e1532e7da0ead270de06f1ad3ad19df291de96e0d07cb866329a63
C2943 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\READ_ONLY_PLAN.txt | 4db7f1e8f4a354b285d98164212221dab10a25e05f1fde1dbb280c55ff74c2e3
C2944 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\scope_links.py | 4ae7e9d79cff32a813ac9e7bdefd8b6b54ec143e12936ae08fe195e69bb58338
C2945 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\records\scope_links.txt | eb22afdd35e35fcc94ef633584771e0aaa7249e03aa9ff6fde7bf9e48acc7d3a
C2952 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\records\basis_scope01.txt | 368d1639e1573b0653d9d477ac81fb946204d4badca0be255f6cbc8122b5c6fe
C2621 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\COMPUTE_B01.sh | f969636ff63fd6b231cabf2c87434ef1e386b42b43ffaf8f5c5e209dc0249fd7
C2620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4
C2622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\PLAN_B01_28.txt | f845ca4e8bd05ca5598404256923a7ed4527a63eecf716717c25390bbad1233a
C2855 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\receive_early_P01.txt | c8d9786111bad35570ab980f74297eda245243535200cc43000a17fd4515fe9c
C2948 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\records\source_display_stop01.json | e75b250a0829e5dc4f7704e45fd7e79ec375ba7a605dafbed6e4035af9d3954f
C2949 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\records\source_display_diag01.json | 13ef624314ba4dc4c59663cb04f82eed0dcdecc0ed8408e77178e14cb8cceb41
C2950 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\records\source_display_original01.txt | 27bd7213cd7e86b9e080146e730b3d5782ff32b341b75b078eb241ba2322a755
C2951 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\basis_scope01.py | 405426f65f14d9319028b1a580c65da37b748384a2ba30b32b3cd0ec3f733e80
C2960 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 289 | contains "p.add_argument('what', choices=('rank', 'b10', 'b10-worker'))"
C2961 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 207 | contains "chosen = sorted(spec['actions'])[:a.limit or None][a.index::a.workers]"
C2962 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 234 | contains "need(spec['orders']['%s:%d' % (wid, q)] == orders_for(k), 'the four orders differ from the pinned list')"
C2963 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 236 | contains "same = all(base[f][0].tobytes() == stored[f][q].astype(base[f].dtype).tobytes() for f in stored)"
C2964 | line | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 240 | contains "if rc: raise SystemExit(rc)"
C2965 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | 39 | contains "need(b10['status'] == 'pass' and b10['facts']['windows'] == 100 and b10['facts']['actions'] == 3200 and b10['checkpoint_sha256'] == m['checkpoint_sha256'], 'B10 is not a full pass')"
C2966 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 269 | contains "over = [r for r in info if r['max_xy_m'] > 1e-3 or not r['top1_same']]"
```
