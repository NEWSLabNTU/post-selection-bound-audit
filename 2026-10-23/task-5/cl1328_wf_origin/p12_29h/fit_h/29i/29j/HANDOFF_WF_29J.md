# Wayformer WOMD 29J 配置来源和受托子程序差异 [C130][C131]
Tier 1 - 若把局部字段当作完整配置的资格，开读前核验将失效。保留原停点，另走已获准的封存清单路径 [C130][C152][C153]。
Action: none

本件记录 29J 条件和已核局部。收到 29K 第 2 项后，整件配置不明即弃用，29J 模板只保留来源与接点证据，不列入 29K 部署。新单单独交付，不要求补出未用件 [C152][C153][C160][C165][C166]。

## 0　来件与范围 [C3][C4][C12][C130][C131]

第 07 版两技能和 v4 全文沿用。核填后摘要、回执末行与逐条对应，派单 24，原监督 68，前交 90。核本岗理由未见矛盾。其他格只看交接文证，不开其引用件。原端软件和固定元数据只沿前交，未用历史签收加条件，未复跑 29I。无接站、登记、实物、标签、评分或推送 [C3][C4][C12][C130][C131][C132][C133][C134][C150][C160][C179][C180]。

## 1　原写端、已有字段及未证项 [C16][C26][C32][C148][C163][C168]

- P7 写端第 151–168、180 行给出启动四字段、外头十七字段以及封存清单。清单只含状态、文件映射、分片数、时间。五个固定名称各存字节数和摘要。账本内头九字段，适配器的模型身份五加四，与原读法第 231 行一致。发布清单与原配置引用匹配。软件包只取原清单、指定代码和发布校验程序原句，未取配置或任一实际成员 [C16][C26][C32][C68][C94][C97][C103][C135][C147][C148][C161][C163][C164]。
- 每颗从原父端可核的访问键包括 seed、batch、path、model、cache、code、header、pid、time、finished、device、waiter_reference、params。补查原父端 30–35、60–77 行，params 与启动及外头摘要相等，且按原参数排序序列化复算。header 各引用在封存映射内逐一核，所需四键为启动、外头、内头和索引。不能推定第五键必在配置中。原记录末段对 params 的疑问由后查第 23–25 行补清，未改原记录 [C16][C135][C163][C167][C168][C169]。
- 两个发布构建程序和原等待器能证明其自身 cfg 的形状，不能证明 waiter_reference 整体等同 cfg。只凭已用 python、模型、头和摘要，不能排除每颗未取成员。完整配置若再涉及，需同版组装程序或对同摘要完整声明每颗及嵌套对象的字段说明。没有用读取该件的方式找字段。此缺口不传递给不读该件的 29K [C99][C100][C147][C163][C168][C152]。

## 2　原接口和输出 [C58][C59][C122][C126][C129][C165][C166]

29J 的 review_j.material 用原 31 件清单、固定模板、受托程序公开摘要、已准根和解释器生成 33 项软件表与原六参数。仅核定的绝对子入口接 --p12-meter-worker Wayformer。受托程序在原双流重定向与写钩后一次供给六个身份字段和八类已鉴真整件来源，原口只取一次，结果只交本进程。模板没有真实提供者，不据此签发。原号 4513 只在真退后判终态。29J 无文件输出，行政管道只回终态、实退、阶段、漏样、缺测和失败阶段 [C58][C59][C108][C122][C126][C129][C137][C149][C165][C166]。

两份名单、历史、账本原写法和原序、例外、中心车、帧 20 及原键锚点沿前件。真实安装、身份、隔离、连续资源与计量数均未由本机证明。真读前的补充和走查沿原令，当前 29K 工程不等额外签收或真读批准 [C4][C58][C95][C133][C130][C152]。

## 3　验收计划与实收 [C161][C162][C170][C171]

[写端计划](PLAN_WRITER_J.txt) 定义新增静核，与[合成计划](PLAN_ACCEPT_J.txt) 分开。写端记录 45 项，补查 53 行原据，接头 40 项全符。正例使用手造路径、进程与内存提供者，反例分测摘要、次序、错误输入及重复消费。三脚本外退均 0，前后摘要一致。未运行监督、任何真实受理、完整格或正式读取 [C161][C162][C163][C164][C167][C168][C169][C170][C171][C172][C173][C179]。

## 4　前提及实际命令 [C3][C177][C178][C179][C180]

[底单](records/refs_j.json) 逐行列 85 件类别和用途，另核两技能。Codex 本会话 PowerShell 205–233 原命令分三份，正文占位按同名新件恢复，无用日志常量等长遮蔽。直接 Python 三条为 215、222、227，只运行写端、原句提取和增量合成。对命令与脚本分别核危险调用，动态载入列明，未覆盖原生库、系统全局、外域与文证工具内部。234–238 仅独占落底单和脚本，239–243 为新单起始，244–245 为本次审计及保存，随后为本交接及文证门。无新增现场命令，不作目录穷举 [C3][C174][C175][C176][C177][C178][C179][C180]。

旧扫描第 981 行 HOLD 及原期望、首次退出均保留。旧稿 143 行确有 Popen。旧 PS 114–182 记录中 166 仅写稿，实际 178 运行另一脚本，经 187 行调原监督的 143 行，原三例实退 0、1、1。审计第 314–329 行区分命令、源码和既有退出，不据词命中改变旧判，也不推广到记录以外的执行。新审计只证所列范围 [C126][C133][C138][C139][C140][C141][C142][C143][C144][C145][C146][C151][C178][C179][C180]。

SUPERSEDED-OK owner_next_r2.py 仅原核源与写钩 [C122][C129]。
SUPERSEDED-OK accept_owner.py 仅旧稿命中归因，不执行 [C140][C179]。
SUPERSEDED-OK COLD27.sh 仅发布程序出处，不执行 [C94][C163]。
SUPERSEDED-OK make_main_release.py 两版仅对应原 cfg 来源，不下发 [C99][C100][C168]。

```claims
C3 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C12 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C16 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C32 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C58 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\custody_i.py | 771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6
C59 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\entry_i.py | fc506736fd66021cbd60ff1888b44af6102542cb020205cf03d0d05449666ea0
C68 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C94 | sha | T5\cl1327_wf_origin\r3\COLD27.sh | 08bd55753b10b07ef177b036914f8d6784d598d2421a1ed6f2217c96b1d2ab07
C95 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\HANDOFF_WF_29I.md | e136a3bef4d38eae6c1354ecdeeaab42218ec126c46aa7a049513defb94392d5
C97 | sha | T5\cl1306_keyan10\APPLICATIONS_CL1306_r2.md | 14bef71e2570765a37fc8279ea17eaf363b4a718ec1ccb6da63b9f18f9d2c98e
C99 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_release.py | 3d76d496af28dc76c54338d9e4e97d196029b9c88b2692c0a2584e62ad44170f
C100 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_release.py | 1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80
C103 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\origins_i.py | 1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392
C108 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C122 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_next_r2.py | c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8
C126 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C129 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_c4513.py | 5000dfed05edad06883e5eff1b743b1b02624d8e900136ad22900451886467c5
C130 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PER_CELL_29J_r3.md | 4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd
C131 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_PER_CELL_29J_r3.txt | c0d8903e9b139a714a6d20b1002cd610d5e7c508a1bbe6383fbde92048e04437
C132 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\HANDOFF_SUP_OPEN.md | 9a5c8e4998f2eaf6c33c9c48241c20c6a5525538bfaaf92ffd5b957a7ba2a473
C133 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\HANDOFF_OWNER_NEXT_29I.md | 1a9dba707ed1b0ed9704da62574f10450d6e56c8686102b59bdf15604c6f3bf9
C134 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\CLAIMS_HANDOFF_OWNER_NEXT_29I.txt | 1286ae801a46bcb2783ad51b7204c4fb156a500d9fa56bfe792aad80912ebfaf
C135 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\config_chain.txt | 97efb40ccf5bd7e16179493be823cb8b0c2fcfe421b2b64930c1ec23336def32
C137 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\wf_c4513.tsv | 2a5ce67003f9ac21505358ba1e4ad9094875a29be5316adfa79010d6b2bd84d2
C138 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\audit_next.txt | 4d96d83f244ab6ad9711314a1f6eeea9a2f6ec3c2106eb02dcb70f3e6214d163
C139 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\diagnose_scan.txt | 015f69e12f3ab692ddea745de40c98b6b9cb2f7ef424739ffba1ebf484bd5dc5
C140 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\accept_owner.py | 97272d0e1235e1b4e789decda869bdd7b7a91dee6782fa22b11fc6a26e80f5cb
C141 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\accept_c4513.py | cedf6e52dbae7ee3f2724103a0ffd27a47e0f2de359f1d08ae7edc2fb0aa9fcf
C142 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\audit_next.py | 691d4aed19f933d32eeaaf4d0785f5c4356bb015c0ebc933b6324d9afa448380
C143 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\calls1.json | 39cab247c624c4785f33a04c7c087d9b86bbec37364993396661480201a1edde
C144 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\calls2.json | 36e0141d5f3b11e2bb9a2c3a69a6335b10296c7f5d39cf81a370fd5d950788e5
C145 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\calls3.json | 80593d7520c35fafa49f14d622f25741e8f1afbae0a5f9bb26375940ccd21506
C146 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\calls4.json | 2f01fb48a6758008a35f4eac5f51f9c8d8e0d6a59de3ea325acb0737c83a502d
C147 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C148 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001
C149 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\runtime_open.tsv | bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33
C150 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\CLAIMS_HANDOFF_SUP_OPEN.txt | 9aef29a6b9d10b82ff2fd806b15212c6e284f00ee84b3902a04a8c5dfc710428
C151 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\c4513.txt | ebdf971935b87d2fee00a29c6d35dcbca1cccba97af5fc9c2e5f10a35d1f7d4f
C160 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\BOUNDARY_J.txt | 18dcdb93ab1e27f40fc8bd3465a869afd6e5c834ba33bb33c4b51fa5eac92a44
C161 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\writer_j.py | e0bae424f69cbb802883552c38170b5a9ee90b2b20254dc893490bc8d4b9ff58
C162 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\PLAN_WRITER_J.txt | 14a80b1635aa0fcb4e74ec1544920af553c4e8caee47344b94bf8c18e1876572
C163 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\writer_j.txt | 0dbc78d7599662ec54d9219f79f5fd054e53da23bc5e248a0df7cd84b260d714
C164 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\outer_writer_j.txt | 6b415a95f2d45c9920c96a9775bcf41deb870ecc79a8711e10f4f5f1f3122211
C165 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\wf_worker_j.py | 77c5be73588c74d011476bbbf68b190df9f1d84cdd18a89f0bee43fc97ea93a7
C166 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\review_j.py | 7b3ffbb83f04f4f5bdf8b536bcaf385b356b1aff0c5941ed1879b842d7b9c9f3
C167 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\leaf_j.py | 682c8e89fa7f717cbef4d75b75827b07a6305197ec55c01774e8eaa40bff467e
C168 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\leaf_j.txt | fd98a2e5c1b05c6d7f15ac2138dbe19c8c0662f8cf667dbfb9ac55f47bad6f0c
C169 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\outer_leaf_j.txt | 487bfb4d78f92c6b44b5802d44c7d9527365d00fe6a34b572195a34844d935a5
C170 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\accept_j.py | 80bb487340f689621a96d43b4ba268eabbf600265f8230ef81bac3ef3296df97
C171 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\PLAN_ACCEPT_J.txt | 9cc2e39737ed2c0d97ee0a7a87d86e9a858d16a5c09bafff3bea2b8eab6eb193
C172 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\accept_j.txt | dab9984f84753f77805b2230deed5145be46c903cae51bef634be02bd8270fc2
C173 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\outer_accept_j.txt | db048dd3774a119362aca4c8f5d29e44238af75366db58068a5f9694150ab139
C174 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\calls_j1.json | 91cd14ffac009c786bd56afccc27365b8a97e7367b4aa9df63a3b7c800a2c7f6
C175 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\calls_j2.json | 1fb101803b26d0d4b965109f504abc314008af0e6d11f57da4422547431e767b
C176 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\calls_j3.json | b50a6d7c9c9558edfcc8c9918b411353a289f79780cbade0e17ff3e90fd379dc
C177 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\refs_j.json | 009cd9fc0202e21327bc79a17672970123e0f09274a0504f9c03b2b1ffa374db
C178 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\audit_j.py | 7240b3ef0d0beab6564ee08c0c9f35468358a599708b8b92fe8bc9e0199e7a4c
C179 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\audit_j.txt | f4c6961f24346f147e663be2d49bf92a95e86609b809997c1fe4161a33806beb
C180 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29j\records\outer_audit_j.txt | e78e154cc6759bda1b66a780352bfb831d3eef1927aa127d2c1cc27cd6130611
C152 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C153 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_METER_FIRST_29K.txt | 6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362
```
