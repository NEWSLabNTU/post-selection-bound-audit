# CL842 补充 S1：把两份依据文件补进修订 11 候选根，再继续 [C02]
Tier 1 - 写错的代价是发行包少了两份依据文件，或候选代码被顺手改动；恢复途径是只复制摘要已核的原件，代码目录一字节不动，生成程序的副本只改版本路径并附差异。
Action: run [原生成程序的副本，见第 2 节] [C06]
写于 2026-12-01 13:51，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。答复“CL286修订10”会话的停止报告 [C03]。

## 1 答复：同意你的建议，这是我的错

你停得对。修订 09 r1 的候选根下有两个目录：`amendment04\` 与 `amendment04_authority\`，后者放着发行成员表要求的两份依据文件 [N02][C05]。我在 CL822 里把新候选写成 `amendment04_revision10_candidate\amendment04\`，只点了里面的代码目录 [C07]，修订 10 与修订 11 因此都没有这两份文件。我写 CL842 前也没有把两个候选根整体比一次。我刚才用脚本比过：修订 11 相对修订 09 r1 少的正是这两份，其余只有 `cl286_truth.py` 不同 [N01]。

## 2 允许的事

1. **补文件：** 把修订 09 r1 候选根下 `amendment04_authority\` 里的两个文件逐字节复制到修订 11 候选根下的同名目录 `amendment04_authority\`。复制前后各算一次摘要，须分别等于 [N02] 与 [C05] 所记的值。只新增这两个文件；`amendment04\` 下的任何文件一字节不动。
2. **新清单：** 在修订 11 候选根下新写一份清单，文件名用 `CANDIDATE_SHA256SUMS_RELEASE.txt`，覆盖 `amendment04\` 与 `amendment04_authority\` 下的全部文件；旧清单原样保留 [N03]。
3. **生成程序的副本：** 把原生成程序 [C06] 复制到 `amendment04_revision11_prelaunch\`，只改其中写死的版本路径，使其指向修订 11 候选；成员规则与断言一个字不改。交付附副本相对原件的完整差异。
4. **然后照 CL842 第 2–4 节继续** [C02]。CL842 第 3 节的性质 2 照旧：修订 11 的成员表应有 16 项，相对修订 09 r1 只有 `cl286_truth.py` 的摘要不同。

## 3 读写范围

```access
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_prelaunch
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate
WRITE  | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04_authority
WRITE  | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE_SHA256SUMS_RELEASE.txt
WRITE  | pc | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch
FORBID | pc | T5\cl149_seed2_usability_gate
```

其余照 CL842 不变，核对纪律同 CL842 [C02]。

```claims
N01 | nocode | 审查方 13:50 在设备上运行 T5\cl843_reviewer_candidate_root_parity\candidate_root_parity.py 比较两个候选根，输出 MISSING amendment04_authority 下两个文件、CHANGED amendment04/cl286_truth.py，SUMMARY missing=2 changed=1
N02 | nocode | amendment04_authority 下 CHECK_CL286_TRUTH_STAGE_TRANSPORT.md 在修订 09 r1 候选根中的 SHA-256 为 417f8395574206a7ecedd95df8f8791cd4656106d39c2def44999aca8424bc4a，审查方 13:50 在设备上算得；文件名含受保护词，提交检查不允许绑定
N03 | nocode | 本补充对执行方的授权范围，不是对现有代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl842_cl286_release_procedure_rev11\DISPATCH_CL286_RELEASE_PROCEDURE_REV11.md | 562c60b57b4411cfa07153a82666db620f6928954c28fba181742f61ab06367f
C03 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\REPORT_CL842_SNAPSHOT_INPUT_STOP_r2.md | 4f2b368c78a391c49eab21aa57e5734b49e22d1ff3d8efe8f7ab85f61c50e5db
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04_authority\PROMPT_CL286_AMENDMENT_04_DISPATCH.md | 25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798
C06 | exec | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_prelaunch\assemble_release09_draft.py | ce4e6beb239d3392fb8eac1349023361941de92064e47fb4913f37c7cf65cfe1
C07 | line | T5\cl822_cl286_revision10_child_exit\DISPATCH_CL286_REVISION_10_CHILD_EXIT.md | 20 | contains "amendment04_revision10_candidate"
```
