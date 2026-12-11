# CL863：S6 发送前停止审查
Tier 1 - 将错误夹具当成候选失败或直接发送未整合草稿会浪费演练并误判访问证据；保留首败、核原生格式和完成包接口后恢复。
Action: none
Written: 2026-12-01 19:04
Release: cl635_skills_release_active。S6 r3 及其继承 CL849 r2/S1/S2 的科学范围不变。[C01][C02]

## 结论

接受停止原因定位：生成器使用 Markdown 列表编号，而未改控制器的 last_number 只认中文二级标题编号。该错误发生在发送前日志解析处，尚未运行路径检查；没有候选容量恢复失败的证据。[C03][C04][C05][C06]
下一步另发 S7，允许在新工作目录修正夹具并完成尚余集成，按原判据重做发送前检查；检查通过后继续 S6 的有界合成演练，无需再交一次“仅夹具修好”的报告。本轮不认可任何未执行 F4 或主模块见证。[C01][C02][N01]

## 逐项核对

| 项目 | 来源与定位 | 审查结论 |
|---|---|---|
| 报告与接收身份 | 报告全文、相邻 PASS、AUDIT_S6.json/report_claims | 用户摘要匹配；八个 SHA 绑定匹配，控制器行绑定已直接核。文档 PASS 不是演练 PASS。[C02][C03][C06] |
| Step 0 | records/STEP0.json、step0.py | 20 个绑定与 41 个旧/新候选成员独立重新哈希匹配；保存的短根不存在观察成立于当时，未外推服务器现状。[C03] |
| 首次错误 | records/DESKTOP_CONTROLS.stdout.txt、desktop_controls.py:26 | 首败为 last_number(raw)，未到路径循环和最终结果文件写入；DESKTOP_CONTROLS.json 不存在。[C03][C05] |
| 原生格式及反例 | cl286_controller.py:44–58、build_driver.py | 独立只抽取两版同字节 last_number 函数，在原坏输入上都得到相同 ValueError；内存中合法标题加未编号尾标题得到 2。没有修改执行方夹具或重跑其验收脚本。[C03][C04][C06][C07] |
| 守卫与状态 | desktop_controls.py、f4_guard.py、首败栈 | 执行已越过守卫负例和合成文件读取，但结果表没有落盘，不记完整守卫检查通过。原命令末尾 Get-Content 使 shell 返回 0；真实失败由 traceback 及缺失结果确定，不能用该 0 充当 Python 成功。[C03][C05][C08] |
| 运行前固定 | 原始会话 10854、10862、10866 | 检查器摘要及计划摘要分别在返回中先出现，随后才调用检查器；调用/返回及首败一致。保存原始限定时间线。[C08] |
| 本地容量 | local_preconditions.py、LOCAL_PRECONDITIONS.json | 保存读数 122605428736 B 高于原 80000000000 B；是当时值，下一次仍须重新取现场值。[C09] |
| 保全与清单 | CANDIDATE_AFTER.json、STOP_DIAGNOSIS.json/files | 41 个成员 before、after、当前摘要逐一相同；诊断清单 48 项当前大小和摘要匹配。报告及晚出的文件不属于较早清单。[C03] |
| 操作范围 | MAIN_TOOL_SCOPE.json、原始记录 10569–10937 | 46 条保存调用与原始 payload 一致；已检查直接本机执行与首败链，没有发现主会话 SSH 执行。代理完整逐调用分类仍未交齐，不将报告的“零 SSH”升级成完整 OS/全代理审计。[C03][C08][N01] |
| 工具偏差 | read_correction、read_correction2、代理披露 | 两组 PowerShell/rg 参数错误、诊断及另版读取已核；其他查找/替换失败按报告披露保留，未据其得出候选结论。全代理活动归档在续作发送前补齐。[C02][N01] |
| 未整合接口 | prepare producer 与两个 consumer | producer 用相对 case 的成员名，消费者按裸名取值，两者尚不匹配；main driver 导入 check_main，但 producer 的复制元组尚未含它。属于未执行草稿的集成工作，不能把当前草稿当成可直接发送包。[C10][C11][C12][C13][C14] |

## 处置和阅读边界

S6 对发送前失败要求停止，执行方保留首败并停下符合该范围；本次 S7 明确给予有界恢复，不追认先前自行重试，也不普遍放宽发送前拒绝规则。[C01][C02][N01]
日志格式依据现有 controller 的生产与消费函数；保持原解析、追加、对账、重复拒绝与尾标题行为。S7 要求真实准备器产物交给真实检查器验证，不能用手造的另一份键表替代，也不能删掉身份检查来通过；接口的工程修正由执行方决定。[C06][C07][C10][C11][C12][N01]
已全文读：报告、控制计划、生成器、控制脚本、守卫、native driver、step0/本地容量/保全/诊断工具，以及 checker/main/payload 的全部 Python 草稿和两份计划。当前控制器格式/追加消费者及路径函数已定位，同摘要控制器其余正文沿用会话前读。原始失败时间线和清单已完整解析；生成差异按已读生产器与产物关系关闭，不以未执行草稿得出运行通过。[C03][C08][N01]
背景抽查在两份未执行计划中按最低 SHA 选择 GENERATION_PLAN.md（2928ceb9…）；自身附带闭合在四个记录器中选择 local_preconditions.py（27ec414c…），均全文读。正式日志、真实标签、封存判断未读；服务器状态未知，所有远端判据仍待执行方现场验证。[C03][N01]
技能摘要：research-core 外部文件直接读 4707a609…；其余同会话已读版本如下。审查方未连接服务器、未修复候选、未启动 F4。[C15][C16][C17][N01]

```claims
C01 | sha | T5\cl862_cl286_s5_gate\SUPPLEMENT_CL849_S6_SYNTHETIC_F4_r3.md | a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111
C02 | sha | T5\cl286_noise_controls_execution\c849\s6_f4_01\REPORT_CL849_S6_PRE_SEND_STOP.md | 029d6dda22dd88ff332a5cced1df20d5d43b975c7b7f35ee1fda4e8b3cc918a9
C03 | sha | T5\cl863_cl286_s6_stop_gate\AUDIT_S6.json | c601a8047b185b083b95528919a19fd6973e75b05948f2e316952ef6c59b2ddb
C04 | sha | T5\cl286_noise_controls_execution\c849\s6_f4_01\build_driver.py | 410830ba38e8df37deb0664f116b916702ab635a74f0b43b4a8f026ae2c7f74d
C05 | sha | T5\cl286_noise_controls_execution\c849\s6_f4_01\desktop_controls.py | e358da642ec270460aa065cca5ce6c2afdf78738c9b3fbc8aca3d58de946df0a
C06 | line | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\cl286_controller.py | 45 | contains "hits = re.findall"
C07 | line | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\cl286_controller.py | 54 | contains "## 第 {number} 条"
C08 | sha | T5\cl863_cl286_s6_stop_gate\audit_s6.py | 37deb1a528aef8948428822ede5a85a23cfd725c2a545e146d0fdaf8950ef365
C09 | sha | T5\cl286_noise_controls_execution\c849\s6_f4_01\records\LOCAL_PRECONDITIONS.json | cdfba85fd7583f4b0c5a5e7b27898c2ff3daa22908467cc25184ca8c7f39f37d
C10 | line | T5\cl286_noise_controls_execution\c849\s6_f4_01\payload_draft\p14_prepare_remote.py | 79 | contains "p.relative_to(case).as_posix()"
C11 | line | T5\cl286_noise_controls_execution\c849\s6_f4_01\checker_draft\f4_predicates.py | 20 | contains "info['members'][key]"
C12 | line | T5\cl286_noise_controls_execution\c849\s6_f4_01\main_draft\check_main.py | 48 | contains "prepared['members']['manifest.json']"
C13 | line | T5\cl286_noise_controls_execution\c849\s6_f4_01\payload_draft\p14_prepare_remote.py | 75 | contains "for filename in"
C14 | line | T5\cl286_noise_controls_execution\c849\s6_f4_01\main_draft\f4_main_driver.py | 40 | contains "from check_main import verify, negative"
C15 | sha | T5\cl634_replay_case_e2\SKILLS\delivery-gate-procedure.md | 49ce8a793ab838ddcb0c7fe76cb69428753aab75f1d8e47a645618b2c681a054
C16 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C17 | sha | T5\cl634_replay_case_e2\SKILLS\research-gatekeeping-discipline.md | 44eb3fbeb75a63d5cdde0517bf59ae31dcee90016dc544b2fd641e57971fbb99
N01 | nocode | Reviewer disposition and limited scope; no integrated-bundle, full-agent or remote acceptance
```
