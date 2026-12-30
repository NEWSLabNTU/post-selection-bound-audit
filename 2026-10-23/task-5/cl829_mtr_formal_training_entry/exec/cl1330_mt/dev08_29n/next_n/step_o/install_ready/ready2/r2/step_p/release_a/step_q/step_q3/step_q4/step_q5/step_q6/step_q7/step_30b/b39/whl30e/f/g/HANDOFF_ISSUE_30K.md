# 开发 06 首笔受托进程交接 [C1430][C1438][C1444]
Tier 1 - 本机原版本岗第二项。临发与收尾各用当时的独立证据，错用会混淆受理号和真实预约号 [C1430][C9043]。
Action: none

**交付**　issue06_k.py 的 First06 接通原单笔入口。SHA-256 为 66449bd99a0a12778a555e87099a6d586ed44a7bff3f68e7fc2d84c36801fb22。同目录 CALL_ISSUE_30K.txt 第 7–18、26–27、34–40、45–48、54–57 行分别是已有受托进程的调用。后到的事件按段调用，不串成无条件启动脚本 [C1438][C1444][C1430]。

## 第 0 步　文证、职责及冲突 [C1430][C1431]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。按 v4 先核相邻回执存在、摘要、末行 RESULT: PASS、填时后所载摘要与正文原字节，记录随附。普通接口和分工来源的核对另存，均只取点名范围 [C7012][C1430][C1431][C1432][C1433][C1434][C1435][C1436][C1437]。
本单第 5 行和职责意见第 5、9–11 行相合，未见登记人独占制件的相反依据。仅开发 20261006、01_s06_f3 的 minimum_usability_gate 一次。批准人为负责人，统筹持原答、发单、复核并保管共用日志，118 受托岗依原签、登记和当次原答实办用途件。已有同号件只核一次。批准和工程制作分别记人。前次交接中尚待明确的制件分工至此有据，正式执行令、当次核交、使用时段和未用状态仍须据实取得 [C1430][C9062][C9063][C8867][C8928][C8929][C9043][C9044][C9059][C9061]。
第 7 行复用原请求和软件。第 8 行仍由统筹掌管权威本。与原入口、日志写端和受托职责相符。首笔原行中的未填位与旧版未发行状态均保留，未把模板当已发行件。未发现需改变这两条的相反原证 [C1430][C3322][C3323][C9060][C8873][C8874][C8912][C9043]。

## 1　当次原件的直接出处与调用 [C1430][C1444]
- **行政核交**　原环境岗 receive_join_j.receive 第 40–86 行的一次返回供 layout 使用，含双卷、日志元数据、实测环境和控制根。统筹另交原任命、两端同一前缀头和独占依据。费用交原承诺及未体现额，基准据 RUNTIME_06H.json。每件核原凭、投影、来源和批次。receive06 第 75–87、141–157、167–235 行，volume29j 第 92–125、172–192 行仅给临时选卷。应接号为原锁内最大显式号加一，真实号仍由写端分配 [C6731][C6732][C9043][C8864][C6123][C1248][C1438][C1444]。
- **用途与请求**　正式执行单限权后，原岗和统筹核原登记、原用途、当次申请和问答、受理时刻、有效期及唯一未用。只接正式用途件的 approved_gate_ref。request 复用 enter_request06_j.prepare 第 112 行起和 join_30j.join06 第 151 行起。沿原同批七个缓冲，在内存内生成原请求，保留批准原文、用途件和受理件各自的身份。不要另跑旧示例 [C1430][C9059][C9060][C8984][C1397][C1354][C1438][C1444]。
- **场址及受理**　按原控制件说明第 27–28 行，本次 issue_pin 进入独核审核体，按 route_7.site 交原字节及其摘要，再独核完整 site 文件。原 CALL_30I 第 24–30 行规定首笔十字段受理原件，prior 为空。其整件摘要供工作程序使用，独立行政投影另带 issue 和 lease。接收人、原安装身份、原路径、原审批引用、有效场址及逐件独核值由本次受托流程供给 [C8855][C8856][C870][C1312][C1302][C8864][C8705][C6129][C1444]。

## 2　实件形成、业务入口和同号核销 [C1430][C1438]
- **组装及交付**　原软件交接第 42–43 行及独核第 3 行定位 c06、READY_06_I.json 和本颗参照。compile 用原 materialize 第 182–224 行衔接固定 27 件和当次 site、admission、request、spec、worker 五件，核 32 件及启动原文与逐件清单相符。原程序按其列名依赖取用基础软件。启动正文和最终绑定另列。为承接原 bindings 角色，本次将原行、同次身份、目标、用途引用、清单及启动摘要用稳定编码合成独核附件。它不更改原行或控制根，不赋予权限。issue 在原批准投影与字节相符后返回受托发行件，传送和实装由原受托口办理 [C8873][C8874][C8876][C1308][C1310][C1301][C1302][C1192][C8855][C1438][C1444]。
- **临发**　handoff 对请求、工作程序、启动正文、规格、探针、绑定表分别核实际回读与独立投影。原 final_inputs 接同次行政帧，review_first 接完整作用域、实时时段、双卷、保管与同精度历史核对。原 entry29 第 82–131 行及 desk29j 第 148–167 行核本次批准、受领方、独占、无在途、见证安排等。核符后只交原启动正文。正式单下由原启动方一次接原探针、worker、link06_b.main、keeper06.checkout 和原业务入口。日志时间、实际业务预约和真实退出不能从计划号代填 [C6732][C6123][C6129][C6110][C8705][C3206][C994][C9068][C8912][C1438][C1444]。
- **收尾**　实际结束后才接原保管受理、同进程入口、回签、记录、上下文、独立真退见证、双份核对和完整证据引用。close 按 access_io 第 67–84 行核私有副本原前缀及相同号的预约、正常关闭两行，再调用原 close06_i.settle 第 74–126 行及 desk.reconcile。仅原域同卷原子公布核销回执成功后返回经核后缀交统筹，未提供权威本写入口。原子范围仅为核销回执。任何不明留原号、原证，不重发 [C1430][C9043][C8912][C1216][C1280][C916][C281][C8873][C1438][C1444]。

## 3　验收计划与边界 [C7012][C1440]
验收计划 PLAN_ISSUE_30K.md 的 SHA-256 为 9a22860c253e0d6b926610944b45f271241be47454dc44197bc5e3a184be7af2。计划与回执先核符后，按表内四行用同目录 check_issue_30k.py 一次，SHA-256 为 cfe7475538f20bbfea0bd75c4f6ad1182eee7e7ec832339b696cdf5282c798fd。每条依据、正例和单变项反例见原计划。原始输出 records/check_issue_30k.txt 共 82 行、65 对观察与预期，含身份和前后摘要核对。退出为零，原摘要不变 [C1438][C1439][C1440][C1441][C1442][C1443][C1447]。
所证为首笔普通定义的装入、八处原函数参数绑定、虚构字节的清单、附件、六件回读和后缀边界。单改来源、阶段、文件、独核摘要、前缀、预约或关闭等反例依原计划拒绝。未运行真实行政交叉核验、原整套演练、实际核发、传送、接站、日志操作、业务、核销或实收。无原授权实件、真实输入或新的现场证据进入本次工作。实际是否可发仍按原权限与当次证据核定 [C1430][C1439][C1440][C1443][C1447]。

## 4　前提文件与破坏性命令扫描 [C7012][C1445][C1446]
本段 Codex 自有扫描用本会话原生记录和展开操作底单。原生调用从第 51523 到 51967 行共 65 条，展开操作 436–480。未删节原输出 records/trace_issue_30k.txt，逐项前提、背景、工具和支撑节记录在 records/premises_issue_30k.tsv，共 78 项，未分类为空。命令命中仅五条 Tee-Object 写本次新记录。无远端命令或本次 SSH 观察，无应有未见的本机前提件。各阶段真实材料属未到的事件，未列为文件缺失 [C1445][C1446][C1447][C1448][C1430]。
扫描边界外手补如下。展开底单写入及取摘要，扫描器写入、执行和前后取摘要，扫描原输出与分类表写入及取摘要均为本机工具。本文及相邻回执、records/gate_handoff_issue_30k.txt 只用于本次交接，原 ticket_f.py 和 gate_all.py 按既有规则读本文及所列文证，写新回执并留原输出。解释器标准库和原文证门内部依赖未逐项跟踪。未另派任务 [C1445][C1446][C1447][C1448][C1117][C05][C7012]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK prepare.py 原签批程序中的固定常量依赖 [C281]。
SUPERSEDED-OK route_7.py 原现场映射及前序核对 [C870]。
SUPERSEDED-OK desk.py 退出后原核销依据 [C916]。
SUPERSEDED-OK link06_b.py 原同次入口程序，限静读 [C994]。
SUPERSEDED-OK ticket_f.py 原文证门调用器原字节另存 [C1117]。
SUPERSEDED-OK worker06_g.py 原工作程序生成器 [C1192]。
SUPERSEDED-OK 01_s06_f3.bindings.in 本颗的原登记固定字段 [C1216]。
SUPERSEDED-OK RUNTIME_06H.json 本颗原软件运行口径 [C1248]。
SUPERSEDED-OK close06_i.py 只供原保管人退出后独立归结 [C1280]。
SUPERSEDED-OK pack_30i.py 两颗独立的软件装配 [C1301]。
SUPERSEDED-OK material_30i.py 仅保管人获批后适用的组装函数 [C1302]。
SUPERSEDED-OK READY_06_I.json 本笔原软件清单 [C1308]。
SUPERSEDED-OK reference.json 本笔既定软件参照 [C1310]。
SUPERSEDED-OK CALL_30I.txt 沿首笔原受理口径 [C1312]。
SUPERSEDED-OK join_30j.py 原岗既有前段，保持原字节 [C1354]。
SUPERSEDED-OK enter_request06_j.py 同版原单笔内存入口，沿原交接 [C1397]。
SUPERSEDED-OK P06_ISSUE_PREP_30K.md 本次第二项的有效原单 [C1430]。
SUPERSEDED-OK CLAIMS_P06_ISSUE_PREP_30K.txt 本次第二项原回执 [C1431]。
SUPERSEDED-OK zero_30k.py 本次接单核对 [C1432]。
SUPERSEDED-OK zero_30k.txt 本次接单核对原始输出 [C1433]。
SUPERSEDED-OK source_30k.py 本次按原件取普通接口 [C1434]。
SUPERSEDED-OK source_30k.txt 接口定位的原始输出 [C1435]。
SUPERSEDED-OK roles_30k.py 本次首笔普通来源核对 [C1436]。
SUPERSEDED-OK roles_30k.txt 角色核对原始输出 [C1437]。
SUPERSEDED-OK issue06_k.py 本次版本接入增量，原入口及签批分工不改 [C1438]。
SUPERSEDED-OK check_issue_30k.py 本次只验新增连接 [C1439]。
SUPERSEDED-OK PLAN_ISSUE_30K.md 本次首次运行前的冻结计划 [C1440]。
SUPERSEDED-OK CLAIMS_PLAN_ISSUE_30K.txt 本次冻结计划回执 [C1441]。
SUPERSEDED-OK gate_plan_issue_30k.txt 本次计划填时及门输出 [C1442]。
SUPERSEDED-OK check_issue_30k.txt 本次增量核对原始输出 [C1443]。
SUPERSEDED-OK CALL_ISSUE_30K.txt 本次交接所用分段调用，沿原受托域 [C1444]。
SUPERSEDED-OK events_issue_30k.json 本段 Codex 展开操作 [C1445]。
SUPERSEDED-OK trace_issue_30k.py 本段 Codex 自有扫描器 [C1446]。
SUPERSEDED-OK trace_issue_30k.txt 本段扫描未删节原输出 [C1447]。
SUPERSEDED-OK premises_issue_30k.tsv 本段前提底单 [C1448]。
SUPERSEDED-OK 01_s06_f3.in 本颗原入口模板 [C3206]。
SUPERSEDED-OK BINDINGS_0607.in.json 只取首笔原行 [C3322]。
SUPERSEDED-OK PREFLIGHT_241.in.json 区分现场行政记录与程序摘要 [C3323]。
SUPERSEDED-OK desk29j.py 首笔临发使用的原核对程序 [C6110]。
SUPERSEDED-OK volume29j.py 双卷接收和临发核对原接口 [C6123]。
SUPERSEDED-OK entry29.py 首笔六件独核原接口 [C6129]。
SUPERSEDED-OK pack_join_j.py 原环境岗行政帧软件 [C6731]。
SUPERSEDED-OK receive_join_j.py 原行政帧接收和末段投影 [C6732]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK admin_link.py 原保管投影程序 [C8705]。
SUPERSEDED-OK HANDOFF_P06_CONTROL_I.md 仅取本颗原受理和接点说明 [C8855]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_CONTROL_I.txt 原受理说明回执 [C8856]。
SUPERSEDED-OK receive06.py 原行政接收程序 [C8864]。
SUPERSEDED-OK P09_P06_APPOINTMENTS_29H.md 沿用原执行和保管任命 [C8867]。
SUPERSEDED-OK HANDOFF_P06_30I.md 首笔控制件与收尾程序的原交接 [C8873]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_30I.txt 原控制件交接回执 [C8874]。
SUPERSEDED-OK P06_pair_30i.txt 沿用本颗既核的软件口径 [C8876]。
SUPERSEDED-OK access_io.py 本笔预约和关闭格式，限静读程序 [C8912]。
SUPERSEDED-OK P06_AUTH_30J.md 原批复范围行政说明，仅定位分工 [C8928]。
SUPERSEDED-OK CLAIMS_P06_AUTH_30J.txt 原批复范围行政说明的文证回执 [C8929]。
SUPERSEDED-OK HANDOFF_JOIN_30J.md 沿原首笔缓冲口径 [C8984]。
SUPERSEDED-OK HANDOFF_P06_JOIN_30J.md 沿原受托岗同一笔工程交接 [C9043]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_JOIN_30J.txt 原受托岗交接回执 [C9044]。
SUPERSEDED-OK HANDOFF_GATE_30J.md 原单次接入交接 [C9059]。
SUPERSEDED-OK CALL_GATE_ENTRY_J.txt 原入参约定 [C9060]。
SUPERSEDED-OK CLAIMS_HANDOFF_GATE_30J.txt 原交接回执 [C9061]。
SUPERSEDED-OK DUTY_MTR_06_30K.md 仅作分工的行政依据 [C9062]。
SUPERSEDED-OK CLAIMS_DUTY_MTR_06_30K.txt 分工文证回执 [C9063]。
SUPERSEDED-OK keeper06.py 原受托保管程序，限本次首笔 [C9068]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C281 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C916 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C994 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a
C1117 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ticket_f.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C1192 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef
C1216 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.bindings.in | 9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff
C1248 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\RUNTIME_06H.json | a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5
C1280 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\close06_i.py | 5d53bd106245d087bcea4fb540fb1370386e82d5f2c53e1b9c013b7903676c65
C1301 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\pack_30i.py | 1427f064b03ce303bc0ccfb1ce5714cc7d46be961ee5b793f286b33b6ada53c0
C1302 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\material_30i.py | 8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18
C1308 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\READY_06_I.json | dd7876efcda30d2ce124f2cb8600397086e1f4a1d04db677099cad7d62c8c987
C1310 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\c06\custody\reference.json | ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef
C1312 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CALL_30I.txt | 262c570a0a9ebaea1726b3057d6c1caa62ba6135baaf687a82174c0260db7e1d
C1354 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\join_30j.py | 1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c
C1397 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\enter_request06_j.py | c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2
C1430 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ISSUE_PREP_30K.md | 3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8
C1431 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ISSUE_PREP_30K.txt | 3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e
C1432 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\zero_30k.py | 105de7a885036db40bab4e0097210ac89dea350bef728580e06e93410cb079a4
C1433 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\zero_30k.txt | e94abaf8bb5c1dfc156ef889c903ae180a9a81572fa47e98b78e948c50f1c12a
C1434 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\source_30k.py | 97e1c0170510b798005412c900fd4fe2af32f56dce03a6d358d907e663df6ed5
C1435 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\source_30k.txt | 9f08bcfe61b5373a07c2629d4003c257879262058dd2ba7306555563e04f9b52
C1436 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\roles_30k.py | 24822e6f2fd46956103f48a5d8c7cfa93cd2f656ba904eb72fbd6ecba8d29111
C1437 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\roles_30k.txt | e4460d534dd71ea50aaf7016db308b56f4026ee437d9f6d3b690d36b61748d4a
C1438 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\issue06_k.py | 66449bd99a0a12778a555e87099a6d586ed44a7bff3f68e7fc2d84c36801fb22
C1439 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\check_issue_30k.py | cfe7475538f20bbfea0bd75c4f6ad1182eee7e7ec832339b696cdf5282c798fd
C1440 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\PLAN_ISSUE_30K.md | 9a22860c253e0d6b926610944b45f271241be47454dc44197bc5e3a184be7af2
C1441 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_PLAN_ISSUE_30K.txt | dfdfdefb9d629840e1516e46dc1a9bd601a9e747763e188668347754c43286d5
C1442 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\gate_plan_issue_30k.txt | fe05475019c545e5afb926c54154ca50627afb31f81000cb0e764a73c37ea224
C1443 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\check_issue_30k.txt | 294cb4b65123c808a17342325a9eacc6b9b9bcc05284a3faec48e14fccaa8f15
C1444 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CALL_ISSUE_30K.txt | a5efcd63b59aae27f7e8d1620cc3892a6531635f788db7da01eb6497173c3398
C1445 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\events_issue_30k.json | b101bb13fb04ec94ebd2bfd5ed9545b04311a42f7ae5c0e70075979db12bfdc6
C1446 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_issue_30k.py | c7734f5fd122e4c1d3e78ff1dc17a58cb25cfac0cc75818dd7b6d64b73bb3994
C1447 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\trace_issue_30k.txt | 01c04e05774f6aa2eb6cecb82c57b5e416d13d1d2d5e423d4ae888b16664be9a
C1448 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\premises_issue_30k.tsv | c33a0417f8a1e2612b0b9e87d88e3eac6ba982379e2140678475aac23cf5f6ae
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C6110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C6123 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f
C6129 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C6731 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e
C6732 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C8705 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C8855 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673
C8856 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P06_CONTROL_I.txt | e55f727a7ec280f21da09766407d29094a7c2eb4d47a053aa99df402faae2b01
C8864 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C8867 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C8873 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_30I.md | be050744e24bc484e6cf6de0ba2483a2d18403aad256d376a326bc59ccc2e9ae
C8874 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_P06_30I.txt | 08e23b834cc9bd900c6596a6838a65e1a9aff48e8c1347e2c644347215c15877
C8876 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P06_pair_30i.txt | e8fdc23c415069c8193872a8f71d7964a3d8ec8d1bf1ccc5481548adb03da2e6
C8912 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C8928 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_AUTH_30J.md | f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672
C8929 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_AUTH_30J.txt | 2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a
C8984 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_JOIN_30J.md | d6782bb96e6a0aeb64b1069f4af5b2a807df7e4e2acaa8f5760caf80ae7016d8
C9043 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_JOIN_30J.md | 9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82
C9044 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P06_JOIN_30J.txt | 1298e59d53d6b8051cd5f5b95ffb4bc743f9fd7535f886c5c9682dd23580fd3d
C9059 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_GATE_30J.md | a70255458f6eb6a0efadda422fe6c26c7de5f8ad7a559e25c186d7933884905e
C9060 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CALL_GATE_ENTRY_J.txt | 2ec153bce20bf2f95cf3196830b77f27ec384fb36b3f7fc8c1e7e65cb1395b6d
C9061 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_GATE_30J.txt | 71d1ff55ee9a752ebdc30d00858ebf66bb8d71b0a0469f5f322b80a51b1e5966
C9062 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\duty_30k\DUTY_MTR_06_30K.md | 65725e91e828f78e3d416b69fc40f76de6a1cbaf5e28ee9c48ccd265648f99a8
C9063 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\duty_30k\CLAIMS_DUTY_MTR_06_30K.txt | d1128be75ce569aca57544b63cee5678e406c5c92b831be8d662adeeb7386c64
C9068 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a
```
