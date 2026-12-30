# 28H · Wayformer WOMD W05 三颗符号消费入口 [C1]

Tier 1 - 批次归错会把动作交给错误的方法。本次已在虚构记录上核新增路由，真实分读与同源验收仍未办理 [C1][C3][C6][C16]。
Action: none

## 0　接令、复用与限制 [C1][C2][C3][C12][C13]

原令第 5、7、11 行、相邻回执、负责人原答第 9 行及两份前单、两份交接按填后摘要和回执末行核符。第 07 版两技能及纪律 v4 全文已核。本岗仅做 W05。前单接收的是虚构键单件索引，仍缺三颗整套接入和实物认证。AW2 只有固定四例，原索引每次只接一件，无材料与派发理由相冲突。沿用两件原程序，未重跑既有验收，不接其他岗 [C1][C2][C3][C4][C5][C6][C7][C8][C9][C10][C11][C12][C13][C14][C15][C25]。

## 1　接点和新增差异 [C8][C10][C14][C15][C18]

symbolic_w05.py 第 37–85、87–118 行提供 SymbolConsumer().consume(full, deliveries, aw2, index)。full 为独立给出的虚构有序窗，deliveries 为三组交错的 Delivery 元组。每件目的位为纸样种子、方法、方法内档号及文字幅度。原件头按此比对，动作索引仍交原 window_index.paper_index。新增部分先核覆盖，再把原索引位置同批声明和每个符号自带的来源、键逐项相认，全部通过后才调消费方法 [C14][C15][C18][C19]。

出口为 Seed、Part、Visit、Call 四层。原窗序号与件内行号分列。N1、N1b 空候选保留 Visit 且不产生调用，N2 保留带扰动的 S0 和适用的删除。N1 交 Single，含单槽及重复号。N1b 交 Joint，含联合移动组。N2 交 Menu，含物理五项，方向索引独立留在 Visit。只有符号和位置，没有轨迹、真值、评分或出域接口。纸样整套齐备和消费顺序只用于本次验收 [C1][C8][C10][C17][C18]。

## 2　预定手例和首跑 [C19][C20][C21][C23]

先定入口、验收器、独立手表和摘要。accept28h.py 第 31–119 行按五窗手表给出批界和动作反解，第 120–187 行记录三个方法的实调轨迹，对照每个出口和位置。旧源码、入口、验收与计划前后摘要相同。首跑退出 0，原输出第 1–35、53 行核符 [C14][C15][C18][C19][C20][C21][C23]。

三颗各收 N1 四档、N1b 四档、N2 两档，共 30 件。每颗依次为 12、12、14 次非空批调用，1240、1240、760 个符号出口。总调用 114 次。原号 0、2、4 在前两类留空窗，原号 1、3 的动作跨批仍按原窗位置，N2 五窗全留。这里的数量仅指手例 [C19][C20][C21]。

## 3　反例与首拒 [C19][C20][C21]

原输出第 36–47 行为 12 个预定输入反例，包括三颗分别缺档、重复、件头串颗、压紧原号、同幅错方法、错批、尾批缺失、末值缺失、同位置串颗和同数错动作。各在首调前按原定原因拒绝，调用均为零。第 48–52 行另有五个对既有正例输出或实调记录的单处改动，由独立核对识别。未发生意外拒绝、修改预期或重试 [C19][C20][C21][C23]。

## 4　正式分读和实物仍缺什么 [C6][C8][C10][C16][C17]

- SIGN_WF_TRAIN_CL1304_r2 第 29 行将无噪声主读与后两次分开。N1、N1b 的 0.1 和 N2 两档在一段，其余 N1、N1b 在另一段仍是建议。须按本模型写定具体分组、各段方法、可写结论与必要的最小跨次留存，逐次核 P/T/U/K、R/V、构造与封存及独立授权。不得从本次调用顺序推定读次或用先前结果改后段 [C1][C10][C16]。
- 原岗仍须在获准范围内独立认证每颗十件、零幅前置、原权重和正式来源、缓存及代码、版本、完整有序窗与原输入、槽与候选、动作表、每窗有序键、存储形态和批界。单份总索引不能证明这些关系。正幅首颗的独立幅度、键及位移核验，构造与伪真值通过同一评分路径的证据均未由本次符号例取得。旧停点保留，不据此启动任何读取 [C3][C6][C8][C10][C17]。

## 5　前提和扫描 [C12][C22][C23][C24][C25]

底单来自本轮 Codex 的 W05 调用 1–8，按节号标明前提、工具和背景。前缀按长度还原，写件正文以本稿所列源码和计划原字节还原。首跑外层输出另存，扫描脚本和计划各在调用前已取摘要，执行后不变。8 条命令均退出 0。列明的破坏及现场命令无命中，脚本的 exec 只加载三个已核普通程序。没有应到未到的本机文件。未扫描解释器内部、旧依赖内部和其他分工。手工补列其后仅新建底单、外层输出、扫描程序及输出、本交接和相邻文证，并按 v6 和 handover_digest 核验。没有接站、读实物或改旧件 [C1][C12][C13][C18][C19][C20][C21][C22][C23][C24][C25]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PC_28H.md | 12ccc770847bee68cf10895cfe640ada4fecc2ac04e910269b4cac6ec7c8cfd8
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PC_28H.txt | 186d65453aee160b752511c2b787a3ba45935c217cf03042b8292561d53b15f4
C3 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_resume_28h.json | 29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_W05_W10_NEXT_PC_28.md | 2c52e9d9a30e89fe38466d992c237f5b2a5d2411876b7a057f3e11a709510a94
C5 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_W05_W10_NEXT_PC_28.txt | d670527f4b529c6d3843638579bed73502bbbb9229974ed48ad6898ca3243595
C6 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.md | 2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e
C7 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.txt | 19c31ecf9b932a93f9d22aa526828b3e520fab196d71b10a20b14f890e1ba7d6
C8 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\HANDOFF_AW2_W05_PC28.md | cc8b0fd6801ef6e1f660d9f2211bcd6b8c0ff067b0a24b532ebd2d8a25e1d02e
C9 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\CLAIMS_HANDOFF_AW2_W05_PC28.txt | 30d3cbfa4a78f32c6792ce6be1dfa39139e3f5c0e8780da3536f9ac3aa0c43e3
C10 | sha | T5\cl1328_wf_origin\aux_w05_index28\HANDOFF_W05_INDEX_PC28.md | f2507b5e8c043ce71461ef60fab276c9a6a9dda49529dcd13303514b2df0a49c
C11 | sha | T5\cl1328_wf_origin\aux_w05_index28\CLAIMS_HANDOFF_W05_INDEX_PC28.txt | a34443874fcb2eb48c6a9f411e14e4cbcecea54be722fa2a5c4d82e55c28c75f
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C14 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\aw2_keys.py | d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca
C15 | sha | T5\cl1328_wf_origin\aux_w05_index28\window_index.py | e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a
C16 | sha | T5\cl1304_keyan10_execution\wayformer\SIGN_WF_TRAIN_CL1304_r2.md | 10d8ffe1548f24f7c3cbe124261565ce49fab0a919edf5bffcf1bb33f152fc32
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C18 | sha | T5\cl1328_wf_origin\aux_W05_28h\symbolic_w05.py | 7b8e5b4a62cda53dd27e8445420e6a1fe927aafddb2b0df95cf7a4b74d296e3e
C19 | sha | T5\cl1328_wf_origin\aux_W05_28h\accept28h.py | 18e4bdde874090e2369fd779262b729d159a441c1f580bbef84b40573dab5b92
C20 | sha | T5\cl1328_wf_origin\aux_W05_28h\PLAN_W05_28H.md | 994cb52167b8cd29da20efbdcc4afa332c5d4e42dbda4c4bb839e21dfb21dcc7
C21 | sha | T5\cl1328_wf_origin\aux_W05_28h\records\accept28h.txt | 7f56f9b8c8cec95f27debb79c24d67ad3eba761a36284717627349d9742f3580
C22 | sha | T5\cl1328_wf_origin\aux_W05_28h\records\commands.json | cc20edb91713e4a349ee12d08faa554bcbb8bfbf9106f9906dc83d95d4fdac4e
C23 | sha | T5\cl1328_wf_origin\aux_W05_28h\records\outer.txt | a5a031fecc7f4933a4d4a0454fdf9d376c613f025212cc88bee3d42a29f7fb50
C24 | sha | T5\cl1328_wf_origin\aux_W05_28h\audit28h.py | 38eb16cf5194b5099056c17be475cb3a2c6e76231efd718d56a28eff6e24374f
C25 | sha | T5\cl1328_wf_origin\aux_W05_28h\records\audit28h.txt | c09374a89ae198bd22947e398d94ceaeacb2f2d4e4dd0a94f85028dec04e8c94
```
