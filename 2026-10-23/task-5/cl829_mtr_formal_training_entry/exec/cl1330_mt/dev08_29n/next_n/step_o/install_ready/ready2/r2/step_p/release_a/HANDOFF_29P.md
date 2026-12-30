# MTR 241　29P 发布字节、独立接点及首拒交接 [C01][C501][C560]
Tier 1 - 将本机发布证据与真实装载混用会导致误判。保留旧停点，拟用接口默认不启用，按原记录可追溯 [C03][C560][C579][C581]。
Action: none

**本机接续已完成。** 原岗请取 release_a 目录的 MODULES_29P.json、SIGNATURE_LINK_29P.json、EVIDENCE_REQUEST_29P.json。第一件标明软件版本和拟用位置，第二件接回独立签署身份，第三件列出待核位置和原保管方。三件均处于未启用状态。本次仅证原 A 版来源、软件依赖和手例衔接。原路径不符、两次拒件与旧入口原样保留。没有外发、接站、实装、读取研究实物、签发或启动判定 [C01][C03][C525][C534][C560][C579][C580][C581][C582][C583][C585][C587]。

## 0　第零步和适用范围 [C01][C02][C501][C502][C560][C561]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C04]。
原 29P 第三项、另签订正和本次恢复单均先核回执、末行与填时后摘要。当前单 18 条证据逐条核定，另核原单和 118 交接回执。原来未定位范围与独立另存的签署相容。原 A、B 表和本机冲突只能说明当时所查来源，其后统筹提供的部署包成员原证恰好补足 A 版单件。118 仍要求独立发布和原进程实际装入，未见与这三项理由相反的证据 [C01][C02][C06][C07][C08][C09][C10][C11][C12][C501][C502][C503][C505][C536][C537][C560][C561][C562][C563][C565][C566][C7137][C7138][C7162][C7166]。
本件接替两次拒绝后的行政交接。原岗只打开已准普通源码与行政材料。没有打开部署包、原站日志或声明正文。门内按既有设计读取所列普通件及版本信息。首稿的独立技能核对只留历史底单，本文不提交外部技能文件供门读取。旧行政索件 ADMIN_CONTACTS_29P.json 仅作恢复前记录，原 C410 字节不需再索。以下各节路径均以 release_a 为起点，原拒和旧记录在上一级 [C03][C05][C501][C550][C560][C569][C585][C587]。

## 1　两次拒件原样交接 [C03][C524][C525][C533][C534]
- 计划 PLAN_29P.md 7e119b4483c7021e4f41f38eafd82682a0ba088f09022129cea511a4f2c202ee [C524]。相邻首拒 00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952 [C525]，原门输出 records/plan_ticket.txt，退 1。第 41 行为计划 C410 的不符。计划第 117 行、REPORT_CL131_A.md 第 157 行与 SHA256SUMS_CL131_A.txt 第 25 行同指 tools/cl131/cache_build.py 的 fdafc9f0…，本机首见 b3d4303c…。两份完整摘要并列见首拒第 41 行和 records/stop_raw_p.txt 的 C525 L41。另两条为计划第 7 行漏了直接版本引证。我保留全部 63 条原绑定和原预期 [C524][C525][C526][C527][C528][C540][C5820]。
- 停报原稿 STOP_29P.md 3f681c9d722ed749dc266148bc9f54ef60fda4d2a947fc81238e3ddb52d9b817 [C533]。相邻拒件 410f84c3542965ee11f85e908329194f4358b1e758b36d3955ced2536f508b4a [C534]，原门输出 records/stop_ticket_p.txt，退 1。我的原稿将两份外部技能路径送入文证门，门在读取前拒绝，两处第 9 行引证随之未绑定。按统筹处置仅在新稿引用发行清单，旧拒保持，不宣称门核过外部文件。未移动外部件、改门或换路径重试。本文接替该旧稿的行政说明。后续接续仅按另单和新计划 [C04][C533][C534][C535][C537][C549]。

**本次最小改动。** 原 A 版摘要 fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2 [C7165] 与原计划及首拒预期逐项相符。独立接收的是统筹从 241 目标包恢复的指定普通成员，15,357 字节。记录显示三包外层及各自同名成员均核齐，原岗核对记录和指定单件，未重新解包。原 C410 观察文件未改也未作为发布源。另名目录下仅修改装配清单一行中的证据地址。新计划保留原 63 项绑定及其余预期，程序、检查及门同版对照见 records/program.diff、records/plan.diff 和两份差异核对原输出 [C524][C525][C560][C564][C565][C566][C567][C568][C569][C570][C571][C572][C573][C574][C575][C576][C5820][C7161][C7162][C7164][C7165][C7166]。

## 2　发布、安装、加载分开记 [C09][C560][C579][C582]
|环节 [C560]|已证范围 [C566][C582]|未证范围 [C579][C581]|
|---|---|---|
|原 A 发布 [C5820][C7165]|核 A 表的包入口、common、scoring 和五个随载模块。八件符合 A 表字节，三套入口共 15 个直接导入点逐一核回 [C17][C22][C23][C170][C171][C172][C198][C202][C208][C579][C582]|原三个版本仅按原批准范围复用。五件另列，不能视作新增实装许可 [C5832][C5878][C579]|
|安装映射 [C275][C277]|原 08 十六件只沿用既有软件收件。当前八件中，前三件沿已核路径，另五件用同一包目录下的候选位置，原环境表键集不动 [C06][C310][C5046][C570][C579][C582]|原 cl149_gate.py 的发布字节、部署核准及五件实址未证。首次安装历史仍未证 [C09][C275][C579][C7137]|
|原进程装载 [C8517][C7137]|同次前后、对象、执行与别名只在虚构模块上验接口 [C570][C572][C583]|未确认任何真实主机现况、进程、卡、磁盘、权限或实际导入 [C01][C560][C585][C587]|

**为何不能去掉 C410。** 包入口仅有说明，common 无指向 cache_build 的顶层相对导入。三套 access_io 第 14–15 行均引入 check_split 和 H5Truth，故加载 scoring。scoring 第 21–23 行直接引入 cache_build、ledger、common。ledger 第 22、26、27 行另引入 cache_build、semantics、model_adapter。恢复的 A 版 cache_build 第 19、20、23 行再接 native_rows、common、semantics。第五个额外模块即 ledger。这里只证明这些包内顶层依赖，其他动态导入仍须由原装配方确认 [C23][C170][C198][C411][C412][C413][C414][C545][C547][C549][C566][C579][C582][C5821][C5822][C5823][C7165]。
父类 H5Truth 初始化第 62、65 行与 score_ledger 第 144、149 行调用缓存接口。三套 Reader 都重写初始化，get 调父类 get，后者第 69–71 行没有这两个缓存调用。模块导入足以形成版本依赖，不能仅凭继承断言执行了父类初始化。三套 f3_inputs 第 31 行另调 gate.CB.read_manifest。A 原件有第 93–98 行同名定义，实际 CB 及 NR 对象仍需在原进程核实 [C22][C23][C170][C172][C198][C202][C545][C547][C549][C566][C5823][C7165]。
**差异结论。** 前期核了 A 表 35 和 B 表 161 个路径，各报告与自身登记字节相符。均未命中本机首拒观察摘要或文件名 cl149_gate.py。B 报告第 220 行所列 B 期修改、以及第 143、147 行所引 CL133 场景和清单来历不构成本机异版的发布依据。B 清单第 16–18 行只给外包摘要，本次另有统筹核到内层的记录。优先依据为第 17 行的 241 目标包和已恢复单件。未查到首拒所见异版的独立后续发行。不从本机差异推断站上的差异或产生原因 [C539][C540][C541][C542][C545][C546][C547][C548][C549][C560][C566][C5820][C7162][C7165][C7166]。

## 3　原接口如何接收与余缺 [C01][C501][C560][C579][C580][C581]
- **门程序。** software_p.bind 只接发布岗的原源码和独立发布记录、部署岗的安装映射以及分立的可信摘要。以原主机、原路径、版本、长度、依赖、实址及本次身份为据。06 的 link_current 仅核 current_o.review 的交集，原环境、解释器、原生库和导入审核仍交原程序。原观察不填 gate_source。原岗在导入前由既有受控进程提供探测对象，LoadWitness.observe 消费实际执行事件，finish 在原参数交回或业务调用前核文件、模块身份、入口和五项补充依赖。不自装钩子、不作独立认证。07、08 需各自实际核验，不借 06 的结论 [C09][C275][C277][C304][C5046][C570][C579][C581][C7137][C8517]。
- **原文和签署。** 候选沿补单 C7061 仅入 PLAN_SHA、登记和 signature.text。补单 C7072 的 SIGNATURE_A_NUPLAN.md 独立入 record。生效回执为 CLAIMS_SIGNATURE_A_NUPLAN_2.txt。声明版本按载有该声明的签署整件绑定，完整性沿用统筹已核的行政事实，不转出声明。旧签不代填，不需重签。接入前仍由原岗核实际范围及掌握权限。原 join_once.project 第 112–115、147 行分查两种角色 [C06][C204][C304][C310][C501][C549][C571][C580][C582][C583][C7073][C7088]。
- **规范窗序。** 08 原 I01 正式索引和缓存保管岗给同颗正式 INDEX、所绑 HEADER、缓存 INDEX 的既有受控映射和独立规范摘要依据。原窗号按 UTF-8 排序后用原规范字节核回。通过 ordinal.reference 和 basis 入 prior.ordinal_reference，原 observed_mapping 第 42–61 行继续核对。原始列表摘要、总窗数或观察摘要不能代填参照 [C82][C148][C199][C200][C201][C207][C210][C211][C213][C304][C549][C571][C581]。
- **本颗 A1。** 08 原非演练登记岗给 A1 文件版、原五输入绑定与有序身份依据。旧颗第 71 行只说明出具形状。08 第 80–81 行消费原件，dev08_entry 第 78 行核 inputs.a1、A1 和请求的身份。分别入 source.C5、support.identities、live.identities，不借旧颗，不重跑 A1 [C17][C171][C201][C202][C208][C304][C545][C549][C571][C581]。
- **组表。** 原分组岗提供来源、场景清单版和本颗组表原版。按录制与锚点取场景，再按场景与中心对象接组，核全窗键、映射与唯一性，语义相符后保留原始组表字节版。rehearse_mtr 只取第 70、156–162 行关系，未调造例入口 [C201][C208][C280][C304][C549][C571][C581]。
- **登记匹配数。** 原匹配登记岗给同颗 A1 对应的非演练登记数及来源，入 source.C5.registered_count、support.count_basis。与原 metadata_only 的有序及唯一计数比，保留实际 observed_match。同窗总量、组数、装配数均不代填 [C82][C148][C199][C201][C208][C304][C549][C571][C581][C583]。
- **衔接边界。** 上述四份独立依据、决定与请求均待原域提供。support_p.prepare 的原料只可由原岗在获准边界内提供，原测量与原件分开。拟输出 source_bytes、live_bytes，独立 source_pin 仍由外部持有。合成只走内部拼接和旧 project。未调用 enter_once、checked_dev08 或真实加载器，不能据此越过许可、冻结、时段和本次身份要求 [C199][C208][C304][C560][C571][C572][C581][C583]。

## 4　验收计划、原输出、前提与扫描 [C03][C573][C577][C585][C587][C588]
PLAN_RELEASE_29P.md b366574e746ea145d37cde5fce03d0797998d5be8bd735f8f95fad77a3e153d0 [C573] 及回执 88dcf71a9a5a828fb4c909bab02fcb1ba36d44f6bb6a7ed850574a2e2f1f912c [C577]。原门 89 项、0 个问题，核回末行和填时摘要后各首次运行一次。计划逐条列范围、预期与出处、正例和单改反例。九条与原计划按装配脚本引证替换后逐字相同。原验收未重跑 [C524][C573][C574][C575][C576][C577][C578][C587]。
assemble_p.py 29636032eadc61035964937a40d24afad19c982cd012b6f8913ceb7513c9c931 [C568] 退零，原输出 records/assemble_p.txt [C582]。check_p.py df58fa64f4b72c34f7375c5c5555b80c15cb50e4ca361d4129bc6d61b904bd62 [C572] 退零，原输出 records/check_p.txt [C583]。自身前后摘要不变。正向核 P1 至 P9，25 个单改拒例均在预定检查处被拒。P1–P3 只用虚构发布、安装和事件，P4 只核身份投影，P5–P9 在内存手例上接原元数据函数和旧 project。两个虚构窗中登记仅一个，错把总数代入时被拒。未对实物或真实权限作判断 [C201][C304][C570][C571][C572][C582][C583]。
准备诊断脚本时发现三个待查文件的版本空值为 JSON 拼法。原草稿未运行，先留原因与首稿，另存仅增加空值定义的文件和差异。输入、比较与预期均保留。此前显示工具的 E 项单列，初版显示取新增文件记录的 cmd 字段时报错，原摘录和首错、原输入、只打印原值的诊断、原因、新旧程序、差异和同一输入一次显示结果均保留。该项不判断交付物，不改变文证结果 [C510][C511][C512][C513][C514][C515][C516][C517][C518][C538][C539][C543][C544][C545]。

原两段扫描记录、原输出和前提底单均保留。最后的 scan_a.py 从 Codex 本会话 29P 的命令及新增文件随调用记录生成。records/calls_a.json 覆盖本段第 1–112 项和单列的内存显示事件，records/scan_a.txt 是扫描原文，records/premises_a.tsv 为 156 行路径、用途及陈述节号。原拒路径在扫描底单沿用原编号，恢复件单列为 C7165。脚本内按原文件路径记入，重复路径以原路径查找。无服务器命令、现场读数或 SSH 行范围。未用目录未命中推定任何实物不存在 [C03][C529][C530][C531][C532][C551][C552][C553][C554][C555][C584][C585][C586][C587][C588]。
18 处命令命中均为各留新记录的 Tee-Object。第 50、64 项为两次首拒。子调用是原文证门，replace 为内存文本或字节操作，open 均排他新建。合成 run_path 取原 join_once 定义，exec 只取原 require 和 metadata_only 两个定义，其他 compile 比虚构模块的执行事件。未执行被检查的外部来源或打分程序 [C201][C304][C504][C530][C552][C565][C568][C569][C570][C572][C574][C585][C587]。
手补。截止后新增本次扫描底单、工具、输出和前提表，核摘要并只回读装配、差异、扫描、计划回执摘录。另生成本文及对应凭据和 records/handoff_ticket_a.txt，沿同版工具。上述为本节工具与记录。未逐一跟踪解释器标准库、门内部的同名版本查询或 V8 内存排版。已绑门按其设计读取文证。两次首拒不改判 [C05][C525][C534][C566][C569][C577][C582][C584][C585][C586][C587][C588]。

SUPERSEDED-OK PRIMARY_CONTACT_29P.md 统筹原单第三项，接续签署身份另引补单 [C01]。
SUPERSEDED-OK CLAIMS_PRIMARY_CONTACT_29P.txt 仅核统筹第三项原单的相邻凭据 [C02]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 沿本次点名第四版 [C03]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 两技能的第七版来源 [C04]。
SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK HANDOFF_DEV08_LINKS_R2.md 原安装及接口已核，签署身份由 29P 另证 [C06]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_LINKS_R2.txt 原接点回执，不作本次签署凭据 [C07]。
SUPERSEDED-OK OWNER_1308_20261226.txt 仅作工程分工原据 [C08]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 沿第一项当前版本基准口径 [C09]。
SUPERSEDED-OK CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt 核工程决定的原回执 [C10]。
SUPERSEDED-OK intake_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C11]。
SUPERSEDED-OK intake_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C12]。
SUPERSEDED-OK scoring_entries.py 仅取原 06 导入点和旧 A1 出具位置 [C17]。
SUPERSEDED-OK f3_inputs.py 仅接原 06 装配导入 [C22]。
SUPERSEDED-OK access_io.py 仅接原 06 访问边界对普通程序的导入 [C23]。
SUPERSEDED-OK C125_REQUEST.tsv 三类保管角色沿原登记 [C82]。
SUPERSEDED-OK HANDOFF_08_N.md 原交接保留缺证范围，不索取已补签署 [C148]。
SUPERSEDED-OK access_io.py 07 程序同名不同目录分记 [C170]。
SUPERSEDED-OK scoring_entries.py 07 程序同名不同目录分记 [C171]。
SUPERSEDED-OK f3_inputs.py 07 程序同名不同目录分记 [C172]。
SUPERSEDED-OK access_io.py 08 程序同名不同目录，仅核导入和 Reader 的调用关系 [C198]。
SUPERSEDED-OK boundary08.py 保留开发判定前置条件 [C199]。
SUPERSEDED-OK cl807_forward.py 规范窗序算法沿原软件 [C200]。
SUPERSEDED-OK dev08_entry.py 原装配的元数据函数及核对接口 [C201]。
SUPERSEDED-OK f3_inputs.py 08 装配使用的导入与五项角色 [C202]。
SUPERSEDED-OK mtr_binding.py 保留开发登记原文版本 [C204]。
SUPERSEDED-OK preconditions.py 沿原规范序列定义 [C207]。
SUPERSEDED-OK scoring_entries.py 08 判定入口来源，未调用 [C208]。
SUPERSEDED-OK history.py 只核缓存元数据格式 [C210]。
SUPERSEDED-OK ledger.py 仅核正式索引与账头装入 [C211]。
SUPERSEDED-OK storage.py 原规范化字节约定 [C213]。
SUPERSEDED-OK current_o.py 按原独立当前基准的输入形状 [C275]。
SUPERSEDED-OK ORIGIN_REQUEST_N.json 原询证件只取主机及目的位置，不取观测为预期 [C277]。
SUPERSEDED-OK rehearse_mtr.py 只用原程序的分组连接定义 [C280]。
SUPERSEDED-OK join_once.py 仅接既核接口，不调用实际入口 [C304]。
SUPERSEDED-OK CONTACT_BINDING_08.json 原安装及文字身份，旧签署状态仅为历史 [C310]。
SUPERSEDED-OK native_rows.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C411]。
SUPERSEDED-OK ledger.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C412]。
SUPERSEDED-OK semantics.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C413]。
SUPERSEDED-OK model_adapter.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C414]。
SUPERSEDED-OK MTR_NUPLAN_EXISTING_A_29P.md 签署身份补单，同号续令保留 [C501]。
SUPERSEDED-OK CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt 订正生效回执 [C502]。
SUPERSEDED-OK supp_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C503]。
SUPERSEDED-OK ticket_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C504]。
SUPERSEDED-OK supp_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C505]。
SUPERSEDED-OK intake_delta_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C506]。
SUPERSEDED-OK show_fragments.js 仅限原发布清单列出的同版软件，以原导入源码为据 [C510]。
SUPERSEDED-OK display_error.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C511]。
SUPERSEDED-OK display_input.json 仅限原发布清单列出的同版软件，以原导入源码为据 [C512]。
SUPERSEDED-OK display_raw.js 仅限原发布清单列出的同版软件，以原导入源码为据 [C513]。
SUPERSEDED-OK display_raw.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C514]。
SUPERSEDED-OK display_reason.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C515]。
SUPERSEDED-OK show_events.js 仅限原发布清单列出的同版软件，以原导入源码为据 [C516]。
SUPERSEDED-OK display.diff 仅限原发布清单列出的同版软件，以原导入源码为据 [C517]。
SUPERSEDED-OK display_restored.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C518]。
SUPERSEDED-OK software_p.py 初版程序作为逐字复用依据 [C520]。
SUPERSEDED-OK support_p.py 初版程序作为逐字复用依据 [C521]。
SUPERSEDED-OK assemble_p.py 仅存原路径和原预期的拒稿 [C522]。
SUPERSEDED-OK check_p.py 保留首版同摘要检查程序 [C523]。
SUPERSEDED-OK PLAN_29P.md 首次拒件的原计划，仅为旧证 [C524]。
SUPERSEDED-OK CLAIMS_PLAN_29P.txt 首拒保留 [C525]。
SUPERSEDED-OK plan_ticket.txt 第一次计划门的退出保留 [C526]。
SUPERSEDED-OK stop_raw_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C527]。
SUPERSEDED-OK stop_raw_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C528]。
SUPERSEDED-OK journal_stop_p.json 仅限原发布清单列出的同版软件，以原导入源码为据 [C529]。
SUPERSEDED-OK scan_stop_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C530]。
SUPERSEDED-OK scan_stop_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C531]。
SUPERSEDED-OK premises_stop_p.tsv 仅限原发布清单列出的同版软件，以原导入源码为据 [C532]。
SUPERSEDED-OK STOP_29P.md 旧停稿保留，不作新计划 [C533]。
SUPERSEDED-OK CLAIMS_STOP_29P.txt 第二次拒件保留 [C534]。
SUPERSEDED-OK stop_ticket_p.txt 第二次门原记录保留 [C535]。
SUPERSEDED-OK intake_origin_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C536]。
SUPERSEDED-OK intake_origin_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C537]。
SUPERSEDED-OK origin_raw_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C538]。
SUPERSEDED-OK origin_sources_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C539]。
SUPERSEDED-OK REPORT_CL131_A.md 仅核原 A 发布出处和清单 [C540]。
SUPERSEDED-OK REPORT_CL131_B.md 仅核 B 发布说明与原包行政位置 [C541]。
SUPERSEDED-OK SHA256SUMS_CL131_B.txt 只核行政索引，不打开其成员 [C542]。
SUPERSEDED-OK origin_draft_reason.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C543]。
SUPERSEDED-OK origin_draft.diff 仅限原发布清单列出的同版软件，以原导入源码为据 [C544]。
SUPERSEDED-OK origin_sources_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C545]。
SUPERSEDED-OK map_usage_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C546]。
SUPERSEDED-OK map_usage_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C547]。
SUPERSEDED-OK reference_index_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C548]。
SUPERSEDED-OK reference_index_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C549]。
SUPERSEDED-OK ADMIN_CONTACTS_29P.json 初次行政定位稿，A 版索取已由接续单解决 [C550]。
SUPERSEDED-OK journal_origin_p.json 仅限原发布清单列出的同版软件，以原导入源码为据 [C551]。
SUPERSEDED-OK scan_origin_p.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C552]。
SUPERSEDED-OK scan_scope_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C553]。
SUPERSEDED-OK scan_origin_p.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C554]。
SUPERSEDED-OK premises_origin_p.tsv 仅限原发布清单列出的同版软件，以原导入源码为据 [C555]。
SUPERSEDED-OK MTR_CL131_A_RELEASE_29P.md 本机指定原发布源码的接续单 [C560]。
SUPERSEDED-OK CLAIMS_MTR_CL131_A_RELEASE_29P.txt 原发布接续的相邻回执 [C561]。
SUPERSEDED-OK intake_release_p.py 只核接续单 [C562]。
SUPERSEDED-OK intake_release_p.txt 接续单原核对输出 [C563]。
SUPERSEDED-OK admin_link.py 原既定模块表不改 [C5046]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 原 CL131 A 发布表，限定核本次导入关系 [C5820]。
SUPERSEDED-OK __init__.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C5821]。
SUPERSEDED-OK common.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C5822]。
SUPERSEDED-OK scoring.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C5823]。
SUPERSEDED-OK bind131_29n.txt 复用独核三个位置及版本 [C5832]。
SUPERSEDED-OK PRIMARY_BIND_AND_PREP_29N.md 仅限原工程批准的三个版本及相应范围 [C5878]。
SUPERSEDED-OK CLAIMS_SIGNATURE_A_NUPLAN_2.txt 第二份才是独立签署记录的生效回执 [C7073]。
SUPERSEDED-OK contact_p01.txt 沿统筹对签署文件身份及完整性的原核 [C7088]。
SUPERSEDED-OK HANDOFF_118_LINK_29OP.md 只取独立加载接口依据 [C7137]。
SUPERSEDED-OK CLAIMS_HANDOFF_118_LINK_29OP.txt 对应独立接口回执 [C7138]。
SUPERSEDED-OK release131_29p.py 归档原行政核对程序，不执行 [C7161]。
SUPERSEDED-OK release131_29p.txt 沿统筹对三包的逐件核对 [C7162]。
SUPERSEDED-OK restore131_29p.py 归档单件恢复的原程序，不执行 [C7164]。
SUPERSEDED-OK cache_build.py 本次唯一指定 A 版源码，只作恢复后的发布证据 [C7165]。
SUPERSEDED-OK restore131_29p.txt 仅作单件出具与读回依据，未证现场 [C7166]。
SUPERSEDED-OK entry_current_o.py 只定位同进程观察接点 [C8517]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_CONTACT_29P.txt | 1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\HANDOFF_DEV08_LINKS_R2.md | bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\CLAIMS_HANDOFF_DEV08_LINKS_R2.txt | a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\intake_p.py | b9a224782a71bac4e7d3bb3352c9414af0b0962e230e84cb23921226a627b0c8
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\intake_p.txt | 4513ba601175a0bfb8ef4b34cfdc93bd64dba1f02a3a63067fdbc83a3705d0ae
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_REQUEST.tsv | af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba
C148 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136
C170 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C171 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C172 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C198 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\access_io.py | 62e7a10f5daa43ded0f161656526858ba1684921d331f3bf1814a712ae00112e
C199 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\boundary08.py | 7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902
C200 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C201 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\dev08_entry.py | 971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c
C202 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\f3_inputs.py | efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998
C204 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\mtr_binding.py | af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447
C207 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C208 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\scoring_entries.py | 8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca
C210 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C211 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C213 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C275 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C277 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8
C280 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\rehearse_mtr.py | f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7
C304 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\join_once.py | ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4
C310 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\CONTACT_BINDING_08.json | 7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_NUPLAN_EXISTING_A_29P.md | bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0
C502 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt | f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d
C503 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\supp_p.py | 57ce4b0fe94be2a26f61e66277a3d7e74ac5945500d66f3f73ab7151326efabc
C504 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\ticket_p.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\supp_p.txt | 28f407e62563e62c00856f6b4affecef9caae5659a449598012272b5ea7873ae
C506 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\intake_delta_p.py | 5b9f5c8cfb4316c5602c82ff37adb20442155db2e85812d1879b11bb128dc668
C510 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\show_fragments.js | 6a4e5909bd935d6b18b13a39792f175ab0978fa50309f149b10cb3fa261f9fdf
C511 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_error.txt | d91dd08e43cb6aee7c777d1c6081e4ef247acaba4644f54cc7b52585324c7fe2
C512 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_input.json | 094fbe6db86f35235637fb484572f7c123ed6fc049fe4781ad3dfbfd7dcf3540
C513 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\display_raw.js | 48084392ffb848e98496a5e64832f6defa72744f710f51afca001a17652ed433
C514 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_raw.txt | 0d66471d2d28db8153cf698bbb45debd3f49a4928831cf4ae98a2a5dc7098135
C515 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_reason.txt | 40a62baea9ce90bda42351090bf5e6ada741818af89079f59ecc9887792478a3
C516 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\show_events.js | 70fb69b8084d42ca10b193ad5395a1d8323290095c13104c5e40d79c62200fd0
C517 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display.diff | ceaf7c9f82424566a76e814de3313147f5f9cbbf3873fc12ae1fe9741873321f
C518 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_restored.txt | c78f9081ea4d5586a3cbaadd06e56a594d4d8f48aae29f05dcfaab7835c896df
C520 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\software_p.py | 35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883
C521 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\support_p.py | 56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61
C522 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\assemble_p.py | 75e166601043b3b1ddddc0346ce6aff7d712f39622cd5f1079c4801bf5a948b8
C523 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\check_p.py | df58fa64f4b72c34f7375c5c5555b80c15cb50e4ca361d4129bc6d61b904bd62
C524 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\PLAN_29P.md | 7e119b4483c7021e4f41f38eafd82682a0ba088f09022129cea511a4f2c202ee
C525 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\CLAIMS_PLAN_29P.txt | 00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952
C526 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\plan_ticket.txt | e7a9524964e5a2d3aadbf25aa52a8dae7088182ee808acaf3430390c317e302b
C527 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\stop_raw_p.py | cfdb05e360b77ab76f24b8f6f36aeaf67b921a4cfc745e2214826a04d1b4b50d
C528 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\stop_raw_p.txt | fafb5a7ff4de2627a6e5488accdcaf0fb1aa4f07b70fcce418aea650c27363e8
C529 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\journal_stop_p.json | d4cf31f2fa4df9a9df1cb2c1038b0b03c7879cba68d93a31af50eb7737eb9033
C530 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\scan_stop_p.py | 9c5332873a92939eb72e24be3279e2566339c78d7acf868ccc2aeeb9dff2d68f
C531 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\scan_stop_p.txt | 6cac0668c75e488279536b176f22a7a238d672c9665f88514b2db73b8d99f588
C532 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\premises_stop_p.tsv | 4804e7dc536f87a4c90cb4e23bc4d452f22a881e1abb84432ca7fab55dbd9d6c
C533 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\STOP_29P.md | 3f681c9d722ed749dc266148bc9f54ef60fda4d2a947fc81238e3ddb52d9b817
C534 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\CLAIMS_STOP_29P.txt | 410f84c3542965ee11f85e908329194f4358b1e758b36d3955ced2536f508b4a
C535 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\stop_ticket_p.txt | 4be36b340058cd80146ccc729a2c94fd7eebd0c6ae2c3202d435eba997f7b5b4
C536 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\intake_origin_p.py | 3f40d3a09358232c61fc10d3807c5cb06e487d22960ae8212c8be862c5b04c87
C537 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\intake_origin_p.txt | 457b6f1b4bd93c5a7356ee490aa1e4d28213a8004512317401191f2a21754f0f
C538 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\origin_raw_p.py | d1a448d4b851d1b46366ce6ab791784750ea7e7f0bf7bdb4489af0eb0f2bb391
C539 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\origin_sources_p.py | 965d3e252ebe0bb5f48b4c7e95c7db84471d8959a4e8533805c233e065633fb3
C540 | sha | T5\cl131_post_seed2_tools\REPORT_CL131_A.md | 5b368db303f6a3fc924ad686d847139c6dad8c2a6bfe45aba3db78cf2704d8e8
C541 | sha | T5\cl131_post_seed2_tools\REPORT_CL131_B.md | 6d360c30cc83ca3164f84c89330e1735f4bc5cd3f71c564a0ac4d2ef06e5986b
C542 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_B.txt | 4a24c4bf8e427a78bc1ea89b47e1873968ffbc0637176d2f4e41b189ecda3007
C543 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\origin_draft_reason.txt | 6fa6a49cd02262ea20c2eebb99e22322817aec72837a08048407a2d46b5c9c9e
C544 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\origin_draft.diff | a69a42b4eb853fcf5d90e46dc51a69cd048410fd74283ca7912e8d64fc81d2af
C545 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\origin_sources_p.txt | 3da4a71a983d26e82c73506c1553766f913e68c6728a4c90b23322dd1cfed4a1
C546 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\map_usage_p.py | 109785daf03cf92858705886c4de2c0bffbeadcb5feef0eefa237791662f2c96
C547 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\map_usage_p.txt | bd96cbf443864a9d38fe08f1d322442c259ad511a2eca1d280e98b8ae4579a2f
C548 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\reference_index_p.py | aff99e8faa2ecf06c3ff0bfba6638315fdb60099f6bbe29154e9d7e718182aab
C549 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\reference_index_p.txt | eeef243decf03e57ae604d215b0033e54f891d5b5ee2cfe53ee7ac96525b3f47
C550 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\ADMIN_CONTACTS_29P.json | a712b6e02b67d03cc4601137e0f8f74a25d986a895aa41a87f925dde3bcbd566
C551 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\journal_origin_p.json | d50f8d5e20f1213a8fff7d9eadd4d492095123218a18e6a3cb4310bf84706c4e
C552 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\scan_origin_p.py | bb9e8cac25f4f351cbef4a71d927ac3a582169bb79dc0d43f53df67086424ce3
C553 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\scan_scope_p.txt | b1a9f93c0e3337e91d640e317e29ce50c98d0958cba47b3e339b236f4b5fe707
C554 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\scan_origin_p.txt | 7f69ef02064b62e481931899a8aa153a7cb2ed652f55319efc7196ff08cd5bcd
C555 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\premises_origin_p.tsv | b8cde5a6d905a844facf34f3624b486465b7ebdcbcebd8cc72f7e08d21c2d321
C560 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_CL131_A_RELEASE_29P.md | de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e
C561 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_CL131_A_RELEASE_29P.txt | 625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313
C562 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\intake_release_p.py | 6ca5ab0eb7b569df611b236c2968ae3261c2f43ae10522356a14655b7867c4b4
C563 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\intake_release_p.txt | 053181b93f09cda58fb2eda85f43d933d8d2cbbeaf161cdbcfe29386394f97bb
C564 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\CHANGE_A.txt | a02cdc067b71af6b64d6f582d0fae2c4b250c1f67800a17dee836e35f4df80b6
C565 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\stage_a.py | ce842d55b1aa5c819130833e2f5f773106a8b04809c48617536d8f7ab7fa27e1
C566 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\stage_a.txt | 6d75bef53b83e7bf075f264b410ccaab46d22aecde7e675940509745c7556b0a
C567 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\program.diff | 93828eded59b1243a4dd104bb2943e716a36235b1b3a0966c8b788009e0a02ca
C568 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\assemble_p.py | 29636032eadc61035964937a40d24afad19c982cd012b6f8913ceb7513c9c931
C569 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\ticket_p.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C570 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\software_p.py | 35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883
C571 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\support_p.py | 56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61
C572 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\check_p.py | df58fa64f4b72c34f7375c5c5555b80c15cb50e4ca361d4129bc6d61b904bd62
C573 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\PLAN_RELEASE_29P.md | b366574e746ea145d37cde5fce03d0797998d5be8bd735f8f95fad77a3e153d0
C574 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\plan_diff_a.py | ecdff17d37cc2698b3220f5867d48f67d8864b5a1fb5cc34b766e730a7faf1f9
C575 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\plan_diff_a.txt | fd22dd62baabc9d02d745a33e8d2c33b6cd01ee09ad01a737ab2f5a05c291b17
C576 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\plan.diff | 1b5c1adbb4efe91b6057e94c58ebf9fcaf90c5eefb32222575d0ecf2adae641a
C577 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_PLAN_RELEASE_29P.txt | 88dcf71a9a5a828fb4c909bab02fcb1ba36d44f6bb6a7ed850574a2e2f1f912c
C578 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\plan_a_ticket.txt | 4c1ed97870e064d47b1d6c560506fd88a5f58cb2666dd252f94e2e7b0f43bcb1
C579 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\MODULES_29P.json | f590662c6c4ec92ceadfbeec2847e9fcf2feef3f4de0ee471835b3a86810c6ff
C580 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\SIGNATURE_LINK_29P.json | 45d8e145b600bcb9dcab34a7ebec1a531f216955270af055315a7188285b3536
C581 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\EVIDENCE_REQUEST_29P.json | 501b7956a8e8166277304e4514a61075993f347a2f606173562fb92ec5b73728
C582 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\assemble_p.txt | 773a6ddbb0b2c8783f49b1cd136e594ff7edd48bde29d0a7daab3d6b6819c8b2
C583 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\check_p.txt | e1a79f040425879276a83dd90d4d056431013991d49842c0b286bca55222ef78
C584 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\scope_a.txt | a5a8f70eb8aa8c7d4c32d279a15bc5ce4f2a41c46dc83b06d22b64a4084a805d
C585 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\calls_a.json | 453f91e10b13198e5cd5af686d1aaf3a90c1705719b0abd8575a8464ed847e0a
C586 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\scan_a.py | 0cf9db427031a359f6ab70f98a4ec2fbb82c566d72ce5ec142829a13d3089904
C587 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\scan_a.txt | 6fba35d034dee04f6319148619f024c9f852c669c9ed5bc6693105d7b114d8c5
C588 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\records\premises_a.tsv | 17b2f59256a2820d9681b7da2c7b8e374f8084f25d0cec525190618f3d8ca37c
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C5821 | sha | T5\cl131_post_seed2_tools\tools\cl131\__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C5822 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C5823 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C7073 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\CLAIMS_SIGNATURE_A_NUPLAN_2.txt | bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f
C7088 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\contact_p01.txt | 2ef789efcc4b95fe37b22bf39aefd3289232de08441e2df81d718d3b03a5d118
C7137 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\HANDOFF_118_LINK_29OP.md | 73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608
C7138 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\CLAIMS_HANDOFF_118_LINK_29OP.txt | cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614
C7161 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p.py | 1adb0e2e0ab87cbf1b3b09802a138c2bd5bc3db6e9f14d66caa3b9b941be6899
C7162 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p.txt | 7f91af0fa0974e7ff6a85d8bbf82b2604a2ca3433ce6878882814e6207b45c0e
C7164 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\restore131_29p.py | b301d590401df3b7c3ac96b297287b7e182606b51c0e02f9eddc4c59c74fa429
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7166 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\restore131_29p.txt | e004ad2c934f6d90f9fd058fd6346b8f925b34777c85059f4e99295c74a818c6
C8517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
```
