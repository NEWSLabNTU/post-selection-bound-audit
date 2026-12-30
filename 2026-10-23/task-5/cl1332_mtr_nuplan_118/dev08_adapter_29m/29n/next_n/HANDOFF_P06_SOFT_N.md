# P06　06 首步软件出处与同进程候选交接 [C7600][C8190][C8191]
Tier 1 - 独立原件未齐。同一软件进程的结果只用于工程核对。把它当成评分进程或实际许可会误放行 [C8300][C8312][C8365]。
Action: none
台北 2026-12-29 14:04。第 07 版 research-core、research-analysis 及核对纪律 v4。主线 118 环境测量岗，仅在原会话交原统筹。本次没有接站、部署、真实装载、访问共用日志或研究输入、判定、评分或签发 [C13][C27][C1800][C4038][C8363]。

## 0　第零步与矛盾检查 [C8190][C8191][C8192][C8193]
本单填时后正文 e0514c4260ee8b36bb33e63d172bc46a84f79bec64a8b999d41c189597fb1ad6 [C8190]，相邻回执 b9d0c19516afbe049f1e4a0f5838b5a4d89de55a5ea3f0df3ecded018544d821 [C8191]。相邻存在、记录填时后摘要和末行通过，原岗任命与新增范围已逐项核对。依据三件已核与剩余来源待核可以同时成立。旧模块定位与真实加载之间仍有证据差距，符合补件理由。另一段开发 08 只补原引注后依原计划交验，既有证据复用，未见抵触本岗派发理由的原件 [C8195][C8196][C8036][C8037][C8311][C8316][C8317][C8277][C8278]。

## 1　最小范围及直接入口 [C8300][C8293]
优先交给原安装或发布保管方的是 records/ORIGIN_REQUEST_N.json 4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8 [C8293]。这是无执行能力的行政清单。只索取可独立归属的原安装、发布和对应部署依据。允许同一份经核原件覆盖多个职责，原件可按实际打包体系出具。统筹核其身份和来源后独立给标准化字段、原件字节和外给摘要。本岗获准普通件未明确指认解释器与两库的原安装人或 gate 的原发布人，不据观察记录署名推定 [C8301][C8302][C8303][C8304][C8305][C8358][C8359][C8360][C8361][C8332]。
- 安装九件。既有第 12803 号台北 12:01:06 至 12:01:07 见 Python 3.10.22 头、NumPy 2.2.6 与 h5py 3.16.0。原安装保管人只需把同一主机与前缀、版本、构建或分发身份、解释器别名与实际可执行文件和头文件、NumPy 入口和本机扩展、h5py 入口、两套 METADATA 和 RECORD 逐项对应到路径、实址和原摘要。旧程序的解释器与 NumPy 三项校验只补连续性，六项未获此前独立锁值。不能用同处再取样补原安装归属 [C8333][C6804][C8306][C8307][C8308][C4416][C6409][C5934][C8293]。
- 包外四件。原统筹已核 CL131 包入口、common、scoring 的工程版本，复用原行政输出第 38 行。cl149_gate 的目标 /home/thsxw/cl131/cl149_gate/cl149_gate.py 和既有 14560 字节及所见摘要载于清单第 32 至 39 行。CL131 A 清单原核只指到测试。请原发布或部署方给能归属的实际模块发布版本与原摘要、对应目标主机和该安装位置。核原发布摘要与既有长度、摘要一致才可接。旧路径连续性不补签历史 [C8036][C8037][C8301][C8314][C8315][C8334][C8360][C8371]。
- 包内十五件。第 12811 号台北 12:27:41 的控制身份、包内逐件匹配与包外静态结果可复用。统筹核其与原模板、独立版本和同版部署回执的对应。原本机参考和观测不会自行生成签认。未要求再做一次静态核对或新开同名观察 [C5597][C8330][C8331][C8332][C4063][C3206][C4607]。
- 本机入口 soft06_pc.py 74b6060e0db8847025eed0033d94c36419dec6ad479cdc3ddc15213eb881650e [C8281] 的 render 只在内存返回待核字节。binder 取 2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066 [C6411]，inputs 按其 SOURCES 十件以文件名给原字节，local_three 取 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c [C5832]，live 取 soft06_live.py 56b56079e11748040c89c71db5cc1a1ddd05ff513d6b0dac113b51f89203c352 [C8280]。base 为首支原标准输出，approval 沿 REVIEWED_ENV_29K.json 既定格式，须独立核签。另给 documents 按 installation、gate_release、deployment 给原件字节。新 projection 为统筹独核后的规范 UTF-8 单行 JSON，键排序、紧凑编码、单个 LF。scope、host、alias、versions、files、gate_size、documents 七键，files 为上述九加四件的 path、real、sha256，documents 为三种职责各自原件摘要。pins 单列 base、approval、projection 三个外给摘要。实际来源鉴定由统筹完成，本程序只核对应。预期缺件时不组装。新投影为候选接口，未代签或产生正式请求 [C8309][C8310][C8313][C8320][C8321][C8366][C8370][C6410][C6018][C6020][C5046][C4231][C3201]。
- 同进程范围限上述软件探针。原 observe 定位、核两库后，保留该解释器和模块表。在同一进程中核原扩展与两库对象、版本、路径及字节，按原清单导入十五加四件 Python 软件，逐件将执行事件的代码对象和固定源码编译结果比较，复核实际对象、文件、进程号和搜索路径。成功帧仅 SOFTWARE_ONLY_06。接收端 accept 重组原请求，核主机、原发字节、两个实际退出、两流摘要和唯一帧。原号、时窗、唯一性、正式放行另核 [C8316][C8317][C8318][C8319][C8322][C8323][C8324][C8325][C8326][C8365][C8367][C8368][C8369]。
- 边界。审计事件不能隔离导入时副作用，覆盖限清单指定对象，不证明全部传递依赖或原生库实际映射内容。执行前仍须审定各模块导入行为、工作环境、最终字节与独立放行，后续真实评分进程无凭据。本轮不发命令、不补测 [C8280][C8281][C8312][C8365]。

## 2　验收计划和原始输出 [C8290][C8291]
计划 5b12825c7b392ee9a08597256163575a0cca03e7005075786ccf8a8d99807469 [C8290] 及相邻回执 0336f2a654a1c04a5ab139023e109c08a6d0cd0554d4775e48567891b70a833c [C8291] 在首次运行前锁定。本目录 accept_soft_n.py 7a30a14e45264e6b38be9101f533a22e5e307bd591137555179cf69d591fdb31 [C8282]。脚本与两被验件前后相同。首跑退出 0，records/accept_soft_n.txt f47ef5d5fd0d92ed002060c75397eeafd12c51e33e4d1161e64957af31de73f2 [C8292]，共 85 个不同编号符合预期。文件摘要、写入回读与计数核对另记，未重复验收 29K [C8351][C8352][C8353][C8354][C8355][C8335]。
A　15 项静态身份和次序，原十件、安装范围和三件原核一致。单改头文件摘要转下行核拒 [C8346][C8334][C8337]。
B　30 项来源比较。分件与同份覆盖均能对应。单改长度、安装身份或部署引用拒收。实际安装、发布与部署文件均未冒填 [C8347][C8336][C8337][C8338][C8320]。
C　17 项虚构加载与过程约束。完整十九件通过，单缺末件事件、换代码、变进程号等分别拒收。未在主机挂全局钩子 [C8348][C8339][C8340][C8341][C8282]。
D　9 项内存组装。七个原始缓冲逐字保留，首五行不变，单变模板或扩展拒。虚拟观察下新增主调用退零。未启动原 shell [C8349][C8342][C8356][C8329]。
E　14 项合成收件。以固定合成请求代真实签发，核到单帧。单改评分声明或增加一帧均拒。没有用真实独核件跑通 render 与原站点，测试只覆盖本版增量 [C8350][C8343][C8344][C8345][C8357]。

## 3　前提和破坏性命令扫描 [C8294][C8295]
本会话扫描脚本 scan_soft_n.py 83436fc49c7d33b7b4b5e08502a528b248a4ae98277b8b980c470ee814cf2195 [C8294]，原样附 records/scan_soft_n.txt 03a7211081702f218bc0b33692ca5365b0e638c8d238dc79e01cb89005bb7aea [C8295]。范围从本单首次出现至扫描快照，66 条工具输入。五处偏移的七个词面命中分别为说明内的 SSH 和规则常量名称 RM。没有相应破坏性命令。逐行列前提、背景、工具和动态读取补列。第 0 节以派发及原核为前提，第 1 节据普通版本和原行政交接，第 2 节据计划和首跑原证。技能路径及本会话源见扫描末段。扫描后仅本单交接、文证及摘要读回。未列为本机应有而缺失的文件，独立凭据缺口按第 1 节范围限定，未扩查目录。旧号时间来自行政件，本单没有服务器命令或新增 SSH 记录 [C8362][C8363][C8364][C8211][C8212][C8183][C8184][C8240][C8241]。
E 单列。本地显示辅助曾把 C7760 行引用当成独立文件表键，触发 TypeError。原输入和首次输出、只打印原值的诊断、原因、新版和逐行差异、原范围单次回显均保留。只改为所指的 C5490 文件键，未变更检查或预期 [C8205][C8206][C8203][C8204][C8207][C8208][C8209][C8210]。

SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK HANDOFF_P06_DEPLOY_29L.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5597][C7600]。
SUPERSEDED-OK runtime06.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4607][C7600]。
SUPERSEDED-OK 01_s06_f3.in 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C3206][C7600]。
SUPERSEDED-OK HANDOFF_P06_BASE_29L.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6804][C7600]。
SUPERSEDED-OK HANDOFF_P06_29K.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5180][C7600]。
SUPERSEDED-OK bind131_29n.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5832][C7600]。
SUPERSEDED-OK PRIMARY_BIND_AND_PREP_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5878][C7600]。
SUPERSEDED-OK HANDOFF_P06_ENVPATH_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5934][C7600]。
SUPERSEDED-OK P06_REFERENCE_29H.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4063][C7600]。
SUPERSEDED-OK load29j.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6020][C7600]。
SUPERSEDED-OK witness.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C3201][C7600]。
SUPERSEDED-OK P06_BASE_29K.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6409][C7600]。
SUPERSEDED-OK P06_LOAD_29K.sh.in 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6410][C7600]。
SUPERSEDED-OK bind29k.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6411][C7600]。
SUPERSEDED-OK sources29j.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6018][C7600]。
SUPERSEDED-OK admin_link.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5046][C7600]。
SUPERSEDED-OK receive06.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4231][C7600]。
SUPERSEDED-OK request_r2.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4416][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5597 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C6804 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384
C5180 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C5934 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf
C8183 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_FIELD_29N_r2.md | 4dd2e203c17600ecc65ae5dec92d2d5a422e502913f8f3bdaf552c99e907b949
C8184 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_FIELD_29N_r2.txt | d085c70f05f54007750a5fac5e56aa342caed0896a202c5da8f8a50c2646b1b1
C8190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_08_P09_NEXT_29N.md | e0514c4260ee8b36bb33e63d172bc46a84f79bec64a8b999d41c189597fb1ad6
C8191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_08_P09_NEXT_29N.txt | b9d0c19516afbe049f1e4a0f5838b5a4d89de55a5ea3f0df3ecded018544d821
C8192 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\p06_next_zero_29n.py | ba38d9302cc434030afa6f76dfbb34b36b98e6054650641eb2f08d4075e6dbde
C8193 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\p06_next_zero_29n.txt | 0252bf81f81cc1443c4f614e9cf93af1877677a08b34abbe62416ded2a46cbd7
C8195 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\repair_issuer_n.py | 8d5f1df20e8942ab794c36607164aecfae125defe9bbc9c40c4f3b862020a3e1
C8196 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\repair_issuer_n.txt | ffa6b515f5e4bd8081467b8d91b2a22c1b1e1f93294009e562e04a4aec680988
C8203 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\diag_view_7760.py | 9d8ba5c612a71f7efdca1f820e95506862a99bc05fd7073ffef78ee1c70201b6
C8204 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\diag_view_7760.txt | fba451a3884dbff60609158a842a2f5c38c24138285e84fa86528b68b0e39652
C8205 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\view_7760_original.js | e0fb2f5805d5729291bfb050a87b4d55e611aeefd49a5c17a7bef42ff40defb9
C8206 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\view_7760_first.jsonl | 173f47da06cc579438861dcec03e0f3501dcae2da7ef931968226725e67e06c3
C8207 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\VIEW_REASON_7760.txt | 699c81c1ef6d567b6050b0f6b43ec0b8a599a33ec9f2a3d4393011f5830ed8da
C8208 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\view_7760_r2.js | ee3850a1217505218fe894931b7c25b3c09f1549a7bf20867fddf6502b02b3a1
C8209 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\view_7760.diff | 4c2cb13627ccad088216a07603e5b5070c0d3b3a19621209716e0f79b608e351
C8210 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\view_7760_r2.txt | 1160e30272b408dfd7a22092fa7e541b6764ae62d6272099d0d850114ee7c4a3
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C6020 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C6409 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7
C6410 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | ad96cf9205f8c56ec23c45ef1260b4afdff12afaafd5d8ff3dd05de5dafcec9d
C6411 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066
C6018 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\sources29j.py | c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C4231 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C8211 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\scan_join_res_n.py | 3b4e25d246f55f18d3f4850ec9a08cc4084b9ad70abe55206c7ebc0f364149fc
C8212 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_join_res_n.txt | 3c7ea2904adfc1bb3d41277397b9f95e95cda3ab0ab4fbf5a8fa2b9999018484
C8240 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_RESOURCE_N.md | c12a3dd0f170b94d39f9525153429c2765f228d4ea0c82a92b12f4cf6ba00a32
C8241 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_RESOURCE_N.txt | f575c9cd948fcc67bf8658678741bbe3764edaf83c7ef062f7311c357df6d61f
C8277 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136
C8278 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_08_N.txt | a07d6aa799aceec9a4c5385f2e8b6ed585f92a95befe0c5b2fdb4cf99313a732
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C8280 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_live.py | 56b56079e11748040c89c71db5cc1a1ddd05ff513d6b0dac113b51f89203c352
C8281 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 74b6060e0db8847025eed0033d94c36419dec6ad479cdc3ddc15213eb881650e
C8282 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\accept_soft_n.py | 7a30a14e45264e6b38be9101f533a22e5e307bd591137555179cf69d591fdb31
C8290 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\PLAN_SOFT_N.md | 5b12825c7b392ee9a08597256163575a0cca03e7005075786ccf8a8d99807469
C8291 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_PLAN_SOFT_N.txt | 0336f2a654a1c04a5ab139023e109c08a6d0cd0554d4775e48567891b70a833c
C8292 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | f47ef5d5fd0d92ed002060c75397eeafd12c51e33e4d1161e64957af31de73f2
C8293 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8
C8294 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\scan_soft_n.py | 83436fc49c7d33b7b4b5e08502a528b248a4ae98277b8b980c470ee814cf2195
C8295 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_soft_n.txt | 03a7211081702f218bc0b33692ca5365b0e638c8d238dc79e01cb89005bb7aea
C8036 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 5 | contains "仍缺 cl149_gate"
C8037 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 38 | contains "INDEPENDENT_LOCAL_3"
C8300 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_08_P09_NEXT_29N.md | 5 | contains "本版同进程仅软件加载候选和实际独立来源"
C8301 | line | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | 14 | contains "a test at line 23"
C8302 | line | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | 15 | contains "independent build or deployment record"
C8303 | line | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | 16 | contains "trusted installation record"
C8304 | line | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | 17 | contains "Independent history for that build remains open"
C8305 | line | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | 19 | contains "One authenticated installation record"
C8306 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 16 | contains "未导入两库或业务模块"
C8307 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 17 | contains "包外四件只说明与前次字节一致"
C8308 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 18 | contains "未把本次观测当作此前独立锁定值"
C8309 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 25 | contains "由统筹核原安装与部署后独立给出"
C8310 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 26 | contains "程序只能比对两个已核输入和固定原件"
C8311 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 32 | contains "其余 15 件包内和四件包外只定位并核字节"
C8312 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 33 | contains "真实评分进程实际加载仍无证明"
C8313 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\bind29k.py | 107 | contains "def verified(files, first, approval, first_pin, review_pin)"
C8314 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 18 | contains "/home/thsxw/cl131/cl149_gate/cl149_gate.py"
C8315 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 19 | contains "14560"
C8316 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 29 | contains "module=import_module(name)"
C8317 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 38 | contains "PathFinder.find_spec(name,search).origin"
C8318 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 128 | contains "resolved_only=runtime.INNER+runtime.OUTER"
C8319 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | 43 | contains "result['scoring_process_attested'] is False"
C8320 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 38 | contains "def reviewed_sources("
C8321 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 92 | contains "env=orig.verified("
C8322 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_live.py | 81 | contains "code==ref and name not in events"
C8323 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_live.py | 87 | contains "set(events)==set(required)"
C8324 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_live.py | 90 | contains "os.getpid()==stamp[0]"
C8325 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 106 | contains "actual==encode(expected)"
C8326 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 110 | contains "def accept("
C8329 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_LOAD_29K.sh.in | 54 | contains "files, envelope = __P06_PAYLOAD__"
C8330 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | 4 | contains "包内 15 件逐件匹配"
C8331 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | 18 | contains "STATIC_OBSERVATION_ONLY"
C8332 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | 19 | contains "独立认可仍由统筹核安装或发布方出处"
C8333 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 12 | contains "编号 12803"
C8334 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 43 | contains "A.gate identity observed"
C8335 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 45 | contains "request readback observed"
C8336 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 56 | contains "B.gate_size observed gate release expected gate release"
C8337 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 60 | contains "B.identity.header observed header correspondence"
C8338 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 75 | contains "B.single document observed"
C8339 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 77 | contains "C.event observed actual executions"
C8340 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 78 | contains "C.code observed executed code"
C8341 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 80 | contains "C.pid observed same process"
C8342 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 100 | contains "D.mock main rc observed 0 expected 0"
C8343 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 102 | contains "E.receipt observed SOFTWARE_ONLY_06"
C8344 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 111 | contains "E.scoring_process_attested observed exact frame"
C8345 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 115 | contains "E.second frame observed exact frame"
C8346 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 116 | contains "COUNT A observed 15 expected 15"
C8347 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 117 | contains "COUNT B observed 30 expected 30"
C8348 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 118 | contains "COUNT C observed 17 expected 17"
C8349 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 119 | contains "COUNT D observed 9 expected 9"
C8350 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 120 | contains "COUNT E observed 14 expected 14"
C8351 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 121 | contains "COUNT distinct observed 85 expected 85"
C8352 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 142 | contains "RESULT: PASS"
C8353 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 122 | contains "post C8280 observed"
C8354 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 123 | contains "post C8281 observed"
C8355 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\accept_soft_n.txt | 141 | contains "self observed"
C8356 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\accept_soft_n.py | 348 | contains "ns.observe=lambda"
C8357 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\accept_soft_n.py | 357 | contains "pc2.render=lambda"
C8358 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 2 | contains "REQUEST_ONLY_NO_RELEASE"
C8359 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 25 | contains "file identity = path, real, sha256"
C8360 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 37 | contains "original release identity and module digest"
C8361 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 59 | contains "allow_one_record_covering_all"
C8362 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_soft_n.txt | 77 | contains "call count 66 lexical flags by byte offset"
C8363 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_soft_n.txt | 458 | contains "No network request"
C8364 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_soft_n.txt | 461 | contains "test tool C8282"
C8365 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_live.py | 93 | contains "scoring_process_attested=False, authorized=False"
C8366 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 87 | contains "def render(*, binder, inputs, live, local_three, base, approval, projection, documents, pins)"
C8367 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 118 | contains "meta['stderr_sha256']==sha(b'')"
C8368 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 83 | contains "frame=extra.collect(prior,envelope,proof)"
C8369 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_live.py | 91 | contains "library replacement"
C8370 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 53 | contains "deployment binding"
C8371 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\soft06_pc.py | 70 | contains "gate release"
```
