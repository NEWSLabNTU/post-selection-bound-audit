# NDPNet 当班文证衔接 R3 [C1400][C1401]
Tier 1 - 仅本机软件准备。未接站、未核发、未消费原号 [C1414][C1416][C1450]。
Action: none
2026-12-29 14:41 台北。受限附件 v6 通过，普通行政依据见 C1412 和 C1414，原件仍由本岗独享保管 [C6340][C1410][C1411][C1412][C1413][C1414]。

## 0 第零步 [C1400][C1401][C1402][C1403]
派单和相邻回执、所列十三件、两技能 07、核对纪律 v4 及原拒已核。原拒与末两列冲突相符，未发现相反依据。原 R2 文件和原拒保留，本交接另列 R3 授权入口，不改变原软件、原号、包装器或权限 [C13][C27][C1800][C1400][C1403][C1420][C6559][C6560][C6561][C6568]。
统筹首稿另有两处 P10，原第 17、19 行 NOWRITE 注释需附对应依据，正式单另核。此交接未处理统筹稿 [C6568][C1400]。

## 1 当班单约定 [C1406][C6581]
正式单须有唯一独立行 `Action: run`。以下示意行仅替换两个时刻为 Unix 整数秒，含开始不含截止。其余逐字保留，行末不加文字 [C1406][C1409]。
```text
NDP_INSTALL_ONCE | ND29O-SW01 | ND29O-local | 1 | 241 | 180 | <start_unix_s> | <end_unix_s> | [C6467] | [C6581]
```
正式单唯一末尾 claims 块按本件末块原样各取 C6467 与 C6581 一行。前者用 sha 绑定原 compose.txt，后者用 exec 绑定 dispatch_r3.ps1，路径与完整摘要均须相符。程序实读原回执首行与固定请求长度及摘要，实比所持字节和附件中请求、程序及回执三条绑定，同时实测新版入口全摘要 [C1406][C6467][C6581][C1409][C1412]。
当班另令由统筹在原通道给出 takeover 下的正式单文件名、填时全文摘要及相邻回执摘要。文件名主体限英文字母、数字、短横或下划线，扩展名为 .md。核单还须独立核签发来源、交口、撤回与冲突。摘要本身不能确认签发人 [C1406][C1400][C6435]。
原岗届时先核入口摘要，在新 PowerShell 点载该入口，由 Invoke-NdInstall 接 OrderName、OrderSha、ReceiptSha 和显式 Issue。验权读双方文件与原域签件，核时段后在原锁内排他记用，再核截止，原包装器超时 180 秒。任何发后不确定均不补发。此次本机复核未带 Issue [C6581][C1406][C1413][C1414][C6528]。

## 2 新增核验 [C1404][C1405][C1407][C1408][C1409]
按事前计划实比入口差分与正确引用。两列缺括号、错号、裸值及声明重复、缺失、种类、路径、摘要错误共十六例，旧程序、回执变动、所持内容变动和三项附件变动另六例，均按预期拒绝。未重跑原软件测试，未验证真实当班许可或现场安装 [C1404][C1407][C1408][C1409][C6494][C6495]。

## 3 行政读回及前提 [C1412][C1414]
访问 47 项、绑定 13 项核符，权限核验无拒绝，原拒保留。原域持柄链稳定，原请求一致，复核时 0001 空闲。仍须发前再核 [C1410][C1411][C1412][C1413][C1414][C6581]。
Codex 本会话自扫，范围为本单核对至本机复核后读回共 18 条命令及具名脚本。底单及逐组前提、背景、工具与动态项补记见登记，原样扫描输出见 C1450。未含扫描自身和交接收尾，无服务器命令或读数 [C1415][C1416][C1417][C1418][C1419][C1450]。

```claims
C6528 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PRIVATE_ANNEX_REVIEW_29O.md | 5f32e3c8e6bf90fc0e96d0ae0e6d76cbafa422f65b6d6eadf026538acff6c334
C6559 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\dispatch_r2.ps1 | cf38d2f25eca9c75a3271cf97a419c1714d9ba2e632f411c4a96e01a054d24c0
C6560 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\issuer_r2.py | a5737f22ad01a88b5e7027003198f306ee52b7ff9d65f7c705bc92263ee79f09
C6561 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\annex_r2Gate.txt | 9fda9b243c449f1677d2ccb7c7f50d767108c43886bc626f9118ca033fee8522
C6568 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_SW_ONCE_29O.txt | d4b0b38c5e1f47514b0b61618ed6f03ad9bca91e72afb29571022eb2c1e37989
C1400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_PRIVATE_REQUEST_BIND_29O.md | 5310269f105f6da2a4ed2f0a430aeacdaa057cb6e848a77b4d77db2c6f5982c3
C1401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_PRIVATE_REQUEST_BIND_29O.txt | ba9c10bba76363fe75cf1d4c1959a57fc7682ed619c6b2805350198c755b35a7
C1402 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\zero_r3.ps1 | ef6041b332c8e88b9cee6a6b7147310edb25497a8c3955509eef2b8d789d6cdf
C1403 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\zero_r3.txt | 1f17377b9b00aa49d1d6a8274fbb68d5c96bcb75a42fb0aa486b4675bf73d40f
C1404 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\PLAN_R3.txt | f0d90ab0485676e54d4d9eacf71e7b6eb84055836ce5a1f393572473d960e7f8
C1405 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\R3_PINS.txt | 6a7054ea101052079c8651e8e1afb676c2a872acb826401c1dc7cbfa57cd2647
C1406 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\issuer_r3.py | 05a23cbfed5dd16011c433c80cf12f1e4fc651351d58e31455aebb3e00ee2efd
C1407 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\bind_check.py | 737a285a6b753a5d316f0e17222cf004232ece5a3c105431c10760f06745decb
C1408 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\bind.diff | 1059add7eb89538cc9242ecb69a4d52af32d491ae8afeaa80f09a1b462dee71c
C1409 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\bind_check.txt | 502151112fb4d0d2b301d5421bba3f5ba989faa7e5917dd3394d86d420973a64
C1410 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\annex_r3.ps1 | ef19dd887295b9beb46544267648da27508b3063d08a1487b94f9fcd4f58a61f
C1411 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\annex_r3Draft.txt | edefce56c1255db2c526e437b9fc0b1b7159db6a8053088bd1250781a424f008
C1412 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\annex_r3Gate.txt | 6e2fee21c0397de937202bfde6f409589f362de24c056a79fe385ff5c855691b
C1413 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\review_r3.ps1 | 524aca42400b5314afac9489b727f958fedf117c8bcc63f4190f3b838d95613b
C1414 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\review_r3.txt | 842d26daaee6f773e90911cb361021ff088972faad0d26842d03814f7fc2b1de
C1415 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\scan_r3.py | 21246860f830cabeeeb2239f87937e7bd699a9415c469acd92dada82fee47f12
C1416 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\register_r3.txt | 3932561a865e8e178ef1b898478296f881fdfac63a3b2bb17bbca75b7cf94fec
C1417 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\r3prefix.json | d85f5fb969953ae320e5bbb6d3522394ca2bd3206c4eee4b081c94ead018e0af
C1418 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\r3cmd0.jsonl | 0da1c87c7b687b6d4413bb27824fab98921d9868a035b951c0a17df3778a08fa
C1419 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\r3cmd1.jsonl | 107195bf7ca52a0f352691cab673f8d5a348e58a3865cc8a5476185e47e44fe6
C1420 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\CLAIMS_HANDOFF_CONTACT_R2.txt | a5bd088fcbf4b9f4166abb6422db5274a062be226ff4ff694e32aa26669996f1
C6581 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\dispatch_r3.ps1 | 88b2645c114faf286d90576a4c28085c95b3027f38d92653852327d79438b8b8
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C6340 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C6435 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PACKAGE_CONTACT_29O.md | e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca
C6467 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\compose.txt | 65d430fcf3b0fa09cfd2f1d254bdc3f08f221c54a3a7d2dd870b268b6c6e37c7
C6494 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_software_preissue_29o.py | 110045df30d981e213e84de5900c2d2a3e4330d7f5b57f4d8304f8851ec8b3de
C6495 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\p12_software_preissue_29o.txt | de371b84337864df7b08151795af30d1c7a189514c48619dc4955527964b4b3f
C1450 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\scan_r3.txt | 74ff373097c9da11d8cbb61ae6b4613e02fc8056c54439041d8b752de861b5e6
```
