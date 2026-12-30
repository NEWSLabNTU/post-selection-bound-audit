# 29L　Wayformer WOMD 单格同次投影 [C5200][C5201]
Tier 1 - 同形错列会改变比较对象。用原行物理位置、原键、原门和原抽核对，缺列只留相应项 [C5100][C5123][C5200]。
Action: none

主线优先。本次仅交本机增量，未占现场时段、启动任务、改主线或取真实材料。辅助格接点为 [wf_once_l.py](wf_once_l.py) 第 26、131 行。可在既有同批授权行内取 b7 第四项作原生菜单事后上界。未证明实际该批已供此列。无此列不为比值增开一次流，速度停点保留 [C3800][C5114][C5200][C5203][C5211]。

## 0　第零步与限界 [C27][C1800][C5200][C5201]

派单和相邻回执填后摘要一致，末行通过。沿用第 07 版 research-core 与 research-analysis、核对纪律 v4 全文，版本见原扫描第 28–31 行。只接第 2 项本人格及其共用条款。第 1 项的整格外端和其他模型不在本件。仅用普通程序和虚构内存例，不碰实物、既有任务或旧拒件，不续查旧行政单 [C27][C1800][C5112][C5114][C5200][C5201][C5202][C5211]。

本人要求按格并行，原令准同批且不得为比值另读。29C 第 6–8 行区分已有行列和旧投影输出。28K 第 60–61 行没有 H，旧乙第 490–492 行和 28G 第 179 行均能定位 H。两者相容。原 28K 交接描述的是当时的权限，本轮只接新用途的软件，未把旧批准次数拿来使用。未见本岗适用理由与上述原据冲突 [C3800][C5100][C5114][C5117][C5119][C5123][C5126][C5127][C5200]。

## 1　同批可证列与用途 [C5123][C5124][C5126][C5127]

下列下标从零计。旧乙第 451–475、484–505 行，28G 第 163–181 行和 28K 第 47–53、84–92 行给出同一位置与口径。只核普通源，从未调用两个旧读端 [C5123][C5124][C5126][C5127][C5211]。

| 位置 | 同批取法和限制 | 依据 |
|---|---|---|
| z[11] 的 b7[i][0]、[1] | 原窗键和外侧长度 L。可换为 L ≥ 1。按已有物理行键对应到独立原序，不能用遍历次序造原序。旧折按键确定，本适配不新增折列。 | [C5117][C5119][C5124][C5126][C5127][C5203] |
| 同行 b7[i][3] | **H_native_mm**。原生首行相对合法替换中最佳者的改善，保留不换即零的选项。原 28G 第 177–179 行、旧乙第 193–199、490–492 行已写明比较方向[C5126][C5127]。仅取已有标量，绝不取第 2 位的原生误差或另开动作误差去计算。 | [C5100][C5121][C5203] |
| z[10] 的 arms[i,2]、[i,12] | S 与 N6 对同一校准的毫米增量。A25 对 N6 用全窗，两者的增量非零都只标代理。A27 仍是这两个代理，CG 无逐窗出手位时率缺。 | [C1714][C5124][C5125][C5127][C5203] |
| arms[i,1] 与 z[3] 中 duals[0][i,0] | 分别为 CG(F0) 增量与基线 B。A27 依原顺序先加 B 还原总量，原函数再减 B。比值直接用同基准的 S 与 CG 增量。 | [C5121][C5124][C5125][C5126][C5127][C5203] |
| 原已持 nR | 只接合法替换数，核与资格及原物理菜单一致。28G 第 46–52、172–176 行要求有外侧对象时满 31 槽[C5126]。31×L 仅作核验，不补生成 nR。A27 用原合法替换数分层，不接速度。 | [C1641][C5119][C5124][C5125][C5203] |

比值限定可换窗，包括两臂未动或 H 为零的窗。沿原过门颗先在窗内等权合并，再求 S 减 CG(F0) 的均值与 H 均值之比。每个原抽保留位置和重复次数并重取该支持，分母非正不出该比值。调用原 ratio29 第 49–66 行，沿原区间及无效抽处置。没有用比值均值、双开子集或新抽代替 [C3800][C5100][C5121][C1641][C5203]。

## 2　接共用岗的最小调用 [C5117][C5121][C5123][C5203]

与原 one_pass_k、cell_k、cells_j、reuse_j、aux_i、aux_i_key 和 ratio29 同一受托进程加载。使用原独立核定的 Scope 和 Source，两端 Bound 分别带原批版本、模型、键序、三颗顺序与原门、抽号和同序重复位置。程序只比较来件，不能自证原资格、物理绑定和用途。下列是域内函数接口，不是站点命令 [C1641][C1714][C1939][C5117][C5121][C5123][C5124][C5125][C5203][C5204]。

- 在原 `source.take(fields)` 回调内每颗给出 `(seed, passed, indexed(fields, keys, b7, arms, dual0=dual0, counts=counts))`。keys 为同一原视图已经核定的物理行键，允许与统计轴排列不同。b7 沿用原行迭代器，arms 保留原 18 列寻址。dual0 保留原 8 列寻址，仅需首列。counts 是原按键计数。只提供已请求位置的可索引视图即可。缺少物理对应依据不得从投影本身倒推身份或另取身份表 [C5117][C5119][C5123][C5124][C5126][C5203]。
- 合并调用 `reduce_wf(scope, source, ('A25','A27'), ratio=True)`。额外用途显式列为 `ratio`，额外字段名为 `b7[3]`，其余字段严格沿用 28K。默认不请求比值。一次取并集，按颗消费一次，只将允许的小投影交旧 assemble。上界仍在原行时即随同取出，原比值函数使用同一批同键的增量、H 和资格，函数仅返回分项汇总或缺项 [C5121][C5123][C5124][C5203]。
- H 没有或不在列权限内就不请求，原两项继续。缺 nR 或 B 只挡 A27，A25 若能做仍可同取已准比值。没有可做主项时不会单为比值取流。已声明有列但实际矛盾、错门、错抽、错键、错资格或错列直接拒绝，不用缺项降级掩盖。A26、A24、速度、原误差、轨迹、标签和混存一概不接 [C5100][C5123][C5200][C5203][C5206]。

## 3　计划与首次输出 [C5204][C5205][C5206][C5207]

[验收计划](PLAN_L.txt) 含预先写定的验收脚本摘要、原据、手算和单改反例。计划先记录摘要，再按原字节核验。[首次原输出](records/verify_l.txt) 末行 73 项匹配，含八模块前后核对。外退 0。只跑本次增量，小例用虚构顺序、三颗含一颗不过门、关窗与零上界可换窗。完整例一次请求，带原比值函数；缺 H 后原两项不变，缺计数仍接 A25 与比值。只有 A27 且无计数时零请求 [C5203][C5204][C5205][C5206][C5207]。

原输出第 42–65 行为预定反例。未授权用途与错抽在取流前拒绝。错门、同形错键、计数资格矛盾、同资格错计数、同一表中错 H 地址和错 S 地址均拒绝且无输出。检出的是地址及绑定冲突，若上游把错误字节贴上正确地址，本接口无法仅凭值鉴别。真实解码与原批成员、原轴、字段存续及权限仍须原端同批核准。比值仅限原行已有 H。无逐窗输出、出域许可或实跑结论 [C5117][C5126][C5200][C5203][C5204][C5206]。

## 4　前提与命令扫描 [C1800][C5208][C5209][C5210][C5211][C5212]

[前提表](records/refs_l.json) 逐件标明用途和节号。两技能及第 07 版核对见原扫描第 30–31 行。已绑定程序按设计加载点名依赖，仅 28I、28J、28K、比值函数和本件，旧乙及 28G 只看普通源码。没有提出“应有却不存在”的实物判断 [C27][C1800][C5117][C5204][C5209][C5211]。

本岗 Codex [原命令底单](records/calls_l.json) 覆盖 282–297，首条未引用的旧路径常量按长度遮蔽，独占写入正文按同名件还原。[扫描原输出](records/audit_l.txt) 第 135–155 行列实调、静态源码调用与局限。未覆盖系统及 NumPy 内部、副作用或未调用旧程序。298–304 为底单、前提、审计脚本和外退新件的独占写入、一次审计及两次定点读回。其后只写交接、过文证门并核回执。无站点命令或 SSH 记录，原软件及停点均保留 [C5207][C5208][C5209][C5210][C5211][C5212]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C5100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C5112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_ONCE_BY_KEEPER_29B.md | 54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647
C5114 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C5117 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\HANDOFF_ONE_PASS_K.md | 174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483
C5119 | sha | T5\cl1329_keyan11\aux_nd_28k\HANDOFF_AUX_K.md | bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec
C5121 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ratio_29b\ratio29.py | 35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a
C5123 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C5124 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C5125 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C5126 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C5127 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C5200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C5201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1939 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C5202 | sha | T5\cl1328_wf_origin\aux_29l\SCOPE_L.txt | 68cc6f605a26273fe682436ba5f73f9bd3d988208f869c434be47f78aff26852
C5203 | sha | T5\cl1328_wf_origin\aux_29l\wf_once_l.py | e613749194dc5a05701ab7c0a91db36d52d5e2f267c4ede9a1dcddcb4dac10a2
C5204 | sha | T5\cl1328_wf_origin\aux_29l\verify_l.py | 21a3452e65fe897b6533ab4737f15141680770d95be6dda1a745cf72bbe7bdf5
C5205 | sha | T5\cl1328_wf_origin\aux_29l\PLAN_L.txt | 1b1ffbc158ac0613ea4bca0e344114ad95ab50537b6c147a229eb2eb78ea059c
C5206 | sha | T5\cl1328_wf_origin\aux_29l\records\verify_l.txt | 714d619fb4d14772fb8514bf9498d976ee6f912600a0e3c3af6b000f410c8831
C5207 | sha | T5\cl1328_wf_origin\aux_29l\records\outer_verify_l.txt | 0db8e6ee3c44d3344b60d3836af49118cdb039cf5f0186325cd1eaaf3381a8fb
C5208 | sha | T5\cl1328_wf_origin\aux_29l\records\calls_l.json | c78d94ba1179e1b8e0b5fcdae08b64e4118db9249fa21440cd11d879918615e6
C5209 | sha | T5\cl1328_wf_origin\aux_29l\records\refs_l.json | 3de5bfdca00af4fefdbf98b017c941bc99a53a441a898dd69f4aed32249ae994
C5210 | sha | T5\cl1328_wf_origin\aux_29l\audit_l.py | 0937029987be4061d05d482826505cd22fb3cecabf9b4314095a6a7b544e9858
C5211 | sha | T5\cl1328_wf_origin\aux_29l\records\audit_l.txt | 0791a27a69847b85d4871b61f05d57356aeb08e2f19737b5f159d0ee411fec2a
C5212 | sha | T5\cl1328_wf_origin\aux_29l\records\outer_audit_l.txt | f5bc65cf1f73ad9b19cc8b037dd46236031185730222f2e605cf7f2a17f15f5e
```
