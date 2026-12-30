# MTR 版本岗开发 06 与 07 读前校验交接 [C930][C931]
Tier 1 - 错认投影或时钟会误接后续评估，保留原版并在开启前拒绝不符 [C930][C8150]。
Action: none

**接收点**　本目录 CONTACT_B.json，SHA-256 4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce [C998]。本机原两颗入口的增量手例已核。首个生产缺口是 S03 指向的 matched 文件是否确为当前门要求的两列匹配投影。其次是入选场景是否原存完整绝对时刻并与原窗口摘要同一。两项可在原准程序一次组装时原地核对，不预开文件。没有证据表明真实封装已合或已冲突 [C930][C235][C281][C22][C172][C7936][C954][C991]。

## 0　核对原单和审查依据 [C930][C931]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。按第四版原纪律核本单、相邻回执末行和填时后摘要，另核单件交还及本次修订依据。新旧计划和首错均有独立记录 [C7012][C932][C933][C934][C935][C937][C938][C939][C979][C980]。
原批准只及本机既有普通程序和虚构件。原交接明确静态安装和实际装载分开，转换报告只证上游调用，原窗口程序只给摘要。现有证据允许加入提前核验，不足以断言真实结构。与派发所列理由未见可定位的矛盾。未执行现场、调卡、重装、重发、查数据、取真值、签发、评分、改权、推送或删除。新件只供原统筹和原环境岗审核，无在途现场命令 [C7014][C7015][C8150][C8151][C8152][C8153][C8193][C930][C540][C832][C954][C976][C1002]。

## 1　单件安装 [C8155][C8156]
原号 #12874 回核由上一层 HANDOFF_STATIC1_12874.md f73324c8edc17814720a1ca2aee91f2efda772f7c009d05dff3899731b145f75 [C1004] 和相邻回执 d32db439e3f86aa2b321a11bad6e1fa84d6357dcf2d5c54290996c9ff3621f38 [C1005] 单独交接。静态记录 STATIC1_12874.json 7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f [C952]。读回只认 STATIC1_ONLY，历史未核，无启用权限。本次索引另列 static1_only，按文件名从上一层以原摘要认领，旧字段 installed 和 receipt7 保持空。后续独立审核及本颗本次的尝试号仍由原岗按原约束提供 [C870][C897][C951][C952][C998][C1006]。

## 2　实际生产规则和能证明的范围 [C953][C954]
- 日键。原报告第 52 至 54 行将日期与车辆键追至 register_split_v1.canonical_day，经第二版登记和 enumerate_dev_anchors 传给开发锚点。该引用只解释日键，未授权从完整日历推导入选范围 [C827][C831][C954]。
- 窗口。build_dev_inputs.py 的 build 第 58 至 119 行按锁定顺序将场景、锚点和许可记录以录制和实际锚点一一核对。第 97 行核 sampled_81_timestamps_sha256 和 expected_timestamps_sha256，第 107 行将后者写入 model_timestamps_sha256。第 33 至 35 行定义窗口列，deterministic_gzip_csv 第 46 至 55 行及第 118 行给出压缩格式。这个摘要是传递的替代来源，不能恢复时间数组。场景清单由第 100 至 101 行和第 116 行组装，经原 read_manifest 取条目，再由 load_scene_bytes、unpickle_scene 处理 [C832][C7165][C411][C954]。
- 匹配。部署脚本第 1696、1722 行给出两颗同一 S03 身份。prepare.py 第 79、122 行按本颗目录传入引用。f3_inputs.load_sources 第 24 至 32 行核角色和字节，调原 read_matched。门第 85 至 95、129 至 139 行按扩展名读 CSV 或 gzip，只收 recording_id 和 vehicle_day，禁止重复。assemble 第 35 至 82 行保留匹配的录制，核同窗、日键、场景、原目标和有序 A1 身份。未发现获准原程序中能直接证明这份匹配投影生产端封装的写出函数。可补的最小静证是同版写出函数和封装绑定，否则留给同一原准步骤实核。未把完整清单作为入选名单 [C235][C281][C913][C22][C172][C7936][C954]。
- 场景。原 CL131 A 报告第 91 至 101 行明确 production_entry.py 调用 anchor_81_adapter.build_converted_anchor，后者调用 anchor_backward_velocity_adapter.convert_nuplan_scenario。报告未锁定历史现场两适配器与上游转换器，使用原始时刻算速度也不能证明写出了绝对时刻。没有在报告外追读转换物。本门第 142 至 180 行只认 metadata.timestamps_us 的八十一个非布尔整数，严格递增且下标二十等于实锚点。原序列化按整段取摘要，与窗口身份核同。缺键、相对轴或末端变化均不可补算。若生产端给出不同实证，保持本稿和首证另报，不自行变更字段或口径 [C540][C7936][C5822][C818][C832][C954][C991]。

## 3　验收计划、首证和实际验证 [C930][C979]
原 PLAN_PREOPEN_B.md dcb9f7dc5e4ab56f0e0d7268434f06995cf9faeac10646642dc856d06a959e01 [C960] 与原回执保持。原 verify_b.py 42114e2b7758b66d517919e203c9b2a809ec15f820f5be2ca94acd202cb0c748 [C959] 的首次原始输出在上层 records/verify_b.txt 第 93 至 103 行。第 56 项退出一，已记录九十一行比较，首个 06 正例在内存候选第 173 行触发 AttributeError。原 guard_b.py 第 14 行需要 co_lines。未出八件，原目录的两项 iterdir 列名、八项原路径、脚本行与解释器原值均留存，未将该次改为通过 [C955][C956][C957][C958][C961][C962][C963][C972][C973][C975][C976]。
本机路径与 py 登记只定位到可用 CPython 3.9.13，无 co_lines。按统筹本次明确工程批准，只把行号枚举改用 dis.findlinestarts。在本目录另存 guard_line.py，原程序起点 53 与 81 行目标保持。既有装配器、手例和验收预期均未改变，检查脚本内部键 955 仅对应新版路径及摘要，另改计划和凭据名。精确差异 records/compare39.diff，核对原输出 records/delta39.txt。此诊断只及本机 [C978][C979][C980][C981][C982][C983][C984][C985][C986][C24][C171]。
生效 PLAN_LOCAL39.md b77ce7e4fce54ff14bfa4bddac28da4ad437c7a6fb5519897a9faeb94a3e8d23 [C988]，相邻回执 cbcf67f0fd85a9ea6aafb830221aba250f87fa5b76ea79bd22da4071d6bbdab2 [C989]。原门核后按计划五行原预期，verify_line.py 99ad0b781c036d55aafbd844df41e0c4ca88597fbfc29e7dbca685cf1804a0c3 [C983] 于底单第 86 项本机一次退出零。records/verify_b.txt 第 1 至 155 行，合计 153 行观察与预期，含前后锁和落地核验。第 93 至 100、113 至 120 行为两颗各一正七反。另逐颗用旧入口摘要验证错绑不可接收 [C990][C991][C1001][C1002]。
正常分别用明文和压缩投影，同一组装内 S03、匹配、入选场景、原比较、A1 哨兵各一次，打开次数零。每颗各单改引用摘要、门对象、匹配添列、日键、添未入账录制、时刻键和最终时刻，均在对应边界拒绝。只改最后时刻时仍核至原比较，A1 与打开均为零。手例从原源码抽取相关函数，账本、预测、场景介质、外层授权和文件操作用虚构内存对象或哨兵，未实测真实装载或主机开读。添录制的反例只证明该例确会拒绝，完整匹配绑定仍依赖 S03 和原有序身份 [C958][C982][C983][C988][C991][C1002]。

## 4　候选接点和剩余依赖 [C998][C999]
- 新的 before_06_b.py、before_07_b.py 与 link06_b.py、link07_b.py 各自配 WORKER_06B.in.json、WORKER_07B.in.json，接回原同颗其余锁、路径和前笔要求。工单仍未签发，差异 records/preopen.diff。仅在原控制适配完成装载见证、放开参数时延续当前进程的观察。先核原 run、同一门和本颗 S03 路径及摘要。在 scoring_entries.py 第 80 行组装返回后、第 81 行 A1 调用前直接将原内存对象送同一门的 _check_assembly，不再读取场景。后续原 A1、组、打开与门的原检查保留 [C8517][C891][C885][C895][C886][C896][C897][C992][C993][C994][C995][C996][C997][C998][C999][C24][C171][C7936]。
- 原评分入口第 91 行进入 open_access，access_io.py 第 116 行打开 H5。旧门在原入口第 98 行调用时才核整段身份。提前边界指首次打开 H5 前，原程序此前就需获准处理账本、缓存、场景与匹配。当前未开放这些动作。后续仍需本颗独立软件审核、原约定进程和模块身份、授权与票据，且 07 保持前笔依赖。既有静态回执不替代这些项。未涉及其它号或评分入口的改造 [C24][C171][C23][C170][C870][C7936][C954][C998][C8150]。

## 5　前提与破坏性命令扫描 [C974][C975][C976][C977][C1000][C1001][C1002][C1003]
Codex 本会话第一段以工具调用时保存的展开命令和新增文件名为底，结合本线程工具输入。第 1 至 61 项原样附上层 records/calls_b.json、scan_b.txt 和 premises_b.tsv，底单 109 行。第 62 至 87 项用同一记录方式补本目录 records/calls39.json、scan39.txt 和 premises39.tsv，底单 93 行，均按第 0 至 5 节标前提、背景或工具。两表有共同项。两次壳命令复核分别十项和五项，均为向新记录输出的 Tee-Object。第八十项只将原文证入口排他复制到新目录。扫描的 Python 调用点包含未执行分支。原号观察时刻及行范围见静态交接，未向服务器发送命令 [C974][C975][C976][C977][C1000][C1001][C1002][C1003][C936][C987][C1004]。
补列尾项为续段扫描本身、两稿及相邻回执、两个原门命令与新摘要。扫描器输入和输出均由本节绑定，安装交接另附 records/handoff74.txt，本目录收尾为 records/handoff39.txt。原门按自身设计只在本机核绑定。未追踪解释器与依赖库内部行为，技能依据只引发行表。原首错未出项以上层清单为据，修订版八件均另存。生产封装与实载尚未核实，未据此认定实物缺失 [C7013][C05][C936][C987][C973][C991][C1000][C1001][C1002][C1003][C1004][C1005][C1006]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK f3_inputs.py 原 06 匹配表与时间字段消费端 [C22]。
SUPERSEDED-OK access_io.py 首颗原打开位置 [C23]。
SUPERSEDED-OK scoring_entries.py 首颗原开发入口 [C24]。
SUPERSEDED-OK access_io.py 另一颗原打开位置 [C170]。
SUPERSEDED-OK scoring_entries.py 原 07 消费入口 [C171]。
SUPERSEDED-OK f3_inputs.py 原 07 字段消费端 [C172]。
SUPERSEDED-OK d03_scoring_r3.sh 两颗原部署声明，仅静取程序清单 [C235]。
SUPERSEDED-OK prepare.py 只用原步骤和字段契约 [C281]。
SUPERSEDED-OK native_rows.py 原场景加载接口 [C411]。
SUPERSEDED-OK REPORT_CL131_A.md 原开发场景转换出处，只定位函数，不追原件 [C540]。
SUPERSEDED-OK ego_scorer.py 原消费端时序要求 [C818]。
SUPERSEDED-OK REPORT_CL_v1_01.md 既有日键生产定义的行政出处 [C827]。
SUPERSEDED-OK f1_city_facts.py 仅原日期车辆文字格式 [C831]。
SUPERSEDED-OK build_dev_inputs.py 原窗口与场景清单生成逻辑 [C832]。
SUPERSEDED-OK route_7.py 30A 指定的静态核对原函数 [C870]。
SUPERSEDED-OK link06_q7.py 首颗原待审入口 [C885]。
SUPERSEDED-OK WORKER_706.in.json 首颗原未发模板 [C886]。
SUPERSEDED-OK entry_707.py 第二颗原控制适配 [C891]。
SUPERSEDED-OK link07_q7.py 第二颗原待审入口 [C895]。
SUPERSEDED-OK WORKER_707.in.json 第二颗原未发模板 [C896]。
SUPERSEDED-OK CONTACT_7.json 原未发两颗接点说明 [C897]。
SUPERSEDED-OK extract_schema.py 原字段名投影程序，不追输入 [C913]。
SUPERSEDED-OK ENGINEERING_PREP_30B.md 本次仅第一项 [C930]。
SUPERSEDED-OK CLAIMS_ENGINEERING_PREP_30B.txt 本次第一项原单回执 [C931]。
SUPERSEDED-OK ticket_b.py 本机原文证入口 [C936]。
SUPERSEDED-OK intake_74.py 本次接单核对 [C938]。
SUPERSEDED-OK intake_74.txt 本次接单核对原证 [C939]。
SUPERSEDED-OK return74.txt 本机独核输出 [C951]。
SUPERSEDED-OK STATIC1_12874.json 仅本号回核的安装引用 [C952]。
SUPERSEDED-OK trace_b.py 本轮上游普通程序定位 [C953]。
SUPERSEDED-OK trace_b.txt 本轮定位原证 [C954]。
SUPERSEDED-OK guard_b.py 只列首错的原行号接口，未启用 [C955]。
SUPERSEDED-OK make_b.py 两版同一内存装配器 [C956]。
SUPERSEDED-OK toy_b.py 两版同一手例 [C958]。
SUPERSEDED-OK verify_b.py 原检查仅作首错和差异证据 [C959]。
SUPERSEDED-OK PLAN_PREOPEN_B.md 冻结原计划，先前异常不改判 [C960]。
SUPERSEDED-OK CLAIMS_PLAN_PREOPEN_B.txt 原验收计划回执，未作为新计划使用 [C961]。
SUPERSEDED-OK verify_b.txt 原首次输出，仅作异常证据 [C963]。
SUPERSEDED-OK raw_diag_b.py 原值诊断脚本 [C972]。
SUPERSEDED-OK raw_diag_b.txt 原值诊断，首错保留 [C973]。
SUPERSEDED-OK scan_b.py 首段扫描器 [C974]。
SUPERSEDED-OK calls_b.json 本单原始命令记录 [C975]。
SUPERSEDED-OK scan_b.txt 首段原扫描 [C976]。
SUPERSEDED-OK premises_b.tsv 首段前提底单 [C977]。
SUPERSEDED-OK check_python_b.py 原本机解释器登记检查 [C978]。
SUPERSEDED-OK reason_b.txt 批准修订的本会话摘录 [C979]。
SUPERSEDED-OK python_b.txt 本机版本证据 [C980]。
SUPERSEDED-OK guard_line.py 本次同义行号枚举版 [C982]。
SUPERSEDED-OK verify_line.py 仅修改绑定的验收器 [C983]。
SUPERSEDED-OK delta39.py 另名差异证明 [C984]。
SUPERSEDED-OK compare39.diff 首错修订差异 [C985]。
SUPERSEDED-OK delta39.txt 修订范围原证 [C986]。
SUPERSEDED-OK ticket39.py 第七版原文证入口逐字副本 [C987]。
SUPERSEDED-OK PLAN_LOCAL39.md 本次生效计划 [C988]。
SUPERSEDED-OK CLAIMS_PLAN_LOCAL39.txt 本次生效回执 [C989]。
SUPERSEDED-OK verify_b.txt 仅本目录新版原始结果，上一层同名文件为首错 [C991]。
SUPERSEDED-OK before_06_b.py 首颗独立候选 [C992]。
SUPERSEDED-OK before_07_b.py 另一颗独立候选 [C993]。
SUPERSEDED-OK link06_b.py 首颗未发接点 [C994]。
SUPERSEDED-OK link07_b.py 另一颗未发接点 [C995]。
SUPERSEDED-OK WORKER_06B.in.json 首颗空授权模板 [C996]。
SUPERSEDED-OK WORKER_07B.in.json 另一颗空授权模板 [C997]。
SUPERSEDED-OK CONTACT_B.json 新接点只供审阅 [C998]。
SUPERSEDED-OK preopen.diff 与上版的差异，未用于覆盖旧件 [C999]。
SUPERSEDED-OK scan39.py 续段扫描器 [C1000]。
SUPERSEDED-OK calls39.json 批准后原命令记录 [C1001]。
SUPERSEDED-OK scan39.txt 续段原扫描 [C1002]。
SUPERSEDED-OK premises39.tsv 续段前提底单 [C1003]。
SUPERSEDED-OK HANDOFF_STATIC1_12874.md 本号单独静态交接 [C1004]。
SUPERSEDED-OK CLAIMS_HANDOFF_STATIC1_12874.txt 静态交接回执 [C1005]。
SUPERSEDED-OK common.py A 版原序列化与窗口标识 [C5822]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 既有分工 [C7014]。
SUPERSEDED-OK owner_primary29h.json 原行政界限 [C7015]。
SUPERSEDED-OK cache_build.py 指定原 A 发行件，旧拒版本仍停 [C7165]。
SUPERSEDED-OK cl149_gate.py 本单指定待审源码，保留原字节 [C7936]。
SUPERSEDED-OK HANDOFF_CL149_7.md 仅单件软件与装载接口依据 [C8150]。
SUPERSEDED-OK CLAIMS_HANDOFF_CL149_7.txt 单件原据回执 [C8151]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 前轮第二项边界 [C8152]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 前轮第二项回执 [C8153]。
SUPERSEDED-OK P06_CL149_INSTALL_30A.md 本号仅第七行原版本岗核回 [C8155]。
SUPERSEDED-OK CLAIMS_P06_CL149_INSTALL_30A.txt 本号相邻回执 [C8156]。
SUPERSEDED-OK pointers7.txt 上次生产线索，不作实物凭据 [C8193]。
SUPERSEDED-OK entry_current_o.py 原 06 单颗入口模板 [C8517]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C170 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C171 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C172 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C235 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C281 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C540 | sha | T5\cl131_post_seed2_tools\REPORT_CL131_A.md | 5b368db303f6a3fc924ad686d847139c6dad8c2a6bfe45aba3db78cf2704d8e8
C818 | sha | T5\cl100_f3_scorer\ego_scorer.py | 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
C827 | sha | T5\cl100_f3_scorer\REPORT_CL_v1_01.md | b2660d17b8c787970cfd0022ac81c29048f74eb72b26e48a69cc649b08f77e3e
C831 | sha | T5\plan_2026-10-31_first_training\f1_facts\f1_city_facts.py | f2b1dd20a1d8eb43c5d42335f0f83e30618557b7dd793dc4d277478042e4ee29
C832 | sha | T5\cl63_serial_driver\dev_inputs\build_dev_inputs.py | d83e48e240d251a7bf3cc587eb4205fea0fdb02540308f48955318df99b5c442
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C885 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\link06_q7.py | 11f896add4c5b45ff22c954da7213008bd8c661dd745197d1856f294ac91f6c6
C886 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\WORKER_706.in.json | 66141db8fe9752786b7d4faf91ecd6c53552cf39959d5df6d6ab0081537db7a4
C891 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\entry_707.py | dd3db7681bfcb619a5fbdc51166e41f36b5d90c5b4cbd7f12d144dbdd6bea49a
C895 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\link07_q7.py | 6ae64d0d06aefcf7a9ed6741443c5ed58df233bd80af9652d410bd9767a61fec
C896 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\WORKER_707.in.json | ff1e1cc50b7d072b6fb314d76993c1f69b40a5760185463fa348b9cbfc81cddf
C897 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CONTACT_7.json | 0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44
C913 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\extract_schema.py | 02a8df1fd9bb14122d7f955892de1ceca578d9500cfa6325a517147b562cad75
C930 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINEERING_PREP_30B.md | b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8
C931 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINEERING_PREP_30B.txt | 00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e
C932 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\intake_30b.py | b3b1ff79cdfca1c2293278109d32db772b74c0715871b53b2e2e5a1ec590809f
C933 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\intake_30b.txt | 907b6db522c905048f894f188dacdb6cdd35ac9e51f5d09d891f9b86c15415d0
C934 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\basis_b.py | ec86701aacec7d7fb5ce56311183247863fca78756d40f0b913ea887901fc6b5
C935 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\limits_b.txt | 7fa08533d9ed7fa85d6dfdf451bed84a6fd28d8e5b185ecee575373f66daf3a4
C936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\ticket_b.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\basis_b.txt | 83d5e4d7d7d13a26bbaf53d70aa58f9d39859d124c7b534831acf4e7edbbb062
C938 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\intake_74.py | 5a2981914fe130e2f38ce9678ce4af688dfdf0227134daf0faf185bf65b0fc79
C939 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\intake_74.txt | 70c7eb8b9967c9d6ead728f50d2510aadcec1f70096afa365eca548b05c72bfa
C951 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\return74.txt | ac3f0981a3a97b9a321c30202a76e5047e74fc51cb5dd84bc28377488d32bc5c
C952 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\STATIC1_12874.json | 7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f
C953 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\trace_b.py | 49b64a66c37ae792a4c9241db68e963bc2fc6f3bed245df4fc3edf438047f73d
C954 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\trace_b.txt | 9b4a747a90749cfcd1174a72c27bc7f2db3b1845fa508337983a16698822cb9d
C955 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\guard_b.py | 8a134ba10eb68ad122dbdac4ca7cff7e8e6f183fc928184e4d68b449ce779f21
C956 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\make_b.py | cf54e30ad7cf792c66e59aca6563db4a45446ea7348ad1a351902d2d4020fa15
C957 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\scope_b.txt | 1c17d07548384e8ef5f337934bda383e971c2e607ce38b0908fa155ecce79a5c
C958 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\toy_b.py | 177286260bd5f1d9907929ae3049284e6389935d6166c2f38efdddd8d2589785
C959 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\verify_b.py | 42114e2b7758b66d517919e203c9b2a809ec15f820f5be2ca94acd202cb0c748
C960 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\PLAN_PREOPEN_B.md | dcb9f7dc5e4ab56f0e0d7268434f06995cf9faeac10646642dc856d06a959e01
C961 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\CLAIMS_PLAN_PREOPEN_B.txt | faccf792ee025cbdb0455ab7b52b4ec2a5e0be63cc5723ae5fe944890554cd97
C962 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\plan_preopen.txt | 5ee1c31e62f21653f85cf1f3f077bf089f5c05364aeaeecd22523b15a9737396
C963 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\verify_b.txt | 8dd7d479ca80f501bfcc02126d8249378b55acf699d09a7ecce226d607eecbd5
C972 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\raw_diag_b.py | 3e2edecc641134ac8e7d810a060ca393e7c4c56f93e9c511494c02e89b416e53
C973 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\raw_diag_b.txt | b729980c3b939cd00f95c00575679efd92d23bcbcc186037ae15834d40210c10
C974 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\scan_b.py | 13a954a4d158b08f313ab2cd965af120da8f053ddfd7b004a9ee8f0601029124
C975 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\calls_b.json | 2ac6071139b3d01311d065212a417d913af2349f4123b911e3ba32024a12c3a8
C976 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\scan_b.txt | dd62b5da1229629b68055f56b41f0d5e2ffffa738c005bed898f7b3a0faf917f
C977 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\premises_b.tsv | c147ef033be64f948873ba54e1289bd4c87f221264786974f7fee90a9363dc84
C978 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\check_python_b.py | 3f548f52b8f765f150bd5ba2e6d21cfb0005c2a55ab750cc4fe724f73201b639
C979 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\reason_b.txt | 7dcfb2f740059f343802b905066cb4db9ab06e5bb7d2c59bffdaaa307df4c52c
C980 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\python_b.txt | d3141a7771b17f41878ee53f19b8ddee55c738a727b0d1a1ea464c716b4dcb58
C981 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\change39.txt | 8809c4c5963d1b45d429cfc52ee72409325e5c4d9f30b112bca39a053d9637a8
C982 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\guard_line.py | 319aa228e70f390a10dc68a00971fdf1a51c4ae06722d55c510051d4b8b3506e
C983 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\verify_line.py | 99ad0b781c036d55aafbd844df41e0c4ca88597fbfc29e7dbca685cf1804a0c3
C984 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\delta39.py | 25e4d7d981dc4eab34572e38b0921a13ab34183d88fe7aaebe66cf1d562c8b24
C985 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\compare39.diff | 8726e78e4b1ed19e8883e7efaeb28861d4224fd892aba9c9b4cfa5ab117e7ff2
C986 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\delta39.txt | 66a4138f8986a0c30b059723fbc0c0ab63c70bcccad63d3dc641c178d7b62cb5
C987 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\ticket39.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C988 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\PLAN_LOCAL39.md | b77ce7e4fce54ff14bfa4bddac28da4ad437c7a6fb5519897a9faeb94a3e8d23
C989 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\CLAIMS_PLAN_LOCAL39.txt | cbcf67f0fd85a9ea6aafb830221aba250f87fa5b76ea79bd22da4071d6bbdab2
C990 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\plan39.txt | e370bcb56785d0cb1d390392d2b7ce1ba7bc7c7935e4e0a7ad80e6fa8546c38a
C991 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\verify_b.txt | 6d73b994c8d97ec8bdd290260ce75f98667619947b1c462da61f5558ba38a405
C992 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\before_06_b.py | a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a
C993 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\before_07_b.py | 96617badb8055d4f02940f646e013ac8cc630a665cd4a051a821ebec3b6ffa2a
C994 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a
C995 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59
C996 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_06B.in.json | f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71
C997 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_07B.in.json | 0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd
C998 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\CONTACT_B.json | 4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce
C999 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\preopen.diff | babab7339ebd0f373819fe7f16aa36ee00287d2057205a25b7035518b1e4251a
C1000 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\scan39.py | 8d2e63dbdb2883dbb98b08330da4e761c3d006764e36c292832ff93533be1ee9
C1001 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\calls39.json | 85852566b6ba16b6328c2f847d627e1f2ac7267e05d36851639385f039aa8fd3
C1002 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\scan39.txt | b639d52855e1c765c0aa9b62255a8f6327535f999f74a9b1a373a7aed0f92580
C1003 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\premises39.tsv | e27574d282099b13984e19435e0cfaaaa34a16eee5cf4eeebdda41dbda037b29
C1004 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\HANDOFF_STATIC1_12874.md | f73324c8edc17814720a1ca2aee91f2efda772f7c009d05dff3899731b145f75
C1005 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\CLAIMS_HANDOFF_STATIC1_12874.txt | d32db439e3f86aa2b321a11bad6e1fa84d6357dcf2d5c54290996c9ff3621f38
C1006 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\handoff74.txt | 67c2367eb27557a60d6049775004fb35ed9bf4f290d66900c106bccb386debae
C5822 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C8150 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\HANDOFF_CL149_7.md | b1be97780f61093f01aa143674f36f30e798aa74d15df19dc7efbe902fbf556d
C8151 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CLAIMS_HANDOFF_CL149_7.txt | 9da8e507b5d831d4aefa5ede68fbc71395b6e9dd3a43f1e8e13385845e1a5ac5
C8152 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8153 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C8155 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL149_INSTALL_30A.md | 9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc
C8156 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CL149_INSTALL_30A.txt | 23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d
C8193 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\pointers7.txt | 039eaff34eedcdca9a7dfdb20004b53207e067e0e455796dc8cef1e708b4bbed
C8517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
```
