# 29A　MTR nuPlan 开发 06 首笔判定交接 [C4100][C4200]

Tier 1 - 本机行政接口交付。错借旧日志、卷或预检会误认实批，故保留未发状态。交统筹核收本机工程 [C4100][C3323][C4125]。
Action: none
台北 2026-12-29 00:24。118 原岗。第 07 版 research-core、research-analysis 摘要见第零步第 13、15 行，沿核对纪律 v4。无现场检查、预约、真实取件、科研计算、部署、推送或新增费用 [C27][C1800][C4102][C4103][C4267][C4257]。

**首缺是本笔共用日志的初始对账与具名接收。** 请统筹先点明 241 原通道实际接收人，由日志原保管方交本机权威本与本笔对应件的同一性和排期依据。可同时由环境岗交独立参照，资源岗说明双卷身份和承诺来源。原件没有给本笔已核接收人、实况或 06 判定专用实批。物理时段、现场行政采集及标签读取都未在本单开放 [C4100][C4222][C4223][C4231][C4262][C4264][C4265][C4267][C3734]。

## 0　第零步与原交接 [C4100][C4101][C4103][C4114][C4119]

- 新单与回执、走查与回执、上次工程单与回执逐对核填时摘要与末行，另核 v4 原文、版本表及两技能。再核既有四对交接和两对补件。首份走查第 28 行说当时未见填签。后收 241 第 12665 号已有两颗两关及反例，原签字、原超线处置沿用。未授 F3 或评分。原启动补件按后续核收采用，未发现与本单相矛盾的证据 [C3725][C3726][C3734][C3735][C3034][C3035][C3036][C3037][C3052][C3053][C4202][C4114][C4119]。
- 原路径以 T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01 为根。四套交付 HANDOFF_DEV0607_PC26.md 的摘要为 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365。同根 start_evidence_pc01/HANDOFF_START_RECORD_PC26.md 为 1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3。同根 prestart_admin_1228/HANDOFF_ADMIN28.md 为 e3a4c3a4d44e72c4387a8ab37543b59dcb6086598f4eb5f80bf6a4123f0af1c0。实际目录定位在 records/locate29_r2.txt 第 74–104 行，三个交付的旁证随原件。未跟随其中引用的实物 [C3748][C3749][C3220][C3221][C4110][C4111][C4220][C4221][C4114]。

## 1　可审入口与版本 [C4100][C4120][C4125]

- 原 PACK.sha256 和 prestart_admin_1228/BINDINGS_0607.in.json 分别为 f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793 和 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32。records/source29.txt 第 44–93 行核四行顺序、每组四个原模板文件与表及增补件 base 的对应、探针体、主调用引用和未填状态。16 个模板逐件核摘要，没有复做原六项、原增补验收或解开模板所指对象 [C3129][C3322][C3202][C3205][C3206][C3207][C3208][C3209][C4118][C4119][C4224][C4225][C4226]。
- 首行是 01_s06_f3。原表第 12–52 行给出 review 下四件的各自摘要、start_evidence_pc01/01_s06_f3.in 摘要 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd、共用 outer.in、探针与主调用。预检约定 prestart_admin_1228/PREFLIGHT_241.in.json 为 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f。它的 send、request_bytes 和四个派发字段均为空。它只标明将来另批可采的来源、元数据、原账户和载入边界，不能发送。admin_link.project 要求有独立已审请求，原输出 PC_PARTIAL_ONLY 只供后接 [C3206][C3322][C3323][C3324][C3328][C4215][C4227][C4269]。
- 新文件 T5/cl1332_mtr_nuplan_118/primary_29a/entry29.py 为 f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8。调用方按本表载入 prestart_admin_1228/admin_link.py 和原 desk.py，后者依赖 prepare.py 的定义。输入契约与差异逐行见 DELTA_P06_29A.txt。原四套及启动主调用不变，接口没有对外采集与签发能力 [C3126][C3127][C3324][C4120][C4125][C4228][C4229]。
- 早段调用 preview_06(admin, desk, sample, costs)。不需要最终请求、签读或预占。用同一时段两次观测和去重后的分卷承诺进行原规则算术，返回 PC_LAYOUT_ONLY。局部 fresh 仅演算该对样例，不产生或代填 fresh_at_handoff。当前只可审代码和样例。资源准入需另取同笔实证 [C4203][C4204][C4206][C4216][C4217][C4228][C4232][C4125]。
- 临启才可用 review_06。由原持有人先认证，参数顺序见 entry29.py 第 82–83 行和差异第 9–13 行。重取当次投影，原 project 核同笔，另核初始对账、具名接收、六件批准版与实读投影、环境、日志和重选后的目的地。原 desk.review 在空的前步归档上核本步历史属性、选卷及原门。最多返回 PC_REVIEW_ONLY。原件真伪、资格、有效期、来源独立性与现场终态不能由字符串、摘要格式或布尔值证明 [C4120][C4125][C4207][C4208][C4209][C4210][C4211][C4229][C4230][C4231]。

## 2　独立来源与实缺 [C4211][C4110][C3323][C4125]

|环节|已有依据|尚须由原持有人交付|
|---|---|---|
|保管、受理及接收|旧两次日志分工作目录。仅有当时对账关系，首行父件是 custodian_initial [C3034][C4223][C4265]|日志保管人给权威本与站端本笔对应件、全前缀、长度、最大显式号、设备和文件身份、写权与对账确证。统筹另核具名接收人、同号读回、时段、无撤销、未用无在途和冲突。交接号与锁内预约号分开。旧路径、旧角色和别岗权限均不得借用 [C4207][C4231][C4264][C3052][C3323][C4125]|
|实际卷|原候选 home、evo 及控制根仅是路径。旧快照 home 曾低于 200 GB，当前未知。原判定两卷各估 268435456 字节，控制项在 home 另估 67108864 字节，排期量没有上界保证 [C3127][C3748][C4238][C4266]|资源岗另核现有父目录解析、写入及搜索权限、设备号与底层独立、同段写量和可用量。按原义务去重，仅扣未体现部分，日志按实卷，控制计一次。保留 home 原底线。可行放法先看写少，再看净余多。若有第三卷、同设备、容量未证或位置变化，不沿原稿启动。主端独写项风险继续保留 [C4203][C4204][C4205][C4206][C4216][C4217][C4237][C4239][C3324][C4110]|
|真实运行环境|原 witness.measure 只在同启动器的短命子进程实导 NumPy 和 h5py，业务模块按搜索路径定位。旧同目录或历史可导性不能证明该笔运行时版本 [C3201][C4248][C4249][C4263]|原环境岗交独立核过的主机、Python、NumPy、h5py 版本和解释器、各模块的路径、实路径及摘要。与当次另源测值、审定清单及读回相核。部署逐件记录、后续评分进程实载和退出分别取证 [C4214][C3220][C3052][C3324][C4125]|
|标签事前参照|沿第 6368 号第 8 行路径、字节和 Unix 整秒。第 6419 号仅旁证，第 6391 号无此字段。评分打开瞬间缺独立实测 [C3036][C3748][C4213][C4233][C4234]|只在另获准临启时，原岗把同精度属性与 fixed.h5 的三字段交原 history。不纳入早段行政采集。未知或不合即停。打开后的原整件摘要仍要核，不符按已耗不可用处置 [C3725][C4209][C3323][C4125]|

定稿必须另核同颗同用途原批、次序、装批、登记、程序、正式账和同颗 A1、分组映射与缓存身份。首笔取得本人独立判定许可后才可据该 GATE 引用定稿。先核请求和本号，再核独立运行参照、探针解码体和 start.spec.json。请求摘要在新 worker 中对应文件校验、主调用实参、退出记录、启动预检四处，独立启动命令另有一处。依后收说明修正旧稿第 38 行的落点数。随后核新 worker、独立 launch 与更新绑定表。实际临启复核六件和本笔全部前提，不允许现场改字。真实脱离登录、启动器主机与逐件留证、原进程真退及访问计次分收。失联只核原号，不重开 [C3748][C4235][C4236][C4219][C3052][C3201][C3202][C3220][C4247][C4268][C4125]。

## 3　四次用途和终收 [C3734][C3748][C3322][C4262]

|顺序|本次可核的原要求|接续条件|
|---|---|---|
|01_s06_f3|06 判定，795 窗，先收保管方初始对账及本人本颗本用途 GATE [C4240][C4265]|按原比较、正式账和名单核实判定通过与两份 F3，同号真退、计数和完整对账另核 [C3127][C4247][C4246]|
|02_s06_score|06 评分，2915 窗，先收 01 [C4241][C4246]|同颗同正式账同名单实际 F3、独立 SCORE 和装批返回件 SETTLED。裁定摘要不能代该返回件 [C4244][C4110]|
|03_s07_f3|07 判定，795 窗，先核完 02，另取本颗判定 GATE [C4242]|重核本颗环境、卷及独占，收同颗双份 F3 与真退对账。06 不能代 07 [C3322][C3328][C4247][C3127]|
|04_s07_score|07 评分，2915 窗，先收 03 [C4243][C4246]|另取本颗实际 F3、评分 SCORE 和 SETTLED，完整收正式、证书、两套数值界与证书描述 [C4244][C4246][C3127]|

四笔各候独立批复。评分保留正式提交、正式界阶段、证书提交、证书描述原序。实际退出、访问、支持、双写和失败清单分开核。异常保全停报。Δ_MTR 锁定前保留收益隔离，主备复核与独立重算只报通过数和摘要。噪声收据不能代本项授权。不给 08 增项 [C4100][C3036][C3127][C4245][C4246][C4247][C3734]。

## 4　验收计划、差异和原始输出 [C4120][C4121][C4122][C4123][C4124][C4125]

计划 PLAN_P06_29A.md 填时后 SHA-256 174586bb9528d1dd2a9e3d4fbe560e2e816c0b42656eb1d44e07d5fc413d223b，CLAIMS_PLAN_P06_29A.txt 为 684f8bb1fdd3326af006520b6e14d11b017650408e50391a6ce15d9560f457a6。检查脚本 accept29.py 为 bdb875070913ef518d9c743da955cbfd8f82d7b01b2e272bee988fdc3a75122f。按该计划首跑一次，records/accept29.txt 为 619a73267cc2897cb373e5244813d783f8a49ed5ef40279e852eb3c0f31f4b46。第 1–15 行核本身、计划和来源，第 16–33 行为三项正向观察与十五项单错预期，第 34–47 行复核。所有预期相符 [C4121][C4122][C4123][C4124][C4250][C4251][C4254][C4255]。

- A 仅用虚构两次采样，选 evo 主、home 备。回绕、低于原底线或底层证据不明均拒绝。B 完整样例只到 PC_REVIEW_ONLY，换颗、保管人、接收人或撤实批检查标志均拒绝。C 环境同源、回读错版、脚本或目标错、写入变化导致改选均拒绝。D 缺现值、相差一秒、缺外部见证均拒绝。原始观察及逐项预期在同一份记录，不能反推现场盘况或授予权限 [C4121][C4122][C4124][C4250][C4251][C4252][C4253][C4254][C4255]。
- 新增差异及交接字段见 DELTA_P06_29A.txt，SHA-256 05ffb72e41ddcce6152b7fddaa1b4fbb9db0b6f288d89a54f988560613173240。原 single_admin.py 只参考形状，原六项与既有留证验收未重跑。早段与临启样例来自 accept29.py，不生成真实请求、签字、凭据及回执 [C3325][C3328][C4121][C4125][C4119]。

### 本机工具纠因与首份输出 [C1800][C4105][C4131][C4136]

1. 生成定位脚本的辅助输入少写一个闭方括号，解析即止。首次调用与错误原样在 records/raw_js29.txt 第 3–53 行。诊断 raw_js29.py 仅从本人会话打印原值。原输入 locate29_generator.js，原因和新旧差异 locate29_generator_r2.diff，修订 locate29_generator_r2.js。保留四对原件、相同预期和定位条件，另名生成 locate29_r2.py。实际核对一次，输出 records/locate29_r2.txt [C4104][C4105][C4106][C4107][C4108][C4109][C4114][C4258]。
2. 显示引文时 C3036 已在定位记录中核过，显示缓存尚未装入该正文。原显示输入及第一次错误在 records/raw_display29.txt 第 3–7 行，第 8–12 行是原值诊断。显示工具 display29.js 的另稿 display29_r2.js 只预载同一份指定行政正文，原范围和表达式不变，差异见 display29_r2.diff [C4130][C4131][C4132][C4133][C4134][C4259]。
3. 调用另稿的外层写多一个引号，解析时未运行显示另稿。records/raw_call29.txt 第 3–7 行列首错和原值，call29.js 对 call29_r2.js 只去此引号，见 call29_r2.diff。另稿显示一次，原输出位置和记录摘要在扫描第 46 行。以上均为本机工具，未改交付源、检查项或预期，未重复验收 [C4135][C4136][C4137][C4138][C4139][C4260][C4261][C4124]。

### 前提文件与破坏性命令扫描 [C1800][C4126][C4127]

原样附 records/scan29.txt，SHA-256 0d3a12cb190b4b1395efebb89e94fb1347afcbd2e9dd679d9f957a3555cd8367。scan29.py 只取本岗本会话自本次派发至报告前的快照，第 2–58 行为范围、工具输入位置、摘要及词面命中，53 次工具输入，破坏性命令词面命中为空。第 59–144 行列前提及所支撑章节、背景、工具和人工补齐的路径。第 145–151 行列命令和限制。无服务器命令、SSH 输出或本轮服务器观察时刻。词面扫描没有展开动态调用和子进程内部，文件基名提及只用于定位 [C4126][C4127][C4256][C4257]。

人工补充。原目录定位只列已点名准备目录本层名字。工具早先交付版式与扫描脚本取自本会话已有文本。已绑文证工具按原设计核所列件。快照后只整理本交接、校正文证与核新文件摘要。第 2 节缺项指本次材料未提供可采信的现场凭证，无目录不存在或任务未做的推断，不为此作实地遍历 [C4114][C4119][C4126][C4127][C4100]。

**r2 与首稿差异。** 本稿取代首稿供交接，第 17 行把 01_s06_f3.in 的原摘要直接引到同一行的 [C3206]。首稿和首次拒件原样保留。只补引证、差异及下段来源说明，沿用原检查程序、判据、计划与验收输出，不重跑 [C4270][C1800][C4122][C4124]。

**本笔供件人。** 已核行政件只列职责，无法据此点名 241 本笔共用日志的授权保管人、接收人或独立环境提供人。此前写过日志、核过旧前缀或使用同目录均不足以确认本次权限。须由统筹核实原保管权及具名接收安排，原保管方交权威副本与本笔对应件的对账和独占依据。原环境岗另交独立于当次测量的主机、解释器、Python、NumPy、h5py 版本与模块来源表，逐项含路径、实路径和摘要 [C3323][C4110][C4223][C4214][C4231][C4264]。

SUPERSEDED-OK CLAIMS_HANDOFF_P06_29A.txt 只引首次拒件以说明原第 17 行引证缺口，首稿与拒件均保留 [C4270]。
SUPERSEDED-OK GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3725]。
SUPERSEDED-OK PREP_DEV0607_LAST_MILE_PC_20261228.md 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3734]。
SUPERSEDED-OK CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3726]。
SUPERSEDED-OK CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3735]。
SUPERSEDED-OK RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3034]。
SUPERSEDED-OK CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3035]。
SUPERSEDED-OK REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3036]。
SUPERSEDED-OK CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3037]。
SUPERSEDED-OK RECEIPT_NUPLAN_DEV_START_PC_20261226.md 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3052]。
SUPERSEDED-OK CLAIMS_RECEIPT_NUPLAN_DEV_START_PC_20261226.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3053]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3748]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV0607_PC26.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3749]。
SUPERSEDED-OK prepare.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3126]。
SUPERSEDED-OK desk.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3127]。
SUPERSEDED-OK PACK.sha256 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3129]。
SUPERSEDED-OK witness.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3201]。
SUPERSEDED-OK compose.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3202]。
SUPERSEDED-OK outer.in 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3205]。
SUPERSEDED-OK 01_s06_f3.in 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3206]。
SUPERSEDED-OK 02_s06_score.in 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3207]。
SUPERSEDED-OK 03_s07_f3.in 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3208]。
SUPERSEDED-OK 04_s07_score.in 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3209]。
SUPERSEDED-OK HANDOFF_START_RECORD_PC26.md 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3220]。
SUPERSEDED-OK CLAIMS_HANDOFF_START_RECORD_PC26.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3221]。
SUPERSEDED-OK BINDINGS_0607.in.json 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3322]。
SUPERSEDED-OK PREFLIGHT_241.in.json 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3323]。
SUPERSEDED-OK admin_link.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3324]。
SUPERSEDED-OK single_admin.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3325]。
SUPERSEDED-OK DELTA_ADMIN_28.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C3328]。
SUPERSEDED-OK HANDOFF_ADMIN28.md 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4110]。
SUPERSEDED-OK CLAIMS_HANDOFF_ADMIN28.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4111]。
SUPERSEDED-OK step0_29a.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4102]。
SUPERSEDED-OK step0_29a.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4103]。
SUPERSEDED-OK raw_js29.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4104]。
SUPERSEDED-OK raw_js29.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4105]。
SUPERSEDED-OK locate29_generator.js 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4106]。
SUPERSEDED-OK locate29_generator_r2.diff 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4107]。
SUPERSEDED-OK locate29_generator_r2.js 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4108]。
SUPERSEDED-OK locate29_r2.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4109]。
SUPERSEDED-OK locate29_r2.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4114]。
SUPERSEDED-OK source29.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4118]。
SUPERSEDED-OK source29.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4119]。
SUPERSEDED-OK raw_display29.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4130]。
SUPERSEDED-OK raw_display29.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4131]。
SUPERSEDED-OK display29.js 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4132]。
SUPERSEDED-OK display29_r2.diff 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4133]。
SUPERSEDED-OK display29_r2.js 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4134]。
SUPERSEDED-OK raw_call29.py 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4135]。
SUPERSEDED-OK raw_call29.txt 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4136]。
SUPERSEDED-OK call29.js 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4137]。
SUPERSEDED-OK call29_r2.diff 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4138]。
SUPERSEDED-OK call29_r2.js 限本次点名的原版本、行政出处或纠因记录，旧件留存 [C4139]。
```claims
C4100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C4101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3725 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md | c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8
C3734 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_DEV0607_LAST_MILE_PC_20261228.md | 60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4
C3726 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt | 5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292
C3735 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt | 35aece53aae8d777165b9fc1c7fd97615489e221b55d839df831c4f0039f245b
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3034 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md | de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40
C3035 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt | f92252043ee8ea44327ec746746bf78574607361ad35ad23cbb83619ce826184
C3036 | sha | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0
C3037 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt | 3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad
C3052 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_START_PC_20261226.md | e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2
C3053 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN_DEV_START_PC_20261226.txt | 1534850cb3af4445b549c6ed2325cfa55dc78bd28e4433e10b445a2a7e494b16
C3748 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C3749 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\CLAIMS_HANDOFF_DEV0607_PC26.txt | 0f8cad226b756bea421188d90f215e1ea1e3b95aa47574f06a746b55cba7bafc
C3126 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C3127 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C3129 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\PACK.sha256 | f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3202 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\compose.py | 1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd
C3205 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\outer.in | bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C3207 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\02_s06_score.in | 3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3
C3208 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\03_s07_f3.in | 0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f
C3209 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\04_s07_score.in | 9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76
C3220 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\HANDOFF_START_RECORD_PC26.md | 1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3
C3221 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\CLAIMS_HANDOFF_START_RECORD_PC26.txt | e3633deaee11300427cc4242d811f757d0d0b61db82a9e9b13c9bac4673ed2b1
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C3324 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C3325 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\single_admin.py | ce84925d284851857a1cfb3989962f11d7808e088c26735e35f9621874fbf199
C3328 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\DELTA_ADMIN_28.txt | 94028bae30435a83d06f3b70ab2da683b7b82d1903338248d305f00fdfb988f6
C4110 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\HANDOFF_ADMIN28.md | e3a4c3a4d44e72c4387a8ab37543b59dcb6086598f4eb5f80bf6a4123f0af1c0
C4111 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\CLAIMS_HANDOFF_ADMIN28.txt | fe6953b9b613ce13305464e92c36b7a2d6c69d2d59d463dc2d6280eded07a3f0
C4102 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\step0_29a.py | 7cf1c06f0bfab5d15950278ece5503b1e2dd9acac5cda98f85e2888dcac1f8ab
C4103 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\step0_29a.txt | ed97c8a89aa64fa6dd3b03e4dd87337ff3d5d4c392440ef2b1fd36eb2259d072
C4104 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\raw_js29.py | 01e84522bba29ef7d5319bd5d8ee0b33da9d4dbad37dbe705dd3880464283bff
C4105 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\raw_js29.txt | b80d87ae10a20a808bc4c1f9a5ff27b5b749b3a079575d59298779554357c5f8
C4106 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\locate29_generator.js | 7a1b86e3f879d0bbf9eab234fbe4915e3380a88a2e728b935132ead56014e07e
C4107 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\locate29_generator_r2.diff | d2d08d7d7283dd119e08e96b71f1454feab38d82c63c430428d70de0d2351f61
C4108 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\locate29_generator_r2.js | 04f73e4946e5721641b53b262915f13d691687ccd1a04571889abd8ac39296eb
C4109 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\locate29_r2.py | b7839f290b73e17ad8c78e8f0f8823affba3aad96a200016ec2d14325a52484c
C4114 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\locate29_r2.txt | 1dccf8107628acc07c3006049fb4fc6f05749b9bb74a2b08a43035d20c552d32
C4118 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\source29.py | 1786e9a6404332f00b0ece454717b082b5d96a20da75e0423f61c7c30b3b10fb
C4119 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\source29.txt | ff59b1e53c57624f117387c41ccb0bf18ead27ce6049e61a66841629e25bdae5
C4120 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C4121 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\accept29.py | bdb875070913ef518d9c743da955cbfd8f82d7b01b2e272bee988fdc3a75122f
C4130 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\raw_display29.py | 864cc1c9ba713efcac4049f2768e41171ab4d1c57b3839d0a2991a0cef6bf148
C4131 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\raw_display29.txt | 927f128f0ec2890b8bb534f82e65d1d4eb69cf310f4ef544d3c592e255fbd891
C4132 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\display29.js | a4584eaacb7b97f6abec9cd3ca55c7bc3d92b57932bb48d730d0dd064fd54d92
C4133 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\display29_r2.diff | 5bdc159d70a81c042f8f6be977245ea96a6be6464bb32cadbac93616a7de8f1d
C4134 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\display29_r2.js | 1f073bb827a4c94c1972820e5097a01093427544fb55a18fb0a9aa017602e1ec
C4135 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\raw_call29.py | 690b7d8396ac40947e80046f26aa496880edc465f880af487e1ef0e7e45402e1
C4136 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\raw_call29.txt | cb087cd07907f17d2e4bbc9110ed85f05a9cbc8ef569eb06c797bf0aa41976a9
C4137 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\call29.js | 918e4ead13fd2d5c2b762159a75adf545f73423deb6b82d0fa4c875a295180c8
C4138 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\call29_r2.diff | 103dde9a32912111fb73b975a721e268236a9c505de0c40a258eecd226d84a80
C4139 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\call29_r2.js | 2d0a01e0d57bcebcfe898015dfdcf0725306c314c1bb25172f69c6c9c520e41c
C4122 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\PLAN_P06_29A.md | 174586bb9528d1dd2a9e3d4fbe560e2e816c0b42656eb1d44e07d5fc413d223b
C4123 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\CLAIMS_PLAN_P06_29A.txt | 684f8bb1fdd3326af006520b6e14d11b017650408e50391a6ce15d9560f457a6
C4124 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\accept29.txt | 619a73267cc2897cb373e5244813d783f8a49ed5ef40279e852eb3c0f31f4b46
C4125 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\DELTA_P06_29A.txt | 05ffb72e41ddcce6152b7fddaa1b4fbb9db0b6f288d89a54f988560613173240
C4126 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\scan29.py | 049046bcc0b31ae12575d6922aaed5efc07361aa225d383c9ae98e408cee338b
C4127 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\scan29.txt | 0d3a12cb190b4b1395efebb89e94fb1347afcbd2e9dd679d9f957a3555cd8367
C4270 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\CLAIMS_HANDOFF_P06_29A.txt | 158fccdb28b09b120959baa5b2f957a0d74eab9451d17c24a8913f3841ae1183
C4200 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | 8 | contains "就首笔 06 判定补具体入口与交接缺口"
C4201 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | 4 | contains "新接点先定计划、脚本摘要、独立预期与单错正反例再验"
C4202 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 11 | contains "该记录不含 F3 判定"
C4203 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 47 | contains "statvfs.f_bavail × f_frsize"
C4204 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 55 | contains "写扇区计数之差乘 512"
C4205 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 26 | contains ">=200_000_000_000"
C4206 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 77 | contains "c['total'] - c['reflected']"
C4207 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 95 | contains "首步独占前初始对账的确证"
C4208 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\DELTA_ADMIN_28.txt | 10 | contains "比较所选主备与已审 destination、backup"
C4209 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 70 | contains "history(p['h5'],s['stat'])"
C4210 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 79 | contains "PC_REVIEW_ONLY"
C4211 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | 8 | contains "须把实际卷、环境、接收人和标签参照的证源分开"
C4212 | line | T5\cl1332_mtr_nuplan_118\primary_29a\accept29.py | 125 | contains "204800000000,4608,900,68"
C4213 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 148 | contains "#6368 第 8 行"
C4214 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 28 | contains "独立确认的完整运行源"
C4215 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\source29.txt | 45 | contains "preflight no reservation or bytes"
C4216 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 51 | contains "共享物理设备或不能证实独立"
C4217 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 31 | contains "v[k]['writes']"
C4218 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 64 | contains "external_witness"
C4219 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\HANDOFF_START_RECORD_PC26.md | 29 | contains "最后核启动命令与更新后绑定表"
C4220 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\locate29_r2.txt | 76 | contains "dev0607_gate26_pc01/prestart_admin_1228 True"
C4221 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\locate29_r2.txt | 84 | contains "dev0607_gate26_pc01/start_evidence_pc01 True"
C4222 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\locate29_r2.txt | 63 | contains "先对共用日志和保管方排期"
C4223 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\locate29_r2.txt | 21 | contains "不能套用旧路径、旧保管身份或演练日志"
C4224 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\source29.txt | 50 | contains "original manifest count observed 16 expected 16"
C4225 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\source29.txt | 52 | contains "01_s06_f3 identity observed"
C4226 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\source29.txt | 87 | contains "04_s07_score original copies count observed [4, 4] expected [4, 4]"
C4227 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 107 | contains "PC_PARTIAL_ONLY"
C4228 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 71 | contains "def preview_06("
C4229 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 82 | contains "def review_06("
C4230 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 131 | contains "return desk.review(0,state,[],[dict(seed=SEED,h5=historical)])"
C4231 | line | T5\cl1332_mtr_nuplan_118\primary_29a\DELTA_P06_29A.txt | 11 | contains "custodian 不自动等于 recipient"
C4232 | line | T5\cl1332_mtr_nuplan_118\primary_29a\DELTA_P06_29A.txt | 8 | contains "不输出时效结论"
C4233 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\HANDOFF_ADMIN28.md | 24 | contains "缺评分打开时的独立读数"
C4234 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 27 | contains "07 评分前第 6391 号命令不取 H5 属性"
C4235 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\locate29_r2.txt | 50 | contains "四个落点缺一即与原调用或预检要求冲突"
C4236 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\locate29_r2.txt | 68 | contains "禁用构造授权、构造回执、模拟日志或模拟判定"
C4237 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 44 | contains "两端均足后选写入少的一端为主"
C4238 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 46 | contains "判定各 268435456，控制另计"
C4239 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 48 | contains "仅主端有 ACCESS、READ_COUNTS、ORDER、失败记录和两套数值界"
C4240 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 27 | contains "仅 06 判定专用授权进入 GATE，795 窗"
C4241 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 28 | contains "06 评分授权 SCORE"
C4242 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 29 | contains "仅 07 判定专用授权进入 GATE，795 窗"
C4243 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 30 | contains "07 评分授权 SCORE"
C4244 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 34 | contains "不得拿裁定摘要填 SETTLED"
C4245 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 56 | contains "主备复核及独立重算对外只给通过数和摘要"
C4246 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 62 | contains "评分核 2915 窗"
C4247 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 60 | contains "每笔外部退出与访问证据分开收"
C4248 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 29 | contains "module=import_module(name)"
C4249 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 38 | contains "PathFinder.find_spec"
C4250 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\accept29.txt | 16 | contains "A.preview observed ('PC_LAYOUT_ONLY', 'evo', 'home', (111, 125))"
C4251 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\accept29.txt | 21 | contains "B.C.D.complete observed PC_REVIEW_ONLY expected PC_REVIEW_ONLY"
C4252 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\accept29.txt | 30 | contains "C.reselect observed layout expected layout"
C4253 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\accept29.txt | 32 | contains "D.seconds observed history.mtime_s expected history.mtime_s"
C4254 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\accept29.txt | 33 | contains "D.receipt observed lifetime expected lifetime"
C4255 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\accept29.txt | 47 | contains "PC only. No on-site query, approval, deployment or issuance."
C4256 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\scan29.txt | 58 | contains "call count 53 lexical flags by byte offset []"
C4257 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\scan29.txt | 145 | contains "No server or SSH action in this task."
C4258 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\raw_js29.txt | 53 | contains "SyntaxError: Unexpected token ')'"
C4259 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\raw_display29.txt | 7 | contains "TypeError: Cannot read properties of undefined"
C4260 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\raw_call29.txt | 7 | contains "SyntaxError: missing ) after argument list"
C4261 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\scan29.txt | 46 | contains "Display recovery, original response location"
C4262 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 16 | contains "首笔前先核共用日志"
C4263 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\HANDOFF_ADMIN28.md | 16 | contains "不能证明后续评分进程实载情况或文件始终未变"
C4264 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\HANDOFF_ADMIN28.md | 23 | contains "交接号与锁内预约号分开"
C4265 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 17 | contains "custodian_initial"
C4266 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\HANDOFF_ADMIN28.md | 22 | contains "旧快照第 22 行家目录卷低于原程序的 200 GB 底线"
C4267 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | 8 | contains "无预占和真实预检"
C4268 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\locate29_r2.txt | 70 | contains "断联只查原号"
C4269 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 67 | contains "未发前不构造或传送请求"
```
