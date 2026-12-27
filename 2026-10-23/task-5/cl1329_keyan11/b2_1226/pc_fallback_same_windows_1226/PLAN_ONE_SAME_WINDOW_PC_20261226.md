# 科研（11）｜补位同窗行本机增量验收计划 [C140]

Tier 2 - 误把关门也算作取差，或只除命中窗，会改变估计量。先定合成手例与拒因，再仅验新增处 [C130][C140][C150]。
Action: none

## 第 0 步 [C140][C141][C143][C145]

先核本次派发与回执的存在、两摘要、填时后绑定与末行 PASS，继核派发列明的软件和纸件共 29 件，含 7 对回执与正文。负责人批准及同摘要转发合为一单。上次核收只及原四差，现增一行。未见与审查理由矛盾的证据。按派发记录 MTR 时序，本次不另查其现场或日志 [C134][C137][C138][C140][C141][C142][C143][C144][C145]。

SUPERSEDED-OK NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md 原文继续有效，补页 01 仅加同窗比较，原四差及判据保留 [C01][C130][C134]。

## 手例与验收计划 [C130][C140][C146][C147][C150]

三项共用本目录 synthetic_same01.py，SHA-256 为 64de0bfdc30cb8346c9db0441c300af57e894823ec6bcb452016ca837f9b7219，完整路径见 C150。正式对照仅指新增合成手例的预期。首次运行前留本页与回执摘要，依赖和脚本前后核同，原始输出留在 records。每一处反例各从原例单改，比较器的拒绝和候选内拒分列 [C140][C146][C147][C150][N01]。

四窗 A、B、C、D 中前三窗可换。校准为 (8,−8,16,4) 毫米。依 06、07、08 排列，CG 门为 0010、1000、0100，S 门为 1010、1110、1100。S 增量分别为 (7,0,−2,0)、(4,0,5,0)、(−2,3,0,0)，不带门的 C(F0) 分别为 (1,9,2,0)、(8,3,2,0)、(1,1,−3,0)。CG 的增量分别为 (0,0,5,0)、全零、(0,−2,0,0)。先按颗取两门，再在同窗取颗均。下述样本均按此手例构造，脱离真实研究数据 [C130][C140][C150][N01]。

| 性质及脚本 [C150] | 必须通过与预期来源 [C130][C140] | 单处改动与必须拒因 [C146][C147][C150] |
|---|---|---|
| 同窗双门与总量式 [C150] | 每颗每窗以 CG 关且 S 开为准，其余给零。另一算路用门乘总量差。三行应为 (6,0,0,0)、(0,−3,3,0)、(−3,0,0,0)。06 的 B 虽有直接修正 9，S 关得零。06 的 C 已开 CG 得零。07 的 B 真开零仍扣 3。精确有理数核代数式并逐步核浮点舍入，增量格同源恢复总量 [C130][C140][C146][C147][C150] | 单翻 06 的 A 的 CG 位或 07 的 B 的 S 位拒 same-gate。只把 06 的 A 的输出翻为 −6，或给 B 填 −9、给 C 填 −4，各拒 same-value。只把直接修正取成 CG 的值拒 same-arm [C146][C150] |
| 原列、配对与分母 [C150] | T1 的 other_totals、AutoBot 总量、Wayformer 原首臂、MTR 的 F_statistics 分别取 C。真位优先，确无真位的代理要披露，例中代理漏掉 07 的 B。颗均为 (1,−1,1,0)，全窗 1/4，可换 1/3。配对带分别为 [−0.5,0.75]、[−1,1]。MTR 内存例另用四窗原接口，独算配对带，遇可换空抽仅保留已有点 [C04][C17][C18][C19][C28][C43][C103][C130][C140][C150] | 单缺 MTR 的 C 拒 same-column。比较器只改全窗点为命中条件均值 3/4 或可换点为 1/4 各拒 point。只把 BBDD 可换均值除固定 3 得 −2/3 拒 draw-mean [C146][C150] |
| 原表不变与隔离 [C150] | 新例去掉新增同名行后，旧列逐数组及旧表规范字节相同。三普通格旧矩阵宽 16，其余四格入口中的受限格为 8，新行另取两列同矩阵。旧 N6 合成对照点 0.25，带 [0,0.5]。只模拟交付内存落点，原名单与受限分路保留 [C06][C08][C41][C44][C103][C119][C140][C150] | 仅少报一个 MTR 过门颗拒 mtr-binding。比较器只改旧宽度为 17 拒 width，只给普通路加受限表拒 route [C44][C146][C150] |

前四格抽号依次 AABD、BBDD、CCCD、ABCD、ABDD，重复 8 轮再加末抽。前五抽全窗为 (1/4,−1/2,3/4,1/4,0)，可换为 (1/3,−1,1,1/3,0)。MTR 只用相同四个虚拟窗构成 20000 行的内存样例。另验 Wayformer 大基线 2 的 60 次方下仍得 −3，及总量 0.3、0.1 和基线 10 先减基线再取差的原算序。合成门字段与假凭据不证明实际存列 [C41][C146][C147][C150][N01]。

## 前提文件与破坏性命令扫描 [C151][C152]

清单逐件给出路径与摘要。前提为 C01、C02、C07、C130、C131、C134、C137、C138、C140、C141、C143、C145 支撑范围与第零步，C04、C17、C18、C19、C28、C29、C41、C43、C103、C146、C147、C149、C150 支撑同窗与原列，C06、C08、C44、C119、C120 支撑旧口径及隔离。背景为 C58、C82、C83、C87、C88、C108、C117。工具为 C142、C144、C148、C151、C152、C153、C154、C155。旧列模块和核只用作新例参照。原验收不复跑，未另开研究输入 [C140][C145][C149][C150][C152][N01]。

自有 Codex 记录第 99012 至 99170 行原扫描随附，19 次调用无风险词命中。扫描按调用串取词，动态路径据 C142、C144、C148 的原清单补列，后续另附交付扫描。原 v6 按其设计读清单并给本页留相邻回执。本机手例无应有而缺失的输入，没有服务器命令 [C142][C144][C148][C151][C152][C153][C154][C155][N01]。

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
N01 | nocode | 仅本机工程范围、构造手例、人工审读与待核条件，不作现场或研究结论。
```
