# MTR 241　29Q7 第二项单件安装候选与两颗 F3 接口交接 [C860][C861]
Tier 1 - 误认装载身份或混用票据会使后续审核失真。可退回原件，本版仅供本机审核 [C860][C897]。
Action: none

**接收点**　同目录 CONTACT_7.json，SHA-256 0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44。外部门单件请求 INSTALL_CL149_7.sh，SHA-256 6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e。原八件留在原位。07 新增独立身份与装载合成首验退出零。两颗入口均未签发，未接站、实装、用卡或打开研究输入 [C897][C877][C876][C900][C901][C915]。

## 0　派发、原证和断点 [C860][C861]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。范围只限原单第二项，按核对纪律 v4 [C7012][C860][C865]。
- 原第零步在上级目录以 intake_link7.py 和 records/intake_link7.txt 先核原单相邻回执存在、末行 RESULT: PASS、填后摘要和原件实算均符。basis_7.py 后核本岗原证，输出 records/basis7.txt [C862][C863][C860][C861][C864][C867]。
- 原八件已获专项静态回核，不能替代本门安装或同进程证据。原 Q6 外部门是可送审候选，保留待独核状态。原首步只有首颗适配，两颗共用软件条件，实际身份分别核。三条依据与本次分工未见有原证支持的矛盾。未重开原拒件、旧安装或旧时段 [C7814][C7815][C7934][C7935][C7930][C7931][C867]。
- 额度中断前保留的为 route_7.py 和 make_7.py。原会话恢复的是未运行的验收编辑稿。实际验收入口和计划于续办后固定，旧第零步与已验软件流程未重跑。未把中断作业务退出。本次验收已核本机退出码，未留本岗现场命令 [C870][C871][C872][C873][C910][C911][C900][C901]。

## 1　正式接法和仍缺的两个生产端定义 [C868][C869][C7934]
- 既有原程序已给出窗口清单和场景索引的接口。build_dev_inputs.py 第 33–35、75–107、114–118 行按录制和实锚点合并，生成压缩窗口表与场景清单。第 97、107 行对照采样时间摘要并传递完整序列摘要。cache_build.py 第 77、93 行消费清单，native_rows.py 第 51、59 行校验并反序列化。两颗 f3_inputs.py 第 28–31、46、51、53、65–67、79 行按录制匹配、拆日键、取场景并核原身份。保留原消费者与门的版本绑定 [C832][C7165][C411][C22][C172][C869][C7936][C7937]。
- **匹配表**　原 prepare.py 第 79、122 行只锁 S03 的清单角色。extract_schema.py 仅取结构。f1_city_facts.py 第 6–18 行读开发全集并拆 vehicle_day，不能证明该全集就是匹配投影。只在原生产代码证明匹配文件为 CSV 或 CSV.gz、仅含 recording_id 和 vehicle_day、每录制唯一时采用本门。仍需给出生成匹配投影的原普通程序、版本和写出段。无需转交真实表 [C281][C913][C831][C22][C869][C7936]。
- **绝对时间**　已有窗口摘要无法恢复场景原向量。原 scorer 第 65–73 行要求锚点对齐的 51 帧，测试的 81 项序列只是造例。本门要求 metadata.timestamps_us 为 81 个严格递增的整数微秒，索引 20 等于实锚点，完整序列摘要核齐再取前 51 帧。仍需原场景写入程序证明字段路径、单位、顺序与摘要口径。不得凭手例补采样或把相对时间作绝对值。若原定义与候选不同，保留本版并另审对应适配 [C818][C830][C832][C411][C7936][C7937][C869]。

## 2　可独立审核的实件和消费顺序 [C870][C871][C897]
1. 保留原 cl149_gate.py 与 PUBLICATION_6.json 原字节。单件请求仅携带该门，首句沿原软件模板。目标为新软件叶 p06_cl149_29q7_01/cl149_gate.py。脚本逐级禁止跟链，目标目录须新建，文件排他写入，再按原字节回读。未探测目标是否已存在，不能在已有位置覆盖或补装。EXPECTED_7.txt 是先定静态帧，非现场回执 [C688][C7936][C7937][C877][C878][C876]。
2. 后续另批时，原口保管方用真实新号、独立请求和发行锁、原元信息、两路原流与外退交 route_7.readback。要求主机和请求相合、内外退均零、错误流空、输出完整相等，返回 STATIC1_ONLY。既有八件号仅用于原证明。另由审核方按本颗本次出具逐项核准的映射及独立摘要，交 site 构造引用。check_site 在入口装载前重核步号、种子、尝试、静态凭据引用和版本。审核方必须独立鉴真，不能把调用方自己提供的一对字节和摘要当批准 [C689][C7814][C870][C877][C878][C7937][C895]。
3. 两颗分别从下列工单取模板，按 CONTACT_7.json 的 slots 和各入口 LOCKS 放置控制文件。共用 route_7.py、witness.py、RELEASE_4.json、THREE_4.txt，另沿原独立环境和 admin 依据。BASE 是带旧三件位置的核对输入，IMPORT 是原三件切回独立八件新址后的待补投影。正式审核只据最终投影，21 个模块进入原表，五个补充模块由同一进程另证。两颗内件、种子、清单和控制目录按原部署表分别绑定 [C897][C870][C3201][C7696][C7697][C5046][C8928][C235][C169][C186][C6618][C9812][C9813]。
- 01_s06_f3 采用 WORKER_706.in.json 与 link06_q7.py。inner 和 entry_current_o.py 沿原 06 件。其余取本目录 BASE_706、IMPORT_706 和 current、release、software、runtime 的 706 版。入口 SHA-256 11f896add4c5b45ff22c954da7213008bd8c661dd745197d1856f294ac91f6c6 [C886][C885][C4063][C8517][C879][C880][C881][C882][C883][C884]。
- 03_s07_f3 采用 WORKER_707.in.json 与 link07_q7.py。inner 取 INNER_707.json，entry 取 entry_707.py。其余取本目录 BASE_707、IMPORT_707 和 current、release、software、runtime 的 707 版。入口 SHA-256 6ae64d0d06aefcf7a9ed6741443c5ed58df233bd80af9652d410bd9767a61fec [C896][C895][C887][C891][C888][C889][C890][C892][C893][C894][C917]。
4. 07 的 keeper07 必须在原 checkout 基础上以 lineage07 返回同笔原子保留结果和前两笔已核销记录。route_7.lineage07 核原步序、独立递增号、排他未用、票据归属及六类身份不复用。持续互斥与用后销号由可信保管端保证。原 confirm 和 keep_companion 接口保留。入口分别挂载主进程和补充模块的对象见证，新增核门所引 scoring 对象身份。组装差异见 records/profiles7.diff [C916][C6619][C6618][C7818][C870][C893][C894][C895][C898]。

## 3　验收计划、首次输出及范围 [C872][C873][C874][C875][C876]
- PLAN_LINK7.md 的 6 行计划逐行列检查入口、预期出处、正例和单改反例。首次运行前计划 SHA-256 561eaa564061a12897f5dc1aa188ff85e4b4fe140d1e790d663f0f7de96d9f4d，脚本 verify_7.py SHA-256 065f1acd694bed48a438c15fd506c261d80e6a6caaad8aadca6fff0e1ed56ba6。本机原门已通过。调用见 records/calls_7.json 第 22、24 项，核验后摘要原样 [C873][C872][C874][C875][C876][C900]。
- 本机一次运行 verify_7.py，经 make_7.emit 在内存生成，全部比较通过才排他写出。records/verify_7.txt 第 67–88 行是生成清单，89–94 行是请求静解包，95–104 行是两颗静态接线，105–138 行含 12 条正向观察、22 条预期拒绝。第 139–143 行复核固定件，144–165 行全部 22 件写后回读，166–168 行汇总。含文件摘要及写后核验共 143 条观察和预期比较，非独立试验数 [C871][C872][C876][C901]。
- 07 采用虚构票和进程标识，Windows 中对入口局部采用 POSIX 路径语义。用门源码编译事件、八份虚构依赖和模拟模块表核同名异物拒绝。验了逐颗映射、起始与父进程、前两笔、重号及六类借用。没有执行 shell、门、原业务入口或 06 旧合成，没有观测真实进程导入。额外的手造成员只用于验证结构，不证明现场成员或实权 [C872][C876][C901]。

## 4　后续独立缺项 [C860][C870][C897]
可先独立审核门软件和单件请求。真正使用还缺第 1 节两份生产端定义、独立发行认可、新位置安装与对应回核、可信解释器和 h5py 构建及运行时扩展、逐次部署与同进程审核、原保管端真凭据和逐笔授权。07 仍依赖原 06 两笔核销。两个评分步骤、任何标签、真值和实号都不在本交件内。旧时窗未沿用。不判定其他岗最新进展 [C7930][C7934][C7937][C7814][C916][C281][C870][C897][C860]。

## 5　前提文件、工具异常与破坏性命令扫描 [C899][C900][C901][C902][C914][C915]
- 原 Codex 扫描来自本会话第 46614 行起至 47021 行前的 54 个工具输入，含续办工作记录 26 项。records/scan_7.txt 保留原输出，records/premises_7.tsv 的 105 行逐项标注前提对应节、背景和工具。50000 为扫描自读标记。中断前直接查看的多件编号、未展开路径、诊断和尾项手补在 records/added_paths7.tsv。尾命令第 27–52 项在 records/tail_commands7.json。未打开其他会话或先前研究物 [C899][C900][C901][C902][C914][C915]。
- 原扫描命中 3 条 Tee-Object 均写本地新记录。既有程序依自身设计访问所绑定的普通文件，文证门读取其声明的 T5 内出处。未追踪标准库、工具缓存和门内部逐项系统调用。扫描以后的读写仅限底单、辅助定位、原始差异和本交接、同级回执、records/handoff_gate7.txt、摘要与同一文证门。无本单远端命令或 SSH 日志行段。无应在本机交付且未定位的指定件，第 4 节仅列尚未取得的外部证据，未判定其不存在 [C05][C866][C901][C914][C915]。
- v4 E 单列。背景路径辅助程序 context_paths7.py 首次退 1，records/context_paths7.txt 保留第 44 行错误。raw_index7.py 原样诊断显示同两条本会话索引均为文本块列表，原工具误按整串处理。先存 records/context_reason7.txt 与 records/context7.diff，再另名 index_blocks7.py 仅对原两条记录、同九个编号执行一次，退 0。短标签以原岗先前行政调用底单补全。不改候选、输入、计划、预期，未重跑验收 [C903][C904][C905][C906][C907][C908][C909][C912][C914][C915]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK f3_inputs.py 原 06 匹配表与时间字段消费端 [C22]。
SUPERSEDED-OK mtr_binding.py 06 原种子绑定 [C169]。
SUPERSEDED-OK scoring_entries.py 原 07 消费入口 [C171]。
SUPERSEDED-OK f3_inputs.py 原 07 字段消费端 [C172]。
SUPERSEDED-OK preconditions.py 原 07 前件版本 [C173]。
SUPERSEDED-OK mtr_binding.py 07 原种子绑定 [C186]。
SUPERSEDED-OK d03_scoring_r3.sh 两颗原部署声明，仅静取程序清单 [C235]。
SUPERSEDED-OK prepare.py 只用原步骤和字段契约 [C281]。
SUPERSEDED-OK native_rows.py 原场景加载接口 [C411]。
SUPERSEDED-OK install_4.sh.in 沿用原八件安装模板的独占写入规则 [C688]。
SUPERSEDED-OK readback_4.py 沿用原只读回核契约 [C689]。
SUPERSEDED-OK ego_scorer.py 原消费端时序要求 [C818]。
SUPERSEDED-OK test_ego_scorer.py 仅原造例时间向量定义 [C830]。
SUPERSEDED-OK f1_city_facts.py 仅原日期车辆文字格式 [C831]。
SUPERSEDED-OK build_dev_inputs.py 原窗口与场景清单生成逻辑 [C832]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 本轮只办原派第二项 [C860]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 本次原派相邻回执 [C861]。
SUPERSEDED-OK intake_link7.py 原首次核对程序 [C862]。
SUPERSEDED-OK intake_link7.txt 原首次核对记录 [C863]。
SUPERSEDED-OK extract_schema.py 原字段名投影程序，不追输入 [C913]。
SUPERSEDED-OK desk.py 原四笔顺序和前笔交还规则 [C916]。
SUPERSEDED-OK 03_s07_f3.worker.in 07 原未发模板 [C917]。
SUPERSEDED-OK witness.py 原两颗共用见证接口 [C3201]。
SUPERSEDED-OK P06_REFERENCE_29H.json 原 06 内部软件基准 [C4063]。
SUPERSEDED-OK admin_link.py 原环境审核依赖 [C5046]。
SUPERSEDED-OK runtime_q6.py 原同进程入口监测代码 [C6618]。
SUPERSEDED-OK link06_q6.py 06 原未发接入模板 [C6619]。
SUPERSEDED-OK WORKER_LINK_Q6.in.json 原未发工单结构 [C6622]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK cache_build.py 指定原 A 发行件，旧拒版本仍停 [C7165]。
SUPERSEDED-OK RELEASE_4.json 独立八件的既有版本表 [C7696]。
SUPERSEDED-OK THREE_4.txt 八件进入主映射的原三件 [C7697]。
SUPERSEDED-OK HANDOFF_RB_12867.md 既有八件只认静态回执 [C7814]。
SUPERSEDED-OK CLAIMS_HANDOFF_RB_12867.txt 八件原文证的相邻回执 [C7815]。
SUPERSEDED-OK software_5.py 原软件装载见证 [C7818]。
SUPERSEDED-OK HANDOFF_P06_LINK_29Q6.md 本单明确点名的原环境接口文证 [C7930]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_LINK_29Q6.txt 环境文证相邻回执 [C7931]。
SUPERSEDED-OK HANDOFF_CL149_6.md 原门软件候选交接 [C7934]。
SUPERSEDED-OK CLAIMS_HANDOFF_CL149_6.txt 原门软件文证回执 [C7935]。
SUPERSEDED-OK cl149_gate.py 本单指定待审源码，保留原字节 [C7936]。
SUPERSEDED-OK PUBLICATION_6.json 指定待审声明，不据此认定授权 [C7937]。
SUPERSEDED-OK entry_current_o.py 原 06 单颗入口模板 [C8517]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 原通用环境和待补字段模板 [C8928]。
SUPERSEDED-OK current_q4.py 原软件引用核对接口 [C9812]。
SUPERSEDED-OK release_q4.py 原发行与导入核对接口 [C9813]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C169 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\mtr_binding.py | e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde
C171 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C172 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C173 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C186 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\mtr_binding.py | b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd
C235 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C281 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C688 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\install_4.sh.in | 3625b0338f6b810e70f4289a937cd72ab5f4a7e25dfe61940fdccb3b617e3110
C689 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\readback_4.py | 330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b
C818 | sha | T5\cl100_f3_scorer\ego_scorer.py | 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
C830 | sha | T5\cl100_f3_scorer\tests\test_ego_scorer.py | 03f8bcd30f410229f06153e4b7b7c894f8e84ed9b202cb26d1339c6a222d73c6
C831 | sha | T5\plan_2026-10-31_first_training\f1_facts\f1_city_facts.py | f2b1dd20a1d8eb43c5d42335f0f83e30618557b7dd793dc4d277478042e4ee29
C832 | sha | T5\cl63_serial_driver\dev_inputs\build_dev_inputs.py | d83e48e240d251a7bf3cc587eb4205fea0fdb02540308f48955318df99b5c442
C860 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C861 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C862 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\intake_link7.py | f108aa6636895a4d706bd669f241fc5380061664290a9805e403bfa9fb594e24
C863 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\intake_link7.txt | a0f15ddbefe939414213d67d8a81e8681df1e30dd2f4216c475c8e263ac51463
C864 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\basis_7.py | cefd8cd6a9d9e9673971ef2be799b1bad6cbd22d6edbd09b31ea4fbc19aad679
C865 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\scope7.txt | fb31977454cce0201854281886961bb74a022bced8573da088ae106560067591
C866 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\ticket_7.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C867 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\basis7.txt | 819f20c22526b28e55277daf9fea698b662883da9ce34a6fa35edfe035e59fe9
C868 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\pointers_7.py | 2dfd5c840f042adfbecc06d47c22f37cf2cbba9a009ea90baf45e1ed711148b9
C869 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\pointers7.txt | 039eaff34eedcdca9a7dfdb20004b53207e067e0e455796dc8cef1e708b4bbed
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C871 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\make_7.py | 0bfa4b43a365f334f25c155bbcc000731e37701c293725a5258fca1bc591e30b
C872 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\verify_7.py | 065f1acd694bed48a438c15fd506c261d80e6a6caaad8aadca6fff0e1ed56ba6
C873 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\PLAN_LINK7.md | 561eaa564061a12897f5dc1aa188ff85e4b4fe140d1e790d663f0f7de96d9f4d
C874 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CLAIMS_PLAN_LINK7.txt | e58052d672a051285362d26b1c914d5e648e06ddfa5bbea9040fa47446d43407
C875 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\plan_gate7.txt | 542770c8bb65878213c258ffac7fecdb00f2b3d4d62b573b5d9e991b2f1c7b5f
C876 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\verify_7.txt | bfb640a7ad0ab634b64a2fccd582ab54cc32e08a994f48ee51e2678c5cd269b1
C877 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh | 6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e
C878 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\EXPECTED_7.txt | e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836
C879 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\BASE_706.in.json | 4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6
C880 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\IMPORT_706.in.json | a6ab80a14618882d01480baea2586f930f82bc63c0ad0e08bc46222f66436842
C881 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592
C882 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\release_706.py | f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d
C883 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_706.py | 5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65
C884 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6
C885 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\link06_q7.py | 11f896add4c5b45ff22c954da7213008bd8c661dd745197d1856f294ac91f6c6
C886 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\WORKER_706.in.json | 66141db8fe9752786b7d4faf91ecd6c53552cf39959d5df6d6ab0081537db7a4
C887 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INNER_707.json | ea2a4bb922b40af397fbeb5d5233057a33c0cc2a891c857f88d6bc9413721bf7
C888 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\BASE_707.in.json | 13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73
C889 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\IMPORT_707.in.json | ee189ce9cf8b2dd04074364730314cdd8320b2f2361278cd9a5444f60a34b432
C890 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868
C891 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\entry_707.py | dd3db7681bfcb619a5fbdc51166e41f36b5d90c5b4cbd7f12d144dbdd6bea49a
C892 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\release_707.py | 9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f
C893 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_707.py | b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7
C894 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_707.py | 2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f
C895 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\link07_q7.py | 6ae64d0d06aefcf7a9ed6741443c5ed58df233bd80af9652d410bd9767a61fec
C896 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\WORKER_707.in.json | ff1e1cc50b7d072b6fb314d76993c1f69b40a5760185463fa348b9cbfc81cddf
C897 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CONTACT_7.json | 0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44
C898 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\profiles7.diff | ab71fa90725b1e9b1e569d74ed8666da0e2b2fb6437961b0836b9ac5add485bd
C899 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\scan_7.py | a6c1514ea129474d59064c0ab6aee5d344fae0582b8078d91f5455e1a313f264
C900 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\calls_7.json | 428eabf8bcba7906b2ef32fe7b093deeb38f38cede541f9924882c468c540d97
C901 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\scan_7.txt | 33772ab6096f0546e8191a45c3e125f6f2ed1df9e93d66c586f8f26c417a17bc
C902 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\premises_7.tsv | 6bb99602a84e36d0902990ed8d9959f60bbbc29c6e65c7801a0359e5f4223352
C903 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\context_paths7.py | 1bae277cf88a5c33f4eb64eb31c1baa0f990cbd062737fc3539cf42d1b420b51
C904 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\context_paths7.txt | 73498f4dc6a22af04570e6402d627f8a5720f17552e5bdba2dbc194ac234584b
C905 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\raw_index7.py | be93a76982b084b39e6d1f886f7573afe65b9c1bcb9b88b539609f584675ba8a
C906 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\raw_index7.txt | 64c89bd47ca93d01e052fd345225663f75ee62b486540457cc33680ab0a6abb7
C907 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\context_reason7.txt | dc9c045d2ca87e9e51634724d88561aa2136dcfc9e149a6e8bf9f74eb5e31e33
C908 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\context7.diff | 7d565f3960aeb581689b3469a7c84ebe8df49ab85ca3aff4d12c1cdd01930973
C909 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\index_blocks7.py | 91c87d651529baab30d595d64748850ab836523e8dd4d8306959990929ad10fb
C910 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\restore_editor7.py | 240e3cc14a9c40c8b1287bc56a4efaf3516d2b67d6c2dc488fc0f568a9b81caa
C911 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\restore_editor7.txt | ba41bcb8b5f48f53e6223f4d7818a82efceb0dd57946f11ced3e34460dde5663
C912 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\index_blocks7.txt | 0b047c0379d15e0cbf2f8051bea929491bd67426c34405edf4e0251138971c0d
C913 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\extract_schema.py | 02a8df1fd9bb14122d7f955892de1ceca578d9500cfa6325a517147b562cad75
C914 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\added_paths7.tsv | 7f96e91edb062c395d2c01f3cda915f6e2f5ce1be5243be525c19dae179fb765
C915 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\tail_commands7.json | 79c3c6b470fc0c8a779ed11d8011cd7a4ac2ebccdf546c85d667ae21e18233a7
C916 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C917 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\03_s07_f3.worker.in | efc137a256eaeb52a48709c5b3c2bcb09270a46fcf72e15104df056a76383ec4
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C6618 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\runtime_q6.py | a967a8080eb63541542a175e374ff1371e71d37c47f32b814e0d5a38140f01ee
C6619 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\link06_q6.py | 3c76498a1fdc3c4d1d5b02e0c36b7605a7f9820d44a838cedbd0e11016147f97
C6622 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\WORKER_LINK_Q6.in.json | e7c177f56ed108abb2d58688203eb488c76169fd1a7195ba828f7e3f7d00491b
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C7697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C7814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\HANDOFF_RB_12867.md | 6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39
C7815 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\CLAIMS_HANDOFF_RB_12867.txt | c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de
C7818 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\software_5.py | b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203
C7930 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a
C7931 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\CLAIMS_HANDOFF_P06_LINK_29Q6.txt | fd63ffe742c598e047cc37697428953eee27dc0d4510c14cd3285927423a5b2a
C7934 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\HANDOFF_CL149_6.md | 5c282dd766831a18eadb04d3ce5667003ffd4b9d54040dc7a28610744af49906
C7935 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\CLAIMS_HANDOFF_CL149_6.txt | edbd77abb39aa09c110e8d9c193e219f7ba24eed1bafeb10c69923bb29861709
C7936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C7937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PUBLICATION_6.json | 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a
C8517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
C9812 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\current_q4.py | 49ee6204cba066f47951ea81549c2a4efdacd4f26fe59deee6b165501596145f
C9813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c
```
