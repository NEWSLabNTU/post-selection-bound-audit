# 开发 08 与原校验函数接入的增量验收计划 [C7400][C7401]
Tier 1 - 同颗父件或用途错接会误报准备情况。可在本机更正，任何真实签发和读取均未批准 [C7452][C7453][C7482]。
Action: none
台北 2026-12-29 12:50。按 research-core、research-analysis 第 07 版和 v4。工作目录 T5/cl1332_mtr_nuplan_118/dev08_adapter_29m。只核原行政件、普通程序文本和人工内存对象。无站端、数据、现行作业、业务身份或费用 [C13][C27][C1800][C7451][C7452][C7453]。

## 0　第零步与已有适配 [C7400][C7401][C1800]
原单 ee30113e8bb04fb744c20edeaaf7cdd1cc60b21e1e658de5ea2840e667fea876 [C7400] 和回执 94d97aec453cb66951d69cf4423f0ee498612d7f95b8b00db5149d2046c67900 [C7401] 已核末行和填时后摘要。读取本单前的第零步工具与输出在原岗 dev08_29m 下，均为新件。读到第 1 条指定增量目录后，工程文件均在 dev08_adapter_29m 下另建。原交件未动 [C7402][C7403][C7454][C7455][C7451]。
basis_adapter.py 7fb8ce9637d4aa191ed17b942786b0b85e5c49699d2a560ac3c8c7b1972e458e [C7404] 和 records/basis_adapter.txt 3736d5bbb5cb6a278e76c9db660a85b0cd552fa7cf2cb1f96202a274c5d6a2e2 [C7405] 逐项核原单 15 件、原交接、两份请批稿与相邻回执、前令及指定第二份回执。统筹行政回验与原 48 例记录一致，各自口径另计。原绑定、原摘录及两稿均未授权，未见本单理由与现有原件冲突。只核原输出，未重跑旧例 [C7456][C7457][C7458][C7459][C7460][C7461][C7470][C7498][C7499][C5687][C5681][C5683][C5685][C5526][C7101][C5521][C7166][C7450]。
原填写与读回仅认旧原话和两颗。29M 生成器和读回器保留缺项并逐字核原文。所核入口先核用途，再调用原 check_preconditions。未在这些点名实现中找到将 08 摘录接至父件校验的现成函数。本次沿用摘录和校验函数原文，不修改旧程序，不运行旧填签、评分、查因、访问或日志入口 [C7122][C7124][C7154][C7155][C7134][C7135][C7462][C7463][C7464][C7465][C7466][C7467][C7468][C7469][C7483]。

## 1　先锁程序、原判据和单变反例 [C7406][C7407][C7453]
被验件 adapter08.py bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9 [C7406]。本目录 accept_adapter.py 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba [C7407] 逐项打印实见和预期，首轮仅写 records/accept_adapter.txt。原 check_preconditions、settled、access_gate 三段函数按各自源件摘要选取，不执行整包。独立预期按下列行和手造小图，反例按一处输入变化重建下游引用。两项均检查缺父件和完整替身，负例合计 52 项，连同预期拒绝位置在程序中锁定 [C7136][C7137][C7138][C7488][C7492][C7493][C7497]。
R1　本目录 accept_adapter.py 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba [C7407]。两份原摘录只消费第 37、41 行各自的处置和理由，来源锁到既有文件。正确的父件摘要、角色与引文通过。只把次序理由换成装批句、只把装批方引证换成次序件，均须拒 [C5656][C5657][C7480][C7481][C7490][C7491]。
R2　本目录 accept_adapter.py 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba [C7407]。同颗 08 正式索引、生产对照、RANK 与 B10 绑定、次序查因和处置一致才通过。仅换 RANK 种子为 06、仅换 B10 种子为 07、仅改调查一项规则或一处父摘要均须拒。判定及评分各检 [C7136][C7138][C7471][C7476][C7477][C7484]。
R3　本目录 accept_adapter.py 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba [C7407]。两项无真实父件时均不调用校验，实名和权限为空。人工用途占位匹配可核结构，仍不可执行。单缺判定用途、错颗或只借用判定占位充评分均拒。禁止替代真实权限核验 [C7482][C7465][C7489][C7496]。
R4　本目录 accept_adapter.py 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba [C7407]。判定只传次序摘录、共同父件和两个校验源，核函数顺序与每项内存读取。缺未来 F3、装批、证书和评分占位也应通过模拟。单多未来 F3 或单多评分用途均拒 [C7452][C7472][C7486][C7494][C7495]。
R5　本目录 accept_adapter.py 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba [C7407]。评分完整手例只接本颗先验 F3、证书、装批回执与独立处置，另核评分占位。仅改 F3 通过值、证书颗号、装批差异摘要、独立处置引用，或单缺评分占位均拒 [C7473][C7474][C7475][C7478][C7479][C7485][C7487][C7493]。
增量　本目录 accept_adapter.py 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba [C7407]。防止把其他版本校验当作原判据，三份原源码按摘要取原函数。仅在内存给 settled 所在源码加一个换行须在选函数前拒 [C7488][C7138]。

## 2　前提底单和不能推断的事项 [C1800][C7400]
第 0 节由原派单和旧交件约束，第 1 节由 08 原摘录、原文、两份请批稿、原校验函数及本增量脚本约束。标记为 PC08_SIMULATION_ONLY 的人工图只留内存。手造窗口摘要、坐标状态、路径读取和用途占位仅用来驱动原先决条件。真实审批、核权、文件来源、实际装载、阈值计算和业务结果均未验证。命令及原样扫描随同一交接 [C5680][C5682][C5684][C7406][C7407][C7452][C7453]。

SUPERSEDED-OK DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5520][C7400]。
SUPERSEDED-OK OWNER_MTR_08_SIGN_29M.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5525][C7400]。
SUPERSEDED-OK DISPATCH_MTR_08_HELDOUT_29M.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5526][C7400]。
SUPERSEDED-OK ORDER_08.in.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5656][C7400]。
SUPERSEDED-OK PACKING_08.in.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5657][C7400]。
SUPERSEDED-OK HANDOFF_DEV08_29M.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5680][C7400]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_29M.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5681][C7400]。
SUPERSEDED-OK REQUEST_DEV08_F3_29M.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5682][C7400]。
SUPERSEDED-OK CLAIMS_REQUEST_DEV08_F3_29M.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5683][C7400]。
SUPERSEDED-OK REQUEST_DEV08_SCORE_29M.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5684][C7400]。
SUPERSEDED-OK CLAIMS_REQUEST_DEV08_SCORE_29M.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5685][C7400]。
SUPERSEDED-OK accept_dev08_29m.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5687][C7400]。
SUPERSEDED-OK CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7101][C7400]。
SUPERSEDED-OK CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5521][C7400]。
SUPERSEDED-OK check_signed.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7122][C7400]。
SUPERSEDED-OK fill_signatures.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7124][C7400]。
SUPERSEDED-OK scoring_entries.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7134][C7400]。
SUPERSEDED-OK access_io.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7135][C7400]。
SUPERSEDED-OK preconditions.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7136][C7400]。
SUPERSEDED-OK packing_gate.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7137][C7400]。
SUPERSEDED-OK order_gate.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7138][C7400]。
SUPERSEDED-OK build_29m.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7154][C7400]。
SUPERSEDED-OK readback_29m.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7155][C7400]。
SUPERSEDED-OK readback_29m.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C7166][C7400]。

```claims
C7400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_DEV08_ADAPTER_29M.md | ee30113e8bb04fb744c20edeaaf7cdd1cc60b21e1e658de5ea2840e667fea876
C7401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_DEV08_ADAPTER_29M.txt | 94d97aec453cb66951d69cf4423f0ee498612d7f95b8b00db5149d2046c67900
C7402 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\step0_adapter29m.py | 6379110a7acd1b12e8c5de2df583d2262820d9bf371ccd03199ebfbece1be06d
C7403 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\records\step0_adapter29m.txt | 94b45abca7ceec6b48dd2cc51bba138901e04d27079073d3bed9027f0a3160ce
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C5520 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C5525 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C5526 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff
C5656 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\ORDER_08.in.json | 0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c
C5657 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\PACKING_08.in.json | 6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db
C5680 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\HANDOFF_DEV08_29M.md | 41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705
C5681 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_HANDOFF_DEV08_29M.txt | 69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1
C5682 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b
C5683 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_REQUEST_DEV08_F3_29M.txt | 53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd
C5684 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_SCORE_29M.md | 75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea
C5685 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_REQUEST_DEV08_SCORE_29M.txt | 9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148
C5687 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_dev08_29m.txt | e9c5884bd3c508dfdc7e0a0aaf9d84dec5eb3bbd1fdc43f74dd9ef5eb81188cb
C7101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt | e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe
C5521 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt | facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69
C7122 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\check_signed.py | 241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28
C7124 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 4b7fa869250958343acc70f6176a6745ecea713a4752555b8eb7a6bd1e136327
C7134 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C7135 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C7136 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C7137 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C7138 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed
C7154 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\build_29m.py | cde3ebb7a260c1ab98510ecb43516a455c444a7520c8cb0df5e9de44b609c39d
C7155 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\readback_29m.py | 4aea5a681543c395c86463a3c5e1be2a3ddbbc3bbce7e090ea711a08c2151950
C7166 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | c3b974ad4736fbe20582bc004b50a6601b7d5f7f132bad24cd02f3713a277efa
C7404 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\basis_adapter.py | 7fb8ce9637d4aa191ed17b942786b0b85e5c49699d2a560ac3c8c7b1972e458e
C7405 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 3736d5bbb5cb6a278e76c9db660a85b0cd552fa7cf2cb1f96202a274c5d6a2e2
C7406 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9
C7407 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\accept_adapter.py | 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba
C7450 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_DEV08_ADAPTER_29M.md | 4 | contains "已有 48 个拒例不重跑"
C7451 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_DEV08_ADAPTER_29M.md | 5 | contains "仅在 T5/cl1332_mtr_nuplan_118/dev08_adapter_29m 新建"
C7452 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_DEV08_ADAPTER_29M.md | 5 | contains "判定不得引用未来 F3 或评分"
C7453 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_DEV08_ADAPTER_29M.md | 6 | contains "先锁本增量验收和反例"
C7454 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\step0_adapter29m.txt | 3 | contains "RESULT: PASS"
C7455 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\step0_adapter29m.txt | 4 | contains "draft sha256 after fill"
C7456 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 9 | contains "assignments observed 15 expected 15"
C7457 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 41 | contains "RESULT: PASS"
C7458 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 45 | contains "RESULT: PASS"
C7459 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 49 | contains "RESULT: PASS"
C7460 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 87 | contains "negative count observed 48"
C7461 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 90 | contains "ACCEPTED_CHECK 14"
C7462 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 93 | contains "20261007"
C7463 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 100 | contains "句一，句二我签"
C7464 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 107 | contains "check_preconditions"
C7465 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 110 | contains "minimum_usability_gate"
C7466 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 129 | contains "reviewer=None"
C7467 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 134 | contains "incomplete"
C7468 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 137 | contains "PC_ONLY_INCOMPLETE"
C7469 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 141 | contains "PC_ONLY_INCOMPLETE"
C7470 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 145 | contains "RESULT: PASS"
C7471 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 49 | contains "settled(ref, doc"
C7472 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 58 | contains "if not scoring"
C7473 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 64 | contains "minimum_usability_gate"
C7474 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 71 | contains "access_gate"
C7475 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 73 | contains "packing disposition differs"
C7476 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 29 | contains "cause_resolved"
C7477 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 34 | contains "investigation_sha256"
C7478 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 15 | contains "differences_sha256"
C7479 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 35 | contains "investigation_sha256"
C7480 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 37 | contains "打乱次序核对超过 1 毫米线"
C7481 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 41 | contains "证书账不替换正式账"
C7482 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 3 | contains "仍各自报我"
C7483 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\HANDOFF_DEV08_29M.md | 18 | contains "旧原话"
C7484 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\HANDOFF_DEV08_29M.md | 28 | contains "判定首缺"
C7485 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\HANDOFF_DEV08_29M.md | 29 | contains "评分另缺"
C7486 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | 19 | contains "非评分分支提前返回"
C7487 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_SCORE_29M.md | 19 | contains "通过且核收的同颗 F3"
C7488 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 62 | contains "validator bytes"
C7489 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 159 | contains "executable=False"
C7490 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 175 | contains "order_decision=_join"
C7491 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 204 | contains "decision=_join"
C7492 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 215 | contains "checker)(req, formal, ROOT, score)"
C7493 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\accept_adapter.py | 198 | contains "Independent expected document"
C7494 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\accept_adapter.py | 264 | contains "F3 future scoring purpose"
C7495 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\accept_adapter.py | 268 | contains "F3 future result"
C7496 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\accept_adapter.py | 276 | contains "SCORE reusing gate purpose"
C7497 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\accept_adapter.py | 300 | contains "(52,52)"
C7498 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 57 | contains "RESULT: PASS"
C7499 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 53 | contains "RESULT: PASS"
```
