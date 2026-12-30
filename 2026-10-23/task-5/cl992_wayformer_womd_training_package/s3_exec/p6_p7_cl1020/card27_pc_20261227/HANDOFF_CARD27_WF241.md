# CARD27 · Wayformer WOMD · 241 单次只读回传与停报

Tier 1 - 把未返回的设备或未打开的分片算作可用，会影响排期。保留首件，按原始回传判明未证范围 [C60][C75][C78]。
Action: none

**原口已退出，PC 验收 HOLD。** 本文交付原始观察和停点，供统筹核收。不产生新的上站、设备使用、读取、签发或科学决定，不改变原预留。工作记录写在本件旁的 records，原口记录在本机原日志目录 [C60][C72][C74][C78][C82]。

## 1　实际退出和第 0 步

- 研究规范第 07 版，核对纪律 v4。受托原问分两项，统筹负责工程排期，原 wf241 线程与原程序身份对应。现场单及准备单相邻文证均通过，正式单 16 个绑定逐件核对。准备单 19 个绑定沿首次核对，续办复核 18 个文件并按原回执核余下 C2005 项的文件身份。保留首次在旧行政材料连带见历史封存摘要的停报，未重开涉及该值的旧件，未取用该值或打开封存实物 [C1][C2][C3][C4][C5][C6][C16][C42][C43][C60][C61][C62][C65][C66]。
- 现场单第 9–17 行已解决上次停点。设备必须当场读数，历史段数不能推出实际产物存在。首次报告、固定写出依据、独立静核和原岗静核之间未见其他矛盾。本会话收到统筹单独时段，发前未收到撤回或冲突通知，原岗未先发。共享日志只取目录编号，发前目录数 12750，下一编号无冲突 [C60][C62][C63][C66][C68][C69][C70][C71]。
- 台北 2026-12-27 22:56:00 至 22:56:02，原账号 thsxw 经原包装器一次前台执行 r2，编号 12751。远端 rc 0，外层实退 0，错误流空，收尾 CARD27 END。两流及请求的传输字节摘要与 meta 对上。PC 的 request.txt 以本机换行保存，归一换行与发送稿逐字节相符，两者原始摘要分别列在 C73 和 C41。22:56:12 已在原线程交还共用时段 [C15][C41][C70][C71][C72][C73][C74][C75][C76][C78][C82]。
- 原验收器 receipt_check.py:33 固定预期 41 行，实收 40 行，报 HOLD lines，验收器退出 1。第 34 行起逐设备、卷、逐项和余行检查未执行。两张设备是我额外预设的数量，现场单未规定应返回两行。此差异不能解释设备未显示的原因。保留原计划、原程序和首份失败，不改期望、不重跑、不补探 [C60][C64][C75][C77][C78][C80]。

## 2　设备与卷，按原始行列示

原 stdout.txt:1–3 中，设备 0 为 NVIDIA GeForce RTX 5090，显存已用 19 MiB，利用率 0%。该时点未见设备 1 的返回行，不把它算作空闲、故障或已移除。118 GPU1 和 241 的 MTR nuPlan 原预留照旧，未占卡，未查用户或进程 [C1][C14][C41][C60][C75]。

| 卷 | 可用字节 | 可用 inode | 原证 |
| --- | ---: | ---: | --- |
| /mnt/evo | 166993063936 | 117023135 | [C75] |
| /home | 194151604224 | 231164652 | [C75] |

## 3　噪声回传，按原始行列示

06 在 /mnt/evo 的原 sets，阶段 1 至 11。07 同卷，阶段 0 至 10。08 在 /home 的原 sets，阶段 0 至 10。三颗顺序均为 zero_gates、N1_a0、N1b_a0、N2_a0、N2_a1、N1_a1、N1b_a1、N1_a2、N1b_a2、N1_a3、N1b_a3。实际根、固定目录与段号逐项见预检的 planned 行 [C20][C21][C22][C23][C27][C41][C66][C75]。

| 对象 | 三颗原始 PRESENT 记录 | 依据 |
| --- | ---: | --- |
| 零幅组的 SEAL.json 普通标记 | 3 | [C31][C41][C75] |
| 零幅组的 WINDOWS.jsonl 固定产物 | 3 | [C30][C31][C41][C75] |
| 原单正幅范围内 N1、N1b 各 10、30、100、300 厘米的标记 | 24 | [C14][C20][C33][C34][C35][C75] |
| 同范围 N2 的 10 厘米标记，单列 | 3 | [C20][C33][C35][C75] |
| 其他 N2 的 1 厘米标记，单列 | 3 | [C20][C33][C35][C75] |

原输出第 4–15、16–27、28–39 行分别对应 06、07、08，以上为原文观察，逐行程序验收仍停。noise_r30.py:88–102 调用原零幅写出，noise_wf.py:200–226 固定写 WINDOWS.jsonl，正幅 share 由逐窗身份构造分片名，动作数为空时可无预测分片。只查两个固定叶名的元数据，父目录逐级不跟链。未开叶文件、未查正幅分片，不能据此认定内容齐全、可评分或曾否读标签 [C30][C31][C32][C36][C41][C75][C77][C78]。

## 4　BYTE27 独立留缺

原 241 九件请求第 14 行排除 Wayformer，旧核收第 27–29、36 行及复核第 44–46 行均止于名称或计划。原 81 件代码布局可绑定入口和源码。native.py:74–89 在同一对象组织特征与目标等字段，129–137 在内存形成折、设计阵和供窗索引。源码身份无法充当逐件纯净证明 [C9][C10][C12][C13][C16][C37][C38][C39][C66]。

三颗均未找到同时有原清单确切定位、独立可信历史全摘要、打开前无标签证明和有效原权限的账本、特征、折、供窗表、配置文件组合。各类均留未核，没有可发项，未发 BYTE27，未为补基准读取任何实物。既有停点原样保留 [C1][C3][C9][C12][C13][C60][C66][C69]。

## 5　验收计划、前提与命令扫描

- 首跑前固定的七项计划见 C64，每行列本目录脚本、摘要、预期来源和正反例。未模拟。C65 先核票、来源和软件，做 shell 语法、调用及路径静核，输出 C66。原站点命令由 one_slot.ps1:26 调用原包装器，实参详 C72，标准输入见 C41，原日志副本 C73。C77 对该笔存档做一次核收，输出 C78 和 C80 [C15][C41][C64][C65][C66][C70][C72][C73][C77][C78][C80]。
- 前提表 C81 按本岗命令扫描展开，逐项标前提、背景或工具及陈述号。C79 是首次路径和软件索引，旧件不据此重开。应有未见项为第二条设备行，并无据此判缺的指定文件。未列远端目录。补记本岗会话 13856 行交还消息，摘录于 C82 [C6][C69][C75][C79][C81][C82]。
- 本岗 Codex 会话命令输入扫描 C67，首批 13252 至 13824 行共 77 次，收尾至 13906 行共 88 次。原样见 C68、C69。大于号命中来自源码箭头等，删除与终止词来自扫描表达式和包装器过滤规则，未执行破坏性操作。扫描不展开 JS 变量和脚本内部调用，人工补核会话 13837 行写本机发令脚本，13844 行执行该脚本，13849 行保存外层原回传，13866 行核本机存档。其余网络字样为路径、检索或规则文本。扫描后补取本岗两条记录、整理索引、文证及摘要，无新增站点动作 [C6][C15][C41][C67][C68][C69][C70][C72][C80][C81][C82]。
- 本文使用本机文证工具第 6 版，文证通过只说明文字所引的文件已绑定。原验收结果仍为 HOLD [C44][C45][C46][C78][C80]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_CARDS_AND_NONLABEL_ID_20261227.md | 7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt | c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22
C3 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_cards_bytes27.json | cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\roles_cards_bytes27.json | e3964813a481df24701e8ca3f45484fc7c8cbdf6fadb11514821d1bac56f0f55
C5 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C6 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C9 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FIRST_ID_241_20261227.md | b4344e450048d7c8b57ed836ce0a34e6b49f3d53d32abcd71d7380703b752b9d
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WOMD_FIRST_ID_241_20261227.txt | e58dce4f8d49ae319df0169972d3ada822c34bd7c8165582992b8a211e64bcac
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WOMD_FIRST_ID_241_20261227.md | 5f89a5f95d0a5304cae96f124276395fe112c1d48351a2dd5df8747a2c6a53ac
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_identity_241_1227\REVIEW_W4ID241_1227_01_PC_r2.md | 973555a268514b5956122dc8ab6dfa3c60c887343c57553c47e358e06fd5434d
C14 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.md | a6d50594ede8e7d8341a821b55bf0420d3d4dd116ff2ffa73db2af07d1195bed
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C16 | sha | T5\cl1328_wf_origin\grant28.py | 78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb
C20 | sha | T5\cl1328_wf_origin\after_supplement\prepare.py | 920564cd7846bc7fe70f1b00a78075bc209b160b19030ecbb00f800670c8576b
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\make_p7g_release.py | bd671a830b8a0c3ebff3dd61477b0579d4b5a8619879a8f860ee6c7b43072217
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_later_release.py | 0c81a4133bc560e6925c3df2d79e24f3af521b66ebc55422f0419c4895ff8cb2
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_later_release.py | ae5bf8bb7f59dc3d9dbeecee3ccb17f606af4dee99ad9a3ce8c371ab5ab19a4a
C27 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SITE_S08.json | fb6bbbff58930c2e0fda2523cdf16f49122e9b9390c17fd988191393c2b6290f
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_r30.py | 08412f04673b09c5d2592f1dd0cbe5f3b1137a9cfe9c705ca3e0508ae7c6b520
C31 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C32 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_artifacts.py | c73aaa4f75ba9afbee505a574c73f73cf2da162a734e8d1dfddf7e3719f9000e
C33 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C34 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_frozen.py | 8c117da7112aa53bcbf3a0bd423e0b6940f74932e6b4d70f0a6a90d5ac5d27ca
C35 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C36 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C37 | sha | T5\cl1328_keyan10\wf\cpu28\wf24\WF21.json | 1dfd48f660043d1cb5282581df3054f836c4e4704557e1c7980eb44e6e128fe1
C38 | sha | T5\cl1313_keyan10\wf\readers39\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C39 | sha | T5\cl1313_keyan10\wf\readers39\features.py | 3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a
C41 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\card27_241_r2.sh | 189f162e1462cb187d67bd4e15552c9daf4b4a8a03b7f002d2916654a181f4f5
C42 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C43 | sha | T5\cl1315_wf_cursor_r2\origin.py | 690bc4b6fcf1d5e73652ac11e5045a00238fe92dc353b69c698bce49e7f8df0e
C44 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C45 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C46 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C60 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_241_WF_20261227.md | a0a062d8adad7598552691bd569a17871ecf9a1fe95525f6032ad13d0cc00da3
C61 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_241_WF_20261227.txt | 6d515c24b2b54657043df9499e10e2b6fed4a8138ae693063c6eca137d64d6ec
C62 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\wf241_history27.json | 18741b2cc968cfe47ff09f933d9dd304a878b0d493969aa4e58366f9ec8a06f7
C63 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_card241_pre_27.txt | add0ff4d0d6aefec198292eb601f175180c9c169af96c27b94d0aefdacfb1fe6
C64 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\acceptance.tsv | 69380384ba8542a3ab7e2be8e32d93389d7cc30d7cefeebf0162d8c638c5b1ac
C65 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\verify_live_pc.py | b79646d8b533e603912eec247a1f5e8bf44e268498268d1a57506c255912192a
C66 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\precheck.txt | 542a05b9d7e3cb26222c9ad46aed5a3b65a8df408b53e257db3144e6e65f1174
C67 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\scan_card27.py | cfa4fda45754eb20d1388ab5ec76433f0a2d4966d7c65dc8e48b27e05a2d3128
C68 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\commands_before.tsv | 1f8e7563323b7953867678d88e2b1b57c924745381646da8c40eb29320a4d08b
C69 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\commands_after.tsv | fccc28db8852b64067d55e07dac7a9fe3eb73f34cb59daf026370d92a4837cd3
C70 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\one_slot.ps1 | 48bec200fbcd2d9ca592c6ee8e9de23c6fa6795352e9f7773e67351091b51b84
C71 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\slot.txt | 588fb02b515ac8bf48011ccd75294d7615193b40bf7e2f8151c9a9f1de7edd45
C72 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\outer.json | e6dd371ab1e5cdb08ac7a006a90c6716ca16612b4003bc6e5f1c0a8e017aa4b3
C73 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12751_10.4.42.241\request.txt | ec3ca679d502d424b0ee4c8abbb1689927d681809bfded0e1b07f7cb7440fb83
C74 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12751_10.4.42.241\meta.json | 0f445b37703c3b7bb00f1eddc18588206d9d5012154c13e294e843f82618c14f
C75 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12751_10.4.42.241\stdout.txt | edb312b79c5a672a93d54f183d8fc876ad4926d5ccd5b17219fa5d731cd075e7
C76 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12751_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C77 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\receipt_check.py | 61e16159c1f5bd285dab17d2d8b6350afa95822cbea6a54fa840e9054f419b27
C78 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\receipt_check.txt | 8c3d15465a97d7c903d9aec7e1e1ce63a6370ea77a307ae75ca9dbd863c3c7a8
C79 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\inputs.tsv | a98d149526944052d35337099c1820bdaecf1f150c202719eb991fe674858dfa
C80 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\receipt_tool.json | 9e0b8f93bdd16627ec10e2576fd3bf91360632e8ac59297adf214ebaeee834ae
C81 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\premises.tsv | 42e93f31388697084c41de3757e0a5eb6cea98b41610b6a54799b2b9d1582683
C82 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\card27_pc_20261227\records\returned.json | 12b0d29238d7fe2386bec0c398729e14e644a6bed260f421cf09db63edca42c1
```
