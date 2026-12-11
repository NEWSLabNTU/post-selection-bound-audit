# CL770 实现补充 02：第二对合法 F3 失败进入不可用终局

Tier 1 - 本机修复可在真实访问前重做；错误会遗漏一个登记终局，保留合成原件后修复可恢复。
Action: none
写于 2026-12-01 20:50。采用 research-core [C01]、CL635 纪律 v4 [C02]、提交检查 v5。收件为交付 REPORT_FIX01_r2.md 的原 CL770 执行会话 [C03]。依据本轮三列把关 [C04]，接续补充 01 [C05]；输入为点名源码、合成原件及已确认规则，交回一项局部修复和完整路径证据。本机工作，无服务器、GPU 或 API 花费。[N01]

## 本轮决定

R1–R4 的本机修复接受，R5 主链已接通，但第二对合法 F3 不通过仍被映射为验收中，三个 Q 保持暂定。独立实验只在事前绑定前改变第二对 M_X 的合成目标；实际 F3 返回 fail，后续评分未发生，正常终局仍为 provisional。源码与输出依据见 C04、C06–C09。这一缺口按已确认 r5 修实现，不改 S3、两个 r5、候选、阈值、支持或访问额度。[C03][C04][C06][C07][C08][C09][C10][C11][N01]

接受执行方对我上轮反例的纠正：旧“合法 F3 fail”夹具仍保留下游通过产物，将它直接判为应等待不成立；该反例作为缺陷证据撤回。新实现区分一致合法失败与越序/矛盾的做法保留。本件不是要求把首对合法未过门或所有缺件都改成不可用。[C03][C04][C05][N01]

## 要交回的科学性质

1. 首对已经有效触发后，若固定第二对任一臂取得一致、合法且不通过的 F3 结果，在既定候选与访问规则下已经不能完成该重复，应生成“已触发，重复不可用，方向未定”，逐 Q 列出原因。合法比较不可算导致 F3 不通过也按其实际不可用依据处理；不得靠再读、重训、换候选或第三对补救。[C10][C11][C12][N01]
2. 真正尚待启动、训练或验收完成且未确定不可用的情况继续暂定；缺件本身不证明不可用。混有身份、封存或证据矛盾时完整性优先，保全停报，不用常规不可用句掩盖事故。首对未到触发的语义不变。[C05][C10][C11][C12][N01]
3. 判读来自本次正常生产者及其验收证据，不能增加由调用者自由指定终局的捷径。原触发位保持原首对来源，失败的第二对不得反过来改变是否追加；失败臂不继续评分，已花访问不退回。工程组织、状态字段及接口方案由执行方决定。[C04][C05][C10][N01]

验收性质与计划由执行方落实：同一正常合成入口分别覆盖第二对任一臂合法失败、合法不可算比较、真正等待、合法通过，以及失败混有损坏。正例和单字段/单前提负例须证明上述区分，不能只给终局纯函数手填状态。旧有效检查按同摘要和实际影响继承，不要求重做无关模块或另加科学门。[C04][C05][N01]

## 范围、交付与停止点

第 0 步核本件和绑定输入的摘要及最终 PASS 回执；如有具体源码/原始记录反驳理由，指出受影响项，其余独立工作继续。修复保存到新根 `T5\cl770_cl417_eval_implementation\cl770_amendment01_fix_02`；前两份交付、审查反例和失败记录只读保留。工程问题自行处理，不因工程选择再次请示。[C04][C05][N01]

首次运行前保存验收计划、脚本摘要、预期与条文来源；交回源码差异、运行前绑定、首轮及最终原始证据、源码/依赖锁、逐项来源表和修复报告。报告与 DESIGN/WALK/EVIDENCE 差异附件应收窄/更新“全部终局已覆盖”的表述，并注明本件关闭的分支；原有有效数值证据保留其覆盖。[C03][C04][C05][N01]

本轮合成目标是环境替身，不验证真实 CL100 比较分布。真实场景读取/校验、provider、现场身份、固定 registry 及正式放行包原件的绑定仍待后续；正式包身份的协调遗漏由协调方补齐。修复交付后停，由独立把关再进入真实包整合与既有跨家族终审。当前无真实运行、训练、部署或任何一次性访问授权。[C03][C04][C05][N01]

可以沿用原派发允许的子任务/工作流；进入交付前须以保存脚本核其结论，并交回完整本轮作用域投影。不得把代码/历史报告中出现的真实路径当作访问许可。纪律完整附文为 C02 绑定的现行文件。[C01][C02][C05][N01]

```access
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_fix01
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_impl
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md
READ | pc | T5\cl770_cl417_eval_implementation\cl770_amendment01_fix_01
READ | pc | T5\cl770_cl417_eval_implementation\cl770_amendment01_impl
READ | pc | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval
READ | pc | T5\cl169_seed3_posthoc_replication\cl169_store.py
READ | pc | T5\cl173_label_converter\code\cl173
READ | pc | T5\cl131_post_seed2_tools\tools\cl131
READ | pc | T5\cl149_seed2_usability_gate\cl149_gate.py
READ | pc | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md
READ | pc | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md
READ | pc | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md
READ | pc | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md
READ | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
WRITE | pc | T5\cl770_cl417_eval_implementation\cl770_amendment01_fix_02
CHECK | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_fix01\SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_02.md
FORBID | 118 | /
FORBID | 142 | /
FORBID | 241 | /
FORBID | 243 | /
```

b_eval 限顶层源码及四说明；CL131/CL173 限源码，不递归运行根。已有交付/把关根只读源码、说明和本机合成记录；真实标签、真实候选、受保护封存数值根不得打开、列举或改写。不重跑协调方脚本去覆盖其原件；验收在新根保存、预绑后运行。没有任何服务器连接许可。[C05][N01]

```claims
C01 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/REPORT_FIX01_r2.md | da8948088b7cc575022d426e839fdabe7c248639879f6d3cac666601083f3071
C04 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/GATE_CL770_FIX01.md | 34af219cd77a2bb4c378011662bde6389f453f337df6969e6fbb3e002965d978
C05 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_impl/SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_01.md | b2ad6b8f300cca7d356558cc224b1e292878584388fb8a7a6dd1ffaedce2e55f
C06 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/IMPLEMENTATION_LOCK_FIX01.json | bc2c534a26c2e7d83aad434ab0f79a85cfb9733e93162b3195b747f2d13c11c6
C07 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/AUDIT_RESULT_UTF8_v2.json | da290d157d87d05d004fcf0b0f5ba6183bc282c5277ccc875b86dc9c8e7c0b43
C08 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/workflow.py | 314 | contains "else "acceptance""
C09 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/amendment01/terminal.py | 53 | contains "if second_state in WAITING:"
C10 | sha | cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C11 | sha | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C12 | line | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 65 | contains "不能继续暂定"
N01 | nocode | Scientific acceptance properties, scope and future procedures; not new claims about deployed implementation.
```
