"""Write the local repair report and three incorporation drafts."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREFIX = "cl770_cl417_eval_implementation/cl770_amendment01_fix_02/"
HEADER = "\n\nTier 1 - The local implementation and synthetic evidence can be corrected before authorised real access.\nAction: none\nWritten {{NOW}}\n\n"

CLAIMS = r'''
```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_02.md | a8aefcffb47ee37749e4c3e42aaf215fa8a92c0717c703994ad2c7b7dc9f6697
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/GATE_CL770_FIX01.md | 34af219cd77a2bb4c378011662bde6389f453f337df6969e6fbb3e002965d978
C03 | sha | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C04 | sha | cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C05 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/REPORT_FIX01_r2.md | da8948088b7cc575022d426e839fdabe7c248639879f6d3cac666601083f3071
C06 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/DESIGN_FIX01_DELTA_DRAFT_r2.md | 0caa334dde152290ef2e5cd26a67a0ec2fee66e41c701a6f096d9b432bfce9e6
C07 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/WALK_FIX01_DELTA_DRAFT.md | d675537b4bde1bbcea47f71ba18827564e3cdbf57d7acc600438892fe8db6de2
C08 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/EVIDENCE_FIX01_DELTA_DRAFT_r2.md | 22b8991f2de43348023561448fee35aed33121367c532d24e85e8bbae8078118
C09 | sha | {P}IMPLEMENTATION_LOCK_FIX02.json | f485913694d73841a48d863a5a67f7eaf901990c390e26971f41ff28a0b46c13
C10 | sha | {P}IMPLEMENTATION_FIX02.diff | 89fd149c85f8ca097c32b53e1362785bed2608d63b186f3eb112ff9714736d44
C11 | sha | {P}ACCEPTANCE_FIX02.md | 1004f5a8dba411e9b3601e16c9a3c0806e29f1bdcf6fcf2e5c8475d223a961d2
C12 | sha | {P}records/input_bindings.json | 9541f8215737022af99205327867704ab453b1bb21a3f059311394e2b41f7d26
C13 | sha | {P}records/baseline_01/pre_run.json | 073e185af808a5f28b1f08c08814bb0951442498889d3b4abca06f9383b5f1f8
C14 | sha | {P}records/baseline_01/RESULTS.json | 398685f4a9ee51f26c71cbf728068c2ca51ad4ed288726292a6ff9f41db92b50
C15 | output | {P}records/baseline_01/00.stdout.txt | regex ^BASELINE_DEFECT_REPRODUCED 31$ | exactly 1
C16 | sha | {P}records/acceptance_01/pre_run.json | 130cb5c91b3be7fee2f2c51b3e13ec90d592cb1ac563957165a56d201914fe25
C17 | sha | {P}records/acceptance_01/RESULTS.json | 57553cf8d8dec730a105c6d9309df9d3bf5d972b17fa60287eedd61736012a8c
C18 | output | {P}records/acceptance_01/00.stdout.txt | regex ^FIX02_NORMAL_ENTRY_PASS 210$ | exactly 1
C19 | output | {P}records/acceptance_01/01.stdout.txt | regex ^EVIDENCE_FIX_PASS | exactly 1
C20 | sha | {P}records/EXECUTION_EVIDENCE.json | 72d89485d0def0b3fac5d4562fc3615a806b061daf4add8aa1691397267bdcdc
C21 | line | {P}amendment01/evidence.py | 279 | contains "f3_failures[arm] = f3_failure"
C22 | line | {P}amendment01/workflow.py | 318 | contains "elif checked.f3_failures:"
C23 | exec | {P}entry.py | ae06ca9ed3da632bbcf7678f045f7f2f7ac3843ab2b8cbb2bd5985c25860b10c
C24 | sha | {P}records/SCOPE_AUDIT.json | 4a6050536cc4ff36662b790c4a5e08cf2a3d2f006f6bb2e156e99520432ffecc
C25 | output | {P}records/step0.stdout.txt | regex ^STEP0_PASS 9 3 6 30 38$ | exactly 1
C26 | exec | {P}synthetic/provider_fix02.py | 160b501ed13107dbc85d028ec17850aaa9f33e6438e1a3d8ff5fb952858a25f9
C27 | output | {P}records/finalize.stdout.txt | regex ^FIX02_ASSETS_PASS 7 210 28 17 38$ | exactly 1
C28 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/AUDIT_RESULT_UTF8_v2.json | da290d157d87d05d004fcf0b0f5ba6183bc282c5277ccc875b86dc9c8e7c0b43
C29 | line | {P}amendment01/evidence.py | 284 | contains "if damaged:"
C30 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C31 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | Local scope, engineering decisions, evidence boundaries and future release prerequisites.
```
'''.replace("{P}", PREFIX)

REPORT = '''**补充派发 02 的本机修复与合成验收通过。** 正常入口的七个合成场景共 210 项检查，继承的证据验证回归 28 项。两组验收进程均以 0 退出，stderr 为空。[C01][C16][C17][C18][C19][C20]

独立把关接受了修复 01 的 R1–R4 和已走通的 R5 主链。旧交付与 EVIDENCE 中关于全部终局已覆盖的表述应收窄为当时实测的分支。已通过的数字组件、同臂对账、训练中断不可用和其他正常分支证据沿原摘要保留。[C02][C05][C06][C07][C08][C09]

| 派发性质 | 观察 | 原始依据 |
| --- | --- | --- |
| 1 固定第二对的合法 F3 失败 | 分别只变更预绑定前合成 M_X 或 M_Y 的目标。原 CL149 truth join 调用合成评分器后，实际临界比较不通过。J、H、Hdel 均报告“已触发，重复不可用，方向未定”，列出具体臂和比较失败原因。 | `acceptance_01/cases/{fail_x,fail_y}`，F3 原件、验证状态、逐 Q 报告。[C18][C20][C26] |
| 1 合法不可算 | 同一入口的 M_Y 合成有效帧为空，两项比较为不可算，均值和上界为空并给出原因。三项 Q 转同一不可用终局并带实际不可算原因。 | `acceptance_01/cases/no_support`，原生 F3 结果及报告。[C18][C20][C26] |
| 2 等待、合法通过及完整性优先 | 等待启动时三项仍暂定。验收只有身份、或失败臂缺自身身份前提的定点读回均为 pending。第二对两臂均通过时，J 按其条件获得方向，H、Hdel 按各自带判精度。失败并存另一臂产物损坏时保全并完整性停步，无常规报告。首对失败仍为 pending，无触发位。 | `pass`、`wait`、`mixed`、`first_fail` 以及现有原件的缺件读回。[C18][C19][C20][C29] |
| 3 首对触发与用途 | 含可用、等待、失败和损坏的场景里，原首对区间字节一致，追加来自原首对回执集合。合法失败后第二对两臂均无评分回执、过程或评分登记。失败臂的 F3 活动和结果登记保留，再领同一用途被拒。 | 正常入口 CLI、`first_pair_index.json`、触发原件及合成 registry。[C18][C20][C22][C23] |

仅改 `amendment01/evidence.py` 与 `amendment01/workflow.py`。证据验证把实际比较原因和两份摘要指针带回，要求同一臂无标签身份和 F3 都通过完整性核验。输入中其他损坏仍优先。正常消费者把已确认失败交给原有不可用终局，逐 Q 写理由，受限报告来源节保留失败回执及结果的 SHA。首对的公开状态仍按原入口处理。[C09][C10][C18][C21][C22][C29]

## 前提和产物来源

| 角色 | 原件与调用关系 | 支撑 |
| --- | --- | --- |
| 前提 | 补充 02、审查表、确认及 r5 条文决定实际失败、等待和完整性次序。第 0 步重核来件及 9 个摘要前提、3 个行前提和 6 份最终回执。 | 本报告三项性质和修改边界。[C01][C02][C03][C04][C12][C25][C30][C31] |
| 前提 | `entry.py` 读取固定请求，实际生产者保存 F3、阶段回执和用途登记。证据聚合查当前两臂，工作流把经过核验的失败与实际原因送入登记报告。 | 性质 1–3 的生产者到消费者链。[C09][C18][C20][C21][C22][C23][C29] |
| 工具 | 实际 CLI 和私有流均在运行前保存计划及代码快照。测试替身将合成有效帧交给原 CL149 truth join，并保留实际结果。一个混合负例在本轮新根内改变对侧身份产物的 epoch，前后字节均保存。 | 原始验收、无共同帧的具体来源和完整性反例。[C11][C13][C16][C18][C20][C26] |
| 背景 | 旧正式交付报告与独立审查合成原件。旧结论的适用范围以本轮审查表为准。 | 证明缺口所在、限制继承范围。[C02][C05][C28] |
| 工具 | 本会话桌面操作投影和范围扫描记录，另存收尾投影。间接写入由生成脚本、请求及产物根限定。 | 本机作用域，按投影截止点解释。[C24][N01] |

## 首次结果与交付边界

第 0 步最初命中确认件和修订 r5 旁置的历史 REFUSE。以两份精确字节对应的 `_2` 最终 PASS 核验后才准备执行。原审查记录和原交付均保留。[C12][C25][N01]

本轮首轮使用原修复 01 的精确字节与同一 CLI，记录了 M_X 合法 F3 失败却仍为暂定的登记期望不符。修复前后计划和测试摘要相同。两套运行前绑定、原始流、失败原因、改动前源码副本和最终结果均已保存。[C11][C13][C14][C15][C16][C17][C20][C27]

真实场景读取与校验、CL100 比较分布、provider、现场身份、固定 registry 与正式放行包属于后续绑定。已关闭的本机前提是本次派发、旧把关、实际改动源码及生成产物，15 个其余运行模块、入口和 38 个原始依赖按同摘要继承。真实标签、候选、封存数值和服务器在本轮访问范围之外。三份草稿交下一轮独立把关，并由协调方并入确切正式包。[C01][C02][C09][C12][C24][C26][C27][N01]

交付实件见 [源码差异](IMPLEMENTATION_FIX02.diff)、[实现与依赖锁](IMPLEMENTATION_LOCK_FIX02.json)、[验收计划](ACCEPTANCE_FIX02.md)、[基线首轮](records/baseline_01/00.stdout.txt)、[最终回执](records/acceptance_01/RESULTS.json)、[逐场景证据索引](records/EXECUTION_EVIDENCE.json) 和 [校验清单](SHA256SUMS.txt)。[C09][C10][C11][C14][C17][C20]

并入稿为 [DESIGN](DESIGN_FIX02_DELTA_DRAFT.md)、[WALK](WALK_FIX02_DELTA_DRAFT.md)、[EVIDENCE](EVIDENCE_FIX02_DELTA_DRAFT.md)。[N01]
'''

DESIGN = '''This delta updates the repeat disposition in DESIGN_FIX01_DELTA_DRAFT_r2.md. Its predecessor's completeness language applies only to the branches actually exercised in fix01.[C02][C06][N01]

After a valid first-pair trigger, a consistent scientific F3 failure on either fixed second arm establishes repeat unavailability. This includes a comparison with no computable support and a recorded scientific reason. Use the registered sentence for each Q and include the actual arm and comparison reason.[C01][C03][C04][C18][C20]

Wait while the bound repeat may lawfully complete. Missing evidence alone keeps the evidence pending. Known identity, artifact or seal damage takes priority over ordinary repeat unavailability. A legitimate first F3 failure still precedes the trigger.[C01][C03][C18][C19][C21][C29]

The scientific input remains the registered S3 profile and fixed candidates. The evidence scan derives the cause from the F3 result and the bound prerequisite before the normal consumer uses it. The existing per-Q terminal and prior numerical evidence apply within their previously reviewed coverage.[C02][C03][C04][C09][C10][C18][C21][C22]

The added tests exercise synthetic targets and comparison support. Actual provider, scene validation, permissions and exact original dossier identity remain release premises.[C01][C20][C26][N01]
'''

WALK = '''This delta updates steps 6 and 7 of WALK_FIX01_DELTA_DRAFT.md after the first pair's verified append bit. Its earlier local walk evidenced available repeat, waiting and interruption, and this delivery adds the gate-produced F3 failure branch.[C02][C07][C18][C20][N01]

1. Reopen the two fixed second-arm acceptance chains and scan all present evidence. Preserve records and follow the integrity disposition on any contradiction, including alongside an apparently legitimate F3 result.[C01][C03][C18][C19][C21][C29][N01]
2. Read a failed comparison alongside its F3 result, admission evidence and purpose record. A consistent failure on either arm ends the fixed repeat. Persist the witness and reason with each Q. The existing F3 consumption remains spent.[C01][C03][C18][C21][C22][N01]
3. Keep the verified first-pair append bit and its source. A second arm without established failure can remain in the registered waiting state while the authorized path can complete. A valid second pair continues the existing report path.[C01][C03][C18][C20][N01]
4. Incorporate the bound entry and source lock into the exact future release package and verify the real provider, input view, registry and dossier identity in that review. The exercise in this delivery is synthetic.[C01][C09][C23][C26][N01]
'''

EVIDENCE = '''EVIDENCE_FIX01_DELTA_DRAFT_r2.md previously described all required dispositions as covered. Fix01 originally evidenced five classes of normal scenarios and did not test the second-pair scientific F3 failure end to end. This delta records that formerly missing branch with its own input and output pins.[C02][C05][C08][C20][C28]

| Case | Actual saved result | Evidence boundary |
| --- | --- | --- |
| Baseline reproduction | Exact fix01 code emits acceptance and provisional for all Q after a consistent native second M_X F3 failure. The recorded registered expectation is unavailable. | Pre-run, ordinary CLI, exact code and first mismatch remain indexed.[C13][C14][C15][C20] |
| Science failure | Second M_X and M_Y each fail in separate actual runs. A third run removes common scoring frames. All three paths emit the registered unavailability sentence for J, H and Hdel with arm and comparison reasons. | Accepted source evidence and scored-absent purpose records accompany each report.[C16][C17][C18][C20][C21][C22] |
| Control branches | Both arms pass, a bound repeat waits, a failed result coexists with a damaged opposite identity, and the first pair legally fails. | Passing shows its applicable per-Q outcomes, waiting stays provisional, mixed damage stops and first-pair failure remains pending.[C17][C18][C19][C20] |
| Trigger and access | Verified trigger references the actual first pair in each repeat scenario. Raw registry evidence confirms F3 consumption and refusal to claim again. | Shared first intervals match byte for byte in these fixtures.[C18][C20] |

The verifier and consumer are the only changed implementation modules. Fix01 evidence is inherited for numerical estimates and the independent engineering checks outside the changed branch, with the active evidence verifier rerun as 28 regression checks. Final local coverage is seven normal CLI scenarios and 210 assertions, together with that 28-check regression.[C02][C09][C10][C17][C18][C19][C27]

The local adapter supplies synthetic targets, a synthetic comparison distribution and assembled inputs to the native CL149 truth join. Real scene reading and validation, real CL100 output, runtime identity and fixed registry remain future release premises.[C01][C26][N01]
'''


def main():
    documents = (
        ("REPORT_FIX02.md", "CL770 补充派发 02 修复交付", REPORT),
        ("DESIGN_FIX02_DELTA_DRAFT.md", "CL417 DESIGN second-pair F3 disposition delta", DESIGN),
        ("WALK_FIX02_DELTA_DRAFT.md", "CL417 WALK second-pair F3 disposition delta", WALK),
        ("EVIDENCE_FIX02_DELTA_DRAFT.md", "CL417 EVIDENCE second-pair F3 disposition delta", EVIDENCE),
    )
    for name, title, body in documents:
        with (ROOT / name).open("x", encoding="utf-8", newline="\n") as stream:
            stream.write("# " + title + HEADER + body + CLAIMS)
        print("DRAFT", name)


if __name__ == "__main__":
    main()
