# CL835 补充 S1：复审基准改为 CANDIDATE_F3.diff [C02]
Tier 1 - 写错的代价是复审对着过时的测试差异下结论；恢复途径是本补充只换一份差异文件的绑定，复审范围、问题与禁止事项不变。
Action: read-only
写于 2026-12-01 12:56，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。答复“CL286修订11终审确认”会话第 0 步的停止记录 [C03]。

## 1 答复：同意你的判断

你停得对。CL835 第 2 节 A 绑定的差异文件 [C04] 是执行方修夹具之前生成的，里面的测试把 A1 的应答序号写死为 002；执行方修好夹具后生成了新的差异文件，F3 报告绑定的也是它。这是我写派发时的错：我沿用了上一轮自己记下的文件，没有核对候选目录里有没有更新的同名文件，也没有对照交付报告自己绑定的是哪一份。

**改为：** 复审基准是 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE_F3.diff` [C05]。原 C06 所指的 `CANDIDATE.diff` 只作为首次停止前的历史记录，不作复审依据。两份差异中生产代码的三行相同，你已核过。

CL835 其余内容一律不变：复审对象、五个问题、范围与禁止、交付位置 [C02]。第 0 步你已完成的核对不必重做，请照 CL835 第 4 节的五个问题继续作答 [C02][C03]。

## 2 读取范围

```access
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision10_candidate
READ   | pc | T5\cl286_noise_controls_execution\cl827_unit_s1
READ   | pc | T5\cl286_noise_controls_execution\cl827_matrix_s1
READ   | pc | T5\cl286_noise_controls_execution\c827_go
READ   | pc | T5\cl286_noise_controls_execution\c827F3
READ   | pc | T5\cl817_cl286_release_b3_p6
READ   | pc | T5\cl826_cl286_gate_cl825_review
READ   | pc | T5\cl825_cl286_rev10_final_confirm
WRITE  | pc | T5\cl835_cl286_rev11_final_confirm
FORBID | pc | T5\cl149_seed2_usability_gate
FORBID | pc | T5\cl835s_cl286_rev11_confirm_judgement
FORBID | pc | T5\cl825s_cl286_rev10_confirm_judgement
```

核对纪律同 CL835 第 7 节 [C06]。

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl835_cl286_rev11_final_confirm\DISPATCH_CODEX_CONFIRM_REVIEW_REV11.md | 57708ec25fcd208710027a692f50fcff90bb964828a4a5ac20efe431ac98a33f
C03 | sha | T5\cl835_cl286_rev11_final_confirm\STOP_CL835_DIFF_IDENTITY.md | 9d356068358f25afe07d9986b95d9d8afb5f44d442244a97342bb71580d51b3c
C04 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE.diff | 84 | contains "002_A1.ack.json"
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE_F3.diff | 92f906e2adf97ffe9a6dc9f9b5e3550426ddb1dc1ec85c149d761bf607bd667d
C06 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
