# 科研（11）接收与产品行政绑定　首次合成前计划 [C3100]

Tier 1 - 只检验新增接口能否把同一身份传给消费者并拒绝错配，不能补造历史签收 [C3100][C2824]。
Action: none

## 第 0 步 [C3121]

已核唯一派发旁证存在、原字节、末行 RESULT: PASS 及填时摘要，再核原正文。第一节所述起跑和预约不等同签收，关闭不携带产品摘要，旧产品标识也未给出成员编码。在本岗授权内未见与该理由矛盾的凭据。旧停点保持 [C3100][C3101][C2817][C2828][C3029][C3121][C3135][N01]。

## 验收计划 [C3143]

本目录唯一检查脚本 check_links28.py，SHA-256 c10a58310a14149c76aa5ea2c24d578adb84642686b95e17807b6e7000c325cf。待验 link28.py，SHA-256 70b829e3adb3e2cd43f79063810e7dd93027a2c04e30064f2d06a07f05d085ac。只加载这份候选和既有 bind_first.py 的核符源码。输入、预期及各一处改动均在检查脚本中先定。下列各行独立从正例开始，有一项未按指定位置拒绝就停。只在本稿文证通过后首次运行 [C3142][C3143][C507]。

| 新接点及函数 [C3142][C3143] | 应接收的同版例与来源 [C3100] | 每次单处改变，应拒绝 [C3143] |
|---|---|---|
| T1 接收 ndp，内部 _ndp 与 _journal [C2826][C2827][C2828][C14] | 自造三颗按原序，开始后逐颗预约、签收、关闭，再以独立边界跨过两段未读内容，核最终提交及退出。三颗四元组逐项相等，首颗进入原 Origin，键序 r、b、s、a、p，折为 2、3、4、0、1。仅缩小替身的键数和源码清单，正式常量不改 [C507][C3143] | N 字典 20 例。分别改写端、套件成员、读端、配置、会话、首颗签收换颗、删首颗签收、加换行、末颗签收参照、关闭标记类型、末端前驱、删独立跨段证、终件参照、退出字节、原序、键摘要、折源、折值、折对编码、原批准绑定 [C3143] |
| AutoBot 产品 ab，内部 _ab [C3029][C1940][C13152] | 三颗各造含额外成员的完整清单，三目标故意逆序。自造编码只供手例，必须逐颗按原消费者的汇总、臂、窗顺序返回同名摘要对 [C13152][C3143] | B 字典 13 例。分别改写端、入口、环境、颗号、产品、签收、编码版、删解码器、残缺成员表、日序、部署、摘要原字节和上下文颗号 [C3143] |

替身调用内部函数以隔离正式常量和原件。缺接口时只允许指定键缺失，外层收束为固定类别。不会调用旧读件函数、旧测试或实装访问口。此前已有纯行政核对，结果另列。本稿仅管新增接点 [C3142][C3143][N01]。

## 前提文件底单与工具 [C1800]

- 第零步前提为 [C3100][C3101]。分工与排期背景 [C13][C27][C1800][C2591][C2592][C3000][C2785]，上轮核收与边界 [C2824][C2825][C1816][C1817]。沿用本会话已读研究与分析工作说明和环境说明 [N01]。
- 接收前提为 [C2817][C2819][C08][C2826][C2827][C2828][C2829][C11][C14][C3110][C3111][C13098]，首颗接口为 [C1814][C507][C509]。两个原号仅按 241 的 #11469 和 #11473 本机 meta.json 核行政身份，定位与实际比对见 [C3129][C3135]，未开请求及双流。未从本次查列推断正式安装或签收 [C2824][N01]。
- 产品前提为 [C3026][C3029][C1940][C1996][C2097][C2310]，原用途与消费者 [C1808][C1810][C1812][C1855][C1922][C1960][C2707][C2717][C01][C2856][C13004][C13044][C13152][C216]。只用已指明的本机行政索引和源文件。未追混存或他岗指针，未查缺列目录，无本轮站端读数 [C3100][N01]。
- 工具和各自原样输出按对列示。第零步 [C3120][C3121] 在读明指定目录前保存在同岗 pc_evidence_links_1228，其后均在 evidence_link_pc_1228。原文索引 [C3122][C3123]，接收与入口定位 [C3124][C3125]，编码与出口 [C3126][C3127]，行政对照 [C3128][C3129]，版本与列 [C3136][C3137]，本会话扫描 [C3138][C3139]。命令为 python -IB -X utf8 加对应脚本。按绑定设计读取的文证工具及规则为 [C3144][C1944][C1945][C1946]，另传正文名与核前摘要。新接点与唯一手例检查见 [C3142][C3143]。
- 纪律 E 自用索引故障。首版与原始输出 [C3130][C3131]，仅打印原值的诊断 [C3132][C3133]。原 L54 的行表名在 L81 被循环下标占用，L88 迭代整数出错，未出现原证失配。先存原因与差异 [C3140][C3141]，只改循环下标名，原输入、范围和预期不变，另版仅再核一次，退出 0 [C3134][C3135]。

扫描快照为本会话 L102097–102461 共 50 次调用。L102259 两次命中为筛词和说明，L102443 三次命中为手例中移去内存字典键，均无站端或文件删除动作。间接读取按上列补记。快照后仅复阅既有缓存、整理本稿和文证，后续另附快照 [C3139][C3130][C3143][N01]。

```claims
C11 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | c96bcfd6f0475c7cdc9a0cd0db8c1addd3d49eb55955de2ee3166659150ce01a
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C14 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C507 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\bind_first.py | a4b21e4be3baf5da7cf6de9cc6f429d89649d498b08190eccd8005db58c4627a
C509 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\records\entry_delta01.diff | 7d8f7932167de189f14af94861166c53d9bf6afcc8c8269b22f303b3817a03c4
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1808 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C1810 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\FALLBACK_COLUMNS_HANDOFF_20261226.md | 7bf6445eae0e9946925370f1f0950eca45cb212d729bfe9849a7dd870025dd22
C1812 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\HANDOFF_CUSTODY_PC_20261227.md | c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769
C1814 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\HANDOFF_NDP_FIRST_BINDING_PC_20261227.md | a3edc87c3987c263240ef1a98ee72253184fdb6ea88b756ebf00d1d543be3d5a
C1816 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLOSE_CUSTODY_PC_20261227.md | b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc
C1817 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CLOSE_CUSTODY_PC_20261227.txt | 2ad1e58f082c64b67cfc8de11421c87ae810a62750830d95941b4015104603a5
C1855 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358
C1922 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md | 7cafeb8f3f482e7512023d9fbb2fd59216c3f5cbf84438187e42350af17cadce
C1940 | sha | T5\cl1329_keyan11\b2_1226\pc_identity_241_1227\request_w4id01.sh | 23bd27d3c2e0020f1d3aea6e822c2b60ebc4b26c858ed7a2e59fed258b47d39e
C1944 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C1945 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C1946 | sha | T5\cl958_reviewer_tools_v6\r3\README_v6.md | 71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9
C1960 | sha | T5\cl1329_keyan11\b2_1226\pc_identity_241_1227\REVIEW_W4ID241_1227_01_PC_r2.md | 973555a268514b5956122dc8ab6dfa3c60c887343c57553c47e358e06fd5434d
C1996 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FIRST_ID_241_20261227.md | b4344e450048d7c8b57ed836ce0a34e6b49f3d53d32abcd71d7380703b752b9d
C2097 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\HANDOFF_BYTE27_CARD243_PC_20261227.md | 3cc3373972aa4c0aa4cf89003dbb8cb9c13baa0390f6399e202ac912bc13def3
C2310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_CARD27_BYTE27_20261227.md | aaa531f2e4174e28fa8ca34839b57fc44141f12959be55ec71c5b3c3b223207b
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2707 | sha | T5\cl_mainline_coord_resume_20261226\takeover\QUEUE_FALLBACK_SUPP02_20261226.md | 97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72
C2717 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_B3_SPEED_SYNTH_20261226.md | 38c833e980213ece4a8ef783e06728029cef102e0da01f1c1d8d736374aec03d
C2785 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.md | 5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde
C2817 | sha | T5\cl1329_keyan11\REPORT_T1_START_20261224.md | 0ee000518075ba4186baa5ff3424458a56fd3753eaee41fface6b5cfb3f0c5d9
C2819 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL03_20261224.md | 2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0
C2824 | sha | T5\cl1329_keyan11\b2_1226\pc_receipt_trace_1228\TRACE_AB_NDP_PC_20261228_r2.md | ec9e2fde07443b2be38908622d83e579b766c04a852ea18117ec399c92a00900
C2825 | sha | T5\cl1329_keyan11\b2_1226\pc_receipt_trace_1228\CLAIMS_TRACE_AB_NDP_PC_20261228_r2.txt | 20cfa8e4ba6f45bfc2338a998d2ffdfbc84ca1900cac8cbef39bd55934daf2a8
C2826 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 280a2ccec76f71aad25d3ca86fccba68759261c29819193a5221246d283f3ce1
C2827 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806
C2828 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b
C2829 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d
C2856 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\CHECKLIST_FOLD_TOTALS_PC_20261226.md | 69d6919d02eae9a3e71691c13e056e535c6c1c0ae39f9c70ed34d911f4de753e
C3000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\authorize_evidence_28.json | 4fd158c7c6be032810b2cc9f4ce79ba95c10dd793ec14845d76a2bdc661a0fa4
C3026 | sha | T5\cl1329_keyan11\b2_1226\pc_receipt_trace_1228\records\roles_trace03.txt | 7d7f5cafb8a5274859835ce928180bbd53ad7cfd6689157f1b26f0526ec8a6a5
C3029 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\records\assembly_and_admin01.json | 1ded0fdfb46d7a97b904448859d48045d5f26a5fd2d59e2f5e963d28ce2fcfc1
C3100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md | 71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4
C3101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.txt | 786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032
C3110 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834
C3111 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\env_link_pc.py | e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04
C3120 | sha | T5\cl1329_keyan11\b2_1226\pc_evidence_links_1228\zero_links28.py | 378ef7802a846845f16b7e5cdadf894dde9829b909d6516acd0fe1fbf8c7475c
C3121 | sha | T5\cl1329_keyan11\b2_1226\pc_evidence_links_1228\records\zero_links28.txt | a2e5e4d5a98953bd0514939042057a48c8e856832026d608d10846829a47c400
C3122 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\sources28.py | 1a016353735e44e288d5310a5bcc29df569a7b2504bcf6c3182c837e562421b8
C3123 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\sources28.txt | 64b55d62f04c4243c5313bea9937938fd7c0f64f94594398b873a97acf6c62ec
C3124 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\map_sources28.py | 23c67e5255b3f49f22c448b523458ae4883b816d74ca53f1d8102da9d631f4d2
C3125 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\map_sources28.txt | 2b2a0c21227ac675481d6662c5c5e42bb28b241c276e62656e61fac6ce9dd6fe
C3126 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\codecs28.py | a49fbd1fdec33f36176827fa1d09764cdea369f905264f6d848277df2e3bfc33
C3127 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\codecs28.txt | f0c826a73c478cc81edbb8f5f31317e26d5ce630c5a850e8f6c8358487abaf91
C3128 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\admin_links28.py | 545d8b2762219ebdb215019538d6f5638c9713b65a7976ae92fe339139c2d758
C3129 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\admin_links28.txt | e4c93dc4a8fdce1ce7bb1a16e7ad706f1090b341cf15a3c775a0ddab0393dae5
C3130 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\cross_admin28.py | 4cafd7b41c461e9f164b7d86679d2d6e900a2e5f00ccab6249587b4a397f4a65
C3131 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\cross_admin28.txt | 1d02261009bd603b934f2817bbff8e43625a3a7502ae219f513c2d86a252235c
C3132 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\raw_cross28.py | b846419df3efe8f7bd7c46f58ce92b61e566b012cbd51a9baa357dde4a9937f9
C3133 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\raw_cross28.txt | bba3a5eb354699dde9872e03c5d874df45a13889ce21dadc951f84dfe02129ea
C3134 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\cross_admin28_r2.py | 0800d5766ba6c04dfcec05396ca5448acb3f8f1dad8be66f3dfb62c0886772bb
C3135 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\cross_admin28_r2.txt | 2338ab279ccc1bb6d5520dc580ce87ede218eabf75189f5b2eff851a81620e92
C3136 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\software28.py | 3bf922e87509484780d7395fbdd6c35bc71282f34d6d5775782b4ce744c67311
C3137 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\software28.txt | d2df616dc2c711d9f7e3c7ea28644ac1a577eab15f84eda62b742c821f60f990
C3138 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\scan_links28.py | 3eb1b3475b51c29a2f98d3b5bdd0429a5aecc82aa6ebe88495a286948729b914
C3139 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\scan_links28.txt | 59e7bac698d44182bbf4033082e57fb52a095ea24ab466dc404168664ce1e454
C3140 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\reason_cross28.txt | f74b1bbc6b8380799f4dbcc18695301d574f9985f62255a077fea0dfbd7aff35
C3141 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\cross_admin28.diff | 670e354f743ffd1d2027979343491fd39044a85a60bf22f664790a2e2094f0fd
C3142 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\link28.py | 70b829e3adb3e2cd43f79063810e7dd93027a2c04e30064f2d06a07f05d085ac
C3143 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\check_links28.py | c10a58310a14149c76aa5ea2c24d578adb84642686b95e17807b6e7000c325cf
C3144 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\gate_links28.py | 8c13955463b14040c06239823f84c2dbfbed3c1a97a3d83eff93f7c35debe604
C13004 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C13044 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\run_fb.py | e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579
C13098 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C13152 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\columns.py | c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976
C08 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\FILES.json | ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
C01 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\B3_SPEED_SYNTH_20261226.md | eea60336b12cf83298b68b45cbbfd5301a5810e0425685f84f7f1667842c363e
N01 | nocode | 本岗操作说明、核对范围、未见反证或未核边界与快照后手工补记，限本次本机任务，不推断站点和其他岗位状态。
```
