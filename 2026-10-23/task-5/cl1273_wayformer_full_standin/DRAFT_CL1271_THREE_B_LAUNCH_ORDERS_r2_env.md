# CL1273 | Wayformer 开发盲拟合 · 三颗启动令 r2（环境引文订正，仅供走查） [C67][C76][N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 17:01 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**审查稿，冻结送签。** 负责人陆一铭须在硬条件经审查方确认后按定版摘要逐行决定。旧稿未获准启动 [C67][C71][C75][C76]。签名和台北时间以本人原回复另附。范围统一为 CL1206_DEV_BLIND_FIT_ONLY。原先的 B 签署只准签发及放置，未签本行就不启动该颗。签 07 或 08 不替代前颗许可 [C01][C02][C03][C05][C26][C31][C32][C35][C41][N01]。

## 1　三行启动令草案 [C01][C26][C31]

| 版本和尝试 | 拟签命令，均受第 2–5 节约束 | 负责人决定 |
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

### 3.1　外层留证和凌晨交接 [C21][C22][C23][C24][C27][C31][C67][C70]
- 由 241 原执行方在私有 tmux 内保留独立父进程。预先核准的外部回执位置拟为 /home/thsxw/cl788/wf1206_exit_cl1273/〈尝试号〉.json，独立于 runs 和 authority。父目录 0700，记录独占 0600。此处未获放置批准，未建目录。未落实外层记录与值守不得启动 [C21][C22][C23][C67][C75][N01]。
- 父进程按第 2 节生成并记录参数，用参数数组直接等待 /bin/bash 和原脚本。原脚本第 5–6 行关闭输出并 exec，父进程直接保留 wait 的正常退出码或信号，连同主机、尝试号、三参数、进程号、起止时间、外层异常即时落盘，同步文件和父目录。禁止取管道尾码、SSH 码或 tmux 退出代替。外层中断、未取得真实退出状态、文件同步失败一律按未知停。只核外部文件、许可公开回执及必要的根存在性，不探查内部 [C22][C23][C24][C27][C46][C67][C70][N01]。
- 05:00 前后交接由科研（9）值守保管正本，取得首份公开回执和外层码后按第 3 节对账，向原 Wayformer nuPlan 执行方交对账件、独立摘要和已签条件。由该执行方触发 07，08 同法。05:00 本身不触发。未部署自动接续，值守未到位则等待并报排程风险。12/16 02:51 是倒推 06 的最迟目标，不改变许可边界 [C21][C26][C31][C63][C67][C72][N01]。

## 4　停报分界 [C21][C23][C27][C31][C46]

- **确知未开始。** 已确认是该颗启动器退出码 2，且 /home/thsxw/cl788/wf1206/runs/〈种子〉 确认不存在，两项均满足才记未开始、未读研究数据，不计尝试。launch241.py 第 53 行先建根，第 62 行才交主管。保留调用、原预约和拒绝证据，追加核销，先停报原因。修正后经审查方明确回话、原绑定与授权仍有效、重新核对并预约，才可作为首次启动。不得自动再试。权限错误或无法判断存在性均不算不存在 [C21][C23][C27][C31][C46][N01]。
- **REFUSED 单列。** 公开 REFUSED 按 receipt.py 第 10、27 行单列为拒绝，保留原件与外层码，立即停报、不重试。已有根按 O4 处理，不能用拒绝码冲销。已发布回执与根不存在矛盾时不得归为未开始。FAILED 及其他未成功状态均不可接续 [C23][C27][C46][C67][C70][C72]。
- **根已存在而未成功。** 即使返回 2 也按 O4 停，不探查、不重试。任何不明退出、缺回执、通信中断或证据冲突，保留原预约，按已知事实分列，追加“待核可能访问”或“退出未知”，停止本组。不凭超时或消失推定零次。已提交成功而归档有疑点则锁定首次成功、停用并报。残件隔离不读，销毁须负责人亲口点名主机与路径。遇实质检查或安全拦截保留原证据停报，不改编码、拆分或换路 [C21][C23][C26][C27][C28][C31][C46][C49][C59][C60]。

## 5　实测与 7b 前向硬条件 [C67][C68][C69][C71][C72][C76][C93][C94][C95]
- 逐颗环境清单见 ENV_7B_CL1281.tsv 第 2–11 行。若以 GPU 前向替身作同环境准入证据，须与最终前向在主机、物理卡、构建、精度和批摆放上逐项相同。241 的 CPU 演练仅覆盖下列开发拟合分支。142 留出前向当前没有同环境替身证据，本稿不授权新增运行 [C67][C71][C76][C88][C93][C94][C95]。
- REPORT_CL1273_STANDIN.md 第 5–12、25–35 行及复核。06 全 2,915 窗正式 43 件替身主管在首个时隙成功，900.923 秒含等待。07、08 仅覆盖原载入和运行时核验，309.150、305.440 秒。未测三颗真实分支，不承诺首时隙或 8 小时上限必达 [C68][C69][C72][C73]。
- 开发前向原机 142 GPU0，A100-PCIE-40GB MIG 7g.40gb。06 运行头第 1 行、07 正式头第 470–488 行（459–461 行为证书）、08 第 418–443 行均为 Torch 2.11.0+cu128、float32/highest、确定性。每窗连续最多 128，实际尾批，证书单行。241 仅办理此次开发盲拟合，不能将 241 写成开发预测主机 [C23][C68][C74][C83][C84][C85][C86][C87]。
- 留出前向拟用 142 arm-a100，GPU1 整卡 NVIDIA A100-PCIE-40GB，UUID 以 a7fe 结尾。#2867 第 2–5、19、91、96、166 行盘点为驱动 570.124.06、Python 3.10.12、NumPy 2.2.6、cuDNN 包 9.19.0.56、Torch 2.11.0+cu128。phase.py 第 63、82–95 行核验 cl464/venv310、平台和运行件。forward142.py 第 29–35、53–68 行锁卡与模型。adapter.py 第 17–22、69–72 行为 CUBLAS_WORKSPACE_CONFIG=:4096:8、float32/highest、确定性且关闭 benchmark。软件盘点不替代实跑 [C77][C78][C79][C80][C82][C90]。
- **开发和留出同主机，卡实例与隔离方式不同。** 生产 GPU0 的历史驱动缺证。不能确认两阶段完全同环境。当前 inventory.review.json 第 2、17、107 行是 UNBOUND，environment、models 为空。本轮须先由审查方读完环境差异和证据再决定能否送签。正式环境实测与绑定在留出前向放行时另核，禁止切到 243 [C71][C76][C77][C84][C88][C90]。
- **留出内同颗正式成对比较按设计共用一个进程、一份模型和动作账。** 三颗分进程串行。phase.py 第 120–128 行、forward142.py 第 57–80 行、production_ledger_r6.py 第 14–41 行、production_ledger_r3.py 第 14–24 行与 ledger.py 第 11–18 行规定逐窗按原序连续 128，尾批照实。两臂在同一账内取对应动作，动作行号与批次可不同。此结论限同颗主账的模型前向，不涵盖跨种子、单行证书、独立噪声或之后策略计算。尚无留出进程记录，实际同进程及同环境待核 [C77][C78][C79][C81][C83][C89]。
- 如改机或后续卡型核不符，固定策略可能因输入轨迹、概率变化而改变选臂、排序或出手。先保留 142，核同规格可用性。仅在另批后用开发同输入同键、同检查点及批布局，比较首选与六路位移、概率、动作级及每窗最大值均值、冻结策略选择与门翻转。不得在新环境应用前假定等价。243 的旧对照不能验证 GPU1，亦不得据此打开留出源。本稿不含任何新前向 [C71][C74][C76][C84][N01]。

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
C67 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C68 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\REPORT_CL1273_STANDIN.md | b81acca94257216f3c00b2e48ec34a1778d44263be31a68944cfbcf1cb099fd1
C69 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\CLAIMS_REPORT_CL1273_STANDIN.txt | 7862ec44e45d4ad4dbbff726932a5601459fcae56cddb7f6c0a316751b5d57a4
C70 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C71 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C72 | sha | T5\cl1273_wayformer_full_standin\REVIEW_CL1273_241_r4.md | 3301fdf6d26dc11b413880f429eb59aa1f4139d3d65bed7d51c7b0f1f637b66d
C73 | sha | T5\cl1273_wayformer_full_standin\CLAIMS_REVIEW_CL1273_241_r4.txt | 72c03a1906208897b5a259b9b96c671aa3ee7f3899a99d1ca2661b83e4110918
C74 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C75 | sha | T5\cl1271_wayformer_b_issuance\DRAFT_CL1271_THREE_B_LAUNCH_ORDERS.md | bc84c255783003097dea9de0ba1492134cfc6cae0a6755b26d41807e19e68024
C76 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648
C77 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1
C78 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\phase.py | 43a2ee41efa82fc7412bb6078a106d0e5505ee0a45cf74ee84bda898bb5a3b78
C79 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C80 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C81 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C82 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C83 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C84 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501
C85 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C86 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01_EXTRACT.json | bfe2cbb07b8408f98aa153b1232a483d13dcfcc2b87192c01044b7b165b72489
C87 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb
C88 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\inventory.review.json | 27c19cd9613da37cc873073dc7bbb5524ddf3a771ff4e71c0766a9a83943039a
C89 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C90 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2867_10.2.15.142\stdout.txt | 6fcad21c2cf7f8d5f570680bb4edaf5fa2df11242e7d737990e12316ea7c06a2
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C93 | sha | T5\cl1281_241_gpu0_queue\REPORT_CL1281_241_QUEUE_7B_r2.md | d6690ff3a834ef73cf322fcacf4c8e4466d1a6b95efda1d637a331af9ad63b6b
C94 | sha | T5\cl1281_241_gpu0_queue\CLAIMS_REPORT_CL1281_241_QUEUE_7B_r2.txt | 60044268072d191d519a166282ff49d53949139b3c27d3ed6c546edd9b9be5e1
C95 | sha | T5\cl1281_241_gpu0_queue\ENV_7B_CL1281.tsv | 2615d49b8fba02ccc7eef45371ea98719e49bc4ebb896005626e7bab81e9c7a8
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
