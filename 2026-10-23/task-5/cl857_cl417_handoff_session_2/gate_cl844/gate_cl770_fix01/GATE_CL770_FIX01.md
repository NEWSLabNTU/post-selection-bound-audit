# CL770 修复 01 独立把关：保留 R1–R4，R5 尚缺第二对合法 F3 失败终局

Tier 1 - 错误会把可重做的本机合成实现判为完整；保留原件并在真实访问前修正即可恢复。
Action: none
写于 2026-12-01 20:48。按 research-core 当前同步版 [C01]、CL635 纪律 v4 [C02]、delivery-gate-procedure [C03]、research-gatekeeping-discipline [C04] 与提交检查 v5。输入为 REPORT_FIX01_r2、源锁、合成记录及原补充派发；写本把关与下一份本机补充；无服务器、训练、标签访问或 API 花费。[C05][C06][C07][N01]

论文用途：保证固定联合删表拟合在登记支持与精度/重复条件下，e(J)、e(H)、e(Hdel) 的数字和终局句子一致；不让一个已失败的重复被无限保留为“暂定”。S3、修订 r5、裁定 r5 及确认附记不变。[C08][C09][C23][C24][N01]

**决定：REVISE，剩余一项必要修复。** R1–R4 的本机性质接受；R5 的生产者—回执—触发—报告主链已接通，但第二对合法 F3 失败被映射成 acceptance，三个 Q 都输出 provisional。这是实现缺口，不是需要改条文或追加实验的科学分歧。[C10][C11][C12][C13][C20][C21][C22][N01]

## 逐项三列把关

以下路径中的 FIX 指 `cl770_cl417_eval_implementation/cl770_amendment01_fix_01`；AUD 指本把关目录。行号引用均以完整源相对路径对应，逐项证据绑定在末尾。[N01]

| 项目 | 来源 file:line | 结果 |
|---|---|---|
| 来件身份、原规则 | FIX/REPORT_FIX01_r2.md:1；IMPLEMENTATION_LOCK_FIX01.json；原补充与确认件。[C05][C06][C07][C08] | 来件 SHA 与用户所给一致。13 项前提绑定、17 新根模块、38 上游源摘要一致；不重开已确认科学选择。[C10][C11] |
| 新旧清单 | AUD/audit_fix01.py:39；audit.stdout.txt。[C10][C14] | 新交付 10,295 项及旧交付 3,198 项清单逐项重算，零不匹配。清单核验是字节核验，不等于逐件语义阅读。[C10] |
| 预先计划与实际执行 | FIX/run_acceptance.py:51；ACCEPTANCE_FIXES.md；三轮 pre_run、RESULTS 与操作投影。[C10][C15][C16] | 计划/32 源文件快照在五个子进程前写入；前两轮各有最后一个进程失败，第三轮五个进程为 0。每轮输出摘要、归档源码及最终当前源码一致；未发现改期望直到通过。[C10] |
| 原始检查数量与含义 | FIX/tests/test_fix_workflow.py:26；test_fix_evidence.py；test_fix_reporting.py；最终四份 stdout。[C10][C16] | 142 统计/终局、28 证据、452 报告、393 入口断言逐条解析 observed/expected，零差异。它们是检查条数，不是 393 次相互独立完整运行，不能证明漏测分支。[C10][N01] |
| R1 混合状态完整性优先 | FIX/amendment01/evidence.py:196、265、267；tests/test_fix_evidence.py。[C17][C18][C19] | 先查两臂所有当前给出的证据，再聚合完整性/缺件；两种缺臂方向、合法 F3 fail 与损坏混合、跨缺件时序均有负例。接受本机修复。[C10][N01] |
| R1 合法门失败及旧反例纠正 | FIX/amendment01/evidence.py:121；tests/test_fix_evidence.py 的 set_f3_failed / trim；原把关反例。[C10][C20][C07] | 接受执行方的反驳：我上轮“合法 F3 fail”夹具仍保留下游通过产物，不能把它的 integrity_stop 直接判错；撤回该特定反例作为缺陷证据。当前新夹具区分完整一致、无后续执行的合法失败与越序/矛盾，前者 pending、后者完整性停步。首对 pending 不作追加决定的规则不变。[C10][C20][N01] |
| R2 身份、用途、次序 | FIX/amendment01/coordinator.py:31、139；evidence.py:155；workflow.py:128。[C17][C25][C26][C27] | F3 之前重开身份原件并核用途，评分之前重核同臂 F3 与 registry；实际阶段起点晚于前提回执，首对 seed07/第二对 seed08 角色明确。原负例已在当前代码拒绝，接受本机性质。[C10][C16][N01] |
| R2 原生输出和异常 | FIX/amendment01/private_io.py；synthetic/provider_streams.py、provider_exception.py；正常入口测试末段。[C16][C28] | Python、文件描述符、继承子进程及异常流实际注入到私有流，公开 CLI 没有注入数值。只接受本机隔离证据；现场权限/运行包仍须真实走查。[C10][C16][N01] |
| R3 同一首对、预定第二对 | FIX/amendment01/second_pair.py:98、118；workflow.py:257、289。[C29][C30][C31] | 触发回查实际首对索引、候选、门链和区间；计划摘要/事前承诺与首对身份原件相连。借删表、借首对运行、事后改计划/承诺及 epoch99 负例拒绝。未来 checkpoint 允许 null，实际末轮件后绑；无须增加训练前预知 SHA 的无效要求。[C10][C16][N01] |
| R4 差值与覆盖 | FIX/amendment01/reporting.py:70；reporting_helpers.py:154；AUD/close_evidence_v2.py。[C11][C32][C33][C34] | 从多窗/多录制/多日合成输入独立重算，共同支持差值 J=-8.5、H=-16、Hdel=-2 mm 一致；90 个覆盖行独立集合计数一致。原值递归保持与缺点/无带原因在 452 断言中核对。接受，描述行不新增方向资格。[C10][C11][N01] |
| R5 已接通的主链 | FIX/amendment01/workflow.py:73、192、322；tests/fixture_workflow.py；最终五类正常场景。[C16][C21][C35][C36] | 实际合成生产者产物进入门链、首对触发和报告；不是旧版两套脱节夹具。72 个阶段进程原件的来源摘要与本轮重新执行所得对应操作字节码见证一致；保留合法不追加、重复可用、等待、训练中断不可用的证据。[C10][C11][N01] |
| R5 唯一未闭合项 | FIX/amendment01/workflow.py:158–159、314；terminal.py:53；修订 r5:60–65。[C21][C22][C23][C24][C37] | 独立单前提实验：首对不变，第二对 M_X 的合成目标 x 改为 0.1 后再绑定，原生 F3 得出 fail、M_Y 为 pass，两臂未评分；正常消费者却将第二对归 acceptance，三个 Q 为 provisional。登记要求已确定不能完成的重复转不可用；本项必须修复。[C12][C13][N01] |
| B4 消费与离线恢复 | FIX/tests/test_fix_workflow.py:231 起；same_arm 为继承模块。[C16][C10] | 转换故障发生在 score/store 持久化后，触发被阻止；同 registry 拒绝再领评分，离线转换使用原 score/store 且摘要不变。当前同臂验收与旧同摘要重算结论保留，不冒称真实加载器通过。[C10][C16][N01] |
| 首次失败和文档拒绝 | FIX/REPAIR_LOG.md、REPAIR_LOG_r2.md；两轮私有 stderr；精确源归档；首版 CLAIMS。[C10][C38] | 先缺 check_time 导入，后 known-city list 与 set 接口不合；归档到最终的实际差异恰为导入与同元素 set 转换，测试/期望未改。文档改为补引用标签，四份最终回执对应确切当前字节 PASS；旧拒绝保留。[C10][N01] |
| 操作范围与子任务 | FIX/records/SCOPE_AUDIT.json；四份投影；AUD/commands_to_read.json。[C10][C39] | 69 条命令逐条读完；46 项显式变更均在修复根，未见远端/删除命令。间接写入由已读生成器及参数限定；快照后本机收尾、整台主机行为不由此证明。原子任务结论经父验收及本轮独立重算后取其覆盖范围。[C10][C11][N01] |
| 真实场景与正式包 | FIX/REPORT_FIX01_r2.md 末节；synthetic/provider.py；WALK 差异草稿。[C05][C40] | synthetic 模式是当前明确范围，真实 scene/cache/CL100/F3 provider 与现场授权没有演练，留到后续实际包走查；不将此已披露边界另算本轮缺陷。原正式 DESIGN/WALK/EVIDENCE 身份漏绑仍由协调方负责，不能把责任转给执行方。[C05][C07][N01] |

## 独立实验的解释与决定

实验运行前保存了 audit_fix01.py 的摘要和实验计划；在我自己的新根内，复用已读的纯合成构造器，调用未经改动的 workflow.execute。正例第二对可用，J 走 direction_qualified；H/Hdel 各按自己的无带原因进入 precision_not_met，不能把正例简称“所有 Q 获方向”。负例只在预绑定前改变第二对 M_X 的目标，原生门真实计算失败，不注入假回执、不改生产代码或期望。两例实际原件留存。[C12][C13][C14][N01]

这是正常消费者的集成反例，未重测 CLI 的“输出根必须在交付目录”限制；执行方原 CLI 验收仍按其来源保留。该目录限制与错误的状态映射无关，拒绝用“审查目录在交付根之外”解释掉上述结果。[C12][C14][C16][C21][N01]

具体方法：依据实际第二对验收证据区分尚待完成与已经合法失败；完整性事故优先。固定候选合法 F3 不过后没有再选候选、重读或重训的权限，因此应落到重复不可用并给原因。验收须沿同一正常入口，覆盖任一臂失败、合法不可算比较，以及失败同时有损坏时仍完整性停步；确实等待的案例继续暂定。实现结构由执行方定。[C08][C23][C24][C37][N01]

理由：暂定与终局不可用影响是否完整报告不成功的重复，也影响选择偏差披露。主要风险是把所有 pending 粗暴改为不可用，误终结真实等待；改变本次 REVISE 的证据是按原事前规则区分这些来源并在完整合成路径上通过。备选是由协调方事后手改最终报告；不采用，因为会让已核终局入口仍不遵守登记并留下遗漏失败重复的自由。[C08][C23][C24][N01]

不新增阈值、条件、训练或第三对，不重开 S3 和两个 r5。当前不要求负责人再次签科学选择；转交下一份针对该项的本机补充即可。修好后再独立把关，随后完成真实包绑定和既有跨家族终审；本件不是运行许可。[C07][C08][N01]

## 阅读角色、边界和自身修正

全文关闭的 31 个新前提/关键工具文件见 READING_ROLES；八个改变模块、正常入口、三个新测试、三个 provider、构造器、计划、四说明及修复记录均已读。九个未改模块、旧测试和其余上游源码按已核同摘要继承前轮；CL149 与 CL131 invariants 本轮全文复核。原始断言全部解析、关键实际原件与运行前绑定已核；清单中的合成数组不逐件冒称阅读。报告、工具脚本与作用域清单按角色关闭，无关键理由依赖未读本机文件。[C10][C11][C41]

背景抽查总体为前版报告与旧反例输出，最低 SHA 是前版 REPORT_IMPLEMENTATION_r2，正文重读、其余按同摘要继承；自己的偶然闭合抽查总体为四个归档/生成工具，最低 SHA 是 reproduce_baseline.py，全文核实只将旧反例写入新根。未读真实标签、候选、受保护数值根及服务器；这些是权限边界，不是已验证现场事实。[C11][C41][N01]

自身错误：除上述旧 F3 fail 反例不干净外，首个 skill 路径按目录猜错，已按 rg 定位实际 md；一次合并输出截断已分段补读。审查脚本以 -I 忽略编码环境变量，中文控制台为 GBK，原字节保留后另存 UTF-8 投影。首版 closure 把静态代码对象的 marshal 枚举当作运行时摘要可比，断言失败；新版改以本轮实际执行同一阶段所得操作见证对照 72 份旧原件，不从这种摘要声称连续主机不变。旧脚本/失败输出保留，数字与终局判据未改。[C10][C11][C14][C34][C42][N01]

发现规则的补正：对每个“仍等待”的适配分支，不只给等待与训练中断样本，还让实际验收生产者给出合法失败，然后跟到终局消费者。这是既有“真则过、假则失败”的执行补齐，不新添科学门。[C04][C21][N01]

```claims
C01 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | cl634_replay_case_e2/SKILLS/delivery-gate-procedure.md | 49ce8a793ab838ddcb0c7fe76cb69428753aab75f1d8e47a645618b2c681a054
C04 | sha | cl634_replay_case_e2/SKILLS/research-gatekeeping-discipline.md | 44eb3fbeb75a63d5cdde0517bf59ae31dcee90016dc544b2fd641e57971fbb99
C05 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/REPORT_FIX01_r2.md | da8948088b7cc575022d426e839fdabe7c248639879f6d3cac666601083f3071
C06 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/IMPLEMENTATION_LOCK_FIX01.json | bc2c534a26c2e7d83aad434ab0f79a85cfb9733e93162b3195b747f2d13c11c6
C07 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_impl/SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_01.md | b2ad6b8f300cca7d356558cc224b1e292878584388fb8a7a6dd1ffaedce2e55f
C08 | sha | cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C09 | sha | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C10 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/audit.stdout.txt | 42407aaf5f8aba141513d7b2c2218ef66ff64038ad1b9aefeb2c178909610c84
C11 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/closure_v2.stdout.txt | c961e48e77480e4fe97f36f3c6de2fe68cdb9e2158c07f11796ff98a6d2c651d
C12 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/AUDIT_RESULT_UTF8_v2.json | da290d157d87d05d004fcf0b0f5ba6183bc282c5277ccc875b86dc9c8e7c0b43
C13 | output | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/AUDIT_RESULT_UTF8_v2.json | regex "branch": "provisional" | exactly 3
C14 | exec | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/audit_fix01.py | e5e41477a3a1204e4e605dbcd3c5dc091d499204df1e36a7441f7e9736a53c6d
C15 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/run_acceptance.py | 51 | contains "pre_run.json"
C16 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/tests/test_fix_workflow.py | 4c631e890875caef46a4dfa5419ce95b2a8808752042a8485e037963b0fefe65
C17 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/evidence.py | 196 | contains "expected_seed=20261007"
C18 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/evidence.py | 265 | contains "if damaged:"
C19 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/evidence.py | 267 | contains "if pending"
C20 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/evidence.py | 121 | contains "return receipt["status"]"
C21 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/workflow.py | 314 | contains "else "acceptance""
C22 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/workflow.py | 159 | contains "return producer.pins"
C23 | line | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 61 | contains "已触发，重复不可用，方向未定"
C24 | line | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 65 | contains "不能继续暂定"
C25 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/coordinator.py | 31 | contains "def approve_identity"
C26 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/coordinator.py | 139 | contains "claim = registry.claim"
C27 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/evidence.py | 155 | contains "def verify_process_order"
C28 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/private_io.py | 141c9967c4d7875d8b2bfab916d81a313ab096dfb0f65d49f75a422b224ae6b8
C29 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/second_pair.py | 98 | contains "def verify_activation"
C30 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/second_pair.py | 118 | contains "actual_binding = object_digest"
C31 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/workflow.py | 257 | contains "verify_preaccess"
C32 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/reporting.py | 70 | contains "difference_point"
C33 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/reporting_helpers.py | 154 | contains "def common_pair_difference"
C34 | exec | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/close_evidence_v2.py | f5661d4a13321cd8336654e9933b2f627d9d459bd800a63b4edf581aca95ae8a
C35 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/workflow.py | 73 | contains "def stage"
C36 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/workflow.py | 322 | contains "result = reporting.report"
C37 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/terminal.py | 53 | contains "if second_state in WAITING:"
C38 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/records/DELIVERY_EVIDENCE.json | c3b249d5a8fdd7b6822df189ad04c16c27d9984ddc455ff05e5d8fd4e49c7a7d
C39 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/records/SCOPE_AUDIT.json | 3268e2f688a5adf78b591475dc583dc4e7ba2daf5c25e351efcb060a3bfb2cc7
C40 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/synthetic/provider.py | 0026911d57d23f8c78ac1ff0bf89df6822ce3551e4d9a6e04db8c78078691a27
C41 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/READING_ROLES.json | afeb00232665d237f58beb9907d327219b38b6b2a06b682106d57793d6c2eb81
C42 | exec | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/close_evidence.py | 9e9ba82f0b5f06d957e83fd23a5ce4b5bbee0baaea3dfaea1d7506e0e7e3dda8
N01 | nocode | Review decisions, scientific requirements, scope limitations and proposals; no additional assertion of deployed behavior.
```

