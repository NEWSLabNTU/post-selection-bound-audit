# 28H · A04 Wayformer WOMD 原场景与槽外候选适配 [C1][C14]

Tier 1 - 路由错位会改变覆盖口径。本次用虚构字段核原序、完整对象池和资格接口，实物对应仍由原域独立核实 [C1][C6][C14]。
Action: none

## 0　接令与前件 [C1][C2][C3][C16][C17]

按第 07 版两技能和核对纪律 v4 全文办理。派发第 5、11、18 行与原答第 9 行均限已批工程。已核本单、前两次核收、本岗 28D、共用 28D、距离续件和 28E 共七组文件摘要、填后对应和末行 PASS。原手例已核共用分支，原岗上次只交字段约定。此次只补本模型接口，没有重做计数和距离，未发现与派发理由冲突的原证 [C1][C2][C3][C4][C5][C6][C7][C8][C9][C10][C11][C12][C13][C14][C15][C16][C17][C28]。

## 1　共用端可接的入口 [C8][C10][C12][C14][C18][C21]

wf_a04_28h.py 第 123–157 行 adapt(evidence, frames, options) 返回 c、history、menus 三个内存对象。与共用侧使用同一个 history_d1 模块实例及其 Contract、Ref、Window、Menu 类型，禁止同名另造类型代交。输入只含自造的 paper- 键和已分离的历史字段。本次未接真实加载器 [C1][C18][C21][C22]。

1. Evidence 给独立批次和全窗原名单，两个 Stream 分别带同一来源的虚构历史及动作投影。用 recording_id 对应场景，按 UTF-8 原序核，不按 window_id 重排。还比对 anchor_us、center_id、window_id，要求自车在第 0 槽，拒绝错位或跨批。共用键取场景名，WOMD 不另传录制和车日字段 [C6][C14][C18][C21]。
2. 第 40–94 行将 S0 占用槽和槽外候选按各自原身份核齐，再按独立的截断前非自车名单恢复 others。记录窗内原 21 帧和共同有效性所需的每条轨迹掩码，无效帧传 None。保留只在锚前出现的对象。假定输入已投影为同一锚坐标的自车位置和航向、对象位置及独立锚速，不从历史弦速补缺。时轴依共用 history_d1.py 第 102–105 行原口径核 [C10][C14][C18][C21]。
3. 第 97–120 行 Options 接独立的 R 投影，含动作种类、换出槽、候选号与两端对象。先核物理对应和原槽外循环、候选内循环的次序，再核声明完整时的覆盖。只有完整非空才交可换，完整空列才交不可换。缺证传 legal=None，原资格未知。已提供的冲突键即使不完整也拒绝。不用对象总数、自报空列或其他模型动作代证 [C6][C14][C18][C21]。

## 2　验收范围与实退 [C21][C22][C23][C24][C26]

计划及程序先锁定，首跑退出 0。计划、新适配、验收和共用 history_d1 前后摘要一致。accept28h.py 第 29–93 行的四窗均为手例。原输出第 1–20 行核对三路原序、同一类型、自车、原掩码、缺速、未截断名单、槽内与候选归属及所有物理对。两窗同样大小的全池分别给已核完整和未核短列。另两窗给已核空列与未核空列。共用 eligibility 按输入次序返回可换、不可换、未知、未知。没有调用 measures、距离、汇总或增量统计 [C18][C21][C22][C23][C24][C26]。

## 3　报缺和拒收 [C21][C22][C23][C24]

原输出第 21–25 行分别缺原序、全体支持、纯历史、完整对象池、时轴五份前提，均按项报 MissingEvidence。第 26–41 行其余 16 项单错依次覆盖模型、批次、子集冒充全窗、场景顺序、同数错位、锚点、自车位、时间、历史长度、名单身份、槽外缺失与错序、实际换入对象、动作次序、完整声明漏项和把未核短列提升为完整。第 42 行 PASS。无意外拒绝或重试 [C22][C23][C24][C26]。

## 4　实际接续仍需的证据 [C4][C6][C14][C19][C20]

原岗须在另获准的原域内核同批 P5X 与评测全窗原序、原时间轴及有效位、独立锚速与缺失、锚坐标与单位、完整候选及真实合法菜单。原单精度时戳不自行改写成标准轴。若原许可不覆盖整片解码，需获准且独立认证的纯历史投影。纸样的前提位不验签，不证明上游无混存或实件一致 [C1][C6][C14][C21]。

共用端后续若获准，接同一 c、history、menus，按 summary_d1.py 第 57–78 行生成原口径 base，再按 counts_e.py 第 26–52 行用同批原内存接 increment。已收的同口径结果优先复用。表一的边际不能代替同批、同池与原序。此处只说明接线，未验共用端新选取程序、旧表、历史实件及任何实际许可。保留旧停点 [C1][C4][C6][C12][C19][C20]。

## 5　前提底单与扫描 [C16][C25][C26][C27][C28]

本轮 Codex 记录按 A04 专属调用 1–7 归档，列明前提节次与工具。两技能与 v4 全文同轮共用，另按同版字节核。前缀按长度复原，写入正文由记录指向的原字节还原。外层原输出与实退保留。扫描脚本摘要在运行前后相符。7 条调用均退 0，所列破坏性和现场命令模式无命中。exec 限固定的共用接口和新适配。未扫描解释器、依赖内部与其他分工。尾部手工补列底单、外层输出、审计脚本及输出、本交接和相邻文证的新建与 v6、handover_digest 核验。没有应到未到的本机件。未接站、未接实物或研究结果、未改历史 [C1][C16][C17][C22][C25][C26][C27][C28]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C3 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_resume_28h.json | 29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C5 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt | c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36
C6 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C7 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt | d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4
C8 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C9 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C10 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C11 | sha | T5\cl1329_keyan11\range_a04_28d_distance\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt | 3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e
C12 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C13 | sha | T5\cl1329_keyan11\range_a04_28e\CLAIMS_HANDOFF_COUNTS_28E.txt | ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114
C14 | sha | T5\cl1328_wf_origin\range_a04_28d\HANDOFF_A04_WF_WOMD_28D.md | 936bec2dae11808920258032e6c9b79752d3ead1351031a1225450bee7c1490d
C15 | sha | T5\cl1328_wf_origin\range_a04_28d\CLAIMS_HANDOFF_A04_WF_WOMD_28D.txt | 387fa5d29980d7c243b32b05b37b7c272197abc863d64752bb66f1b8a47570cd
C16 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C17 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C18 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C19 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C20 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C21 | sha | T5\cl1328_wf_origin\range_a04_28h\wf_a04_28h.py | 4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526
C22 | sha | T5\cl1328_wf_origin\range_a04_28h\accept28h.py | da44434bceb6edf618bf531edf022725c51395e538206dc11b6982a262f151db
C23 | sha | T5\cl1328_wf_origin\range_a04_28h\PLAN_A04_WF_28H.md | 2d78c2f53b225ff085f84eb2d07dea6c193f86f17345e5e18de0fcc996f73d28
C24 | sha | T5\cl1328_wf_origin\range_a04_28h\records\accept28h.txt | 65c8d9533348d0019125effb3decfeac498d4f65f5245446f9e3d90d48baf11e
C25 | sha | T5\cl1328_wf_origin\range_a04_28h\records\commands.json | 5eef2d6998f8c96791713f38d9143e95a25e25162b670251c00f862f41ed4183
C26 | sha | T5\cl1328_wf_origin\range_a04_28h\records\outer.txt | 2b8909b32503f49f2f37e4ae5348f683beb7d2a5da1343d2e44b9252d0299c9f
C27 | sha | T5\cl1328_wf_origin\range_a04_28h\audit28h.py | b87522250b4f17b054569e1bb21932a32e4ad7324ae415045fc3f8326f9b756b
C28 | sha | T5\cl1328_wf_origin\range_a04_28h\records\audit28h.txt | a1d10cd5ac1c933869426684ec6bce69864c425e6a988bddbc2dad31d586a048
```
