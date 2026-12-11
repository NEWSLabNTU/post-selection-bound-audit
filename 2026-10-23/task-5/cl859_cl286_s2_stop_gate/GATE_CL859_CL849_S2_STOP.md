# CL859：CL849 S2 首次验收失败的审查
Tier 1 - 错判会把未通过的候选送入后续发行审查；恢复方式是保留首败现场，限定下一步为合成诊断，候选验收继续保持未通过。
Action: none
写于 2026-12-01 16:42；采用 cl635_skills_release_active 发布及当前 research-core，交付验收依据 CL849 r2、S1、S2。[C01][C02][C03][C04]

## 结论与边界

停止有依据；修订 12 不通过验收，不能进入候选确认或发行链。[C05][C06]
报告提交检查的拒绝是两处标签未贴近断言，证据核对匹配；它与测试失败是两个问题。[C07]
审查方执行的是已保存证据的静态复算；没有运行候选、重跑验收、连接服务器或打开真实访问日志。[N01]
本轮支持的论文工作仍是登记噪声对照的访问计数与证据可靠性，没有新增科学结果。[C02][N01]

## 核对表

| 项目 | 源文件与定位 | 结果 |
|---|---|---|
| 交付身份 | 报告及其 claims；本轮 AUDIT_STOP.json 的 claims | 用户提供的摘要一致；报告的 SHA 类绑定复核匹配，另核两个回归退出码；原门禁列出的 16 个证据检查均 MATCH。[C05][C06][C07] |
| 首次失败 | LOCAL_UNIT.stdout 末行、LOCAL_UNIT.stderr；测试的 exercise_child | 输出中 47 条观察相等，第 48 条 C_low 状态为 stopped，判据为 completed；此前观察不能替代后续未执行项。[C06][C08][C09] |
| 错误保存缺口 | 测试取得 sender 回执后先断言状态，后查磁盘 | 完整 IPC 回执未在断言之前输出；当前日志不能识别原始 I/O 错误。新诊断不得称为恢复了首次错误。[C10][N02] |
| 失败现场 | C_LOW_RETAINED_PATHS.json | 清单有草稿、空的 continuation 目的地与夹具；没有 actual。此项核的是执行方保存的清单，未把清单当作当前文件系统状态证明。[C11] |
| 容量实测 | STAT_stat.stdout → derive_stat.py → STAT_DERIVATION.json；本轮独立逐项求和 | 执行方服务器大小读数，审查方未连服务器。三份最大值 9,444,798；乘五 47,223,990，不超过 67,108,864。列明的角色产物最大值 475,235,563，乘五为 2,376,177,815。元数据另列；这里验证算术与保存的路径归属，不认证生产环境余量足够。[C06][C12] |
| 继承退出判例 | child_exit_24.result.json、.out；test_child_exit_revision10.py | 返回码为零，输出包含 24 项；测试抽取父进程函数、使用模拟 Pipe/Process，不能认证真实子进程启动或主模块认证。[C06][N03] |
| 两代日志 | run_journal.py、journal_two_generations.result.json、.out；基线 test_exit_evidence_revision11.py | 输出覆盖修订 10/11/12 的零与非零退出情形，修订 12 的两代交换观察匹配；这是抽取函数的局部回归。[C06][C13][N03] |
| 计划先于运行 | LOCAL_UNIT_PLAN_PIN.txt；MATRIX_TOOL_SCOPE_STOP.json 中调用行 1150 与 1163 | 调用输入顺序与独立时间戳支持先记计划摘要、后启动；当前测试摘要也与计划相同。记录未覆盖主会话全部工具输出，不能据此认证完整历史无修改。[C06][C14][C15] |
| 候选清单与差异 | CANDIDATE_SHA256SUMS_REV12_STOP.txt、CANDIDATE_REV12_STOP.diff | 可读成员摘要核对匹配；受保护命名的 CHECK_CL286_TRUTH_STAGE_TRANSPORT.md 未打开。差异中包括实际发布失败捕获的新增行为，仍随最终候选审查，未在本轮认可。整根比对仍未完成。[C06][C16][N02] |
| 完整矩阵与演练 | regression/STOP.json、交付报告 | 矩阵只有首个旧版案例的部分观察，没有终局结果；F4 与主模块见证仅为执行方报告“准备未发送”。保持未完成，不从缺文件推断服务器现状。[C05][C17] |
| 范围偏离 | MATRIX_TOOL_SCOPE_STOP.json 的 scope_exception | 执行方披露为寻找范围记录，额外列出旧预启动目录的两个名字，未读内容。输入记录能证实该命令；完整返回和主会话审计未交，不作全会话范围合规结论。下一轮须补原因、覆盖范围与未覆盖项。[C14][N01] |

## 处置与备选

下一步限定为原执行方的本机纯合成诊断：保留旧候选、测试、计划、输出；先记录诊断计划与摘要，在新目录获取完整错误和回执；定位后交付即停。该诊断不充当再次验收，不自动恢复完整矩阵或远端 F4。[N01]
不采纳“移到另一环境跑通就算已解决”：原始操作错误缺失，换环境成功不能区分夹具问题、平台问题与候选缺陷。[C08][C09][C10][N01]
不改变 completed/stopped 判据、B、预留规则、证据保留要求或 S2 的退出码写回要求。[C02][C03][C04][N01]
报告标签问题可以另存新版本修正并重跑提交检查；不得修改已交付报告，也不得借此改写验收结果。[C07][N01]

## 阅读范围与未闭合项

前提：报告及门禁、r2/S1/S2、首次标准输出与错误、测试全文、候选运行时与主程序、完整差异、派生测量代码、远端测量与请求代码、保存的大小记录、两份继承回归代码与原始输出、计划及调用记录已按以上判断读取或脚本解析。[N01]
工具：audit_stop.py 只解析本地已存文件，不导入候选；记录见 AUDIT_STOP.json。[C06][C18]
背景抽查：在 MEASUREMENT_PLAN.txt 和 ROOT_AUDIT_PLAN.txt 两个背景候选中按摘要最小选后者，全文读取；它要求根比对，但本交付未给结果。执行方没有提供完整的 premise/context/tooling 底单，因此该抽查不能声称满足完整交付审计。[C19][N01]
按角色关闭：未执行的 F4 外壳、完整矩阵其他案例、发行程序与 WALK/EVIDENCE 保持待最终验收；不把准备文件当成功证据。受保护数据与判定不读；本次没有批准任何这些路径的动作。[C05][N01]

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C03 | sha | T5\cl849_cl286_revision12_capacity_resume\s1\SUPPLEMENT_CL849_S1_FABLE_FINDINGS.md | a77fee4ebbc267329430b2abc366451f52dc678e005d435e85e2894425a8fa24
C04 | sha | T5\cl849_cl286_revision12_capacity_resume\s2\SUPPLEMENT_CL849_S2_KEEP_EXIT_REWRITE.md | 0fb904844d935667c7615cbfff5094525818b2658e01b56f7e34ce69444674dc
C05 | sha | T5\cl286_noise_controls_execution\c849\REPORT_CL849_S2_STOP.md | 40cdf4d0f99e11f7404376475f7d84c543dd2b155e5d3c2a47380f65f191a41d
C06 | sha | T5\cl859_cl286_s2_stop_gate\AUDIT_STOP.json | 2e65bab8b7bbbc15250b0fef7ea3cce94c27adac7f7b665b24f985c6829a91a2
C07 | sha | T5\cl286_noise_controls_execution\c849\CLAIMS_REPORT_CL849_S2_STOP.txt | 27bf2a33dcbf3b628d9286e6f74c3eeb52473be5545a3e6220bd39f43f4d33b2
C08 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT.stdout | e34fd2d2af057b6be051ef9682a0173c461d79821f8546b53568061b8f7673d4
C09 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT.stderr | 0c746084241dda937e0bf69891999aba44eef929f2088174496946b5e1d1e549
C10 | line | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\tests\test_capacity_revision12.py | 188 | contains "observe(case +"
C11 | sha | T5\cl286_noise_controls_execution\c849\C_LOW_RETAINED_PATHS.json | a535b78eea6c9560d9f3ef46ab3e28880724a7fbce41f0b1ef9755719092f397
C12 | sha | T5\cl286_noise_controls_execution\c849\STAT_DERIVATION.json | 5b966757428c3def3136883f00c2b3d63756ee6bba5b6d19bf34d8bd2d08bd56
C13 | sha | T5\cl286_noise_controls_execution\c849\regression\run_journal.py | ebfe4d47ec9119cd0dcc28d41e24a76f00eec51b69f0d11015891ca0f7b836d6
C14 | sha | T5\cl286_noise_controls_execution\c849\MATRIX_TOOL_SCOPE_STOP.json | f5626990e160d8ac8f6edd9889e7e6d9ef67c31dbcb86950205c8bbfe18240ca
C15 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT_PLAN_PIN.txt | c5943fd5cd06e8760f2d5e2a80a5c999c5c01097381fe9c0f97a615441bc4169
C16 | sha | T5\cl286_noise_controls_execution\c849\CANDIDATE_REV12_STOP.diff | 6e02e80a68053553fa52a05f4f8c00bbb385dc9b4b03b3d00120db0e6240a889
C17 | sha | T5\cl286_noise_controls_execution\c849\regression\STOP.json | 245e8f67d27482cf83f494e5893cfafc2a45d9621265f9e40576b8acd4c48509
C18 | sha | T5\cl859_cl286_s2_stop_gate\audit_stop.py | 78344a4bc996ad97631249f2949906cfd114dae9ce75c27a7bdadd8d294efbd2
C19 | sha | T5\cl286_noise_controls_execution\c849\ROOT_AUDIT_PLAN.txt | 1f34261eae6a159525e4c1f6b671893ba71fd814a1989f499c142f3c63a6fd22
N01 | nocode | 审查范围、程序性处置及待办，不是候选行为已经通过的断言
N02 | nocode | 主程序代码可读但按交接不得在提交检查中绑定；原子发布、run_role 与实际发布失败分支已直接阅读；本轮不判断根因或批准该新增分支
N03 | nocode | 两个回归以 AST 抽取候选函数并用替身输入，已读其测试源码；本轮记录已有输出及覆盖边界，不授予完整候选验收
```
