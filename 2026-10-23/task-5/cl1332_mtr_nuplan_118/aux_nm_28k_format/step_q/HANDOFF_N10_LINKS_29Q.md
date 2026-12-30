# 29Q　MTR nuPlan 开发 N10 原动作和窗口接口逐项交接 [C9510][C9570]
Tier 1 - 同名函数的超差处理不同。接错会改变保留的行，还可能重复计分。本件只核普通代码和已有交接 [C9571][C9596][C9597][C9598][C9599][C9600][C9603]。
Action: none
台北 2026-12-29 22:52。118 原岗交统筹。最短补件是原出具方指认 MTR 动作与窗口 CSV 生成函数、CL152 描述生成函数、CL168 读表函数和对应版本契约。无需业务样本。原逐窗出口可以复用，未证目标转换 [C9620][C9572][C9574][C9583][C9653]。

## 第 0 步 [C9510][C9511][C9512][C9513]
按第七版 research-core、research-analysis 和核对纪律 v4，先验相邻回执、末行、填时正文与摘要。核原核收件、格式单、原首段与续段各自回执，复用原两份追溯。队列表限本机已有程序对应，原格式单只在原契约能证无损时补。两者与旧件相符，未见本岗理由冲突。本轮没有普通评分转噪声用途、现场发出、实物读取或旧补证重启 [C7012][C7013][C7014][C9655][C9656][C7195][C9571][C7202][C7203][C7204][C7205][C9514][C9515][C3740][C3741][C9516][C9517][C9518][C9519][C9558][C9653]。

## 1　从生产到消费的实际接点 [C9563][C9564][C9585]
按原交接的源码身份，新增静核四件。以下只写已证源字段与实际接收位置，未给目标表自定列名 [C3780][C3765][C3744][C3747][C9564][C9573][C9574]。

**可复用的原调用。** 对开发 06 已验的 N2 单幅，原内存调用为 `rows, best = noise06_window.standard_n2(registered_scores, window, wid, xy)`。window 由原 bind_window 交入，xy 为另由受托方投影的同窗输入。本次仅作源码定位。N1、N1b 各自走原 search_draws，不能塞入此处 [C9583][C3780][C9586][C9587][C9588][C9592]。

| 原端 | 真实字段和顺序 | 接收约束及出处 |
|---|---|---|
| 窗和动作 | 按原序保持 window_id。a_type、o_slot、i_index 与 kind、slot、candidate 按原规则对应，另保留 object_id、candidate_id。 | 原生、删除、替换的顺序和缺位原值不改。input_sha256 依本侧原输入，跨侧同键不能靠两侧输入摘要相等认定 [C9591][C9657][C9593][C9594][C9595][C9589][C9590][C9645]。 |
| 逐行动作 | window_id、action、input_sha256、losses、gains、descriptive。收益为本侧原生误差减动作误差。 | 三项为 top1_ade_mm、minade_mm、weighted_ade_mm。top1_endpoint_3s_mm 单列描述。替换行带 G_del_mm、G_fill_mm 和 T6_residual_mm，赢家改变时才写 native_winner_ade_mm。不得补零或自行舍入 [C9605][C9606][C9652][C9649][C9650][C9608][C9651][C9607][C9577]。 |
| 逐窗结果 | best 含 choice、action 和 gain_mm。严格增大才更新正收益替换，未选则 abstain。 | 可评分窗还需 scorable、vehicle_day 和 key 中的 recording_id。原噪声 meta 仅含窗号、输入摘要及本分支动作，不能提供这些独立事实 [C9609][C9610][C9611][C9614][C9615][C9589][C9590][C9658]。 |
| 支持与异常 | 掩码不足保留不可评分原因，无动作行。投影异常写独立 invalid，跳过主窗流。 | 两种情况不可互换。异常回执留原处置。不能从单窗返回值推定全体窗资格 [C9612][C9613][C9617][C9578][C9658]。 |

**两个容易误接的入口。** registered_scores.score_window 和 wfledger.scoring.score_window 的参数名相同。前者在超差窗的行内加标记，后者遇分解或替换残差超线会抛出异常。仅按函数名接入会丢掉这种区别。沿前段锁定前者，后者仅保留已批准的相应函数用途，不改变原阈值 [C9596][C9597][C9646][C9598][C9599][C9600][C9586]。
ScoreFiles.collect 取得标签投影，随后对可评窗调用本模块的 score_window。其 prediction_reader 只替换预测来源。wfledger.scoring.score_ledger 同样自行取预测后评分。两处都不能作为已算 rows 和 best 的直收入口。再次调用会让可评窗重新计分 [C9601][C9602][C9603][C9604][C9587][C9588]。
原 collect 以 canonical 行加换行分别写入两个内存缓冲，commit 按 ACTIONS.jsonl、WINDOWS.jsonl 各自字节取摘要。write_radii 验原动作流、账摘要和逐行身份，只支持原用途，不能赋予 CSV 目标身份 [C9647][C9648][C9616][C9623][C9624][C9618][C9619][C9580]。

## 2　原端最小缺件与验收边界 [C9570][C9571][C9572][C9574]
- 最短核对路径是由原评分与描述程序出具方指认普通程序。已持依据未定位具名保管人或可核的正式版本。需同版两表的表头、类型、行序、单位、保留位与舍入、缺省与不可评分表示、编码和换行，以及 CL152 生成与 CL168 消费函数及其依赖。已核十四件中三处 CSV 命中均为设备查询格式，原登记会话未持正式生成器。本次未扩大查找 [C9620][C9572][C9575][C9579][C3742][C3743][C9581][C9582][C9621]。
- 正式接收时另由两侧出具动作、窗口四份目标表预期摘要和两份独立 T1_B1。源 JSONL 摘要只核源流。不得用单窗 best 或三项 ADE替代描述结果。两档 N2 可独立准备，原方法分组、资格、封存、计次与逐次受托许可不动 [C9580][C9622][C9514][C7202][C9571]。
- **验收计划。** 只核既有程序对应关系。原件、定义、调用和字段摘录逐项见 source_links.py 及 records/source_links.txt。四件按原交接摘要先核，只解析源码，不导入、执行或接收研究输入。旧五项手例不重跑。目标读写函数未获指认，未构造新适配、目标行或成功样例。以后只有同版接点齐备才可按原单用自造行验无损，原键序应保留，单改一个动作键应被识别。本件无新增业务程序或此类验收结论 [C9563][C9564][C9585][C9584][C9573][C9574][C9654][C3740][C7204]。

## 3　引注工具纠因及前提扫描 [C7012][C9626][C9634]
- 自用文稿编辑器首个输入和报错原样见 records/raw_lexical_input.txt 第 3 至 11 行。单引号内多写转义，解析器在运行编辑器前报语法错误。只打印原值定位，先写原因，再另存两版及 records/citations.diff。仅纠正一处引号，保留全部五十五个备选位置。修正版运行一次，前后文件摘要相同。未改被核代码、原例或预期。首次原输入、诊断、原因、修订输出、差异及终端读回逐件附后 [C9625][C9626][C9640][C9627][C9628][C9629][C9641][C9630][C9631][C9632][C9642][C9643][C9644][C9636]。
- 原样附 records/scan_n10q.txt 的角色和支撑节次，承接共同第零步底单 records/scan_5q.txt。自用扫描限本会话第 31373 至 31549 行。命令 27、调用 22、编辑 8，有交叠，未解析行为空。两处命中为前件文字与扫描表达式，原文见 records/lex_n10q.txt。无站端命令、服务器读数或回件。未定位版本不等于具名文件缺失。程序内部依赖由原绑定工具按设计读取，扫描不覆盖系统内部。截止后手补扫描读回、词面及编辑器回执摘录、本文及填时副本、文证工具、相邻回执与摘要读回，均为本地工具 [C9521][C9633][C9634][C9635][C9636][C9637][C9638][C9639]。

SUPERSEDED-OK AUX_RESUME_29Q.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9510]。
SUPERSEDED-OK CLAIMS_AUX_RESUME_29Q.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9511]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK AUX_QUEUE_29Q.tsv 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7195]。
SUPERSEDED-OK RECEIPT_AUX_28K_r2.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7202]。
SUPERSEDED-OK CLAIMS_RECEIPT_AUX_28K_r2.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7203]。
SUPERSEDED-OK DISPATCH_N10_FORMAT_28K.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7204]。
SUPERSEDED-OK CLAIMS_DISPATCH_N10_FORMAT_28K.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7205]。
SUPERSEDED-OK HANDOFF_NM_28K.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9514]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM_28K.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9515]。
SUPERSEDED-OK HANDOFF_NM_FORMAT_28K.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3740]。
SUPERSEDED-OK CLAIMS_HANDOFF_NM_FORMAT_28K.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3741]。
SUPERSEDED-OK noise06_window.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3780]。
SUPERSEDED-OK ledger.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3765]。
SUPERSEDED-OK registered_scores.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3744]。
SUPERSEDED-OK scoring.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3747]。
SUPERSEDED-OK trace_format.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3742]。
SUPERSEDED-OK keys_format.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3743]。

```claims
C9510 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_RESUME_29Q.md | 92ed1b2a01ec24b496785eaa6347b760f5d38cdb509b6468451ac4043d316de6
C9570 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_RESUME_29Q.md | 8 | contains "只补本机生产消费接口、原噪声动作及窗口格式"
C9571 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\AUX_QUEUE_29Q.tsv | 27 | contains "仅核已有程序对应关系"
C9596 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 11 | contains "def score_window(meta, prediction, gt)"
C9597 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 79 | contains "def score_window(meta, prediction, gt)"
C9598 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 42 | contains "window_residual_exceeded=True"
C9599 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 92 | contains "registered decomposition residual exceeds tolerance"
C9600 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 103 | contains "registered T6 residual exceeds tolerance"
C9603 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 107 | contains "rows, best = score_window(meta, read(meta), gt)"
C9620 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\HANDOFF_NM_FORMAT_28K.md | 7 | contains "第一缺件是 MTR 版目标程序及格式依据"
C9572 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28K_r2.md | 20 | contains "原登记会话也未持正式生成器版本"
C9574 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_FORMAT_28K.md | 6 | contains "不为凑验收而做包装"
C9583 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 41 | contains "N2 交 standard_n2"
C9653 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_RESUME_29Q.md | 9 | contains "只用本岗已准普通代码"
C9511 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_RESUME_29Q.txt | a7834b704ff5fcc89a6f51ac3f87646a5235ec367d8d1ed4b012e9959d6cdedc
C9512 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q3\zero_auxq.py | 9e048bc28950ad5e2cc505d2c3aefe3c2af10a912e6625a20ee2e7cb92ae038b
C9513 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q3\records\zero_auxq.txt | f90157b699e37ffc01850960e4a1e1a9049e51530bd8a8f26d6a60a7f5805f56
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C9655 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q3\records\zero_auxq.txt | 4 | contains "last observed= RESULT: PASS"
C9656 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q3\records\zero_auxq.txt | 6 | contains "recorded SHA observed= True"
C7195 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\AUX_QUEUE_29Q.tsv | 5d30a7d3abb3f69a33e346b145827fd42ed667d8c6f46f3c30295f7e5550b38c
C7202 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28K_r2.md | af7014d38578c747a7ceea8d3ec8321b8ff21c32e8503ef8d1fe190586d74ec3
C7203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28K_r2.txt | c1b6d567230fe2a77ea8861aa159a7b946cde0aa4cb22a1573bb0f81047d2ce3
C7204 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_FORMAT_28K.md | 7cce5281aaa1987a0c3166c20433dd3794f1444181fdfd0ad159177e9dbcf84c
C7205 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_N10_FORMAT_28K.txt | cd6414a4f1ee70b70b137a9492c8a7ade552ae4fb334ca6dec277bfc6dff1340
C9514 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 8bddfe798c20333f9ac717a60a57c3254d606160f6a1df9691be776740706db0
C9515 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\CLAIMS_HANDOFF_NM_28K.txt | 2a033f03a6de0938c30962df0c52ad7eedca7408c1c157efaa397a4d8d428a1b
C3740 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\HANDOFF_NM_FORMAT_28K.md | 300645799bde9ccba7374c8df7978cf00b5b1588d59d19491b91d892295ffb8f
C3741 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\CLAIMS_HANDOFF_NM_FORMAT_28K.txt | 48e8ac429095abd4fc1d65146aa238b3edff6f78cff2d794263e772748dc3438
C9516 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q3\prior_nm.py | 6286ae3f344c3b5e51936d134ffac631259ec2cb32650456f11a3bc8f2896155
C9517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q3\records\prior_nm.txt | 6993ec2132c41b36d4cdfacae56581e984205c828d1adb56e1659a6eaf120f61
C9518 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q3\reuse_nm.py | a7b8eae62297be0740c897da7f80fc437d90b8b2264291e467a5c4fb1309dbd1
C9519 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q3\records\reuse_nm.txt | a2dd3be3e75bc499cf156f2f2829cbc40680f8423efacafdfac827a5ca4b1ef8
C9558 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_RESUME_29Q.md | 8 | contains "不再开原补证单"
C9563 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\source_links.py | 2269b2e0b95714baee3fd88d56c790a3c7ffdc4a79f1a1313a3d0e8ee9868a6d
C9564 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\source_links.txt | b01b783f4a88d3c3f95ddca570a66ac675314ab5ee5ff24e7205f6913123540c
C9585 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\source_links.txt | 572 | contains "source-side binding inspection count observed= 4"
C3780 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | d73c14a97dcb6d73dce1fd23f0e7c9c0ba7ad24ee699a9d296d658d637094495
C3765 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C3744 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C3747 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C9573 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_FORMAT_28K.md | 4 | contains "先核实际字段、单位、精度、行顺序和键约束"
C9586 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 120 | contains "registered_scores.score_window"
C9587 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 127 | contains "rows, best = adapter.score_window"
C9588 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 129 | contains "return rows,best"
C9592 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 138 | contains "SEARCH_ONLY"
C9591 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 101 | contains "'a_type','o_slot','i_index'"
C9657 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 89 | contains "KINDS[a['kind']]"
C9593 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | 36 | contains "object_id=slots[a.slot]"
C9594 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | 37 | contains "candidate_id=candidates[a.candidate]"
C9595 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | 79 | contains "wid in seen"
C9589 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 108 | contains "meta = dict(window_id=expected.window_id"
C9590 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\noise06_window.py | 110 | contains "meta['actions'] = actions"
C9645 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\HANDOFF_NM_FORMAT_28K.md | 17 | contains "窗按 index 的 windows 原序"
C9605 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 25 | contains "input_sha256=input_sha"
C9606 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 27 | contains "registered.descriptive_row"
C9652 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 21 | contains "base[metric] - loss[metric]"
C9649 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 16 | contains "weighted_ade_mm"
C9650 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 18 | contains "top1_endpoint_3s_mm"
C9608 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 36 | contains "T6_residual_mm=t6"
C9651 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 28 | contains "loss['top1'] != base_mode"
C9607 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 29 | contains "native_winner_ade_mm"
C9577 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\HANDOFF_NM_FORMAT_28K.md | 18 | contains "源程序不证明目标 CSV"
C9609 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 45 | contains "registered.window_best"
C9610 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 74 | contains "gain > value"
C9611 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 76 | contains "'abstain', action=best, gain_mm=value"
C9614 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 110 | contains "scorable=True, best=best"
C9615 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 111 | contains "recording_id=meta['key']['recording_id']"
C9658 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\HANDOFF_NM_FORMAT_28K.md | 23 | contains "分组、掩码处置及完备性仍需调用方从独立来源给出"
C9612 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 102 | contains "self.invalid.append"
C9613 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 105 | contains "scorable=False"
C9617 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 121 | contains "owner_disposition_required"
C9578 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\HANDOFF_NM_FORMAT_28K.md | 19 | contains "没有动作行"
C9646 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 40 | contains "if any(abs(d) > tolerance"
C9601 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 96 | contains "def collect(self, ledger, labels"
C9602 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 100 | contains "if first else labels.projected[wid]"
C9604 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 121 | contains "score_window(meta, ledger.read_predictions(meta), gt)"
C9647 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 109 | contains "self.actions.write(canonical(row)"
C9648 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 112 | contains "self.windows.write(canonical(window)"
C9616 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 115 | contains "'ACTIONS.jsonl': self.actions.getbuffer()"
C9623 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 117 | contains "actions_sha256=hashlib.sha256"
C9624 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 118 | contains "windows_sha256=hashlib.sha256"
C9618 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 161 | contains "receipt['actions_sha256']"
C9619 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 151 | contains "radius action identities disagree with the stored scores"
C9580 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\HANDOFF_NM_FORMAT_28K.md | 25 | contains "两份 T1_B1"
C9575 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\HANDOFF_NM_FORMAT_28K.md | 15 | contains "按件核 14 个文件"
C9579 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\HANDOFF_NM_FORMAT_28K.md | 24 | contains "表头、类型、键序"
C3742 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\trace_format.txt | 1917a9a7b1982efe4e1f410b9bd9cc54f60b80e243ef3fb28db9f92f66a5a080
C3743 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\keys_format.txt | 981c14cb85ec85ca25541a142217889f18bfcb00e1af4c6e381fb877858748b1
C9581 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\trace_format.txt | 251 | contains "Source count 14 direct ordinary PC files."
C9582 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\records\keys_format.txt | 81 | contains "No consumer schema assumed."
C9621 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 28 | contains "另需 MTR 的 CL152 版本"
C9622 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 29 | contains "两边各 actions、windows、T1_B1"
C9584 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k\HANDOFF_NM_28K.md | 44 | contains "K1–K5 通过"
C9654 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_N10_FORMAT_28K.md | 6 | contains "已完成的五项手例不重跑"
C9626 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\raw_lexical_input.txt | f7297122644cc08ed8d5d9a6214c64287b6bfd5bc38ad56f4ff5837b0096efc0
C9634 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\scan_n10q.txt | f321ecf8372ddb4c9ffecc22379b4a902eb1d4a5eb63f2d9759cbab67e48f1c9
C9625 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\raw_lexical_input.py | 63c0135ef14d5509d9efe5a2f137dceceb1a9da6f10698c1449c5057d1478a5d
C9640 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\raw_lexical_input.txt | 10 | contains "SyntaxError: Invalid or unexpected token"
C9627 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\citation_tool_reason.txt | 90d6941aae9009149d5dcd4cd09a5e6f9ff5494bcb8c05e67ef607f51a86d009
C9628 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\prepare_citation_edit.py | f478d845de62096f0e506663a26b60f622c184ddbdbdbf2c0c3077f66681d3eb
C9629 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\prepare_citation_edit.txt | 3ebeedeadf5e4793b1b922ee46529d23b6d94c0fb983a594b077dccf82ce1dd7
C9641 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\prepare_citation_edit.txt | 7 | contains "quoted expression count observed= 1 expected= 1"
C9630 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\citations_01.js | 313e7420f1df5b20dc72d9d00e385cea1b344fed172a704aaede89e7b93f36db
C9631 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\citations_02.js | a8e50f0686f1672208c5f44ff61ee8d7b8668885042ddb22559f18a65a9d8f86
C9632 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\citations.diff | f0928e33e244bcdff491fbdf5f0139b642537853319913876c9ba9d6ae0755d1
C9642 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\lex_n10q.txt | 6 | contains "own editor terminal 31521"
C9643 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\lex_n10q.txt | 12 | contains "own editor terminal 31528 C9618"
C9644 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\lex_n10q.txt | 13 | contains "own editor terminal 31528"
C9636 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\lex_n10q.txt | 744a5a8a9af22bb5a7445108002a6f79cb641f6c6f823f978d11fdb2baaec722
C9521 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q3\records\scan_5q.txt | 2d2ff1ff2d14e7f061d160129a5022804dabab109309f5392af8dbedd9550632
C9633 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\scan_n10q.py | 6038e4756a562210d15cb79be87ac7d5892c6b38d45812f04ac60165d412c494
C9635 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\lex_n10q.py | 41ef8b5b8c86987ed810ff2e9e37810d02b8400cc8f67b0cf198c368f3ee7902
C9637 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\scan_n10q.txt | 61 | contains "SUMMARY 31373 31549"
C9638 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\scan_n10q.txt | 62 | contains "FLAG lexical occurrences only"
C9639 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\records\scan_n10q.txt | 64 | contains "No server commands"
```
