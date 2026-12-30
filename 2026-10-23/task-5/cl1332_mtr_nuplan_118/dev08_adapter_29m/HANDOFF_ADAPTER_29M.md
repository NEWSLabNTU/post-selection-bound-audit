# MTR nuPlan 开发 08 本机适配及交接 [C7400][C7401]
Tier 1 - 将手例通过误当授权会损失真实读取机会。本件只交无执行权的校验接口，现场和审批状态不变 [C7452][C7453][C7482]。
Action: none
台北 2026-12-29 12:52。118 原岗交统筹。按第 07 版 research-core、research-analysis 及核对纪律 v4，增量目录为 T5/cl1332_mtr_nuplan_118/dev08_adapter_29m。两种用途的空输入与完整内存手例、52 项新反例均合预期。无真实前件、签发、读取、运行或费用。既有 48 项只复用原证 [C13][C27][C1800][C7450][C7460][C7502][C7505][C7506][C7509][C7528][C7531][C7537]。

## 0　第零步与已有适配 [C7400][C7401][C1800]
原单 ee30113e8bb04fb744c20edeaaf7cdd1cc60b21e1e658de5ea2840e667fea876 [C7400] 和回执 94d97aec453cb66951d69cf4423f0ee498612d7f95b8b00db5149d2046c67900 [C7401] 已核末行和填时后摘要。读取本单前的第零步工具与输出在原岗 dev08_29m 下，均为新件。读到第 1 条指定增量目录后，工程文件均在 dev08_adapter_29m 下另建。原交件未动 [C7402][C7403][C7454][C7455][C7451]。
basis_adapter.py 7fb8ce9637d4aa191ed17b942786b0b85e5c49699d2a560ac3c8c7b1972e458e [C7404] 和 records/basis_adapter.txt 3736d5bbb5cb6a278e76c9db660a85b0cd552fa7cf2cb1f96202a274c5d6a2e2 [C7405] 逐项核原单 15 件、原交接、两份请批稿与相邻回执、前令及指定第二份回执。统筹行政回验与原 48 例记录一致，各自口径另计。原绑定、原摘录及两稿均未授权，未见本单理由与现有原件冲突。只核原输出，未重跑旧例 [C7456][C7457][C7458][C7459][C7460][C7461][C7470][C7498][C7499][C5687][C5681][C5683][C5685][C5526][C7101][C5521][C7166][C7450]。
原填写与读回仅认旧原话和两颗。29M 生成器和读回器保留缺项并逐字核原文。所核入口先核用途，再调用原 check_preconditions。未在这些点名实现中找到将 08 摘录接至父件校验的现成函数。本次沿用摘录和校验函数原文，不修改旧程序，不运行旧填签、评分、查因、访问或日志入口 [C7122][C7124][C7154][C7155][C7134][C7135][C7462][C7463][C7464][C7465][C7466][C7467][C7468][C7469][C7483]。

## 1　只接原校验，不造签发件 [C7406][C7452]
adapter08.py bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9 [C7406]。check_f3 只收 ORDER_08.in.json 0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c [C5656]。check_score 在同一颗上另收 PACKING_08.in.json 6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db [C5657]。两组均为 20261008。输入必须等于前次核过的完整摘录字节。随后按各自引文、处置、所属回执和调查摘要核独立提供的人工上游件。适配器不从摘录填写身份、不生成签名文件或业务请求。缺前件时 real_parents 及对应权限保持空，返回 MISSING_REAL_PARENTS [C7480][C7481][C7489][C7490][C7491][C7502][C7506][C7539][C7540][C7552]。
按已核摘要从 preconditions.py f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60 [C7136]、order_gate.py 1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed [C7138] 和 packing_gate.py 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45 [C7137] 取原定义。只执行 check_preconditions、settled、access_gate 及次序规则常量。所有路径访问均由内存字节表代替，无磁盘回退。人工图有 PC08_SIMULATION_ONLY 标识，保留原接口的模拟分支、独立摘要与处置回执。模拟角色为哨兵值，不代表任何人 [C7488][C7492][C7493][C7541][C7542][C7543][C7550][C7551][C7407]。

|用途|本机实测的先决关系|最短真实前件，均未由本单取得|
|---|---|---|
|判定|check_preconditions 调 settled 后返回。没有读取未来 F3、装批或证书，未传评分用途或装批源码 [C7471][C7472][C7503][C7504][C7516][C7517]|本颗正式账及登记、入口版本、检查点、缓存、匹配名单与组映射，RANK、B10 同源回执，次序查因及实际处置、审核身份，再核本颗判定专批 [C7484][C7486][C7559][C5682]|
|评分|先走共同分支，再核证书索引和 F3，调用 access_gate 核装批，要求独立保存的处置与原函数返回一致。模拟评分用途不能由判定用途替代 [C7473][C7474][C7475][C7507][C7508][C7518][C7519][C7520][C7521]|在上述共同条件上增加同颗已通过并核收的 F3、证书索引、装批及差异、同颗查因与签字裁定、独立 settled 且 include 回执、本颗判定原授权引用及另批评分 [C7485][C7487][C7560][C5684]|

两项仍须按前单各核现场环境和保管方条件。未把示例目录、历史许可或两句签字当实批。窗口集合摘要、坐标状态、文件读取与用途标记采用手造替身。固定坐标手例只检验装批接口，不检验阈值计算。未执行原生产路径、实际核权、判定、评分、查因、日志或访问程序。成功仅到 SIMULATED_VALIDATION_ONLY，authorized 和 executable 始终为假 [C5680][C5682][C5684][C7482][C7505][C7509][C7544][C7545][C7553][C7406]。

## 2　验收计划与首次输出 [C7407][C7408][C7409]
PLAN_ADAPTER_29M.md 7b456c74a0468a256aa449320fe073f296e6aa7f1cc8d3986eede7e9ecb3652e [C7408] 第 12 至 18 行于首次运行前核相邻 CLAIMS_PLAN_ADAPTER_29M.txt 53414439b8d3679a51ef53817d2c5f678a5c3b8105de7592e68d0c77c609e42d [C7409]。五项性质和一项增量均有预期、来源、正例和单变反例。accept_adapter.py 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba [C7407] 首轮退出 0，原始输出 records/accept_adapter.txt ccef82c53a5a02f695245a0aa856135c829bc67b5ad579aa972039a35523f745 [C7410]。未发生意外拒绝或重试 [C7500][C7501][C7546][C7547][C7548][C7549][C7531]。
- 第 39 至 48 行逐项核未给父件、两条完整手例、输入不变、实际函数顺序及全部读取对象。两项只返回校验状态与来源角色，不返回可执行请求 [C7502][C7503][C7504][C7505][C7506][C7507][C7508][C7509][C7554][C7555]。
- 第 49 至 76 行共 28 项验证两用途各自拒绝冒用旧颗、次序证据错绑、引文不符或少用途。第 77 至 84 行另 8 项验证提前引用、换件和独立前序。第 85 至 99 行另 15 项核评分独有 F3、证书、装批、处置。第 100 行仅改内存源码一处换行，按预期在取原定义前拒绝。第 101 行共 52 项且逐项唯一 [C7510][C7511][C7512][C7513][C7514][C7515][C7516][C7517][C7518][C7519][C7520][C7521][C7522][C7523][C7524][C7525][C7526][C7527][C7528][C7497]。
- 第 1、35 至 38 及 102 至 110 行核原函数源码、适配器、摘录、旧回执和本次核对程序。真实父件未给，不从其他目录追证，未列实物 [C7556][C7557][C7529][C7558][C7530][C7531][C7410]。

## 3　前提文件与破坏性命令扫描 [C1800][C7411][C7412]
原样附 scan_adapter.py 5e01cfe80b67b420be8109b97b7c5e0ae8ffd57d131a95f85bd37ee3b1e3f5ce [C7411] 和 records/scan_adapter.txt 7e0201b35d5df5e6153f05214a1b60a7463487d19ffc6c1aa2ac03b1f27cd2cf [C7412]。来源为本岗 Codex 会话字节 217370509 至快照长度 217845931，16 条工具输入。仅一处命中为扫描说明里的 SSH 字样，无对应站端命令。第 23 至 69 行按前提、工具及背景列本机原件，标明对应节。以首次文件名提及和手工映射补足动态路径，非操作系统追踪。第 70 至 73 行补第零步位置、文证工具内部读取、调用方式与后续本机读回和交接。无本单服务器读数、SSH 行段、外部转发或旧件变更 [C7532][C7533][C7534][C7535][C7536][C7537][C7538]。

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
C7408 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\PLAN_ADAPTER_29M.md | 7b456c74a0468a256aa449320fe073f296e6aa7f1cc8d3986eede7e9ecb3652e
C7409 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\CLAIMS_PLAN_ADAPTER_29M.txt | 53414439b8d3679a51ef53817d2c5f678a5c3b8105de7592e68d0c77c609e42d
C7410 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | ccef82c53a5a02f695245a0aa856135c829bc67b5ad579aa972039a35523f745
C7411 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\scan_adapter.py | 5e01cfe80b67b420be8109b97b7c5e0ae8ffd57d131a95f85bd37ee3b1e3f5ce
C7412 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\scan_adapter.txt | 7e0201b35d5df5e6153f05214a1b60a7463487d19ffc6c1aa2ac03b1f27cd2cf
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
C7497 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\accept_adapter.py | 300 | contains "(52,52)"
C7498 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 57 | contains "RESULT: PASS"
C7499 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 53 | contains "RESULT: PASS"
C7500 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 3 | contains "RESULT: PASS"
C7501 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 4 | contains "draft sha256 after fill"
C7502 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 39 | contains "MISSING_REAL_PARENTS"
C7503 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 41 | contains "F3 functions observed"
C7504 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 42 | contains "F3 lookup order observed"
C7505 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 43 | contains "SIMULATED_VALIDATION_ONLY"
C7506 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 44 | contains "MISSING_REAL_PARENTS"
C7507 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 46 | contains "SCORE functions observed"
C7508 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 47 | contains "SCORE lookup order observed"
C7509 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 48 | contains "SIMULATED_VALIDATION_ONLY"
C7510 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 49 | contains "RANK model/ledger binding differs"
C7511 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 50 | contains "the investigation does not resolve"
C7512 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 56 | contains "order citation"
C7513 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 57 | contains "order quotation"
C7514 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 61 | contains "06 purpose"
C7515 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 62 | contains "07 parent pin"
C7516 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 77 | contains "future scoring purpose"
C7517 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 78 | contains "future result"
C7518 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 81 | contains "no separate purpose"
C7519 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 82 | contains "reusing gate purpose"
C7520 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 83 | contains "missing F3"
C7521 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 84 | contains "missing disposition"
C7522 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 85 | contains "F3 pass, support or formal ledger binding differs"
C7523 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 90 | contains "certificate binding"
C7524 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 92 | contains "packing integrity receipt"
C7525 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 96 | contains "packing quotation"
C7526 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 98 | contains "packing disposition differs"
C7527 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 100 | contains "validator bytes settled"
C7528 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 101 | contains "new refusal cases total and unique observed (52, 52) expected (52, 52)"
C7529 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 102 | contains "adapter08.py observed"
C7530 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 109 | contains "self observed"
C7531 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 110 | contains "RESULT: PASS"
C7532 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\scan_adapter.txt | 2 | contains "217370509 to snapshot length 217845931"
C7533 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\scan_adapter.txt | 18 | contains "No station calls"
C7534 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\scan_adapter.txt | 21 | contains "call count 16"
C7535 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\scan_adapter.txt | 70 | contains "step0_adapter29m.py"
C7536 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\scan_adapter.txt | 71 | contains "accept_adapter"
C7537 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\scan_adapter.txt | 72 | contains "No station calls"
C7538 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\scan_adapter.txt | 73 | contains "After snapshot"
C7539 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 220 | contains "def check_f3"
C7540 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 225 | contains "def check_score"
C7541 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 187 | contains "settled"
C7542 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 213 | contains "access_gate"
C7543 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 214 | contains "check_preconditions"
C7544 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 123 | contains "def _purposes"
C7545 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 212 | contains "fixed_status"
C7546 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\PLAN_ADAPTER_29M.md | 13 | contains "父件摘要"
C7547 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\PLAN_ADAPTER_29M.md | 17 | contains "独立处置"
C7548 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\PLAN_ADAPTER_29M.md | 18 | contains "一个换行"
C7549 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\PLAN_ADAPTER_29M.md | 12 | contains "52 项"
C7550 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 73 | contains "ast.Module"
C7551 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 77 | contains "class _Memory"
C7552 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 161 | contains "if trial is None"
C7553 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | 155 | contains "if score else (GATE,)"
C7554 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 40 | contains "unchanged observed True"
C7555 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 45 | contains "unchanged observed True"
C7556 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 1 | contains "self observed"
C7557 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 38 | contains "adapter08.py observed"
C7558 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | 108 | contains "readback_29m.txt observed"
C7559 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 138 | contains "b10_sha256"
C7560 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\basis_adapter.txt | 143 | contains "certificate_sha256"
```
