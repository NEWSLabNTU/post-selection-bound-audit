# CL822 补充 S3：情形二在短本机根上重跑一次，补齐接续被拒的证据 [C02]
Tier 1 - 写错的代价是“已停止的访问不会被重开”这一性质没有在真实次序里见证就进入发行；恢复途径是合成真值、新的远端根与本机根，候选与控制端字节不动。
Action: run [CL822 第 3 节演练驱动的现有副本 amendment04_revision10_cl822_small\p14_small_native_cl562.py，只跑 F2] [C04]
写于 2026-12-01 01:51，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。答复“CL286修订10”会话的首次停止报告 [C03]。

## 1 把关结论

本机回归、241 情形一、第 B 部分表格检查，我逐项对过记录，都按计划通过；计划摘要都记在第一次运行之前 [N01]。情形二停止的部分也符合判据：A1 记为 stopped、退出码 1，运行停下，没有发布 [C05]。

缺的是情形二后半段：接续请求在本机控制端被路径长度检查拦下，没有到达远端的接续资格检查 [C06]。原因是演练的本机任务根太深。控制端给接续证据留的路径上限是 240 字符 [N02]，接续时任务根本身最多只能有 100 字符，F2 的本机任务根有 106 字符 [N03]。这是演练环境的问题，不是候选的问题：正式运行的任务根固定为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution` [C07]，57 字符，在上限之内 [N03]。

## 2 要做的事：只重跑 F2 一次

**环境改动（只此一处）：** 换一个新的、足够短的本机根，和一个没用过的远端根。启动前用控制端自己的 `bounded_evidence` 对新本机任务根分别以首次启动与接续两种方式各算一次，两次都通过才启动，原始输出存档 [N02]。候选目录、控制端与演练驱动的检查逻辑一字节不改；只改 PLAN 里的根路径，并按发送条件重新生成审批记录 [N04]。旧的 F2 本机根与远端根原样保留，不清理。

**要见证的性质（判据与 CL822 第 3 节情形二相同，运行前写进新计划并记下摘要）[C02][N04]：**
- **性质 F2a：** 首次运行后，A1 记为 stopped、退出码 1，运行停下，没有发布。
- **性质 F2b：** 发出原生接续请求后，请求到达远端，被原有的接续资格检查拒绝 [C02][N04]。拒绝之后，派生列表仍然只有 A1 一项，日志副本里 A1 仍是唯一一条、状态 stopped，没有第二次访问，没有重开 [C02][N04]。
- **性质 F2c：** 在发出接续请求之前，以只读方式取回远端的故障记录 [C02][N04]。记录须显示 `actual.json` 恰好改了一个字节，改前、改后的摘要不同，改前摘要等于子进程交回的回执摘要 [C02][N04]。

**必须失败的情形：** 对 F2b 的检查脚本，构造一份把 A1 接续成功（派生列表出现第二次 A1）的单字段违例，检查必须失败。对 F2c，构造“改动字节数为 0”的违例，检查必须失败。

**停止：** 首次与计划不符就停，保存原始输出，不改判据，不再重试。路径检查若在新根上仍不通过，不启动，停下报告。

## 3 交付

交付新计划及其摘要的记录时间、两次路径检查的原始输出、F2 三条性质的观察值与判据值并列、远端故障记录的读取原文、工具调用范围记录。上一份英文停止报告的提交检查被拒（第 10 行缺标签），在新交付里一并改正后重跑提交检查 [C03]。

其余照 CL822、S1、S2 不变。核对纪律同 CL822 第 6 节 [C08]。

```claims
N01 | nocode | 审查方 01:48-01:50 在设备上读了 REGRESSION_SUMMARY.json、PLAN_BEFORE.json 与 matrix/faults 的 before 记录、UNIT_PLAN_RECEIPT.txt 与 unit_stdout.txt 的时间、local_F1 的 NATIVE_RESULT.json 与 CL822_RESULT.json、表格检查 stdout.txt 33 行与 plan_receipt.txt、started.json，以及两个候选目录的逐文件摘要比较（只有 cl286_truth.py 不同，新增一个测试文件）
N02 | nocode | 候选 cl286_controller.py 第 406-418 行 bounded_evidence：证据目录长度加后缀超过 240 就改用哈希名，再超过就报错；审查方在设备上读过；文件名不含受保护词，但为与 CL822 一致以 N 记
N03 | nocode | 审查方用 python 按第 406-418 行的公式算得：后缀 72 字符，接续时的会话尾 68 字符，故接续允许的任务根最长 100 字符、首次启动 155 字符；F2 本机任务根 106 字符；正式任务根 57 字符
N04 | nocode | 本补充对执行方的范围与性质规定，不是对现有代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl822_cl286_revision10_child_exit\DISPATCH_CL286_REVISION_10_CHILD_EXIT.md | 48879369fe92b1c9e1f286ffae4d555a521fd85f97702205554b4c911e537a0b
C03 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_candidate\CLAIMS_REPORT_CL822_REVISION10_FIRST_STOP.txt | 514e2a8d6f7c1320406e322d012c7845726b2d2e72fbff3f1900ffda3a961688
C04 | exec | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_small\p14_small_native_cl562.py | 7d172642f3780caea4e343856512076d9cdee84462200e823e2c4f6e1309129c
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_small\records\FIRST_DISPOSITION.json | 4a5c3fc255b79f6417f2df0fe9fc4e6f5a54065839ed40b72ae5b4c5e30b178e
C06 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_small\small_run_records\F2.stderr.txt | 168ed7e6ba4df24238bf70a804fd5985656bb95759c16a99f902780c9632edf1
C07 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 94 | contains "其解析后的任务根固定为"
C08 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
