# WOMD 修正在先、换对象补位表的本机验收与实算顺序 [C01][C07]

Tier 2 - 把选参计数当评估计数，或者按零增量漏掉实际出手，会把本应留给 CG 的窗错交给补位臂。已存记录可核，未确认前不出科学数 [C01][C87][C119][N01]。
Action: none
台北 2026-12-26 23:07。按研究规范第 07 版和负责人转发原文，已同意算表。四格的候选程序、合成和接入清单已核收，实际补位表未生成。正式结果仍按原排期，由原保管岗在原域完成。此件无接站、读标签、封存、跨域给数或启动权限 [C01][C02][C07][C11][C12][C13][C23][C24][C27][C28][C29][C82][C83][C87][C88][C119][C120][N01]。

## 版本关系 [C01][C130][C131]

首稿核收时，版本检查指出同名补页 01。补页第 5 行和第 33 行明确原便条仍有效，已交的第二阶段不返工。核对其正文和回执，另存此版补记关系，保留首稿及初次拒因。原四个差和验收判据不变。补页要求本人另行转发，此件只收原四差，不包含新增的同窗比较，不凭文件存在推定授权 [C01][C07][C119][C130][C131][C132][C133][N01]。

SUPERSEDED-OK NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md 补页 01 仍保留原便条，此处核收已交的原四个差 [C01][C130]。
SUPERSEDED-OK RECEIPT_FALLBACK_COLUMNS_AND_QUEUE_20261226.md 仅用首稿追溯第一次版本拒收，现用本版 [C132][C133]。

## 核收范围 [C87][C119]

- 核过原计划、回执、实际变更、首跑和交接。计划四十个文件绑定全部进入交接的四十八个文件绑定，另各有一项说明。统筹逐件核回摘要、脚本前后关系、原回执和生成清单。只复核新增处，前单已过的手例、三条普通对照底值及原始显示照旧 [C06][C08][C41][C42][C58][C78][C79][C82][C83][C101][C102][C106][C107][C109][C119][C120][C121][C123][C124]。
- 四臂金额和原顺序、真开零和真关、无真位代理的零位冲突均收。新增合成二十七项观察含十七个拒例，三个可能使用代理的臂各两向冲突全部拦住。独立按手例从组合金额核回四差、原 N6 对照及两种金额各自的用途。没有发现真实记录冲突的实证。金额复核的容差不能用来决定是否出手，也不能代替旧表原精度核对 [C01][C08][C41][C84][C85][C101][C103][C104][C105][C119][C123][C124]。
- 接入必须让新包内 columns.py 取新列模块原字节，保留旧核与入口。旧路径下的入口会加载旧模块。逐颗清单按十二组对二十四个输入名，只核拼写和角色，四项历史摘要线索仅供寻原凭据。清单不得当成批准文件或现场身份。未读研究载荷或实际出手位，未核原域实余 [C41][C42][C44][C53][C103][C116][C117][C118][C119][C124]。
- 第零步两件最初新增在前一目录，原岗核出本轮目录后按原字节另存，保留两边，未改前一交付。两次命令扫描、动态路径和内存字典操作见原交接第四节。统筹首次查清单遗漏 records 层，取摘要报文件未找到，保留原输出。按生成脚本与交接末件定位原路径后核回全摘要，不重跑生成程序 [C108][C110][C111][C112][C113][C114][C115][C116][C117][C119][C122][C123][C124][C125]。

## 实算接点 [C01][C11][C28]

1. 原 241 岗按原续单先完成三颗和合并、回传原行政件。第 12725 号见 07 的 F，第 12726 号已见 07 的 F_product、F_statistics、F_acted 和 F_decision，重读为零。该帧尚无 07 退出。不能据此宣布三颗可用或合并成功。此表不进正在运行的首读 [C11][C12][C28][C89][C91][C92][C93][C94]。
2. 合并交班后，MTR 仍随低速两补页同批交原岗，按原续记只用已存 F 统计与原位。原四格由科研（11）顺接空闲时段，沿旧甲乙部、首读及核收位置先用原凭据确定每颗最终写出版本、门源、计数范围、名单与顺序，再在同次获准的原缓冲核对取数。不要另开整表排查。若材料只够证明部分项目，只交缺项类别和原域可补证的位置，不能用“未知”代替“确无” [C01][C04][C08][C11][C28][C41][C44][C48][C49][C82][C87][C117][C119][N01]。
3. 对 T1，候选写端先落 S 两键再交策略处理。逐颗核实际写出版本。原种子签收能验证时可用内含 rows 绑定同一行缓冲，无须通过会多开另一文件的旧收件函数。该候选的 fold_sha 采用原编码，当前入口的 order_folds_sha 采用紧凑编码并加换行。独立小例证明两份内容相同也不能直接挪用摘要。沿原折函数逐个核键，再按各自编码对证。此判断限定于所核版本 [C04][C44][C96][C98][C107][C117][C119][C123][C124]。
4. 每一格每一颗以真位为先。逐窗确未存才明示增量非零代理，负的非零也算出手。原计数属于评估折才和该折核对，只有总数只核总数。所核选择算法用外折以外的候选选参，另向外折赋值，不能将训练侧 chosen.acted 移作评估折出手数，不能据这套候选推定每次实装。DenseTNT 含计数和异常细节均只留受限端 [C01][C04][C41][C44][C97][C99][C103][C107][C108][C119]。
5. 先逐颗核门与四个配对恒等式，再同窗平均和原表重抽。全窗、本格可换窗均报四差及带，另列逐颗关门数和其中 S 出手数。必须从原记录同抽复现原三处 N6 对照，不合即停。仅用每格全窗结果判断。相对单用、借来补位和修正补位三条带均在零以上才支持本窗替换另有贡献，不能将区间含零解释成等效。旧四格属事后分析，MTR 的写定时序按原续记 [C01][C06][C08][C28][C41][C58][C82][C119][N01]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md | 7891d3aec209916b00def29e4a2e852c43d615f6414afe2980601d755ddb6e1a
C02 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_2.txt | 28089ff3b7e987a6b27d1f597a420015b5331d6d3b55b67eec0083e8f55c48fe
C04 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C06 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_FALLBACK_TRANSFERRAL_20261226.txt | 9019e95e139e179ab586108609df829de18a584875ee5870ee4578ed842532e4
C08 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C101 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\PLAN_AB_COLUMNS_PC_20261226.md | e62ffdb2002da70383c04f7ca35cd09277b0bc8f8684c13367e99b3dc4d62205
C102 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\CLAIMS_PLAN_AB_COLUMNS_PC_20261226.txt | 80977dc476f9d4aef31c191457d8f81c5ae6bae8f62be406e610905a3f9b2d7a
C103 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\columns_ab02.py | 6d1ceb3b3ab30935e92594b775bef46d0211b6fd0534df67c5eb702affc04066
C104 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\synthetic_columns.py | 60ff3f790503f30f995ccdfabd05319016e880cc8c0b3f60d8d55a9a18847648
C105 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\synthetic_columns.txt | 6fbeba29ad71266ff04a6e223d4dfb17bfac9b2cc5550e7d20962815051fc1be
C106 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\source_columns.py | 519c147fa3a52ce0bbfe620d1d09ec93441aed1449e349869e151862c1eeed63
C107 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\source_columns.txt | 3e7eb4227ff6a17973477a8f65ae47449eba394569a352c008170b1e42d0eba7
C108 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\scope02.txt | 0ebe8417c89ab59fb7179aed783fb046ea4e397a41b8cb3b59b14275c8c80c0d
C109 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\plan_gate.txt | 8e8a532657869eaee8dd9f091137934491cfc99dcfe37aaa2310255b221ad6d5
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_AFTER06_20261226.md | 106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff
C110 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\zero_columns01.txt | 4ff85fff3faaca545a5c157e8bc7f7f7095ddf177170e910ec312fe09a0e63c1
C111 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\scope02.py | a41f01050a4990116e01847c8fcdefa933d6f76a6c5b788d52c30666c5c226df
C112 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\zero_columns01.py | 7ab113397cfd242f9d627353963316a21aaa447c4d28b9eb7f62a849b3df2f08
C113 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\v6_columns.py | 6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c
C114 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\scan_columns.py | 7002679500fec7bfb2a4a7dd9a93c9ffeff9a7e4a98f64dd92ed73ec5946fa0d
C115 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\pre_scan.txt | c892a70aef61272472794fe0593b153292e5c11d9e1a77171fa36a3b92fc92c7
C116 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\inventory_columns.py | 2d984cce593921ad865ec169408b14e3026c2c64ee8cd9be81402d12e5ac9b62
C117 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\column_checklist.json | 9a59a6feb219bcf356579d63623835027cc3343d214f37d75a72df52c8a8b160
C118 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\inventory_columns.txt | e828996d8e87fddbee500b13a8494d3239d0517d9298a9d0a48373c170a4cd64
C119 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\FALLBACK_COLUMNS_HANDOFF_20261226.md | 7bf6445eae0e9946925370f1f0950eca45cb212d729bfe9849a7dd870025dd22
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_WOMD_AFTER06_20261226.txt | 687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9
C120 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\CLAIMS_FALLBACK_COLUMNS_HANDOFF_20261226.txt | b6b4ab10bfe2c4a1fb35a5757be04e6208ae675406c908f0a1100885a76c2574
C121 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\handoff_gate.txt | 552aa294c71ed01f3024472bf50adb4f858ca9703cad85f46e3dbd523a6d95ff
C122 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\reviewer_checklist_first26.json | 5b9c60c7f032ea9db62337104ec4d57e8cbf1b429ddebc0cca7254aaa1cc6542
C123 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_fallback_columns26.py | 768ac7c908725856ebbd869aee6755b91bd595be24c9cdf9aa62dc3bfe2ea0bb
C124 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_fallback_columns26.txt | 56df7af4093327005a4e3928e4a5f91128909a77226e75fae32b3cc46c98a2c4
C125 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\delivery_scan.txt | f93b6576a62748172f6bc89dfe653bafdeb0982a7a5d128d26e9d3c45a7cc1dc
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C130 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md | e0565715d8ac5b6b234dfd9d92b73f0adccf5cfee2524b5f8ced3486ce1ef073
C131 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.txt | be8925fb39440eba1dda206febc35ca532efc42a533e8d4c52578faef9c6098e
C132 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_FALLBACK_COLUMNS_AND_QUEUE_20261226.md | 8ab5798c09e81dfebdb2159bdf04f40c1046fb3e206b0b78de47c964c7ec605d
C133 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\reviewer_first_queue26.txt | a59559bab1df4a3b28306d6ba7351064050b9a35dde0c59d9efd98dd4466671c
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_FALLBACK_PC_20261226.md | c966943896b750615e8b8059c5c37929423dc4eb2dae75a0723bb0e14577f4c1
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_FALLBACK_PC_20261226.txt | 0b97ea805fa913f71eb583ce70373476a666d27f9f37401ae7de9fba8a320e07
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.md | afb6f0f802b2535aaad7eee2654c17f424d8e5b0c759f48ca7c4426d015e535c
C29 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.txt | 73577d03dd093ff70763f67270eaf3439dc8da530edc76472cb9feac3cfa75b6
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\fallback.py | f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\columns.py | 044f6e2c8e8cc1d7e6107e4b8fc545f11ac63c8f970072b57fa84ca537f3659c
C43 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C44 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\run_fb.py | e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579
C48 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C49 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C53 | sha | T5\cl1329_keyan11\b2_1226\fstat_keys_01.py | 0b7cb6d329ac832010af4f6abd1f1f63e74f53d0f564ad58db48993c80888ce2
C58 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\g_ref.json | 7c288695f5693850bf53eb707a2e4f9e517fcdf82b9984f679d5125013f2c8a2
C78 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_fallback_ref26.py | 7067c985a18e9c007c9f265d7e18699a2ba672b95a17cb42c7e576b81298d843
C79 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_fallback_ref26.txt | 73c7da5fefb46332f8ea100469ef678131071769ac21e066a75fbffe8b85d3f3
C82 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\FALLBACK_PC_HANDOFF_20261226.md | aed6ed6cae5601e84ee7808784127aed5d49aab6ee267263224b335783ce835f
C83 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\CLAIMS_FALLBACK_PC_HANDOFF_20261226.txt | d22ee9d949f5555f3072f07b3587e8d490b7c943b2508aefe1f929a4df74e219
C84 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_fallback_handoff26.py | a8af2d59dbe45fc8e863f6f3e2d2520475effe2a4f25225cbc8fdcbf3c5be796
C85 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_fallback_handoff26.txt | d66b4a82a40d4d2668fdca25a9cfa1e81c3e167ecf7f38bee5bb8bcc734b30e8
C87 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.md | c95318e24ace7d6f66d39abbd3c8c3a1443919ac5ab6b089a7ae5b9edb0e0db7
C88 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.txt | 592b6932cec6fc8113efd79a2eb5fa06a09937283ea21c75b130da377b4c78bc
C89 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look_all540.sh | 5abd4fbeabe68a3e02abdd0f4f2ebd5725af7bf62b1bf32e9a4f1da544ff948c
C91 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12725_10.4.42.241\stdout.txt | a2cef08ca734473c8c647fbb1d1ca88ae2a504d3ac260e4fb4f88b30ffcc481e
C92 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12725_10.4.42.241\meta.json | 67c8c4043e0f8a8a62631d1a4dfbeef776441f5edc22f4d0fdaa07207dbddf5a
C93 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12726_10.4.42.241\stdout.txt | b569bf19192c69fdf589b42c8dd10545fb73203569a5d0f6af35d14ac07dafb5
C94 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12726_10.4.42.241\meta.json | 37d6e3005fe2097e6622a7c7bc7384ec93f05af00bd93afa03784969d74cf04b
C96 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C97 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C98 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C99 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
N01 | nocode | 统筹的核收层次、先后次序、证据解释及尚待原岗完成的步骤。
```
