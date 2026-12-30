# Wayformer WOMD　AW2 W05 噪声序号与动作键核对

Tier 1 - 本机虚构键四例均符合预期。原正幅总索引不足以证明逐窗物理身份。分两次读仍待确认，原停点不变 [C1][C7][C8][C14][C21]。
Action: none

## 0　范围与前提 [C1][C2][C3][C4][C5][C6]

本单第 8 行承接前单 AW。核本单、前单、两份相邻回执、原委托和本人要求的摘要。两回执均 PASS，按条目核回执文字各 20、17 项，另核本单原编号 13、172、170、179、208 的文件。未据回执展开其他岗材料。第 07 版两技能及核对纪律 v4 沿用。本次范围内未见与派发相冲突的证据。沿用原行政定位，已办部分和原拒绝均不重开。主读与本项资格分别判断，PC41 独立办理 [C1][C2][C3][C4][C5][C6][C7][C8][C20][C21][C22]。

## 1　清单与原序号 [C8][C9][C10][C11][C12]

对三颗分别按种子、方法、方法内从零开始的幅度序号对位，每颗正幅 4＋4＋2 件。N1、N1b 的序号 0 至 3 分别为 0.1、0.3、1.0、3.0 米，N2 的 0、1 分别为 0.01、0.1 米。这些是原固定配置标签。相同幅度跨方法不能据此合并。零幅前置另核，未算入十件。件间顺序和将来读几次均不由生成顺序推出 [C1][C8][C9][C10][C11][C12][C14]。

生产入口 noise_wf.py 第 69–75、143–153、178–196、229–253 行以完整缓存中唯一 recording_id 的 UTF-8 顺序从零编号。先保留原 ordinal 与 window_id 和输入身份，再按方法确定哪些窗有记录。不能按 window_id 摘要另排，不能剔除空候选窗后重编。冻结适配第 38–49 行取原常量和指定函数。方向序列的定位用原根种子、方法号、幅度序号和完整窗序号，方法号 N1、N1b、N2 依次为 1、3、2。模型种子另作来源绑定 [C9][C10][C11][C12][C13][C16]。

按 WF.md 第 25–27 行及写出程序，需区分整件头、逐窗索引及逐窗伴随元数据。头部核原种子及权重、正式来源、缓存、代码、窗表、版本、装批和幅度。逐窗索引只能定位到窗，核动作要有同源的有序 meta.keys、维度、批界以及原窗和输入的对应证据 [C8][C9][C10][C13][C14][C17]。

## 2　各方法能还原什么 [C12][C13][C14][C15][C16][C17]

令 k 为扣除自车后连续占用的槽数，L 为原窗外候选数。原槽表的第 0 槽为自车。下列映射取原槽序和候选序。N1、N1b 在 L 为零时无该窗分片，其余窗都按 q 从 0 到 kL−1 核对，跨批不归零 [C12][C13][C14][C15][C16][C17]。

- N1 的键只存整数 q。受扰槽 o 为 1＋q 整除 L，方向位置为 q。q 对 L 的余数是该槽的重复序号，不能用作换入对象。要恢复对象身份还缺同窗原 slot_ids 与其来源绑定 [C12][C13][C16][C17]。
- N1b 同样只存 q。一次同时扰动全部 k 个占用槽，槽 o 的方向位置为 q×k＋o−1。原槽表可还原整组对象，不能把一次联合动作归给单一槽或供体 [C12][C13][C16][C17]。
- N2 的 full 逐窗键直接含 kind、slot、candidate、object_id、candidate_id。先 S0，再按槽升序删除 D，最后按槽为外层、候选序号从零递增为内层替换 R。无候选时仍保留 S0 与适用的 D。无对应序号为 −1，无对应身份为空。原占用槽方向位置为 o−1，候选 i 为 k＋i，同窗动作复用。带扰动的 S0 不等同于干净基线。可从逐窗键读取物理对应，独立核齐全及顺序仍需同源 slot_ids、candidate_ids 与原动作表 [C12][C13][C14][C15][C16][C17]。

原 history.py 第 18–46、55–84、220–224 行和 ledger.py 第 11–18、63–69、88–103 行给出可对照的来源。现缺原端对三颗同套十件的真实覆盖、完整窗序与同一输入、逐窗伴随元数据及槽表和动作表同源性的认证。未断言实物缺失、预测相等或两次读已定。若后续获准，应在原域核对应，只凭数量或总索引不足以解除停点 [C1][C7][C8][C9][C14][C16][C17]。

## 3　四个纸样的首跑与审计 [C18][C19][C20][C21][C22][C23][C24][C25]

先固定计划及两个脚本，再以本机四个封闭名称各跑一次。检查器不接受真实文件或任意输入行。三组虚构键共用一套十件定义，含空候选窗和跨 128 行的批界。预期与实见逐项相同，首跑退出 0 [C18][C19][C20][C21][C22]。

- 完整清单通过，返回 PAPER_ONLY [C18][C19][C21]。
- N1b 对调相邻 q 127 与 128，数量不变，返回 Q_ORDER [C18][C19][C21]。
- N2 首档序号不动而改为次档标签，返回 AMPLITUDE_INDEX [C18][C19][C21]。
- N2 缺一个替换键，返回 N2_KEY_MISSING [C18][C19][C21]。

底单来自本会话命令记录，x105 至 x118 共 14 条，前提与对应节次随行记录，实退均为 0。New-Item 与 CreateNew 只建新件，Replace 只处理换行，exec 加载固定摘要的纸样代码，pop 只从内存虚构清单去掉一个键。审计后只整理本次材料和运行文档交接核验。本次无意外拒绝或重试，无应交未到的本机纸样。没有接站、开实物、读取账户或科学数据、生成实际读取入口、计算噪声或评分 [C1][C18][C19][C20][C21][C22][C23][C24][C25]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_ENGINEERING_WOMD_28A.md | c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_ENGINEERING_WOMD_28A.txt | 53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad
C3 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_matrix28.json | 1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b
C5 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md | 1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba
C6 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_AUX_FOUR_PC_EVIDENCE_20261228.txt | 511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c
C7 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_aw_stage28.json | d64de0f2a0dcebe365024999c61fdc397be337cd05cdb63dd224464cd3ccb182
C8 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C9 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_r30.py | 08412f04673b09c5d2592f1dd0cbe5f3b1137a9cfe9c705ca3e0508ae7c6b520
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_frozen.py | 8c117da7112aa53bcbf3a0bd423e0b6940f74932e6b4d70f0a6a90d5ac5d27ca
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_artifacts.py | c73aaa4f75ba9afbee505a574c73f73cf2da162a734e8d1dfddf7e3719f9000e
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_reference.py | e3bc5b58c3c0bb99ce42671d7865f7152803dc81fcae709babc5d51a4e8d4368
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C18 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\plan.txt | d143e59a69cc0c40eb127b7704d6bd47e67e6c9550ffca53a8810519347537bc
C19 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\aw2_keys.py | d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca
C20 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\run_aw2.py | 04d0b928567e20346393a6742eab3abd4fa9aea431f4cb4fed3f067f71b25f23
C21 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\records\cases.txt | 57ab1062d9af6e4444c896bc69b56e764e0e3a37e9d255ea03a426eaeded2465
C22 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\records\commands.tsv | c018ee6e167ee3c832c1620ab8c0902dd860b1a28565ec6c3e5f003cc4dfa494
C23 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\scope.txt | 880e20b7540709562f5b8490782a65979a905636e63a245ca0e6664e4ac67c28
C24 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\audit.py | fd9ecaa2233aa721c05f0d7a025680d7ce28439701beabff6d8240ec411d15be
C25 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\records\audit.txt | 93a65f1a616af06b6b2920de57a8df96a7743c14cb73420e4784a2a8f4fed11a
```
