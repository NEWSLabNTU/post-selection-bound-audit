# CL1271 | Wayformer nuPlan 开发盲终拟合 · 三颗首次启动令合并签字单 [N01]
Tier 3 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 14:29 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**待签，当前三颗均未启动。** 请负责人陆一铭按本件最终 SHA256 分行决定。签名和台北时间以本人原回复另附。范围统一为 CL1206_DEV_BLIND_FIT_ONLY。原先的 B 签署只准签发及放置，未签本行就不启动该颗。签 07 或 08 不替代前颗许可 [C01][C02][C03][C05][C26][C31][C32][C35][C41][N01]。

## 1　三行启动令草案 [C01][C26][C31]

| 版本和尝试 | 拟签命令，均受第 2–4 节约束 | 负责人决定 |
|---|---|---|
| 06　wf20261006_a01 | 签准并办妥本颗预约后，由原 Wayformer nuPlan 执行方在 241 办理一次首次启动 [C08][C09][C10][C18][C31] | □ 同意　□ 暂缓 |
| 07　wf20261007_a01 | **06 首次成功且对账回执摘要相符**，才可办本颗预约并启动一次。满足条件即接续，无须临时再签 [C11][C12][C13][C19][C21][C31] | □ 同意条件式　□ 暂缓 |
| 08　wf20261008_a01 | **07 首次成功且对账回执摘要相符**，才可办本颗预约并启动一次。满足条件即接续，无须临时再签 [C14][C15][C16][C20][C21][C31] | □ 同意条件式　□ 暂缓 |

条件不满足立即停报。不重试、不跳颗、不请示绕行。签字可一次给齐，生效、预约和实际调用逐颗串行。由执行方和保管人接力，不假定已部署自动接续程序。08 结束即停。三行均不含 7b 第 13 项、142 操作、让卡、任何留出访问或删除 [C01][C05][C21][C26][C27][C31][C63][N01]。

## 2　按文件取参并留存 [C07][C17][C23][C24][C35][C37][C39]

唯一执行方在获准调用前使用绑定的 derive.py 从每颗配置的 system 读种子，计算 sign.json 原字节 SHA256，匹配 ISSUED_CL1271.tsv 中本颗 owner 的唯一行并验证路径、大小及实件摘要。保存脚本生成的三列，与 ARGUMENTS.tsv 及现场记录逐字节核对。按该行顺序程序化传入并在执行记录中保存实际三个参数和尝试号。禁止手抄、拼凑或从聊天取参数 [C07][C17][C18][C19][C20][C23][C35][C37][C39][C41][C63]。

| 参数 1 | 参数 2 · sign.json SHA256 | 参数 3 · owner SHA256 | 依据 |
|---|---|---|---|
| 20261006 | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c | 88416efcc72bca3d7e43d1dd547fec91c7a335a4db2583eec6510e1cbc4d6540 | 参数表第 2 行，签发表第 4 行 [C07][C10][C17][C39] |
| 20261007 | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c | d85a8eb2815ca4ae3ba2b75ce30b76ab1b8cf6701b5d72fe7bfc93913e4ca53d | 参数表第 3 行，签发表第 7 行 [C07][C13][C17][C39] |
| 20261008 | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c | c1793b7c950642d6d072234b0d65cc0228eeb42cf7a83edd89e74a3818ad39bb | 参数表第 4 行，签发表第 10 行 [C07][C16][C17][C39] |

主机 newslab-server-241，根 /home/thsxw/cl788/wf1206。Bash 显式调用其下 code/launch/blindfit_launch.sh，入口 launch241.py。私有 tmux、CPU 四线程、nice 19、禁用 CUDA。每颗上限 28,800 秒，一个开发读者生命周期，2,915 窗各取一次，P_diff 进程内复用。按绑定的首个 900 秒时隙及其后 900 秒周期接受许可回执，不探查私有目录、细时序或表现。任何已签输入或代码变化都不沿用本令 [C17][C21][C22][C23][C24][C26][C28][C46][C47][C61][C63]。

**签前已核。** #9399 的九件各两次回读相符。#9400 对三颗逐一核主机、解释器路径与版本串及摘要、166 个有序依赖条目、入口、43 项代码及清单、各自绑定、三件、计划和根。预核前后 runs 为空，无新建、无导入或执行 cl449。证据限观测时点。四个演练差异见 C33、C56。执行时仍保留原入口的全部校验 [C22][C23][C25][C33][C34][C35][C36][C38][C40][C41][C42][C43][C44][C45][C54][C55][C56][C57][C65]。

## 3　逐颗预约和成功对账 [C21][C26][C27][C31][C63]

1. 科研（9）保管唯一桌面正本。核本行有效签署及前件条件，在互斥锁内核原前缀、最新尾号及无冲突，按顺序追加本颗预约并回读。再对齐签单、owner、绑定与实际预约，才交唯一执行方。执行方一次下发，核开工记录。每次实际启动、访问、中断、未知分别据实追加回读。无预占、无覆盖 [C05][C06][C21][C26][C27][C49][C53][C58][C63]。
2. 成功要求前颗确有首份有效公开回执，路径为上述根下的 runs/〈种子〉/public/〈尝试号〉/RECEIPT.json。核规范 cl449-blindfit-receipt-v1、入口 cl1025-wf-blindfit-1.0、发布时隙、system、launch_id、SUCCESS、exit_status 为 0、nonfinite_flag 为 0，清单、绑定、六项输入摘要、开发源身份、五折计数及交接摘要等许可字段符合该颗绑定，且无退出冲突、归档疑点或未知。禁止以结果取值决定续跑 [C17][C18][C19][C20][C21][C26][C27][C28][C46][C47]。
3. 执行方按许可通道交原始公开回执和其 SHA256。保管人独立计算原字节摘要，与前一项记录相符后，核实际日志回读，形成独立的前颗对账回执，绑定本件最终摘要、前颗身份、公开回执摘要、成功状态与记账完成。将对账回执及其摘要分开交接。下一颗执行方从收到的对账回执原字节复算 SHA256，须与保管人独立登记下发值相等，且内引的前颗公开回执摘要与执行方留存值相等。禁止同一来源自比、预填未来摘要或用交接物摘要代替对账回执摘要。日志原件和日志摘要不外发 [C21][C26][C27][C31][C46][C47][C63][N01]。

## 4　停报分界 [C21][C23][C27][C31][C46]

- **确知未开始。** 已确认是该颗启动器退出码 2，且 /home/thsxw/cl788/wf1206/runs/〈种子〉 确认不存在，两项均满足才记未开始、未读研究数据，不计尝试。launch241.py 第 53 行先建根，第 62 行才交主管。保留调用、原预约和拒绝证据，追加核销，先停报原因。修正后经审查方明确回话、原绑定与授权仍有效、重新核对并预约，才可作为首次启动。不得自动再试。权限错误或无法判断存在性均不算不存在 [C21][C23][C27][C31][C46][N01]。
- **根已存在而未成功。** 即使返回 2 也按 O4 停，不探查、不重试。任何不明退出、缺回执、通信中断或证据冲突，保留原预约，按已知事实分列，追加“待核可能访问”或“退出未知”，停止本组。不凭超时或消失推定零次。已提交成功而归档有疑点则锁定首次成功、停用并报。残件隔离不读，销毁须负责人亲口点名主机与路径。遇实质检查或安全拦截保留原证据停报，不改编码、拆分或换路 [C21][C23][C26][C27][C28][C31][C46][C49][C59][C60]。

负责人陆一铭　签署时间 ______　按本件最终摘要和上述三行明确回复，保留原回复另附。本件和相邻门禁本身不产生授权 [C01][C31][C32][C62][C64][C66][N01]。

```claims
C01 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_B.txt | 6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017
C02 | sha | T5\cl1271_wayformer_b_issuance\SOURCE_CL1271.json | 224fb1449fc764cbc2978fee46aec68b9054d12245dc9e4ee3d4bf34bfb8761e
C03 | sha | T5\cl1267_wayformer_b_live_and_issuance\SIGN_CL1267_B_NINE_ITEMS_r3.md | 5877086a6dad9af96442879a3ceb16056f80d6fa459a6fe776a530e27e023431
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267_live\ISSUANCE_INPUTS.tsv | 1428b2ae686a4075c6b9ac0c62ad1aa56601e12ea1b708899add12bed0f5596a
C05 | sha | T5\cl1267_wayformer_b_live_and_issuance\GATE_CL1267_B_FINAL_AND_7B_SCHEDULE.md | 1abfc93b116d9cbc6f108140af7fb3ac9e81bede1c78d41d004024518aeea0a0
C06 | sha | T5\cl1267_wayformer_b_live_and_issuance\independent\REVIEW_CL1267_B.md | 2912d38561e4a9d0531461e309a5f491ca0dcb5994caf56408b25432baa36cc7
C07 | sha | T5\cl1271_wayformer_b_issuance\ISSUED_CL1271.tsv | e44a582e750e143326a35a4993e187db98f83ad30faae24d3599e047c0373f0f
C08 | sha | T5\cl1271_wayformer_b_issuance\authority\20261006.unlock.json | 7a15dd83c7229f25cc6a9ef29beaf6f3d49e9d670fef4bfcdada7dfd5cf31de6
C09 | sha | T5\cl1271_wayformer_b_issuance\authority\20261006.release.json | 91cbc34b62f8e05a285e4d36664e93dfc2a00c07fc5d388196181954b7dcf04c
C10 | sha | T5\cl1271_wayformer_b_issuance\authority\20261006.owner.json | 88416efcc72bca3d7e43d1dd547fec91c7a335a4db2583eec6510e1cbc4d6540
C11 | sha | T5\cl1271_wayformer_b_issuance\authority\20261007.unlock.json | 31146a31c7feab0cbbdf1f8a5ea5f83e9b5ad395c36fbbc6efd3a2d374782c62
C12 | sha | T5\cl1271_wayformer_b_issuance\authority\20261007.release.json | 6c84252e9292dbb531cd2e942bf76f680a0d258b8271d94125a163f29469ea6f
C13 | sha | T5\cl1271_wayformer_b_issuance\authority\20261007.owner.json | d85a8eb2815ca4ae3ba2b75ce30b76ab1b8cf6701b5d72fe7bfc93913e4ca53d
C14 | sha | T5\cl1271_wayformer_b_issuance\authority\20261008.unlock.json | 70628d516972e673a5914affae45d40dad386cd0270977cf0763b83bc419554a
C15 | sha | T5\cl1271_wayformer_b_issuance\authority\20261008.release.json | 5e665a8c3df77f5113dd2bb5b08ccd5729df0bca7197c64a50125c8efe4d0e9e
C16 | sha | T5\cl1271_wayformer_b_issuance\authority\20261008.owner.json | c1793b7c950642d6d072234b0d65cc0228eeb42cf7a83edd89e74a3818ad39bb
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\sign.json | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261007.json | 6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261008.json | 4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C25 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C26 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C27 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C29 | sha | T5\cl1267_wayformer_b_live_and_issuance\CLAIMS_GATE_CL1267_B_FINAL_AND_7B_SCHEDULE.txt | cd29d2f12491bf2795551a8b9d2ab663b7d15f36394feba1960e16351a644dc7
C30 | sha | T5\cl1267_wayformer_b_live_and_issuance\independent\CLAIMS_REVIEW_CL1267_B.txt | 8c01562ed079fbd865edb1e46f668968c54423c3ff674f12f335708c42ddfa04
C31 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_REVIEW.txt | 7e5daac7f5e254ba04f62353548acb1e57df7487ddf1a38e448d9a2c6b29da72
C32 | sha | T5\cl1271_wayformer_b_issuance\SIGNER_CL1271_B.txt | dc597dcb23779c255c8205d7e966455afd198a461c5b9a7d18e92b56b66ce143
C33 | sha | T5\cl1271_wayformer_b_issuance\REPORT_CL1271_B_IDENTITY_AND_CODE43.md | 7c22a1d6b9096997b29aa5c3588c7c391cbafeb44c85c059a65cd1c206fa6862
C34 | sha | T5\cl1271_wayformer_b_issuance\CLAIMS_REPORT_CL1271_B_IDENTITY_AND_CODE43.txt | 5b619baf1351a29b8effdec891ff61a1b6d5d65cd9935194a43ecb197ac58340
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\REPORT_CL1271A_READONLY.md | de4e2cd7a84352c178dc64f85761763159f932fa14288a37b89238c371cb093c
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\CLAIMS_REPORT_CL1271A_READONLY.txt | aa48233ca928a3c9c8d5783222d6527df8ba89c6377e3d3858ad3c2e8f6b68fe
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\derive.py | ee4837f086e72505f00d61c8662d4a7bd13dcdd666120d369f81a12198439f6a
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\inspect241.py | 1b5639b91cf35421e85c7e6fb388eb56841d9b1e0b43abc627d2acab5e1fec89
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\ARGUMENTS.tsv | 0f2bf09c0237a38063bdfd876de3eca5361f6aed285b222a176b0af7a7aa25a2
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\LIVE_FILES.tsv | 399cc7b639b7b252d20b46a88bd6fd46ff2793d8ef4c7ba469cfa83cf0090241
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\FINDINGS.json | 9ba6952e5e919db10287e86306787f436ed8048d605c7f592d16675e52b85d48
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\REPORT_CL1271_PLACEMENT.md | f453c52adac4a314c095ab68e5645a86c2f416338474318244d1b844c396f826
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\CLAIMS_REPORT_CL1271_PLACEMENT.txt | e468cad4e75288738757318b94ace572806e5b049ec2c9813dcb2fb039ddb9be
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\PLACEMENT_9.tsv | 14c206aa1493e58d6b603648f1e9065b4d22ce65b5416ebc64865d7b9d11d7b1
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\RECEIPT.json | 53a5b1621211892d6178b270f66c9193bdd6bc4f90416d8549c3164f0703a667
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C48 | sha | T5\cl1271_wayformer_b_issuance\REVIEW_FILES_CL1271.tsv | 54dc5ef63200d2e404ade4461daea0241ca2eaa821f25fe3e175181f4a3e6db3
C49 | sha | T5\cl1227_wf_o4_b_owner_record\REPORT_CL1227_TIMESTAMP.md | b45df95bc81dcecafa64fc8d485b5118ad2e6f743d87372af89e19623a73d5f5
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267a_members\REPORT_CL1267A_MEMBERS.md | 8caab604a0c0757bfb7804b3c85c727c08483ad254291e05f43e0e0e6b4a71b6
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267a_members\WALK_CL1267A.tsv | 918f9a1743e0fae882edf4fcbdd1478e1980b1eabb082a638493db22c417ee5a
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267a_members\EVIDENCE_CL1267A.tsv | 080c11de4bbaa0454b95d06ebd1d81b5d6b1e39f15bca34511512ec5e3e987af
C53 | sha | T5\cl1267_wayformer_b_live_and_issuance\LOCK_OBSERVATION_CL1267.txt | e8bd74b8e86a4de88b9c580b110ec3ab0b3c1900f39994c0be58a02acac3a2bd
C54 | sha | T5\cl1271_wayformer_b_issuance\DISPATCH_CL1271A_241_READONLY.md | 1d574a73eb553b8d8df5b133d4eed573d2175ac30235d47e3a7909a905b1e7a0
C55 | sha | T5\cl1271_wayformer_b_issuance\CLAIMS_DISPATCH_CL1271A_241_READONLY.txt | 06001193c36594f0313db23564bae2f8d3465a2936ba5730d08d01f0351d880a
C56 | sha | T5\cl1271_wayformer_b_issuance\CODE43_CL1271.tsv | dd992124eb77e17ffd6d9948ba724dc69095c3116c2ea50fac0e813388d47a0c
C57 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\REPORT_CL1229C.md | 50782edf68608219b09dc12b67d9aec700ec327cea46e210ebfd0747da9518ed
C58 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C59 | sha | T5\cl1270_coordination_record\OWNER_CL1270_ENGINEERING.txt | 4398bea1740f26790d55f4329afe22318918253e72e94dadf2a19f148dde541f
C60 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C61 | sha | T5\cl1271_wayformer_b_issuance\DESIGN_CL1271_B_20261215.md | cc30bcc4123480b3a7b2d065f5116d18388718a181f528017a49b08feb10c6a6
C62 | sha | T5\cl1271_wayformer_b_issuance\CLAIMS_DESIGN_CL1271_B_20261215.txt | 5b345d703ee6295e56d306bdeda3e953d50c56d993e652cf525bc6b18383f9b0
C63 | sha | T5\cl1271_wayformer_b_issuance\WALK_CL1271_B_20261215.md | fbc896dc0c7f30f8a15d9ee6211558164e4755c74f2e91487cda49e07bf8cfb2
C64 | sha | T5\cl1271_wayformer_b_issuance\CLAIMS_WALK_CL1271_B_20261215.txt | aac3a0002a03548283b2555f2ba60d400fbe128ba8f3a33c53f549be3fc38295
C65 | sha | T5\cl1271_wayformer_b_issuance\EVIDENCE_CL1271_B_20261215.md | e1cbddcb858ac17c107cafb0fa42c963c2642116d9f3cdeeb5604f95564c5f33
C66 | sha | T5\cl1271_wayformer_b_issuance\CLAIMS_EVIDENCE_CL1271_B_20261215.txt | c0180d92e4ace3dc10f5c51b5d1fa6afbd6eb8bfd402e6b178c1d5bd1d760cb7
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
