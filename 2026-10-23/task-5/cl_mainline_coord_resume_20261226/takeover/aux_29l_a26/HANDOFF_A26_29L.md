# 29L　AutoBot 原 H 两组独立入场与分母复核 [C1][C2]
Tier 1 - 错用共同组或在组差中换分母会改变判断。保留原例和现场停点 [C3][C5]。
Action: none
台北 2026-12-29 11:57。交科研（11）原统计保管岗，本机源码、合成记录和接口说明。29C 的范围、旁证填时摘要和末行已核，未发现与这次接线相反的原程序证据。按第 07 版 research-core、research-analysis 与纪律 v4 处理 [C1][C2][C3][C25][C26]。

## 1　何时能单格恢复 [C4][C5][C6][C7]

**有条件可恢复。** 旧乙第 100、864–882、1034–1042 行按首颗 NDPNet 原序核各格资格和折，取四格共同，并以 AutoBot 自有可换窗扣共同为其余。28G 的三格共同不可替换。若原岗已有独立绑定的四格旧 H 有序双掩码，直接用它们，不需要再看各格成员或合法替换数 [C4][C8][C11][C14][C20]。

第二条路限同批同版的既有等集结论。旧乙第 1148–1155 行逐位核其余与各原层。B3 对照表第 59 行及 28J 交接第 32 行指向第三批第 186 行 C167 的小层同集结论，本次只查到这级出处，未开原表、原声明或原域实物。若原岗能独证它与本批键序、资格、逐窗合法替换数、颗门和原抽确实对应，则沿 A27 已准计数，按旧乙第 726–729 行在可换窗上作三分位。等于切点不升层。小层为其余，中大层为共同，不可换窗不入两组。无独证不得只填一句文字或照组数拼回 [C4][C5][C6][C7][C12][C13][C14]。

**最小输入。** 同版批号，原全窗键序、原三颗及过门位、原抽号和保留重数的位置。原单格供给 scenario_id、fold、C_eval_minus_S0_mm、S_F0_increment_mm、N6_F0_increment_mm、S_F0_total_mm、N6_F0_total_mm、CG_F0_total_mm、replaceable。同集路径加逐窗 nR，限原岗已核且已有权的合法替换计数，不能用整个动作块或删除数。A26 单项不用 S 动作行。共同轴若缺不能按 AutoBot 本地顺序重排代替。不为本件开身份表、DenseTNT、原数据或其他用途 [C1][C4][C7][C8][C11][C13][C14]。

## 2　接法与限制 [C8][C14][C15][C16]

沿 28K 的六个原模块和路径，在同一解释器模块路径增加本目录，按下法接原单次归约。参数由分工独立的原岗核验。调用处已形成 proposal 时，须原样传入比对。只持原证时可省第三参数 [C8][C14][C15][C16]。

```python
import one_pass_k as op
import admit_a26 as h

# Choose one authenticated original before taking rows.
# groups = op.Masks(group_bound, common4, other)
# groups = h.SameLayer(group_bound, reference, layer_index, whole_vector_equal)
original = h.OriginalH(original_models, groups)
support = h.admit(scope, original, proposal)
out = op.reduce_once(scope, src, items, support=support)
```

原证和候选均缺时传入两个 None，沿旧入口单列 A26 缺项。与原证冲突时报错，禁止回退改路或重复取流。适配器比较四格名单、相同批轴、双掩码或同集声明。它不签发也不认证这些输入。若原证也被替换、调用方自行代填旧声明或同集计数无来源，本件不能识别。受托人须先独证原件和本次投影，不能把相同候选充作独立原证 [C6][C7][C8][C14][C15]。

## 3　首次专项 [C9][C16][C22][C23][C24][C25]

计划先经 v6 核 21 项，后运行 verify_a26.py 一次，退出 0，202 项逐值比较包括来源与检查程序首尾。用独立分数答案对原分组、同集边界并列、空抽并集和单侧空抽四批的两组与组差三种对照逐一核点、无效抽数和带。原程序每抽分别按本组次数作分母，再作同抽差。有空抽的相应带留缺，另一组仍可保留。无证单项未取流 [C9][C10][C11][C12][C13][C14][C15][C16][C22][C23][C24][C25][C28]。

13 个反例中 12 个在取流前拒绝，包括同长移位、真子集、等量错分、三格冒充和改引。另一个原组并集缺窗的反例于一次提取后被原 H 归约拒绝。未复跑先前的手例、开关或层内归约，不据合成认定真实掩码、历史签收、旧证可用性或本次读权 [C9][C15][C16][C17][C18][C19][C25]。

## 4　前提与命令 [C21][C26][C27][C28]

第 1 节依赖 C1 至 C8、C11 至 C14、C20。第 2 节代码依据 C8 至 C16。第 3 节原输出和签前计划见 C22 至 C25，旧例 C17 至 C19 用于去重。工具为本机 Python、PowerShell、文证程序及扫描。两技能沿本分支已读原文，本次核摘要前缀为 2c40ce9e 和 c1a08d44。没有本次应取未取的具名实物，真实凭据不在本机验收范围 [C1][C3][C21][C26][C28]。

附 records/commands.json 与 records/command_scan.txt。范围为 29L 开始至专项首次退出和读回，15 条本机命令及 3 个补丁。前 12 条依本子岗可见命令及会话内保存的路径变量转录，不推断其未单列的退出码。后 3 条保留调用字符串和退出码。扫描未命中所列破坏命令。未取其他线程，未做现场调用。范围外为此前 28H 静读、扫描材料自身、此交接与文证检查及读回。v6 按原程序核引用和相邻版本 [C21][C26][C27][C28]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_SEPARATE_CELLS_29C.txt | 884d5953a5fa25b72305d58400f0291c3c33096e6f18b7e228dd5f6f7d66fc38
C3 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C5 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\B3_CROSSWALK_20261226.md | e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0
C6 | sha | T5\cl1329_keyan11\aux_nd_28j\HANDOFF_AUX_J.md | e6d922ce71adf87c66e7320abb1881dc3cd505bc5895b4001591611b5491161f
C7 | sha | T5\cl1329_keyan11\aux_nd_28k\HANDOFF_AUX_K.md | bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec
C8 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\HANDOFF_ONE_PASS_K.md | 174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483
C9 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C10 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C11 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C12 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C13 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C14 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\admit_a26.py | 7a966289d73dc1a41ca8ccdf7b3117e26fab39fa70306b9236f72d4bdcb38a9f
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\verify_a26.py | d1e715813013e6126bc1c22e00b6cc2f40c9dbcf803560571a36792ecf666a34
C17 | sha | T5\cl1329_keyan11\aux_nd_28j\verify_j.py | 1dcb30894b6dbbb07a46c79a4f59f94ce128cad4578fd01646ad96942cfdff1f
C18 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\verify_pass.py | 5517802468d49b60e9a99adfafb94585bda547e19cad1c545b0e7aa877c45a75
C19 | sha | T5\cl1329_keyan11\aux_nd_28k\verify_k.py | cf272f5059a19aac1626b061c27fda1004474d4d3b03ddfa70f186beb327c745
C20 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C21 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\PLAN_A26.md | 3e33c5fc3cd604d565f2dfebbc27b043e5daee39813db65bb9d90fb54e733828
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\CLAIMS_PLAN_A26.txt | 9ef62f687e743e0dd7c1dd4929707bf0c21bc91eb9ebd8300a1dd32ddf0406fc
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\records\plan_gate.txt | 920023ea160c4c596cb694cbaba97fea260b0400d6ce9ca38953f5422b73191b
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\records\verify_first.txt | 45e493455726ab32781a7308ebbf8df07584eccb0eba93f51ecc1d648b9c6b55
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\records\commands.json | c45af1ec3d8aced2914c8e4ad4ace90c9fc0f618d6fb979696e17d4b004ca289
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\scan29.py | 1a7d8fe667000e54e2fba67d664b770a52644c8253fed5586528a4637994677b
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_a26\records\command_scan.txt | 370f64f49796ac23e16720a3e8bf334f0628f0eb74e6ac35fd0584cc5d415642
```
