# A04 范围表与四项模拟诊断　28D 核收 [C13][C572][C628]

Tier 1 - 按原批准分开核收程序、各格身份与真实汇总。错用窗序、距离参照或资格集合会改变分母。采用第 07 版 research-core、research-analysis 和核对纪律 v4 [C13][C27][C574][C1800]。
Action: none
台北 2026-12-28 12:53。已更新[五模型辅助实验总表](AUX_BOARD_20261228_r5.html)。在“本轮更新”筛选 A04、P12。六岗本机交接已收。A04 的真实范围表待各格历史来源与身份核齐，P12 的四个描述项只随各格另获准的原域模拟。没有把本机通过计入实测完成数 [C572][C574][C625][C627][C636][C638]。

## 一　确认与分工 [C13][C572][C574][C628]

第零步核原答、旧便条、前单及相邻回执。12 月 24 日便条只沿用历史指标，按新答限定 WOMD 和 nuPlan 开发，留出排除。12:35 形成[派发](DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md)。核六岗上一轮已结束、本次不同岗的回执、各岗最终交接与派发摘要，未发现重复委托。仅使用本机普通程序、文证和自造输入 [C13][C570][C571][C572][C574][C575][C579][C583][C584][C625][C626][C627]。

**距离口径变动。** 我给共用岗说明 CL162 的固定原点时，未把这条限定到 nuPlan 开发。初版也将固定原点用于 WOMD。另三岗指出，移动自车或对象提前消失时，固定原点距离与同帧车距会不同。按负责人指定，已在主线总表（二）取得明确解释，12:46 交科研（11）[续单 01](DISPATCH_A04_DISTANCE_28D_01.md)。首版保留，不据此放行 WOMD 距离 [C570][C576][C579][C585][C590][C608][C610][C628][C629][C630][C631]。

| 距离 | WOMD | nuPlan 开发 |
|---|---|---|
| 末距 | 锚点自车和对象同时有效，取两中心欧氏距离的最小值。不得回填提前消失对象 [C631] | 每个对象取最后有效位置到自车锚点固定原点的距离，再取各对象最小 [C576][C631] |
| 历史最近 | 含锚点，遍历双方同时有效的对象帧对，取同帧两中心距离最小值 [C631] | 各对象历史有效位置到同一原点的最小距离，再取各对象最小 [C576][C631] |

两项各自按窗判有效。无有效对象或帧对仍计总窗和本项缺失，不进本项分位与阈值占比的分母。分母零保留未定义。不可跨集直接比较距离或阈值占比。对象不含自车，距离定义不改变用于排序的原对象池 [C570][C572][C631]。

## 二　共用程序的验收边界 [C600][C601][C614][C615]

先固化历史时间、有效位、锚速、单位、差分和并列规则。相邻有效段用弦长与时间得到段速，纵向用段速差与中点间隔，角差环绕后求每秒变化，侧向取同段速率乘该变化的绝对峰值。缺帧不跨接。锚速由原独立列给出。曲线上的段速仅为弦速近似，不能替换锚速 [C585][C600][C602][C614]。

[原合成输出](../../cl1329_keyan11/range_a04_28d/records/run28d.txt)中三组核对为 19、16、30 条，子程序和入口均退出 0。我按脚本原摘要和前后绑定核了三组条数、直线与圆周手例、缺口、对象数边界、资格三态、严格近静止、记录与车日并列覆盖、错序和汇总拒收等选项。合成手例包含相同对象数却资格不同的两窗。详细见[独立核对输出](records/finish_check_28d.txt)，未重跑原试验 [C600][C601][C602][C603][C604][C605][C606][C607][C614][C615][C626][C627]。

**续单两项均收。** [新计划](../../cl1329_keyan11/range_a04_28d_distance/PLAN_A04_DISTANCE_28D_01.md)用六个全新手例覆盖自车移动、对象早退、锚时另有对象、自车缺帧及无有效对等情况。12:49 原合成子程序与入口均退出 0。五个 WOMD 标识的非距离汇总与三个 nuPlan 开发标识的全部原汇总，扣除新增定义说明后分别与原程序同字节。我从新手例的位置和有效位独立核回两套手算值。合成 WOMD 末距有效三窗、历史最近有效四窗，空分母保持未定义。这里换模型名只核共用程序的两条分支。逐格适配仍待核，原 65 条未重跑 [C629][C630][C631][C650][C651][C652][C653][C654][C655][C656][C657][C658][C659][C660][C663][C664][C668][C669]。

范围按全窗、可换窗、严格低于 0.05 m/s 的全窗与其中可换窗分列。WOMD 用截断前非自车数 ≤14、15–31、>31 与资格交叉，nuPlan 开发用实际计数，不搬用预算界。保留原速度三档、各量有效数与缺失数、分位、固定格点、二维计数及开发集最高百分之一的记录与车日覆盖，同切点并列全纳。没有分层收益 [C570][C572][C585][C603][C614]。

**尚须原岗独立证明。** 程序可查对象名单与原序、候选归属及给定合法对，不能从一个自行声明的空列表证明合法对全集为空。完整非空才可换，完整为空才不可换，未核资格单列未知。全池或原序本身缺证则整格不接。未来帧手例只验证接口未使用另附的假未来帧，不能证明现场加载器未先开混存输入 [C574][C585][C602][C604][C614]。

## 三　八格可并行的接点 [C574][C625][C627]

下列是原岗在准入范围内须核的既有证明，无权接触的材料维持缺证。优先用同支持、同单位、同定义的现成汇总。当前未证有整格可直接交付的实表。相同窗数或排序后相同不足以并表，只有评测窗原序与历史定义一致才共享历史归约，实际合法替换仍逐模型核 [C570][C572][C574][C614][C625]。

| 分工 | 已定位 | 进入原域还缺什么 |
|---|---|---|
| AutoBot WOMD · 科研（11）与产品签收岗 | 旧尺子以场景接窗，核可换标志与外部候选数 [C614] | 产品成员、键编码、逐颗独立有序签收、专用历史与全池合法对 [C614][C615] |
| Wayformer WOMD · 原岗 | P5X 槽与候选，原替换动作按物理身份核。原始时间戳有单精度转换 [C590][C591][C592][C593][C594] | 核同窗、时间轴、完整候选与历史专用载入权。不可把单精度存储直接当成已核标准时间轴 [C585][C590][C602] |
| DenseTNT WOMD · 原保管岗 | 118 生产原序与 241 评测顺序分开，仅接正式 B [C610] | 经评测索引核有序签收、历史字段写出依据和合法菜单。原混存读取端不可用 [C610][C611] |
| NDPNet WOMD · 科研（11）与 T1 原岗 | 在槽非自车、槽外对象与实际替换动作 [C614] | 核出具与保管、正式版本、配置、原折与键序、原全池及独立纯历史来源。保留原停点 [C614][C615] |
| MTR WOMD · 原岗 | 由原名单区分原样、删除与合法替换。旧预检会开预测账 [C608] | 纯历史输入、评测窗同序、合法动作和槽外对象同帧坐标及有效位，或等义汇总。原速度单不重发 [C608][C609] |
| AutoBot nuPlan 开发 · 统筹接回 | 普通 CL162 特征入口核满槽与候选，另有开发源码核外部候选数和身份长度。只接可换窗的入口不能作全窗入口 [C576][C578][C580][C581][C582][C584][C614] | 由开发集原保管岗核全体原序、历史与锚速、记录与车日、候选及完整合法对。未证实物身份 [C584][C614][C615] |
| Wayformer nuPlan 开发 · 142 原岗 | 可定位历史速度、记录、车日与替换接口。加载后筛字段不足以证明源件隔离 [C596] | 核历史专用缓存、读取版本和权限、全窗有序签收及三颗候选身份 [C596][C597] |
| MTR nuPlan 开发 · 118 原岗 | 动作数调度、原清单顺序与特征表排序不同，须按原窗键映回 [C612] | 原评测清单签收、获准纯历史与合法候选、记录到车日的同源映射。构建入口不能作历史隔离依据 [C612][C613] |

## 四　只随另获准的原域演练 [C185][C187][C616][C617]

科研（11）已将[诊断清单](../../cl1329_keyan11/range_a04_28d/CONDITIONAL_REGISTER_28D.md)交入四格共用流程。AutoBot、Wayformer、DenseTNT、NDPNet 各自随原有独立批准执行，MTR WOMD 仍另案。仅登记，未新增模拟、训练、重抽、账本或真值读取 [C572][C574][C608][C614][C616][C617][C627]。

四种模拟各自按最低三层和其余七层分列，保留原排折、原先验结构和当次模拟生成的先验与示范。在实际可换窗上保留关窗与无供窗，先同景三颗等权，再按景归约。模仿均方误差相对猜零的降幅在猜零分母为零时未定义。恢复比先汇总戊和甲再相除，甲不正时仅恢复比未定义。另报丁＝J−V 和同权重 F−V，F 沿 V 的配方且不再过门。只作描述，不能扣真实偏差或改变九成正控 [C181][C183][C185][C187][C506][C520][C572][C584][C616]。

## 五　前提、工具和扫描 [C626][C637][C641][C661]

[总表程序核对](records/check_board_aux28_r5.txt)查了 83 行、五模型八格、岗位和各项筛选。与前版逐行比只改 A04 和 P12，前 71 项按原范围收 20 项，未结 51 项，后 12 行是主线跟踪。其他行沿用先前证据时间，不代表本次刷新了现场。筛选用离线脚本核过，不含浏览器视觉验收 [C550][C560][C561][C636][C637][C638]。

各原岗在各自交接列前提、命令和边界。MTR WOMD 在核定新目录前另建的第零步目录保留。DenseTNT 取文辅助命令的行号参数绑定出错，按 E 留原证并修正。科研（11）首轮命令扫描误把英文说明中的 SSH 名词当作命令，保留原始输出、诊断、原因与差异，对同一转录按 E 仅重扫一次，退出 0。没有重跑合成。Wayformer nuPlan 最终消息只附正文摘要和回执位置，我另核了回执绑定、填时正文和通过末行 [C590][C596][C597][C608][C610][C612][C614][C618][C619][C620][C621][C622][C625][C627]。

**本岗自用解析器。** 首次独核读静态语法树时把路径切片赋值当作普通变量，在取常量前报错。按 E 只打印原值诊断，诊断定位以更正记录的第 11 行为准。另名脚本只在取变量名之前判左侧类型，差异和原因已留，未改任何比较或原件。在同一批文件上复核一次退出 0，见[独核输出](records/review_distance_28d_e1.txt) [C653][C661][C662][C665][C666][C667][C668][C669][C670][C1800]。

**本轮底单。** [本机调用清单](records/scan_coord28d.jsonl)与[扫描输出](records/scan_coord28d.txt)覆盖本轮可见的 124 条命令和 18 条文件变更，扫描词无命中。唯一非零为上述本机解析首错。前提按各节来源及调用底单列，旧交接仅供背景与核重。扫描不含解释器内部及会话接口，派发、逐岗回执和科学答复另存。截点后补列底单、扫描本身、取时、本记录及相邻回执和本机计数账。无新站端命令或实物读取 [C572][C579][C625][C628][C631][C640][C641][C642][C660][C662][C669]。

**取代关系。** 本稿取代未交付的首稿。首轮文证仅因出现较新的 B 清单而拒绝，未生成该稿的通过回执。另查两份普通清单并用独立脚本打印原行。旧清单第 8 行登记了本次引用的开发特征程序且摘要相同，B 清单未列该文件名和对应摘要，不能以它替代原历史出处。两件并列，原定义、验收与分工不变。此段、两份清单的核对及本次新稿和文证调用均在扫描截点之后，无现场操作 [C576][C580][C645][C671][C672][C673][C674]。

SUPERSEDED-OK SHA256SUMS_CL162.txt 仅用于核开发特征程序的原始来源，B 清单另列且不含此程序 [C576][C580][C671][C674]。
SUPERSEDED-OK RECEIPT_RANGE_AND_DIAGNOSTICS_28D.md 只留原拒记录，本稿替代 [C645][C672]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主文与指定补件并用 [C185][C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md 补充 01 并用 [C186][C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 仅补充 02 第九版 [C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 本人与附页一并签定 [C181][C183][C188]。
SUPERSEDED-OK AUX_BOARD_20261228_r4.html 只作前版核对基准，采用本轮总表 [C550][C636]。
SUPERSEDED-OK audit28d.txt 仅留原命令扫描首错，取另版复核 [C618][C619]。
SUPERSEDED-OK review_distance_28d.py 仅留自用工具初稿，取另版 [C661][C668]。
SUPERSEDED-OK review_distance_28d.txt 仅留工具首错，取另版 [C662][C669]。
SUPERSEDED-OK history28d.py 只作初版手例及差异依据，现用续单版本 [C602][C650]。
SUPERSEDED-OK summary28d.py 只作初版手例及差异依据，现用续单版本 [C603][C651]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C186 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C188 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_r16_decisions_28.json | bc7068e34aa62d1fdfbd29c9e7fc2b2465c4d232e3100be91667532bed7aa41d
C506 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\PLAN_STUDENT_28C.md | 7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f
C520 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
C550 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r4.html | 9c211d94134b76a6a09445cd596739dc2bec52d710e46f2d5e332f4daeff3fa8
C560 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_STUDENT_AND_AUX_28C.md | a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73
C561 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_STUDENT_AND_AUX_28C.txt | dce92cbd1ce14d5d1cf8f38eef21a44ecb5a67e73b06d1ca71f3b05ef0ea67d2
C570 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C571 | sha | T5\cl_mainline_range_table_20261224\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt | dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C574 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C575 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C576 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C578 | sha | T5\cl1005_multi_object_autobot_dev\build_config.py | 567edbb50baadf8315f058686dc23cc2f5cb173a80b338b10e6c7ad9ce561ccc
C579 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/first_ack_28d.json | 3728d0dc18026dc2fab553890c69b2a5cd1ed7f0f5893dbf31ac49eb92cc5653
C580 | sha | T5\cl162_policy_pipeline_code\SHA256SUMS_CL162.txt | 8cbcfbb18db6c7634819e47d37f87256bd8e660d2a649ac7431986416e108f2d
C581 | sha | T5\cl259_direction_prior_selection_controls\code\cl240_run.py | 59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad
C582 | sha | T5\cl1005_multi_object_autobot_dev\code\cl240_run.py | 59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad
C583 | sha | T5\cl_mainline_coord_resume_20261226\takeover\route_check28d.py | 469c29254452f9b3f7e79a62fee80ccced686ea8608b33a83d45d759eaa22066
C584 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\route_check28d.txt | e7b8937eb1c2f44124a3ceabec9d7f2a838c2830d80deccd231412ca0bacc4fb
C585 | sha | T5\cl1329_keyan11\range_a04_28d\method28d.txt | dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e
C590 | sha | T5\cl1328_wf_origin\range_a04_28d\HANDOFF_A04_WF_WOMD_28D.md | 936bec2dae11808920258032e6c9b79752d3ead1351031a1225450bee7c1490d
C591 | sha | T5\cl1328_wf_origin\range_a04_28d\CLAIMS_HANDOFF_A04_WF_WOMD_28D.txt | 387fa5d29980d7c243b32b05b37b7c272197abc863d64752bb66f1b8a47570cd
C592 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r2\unitraj_copy\unitraj\datasets\base_dataset.py | c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
C593 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0
C594 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C596 | sha | T5\cl1331_wf_nuplan_142\range_a04_28d\NW_A04_DEV_28D.md | a6786d8d2c7f6bb06157af9fc6a8eb93b0fe04bc03b08682cfc81bebc0cc371c
C597 | sha | T5\cl1331_wf_nuplan_142\range_a04_28d\CLAIMS_NW_A04_DEV_28D.txt | 6868165e5d8d8eff8844b3df9b08bcd6f8f463ae10c07d3ba7da58c0b2708789
C600 | sha | T5\cl1329_keyan11\range_a04_28d\PLAN_A04_28D.md | a59861b6c0dc74882764f3611bf553c7ff5bcd73a7c9ea081907d9815877fdc5
C601 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_PLAN_A04_28D.txt | e959a50b47e667ac690195b94213aa5603cfe8ddb3f0cc15f1b846a4068df6fd
C602 | sha | T5\cl1329_keyan11\range_a04_28d\history28d.py | 03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04
C603 | sha | T5\cl1329_keyan11\range_a04_28d\summary28d.py | 06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59
C604 | sha | T5\cl1329_keyan11\range_a04_28d\verify28d.py | 357c703ffa2ec8ac4247c4313c613bbb7172231ee5ccb8c30646c1a36a66f0b1
C605 | sha | T5\cl1329_keyan11\range_a04_28d\run28d.py | 3316b1192aeb3f8693c61e42c3c001752c131f23ad308eb74f375a215d3f88f5
C606 | sha | T5\cl1329_keyan11\range_a04_28d\records\run28d.txt | 3c96d65f6c222d3858d4cb42ed96f6cf00ec53fc95bb6e9823e1efa79872c48a
C607 | sha | T5\cl1329_keyan11\range_a04_28d\records\gate_plan28d.txt | 245f82ee5caad5c83fab5eaaa6102c22488455e49b79173a28c872eec4758ccc
C608 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\HANDOFF_MTR_WOMD_A04_28D.md | de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9
C609 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\CLAIMS_HANDOFF_MTR_WOMD_A04_28D.txt | 142a84441f1671f3556959eea8dc42d8f690ad798b1f5e63c283d88ccf6c0c3e
C610 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\A04_DENSE_28D.md | f1cbd54bf12fa994e8191180198b8ed708ec1e2328994665f05a02e0094cd155
C611 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28d\CLAIMS_A04_DENSE_28D.txt | 31134d65d3825efd62f0f6b68e34d27dab3917db51081a5aaf24cb35e61973be
C612 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577
C613 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\CLAIMS_HANDOFF_NM_A04_28D.txt | a3b9052fd12fb93e278e7d049b87108ac01b8ddba951bd6b8b8164b7a0a1e078
C614 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C615 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C616 | sha | T5\cl1329_keyan11\range_a04_28d\CONDITIONAL_REGISTER_28D.md | 2af617c23992da218ebb11344f02f732b862c0cfe79ef5964b4b4f8306e8f819
C617 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_CONDITIONAL_REGISTER_28D.txt | b32b2efa9f7203ae065772d4def73a5f6adb2625ba133ffc0171b35fbeb90eeb
C618 | sha | T5\cl1329_keyan11\range_a04_28d\records\audit28d.txt | fbab442089848ce458a9a3264b0e3d138dd6c59ed3665e810118c96e588b5af3
C619 | sha | T5\cl1329_keyan11\range_a04_28d\records\audit28d_e1.txt | e5cb330c1c12db9f7010561e14641904144098bb3b682b93b31d4773b6dfaa48
C620 | sha | T5\cl1329_keyan11\range_a04_28d\records\reason28d.txt | 75706eec2500792d7121e978976dfd152e9ae54d80e3ea5f3fd44faf8f4d9b9a
C621 | sha | T5\cl1329_keyan11\range_a04_28d\records\audit28d_e1.diff | 38874dacfef10227529bca6f7813dda80669362632e1a98083533dd3c328f6b1
C622 | sha | T5\cl1329_keyan11\range_a04_28d\records\raw28d.txt | 6593e1647a5b0bf10fc214ade439064c760361d451e8e3cd397244f4c053bad2
C625 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/completion_28d.json | e7542b6e2b1a44534d4e87fa4ec21a80103f3c7353b0a4ee426cab01583918e8
C626 | sha | T5\cl_mainline_coord_resume_20261226\takeover\finish_check_28d.py | 30fa4422f20fb50035fdbd74a11e70de6ed25344efb33f3359776b9fe806a17e
C627 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\finish_check_28d.txt | f737a6c35a0fb8c2e4ef873d4e8f91f6369373f8e9fdf84c088bb358c039bd17
C628 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/distance_question_reply_28d.json | a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799
C629 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_DISTANCE_28D_01.md | bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b
C630 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt | 8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317
C631 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/distance_order_reply_28d.json | a75ad41ac6add2101fb61645226580c3b5a2189030e25f66e18a6c14caec2a6d
C636 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r5.html | ac54751ee8ea0179be1b28e951a94cc4b3765d7925a7bc3b3a2cf78fc49bf7f2
C637 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_board_aux28_r5.py | c8f5218b9b3cb87ff6c191045564be3086ebdc18bf2105095126a1086ae7b45e
C638 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_board_aux28_r5.txt | 7862917eb5e152088cee2cd61b50c304be9ef29f5efae16965fc8ce21947bd34
C640 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/scan_coord28d.jsonl | 58da6efbbd91af77f7f1ba3cf000b75d42cd69e145b02b98d4e4bccf33ddbe91
C641 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord28d.py | 48d43fa1a1545bb335721437e28b2820675817f3446d4b13a18dbb0a975b765b
C642 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord28d.txt | 85a1f9d9d9d5923addef7502cf55ae3f0f93b2ed94e7693f825db2726cf9117e
C645 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D.md | 9b066af24e2c4e72112ee6c3050d0f797311c073e31d3f3c65ce38e997e00fd0
C650 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C651 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C652 | sha | T5\cl1329_keyan11\range_a04_28d_distance\cases_d1.py | c3cc53b9716df7a857d7a8a8837573fda1d7af5d5d76fef802e3a5a8382f9d16
C653 | sha | T5\cl1329_keyan11\range_a04_28d_distance\verify_d1.py | 1daaf491c0d384ad4febf797996c1cce3502e872726f4f304e1f0a0dc32cf971
C654 | sha | T5\cl1329_keyan11\range_a04_28d_distance\PLAN_A04_DISTANCE_28D_01.md | 4136b109cbdffc6af1e95a20df2fe30f8319673ac20fda6ffd7a7cf3bb4dc9d0
C655 | sha | T5\cl1329_keyan11\range_a04_28d_distance\CLAIMS_PLAN_A04_DISTANCE_28D_01.txt | 785ef853bcf922051485c337259f3fd959e3db2fb4b242182511d2127aa88590
C656 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\run_d1.txt | 06e8698d8c2a622cd3916f1229f08c2f19b55228dfc447811bf53b2797f47582
C657 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\distance_d1.diff | 2488bcca40738d7baa243294866d7e89f857bba1ec072ae1adc25b66899e9bd2
C658 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C659 | sha | T5\cl1329_keyan11\range_a04_28d_distance\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt | 3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e
C660 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/completion_distance_28d.json | df1066a25fc91df67c41f4794465f7f1fd58578fe6db351493475cc03c908900
C661 | sha | T5\cl_mainline_coord_resume_20261226\takeover\review_distance_28d.py | ea65bfb86863fc2ec4c1253de82644c05060e1a60ec9c347c457bf739209d703
C662 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_distance_28d.txt | ed0a6f4463afa03ce32dfb80287fd72e8787c008b1c063d2b93f3ceb0fd84b04
C663 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\audit_d1.txt | fed09dc1af7135be3486e90a491a4fd310535ceacc4c3b275789628941be7d8c
C664 | sha | T5\cl1329_keyan11\range_a04_28d_distance\run_d1.py | e3c48c15c7f3c4c1eb1bb1bbcd28aced096b66c9d681a81708507f7644021dde
C665 | sha | T5\cl_mainline_coord_resume_20261226\takeover\show_static_targets_28d.py | dbf8cab4bb9eaf4f9b5bc744193cb02d111e62a6e7b22384234788224d18d9d7
C666 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\show_static_targets_28d.txt | a6fcc349ff75cd313db8fcd9d013c2358ae1811625f8520fc10a9240abc13de4
C667 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/review_distance_28d_E_reason.txt | 232fbe2c1e945afbc56b5768b4773dbbdc5efde6855dcf893509a526277d25dc
C668 | sha | T5\cl_mainline_coord_resume_20261226\takeover\review_distance_28d_e1.py | 11acc55e219401df4857f873810400014ee0b97281ad44056cf0a54754f9122c
C669 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_distance_28d_e1.txt | 98d673b4a97d607a9125d05f29f7301f48af960b8d9597b05870a1d5dd3a5e23
C670 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/review_distance_28d_E_location.txt | 3d7fe8070acd13b0aaf2d7aba64e48438510fba83f804ea6394aff6ac5ad3a43
C671 | sha | T5\cl162_policy_pipeline_code\SHA256SUMS_CL162B.txt | 74d9fb4f35ce2271e143abc9f59a17798e81896fd1dd1380aecc9e162585009e
C672 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/first_receipt28d_refusal.txt | d7a3a1d439edf06a1af81099d7f657bd103104242577564984e343328194ae00
C673 | sha | T5\cl_mainline_coord_resume_20261226\takeover\inspect_manifest_names28d.py | c1e0c0bf092976e1b427eb2a040a08bdf811f130120948447cbca8a87033f99c
C674 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\inspect_manifest_names28d.txt | 861b54e1feafd717a3ce768dee3af7d1869b7a70a9be5e1e69964929e18dce5a
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
