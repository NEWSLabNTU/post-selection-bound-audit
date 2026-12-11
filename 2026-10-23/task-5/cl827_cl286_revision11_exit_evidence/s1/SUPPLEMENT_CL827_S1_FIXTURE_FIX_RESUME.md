# CL827 补充 S1：修好你自己的测试夹具，从头重跑本机测试与回归，再做 F3 [C02]
Tier 1 - 写错的代价是：把测试夹具的错当成候选的错再停一轮，或者为让测试通过而改了判据；恢复途径是候选字节不动，判据不动，首次输出保留，新计划在运行前记摘要。
Action: run [CL827 r2 第 3 节所说演练驱动的新副本] [C03]
写于 2026-12-01 10:28，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。答复“CL286修订10”会话的首次停止报告 [C04]。

## 1 把关结论

执行干净，停得也对。我核过：
- 候选相对修订 10 只多了一个新测试文件，`cl286_truth.py` 只在角色运行函数里多了三行：已核实的 completed 回执带非零退出码时，把它原子写回 `actual.json` [C05][N01]。改动在派发范围内。
- 这三行能实现性质 2：此后无论在写回之前还是之后中断，接续时读到的 `actual.json` 都与随后发布的载荷相同 [N01]。被写回的只有字节已核对一致的回执，原字节等于去掉退出码字段后的序列化，不丢信息 [N01]。判 stopped 的分支没碰，所以不重跑 F2，依据成立。
- 修订 10 的 24 个单元判例照原判据通过，返回码 0 [C06]。新测试的计划摘要记在运行之前 [C07]。
- 停下的原因是你自己新写的夹具把 A1 的应答序号写成了 002，而日志层给 A1 的序号是 001 [C08]，第一代因此一直等应答。这是测试工具的错，不是候选的错。

## 2 允许的事

1. **修夹具：** 只改你新写的测试文件里应答序号与应答文件名的来源，改为从日志层取 A1 的序号；判据一个字不改，必须失败的情形不改。首次的原始输出与停下时的现场原样保留。
2. **重新记计划：** 改后的测试文件与运行脚本重新算摘要，写进新计划，在运行前记下时间与摘要。
3. **从头重跑：** 新单元测试（修订 10 与修订 11 各两种退出码）；本机回归矩阵 10 行在新的临时根里从第一行重跑，不接着上次的半截。上次被你一并中断的矩阵前两行通过、第三行在跑，不算失败。
4. **然后做 F3：** 照 CL827 r2 第 3 节的判据。

## 3 以后同类情形不用停

你自己写的测试工具出了错（夹具、路径、序号、等待时长这类），而候选与判据都没有问题：保存首次输出，修工具，重记计划摘要，重跑一次，交付时写明。只有下面三种仍要停：候选的行为与判据不符；你需要改判据或必须失败的情形；同一工具修过一次后又出错 [N02]。

其余照 CL827 r2 不变。核对纪律同 CL827 r2 第 5 节 [C09]。

```claims
N01 | nocode | 审查方 10:27 在设备上对修订 10 与修订 11 两个候选目录跑 diff -rq 与 diff -u：只有 cl286_truth.py 不同（新文件第 1027-1029 行三行），另新增 tests/test_exit_evidence_revision11.py；修订 11 cl286_truth.py 摘要 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed。写回用 atomic_record(actual, receipt, replace=True)；接续分支第 1014-1016 行读 actual.json。文件名含受保护词，提交检查不允许绑定
N02 | nocode | 本补充对执行方的授权范围，不是对现有代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl827_cl286_revision11_exit_evidence\DISPATCH_CL286_REVISION_11_EXIT_EVIDENCE_RESUME_r2.md | 154cc95c81ebc16f02d82a08b8594efc0328783ef794f50ff1e75a6768b1715c
C03 | exec | T5\cl286_noise_controls_execution\s3cl822\p14_small_native_cl562.py | 7d172642f3780caea4e343856512076d9cdee84462200e823e2c4f6e1309129c
C04 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\REPORT_CL827_REVISION11_FIRST_STOP.md | a519f5cf91db70d37004319834c76be352f22ddb9bc36f0b5ed89d7cc23bd287
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE.diff | 9b2e9be61d92a8d252d906b61a6b3e7dd87a42ba38fb8fedf299e8ee36788ebf
C06 | line | T5\cl286_noise_controls_execution\cl827_unit\old_checks.rc | 1 | contains "0"
C07 | line | T5\cl286_noise_controls_execution\cl827_unit\pre_run_plan.sha256 | 1 | contains "2026-12-01T02:22:05"
C08 | line | T5\cl286_noise_controls_execution\cl827_unit\STOP.json | 5 | contains "002_A1.ack.json"
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
