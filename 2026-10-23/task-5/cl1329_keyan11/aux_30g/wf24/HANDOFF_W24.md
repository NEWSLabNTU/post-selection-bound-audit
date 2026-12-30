# A24 同域接续 · Wayformer 三处来源与 AutoBot 原轴签收 [C8283][C9242]
Tier 1 - 本机静核原程序及已有行政件，误用索引或签收会把不同窗的动作与误差配错，或扩大读取范围 [C7012][C8283][C7822][C9242]。
Action: none

## R1 第零步与本次范围 [C9201]
A04 交接及相邻回执已核，前一批 ND01、AB01、WF01 各自有行政终收，覆盖范围按原件，均不重开 [C9075][C9076][C8283][C9201]。
A24 原单及续办所涉 30D、30G、Q7 的填时摘要与相邻回执末行核符，research-core 与 research-analysis 按 07 发布记录绑定，沿核对纪律 v4 全文 [C8283][C8284][C5390][C5391][C9000][C9001][C8281][C8282][C7012][C7013][C9200][C9201]。
未见原件与本次理由矛盾，原单的前序条件与本次原证分开判断，只沿用既有同格范围，速度停点不动 [C8283][C9207][C9211][C7706][C7707][C9209][C9241]。
Wayformer 仅沿已准普通源码和交接定位，AutoBot 仅对照点名格式与本岗既有行政摘录，不开新查询或实件，不接站、不重取、不发令 [C9201][C9244][C9253]。

## R2 Wayformer WOMD 原岗调用方法 [C7822][C7823]
**沿用 Q5 的单次调用。** 已有归约入口可用，三处写出来源均有定位，当前交件尚不能独立发站 [C7822][C9206][C9212][C9241][C9249]。
原岗先确认能否从同批已持的合规投影给出下表前两种标量访问，并从已核成员给出纯预测不可变字节 [C7822][C8281][C9204][C9249]。本机未取得这三种实际访问能力 [C7822][C8281][C9204][C9249]。

| 同次顺序 | 原始定位与独立依据 | 交 Q5 的最少输入 |
|---|---|---|
| F 原序 | 按原 F 配置、缓存和逐颗账本根的组合承诺核来源，逐颗核 HEADER、INDEX、代码和缓存，反核 INDEX 指向的 HEADER。按同颗同窗键 vehicle_day 找唯一原行 j，保留其原窗号、整块长度、菜单凭据和分片承诺 [C9204][C9206][C8703][C9225][C9249]。 | lookup(seed, ('windows', j, 'actions')) 的 Cells 取已核索引承诺和原窗号。只对原生与合法替换原偏移 p 逐项给 at(p, 'kind')、at(p, 'slot')、at(p, 'candidate')。用原序实取值对照原生及出槽在外、候选在内的顺序，错序即止于 J 之前 [C8701][C8702][C8704][C9209]。 |
| 独立 J | 由原 wf_path(WF_ROOT, seed) 定位逐颗归约件，已核三处定位函数语法树相同。按该颗 z[11] 的原 b7 全序用键定位 i，z[9][i][2] 是同一原行的 J。原写端摘录第 68 至 75、565 至 571 行区分概率首选误差与最佳模态，禁止借用 mode 或 b7 的上界 [C9241][C9245][C9249][C9218]。 | lookup(seed, (9, i, 2)) 的 Cells 取原归约件承诺、member 为 None，at(p) 只给 J 原位非负有限毫米标量。保留不可换窗在 b7 中的序位，禁止以 j 代 i。不可换窗不取三种载荷 [C8704][C8702][C7822]。 |
| 纯预测分片 | 原账本写端第 40 至 69 行在同颗根按原窗号写 trajectory、probability、top1 三项，原索引同行保存分片承诺。既有保管源码第 196 至 237 行可定位逐颗根与叶，但其历史及三颗交替次序属于原 P12，不能转作 A24 授权 [C9202][C9231][C9249][C9204]。 | J 核符后调用 member_bytes(seed, wid + '.npz')，只交该颗该窗原成员的不可变字节。原程序核整件与三项名，按存下的首选位取原生和合法替换的前 30 帧二维坐标，双精度米。程序未解概率值，首个最大概率的保证来自原写端 [C8702][C8703][C9214][C9204]。 |

**同批依据。** 原归约写端先绑定逐颗条目，监督端把颗号、计划、前序与文件表相联。可用已鉴真的该颗提交承诺，或由原岗独立确认第 12762 号原输入登记中同版本的 inputs[seed + 'wf']，按长度、摘要、五整数稳定标记装为 s.original。不能只给本次缓冲的重算摘要 [C9218][C9233][C9245][C9246][C9247][C9028][C9249]。
原 F 的 s.observed[1] 对应原索引，J 的 s.original[1] 对应原归约件。二者逐项核颗号、来源、各自的行地址、同键、菜单、整块长度及成员。原 F 物理行与 J 偏移保留删除行占位，实际不取删除行 [C8703][C8704][C8701][C9209][C9241]。
原源码中 INDEX 动作还带对象标识，归约行还带槽、候选和其他误差。旧整件读取、P12 取件次序及 WF01 已交投影均不能给出本次两个独立标量入口。仅按原件字段和写出位置定位，未调用任何旧入口 [C9202][C9203][C9218][C9219][C9234][C9245][C9249]。
原 29P 第 11 至 13 行所述均值和已排序集合不能还原锁定首步与余席次序。本次没有找到可直接跳过分片的原有序选择列 [C9204][C9210][C8651][C9209]。

**给保管岗的原调用。** 在原锁定模块环境内只调用一次，下面沿原接口变量名，三个实参均来自已核保管域，代码不生成任何来源、授权或输入 [C7822][C8703][C8704][C8705]。

```python
import join_wf_q as q
from wf_cells_q5 import wayformer

inventory = q.Held(batch, f_sha, cache_sha, axis, draws, denominator,
                   seeds, None, member_bytes)
aggregate = wayformer(expected, inventory, lookup)
```

expected 取独立原头。seeds 是原三颗顺序的 q.Seed 元组，各颗 errors 按本颗 b7 完整原序传 (Window, None)，members 只给可换窗的 (j, key, wid, menu_ref, count, pin)。lookup 返回原类 Cells(seed, source_sha, path, key, menu_ref, count, member, at)，不得从请求字段反填证明 [C7822][C8703][C8704][C9249]。
按原门、原折、支持、原轴、只读原抽表与前缀、原分母和逐颗成员核实，不重抽。此处静核清单 13 行模块及四个直接接点的路径与版本，另核 Seed、Held、Cells 的字段顺序。未核现场安装、原件现存或实际同批处理能力 [C8705][C9241][C9249][C8702][C8703]。
**请统筹交原岗确认三项来源。** 已持的无对象动作序位和独立 J 单列能否按上述同键接口直接给出，以及对应纯预测叶能否按原用途借用。若只能先开完整身份索引或混存件再删列，停在借用前。可在同次获准过程核的版本、叶与轴无需提前补读 [C7822][C8281][C5390][C9204][C9206]。

## R3 AutoBot 原轴交接 [C9242][C9244]
**有行政引用及终收，尚不能凭本机记录签出控制根。** 本岗给原保管人定位用的 evidence_ref 为 AUX29L-ND01 第 12808 号，见 HANDOFF_ND01.md 第 22、26 行及相邻回执。原域保存供同批另两格独核原序的无键排序置换和整轴承诺，原口只回保存行政码 [C9034][C9048][C9075]。
同批 AutoBot 原接收 AUX29L-AB01 第 12814 号，见 HANDOFF_AB01_29M.md 第 20、24 行及相邻回执。原令第 7 行和终收可证明曾在同域用前一号的 axis 投影核轴。前批未开 A24，不复用其一次执行权 [C9034][C9048][C9075][C8283]。
原写端第 291 至 297 行把轴投影与汇总约束一同写回原回执。现有本机签收中未见独立绑定该原回执精确字节的 sha256。整轴摘要、汇总摘要、行政交接稿摘要和现件自行重算值均不能代填 [C9048][C9034][C9242]。
格式第 3、11、17 行指定本岗只负责 control_roots 的 original-common-axis。若本次原域令覆盖此用途且有可独立鉴真的原回执承诺，本岗可以在原域将该承诺与上述引用交原岗核用。没有这一来源则只交行政引用，不签该项，不出域 [C9242][C9244][C5390]。
CL436 仍负责 original-status 与 original-draw-receipt。核符后经原 control_and_score_grant(request) 控制分支接入 run_a24_from_custody，另两项保管决定照旧。统筹最终绑定授权包的传输摘要不能补出原承诺 [C5404][C5406][C5412][C9242]。

## R4 验收范围、归档修正和前提文件 [C7012][C9253][C9254]
本次只核既有程序和普通文证，未新增待验算法或仿真性质，不另设人工例。八份核对脚本各执行一次，前后版本、原始输出及退出核回见 records 下同名文本和审计 [C9200][C9201][C9208][C9209][C9224][C9225][C9226][C9227][C9229][C9230][C9240][C9241][C9243][C9244][C9248][C9249][C9253]。
原 source_w24 输出第 25、58 行有两项临时编号相同，归档时提示冲突。已用只打印原值的诊断定位，差分另存 ids_w24.diff，只对同一份原输出把前者改用空编号，十四项的原路径和摘要均保留。loans_w24 首稿未运行，按具名回执指向先记 loans_pre.diff，执行另版 loans_w24b [C9225][C9227][C9228][C9230][C9238][C9239][C9240][C9241]。
本会话 Codex 取页四页，records/session_w24.json 仅保留本项第 140 至 185 个命令及文件事件，前项只留事件类别与编号供定位。audit_w24.py 及 records/audit_w24.txt 所扫 34 条命令与 12 次新增未见破坏、外联、非零或未映射项 [C3479][C9251][C9252][C9253]。
底单 records/premises_w24.tsv 共 127 条，逐行标明前提、背景和工具。未覆盖解释器及嵌套执行内部。截点后人工补列取页后核、快照、扫描、本稿及绑定文证工具和相邻回执。无本次站端命令、服务器观测或应列而未见的本机文件 [C9253][C9254][C9250][C3295][C3296]。

```claims
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C5390 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PARALLEL_PORTS_30D.md | 5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4
C5391 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PARALLEL_PORTS_30D.txt | 3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd
C5404 | sha | T5\cl1329_keyan11\aux_30d\records\forms_d.txt | bb6c8d0a601ccc6272e6212dee1d7608172569ad5d05c2797cf9a7e37c20b046
C5406 | sha | T5\cl1329_keyan11\aux_30d\records\map_d.txt | 5cef55c4eebd886c09a74f9c60840438eba8daf22a3e32088c493ba70bd3373a
C5412 | sha | T5\cl1329_keyan11\aux_30d\HANDOFF_D.md | 0f76c9ae0ae31433064b3e3567fb40553af45f771c70e8926b83f4e2ad15b48e
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7706 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REAL_PORTS_29Q5.md | 3ea8123532f5cf9528d2010b80b9eefbd8d20db264bb5f6f20223a270d5370cf
C7707 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_REAL_PORTS_29Q5.txt | 25e936b5aa810aa01761ae56d266f2a6a748c5645c7022efad8402154c7b75fa
C7822 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\HANDOFF_WF_Q5.md | 54662feae678def5e7a2fdf465eebceae7759a495eb97c227588482d37f1fead
C7823 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\CLAIMS_HANDOFF_WF_Q5.txt | 6025d409997f06a9c678e0c8bfe4b1bcbb971d46f37b82a0c3ee656be23f91e1
C8281 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_NEXT_29Q7.md | 9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41
C8282 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_NEXT_29Q7.txt | cccb9a09dfe81d22c6432de0bebb1e795ddc8662a443af06ab4a6743c76aa658
C8283 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A24_29M.md | 2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27
C8284 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A24_29M.txt | 48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4
C8651 | sha | T5\cl1329_keyan11\aux_29m_a24\HANDOFF_A24_M.md | e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3
C8701 | sha | T5\cl1329_keyan11\aux_29m_a24\a24_m.py | ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702
C8702 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\wf_a24_p.py | 59704c03cc865d0843e5198dd8de0dadf03585d3d6a6ecca47b62127ce8462c5
C8703 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\join_wf_q.py | db24cfe3cca1bb0c1e5f49a95d6988fe9b92150220e76a4601c446fe3486afe6
C8704 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\wf_cells_q5.py | 9987e811c5689eacb412a8019cc63685cbf48626b85cabc1909611e78daf6f43
C8705 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\LOCK_Q5.tsv | 6a1375b9db383c4c80842f787835dbf39859e7281547de04a8d019606dd80fc0
C9000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PRODUCE_30G.md | 5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2
C9001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_PRODUCE_30G.txt | 2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008
C9028 | sha | T5\cl1329_keyan11\four_tables_28g\job_g_wf.py | 7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c
C9034 | sha | T5\cl1329_keyan11\aux_30g\records\authority_g.txt | 1f2d7f45970be38416fd6388ba6b226c149bcf36b73b30c87ab7f62456359fa8
C9048 | sha | T5\cl1329_keyan11\aux_30g\records\edges_g.txt | fd3a5f0af8572d9dc2cdee748b04549614b3721b305614a482ac736a05185d7c
C9075 | sha | T5\cl1329_keyan11\aux_30g\HANDOFF_30G.md | 9454234e40fac493d634f1a6d3c6d9744c4ea6758cd9dd11de0276d9412c3f77
C9076 | sha | T5\cl1329_keyan11\aux_30g\CLAIMS_HANDOFF_30G.txt | a9e86e0cffaeb74cd408a710540f9328cc5c40d9c58d8b227559493d3a057cba
C9200 | sha | T5\cl1329_keyan11\aux_30g\wf24\zero_w24.py | 48a52d281ffd8999b7c27869fcb4aca1be2c057879514f10c8e08c5c39908f83
C9201 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\zero_w24.txt | 1c901242ac4e371d06f88508c67424d84a30f378e41d3d58f005f2c89e28323a
C9202 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C9203 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C9204 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\HANDOFF_WF_A24_29P.md | 8763bfa11dcdb90f77cd5fa9c222a15196948e0f73118f28e01a57c3c3e8386f
C9206 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\HANDOFF_WF_29Q.md | 0bf624b7fc7faa0ffae10cb0dbdeea969d7a90727d77e046fc17330f3fe4a147
C9207 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C9208 | sha | T5\cl1329_keyan11\aux_30g\wf24\origin_w24.py | e23be25bb7170a2c9e1d7e21e32a1e012340d9e566d8f59314206d349452b7f8
C9209 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\origin_w24.txt | f185dade5cd9c797ae8ad3d192159f74ce8075db0719627ff71a16c793686237
C9210 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\CLAIMS_HANDOFF_WF_A24_29P.txt | 40faa54c2a599a55bc64d19a730423a64fe671ea0408e1737cc9c552b27a7e6c
C9211 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_SEPARATE_CELLS_29C.txt | 884d5953a5fa25b72305d58400f0291c3c33096e6f18b7e228dd5f6f7d66fc38
C9212 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\CLAIMS_HANDOFF_WF_29Q.txt | 34060afa2c2774474a4b515ba32d3c7bea3337998f2cd7fe0c18b8c01f188136
C9214 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C9218 | sha | T5\cl1328_wf_origin\aux_29l\site_only\HANDOFF_WF_SITE_29L.md | 35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583
C9219 | sha | T5\cl1328_wf_origin\aux_29l_envelope\HANDOFF_WF01_ENVELOPE.md | 0f86f6fdac5abb669838958e11adfbb13480d7b2516844067750c35f4c54a870
C9224 | sha | T5\cl1329_keyan11\aux_30g\wf24\source_w24.py | a30b3559bc4541f063eff5905a0c4e1aa65492615cf7e10e0e4c38a00708bd28
C9225 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\source_w24.txt | 89fadfe6b9cb2fb9b00739b6dba1eb37a90d5ae3a53904cedbacd52ed1dfe3bf
C9226 | sha | T5\cl1329_keyan11\aux_30g\wf24\print_ids_w24.py | 1fabdaf8e09fd4c6f7babe09d73590b536051b058930f84256c97fb2aa386347
C9227 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\print_ids_w24.txt | 014dead82090907d9bbec05c76548f0e36d7f4b62a1c0b2b9036e1d566d87d94
C9228 | sha | T5\cl1329_keyan11\aux_30g\wf24\ids_w24.diff | 17f2987c5ddbf1bf752f063a502ff9c35c4e2ceaf64ca9619381829a6ff54b21
C9229 | sha | T5\cl1329_keyan11\aux_30g\wf24\ids_w24.py | 05e5810966fcf062891d1cb654849a87c2a035de80da01e0156ae17d77da5140
C9230 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\ids_w24.txt | bacb0d7e635e77b5045c918083e39f8683aa0ef498dd8097ef1679124bafc981
C9231 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\custody_i.py | 771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6
C9233 | sha | T5\cl1328_wf_origin\aux_29l\site_only\CLAIMS_HANDOFF_WF_SITE_29L.txt | 91403f6297db2c73a24db568b84564b339c0c299cab93ec78b2bae313f158bf3
C9234 | sha | T5\cl1328_wf_origin\aux_29l_envelope\CLAIMS_HANDOFF_WF01_ENVELOPE.txt | 9f754509990ced608c83b77823baca82f62b0921fc8cd2917a9f935f3bdcaa1f
C9238 | sha | T5\cl1329_keyan11\aux_30g\wf24\loans_w24.py | 539ff2f59efa3bebad85b43e37e4ad99877e093fb2e76c104b1bef2b5f6a9389
C9239 | sha | T5\cl1329_keyan11\aux_30g\wf24\loans_pre.diff | bfd2f13c2abe4635b2036aa0b5e080fc0e00feda5900e3feb09ba2e494822eb9
C9240 | sha | T5\cl1329_keyan11\aux_30g\wf24\loans_w24b.py | dedf44b7bcb07f0c15961f2836fc1c54d1137b58fb7111244ae7c72d0f4ee3e2
C9241 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\loans_w24b.txt | 17049d9da1c05d24165266ba10020f277d4c9d32ad57ad8a6ad1e7e0013fd4c5
C9242 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\a24_live\AUTHORITY_AB_A24_30G_FORMAT.md | d7d86a416e83b30ee883f8a4df95947a9477dadd5460634fad142f70a49f70b4
C9243 | sha | T5\cl1329_keyan11\aux_30g\wf24\axis_format24.py | e26d76daa925f529295488d72eb9b6bde08ebdefe8800bd63daac82831b395b8
C9244 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\axis_format24.txt | 42618eb544c0089a2e6e1054b495c5b6a7f5aa4a42b9887fc08b195b11e0d666
C9245 | sha | T5\cl1328_wf_origin\aux_29l\site_only\records\writer_l.txt | e143bfa6eea79d4ec97e5ce238e1b930ebc7b367ee705a3d79b1a8e64f1014b7
C9246 | sha | T5\cl1328_wf_origin\aux_29l\site_only\records\trace_l.txt | 39bd940436474024c08fde4a19bd7271783bef7a87ab29757a8affc4604c25a8
C9247 | sha | T5\cl1328_wf_origin\aux_29l\site_only\records\pointer_l.txt | 94dfada86f4b3b3db264edfabf8fcf4e15ea52ad7ea8abb2c4d570ce35e24209
C9248 | sha | T5\cl1329_keyan11\aux_30g\wf24\holders_w24.py | cbe76d5fa8fa89ee004c4b6db6eea77c1b8bb39346b76da16f0d39558aa05157
C9249 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\holders_w24.txt | f1585490e11a5e4fd48c91728fa5061d5d2f75157f5c5c155625aead99a83624
C9250 | sha | T5\cl1329_keyan11\aux_30g\wf24\gate_w24.py | 1b84771941c55b53f08ba142e2917b3206a379d461bbad6bb67305ad1b5250ee
C9251 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\session_w24.json | ffc983c7a91dab649f9745305315b20e3c471f483a58df6e4c4538c914ffa981
C9252 | sha | T5\cl1329_keyan11\aux_30g\wf24\audit_w24.py | 97379d2696b020eb6d564fbe37fec2754fbc6844f631f515cace177d2c042241
C9253 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\audit_w24.txt | c5093a3a113a3b123ef12fbc3054e526664b7eae7a64d9b442282285d53b9135
C9254 | sha | T5\cl1329_keyan11\aux_30g\wf24\records\premises_w24.tsv | 1cb46186e3a8b0060ce4ad6a77ead8ff32cd071c5212471c7fe9465a8b221e2c
```
