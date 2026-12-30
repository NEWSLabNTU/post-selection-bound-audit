# 科研（11）　BYTE27 两格身份依据、Wayformer 线索和 CARD27 原路 [C2100][C2002]

Tier 1 - 把另一份账本的摘要用于首读，或将有限读列当作整件无标签证明，都会误报可核范围。按来源区分，证据止处留未核 [C2100][C1920]。
Action: none

**交统筹。** 本岗两格暂没有同时满足原清单点名、历史全摘要、整件无标签、原岗原域和无停点的对象。新增可用凭据为 NDPNet 各颗原库及派生流分列的历史摘要、两格速度输入的文件基准。原 SQLite 位于 243，241 的导出流另有身份。两格都没有现核读数。243 仅证原包装器接受该地址，未证本岗仍有权办理设备清点。两单均未制现场请求，没有请求路径、摘要、回传或排期 [C2100] L9、16–24 [C2107][C2137][C2145][C2147][C2129][N01]。

## 第 0 步 [C2100][C2101][C2121][C2125]

已先核派发和回执两件全摘要、填时后正文绑定及末行 PASS。原单共 19 件绑定，按原件逐一相符，三对所附回执正文绑定与末行均符。本人原答在 [C2002] L4–5，第一问只许原岗做设备、指定存在性和既有回执清点，第二问只许原域、列明、非标签对象的顺序字节摘要、大小和修改时间。无原摘要不得补读。未见派发理由同原证矛盾 [C13][C1800][C27][C2008][C2010][C2125]。

本岗按第 1 行当班。原口为 [C1925] L9、45 的 thsxw。上笔 #12750 九件程序按原收件复用，不重查。本轮无重复、在途、时段预占或收到的撤回通知，未核他岗动态。原 A6、A7 停项及其他原停点先排除，未追开旧错调目标。新证据补充的是历史行政定位，未改原收件对当时现核范围的判断 [C2100][C2003][C2004][C1816][C1930][C1996][C1997][C2102][C2103][C2149][N01]。

## 一　NDPNet 逐颗核对 [C2107][C2145]

下表所有行号指文末对应编号的原件。完整摘要由该件指定字段给出。旧行政索引按颗重排。原库列是原库文件，派生列是导出流，清单摘要也另存。各列不能互换 [C07][C09][C1808] L24、28、33–37 [C2107] L2–4、57–89 [C2113] L139–159 [C13098] L112–123 [C2145]。

| 颗 | 原库完整路径与原始文件摘要 original_sha256 | 241 派生名、payload 及 manifest_sha | 当前判断 [C2145][C2147] |
|---|---|---|---|
| 06 | [C09] L83 与 [C2107] L60 相同，摘要 L61，旧收件索引 L62–66 | [C2107] L59、13、12 | 两种文件均未核 [C1996] L24 |
| 07 | [C09] L82 与 [C2107] L70 相同，摘要 L71，旧收件索引 L72–76 | [C2107] L69、22、21 | 两种文件均未核 [C1996] L25 |
| 08 | [C09] L84 与 [C2107] L80 相同，摘要 L81，旧收件索引 L82–86 | [C2107] L79、31、30 | 两种文件均未核 [C1996] L26 |

**原库。** 各颗 predictions.sqlite 的路径均同旧清单，三项原摘要字段均为完整形式，各与本颗 payload 不同。首报只据上次表所见的路径，现补上述独立本机凭据。243 整库所有表及附带内容无标签的写出证明和本站原岗权限未证。只据清单列收件索引，未回开历史站点流 [C1808][C2107][C2145][C2129]。

**派生件。** 本机清单 L2 给出 241 的派生根，逐颗记文件名及摘要。候选读端把原库回读摘要、导出文件摘要、逐窗流摘要和清单分开。这里只按原索引核准，所列旧清单及获准历史段没有逐件列出这三个派生名，不能把同颗原库的许可移给派生流。亦不把导出清单作为额外目标。若以后明确这些派生名属于可核原件，应先对回实际首读和整件无标签证明 [C2107][C2108] L58–65 [C2113] L139–159 [C13098] L112–123 [C2147][C2100]。

**配置。** [C07] L2–3 的 code/s5_source_pins.json 与 launch/session.json 各为 16 位前缀。本机代码包内同名清单的完整摘要见 [C2107] 与 [C2106] L30，和代码中固定的 SOURCE 相同。旧站端索引的长度和摘要前缀与本机件相合。[C2106] L31 另引全摘要，所引可见字段未同时标明站端路径。本机件明载 PC 行政用途及 E9，不能据前缀将该件认成站端三颗首读配置。会话件仍缺全摘要。未以此申请核同名配置 [C2107] L4、89 [C2108] L6、43 [C2109] L39、52–62 [C2110] L120–123 [C1812] L16 [C2139][C2143][C2147]。

**三颗共用线索。** k31_a.jsonl 的原路径与完整基准为 [C19] L110–111、[C2107] L93–94、[C2106] L28–29。已有程序使用键、速度、折和历史等字段，未以封闭字段集证明整件都无标签。折与窗序在原代码中对内存序列求身份，L95、97 不能作单独折文件的字节基准。没有独立供窗表的逐颗文件绑定。两项速度算法与供窗源码的在场记录不能补这些缺项 [C19] L584–600、1052–1056 [C13098] L55–83、218–222、242 [C2113] L18–42 [C2107][C1814] L25–26 [C1855] L53、69 [C1996] L35、37 [C2133][C2137][C2139]。

## 二　AutoBot 与 Wayformer 的原线索 [C2127][C2137][C2147]

| 颗 | AutoBot 仅历史路径，见 [C09]，基准根 /mnt/evo/thsxw/womd_eval/formal_v1 | Wayformer 仅历史标识，见 [C09] | 判定 [C1996][C2147] |
|---|---|---|---|
| 06 | L142 phase_b_r3/ledger_20261006，L123 为产品摘要 [C09] | L190–192 启动、计划及提交键，L194–196 行政路径 [C09] | 均未核，见 [C1996] L21、27 |
| 07 | L143 phase_b_r3/ledger_20261007，L128 为产品摘要 [C09] | L197–199 启动、计划及提交键，L201–203 行政路径 [C09] | 均未核，见 [C1996] L22、28 |
| 08 | L144 phase_b_s3/ledger_20261008，L133 为产品摘要 [C09] | L204–206 启动、计划及提交键，L208–210 行政路径 [C09] | 均未核，见 [C1996] L23、29 |

**AutoBot 三颗。** 目录下哪个原文件、这个文件的独立摘要和全件无标签依据待证。bindings/config.json 只有历史路径，不能把 manifest、products_sha256 或 history 的摘要写成配置摘要。原入口和环境源码的逐颗核对仍有效，未延伸到输入 [C09] L112–116、123–144、188 [C1808] L30 [C1812] L14、23 [C1996] L34 [C2127]。

**历史特征。** FEATURES_WOMD_HISTORY.csv 的原路径与完整摘要在 [C19] L112–113。旧文证 L19–25 对回 history 路径、摘要和取列，程序 L603–617 仅要求键与选定列各出现一次，不能据此排除其余列混存。切点与速度层的计算方式不证明有独立原表。各颗折、供窗也没有可比的原文件和历史全摘要。两格特征的最小共同缺口是能对回原摘要的整件字段来源与无标签证明，不能为找证明先开表头 [C2106][C19] L1068–1076、1081–1092 [C2131][C2133][C2135][C2137][C1855] L57、69。

**仅给统筹转接 Wayformer 原岗。** 原主线历史根为 /home/thsxw/WF-MAIN-CL1313-a01，逐颗目录和线索见上表。另有 [C07] L35–38 列出的 20261006.reference.json、20261007.reference.json、20261008.reference.json 名称，L9–10 是另一入口的 F.json、FILES.json 前缀。启动、计划、提交和引用名均不能代替账本、实际配置、特征、折和供窗表的逐文件路径与全摘要。由原岗确认该颗首读与原输入的对应、无标签及权限，本岗没有替办现场或噪声清点 [C09][C1996] L27–29 [C1855] L59 [C2100] L9–10 [C2127]。

## 三　CARD27 和下一节点 [C2100][C2129]

原包装器允许 241 与 243，账户为 thsxw。核过的旧身份单指向 241。本人本次同意由各原岗清点，所核交接、原单、本会话原指令筛查和程序白名单未能证实本岗现仍可以在 243 办设备及工作卷清点。原库曾在该机不代表有当前访问权。未探连，不判断该机离线、空闲或已撤权。待统筹对接具备现行权限的原岗与原工作卷。如可办也须设备清点独立于字节核对。本岗不占号、不占卡、不接站 [C1925] L9、45 [C1930][C2002][C2008][C2125][C2129][C2149][N01]。

**验收范围。** 本轮仅核既有凭据。两格每颗分别辨别原账本与派生件、实际配置、特征输入、折和供窗。按第 17–18 行须同时满足清单、全摘要、纯净、原岗原域和停止边界。逐项实证与缺项见前两节。无正式执行、模拟或验收性质新增。未核不作缺失、错配或原时点未绑定。合格对象、请求字节和时段均未核准前不开现场 [C2100][C1920] L15–23 [C2145][C2147]。

## 四　前提底单和命令扫描 [C1800][C2149]

下列每号单列路径和完整摘要于文末。前提按所支撑的节归类。正文的完整历史摘要指向已核原件中的字段或行，不把历史远端对象充作本机实件 [C2100][C2125]。

- 第零步与边界前提为 [C13][C27][C1800][C1816][C1930][C1996][C1997][C2002][C2003][C2004][C2008][C2010][C2100][C2101][C2102][C2103][C2121][C2125]。其余原单绑定 [C1936][C1937][C2005][C2006][C2007][C2009] 仅作原派发身份背景，未依其另查其他岗。
- 第一、二节前提为原定义与已交定位 [C1920][C1808][C1809][C1812][C1814][C1855][C1856][C07][C09]、原软件与历史文证 [C19][C13098][C2106]、本机行政清单与对应源码 [C2107][C2108][C2109][C2110][C2113]。定位证据 [C2127][C2131][C2133][C2135][C2137][C2139][C2141][C2143][C2145][C2147]。明确未沿引文打开原清单内的数据件、旧站点日志、受限材料或原错调对象。候选软件和说明背景 [C18][C25][C2111][C2112]。
- 第三节原路线索 [C1925][C2129]，第四节命令记录及工程留存 [C2149][C2123][C2151][C2152][C2153][C2133]。工具为本机研究与分析工作说明、原文证 [C1944][C1945][C2150]、逐件核对及扫描 [C2120][C2122][C2124][C2126][C2128][C2130][C2132][C2134][C2136][C2138][C2140][C2142][C2144][C2146][C2148]。各脚本按本目录同名 records 文本收录前后摘要、原输出和退出。文证另存相邻回执和 records/receipt_byte27.txt。仅列本岗源码目录内有关程序名，范围与条件见 [C2134][C2138]。没有据目录空缺断言文件不存在。

**工程更正单列。** 本会话 L100863 的编辑器命令在生成核对稿时被外层字符串里的反引号提前截断。L100865 为首错。该次解析未进入写稿或执行被核脚本。按纪律 E，仅处理编辑器自身语法。只打印原命令和第一次原流的诊断见 [C2122][C2123]。先记原因和范围 [C2151]，保存新旧编辑文本 [C2152][C2153]，逐字差异另见 [C2133] 末段。改为字符编码表达原分隔符，另名生成 [C2124]。核对范围和预期未动，仅执行一次，见 [C2125]。没有重跑原项目或修改任何已交原件 [C1800][C2149]。

**命令扫描原件。** 来源为本会话 Codex 记录，覆盖 L100824–101261 共 52 次工具调用，原样见 [C2149]。无破坏性命令词命中，无站点调用或本轮服务器读数。间接读取按上列补齐。文件词项含引文、软件名与内存标识，不代表访问其目标。前一轮的 src、raw、sha 缓存用于取模板与史料位置。授权历史线索筛查仅在本会话，范围及过滤见 [C2128][C2129]，不能代替现场授权。快照后手补为本稿、摘要、文证和本机回执读回。绑定工具依原设计核同号文件，无研究程序执行 [C2148][C1944][C2150][N01]。

SUPERSEDED-OK ssh_log.py 按原单仅核原审计口主机范围 [C1925][C2100]。
SUPERSEDED-OK SUMMARY_CL1306.md 仅原准备单绑定身份，不取作本岗现场依据 [C2006][C2100]。
SUPERSEDED-OK bridge.py 原包的来源清单读取依据，未换用另名版本 [C2109][C2110]。
SUPERSEDED-OK source5.py 只保留查阅过的原包源码背景 [C2111]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1816 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLOSE_CUSTODY_PC_20261227.md | b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc
C1925 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C1930 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_WOMD_FIRST_ID_241_20261227.md | 1ef4ca4fc18c7b98cefce59a918c163a22f4e6d7f1f1d1b19784e600cb867106
C1936 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.md | f6367bcf92e477f84e88f068ca933e1ce6bf084b1aef1be9a5c5264f52ce5ebe
C1937 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.txt | 3575fbdc843f689f51b9c3452d562061beb61b4819d08e00e5d6ec0662c8089b
C1996 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FIRST_ID_241_20261227.md | b4344e450048d7c8b57ed836ce0a34e6b49f3d53d32abcd71d7380703b752b9d
C1997 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WOMD_FIRST_ID_241_20261227.txt | e58dce4f8d49ae319df0169972d3ada822c34bd7c8165582992b8a211e64bcac
C2002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_cards_bytes27.json | cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f
C2003 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_ROLES_20261226_2030.md | 5b9ba0f91ea9ee891d52cb8e6b730a9d8fbcf0e9332acff142e4dc23bd15ce4b
C2004 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_FOUR_ROLES_20261226_2030.txt | 0b7ea5efcc006415490dc0f1c6dc57a99c7259a5841e385d1f4fb1fbd025f42d
C2005 | sha | T5\cl1173_gate_wf_womd_s07_later_chain_complete\GATE_CL1173_WF_WOMD_S07_LATER_CHAIN_COMPLETE.md | 44eec1fbd37b3e187402280510aeb299ccd8d64b6197de318bd316e7cf80597d
C2006 | sha | T5\cl1306_keyan10\SUMMARY_CL1306.md | a634a7b58800ddf030aa95dd8694c655c1ad5e017b5747e4b7f087181bc64b99
C2007 | sha | T5\cl1315_keyan10\SUMMARY_CL1315_r2.md | 01fd1fb5ae40ac2e47bac9f49d2f05233b2a7af2149c2133cf58a3dd8ddaf8bc
C2008 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\roles_cards_bytes27.json | e3964813a481df24701e8ca3f45484fc7c8cbdf6fadb11514821d1bac56f0f55
C2009 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_cards_bytes27.py | 17d6f5268209486070dddc0886dcd9afb623b03058125aa02c4463d6365279f1
C2010 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_cards_bytes27.txt | 1f221c7cc85ef4342c0bc788002312a34ab92d38638471507b9206d297e626b3
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1808 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C1809 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_STEP1_WOMD_R5_20261226.txt | 783bea99242a19a63297bb0ef17e00c8b006c40123beafb26b8bb33c33a2619b
C1812 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\HANDOFF_CUSTODY_PC_20261227.md | c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769
C1814 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\HANDOFF_NDP_FIRST_BINDING_PC_20261227.md | a3edc87c3987c263240ef1a98ee72253184fdb6ea88b756ebf00d1d543be3d5a
C1855 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358
C1856 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\CLAIMS_HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.txt | 39404c34845d77ace4414c72caef5e519cef1f2461586b5843adeffce66f5285
C13098 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C18 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C19 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C07 | sha | T5\cl1329_keyan11\b2_1226\look_i5_02_call01.txt | 1efc978ff56f38cbfde540a729b81e9fadeda876702d0cf2cdd8bc8cbdbfc60e
C09 | sha | T5\cl1329_keyan11\b2_1226\look_i5_01_call01.txt | 459bf594ff4af2253793379b8bfae3173306772bc50ccce8bc612473640c6f07
C1920 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.md | 130114aba0bf143a6da3e96c45cea22293b49af8b0803968f5d522f8f6ed7445
C25 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C1944 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C1945 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C2100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_CARDS_AND_NONLABEL_ID_20261227.md | 7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2
C2101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt | c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22
C2102 | sha | T5\cl1329_keyan11\b2_1226\pc_identity_241_1227\RECEIPT_W4ID241_1227_01_PC.md | a816884bfbc807ccb28a5b727016ff908c73870e28c064454f943c428b4b7a10
C2103 | sha | T5\cl1329_keyan11\b2_1226\pc_identity_241_1227\CLAIMS_RECEIPT_W4ID241_1227_01_PC.txt | 98ffc501a1cad9c5462ca813b6b31cbe31915f25f74bef2e6bdbf41fb16ab8eb
C2106 | sha | T5\cl1329_keyan11\b2_1226\deliv3\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3
C2107 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\s5_source_pins.json | 3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36
C2108 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\site_custody.py | 93907e518680a82106396fa7458c5369ee71fca65149562218e80ebc109e7979
C2109 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\bridge.py | a2c967a23c119c201aa2399860a2c7b84fab62ff96c98eae7bde2e4b889c3a08
C2110 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 569874b5b25283fdc7aa5dff11769518995f5de36cc58d9b28b8bc77802031c4
C2111 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\source5.py | 69ea9b005e387a4859f9f4df25362fc61ebd62d42b8f88520dbaa54dd99fcc43
C2112 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\fixed_history_pc.py | adf02613a5d4978954faad2c37bd0f91e1a6ac6dab2664c215f813dab8cce183
C2113 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb
C2120 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\zero_byte27.py | 6025294c035198d351f63d293bc096cfc0b06563b47d860864a60e9f3f413645
C2121 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\zero_byte27.txt | 9707c0b5c0add2c753d0407169a127aaa0c6b0eb3e9811e3f653cfb0bf4e9ed8
C2122 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\editor_raw01.py | 62385f60083583688e8ebb31de1fbec8d4696a6ff1c31cc9c3c3e8f7d2438b69
C2123 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\editor_raw01.txt | 074054b7b992544eb9d154cbcc0db01abd02cd3f85c2cc245d3836f5047aaa3b
C2124 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\bind_byte27_r2.py | eaf377915a880d6d965322e5c5a337a962ae8c85ee056a7b574c5e8a19491446
C2125 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\bind_byte27_r2.txt | 5969a005866a2ff02349c3c1a6c1a1be56f66f8a26cfbb0e878f6caa983fb581
C2126 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\locators_byte27.py | ef917bd3b073dc016acd2123f7f8fbed21609caee77465ac9c12431e2fcbd527
C2127 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\locators_byte27.txt | 25e6042ced804fe57c2dc977e6d6d1904e9b9df8544d93e172c06fb4e7fb9a00
C2128 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\role243_byte27.py | 535d4a67f255be4f14ff4d11273a44ddb6e44537d22b8bb06e1eff29b151ba1a
C2129 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\role243_byte27.txt | 6c98f1e55fe11b0a2d5cc132fcc99f237ebf9b2e66fa894dcc1e4399e9fab4d3
C2130 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\origin_byte27.py | 1395b6f3e8dca139acb1509bd4b174847a327796c6c1f8c1868867c50e768905
C2131 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\origin_byte27.txt | cf2c7689829ce7b252cc3e805bba73ac1c69501a43c6591ab7726b2a2285f0ce
C2132 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\columns_byte27.py | 436e515c8777b69f25dff232ea8bedd1dacbc53c04a82420d89d01bec10d7be4
C2133 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\columns_byte27.txt | 5aa2d1614ab58f9f9a3781bbe8f17e4385a476764fc2fae1d9c9aa19faf1f4a9
C2134 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\software_index27.py | c9ead3df2fa0dd0c4c79ed98a9cbadfef7cc48ec52b28e3abb5afa8be4b9bb7b
C2135 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\software_index27.txt | f75a273e688934864f767a042f581bca764e2b58e684549337824682cf4d82c4
C2136 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\witness_byte27.py | b217bef79858b87c29970b225b2fd8e24d8bfd4d54ab4835bc71d65c7b9c7215
C2137 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\witness_byte27.txt | b7fab15e707f87a4380d59d3eeb4719f771ea94a1683434187275a58e22bf971
C2138 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\pin_locator27.py | f8be004690bfa7f44fff7a6d41fe0cc831e466953ea742a279f0e19a1d482e01
C2139 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\pin_locator27.txt | f54fb818f64825e62373285dc8e398c3e17fcaffce5b5c193fd799ab760ed653
C2140 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\code27.py | 700efd6f054a299a7648df274f1e7519589bd9fdf81561e4b54b6ec4aad7a550
C2141 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\code27.txt | 8e44f90bb47600ab7400020c3d5d2421fa4ccdcb8b3b80b16e08b73ca6aac54c
C2142 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\admin_inventory27.py | e84a934699ebc6bc08feadc7faa92300c826b7208a0ce716d50b40c349bac5db
C2143 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\admin_inventory27.txt | 2de9b637245eedfdfbbd685a9ccb1d7b1570b012d73891d2f0a851635757ecc6
C2144 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\provenance27.py | d32e1ba2eca39df86f2138d4c7d9bd7b93b65f60073dcea709ad1739cad114b7
C2145 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\provenance27.txt | 863fbbea81d89e098bd00572183f61a007a37fd0fbdfc9db351c61567a8cd343
C2146 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\scope_byte27.py | 45d6ce4cf441d72df65f5e1b36380cacebc5370c8ae585b53e952138840e030c
C2147 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\scope_byte27.txt | 9faf0623c0fbe2e735003c95238713c4d014fc32be46576de5932d0a2a84ace6
C2148 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\scan_byte27.py | 3ef727589db2e5518e00dbdf30cf80282f0800234c6d6fcef1a63192c004d420
C2149 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\scan_byte27.txt | 38658f074c0e5ddb546ebb5403758e0ec2ab0a4769938c675cd983d1c107c1fa
C2150 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\v6_byte27.py | 8c13955463b14040c06239823f84c2dbfbed3c1a97a3d83eff93f7c35debe604
C2151 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\editor_reason01.txt | 0f3126dfb96571bc730c8666016ecba85e204c018ffd15d2977c60f8c9556aa0
C2152 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\editor_01.js.txt | d9fd53b4e037fc8cb728dc8df57849360da54340f96e24f6e2acc1661888a7bb
C2153 | sha | T5\cl1329_keyan11\b2_1226\pc_byte27_1227\records\editor_02.js.txt | 325328ad486b01f45e9541fb68a3514b21575735381a89c4bfb0466d377e5974
N01 | nocode | 当班、未见并发撤回或重复、未占号及快照后操作的本岗行政说明，不代其他岗或现场作证。
```
