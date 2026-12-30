# 开发 06 原保管、对账和临发观察候选　30J [C6700][C6701][C6720][C6721]
Tier 1 - 原 118 环境与受托保管岗交统筹。仅对账接口、原工程依据及本机合成，无任何实际发令 [C6750][C6753]。
Action: none
台北 2026-12-30 13:51。交第 2 节候选 P06_JOIN_30J.sh.in，24141 字节，SHA-256 为 c7991e9e893c7fc68a45abd6da0e4224386e4a370bba1c8a897c2a3658554d29。合成按前段 31 项和续段 6 项合计 37 项通过。仅原环境一笔候选，临发前仍须绑定日志路径、核最终字节及独占现场令。第 4 节保留所有首错。未取业务日志正文或实物，未预约，未转授权 [C6882][C6881][C6925][C6926][C6945][C6927][C6750][C6751][C6753]。

## 第 0 步　原令与权限 [C6700][C6701][C6720][C6721]
沿第七版双技能和 v4。两次先核相邻回执存在、末行、填时后正文及其记录摘要。本岗测量环境，统筹独管日志。第一项所据两颗软件独核和原交接相符，本岗不复跑原审。核对程序 zero_join_j、sources_join_j、interface_join_j、zero_slots_j、owner_offline_j 及 records 下同名文本随附。未发现与本项冲突的凭据 [C7012][C7013][C7014][C7015][C6702][C6703][C6704][C6705][C6430][C6431][C6715][C6716][C6718][C6719][C6802][C6803][C6728][C6729][C6776][C6777]。
负责人原答“批准，仅限 06 这一笔判定”。依 P06_AUTH_30J 第 5、6 行，将 OWNER_06_F3_30J.json 与 ASK_06_H.json 及其交接并列，限定开发 20261006 的 01_s06_f3，minimum_usability_gate，原 795 窗一次。批复用途由正式单和申请共同定位，原答文件、原申请和签发凭据分别使用。没有评分、其他颗、明细或重复读取许可。本人原文留在原域，共用 SSH 不带入。该决定更新原先尚待本人决定一项，临发取证与启动仍需各自确令 [C6752][C6753][C6722][C6723][C6724][C6725][C6729][C6771][C6772][C6751]。

## 第 1 节　保管责任和锁内口径 [C6304][C6111][C6279]
- 负责人已亲批这一笔。按 29H 原任命第 12 行及 30J 两令，原统筹保管权威日志、两端初始对账、接收和时段，并独核签发程序、软件部署与导入。按 records/mandate_g.txt 第 4 行，MTR nuPlan 118 原岗持 06 和 07 的受托执行保管职责，兼本笔环境测量。该任命没有把日志正文交给本岗。原版本岗负责工单和原软件合成。角色已定，本岗尚未收到该笔锁内头、独占和实件认证 [C6102][C6103][C6279][C6763][C7015][C6939][C6940][C5028][C5101][C5102][C6933][C5800][C5801][C6934][C6752][C6726][C6727][C6935][C6938]。
- 本岗受托程序为本目录 keeper06.py，工单 keeper_pin 取 a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a。行政审核中的保管投影另算。沿 30I 首笔 custodian_initial，prior 为空。先核独立授权、环境及两端原证再由原接口装配 site、request、admission、spec 与 worker。真实预约、入口、访问、退出和同号核销只在原步骤产生。本次未签发或调用 [C5016][C5047][C5048][C6430][C6431][C6950][C6951][C6952][C6953][C6954][C6955][C6956][C6936][C6937][C6960]。

1. T5 下 cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py 第 67–84 行为写端 log_row。第 68–70 行以 UTF-8 读写方式取 LOCK_EX 后读既有全文。第 73–75 行合并以下两种显式编号，按十进制整数取最大，无号取零。原表按行首竖线后的数字和后续反引号用途 scoring 或 minimum_usability_gate 匹配，标题按行首一至六个井号后“第 数字 条”匹配。空白照原正则，保留 re.M。不能按行数、末行或共用 SSH 号猜 [C6304][C6376][C6377][C6378][C6379][C6380][C6381][C6382]。
2. 统筹只读核头按两端各自同一稳定原件和同一锁内快照取 last、length 和 prefix。last 为上述最大值，length 是全部既有前缀原字节数，prefix 是对应原字节的 SHA-256。不要先转换换行再算字节。核实锁内对象与现用文件同一身份。两端三项逐项相等且站端长度相等才可交。只交行政投影和独立认证来源，原件、正文与凭据仍由保管人控制。这个阶段禁止调用会写入的 log_row [C6102][C6103][C6112][C6117][C6280][C6281][C6282][C6762][C6763][C6383][C6384][C6430]。
3. 接口为 cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py 的 receive(admin, desk, entry, route, packets, independent, holder_authority)。第 75–87 行收 scope、recipient、kind、origin、body，另收 receipt、projection、origin、group。receipt 取来源原件摘要，projection 由独立方按 admin_link.pin 核同一投影。首步 recipient 为 MTR nuPlan 118 原岗。第 141–164 行核 holder_authority 的 recipient、custodian、pc_log_id、origin、evidence、group。initial.body 含 custodian、pc_log_id、pc_head、station_head、station_log。独立 log_meta.body 须 regular 为真，余下 real、dev、inode、length、writable 与 station_log 完全相符。第 197–214 行要求同组、不同 origin、不同 receipt，齐全也只到 PAIR_ONLY。没有保管方来源不能自行填实 [C6111][C6112][C5046][C6280][C6281][C6282][C6283][C6757][C6761][C6762][C6535]。
4. 同一有效批次再接原成本及双卷，volume29j.py 第 172–192 行 Volumes.receive_first 只给 PC_LAYOUT_ONLY。按实际设备、承诺号和费用类型扣未体现额，冲突就停。日志增量必须有独立计量且归实卷，控制开支归 home。原 29J 规则有效。临发用另核原件及有效期覆盖两轮至决策时点，沿 review_first 接 entry29.review_06。真实请求摘要、六件回读和另外授权的同精度历史核对不能提前填 [C6123][C6129][C6110][C6100][C6101][C6764][C6284][C6287][C6288][C6758][C6766][C6430]。
5. 独占写入安排要从初核保持至同号核销。预期 station 为锁内已核末号加一，交原 keeper06.checkout。原程序只核正整数并将其留入保管记录，未在业务写锁内原子比较预期号。不能在启动方另持会阻断原进程取锁的文件锁。若身份、头、独占或时段变化即停。真实预约仅由第 109–115 行 open_access 在打开前调用 log_row，写 reserved_before_open，flush 与 fsync。第 128、142 行的访问记录、最终事件和预约同号核销。异常留原号，不能补发 [C5016][C6304][C6392][C6393][C6382][C6385][C6386][C6387][C6388][C6389][C6390][C6537][C6726][C6727]。

## 第 2 节　一次临发采集的新增部分，未发 [C6730][C6731][C6732]
- 直接交本目录 P06_JOIN_30J.sh.in。records/resume_e1_j.txt 第 119 行给出从 T5 按原口使用的完整命令，下一行是未绑定模板的摘要和字节数。模板仅留一个 @@CUSTODIAN_REAL@@。用 pack_join_j.bind(draft, draft_pin, real, real_pin) 绑定，在原域另存最终目标并核最终字节和命令。只接受统筹明确给定的该文件绝对实址及独立摘要，未填时入口退 41。没有接入任何业务许可或日志内容 [C6882][C6881][C6924][C6925][C6941][C6942][C6943][C6794][C6903][C6730][C6745][C6753]。
- pack_join_j.py 第 66、67 行是拟用的 T5 相对路径和完整命令格式。绑定后目标为本目录 P06_JOIN_30J.sh，未生成正式件。只按共用原包装器、241、单脚本和 90 秒窗口参数准备。第 111 行 bind 只接受审定稿和保管方在受控域确认的实际绝对文件名及其 UTF-8 无附加换行的独立摘要。原 prepare.py 第 114 行和未签模板没有给可直接使用的实址。原号、原命令与授权时窗均不沿用，模板摘要不能充作实发摘要 [C6731][C6793][C6794][C3895][C5013][C6759][C6717][C6769][C6754][C6712][C6713][C6753]。
- 方案复用原静默帮助首句、首笔真实工单的线程、空 CUDA、解释器和三处包根。只取原 witness 的 measure 及前置定义、原 disks06 既有两轮，间隔一秒。观察运行表与独立 06H 原表逐项相同才返回。控制根只逐级取目录属性、权限及 attempt 是否缺席。日志只对指定单件作常规性、写权和身份元数据观察，前后相比。无目录枚举、控制正文、标签、账本或历史属性读取。控制根元数据仍须统筹核保护和独占，不能仅凭不存在 attempt 认定未用 [C6113][C6223][C6756][C6765][C8627][C5010][C5811][C6315][C6319][C6770][C6730][C6796][C6797][C6798][C6799][C6754][C6755][C6766]。
- receive_join_j.py 的 receive 拟核原包装器、原请求、实退、两流、同号记录、时窗及唯一行政帧，给 disks、runtime_observed、log_meta。final_inputs 只将同一观察接到已批 scope 和实际回读请求，供独立原审使用。无授权、签发、实测或业务能力。原版本岗的 material_30i.request、site 与 materialize 保持原分工。本岗不代填本人、签发方、日志或版本方的字段 [C6732][C6795][C6111][C6129][C6726][C6727][C6753]。

## 第 3 节　开发 08 和留出，未复测 [C6706][C6707][C6710][C6711]
- 既有双账生产、同颗选择和 I01 双索引等可复用。C1 缺生效登记、核定入口包和实装对应。C2 缺正式映射与 CL807 规范序列比对。C5 缺同颗非演练登记及五输入分组装配核回。三项彼此独立。C3、C4 须接原次序明细、非零有效支持、查因及裁定的真实同源凭据。S1、S2 另核装批比较和实存处置。两句已签，原次序、装批超线及精度未过均保留，未获判定和评分放行 [C6778][C6779][C6780][C6781][C6782][C6783][C6784][C6785][C6786][C6752]。
- 留出沿原分工。三颗开发评分、锁定差值、策略和口径页等尚未在本岗本次材料中核齐。保留旧容量观察时点，不作新时点可放置的依据。不推断站端存否，不调留出验证 [C6768][C6710][C6711][C6708][C6709]。

## 第 4 节　验收计划、首错与分段续验 [C6733][C6734][C6735]
- 计划 PLAN_JOIN_30J 和原相邻回执先过。原 accept_join_j.py 及其计划固定 37 项。首次运行 A1 至 D13 的观察与预期留在 records/accept_join_j.txt，第 73 行后进入 D14，原入口在 Windows 替身退出 41，未到后续 D15 和 E 组。原程序和首出不动，未标通过，未生成可发件 [C6733][C6734][C6735][C6736][C6737][C6738][C6787][C6788][C6791]。
- diag_join_j.py 只打印手例原值，未再调用入口。第 75 行按 os.path.normpath 检查手例。不完整的替身仍沿 Windows 路径规则，等值为假，POSIX 原值等值为真。首拒留存。首稿建议另版仅在手造 runner 上绑定 POSIX 路径语义，保留路径、输入、原守卫、产品字节和全部预期。由于在正式验收中触发被验入口守卫，先报核，不以合成代实发 [C6739][C6740][C6789][C6790][C6791][C6792][C7012]。

- D14 处置经核准。原首验草稿 FIRST_JOIN_30J.md 只留作当时停报，不作有效交接。fix_join_fixture.py 先核派单、原件、原计划和首错。差异见 records/fixture_j.diff。新夹具 accept_join_j_posix.py 只给原手造模块补 posixpath。第 74、75 行的 D14、D15 分别得到预期帧和退 41。A 至 D 共 31 项相符。E1 首次进入原 _sample 时出现 AttributeError，未到该项核对，终端退 1。全部留原件 [C6743][C6863][C6864][C6900][C6901][C6865][C6866][C6867][C6868][C6902][C6903][C6904][C6948][C6744][C6745][C6931][C6932]。
- 独立诊断工具的第一次异常单列。diag_join_j_e1.py 第 37 行多行分组缺左括号，解析时报错，未生成 records/diag_join_j_e1.txt。随后的读回因缺文件失败，外层对空结果取片也报错。终端原证保留，raw_diag_helper_j.py 取原值和本会话这次输出，目录列名命令及原件列表见 records/readback_fixtures_j.txt 第 76 至 78 行。按 v4 E 先存 records/diag_j_e1.delta.txt，只补一个左括号，另版 diag_join_j_e1_v2.py 按原范围一次输出原值，此工具没有执行验收或发站 [C6869][C6870][C6871][C6872][C6961][C6962][C6873][C6874][C6875][C6928][C6929][C6930][C7012]。
- 原值见 records/diag_join_j_e1_v2.txt 第 19 至 35 行。夹具第 205 行误传 None，原 entry29.py 第 57 行需 desk.PARENTS。同夹具第 224 行已有按配置传双父目录的写法，原双卷程序与配置的两个父目录一致。续令只准修这一处。fix_e1_j.py 先核相邻回执、派单、计划、两版和现场程序。按 records/fixture_j_e1.diff 只换误传的参数。新夹具 accept_join_j_e1.py 验前和验后摘要为 a2b55c7b74ec1bd3f68932045d466cc17d688e5e932e46c39f56407029f39898。原 37 项、输入、预期和产品均保留 [C6875][C6908][C6909][C6910][C6911][C6947][C6949][C6113][C6117][C6129][C6876][C6877][C6912][C6913][C6914][C6915][C6878][C6879][C6946]。
- 按续令从 E 组接起。resume_e1_j.py 以 30e4f3edf6af36fa7f9e1d0532fad230b097478c955e305e6c5a4cc32175e34a 固定，取前段同一输出逐字比对 31 行，重建相同手造输入，只运行新夹具的 E1 至 E6。原 512、1024 手例及 PAIR_ONLY 相符，四个反例按原判据拒绝，脚本与所用原件前后核符。记录第 111 至 120、143 至 155 行列实值、预期和总数。这里不授予任何真实判定、评分或现场权限 [C6880][C6881][C6916][C6917][C6918][C6919][C6920][C6921][C6922][C6923][C6924][C6925][C6926][C6927][C6945][C6946][C6753]。

## 第 5 节　前提和破坏性命令扫描 [C6741][C6742]
附本会话 Codex 原记录第 37010 至 37565 行的底单 records/scan_join_j.txt，逐件标前提、节号、背景和工具。命令 66、调用 74、编辑 22，分类交叠，未解析零。九处词面事件为原说明、一次独立资源请求及其重复记录、模板和扫描文本。没有 P06 现场调用、删除或发信号。仅并行 P12 的第 12896 号有现场命令，单独底单与行范围见原交接。本次只在本岗已点名目录非递归列交接名。扫描后手补扫描器自身、原文和回执核回、本文与相邻回执及原文证门操作。门按自身设计读取引用与自有依赖。未就任何现场文件作不存在的推断 [C6773][C6774][C6775][C6815][C6860][C6861]。

续扫同一会话第 37566 至 37902 行，见 records/scan_join_end_j.txt。命令 45、调用 44、编辑 12，分类交叠，未解析零。四次调用共五处词面命中，均为引证、说明或扫描器文本，无新增站端命令或破坏性操作。前提、工具、背景逐行见两份原扫描，未生的诊断输出和自动读回错误见第 4 节。续扫之后手补扫描原件的读回、本文及引证生成、原文证门、同名输出和相邻回执读回。仅本会话可见操作，不作其他会话或系统全局断言 [C6883][C6884][C6963][C6964][C6965][C6966][C6967][C6744][C6745]。

SUPERSEDED-OK P06_JOIN_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6700]。
SUPERSEDED-OK CLAIMS_P06_JOIN_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6701]。
SUPERSEDED-OK P06_AUTH_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6720]。
SUPERSEDED-OK CLAIMS_P06_AUTH_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6721]。
SUPERSEDED-OK P06_JOIN_30J.sh.in 只引用本单指定原版及其对应角色，旧许可不沿用 [C6882]。
SUPERSEDED-OK resume_e1_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6881]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK zero_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6702]。
SUPERSEDED-OK zero_join_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6703]。
SUPERSEDED-OK P06_pair_30i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6704]。
SUPERSEDED-OK P06_pair_30i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6705]。
SUPERSEDED-OK HANDOFF_P06_CONTROL_I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6430]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_CONTROL_I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6431]。
SUPERSEDED-OK sources_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6715]。
SUPERSEDED-OK sources_join_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6716]。
SUPERSEDED-OK interface_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6718]。
SUPERSEDED-OK interface_join_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6719]。
SUPERSEDED-OK zero_slots_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6802]。
SUPERSEDED-OK zero_slots_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6803]。
SUPERSEDED-OK owner_offline_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6728]。
SUPERSEDED-OK owner_offline_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6729]。
SUPERSEDED-OK OWNER_06_F3_30J.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6722]。
SUPERSEDED-OK ASK_06_H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6723]。
SUPERSEDED-OK HANDOFF_FIRST_06H_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6724]。
SUPERSEDED-OK CLAIMS_HANDOFF_FIRST_06H_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6725]。
SUPERSEDED-OK access_io.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6304]。
SUPERSEDED-OK receive06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6111]。
SUPERSEDED-OK P09_P06_APPOINTMENTS_29H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6102]。
SUPERSEDED-OK CLAIMS_P09_P06_APPOINTMENTS_29H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6103]。
SUPERSEDED-OK mandate_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5028]。
SUPERSEDED-OK MTR_WF_ENGINEERING_30H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5800]。
SUPERSEDED-OK CLAIMS_MTR_WF_ENGINEERING_30H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5801]。
SUPERSEDED-OK HANDOFF_P06_30I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6726]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_30I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6727]。
SUPERSEDED-OK keeper06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5016]。
SUPERSEDED-OK HANDOFF_KEEP_G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5047]。
SUPERSEDED-OK CLAIMS_HANDOFF_KEEP_G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5048]。
SUPERSEDED-OK ADMIN06_29D.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6112]。
SUPERSEDED-OK PREFLIGHT_241.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6117]。
SUPERSEDED-OK admin_link.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5046]。
SUPERSEDED-OK volume29j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6123]。
SUPERSEDED-OK entry29.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6129]。
SUPERSEDED-OK desk29j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6110]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6100]。
SUPERSEDED-OK CLAIMS_P06_VOLUME_ORDER_29J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6101]。
SUPERSEDED-OK probe_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6730]。
SUPERSEDED-OK pack_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6731]。
SUPERSEDED-OK receive_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6732]。
SUPERSEDED-OK readback_fixtures_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6745]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3895]。
SUPERSEDED-OK prepare.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5013]。
SUPERSEDED-OK 01_s06_f3.request.in 只引用本单指定原版及其对应角色，旧许可不沿用 [C6717]。
SUPERSEDED-OK P06_DISKS_ORDER_29I_r6.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6712]。
SUPERSEDED-OK CLAIMS_P06_DISKS_ORDER_29I_r6.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6713]。
SUPERSEDED-OK disks06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6113]。
SUPERSEDED-OK P06_DISKS_29I.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C6223]。
SUPERSEDED-OK WORKER_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8627]。
SUPERSEDED-OK witness.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5010]。
SUPERSEDED-OK RUNTIME_06H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5811]。
SUPERSEDED-OK REFERENCE_06I2.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6315]。
SUPERSEDED-OK CONTROL_06I2.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C6319]。
SUPERSEDED-OK HANDOFF_08_N.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6706]。
SUPERSEDED-OK CLAIMS_HANDOFF_08_N.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6707]。
SUPERSEDED-OK DISPATCH_MTR_08_HELDOUT_29M.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6710]。
SUPERSEDED-OK CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6711]。
SUPERSEDED-OK HANDOFF_FIELD_29N_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6708]。
SUPERSEDED-OK CLAIMS_HANDOFF_FIELD_29N_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6709]。
SUPERSEDED-OK accept_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6733]。
SUPERSEDED-OK PLAN_JOIN_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6734]。
SUPERSEDED-OK CLAIMS_PLAN_JOIN_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6735]。
SUPERSEDED-OK gate_PLAN_JOIN_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6736]。
SUPERSEDED-OK accept_join_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6737]。
SUPERSEDED-OK terminal_accept_join_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6738]。
SUPERSEDED-OK diag_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6739]。
SUPERSEDED-OK diag_join_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6740]。
SUPERSEDED-OK FIRST_JOIN_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6743]。
SUPERSEDED-OK fix_join_fixture.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6863]。
SUPERSEDED-OK fix_join_fixture.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6864]。
SUPERSEDED-OK fixture_j.diff 只引用本单指定原版及其对应角色，旧许可不沿用 [C6865]。
SUPERSEDED-OK accept_join_j_posix.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6866]。
SUPERSEDED-OK accept_join_j_posix.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6867]。
SUPERSEDED-OK terminal_accept_join_j_posix.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6868]。
SUPERSEDED-OK readback_fixtures_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6744]。
SUPERSEDED-OK diag_join_j_e1.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6869]。
SUPERSEDED-OK terminal_diag_join_j_e1.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6870]。
SUPERSEDED-OK raw_diag_helper_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6871]。
SUPERSEDED-OK raw_diag_helper_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6872]。
SUPERSEDED-OK diag_j_e1.delta.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6873]。
SUPERSEDED-OK diag_join_j_e1_v2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6874]。
SUPERSEDED-OK diag_join_j_e1_v2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6875]。
SUPERSEDED-OK fix_e1_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6876]。
SUPERSEDED-OK fix_e1_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6877]。
SUPERSEDED-OK fixture_j_e1.diff 只引用本单指定原版及其对应角色，旧许可不沿用 [C6878]。
SUPERSEDED-OK accept_join_j_e1.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6879]。
SUPERSEDED-OK resume_e1_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6880]。
SUPERSEDED-OK scan_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6741]。
SUPERSEDED-OK scan_join_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6742]。
SUPERSEDED-OK scan_30j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6815]。
SUPERSEDED-OK HANDOFF_P12_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6860]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6861]。
SUPERSEDED-OK scan_join_end_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6883]。
SUPERSEDED-OK scan_join_end_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6884]。

```claims
C6700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_JOIN_30J.md | 8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5
C6701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_JOIN_30J.txt | 3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec
C6720 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_AUTH_30J.md | f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672
C6721 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_AUTH_30J.txt | 2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a
C6750 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_JOIN_30J.md | 5 | contains "一次短口准备原双卷"
C6753 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_AUTH_30J.md | 6 | contains "现场命令另核发"
C6882 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\P06_JOIN_30J.sh.in | c7991e9e893c7fc68a45abd6da0e4224386e4a370bba1c8a897c2a3658554d29
C6881 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 129cf0d4fcd893c64f5981f2f373e8007c80a1785040656ec8998b4f74fc4a33
C6925 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 120 | contains "BYTES 24141"
C6926 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 143 | contains "total covered observed= 37 expected= 37"
C6945 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 153 | contains "SUMMARY previous 31 plus current 6."
C6927 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 155 | contains "RESULT: PASS"
C6751 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_JOIN_30J.md | 7 | contains "本件不放行接站"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6702 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_join_j.py | 3f51ae2acfa8253c52a8b0e78ca8b0c9c7b42c02eb89739da1a0c06eb83fe687
C6703 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_join_j.txt | d5ee4233737fb4fda4a5d409a2297fd9dda2f0c39cccd6a57624c1c913ede8be
C6704 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P06_pair_30i.py | 0a2dbb696021a38846bf3f5b90bf1f0b1a7db0271317fe7d8dfceeba90aaf27c
C6705 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P06_pair_30i.txt | e8fdc23c415069c8193872a8f71d7964a3d8ec8d1bf1ccc5481548adb03da2e6
C6430 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673
C6431 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P06_CONTROL_I.txt | e55f727a7ec280f21da09766407d29094a7c2eb4d47a053aa99df402faae2b01
C6715 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\sources_join_j.py | 3bd58a037f755a31caf4e80320f0a24ae3e50dbaabca8da15f3037ee75a33aca
C6716 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\sources_join_j.txt | 9a7121a0a6c489adde79ecfa060a8ef00b1134beb383223eaf854ae753ab929b
C6718 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\interface_join_j.py | 50e6dbe1a0a16be13e0fb3d6b52fd615d6a7852442ea26f8ebac2da866a6cc78
C6719 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\interface_join_j.txt | 7c0d945c9ba28bebfecbd4482eb281cd6fc3defb886f831458f4fb476f1fc5a4
C6802 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_slots_j.py | eb78274927650799ee41a5874f75ca62c17316b2dc68bce7b5167fd36e35eb2e
C6803 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_slots_j.txt | 58d523fd20aa8dd51ed761b9bd240b1041c5ac10264831a2edec4b0be46a6540
C6728 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\owner_offline_j.py | c12699055e496471d74f090efb2568022041331faaa5c4922f20abd9738e92cf
C6729 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\owner_offline_j.txt | 31aa349061f6fd12495179f63352378f83c53738ab4931389a544e89b287ed67
C6776 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_j.txt | 188 | contains "DISPATCH 37075"
C6777 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_j.txt | 189 | contains "DISPATCH 37240"
C6752 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_AUTH_30J.md | 5 | contains "批准，仅限 06 这一笔判定"
C6722 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\OWNER_06_F3_30J.json | 78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67
C6723 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ASK_06_H.json | 69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb
C6724 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_FIRST_06H_r2.md | cd3d9c8aeb01176872daa35d165f2289e9d16ebbeabacb462642d30851ed0af2
C6725 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_FIRST_06H_r2.txt | 9267e9002fe2c74c818c8141e44f8980a47f8c5300f5951155cb4f13f813670e
C6771 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\owner_offline_j.txt | 57 | contains "批准，仅限 06 这一笔判定 True"
C6772 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\owner_offline_j.txt | 66 | contains "minimum_usabilit True"
C6304 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C6111 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C6279 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "由统筹保管 DEV_TRUTH_ACCESS_LOG.md"
C6102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C6103 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C6763 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "原岗没有日志正文"
C6939 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_JOIN_30J.md | 5 | contains "日志原件由统筹独管"
C6940 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_AUTH_30J.md | 6 | contains "统筹管日志和时段"
C5028 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 2bd6ac6b3468c275abce2876895e134df47699d92c1723a32623191013125b46
C5101 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "职责直接指定你为 06 及 07 的受托执行保管岗"
C5102 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "原贴签条件不变，不开业务"
C6933 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "我独核签发程序"
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70
C5801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WF_ENGINEERING_30H.txt | a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc
C6934 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 7 | contains "版本岗现接两颗出处"
C6726 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_30I.md | be050744e24bc484e6cf6de0ba2483a2d18403aad256d376a326bc59ccc2e9ae
C6727 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_P06_30I.txt | 08e23b834cc9bd900c6596a6838a65e1a9aff48e8c1347e2c644347215c15877
C6935 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_30I.md | 45 | contains "material_30i.request"
C6938 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_30I.md | 14 | contains "原保管人先交"
C5016 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a
C5047 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_KEEP_G.md | b86897d4de40564b80b56dc8a5871d9455970d82935c2b0711806d84d5e5cb7f
C5048 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_KEEP_G.txt | 533bb5d8c071ca746e9f3ed576f99740e094fdd6608a04ae07a630ebb8cbb93a
C6950 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 20 | contains "首笔 previous 为 custodian_initial"
C6951 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 29 | contains "保管投影"
C6952 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 30 | contains "worker06_g.freeze"
C6953 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 31 | contains "checkout"
C6954 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 34 | contains "当笔环境与控制根保护"
C6955 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 35 | contains "实退"
C6956 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 36 | contains "同一正号"
C6936 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_30I.md | 46 | contains "临发五件"
C6937 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_30I.md | 29 | contains "同号对账结束"
C6960 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 28 | contains "site_pin"
C6376 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 67 | contains "def log_row"
C6377 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 68 | contains "open('r+'"
C6378 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 69 | contains "fcntl.LOCK_EX"
C6379 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 70 | contains "stream.read()"
C6380 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 73 | contains "table = re.findall"
C6381 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 74 | contains "heads = re.findall"
C6382 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 75 | contains "max(map(int, table + heads), default=0) + 1"
C6112 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6
C6117 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C6280 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 145 | contains "recipient custodian pc_log_id origin evidence group"
C6281 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 152 | contains "last length prefix"
C6282 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 161 | contains "real dev inode length writable"
C6762 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 154 | contains "station_head"
C6383 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 76 | contains "stream.write"
C6384 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 81 | contains "json.dumps(row"
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C6283 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 212 | contains "same_metadata"
C6757 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 213 | contains "file_identity"
C6761 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 212 | contains "same_metadata"
C6535 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 103 | contains "actual['station_log']"
C6123 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f
C6129 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C6110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C6100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C6101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_VOLUME_ORDER_29J.txt | 5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263
C6764 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 6 | contains "未体现承诺"
C6284 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 234 | contains "PC_LAYOUT_ONLY"
C6287 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 194 | contains "def review_first"
C6288 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 119 | contains "fresh_window"
C6758 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 43 | contains "sample_fields"
C6766 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 148 | contains "将来另批"
C6392 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 104 | contains "a['station'] > 0"
C6393 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 148 | contains "station=a['station']"
C6385 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 82 | contains "stream.flush()"
C6386 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 83 | contains "os.fsync"
C6387 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 111 | contains "reserved_before_open"
C6388 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 115 | contains "os.open"
C6389 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 128 | contains "ACCESS.json"
C6390 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 142 | contains "else 'open_failed', number"
C6537 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 129 | contains "r['reserved']"
C6730 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 76ed299b48052c1df1eae043b5252a1744215925fc900f8a4eea2e0cb8c870fb
C6731 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e
C6732 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99
C6924 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 119 | contains "COMMAND AFTER NEW ORDER AND PATH BINDING ONLY"
C6941 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 100 | contains "def template(parts)"
C6942 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 66 | contains "P06_JOIN_30J.sh"
C6943 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 68 | contains "@@CUSTODIAN_REAL@@"
C6794 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 111 | contains "def bind"
C6903 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_join_j_posix.txt | 75 | contains "D15 unbound observed="
C6745 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\readback_fixtures_j.txt | 8c8f5bb46bea553ba24f6a1f3f683fa1a5f21a1d4cdeea1ae68dbe28b6c94d59
C6793 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 67 | contains "--timeout 90"
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C5013 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C6759 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 114 | contains "custodian.existing_241_shared_log.realpath"
C6717 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.request.in | 2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6
C6769 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\interface_join_j.txt | 401 | contains "ADDRESS str absolute False fixed False"
C6754 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 59 | contains "仅对保管方点名"
C6712 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DISKS_ORDER_29I_r6.md | ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887
C6713 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DISKS_ORDER_29I_r6.txt | a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1
C6113 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C6223 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh | 0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55
C6756 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DISKS_ORDER_29I_r6.md | 5 | contains "双卷两轮相隔一秒"
C6765 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 45 | contains "return disk.disks"
C8627 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\WORKER_06G.in.json | be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722
C5010 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C5811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_06H.json | a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5
C6315 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_06I2.json | ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef
C6319 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\CONTROL_06I2.tsv | b0148ea1152561faea5e4df22b2f5228802b13761ff676ddf6959a5865e17f29
C6770 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\interface_join_j.txt | 407 | contains "REF True"
C6796 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 60 | contains "runtime = witness.measure"
C6797 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 63 | contains "interval_s=1"
C6798 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 36 | contains "api.stat('attempt'"
C6799 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 18 | contains "follow_symlinks=False"
C6755 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 63 | contains "原业务模块只按既有搜索路径"
C6795 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | 88 | contains "def final_inputs"
C6706 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136
C6707 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_08_N.txt | a07d6aa799aceec9a4c5385f2e8b6ed585f92a95befe0c5b2fdb4cf99313a732
C6710 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff
C6711 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt | e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe
C6778 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 12 | contains "生效登记"
C6779 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 13 | contains "同号受控映射"
C6780 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 14 | contains "非演练登记"
C6781 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 20 | contains "B10 超线"
C6782 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 21 | contains "实际父件"
C6783 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 22 | contains "实际差异绑定"
C6784 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 23 | contains "真实比较"
C6785 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 4 | contains "两句已签"
C6786 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 6 | contains "双精度未过"
C6768 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 11 | contains "未核三颗开发评分"
C6708 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_FIELD_29N_r2.md | 4dd2e203c17600ecc65ae5dec92d2d5a422e502913f8f3bdaf552c99e907b949
C6709 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_FIELD_29N_r2.txt | d085c70f05f54007750a5fac5e56aa342caed0896a202c5da8f8a50c2646b1b1
C6733 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_join_j.py | 6d31b544b074f46ecb9c16f523605a86489c7018805df003a3e33df2bc0a63bd
C6734 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\PLAN_JOIN_30J.md | 29922a9dc6e9bf5fb6bc983084eb257d69e503cd5181dc0f031aa290fa78fe75
C6735 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_PLAN_JOIN_30J.txt | af3895c79f46d3c378f5e7b63b34feea8d22141e61ffa5166f78af0645f0a6f5
C6736 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\gate_PLAN_JOIN_30J.txt | 851548d10df08ef925c875cc9ba354ca4fed4fb20748b4a570fc162cb5543934
C6737 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_join_j.txt | 12376dce516edf459adaa6ad3960c080b2912e436d04bbbc7da2b56487399da9
C6738 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\terminal_accept_join_j.txt | 26bf3e68919cd170072f7e8035ea8dade15936bc98f17bb85949ec3022fe6ced
C6787 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_join_j.txt | 73 | contains "D13 authorization observed= scope"
C6788 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_join_j.txt | 80 | contains "SystemExit: 41"
C6791 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_join_j.py | 192 | contains "runner.main"
C6739 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\diag_join_j.py | 0c28fba3428e66f366882985d2a50824520056a49915938feeee1f3613367bbd
C6740 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j.txt | e2ad0ab1742eda9e86d2e1906c2af911d9326c2983ac38a78193ab66be751f97
C6789 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j.txt | 81 | contains "equality False"
C6790 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j.txt | 83 | contains "equality True"
C6792 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 75 | contains "path == os.path.normpath(path)"
C6743 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\FIRST_JOIN_30J.md | 7b40e19497ad404a0feffe4e6128ee8f395b2160c04d2015184bf9d5416df08c
C6863 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\fix_join_fixture.py | 76f130993b311b3708d2a4d95f3e40784771fdccb8bdc2b4ccd0c7fc735d2b0e
C6864 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_join_fixture.txt | 5954d216140f81bc1bd93902e160d2f3ebe98ab30e282f6ba2fc502dc0cd1b6a
C6900 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_join_fixture.txt | 41 | contains "解除 D14"
C6901 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_join_fixture.txt | 42 | contains "REASON D14"
C6865 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fixture_j.diff | 6fc339a97b2ae004e5fb007d44b88c24fe72534c7a2de8856b22786857b550f0
C6866 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_join_j_posix.py | bfc47762aa6163139423f3f57be9e4e6a4eeeedd51b09fb9b2a32f49bf52fa10
C6867 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_join_j_posix.txt | 0a7056cb1c21ceb0846c2d3c52c86696a72d907e84ad72e0f023d1ce2178bf03
C6868 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\terminal_accept_join_j_posix.txt | a00bd847be701b16d9edfd8b317e2a39c1ec09cd5cb3d7437245b59e94bb3b35
C6902 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_join_j_posix.txt | 74 | contains "D14 main observed="
C6904 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_join_j_posix.txt | 82 | contains "AttributeError"
C6948 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_join_j_posix.txt | 83 | contains "script after"
C6744 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\readback_fixtures_j.py | a762e41f87ccc15b5be26e1ec28d25150877801b355631682c6934aba055654e
C6931 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\readback_fixtures_j.txt | 79 | contains "previously run rows C6737 29"
C6932 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\readback_fixtures_j.txt | 82 | contains "previously run rows C6867 31"
C6869 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\diag_join_j_e1.py | 508a973e110379fe5b14f9d1a1fad19e847a9d460a4c574d6d80079b10da00c5
C6870 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\terminal_diag_join_j_e1.txt | e749da4c60d5ba7fc5df2344fdec63e7e66c345431f299f3c387f0fba7c43bc7
C6871 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\raw_diag_helper_j.py | d98b68627f0873c13d1fbdae8d7746b68d93e23c9360c5d25a3c2b2a02fecadb
C6872 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\raw_diag_helper_j.txt | d5e94008eabfe22d699c4756de744f27e72b4807717996313d9dfaf68bd60119
C6961 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_j_e1.delta.txt | 1 | contains "Parser failed before run()"
C6962 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_j_e1.delta.txt | 6 | contains "if ((k in"
C6873 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_j_e1.delta.txt | ea2aa1a9e1ac1353b1bfc27b983a4ada54f56c88b9ae33a755123b690bd561f5
C6874 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\diag_join_j_e1_v2.py | dfa62be65e90315c1907dd8be6a27c66cb8d64514eda183a59416117966679c6
C6875 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j_e1_v2.txt | d3caf3fbbd1cca34d459d6557d37f37f7f3ef3903323b1a6f73b6872537ced8a
C6928 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\readback_fixtures_j.txt | 76 | contains "directory command"
C6929 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\readback_fixtures_j.txt | 77 | contains "entries"
C6930 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\readback_fixtures_j.txt | 78 | contains "original parser error"
C6908 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j_e1_v2.txt | 21 | contains "entry._sample(admin,None,sample_final"
C6909 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j_e1_v2.txt | 22 | contains "NS(PARENTS=cfg['parents'])"
C6910 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j_e1_v2.txt | 29 | contains "desk.PARENTS"
C6911 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j_e1_v2.txt | 35 | contains "RAW"
C6947 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j_e1_v2.txt | 26 | contains "AttributeError"
C6949 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_join_j_e1_v2.txt | 30 | contains "PARENTS ="
C6876 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\fix_e1_j.py | e943195b1aecf287da00c84a81940ba4a21ecad0906745c6bf6b31b6a1893eec
C6877 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_e1_j.txt | 0ca375697f621b378e2ba965e38c634049585bb0e2ce63b46ef0a79d9aecb586
C6912 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_e1_j.txt | 60 | contains "解除 E1 本机夹具误传 None"
C6913 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_e1_j.txt | 61 | contains "REASON 205"
C6914 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_e1_j.txt | 73 | contains "entry._sample(admin,NS(PARENTS=cfg['parents'])"
C6915 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_e1_j.txt | 78 | contains "CONTINUATION"
C6878 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fixture_j_e1.diff | f85c8724aecc201eca1d8cffe4fba1f8737e3fd1514f73cdd9f6795631388b40
C6879 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_join_j_e1.py | a2b55c7b74ec1bd3f68932045d466cc17d688e5e932e46c39f56407029f39898
C6946 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 152 | contains "post C6879"
C6880 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\resume_e1_j.py | 30e4f3edf6af36fa7f9e1d0532fad230b097478c955e305e6c5a4cc32175e34a
C6916 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 35 | contains "prior ordered cases"
C6917 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 67 | contains "resume segments"
C6918 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 111 | contains "E1 full sample"
C6919 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 112 | contains "E2 scope"
C6920 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 113 | contains "E3 request"
C6921 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 114 | contains "E4 pair observed= PAIR_ONLY"
C6922 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 115 | contains "E5 wrong inode"
C6923 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 116 | contains "E6 receipt reuse"
C6741 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_join_j.py | d9170971a72246fbd4faae8194622c9dac9123c142be81dbe5fcd4025e92c4f2
C6742 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_j.txt | 6ac20d46073b122f47d0772a3b1b0b632aa22c43a694f6ff471edf87a44392b9
C6773 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_j.txt | 177 | contains "SUMMARY 37010 37565"
C6774 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_j.txt | 178 | contains "FLAG lexical"
C6775 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_j.txt | 180 | contains "SSH other assignment only"
C6815 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30j.txt | de094d6a6052d9839cb2db4927d4515cb4203e916adbfdb62be5b1f13c8b09e3
C6860 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P12_30J.md | a257ed4d18f8840cf4d08363462703473a68862818e36b3ae8d891d0f53c8561
C6861 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P12_30J.txt | c76bf566d02bd6649e0e76eeb19150a0764e58de86563a8dfa04f501a5954381
C6883 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_join_end_j.py | 155636bf2f0a735f58b8c330eedd139f54970dae3650ca25a3d86df34524127a
C6884 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_end_j.txt | 073888792288fa01a3942850532bb3c8b4ba07b8738be30f19743910a707874e
C6963 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_end_j.txt | 110 | contains "SUMMARY 37566 37902"
C6964 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_end_j.txt | 111 | contains "FLAG lexical occurrences only"
C6965 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_end_j.txt | 113 | contains "SSH no new station order"
C6966 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_end_j.txt | 228 | contains "SCOPE end 37902"
C6967 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_join_end_j.txt | 230 | contains "RESULT: PASS"
```
