# 科研（11）｜同窗 S 减 C(F0) 增量交接 [C130][C140]

Tier 2 - 同一批窗上的位移比较须保留原门、原分母和原抽号。新例通过，实算仍按原队列办理 [C130][C137][C140][C159]。
Action: none

## 第 0 步和交件范围 [C140][C141][C143][C145]

核过派发与相邻回执原摘要、填时后正文绑定和末行 PASS，另核点名的 29 件本机软件及纸件，含 7 对正文和回执。负责人明批与再转同一补页，只办本单。先前核收止于原四差，本单增一行。审查所列双门、错分母和旧宽度风险与原文、源码相合，未发现相反实证。派发已记 MTR 第 12727 号见 07 主件封存，本次只转述该时序，未查站或日志，未据此认定合并完成 [C01][C02][C07][C130][C131][C134][C137][C138][C140][C141][C142][C143][C144][C145]。

SUPERSEDED-OK NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md 原便条各条保留，同窗比较依补页 01 同批加一行 [C01][C130][C134]。

本目录 fallback.py 与 columns.py 是新增候选。实际差异原件为 records/diff_same01.txt，依次对前单核与第二阶段列模块。送审时将新核、新列和原入口 run_fb.py 原字节绑在同一新包，先核三者来源和实际导入。旧目录原入口就地运行会载入旧模块。本机只用原交付函数与模拟写端核分流，没有现场包或启动 [C41][C44][C103][C119][C146][C147][C148][C149][C150][C159]。

## 一、增量与同次接法 [C130][C140][C146][C147]

在原表 all 和 own 各增加同一键 same_windows_S_minus_C_F0，沿用 n、point、A95，金额单位毫米。每颗每窗仅当 CG 关、S 开时取 (S 总量−校准)−(不带门的 C(F0) 总量−校准)，其余填零。原四个差和关门计数保持原路。先逐颗施门，再同窗平均适用颗。全窗及本格可替换窗分别取均，没命中的窗也占各自分母。原矩阵按原宽度先核完旧列，再将新增行两种支持单独传给原 draw_means，传同一重抽矩阵，每抽按重复次数及抽中支持重新计数。配对带取差序列的 2.5% 和 97.5% 分位，空抽沿旧规缺带 [C01][C41][C130][C146][C150][C159]。

| 既有缓冲 [C117][C140] | 本次增加的直接修正和交叉核对 [C146][C147] |
|---|---|
| NDPNet 和 DenseTNT 的 T1 [C04][C08] | 从 F0-29 内 other_totals 的 C|F0 取总量，和 S 共用 C_eval。门沿原位，S 另取经旧核的 S_action 是否存在。按键与折重排，受限格含计数和异常细节仍只进受限端 [C04][C103][C147][C159] |
| AutoBot [C04][C08][C103] | C_F0_total_mm 与 S_F0_total_mm 对同一 C_eval_minus_S0_mm。沿原四对金额与零位核对，S 看原动作行，旧对照仍用存增量。不给 C 加门 [C103][C147][C149] |
| Wayformer [C04][C43] | 原臂矩阵 z[10] 的第 0、1、2 列依次为 C、CG、S 的增量。对照路用 z[3] 的 duals 首阵第 0 列作同窗校准，在有理数域分别加回形成总量。两总量同源，不能作为独立存档凭据 [C04][C43][C146][C147] |
| MTR 原岗内存接点 [C17][C18][C19][C28][C29] | mtr_fallback 的关键字仍为 records、passers、ids、folds、order_sha256、index、receipts、draws。原岗在三颗合并交接后用已验的最新保留版本，原 F_statistics 仅多取 C|F0，同 S|F0 共用 baseline，门取同版 F_acted。维持无过门不出表、单颗单列、至少两颗合并。只留同批接口，不介入首读 [C17][C18][C19][C28][C41][C137][C140][C146][C159] |

总量核对另由原缓冲取出两门及两臂，比较 (1−CG 位)×S 位×(S 总量−C 总量)。存数按各自二进制浮点值转为精确分数核恒等式，另逐步还原减基线与相减的舍入，核最终浮点值。未增容差。此项能核算序与取差，不能替代原写端和门源认证。真位优先，只有确未存位才沿旧例明示 increment_nonzero，负值也算开，真开零会被代理漏掉。示例中该窗真位取 −3，代理取零 [C01][C103][C130][C137][C146][C147][C159]。

## 二、验收计划与首跑 [C150][C156][C157][C158][C159]

合读计划 C156 的三行、手例、脚本全摘要和单字段拒因。原 v6 核计划 46 项、无递延、零标记，回执绑定与末行通过后，合成脚本只跑一次，退出码 0。原输出 C159 第 18 至 83 行共 66 条观察，含 11 次候选按预期拒绝及 5 次独立比较器拒绝。其余行留依赖、派发、执行前后摘要及退出。没有重跑旧验收或实表对照 [C150][C156][C157][C158][C159][C160]。

| 计划原项 [C156] | 观察与预期 [C150][C159] | 单改核对落点 [C146][C150][C159] |
|---|---|---|
| 同窗与算序 [C130][C156] | 06 的 B 在 S 关且 C 为 9 时取零，C 窗因 CG 开取零。07 的 B 真开零仍扣直接修正。三颗施门后逐窗均值 (1,−1,1,0)。大基线下保住 −3。先各减 10 再相减与总量直接相减确有浮点差 [C159] | 候选按预期拒四次错列、两次单翻门和三次单窗错值，含翻号 [C159] |
| 原列与分母 [C140][C156] | 四格合成全窗 1/4、带 [−0.5,0.75]，可换 1/3、带 [−1,1]。重复抽 BBDD 的可换均值为 −1。MTR 四窗模拟按原接口另核全窗带 [−0.5,1]，可换抽中空集时保留点、带缺 [C159] | 候选拒 MTR 缺 C。比较器拒命中分母、错用全窗分母和固定抽样分母 [C159] |
| 原表与隔离 [C140][C156] | 四格原列数组逐项相同。三普通格原宽 16，受限模拟原宽 8，新增宽 2 且同矩阵。四格及 MTR 去新增行后旧表规范字节均相同。分路测试只用模拟内存接收 [C159] | 候选拒错报 MTR 名单，独立比较器拒旧宽变动、受限表混入普通路。比较器拒例只证明验收能识别该种错误 [C150][C159] |

## 三、读法与待核项 [C130][C137][C140]

逐格仅在原第一差 minus_CG 全窗带下限严格大于零时解读新增全窗行。若新带全正，S 在所挑窗的位移优于直接整段修正。含零时，挑出的窗有用，位移优势未分出。全负时，直接修正在同批窗更好，补位好处在挑窗。带缺不判断。可换窗只作附列，原四差判据照旧。S 出手前看过候选，不能据此宣称可独立部署低成本策略。这里仅有合成核验，无科学读数 [C01][C130][C134][C140][C159]。

原域待核仍按前单清单和排期。先按每颗实际写出版本及原凭据核名单、顺序、折编码、门源、评估计数范围及使用代理的依据，在同批原缓冲内核 C 列与校准。T1 两类折摘要各按自身编码核，不挪用。选参次数不能当作评估折出手数。保留原三处 N6 同抽及全精度核对。真位未知不得按缺位办，未能证实的仅报缺项。现有原列清单只供定位，不为补页另读文件。MTR 交接后按原岗随低速同批，原四格依既定空闲时段。无新现场核定或权限变更 [C06][C08][C28][C44][C58][C108][C117][C119][C120][C137][C138][C140][N01]。

## 四、前提文件与破坏性命令扫描 [C151][C152][C160]

末表逐项给路径和摘要。前提 C01、C02、C07、C130、C131、C134、C137、C138、C140、C141、C143、C145 支撑第零步与第三节。C04、C06、C08、C17、C18、C19、C28、C29、C41、C43、C44、C103、C117、C119、C120、C146、C147、C149 支撑第一和第三节。C150、C156、C157、C158、C159 支撑第二节。背景 C58、C82、C83、C87、C88、C108。工具及扫描原件 C142、C144、C148、C151、C152、C153、C154、C155、C160。合成必需件无缺，现场未证事项见第三节 [C145][C149][C152][C158][C159][C160][N01]。

本次 Codex 自有会话第 99012 至 99170 行和第 99012 至 99256 行分别扫描 19 和 31 次工具调用，原样附两份输出，未命中所列风险词。仅查调用串，src_、sha_ 名称含会话内缓存键。动态读取按第零步、范围核对、差异及验收脚本展开。合成只导入旧核、第二阶段列模块、原入口与本次两模块，写端以内存对象替代。扫描后只整理绑定清单、写本页和运行同版文稿核对，原工具按绑定清单读取。无服务器命令、研究输入、受限件访问或原交付改写 [C142][C144][C148][C150][C151][C152][C153][C154][C155][C159][C160][N01]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md | 7891d3aec209916b00def29e4a2e852c43d615f6414afe2980601d755ddb6e1a
C02 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_2.txt | 28089ff3b7e987a6b27d1f597a420015b5331d6d3b55b67eec0083e8f55c48fe
C04 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C06 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_FALLBACK_TRANSFERRAL_20261226.txt | 9019e95e139e179ab586108609df829de18a584875ee5870ee4578ed842532e4
C08 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C103 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\columns_ab02.py | 6d1ceb3b3ab30935e92594b775bef46d0211b6fd0534df67c5eb702affc04066
C108 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\scope02.txt | 0ebe8417c89ab59fb7179aed783fb046ea4e397a41b8cb3b59b14275c8c80c0d
C117 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\column_checklist.json | 9a59a6feb219bcf356579d63623835027cc3343d214f37d75a72df52c8a8b160
C119 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\FALLBACK_COLUMNS_HANDOFF_20261226.md | 7bf6445eae0e9946925370f1f0950eca45cb212d729bfe9849a7dd870025dd22
C120 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\CLAIMS_FALLBACK_COLUMNS_HANDOFF_20261226.txt | b6b4ab10bfe2c4a1fb35a5757be04e6208ae675406c908f0a1100885a76c2574
C130 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md | e0565715d8ac5b6b234dfd9d92b73f0adccf5cfee2524b5f8ced3486ce1ef073
C131 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.txt | be8925fb39440eba1dda206febc35ca532efc42a533e8d4c52578faef9c6098e
C134 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_FALLBACK_SUPP01_20261226.txt | 384ba1939ad61f5a34c810bed8f0fca9f863436c82845e3cc6ea88c4ef5e23cb
C137 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_FALLBACK_COLUMNS_AND_QUEUE_20261226_r2.md | 958900592f94672278fe60c86f468251bc2cf963f6bc182c0887ce46b54f0770
C138 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_FALLBACK_COLUMNS_AND_QUEUE_20261226_r2.txt | 0ad97d4297845ec24c316b312c695dcbcc4bc6f04c77ac90020e9de1fa390185
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.md | afb6f0f802b2535aaad7eee2654c17f424d8e5b0c759f48ca7c4426d015e535c
C29 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.txt | 73577d03dd093ff70763f67270eaf3439dc8da530edc76472cb9feac3cfa75b6
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\fallback.py | f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b
C43 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C44 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\run_fb.py | e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579
C58 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\g_ref.json | 7c288695f5693850bf53eb707a2e4f9e517fcdf82b9984f679d5125013f2c8a2
C82 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\FALLBACK_PC_HANDOFF_20261226.md | aed6ed6cae5601e84ee7808784127aed5d49aab6ee267263224b335783ce835f
C83 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\CLAIMS_FALLBACK_PC_HANDOFF_20261226.txt | d22ee9d949f5555f3072f07b3587e8d490b7c943b2508aefe1f929a4df74e219
C87 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.md | c95318e24ace7d6f66d39abbd3c8c3a1443919ac5ab6b089a7ae5b9edb0e0db7
C88 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.txt | 592b6932cec6fc8113efd79a2eb5fa06a09937283ea21c75b130da377b4c78bc
C140 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_FALLBACK_SUPP01_SAME_WINDOWS_PC_20261226.md | 3767e6076ac30b3adf5ae010002002db46af82200bc5a39e79e1591f3e844416
C141 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_FALLBACK_SUPP01_SAME_WINDOWS_PC_20261226.txt | 743f42f9bd998c6d4b9c883db09f97d77ac50e1ba99915185f2c8c4e0287efc2
C142 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\zero_same01.py | 63d1de7cb377174dd9ab29bf7430eb168463263ad4f3b7189b2df70de8b96956
C143 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\records\zero_same01.txt | 3db057e03c68c02b0155242a0e1a5b26863c7fdda83a2779d91022681f3146e7
C144 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\scope_same01.py | 5f8951e580f73c086d765784c22396b2ccf2a13bb8d75f3694e134406c01eed4
C145 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\records\scope_same01.txt | b6818df6cc896d38bf28d7c49a4f130b8c9331369c968e5f3b4b8f96d7679e0c
C146 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\fallback.py | f7d0deec5116e34857fcd389bd06590361eca25e35983921589d3a273efb1497
C147 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\columns.py | c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976
C148 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\diff_same01.py | 6f62231c68e5cb540b80a1709f2f978ecde2794eb2619d7c56c8d141c5ac707c
C149 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\records\diff_same01.txt | 906bacc8924dc044fb0cc0d1900f1794156eabf65f223b8a2ec28622bfe1614f
C150 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\synthetic_same01.py | 64de0bfdc30cb8346c9db0441c300af57e894823ec6bcb452016ca837f9b7219
C151 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\scan_same01.py | b84aee03f83b310ce39123792229c499a0a081677395408b459392fb959a452a
C152 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\records\pre_scan.txt | d553475667de5d8097fdb0482bb8a7da31079ba5849264b03887d2b106ceb4a4
C153 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\v6_same01.py | 6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c
C154 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C155 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C156 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\PLAN_ONE_SAME_WINDOW_PC_20261226.md | edec32489f5df675bc0174cc08dd9225e0393ffe6c21913126f64b46bd6d290b
C157 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\CLAIMS_PLAN_ONE_SAME_WINDOW_PC_20261226.txt | 4e51fbaf740bcf80cea5ee68763da9f7c89bb033de2e65db779810c9f5be89af
C158 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\records\plan_same_gate.txt | 772b39a953c92b3115b6578d8031d2d529095b21c76869b94e37d75834a47198
C159 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\records\synthetic_same01.txt | 67c476184cd656a5199ac233ae51edf3c8f8d87781585033baff75d35860472c
C160 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\records\delivery_same_scan.txt | 002a30ae6652379b0f5924d144f8e0ef198e4eb0dfd32b254666fc97614c2cb4
N01 | nocode | 仅本机工程范围、构造手例、人工审读与待核条件，不作现场或研究结论。
```
