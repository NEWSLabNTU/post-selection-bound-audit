# CL770 生产准备补充：修复恢复入口并完善目标验收
Tier 1 - 代码和计划可在真实访问前修正；不消耗正式用途。
Action: none
写于 2026-12-02 01:41。收件为交付 C01 的原执行会话。负责人转交后，在原准备范围内修正；本件不批准现场操作。研究目的为保证两臂评分后故障不导致重复消费或丢失已存科学证据。[C01][C02][N01]

第 0 步核本件旁置 PASS、确切摘要及下列依据；列出能反驳 R1 的原代码或保存输出。主审已从原函数复现，范围和替代守卫见审查输出。工程实现由执行方决定。[C02][C03]

R1：生产入口在离线分支之前收集阶段回执；转换失败留下无成功回执的目录，收集阶段因而拒绝。此项需改实现。当前 WALK 规定离线结果交复审，未要求自动接入正式终局，故不把未自动接入另算缺陷。[C04][C05][C06][C07]

| 验收性质 | 保护的科学约束 | 必须拒绝的情形 |
|---|---|---|
| 已保存评分及 store、转换失败后，受审独立恢复能到达转换核对；失败目录和过程证据保留 | 一次用途已花不退回，恢复不重新读取标签 | 用新登记根、重领用途、重新评分或删除失败证据冒充恢复 |
| 恢复输入的臂、种子、运行、原评分/store 摘要、消费及持久化证明相符 | 恢复结果仍是同一次同臂观测 | 单改任一身份或持久化证据后仍接受；证据损坏被当作合法恢复 |
| 分开呈报恢复产物可审、正式链可消费、最终可发布三种状态；交代复审后的消费者 | 不把一个离线 PASS 代替触发/封存前提 | 所需回执不齐仍产生正式追加位或最终放行 |
| 事前验收计划覆盖正常链和失败后重入，沿最终生产入口的共同前置路径 | 避免只检查文本或直接调用叶函数而漏掉实际阻断 | 验收绕过入口中本次失败的公共路径却声称已覆盖 |

上表是性质要求，不规定模块布局、目录恢复算法或新增科学阈值。[N01]

现在交付：新修订源码与差异、源锁、更新的完整 WALK/EVIDENCE/计划及需要同步的 DESIGN/报告，原失败和门检回执保留。验收计划由你写，逐行给脚本及摘要、期望及来源、正例与单字段反例；目标运行前记录计划摘要。说明恢复之后的复审与消费者，避免在获准真实读取后才发现仍无可用交接路径。[N01]

本轮可做原范围的本机代码和静态准备。独立主审的本机反例只诊断确定性控制流，不是服务器验收。目标相关的正式验收仍在 241，按原阶段计划准备确切代码、生成输入和读写范围后报审；不重复原 CPU 矩阵来代替新增生产入口覆盖。真实权重/GPU、历史投影、联合 A1/A2、独立评分分别签认，当前不得执行。[C02][C08][N01]

访问范围：读取原交付点名源码、说明与本次审查记录；新写限下述修复目录的代码、草稿及核对记录。排除随目录存在的真实权重、场景、标签、真实访问日志、密钥和封存数值。不连接服务器、不改正式登记、不修改旧交付字节。工程问题自行处理；触及科学规则或一次性访问则停。允许子代理和工作流，同受范围约束，实际采用结论由保存脚本及原始记录核实。交付即停。[N01]

```access
READ | pc | T5\cl770_cl417_eval_implementation\cl770_production_binding_prep_01
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_production_prep01
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_real_entry01
READ | pc | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md
READ | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ | pc | T5\cl634_replay_case_e2\SKILLS
WRITE | pc | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01
FORBID | 118 | /
FORBID | 142 | /
FORBID | 241 | /
FORBID | 243 | /
```

采用当前 research-core、派发规则及纪律 v4，纪律全文由 C10 纳入。本件不更改已签科学条文。[C09][C10][C11]

```claims
C01 | sha | cl770_cl417_eval_implementation/cl770_production_binding_prep_01/REPORT_CL770_PRODUCTION_BINDING_PREP_01.md | 48b5594c063e1b15370a8bf0f3d06c289bc7bb80199cffe6070f15f9e53c8aab
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/GATE_CL770_PRODUCTION_PREP_01.md | 4e34fc592eae4a09743bb80956fac3c6c73a22e4c975a5ab8de86ec894005c23
C03 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/AUDIT_PREPARATION.json | a48f6a3acf91b27c6a3ae2d602749a66a76f7a5ff4ccaf86c302e602e923e21d
C04 | line | cl770_cl417_eval_implementation/cl770_production_binding_prep_01/formal_phases.py | 236 | contains "producer_pins"
C05 | line | cl770_cl417_eval_implementation/cl770_production_binding_prep_01/formal_phases.py | 171 | contains "receipt.json"
C06 | line | cl770_cl417_eval_implementation/cl770_production_binding_prep_01/amendment01/workflow.py | 78 | contains "raise ValueError"
C07 | line | cl770_cl417_eval_implementation/cl770_production_binding_prep_01/WALK_CL417_PRODUCTION_BINDING_DRAFT.md | 60 | contains "结果交复审"
C08 | sha | cl770_cl417_eval_implementation/cl770_production_binding_prep_01/ACCEPTANCE_PLAN_241_DRAFT.md | bfe0f83ae24d653c1338af6509d32d288dfa49e9c0def8ece91f2d107ac08186
C09 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C10 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | cl634_replay_case_e2/SKILLS/executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
N01 | nocode | 修复性质、未来验收要求和当前权限边界，不断言未来代码行为。
```
