# Wayformer nuPlan 142 联合分析的本机父端接入 [C101][C105]

Tier 1 - 主件回读和分支写回只在独立的本机内存样本中验证，现场保管服务未锁定 [C101][C123][C125][C126]。
Action: none
台北 2026-12-28 00:59。**补充分析，非登记终点。** 两项验收首跑退出 0。主件确认后才进入依赖分析，单支算术失败保留其他返回，错批、换件、失权或撤回按预期停下。下一步先由原保管端指认真实父进程及一次写入和独立核回的服务来源。本报告不给任何现场权限 [C101][C105][C106][C122][C123][C125][C126][N01]。

## 0　第 0 步和先定验收 [C101][C102][C119][C122]

核对新派发与旁证的独立摘要、填时后正文摘要和末行 PASS。逐条核原单 22 件，另核清单 29 项，含重合项。并行规则、专项核收、专项派发、专项交付四对正文和回执均相合。原单第 7–9 行要求的修订组与原核收吻合，早先的校准专项只取已有证据。原接口把身份认证、缓冲寿命及私存交给外部，没发现与派发理由相反的本机原据。见 records/sources.txt 第 1–71 行 [C101][C102][C105][C106][C107][C109][C110][C111][C112][C120][C121][C132][C133][C134][C137]。

先列 PROPERTIES.md 两项，再按 ACCEPTANCE.md 固定正反例、来源及程序摘要。同目录依次以 python -IB -X utf8 调用 sources.py、exercise.py 和 audit.py，各一次，输出分别为 records/sources.txt、records/exercise.txt 和 records/scan.txt。计划及程序运行前给出摘要，运行后复核。合成只在内存，旧验收、原开发盘点及 241 接收均未重办 [C119][C120][C121][C122][C123][C124][C125][C126][C128][C129]。

## 1　最小接点和服务交接清单 [C101][C109][C111][C123]

本机调用为 parent.run(lib, host, capture, scope, day_bytes, services)。调用处在 parent.py 第 50–190 行，实际进入修订 Batch.run 的位置为第 172 行。实际来源为原清单中 19 件和修订 three_join.py、join_pc.py、final_join.py 三件。旧三件不进入执行。先对所用三件整组核字节，再装载。样本和测试与候选分开，仅新增的父端、样本、测试见 parent.diff，不改旧源和判据 [C109][C110][C111][C112][C123][C124][C125][C126][C127]。

1. **入口与同一批。** 原 post.Capture.P7 与 push 在原主机流程内接收指标、输入和掩码，必须在首行前接好。父端接已有批和同一份日表缓冲，按独立的 Scope 核批号、世代、包、行序、日表和实体动作清单。三颗元数据与窗口、采集行键、指标顺序、缓冲对象和只读标志分别检查。由外部 acquire 独占本批，live 在服务边界核有效期与撤回。原列表清空后保留同批对象引用供最终归约，退出调用 release。真实排他、认证、不可变性和释放保证由原保管进程提供 [C111][C113][C114][C123][C124][C125]。
2. **主件与独立回读。** 原 after_host22.complete 调 host.finish，提交时 encode 仅在授权域内产生原字节，writer.put_once 按用途排他写。reader.read 只接批次约束和用途，不接提交返回值。父端校对独立观察到的批号、世代、包与键摘要、用途、引用、正文摘要和原字节。核符后 Batch 再核出自同一主件的行序、共同掩码和资格，才交预测检查、选择及后续分析。主件摘要解析只认同一已确认引用 [C111][C113][C114][C115][C116][C117][C123][C125]。
3. **旧接口与独立输出。** 原 predictions.check、ret.save、means.save、开口句柄、scale 和 check_saved 均为外接。原保存服务须自行在域内认证回执。原可选捕获器会接住异常，父端记录外部失败，在原可选处理区外再抛，后续不得接着写。原返回原样保留，另将去除主件引用的原返回、强制项 forced、双向拆分 bilateral 分成三项分别提交和核回。只传原标签字段及相应分支，回执和对象限原域。未获确认的写入不补送，不用后项替前项确认 [C111][C112][C113][C114][C115][C116][C123][C125][C126]。
4. **首个实际缺口。** 点名源码能定位原 Capture.push、after_host22.complete 和 Batch.run，无法据此锁定持有同一批主机、授权和缓冲的原受托进程入口。须先由原保管端给出该入口和首行前的安装位置，再逐项指认独立批准、真实编码与持久化接口、独立读取者、原保留服务及未确认写入的对账办法。样本以两个接口共享内存字典，回读另取字节副本。旧保存回执仅作替身接口观察。未证明真实权限隔离、介质持久性、跨进程认证、断电恢复或现场接通。无真实存储与执行令 [C101][C105][C109][C111][C113][C116][C123][C124][C125][N01]。

## 2　两项验收原证 [C119][C122][C126]

**P1。** records/exercise.txt 第 1–101 行。新造十窗，每窗三颗，原 Capture.push 及 P7 在替身主机上取得三十行指标。正常例先完成主件的提交和独立核回，再进预测及后续操作。原列表清空后仍可用同批缓冲，最后释放一次。只改单行键时在主件前拒绝。分别只换回读批号、正文、世代或同值目标数组时止于主件的一写一读，未做依赖分析与后续写入 [C111][C113][C119][C122][C123][C124][C125][C126]。

**P2。** 共用第 27–45 行正常例及第 102–170 行。仅在最终强制项归约注入一次 ArithmeticError，保留原 unavailable 状态并独立写回。第 122–124 行按值及结构核主件、原返回和双向分支与正常例相同，另核本批主件原字节。分别仅变预测或旧保留接口的权限，原 PermissionError 均外抛。单换强制项回执用途或在双向提交前单独撤回，均未写最后一项，未重送。合计一个正常例、一个算术隔离例及九个预定停止例。未向旧校准注错，未枚举一切撤回时点或内部异常 [C110][C111][C112][C122][C123][C125][C126]。

## 3　规模与独立的开发 B4 查源 [C103][C104][C108][C121]

以已交公开报告第 10 行每颗的窗数 W 和动作数 A 估算。三颗完整有效、轨迹和概率为 float32、原首选为 int16、指标与目标为 float64、掩码为 bool 时，三颗轨迹、概率、原首选、指标与一份共享目标和掩码合计 3 A × (6 × 30 × 2 × 4 + 6 × 4 + 2 + 3 × 8) + W × (30 × 2 × 8 + 30) 字节，即 22,242,874,620 字节。汇集单换首选数组按全部动作计的上界另为 3,582,349,200 字节。已有缓冲共享时不重复扣。每个独立日签名另按 10,000 × 日数 × 4 字节计索引。主机原有对象、临时变换、服务编码及回读副本、并发占用、峰值和耗时未实测。上述估算不能直接当作实际新增驻留或显存门槛 [C108][C110][C113][C118][C120][C121][C123]。

开发 B4 另据 FOUR_ROLES 第 24 行和原计划第 55 行。原定义有同模态上界，点名汇总未确认该列。本岗本轮前 106 条已记录最终答复中，按扫描列词也未定位可复用的获准列及交付回执。原赢家不切换的贡献不能代替限制首选后重新择优的上界。还缺原许可内明确含该列及其口径的既有交付证明。不能据此断言实表无列。本次不查实表，不重算。若确需私表或另行归约，须另定权限 [C103][C104][C120][C121][C128][C129][N01]。

## 4　前提文件和命令扫描 [C120][C121][C128][C129]

随件原样附 records/scan.txt 和 records/sources.txt。前者逐行标注前提所支撑的节次、背景及工具，后者逐件核观察值和预期值。原清单未装载的十件以摘要列作背景，未当执行件。旧 synthetic_join.py 另作手例字段的只读背景，未执行。两项规范依发布表，审查脚本使用 v6，工具底单另含 superseded_check.py [C130][C131][C140][C141]。除第 1 节列出的真实外接来源外，本次本机验收没有应交而缺的件。没有服务器命令、SSH 记录或现场读数 [C101][C109][C120][C121][C125][C128][C129][C130][C131][C135][C136][C137][C138][C139]。

本岗 Codex 会话第 18268–18615 行共 47 次工具调用。所列风险命令头及五份新增程序的所列破坏性或远程调用均无命中。第 18280 行是本目录草稿写入助手定义，第 18385 行读取助手定义，其余未取到命令头的调用为本机读会话尾段的等待。exercise.py 动态编译仅限已核的本机源码，audit.py 的 compile 为正则表达式。扫描不覆盖解释器和依赖内部。截点后只续取上述本机输出、读点名资料、组稿和运行原有文档核验工具，按其原设计查同源与绑定，回本会话 [C125][C128][C129][C131][C135][C136][N01]。

SUPERSEDED-OK after_host22.py 原清单指定的主件结束与提交边界，仅核原用版本 [C109][C116]。
SUPERSEDED-OK post.py 本次沿用原清单绑定的 Capture 接口 [C109][C113]。
SUPERSEDED-OK link.py 本次沿用原清单绑定的保存和操作队列 [C109][C115]。
SUPERSEDED-OK day_bands.py 本次沿用原清单绑定的日索引实现 [C109][C118]。
SUPERSEDED-OK choice_r2.py 本次沿用原清单绑定的选择回调 [C109][C117]。

```claims
C101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WF142_PARENT_JOIN_PC_20261228.md | 19676a421e7bc3483a40d5be5501b23331bc669e9bdc7ddcc52beeee790b44f6
C102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_WF142_PARENT_JOIN_PC_20261228.txt | f326f2c03ae306ec6166176e4712b728f5eeaf961d7b3b4e1efb8c87bfa6d021
C103 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_ROLES_20261226_2030.md | 5b9ba0f91ea9ee891d52cb8e6b730a9d8fbcf0e9332acff142e4dc23bd15ce4b
C104 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WF_FAULT_AND_WATCH_20261226.md | 0f5f9e0c357544576402070c158f3cbc864eb4bcc33efe781a1423cb3be8fe2a
C106 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\REPORT_WF_JOIN_FAULT_PC_20261226.md | 73511e8b9419e4df0768e19c16d3719cc3914e27c9cf7c2975299d928bd4316c
C107 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\CLAIMS_REPORT_WF_JOIN_FAULT_PC_20261226.txt | 0d6db755a942daf58aa860788879fd3dcb9539616728f71b636f6e07cc76198e
C108 | sha | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_20261225.md | 39c07f8c25881fa5c70d2f232b4733930af3eacb32e8ff38b1db67c7860aa012
C109 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
C110 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\three_join.py | 089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea
C111 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\join_pc.py | 3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38
C112 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\final_join.py | f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e
C113 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\post.py | be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7
C114 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C115 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\link.py | 57ee345ea77774f83d2147d520272a532c47290f3e73fbe795e8b12e3cc167e5
C116 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C117 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\choice22\choice_r2.py | 598be300f1aff40f0e2bf39b0751cc331160c5996860f346cd9c9dd67b119624
C118 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C119 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\PROPERTIES.md | 5f16f8ad7a192638ca57c0ae2185341c6c99239501fb45277ba25ee1544de12f
C120 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\sources.py | 470fef931dbf8f3377d42c01e29b0530f83e44f866d27c04a291690b787eebca
C121 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\records\sources.txt | 6d2ead9256f781c808793f3e2d78c3f378254493a764492acf26c20189e3c9ce
C122 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\ACCEPTANCE.md | 15f5ca641826018967473bff6f44d3f9ae4fe51d826a0e0069e728ae3d164425
C123 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C124 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\sample.py | 988e1e4f21558b590ca29d49a65b7328121e42dc5a90a26d899e317cfcb01a41
C125 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\exercise.py | 134fbd73f629dfa1be83f1783d3cbf2b08715fe3d53aceb64736abd60cfb2c53
C126 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\records\exercise.txt | 89c07c462a68aa2c29971799d0efac95c84b578c4aad979edb1964211deca27c
C127 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.diff | cd9bfe091d5047819c9c1b9eaad4bd54f6ce5e4658138798ab8ec8b17c634cbe
C128 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\audit.py | 1b4c46fd748ef433dc263be3d76230b87a0db239884910a16aa04987e5a499b4
C129 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\records\scan.txt | 1c1e28e65ae0f89354308a56f6f1c82f6f3800f1926932add9cc6a926fb72370
C130 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C131 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C132 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C133 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C134 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WF_FAULT_AND_WATCH_20261226.txt | 0ff5a30d6967156141db54755b262cb68d496868c7311285a079ecb139ad8a0e
C135 | sha | T5\cl958_reviewer_tools_v6\r3\README_v6.md | 71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9
C136 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C137 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C138 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C139 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
C140 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\synthetic_join.py | 64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21
C141 | sha | T5\cl836_reviewer_superseded_check\superseded_check.py | b107e9352078368b14716c85c9c39c29202017454b4c89c6394abda1032690ec
N01 | nocode | 限本机工程及证据范围，现场服务和独立读取权限另须核定，不为其他岗位签收。
```
