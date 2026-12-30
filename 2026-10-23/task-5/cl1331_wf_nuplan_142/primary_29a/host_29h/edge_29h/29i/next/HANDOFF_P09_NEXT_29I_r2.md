# Wayformer nuPlan P09　29I 第二段第 3 项　241 写端装载与独占交接 [C1101][C1106]
Tier 1 - 首窗后才接入或把未核回的主件当成已交会影响正式作业。本件只交本机程序、确定的软件清单和自造边界证据 [C1101][C1150][C1151]。
Action: none
台北 2026-12-29 10:16。**补充分析，非登记终点。** 受托方先独立核对本目录 writer29i.py 和 DEPLOY29I.json 两件原字节，再按后者逐项提供 49 个软件成员。入口 load 和 run_once 可接原装载方注入的参数。手例已核撤回、迟到、既占、主件确认中断及禁止续用。241 现场部署、认证和实际回读仍未证。本次没有接站、创建服务、访问研究实物或凭证、读真值、评分或推送 [C1101][C1103][C1150][C1151][C1159][C1170][C1172][C1174][N01]。

## 0　第零步与承接范围 [C1101][C1153][C1159]

先查派单相邻回执。正文填时后摘要及回执自身与交来值逐字相合，末行 RESULT: PASS。再核原任命与 29I 第一段的两对正文、旁证，均记录相应正文填时后摘要并以同一通过行结束。统筹本机收件记录中 C4286、C4287 对应第一段原件。原任命仍把写端与 CL812 独立核回分开。原四项调整没有给本岗新增评分或标签权限。第一段只作本机定位，前件有关软件与位置的行政陈述没有被用作 P09 实装证据。上述理由在点名材料中未见相反原证 [C1101][C1102][C1103][C1106][C1107][C1108][C1109][C1110][C1122][C1153][C1159]。

采用核对纪律 v4 和第 07 版 research-core、research-analysis。两份技能与发布表前两行相合。保留原定位程序与原输入索引，本轮在 next 新增交件。29H 的主机、边界及受托资源约定继续有效。原人工联调只用于辨认调用顺序与参数，不据此指定现场服务地址。没有重跑原四件联调或改读端登记 [C1104][C1105][C1111][C1112][C1115][C1121][C1122][C1123][C1124][C1159][C1190][C1191][N01]。

## 1　交给装载方的程序和清单 [C1150][C1151]

**原字节与路径。** DEPLOY29I.json 的 versions 和 modules 逐条列出 T5 相对来源 source、包内键 member 及原 SHA-256。模块另列 role、module、slot、origin，按清单顺序装载。member 只作字典键，并不授权按路径读件。49 件由原 VERSIONS.json 和 48 份源码构成，清单及 writer29i.py 在这 49 件之外。本机 pins.tsv 和 records/deploy.txt 对应普通来源及逐项实测，独立复核可从源件重算。旧版本表固定 23 个角色，再接 7 件主机、写入、资源程序和 host13、P7。原 32 角色之外补齐 16 份直接或间接依赖，保留原表不动 [C1108][C1112][C1114][C1120][C1150][C1151][C1152][C1154][C1159][C1224][C1225][C1226][C1227][C1228][C1229][C1230][C1231][C1232]。

- **主机的 10 份依赖。** 依 chain、integration 和 ref22 的普通装载语句，取 r2 的 adapter 和 inpass、原 join_stats、audit22 的 fullpass、strata、points、wording、join22 及 exposure_r2、a13_r2。原目录 a13_22 下的同名 adapter.py 与 join22.py 只是探明不在该位置的相对导入候选。装载时用清单中 r2/adapter.py、audit22/join22.py 绑定同一 wf.r2 包，主机与 bands 共用 day_bands 对象。当前固定的是本机原字节，不追认早期动态取值就是部署版本 [C1116][C1117][C1118][C1150][C1151][C1152][C1159][C1170][C1172][C1231]。
- **S3 的 6 份依赖。** 沿 delta_r2 的原引用固定 cl240_core、cl474_core、cl485_core、report474、iso、s3。site.inputs.core 使用 cl485_core，其 ref.C 指向 cl240_placebo_truth_and_round2 版本。主分析 lib.core 另取 fit241/code/frozen/cl259 版。两者同名但摘要、用途和对象不同。lib.transfer 和 lib.cosine 分别取 transfer_join 和 cosine_join。溯源用的示例装载脚本本轮未执行 [C1114][C1119][C1150][C1151][C1152][C1159][C1170][C1172]。

**最小调用约定。** 由受托方在专用干净解释器中装入经外部认证的 writer29i.py。manifest 为原字节，members 为精确键集的 dict，每个值须为 bytes。只核清单时用 verify(manifest, members)。实际接入候选为 s = load(manifest, members)，它自行核清单、精确成员集合、每件摘要、原表及装载后的对象关系，直接从已核字节编译。命名空间被占、装载中断或已有装载均不补装。不会自动搜索部署路径、修改 sys.path 或创建受托服务 [C1150][C1151][C1159][C1170][N01]。

1. 在原授权的同一代内，受托方以 s.Binding、s.Scope、s.Assignment、s.Shape 组装经外部核过的原对象。调用 s.run_once(order=…, observed=…, scope=…, packs=…, day=…, services=…, producer=…, current=…, reader=…, host_budget=…, read_budget=…)。同一会话只准一次，返回值沿用 Host241.use。真实批次、独立观察、原系统输入、先前回执、目录、授权时段与两端同一时点的资源上限均须来自原方。不得把手例参数带入 [C1115][C1121][C1124][C1151][C1224][C1228][C1229][C1230]。
2. services 供 identity、enter(scope)、encode、ret.save、means.save、check_saved、predictions.check、open_new、open_means、scale 和 inputs。inputs 供 comparison、actual、roster、exposure_bytes、exposure_sha 的原域引用。roster 与 scope 的有序头分开。程序从已装软件绑定 host、p7 及 inputs 的 exposure、core、report、isolation、same_pass。物理租约由 enter 返回，沿用 binding、valid(binding, stage) 和 release()。本程序不签发身份、不构造替代源 [C1114][C1150][C1151][C1224][C1226][C1227][C1231][C1232]。
3. 受托方须保证同号目录唯一、不可换址、原子排他与落盘语义有效。原 Writer.begin 负责占号。current(order, stage, bill) 必须明确返回 True。producer.position(order) 必须在占号前、进入、安装和首发前都报告整数 0。位置须由原生产方在同一独占世代提供，覆盖检查到投递期间，禁止另一消费者抢先推进。安装生效才同步调用一次 producer.emit(accept)，核完整投递数，未决时保留原占用。进程内的锁不能替代跨进程的独占证明 [C1151][C1224][C1225][C1226][C1227][N01]。
4. 读端只接独立的 reader.identity 和 reader.lookup(binding, kind)，继续按原返回结构核回。只给绑定与用途，禁止用写端目录、文件内容或预期摘要代设登记。s.status() 仅提供状态、租约、流、主机状态、上次确认、待确认和最后见证。只有主机 RETURNED、pending 为空、末次确认 bilateral、见证 meter.returned、投递 DRAINED、归还 RELEASED 才允许正常返回。异常透传并保留 HOLD，不能据已落文件或状态字段自签收 [C1121][C1122][C1151][C1224][C1227][C1170]。

**真实接入仍缺的外证。** 原装载方须独立核解释器、NumPy、SciPy、安装身份和固定根。原签发与保管方须给出同批范围、可撤回授权、同号原子占用、原生产者位置及服务来源，主机与读端提供相同口径的资源证据。CL812 独立保管读端身份、实际查址、登记与回读。上述在本机均未核实。尚无本单可发的现场命令。下一接点是统筹将两份程序身份与外部来源逐项对齐，实际访问和评分须按原权限另办 [C1101][C1106][C1108][C1122][C1124][C1150][C1151][N01]。

## 2　验收计划、首次失误和增量结果 [C1157][C1168][C1174]

PLAN.tsv 逐行列 14 个性质的来源、正例、单错反例、脚本和运行前摘要。records/before.txt、records/after.txt 记录首轮八件不变。check_deploy.py 以 74 项本机绑定核来源，另对照两技能、三对旁证、原 23 角色、包内 49 个成员、路径与角色唯一性。原始输出 records/deploy.txt，退出 0。Python 3.9 语法解析和本机依赖可见性只指本机。新增差异见 added_next.diff [C1152][C1153][C1154][C1155][C1156][C1157][C1158][C1159][C1160][C1162][C1174]。

**按 E 处理的夹具首错。** cases_next.py 先装入 48 模块并走完五个原入口停点，随后在构造人工主机时因缺 Assignment 退出 1。首轮没有执行确认中断例。首错保留在 records/cases.txt。诊断程序 diagnose.py 只输出原行到 records/diagnostic.txt。人工命名空间未透传原类型。先记 records/v2/reason.txt，再另存 verify02.py。repair.diff 仅第 94 行补 api.Assignment，第 99、235 行把目录和记录改到 v2。原程序、原反例及预期不变 [C1104][C1155][C1161][C1162][C1163][C1164][C1165][C1166][C1167][C1174]。

修订计划 records/v2/plan.tsv 在运行前固定。台北 10:09:03 至 10:09:11 完整增量重验一次，退出 0，七件前后摘要逐件相合。原始输出 records/v2/checked.txt，记录逐条所见与预期。错误清单尾字节、缺一成员、错用同名核心、同进程再次装载均被拒。49 份原字节保持对象身份，48 个源码模块冷装成功。10 个独立手例均拒绝第二次进入，事件和状态保持原值 [C1150][C1151][C1166][C1168][C1169][C1170][C1171][C1174]。

- 原 Host241 及写入入口用纯造参数走到五处停点。起始撤回和迟到不占号。旧占用的文件身份、时间与大小保持。占用后在安装时撤回或位置推进均归还一次，保留原占号且无投递 [C1166][C1170][C1224][C1225][C1226]。
- 另五例用人工外层隔离新增控制。正常手例只返回占位符。发前迟到无投递。主件确认中断例单独使用原 Writer 和 Outputs 写入一个人工令牌，独立查询替身抛错，仅保留 attempt、primary.body、primary.commit。状态 HOLD，pending 为 primary，last_confirmed 为空，末见证 lookup.primary。人工终态尚有 pending 或归还不明均拒绝正常返回。未取真实回执，未验证完整评分路径、真实读端或整套往返 [C1151][C1166][C1170][C1225][C1227][N01]。

## 3　前提文件与破坏性命令扫描 [C1172][C1173][C1174]

本轮 Codex 执行与编辑记录快照在 records/commands.json。94 行文件按前提支持节号、背景或工具列明，另有五条背景或技能、15 个自造目录范围、37 条命令和 13 次仅新增编辑。以 prefix 加各条 cmd 还原。两处假定同目录文件的定位命令是第 6 条逐一 Test-Path，未遍历，实际来源另列。预期交付的本机文件无缺项。无站端命令、服务器读数或 SSH 记录。audit_next.py 退出 0，原样输出 records/audit.txt，所列命令头和五个新增 Python 文件的调用检查未命中所列破坏性或远端动作 [C1104][C1172][C1173][C1174]。

手核动态部分。writer29i.py 第 72、80 行编译和执行清单内已核的普通模块，137、198、216、234 行在本轮仅连接手例。两版夹具 99–105、180–186 行只在新建人工目录写入或列名，195–205 行只读本机软件或前项结果。replace 用于内存对象或字符串。扫描未覆盖解释器、第三方库与原工具内部，也未覆盖快照后步骤。此后仅新增底单、审计程序与输出、交接正文、相邻回执和核验记录并读回。原 v6 核验器按设计核普通件与相邻版本名。无站点动作或实物操作 [C1113][C1151][C1154][C1155][C1163][C1166][C1172][C1173][C1174][N01]。

SUPERSEDED-OK deploy.txt 本修订仅补明两件并列的用途。deploy.txt 记录 49 件软件清单的逐项核验和 RESULT: PASS，deploy_rc.txt 记录同次程序的外层退出码 0、时点和脚本摘要。两件互补，均须保留，后者不替代前者 [C1159][C1160]。
SUPERSEDED-OK host29h.py 取已核写端边界目录修订绑定，保持本轮原 Host241 行为 [C1121][C1224]。
SUPERSEDED-OK host13.py 取写端 HOST 常数固定的原件，按该件实际相对导入组装 [C1224][C1231]。
SUPERSEDED-OK p7.py 取写端 P7 常数固定的原件 [C1224][C1232]。
SUPERSEDED-OK pair_services_29h.py 只作原联调调用形状出处，不替代受托服务 [C1123]。
SUPERSEDED-OK chain.py 只取原 host13 装载位置与依赖次序 [C1116][C1231]。
SUPERSEDED-OK integration.py 只沿原 audit22 依赖来源，实际模块逐件另核 [C1117][C1152]。
SUPERSEDED-OK synthetic_r3.py 只取原 ref22 中 adapter 对应路径，不复跑示例 [C1118]。
SUPERSEDED-OK delta_r2.py 只取 S3 原有导入和核心关系，未调用原分析 [C1119]。
SUPERSEDED-OK pins.tsv 区分旧组合绑定和 next 独立清单，两者仅按各自原路径引用 [C1120][C1152]。

```claims
C1101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_PRIMARY_29I.md | e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31
C1102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NEXT_PRIMARY_29I.txt | 80e85a22fadbc76571a408fe5179f2dde9a1a9a528ba1a9eaeebd7be66d1c2c3
C1103 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1104 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1105 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C1107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C1108 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\HANDOFF_P09_29I.md | c490a9d9c74a9d963a3a728c06f243b21a5a9dbdb94d76957e6f3f5c26e16268
C1109 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\CLAIMS_HANDOFF_P09_29I.txt | a43940ea413327a7678becaa210038f87a2b7c4791daafaadf0757ccffbc71e3
C1110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\receive29i_a.txt | c6b1f8718b96a2276294f5753de34849deb6be70baf4623d72d55d9db453628d
C1111 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\locate29i.py | 2fef4263723fc6bce55a86315c1b8706f04a3af30eac8d0afcebbde739cd72b7
C1112 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\inputs29i.tsv | 96106a82c6f1b376896c9c4784223230cc8cd1d41d67eb6c3ce2eb7acdc0428d
C1113 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C1114 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\VERSIONS.json | 4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8
C1115 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\HANDOFF_P09_29H_r2.md | e0c7387eef99f1c47164a2e4d378dccd0ce79939a0b9968af7960400760a3bd3
C1116 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\chain.py | 1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f
C1117 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\integration.py | 9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311
C1118 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\synthetic_r3.py | f037bf1f90193a43c253f1778ec7050f76084543b32a3f511422e85b35019c22
C1119 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\delta_r2.py | 8fc77d02b95b39c201c7f94d095737638d0e6f598d53156fb9542d03966afab6
C1120 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
C1121 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\HANDOFF_P09_EDGE_29H_r2.md | 5d89f680ec7027e23ded90a81ec77673790d390cbc94a853a4d313bec75876f5
C1122 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\HANDOFF_P09_READER_EDGE_29H.md | 08054aaa82d4016ade347477f1b8b5372eee163c7a69a72f8c9fcad0dfa110e7
C1123 | sha | T5\cl_mainline_coord_resume_20261226\takeover\pair_services_29h.py | 55f88327c7777a759120cf79f5dc9f1cd73ae869639faef64feca5b2bef3715a
C1124 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\HANDOFF_P09_29G.md | bc3de955319e7c3c91102a797cf9a3b818ef68ccc77471ad0fa69235a4b986b7
C1150 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\DEPLOY29I.json | 34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7
C1151 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\writer29i.py | a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e
C1224 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\host29h.py | 6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65
C1225 | sha | T5\cl1331_wf_nuplan_142\primary_29a\file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C1226 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C1227 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1228 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\writer29d_py39.py | e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300
C1229 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\budget29d_py39.py | 6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa
C1230 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\resource29g.py | 5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5
C1231 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C1232 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\p7.py | 5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499
C1152 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\pins.tsv | 98e55aad1d77078f97207f1246d280e052cd936f6c184345543ea2884aba73b7
C1153 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\step0.txt | 382cbaf13c768e4e3e1f4410ebb03cabab05ca6cab9e24496039f6e37851e376
C1154 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\check_deploy.py | 5ff1636ac3b4869a1fc1afc8caac53ef6be02a895c637c584f52799a84c8f3a1
C1155 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\cases_next.py | cc2a482ee854cd275d818fdb105d3550bfdfca47e22c96f59c315574e860d4a1
C1156 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\added_next.diff | a1ea825174994f54ee8f8d26ad80e0bdf248b3dec1c1b089cab54bbe62695b4e
C1157 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\PLAN.tsv | d4242a50ccfc6a108de17d1321287e12c442b521eae24c77bff51937be48c815
C1158 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\before.txt | dcfee3cb91578f1481aa2d9cf8c8f00e49bb0439970150303f473d811137fac7
C1159 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\deploy.txt | 9692dcc5497cada65678d964789beebdc46c9e1d99f5b7602a39c168f2e705fc
C1160 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\deploy_rc.txt | 440ba74a7d0d65f83681c76acf9f7151b53d37792beb4034305768c3baf20074
C1161 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\cases.txt | bb8eae326b7f8c101b573494d946a74452aacc88f2034ec70c7f0ebbdcf29b03
C1162 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\after.txt | 5f701e08b181f67c4acb350f36ce87dc06336c3701a3b8e08b626bc80f50adf9
C1163 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\diagnose.py | 710b3582af110be064ff12b381050d9cdc0a8187c0944c1964e928a3c190ec89
C1164 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\diagnostic.txt | 84b8a6d1fc24ebddbbed42ebd511074f32da83fc636537fe7ead339e10e364a3
C1165 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\v2\reason.txt | 67b6a76ff67ee3ccb3c84c8e912e90c2d7095b4c70c1f679c60dac13fa88a00b
C1166 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\verify02.py | 0f8e5a1eec50de8fdc780f522b2ef39142e958b19f8c35e2217f6589ff52f7c6
C1167 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\repair.diff | 41eb5c584c5f897a8781a7deeccc4b7fcd246d0635d3097e565f44a1ee7bba52
C1168 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\v2\plan.tsv | d8764aa3c20bdeb7325c7afab4d46b550f8a26d83aa40ea1da5860fb704ddd12
C1169 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\v2\start.txt | 8001af16eec9f0194091e7880edf6bd30a413ed64bf3d002b2d7032a48514332
C1170 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\v2\checked.txt | 6536cfe589ccbcd44b97097290475fefddbecb5e2d1698d0b09830958c2f85d6
C1171 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\v2\end.txt | 2e6906b8718a6ab0d1c74979f6a092d097d7b6adac6b8a2dc9eeed37da310b4b
C1172 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\commands.json | 123ab3344116afb1ec3065f91701e4e205ca75bf29f5cea37c5574afdd823e1e
C1173 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\audit_next.py | 5b6cd42be37caf658e755e6655deff674363f4da85f1a4b54a6f760d63273929
C1174 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\records\audit.txt | d3c89b503a2519fd37f728bb759b2abc50b47afcdc34b87db5403b63f41671a7
C1190 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C1191 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本机工程交接。实际部署、身份、授权、外部登记、资源及研究访问均未核证。仅用自造手例，未触真实输入、评分或现场命令。
```
