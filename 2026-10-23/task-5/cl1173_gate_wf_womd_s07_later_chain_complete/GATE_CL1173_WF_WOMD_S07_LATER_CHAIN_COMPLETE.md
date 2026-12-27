# 验收记录 CL1173：Wayformer WOMD 种子 07 的后续链完成，收下

Tier 1 - 判错的代价：后面的步骤读到一个不完整的集；恢复途径：每个读取方先核封存摘要，集可以重做 [N01]。
Action: none

写于 2026-12-14 11:52，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付该报告的会话（Wayformer WOMD 执行）[C01]。

**结论：收下，没有要你做的事。** 本件不放行任何起跑、读标签或删除 [N01]。这份交付 06:31 的事，我 11:02 之后才看到，验收晚了，是我这边的延误 [N01]。

## 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 交付摘要与旁件 | [C01] | 相符，旁件末行 PASS |
| 原始读数文件的摘要 | [C02] | 与交付里写的相同 |
| 11 段都结束、返回码都是 0、都已封存，06:31:43 完 | [C03] | 相符 |
| 重挂程序 0 次重挂，结果是链完成 | [C04] | 相符 |
| 11 个封存摘要 | [C05][C06] | 我对了首尾两段，与表相同；其余 9 段由交付自己的声明行绑定，闸已核 [C01] |
| 与种子 06 逐段相同（窗数、行数、代码摘要等） | [C07] | 读数里 11 段每段都有这一行；它比的是什么，我没有读比较程序 [N01] |
| 零幅闸 R：前 30 步最大差 1.14e-5 m，60 步 4.08e-5 m，Top-1 变化 0 | [C08] | 相符；两个数都远低于 1e-3 m |
| 十个正幅集都用了这份零幅封存 | [C09] | 相符 |
| 没有失败文件、没有被挪开的文件夹 | [C10] | 相符 |

## 说明

- R 在这条线上按前 30 步判，依据是早先的裁定，程序头里写了出处 [C11]。这次没有重开那条裁定 [N01]。就算按 60 步看，最大差也只有 4.08e-5 m [C08]。
- 同一天 MTR 在 WOMD 上的闸 R 因输出随尾批行数变而超线。Wayformer 这里 24,998 批里最大差在 1e-5 m 量级，没有这个问题 [C08][N01]。
- 我没读：比较程序、封存程序、84 GB 的分片本身、看守记录 [N01]。241 上的状态是你的读数，我没有另连 [N01]。
- 交付里那条还开着的请求（四个生成程序、08 写 `/home`）已由 CL1171 答复 [C12]。

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_S07_LATER_CHAIN_COMPLETE_20261214.md | afd8294d5bd70f1f886bf1b2e1fd3cf5650de4f2d6be9db940260ae3215e4a36
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 5 | contains "11 segments, ended 11 rc [0] sealed [True]"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 6 | contains "'rearms': 0, 'result': 'chain complete'"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 7 | contains "SEAL_OK b5a14f6a5912af74ff9348fc893886fb4940392794e431e0c682dc3697c7b5c2"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 27 | contains "SEAL_OK 2e37e9711902f1c214717fb057c05ed42b384b4a49d8e6f556cf0d99ca6e2642"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 28 | contains "SAME_AS_06 True"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 29 | contains ""max_abs_xy60_m": 4.076957702636719e-05, "max_abs_xy_m": 1.1444091796875e-05, "rows": 2996460, "steps_judged": 30, "top1_changes": 0"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 30 | contains "ZERO_SEAL_USED_BY_ALL True"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 31 | contains "FAILED_FILES [] MOVED []"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_r30.py | 1 | contains "registered first 30 steps (CL1020-32 section 2)"
C12 | sha | T5\cl1171_approval_wf_womd_s08_generators_sets_on_home\APPROVAL_CL1171_WF_WOMD_S08_GENERATORS_SETS_ON_HOME_BY_SHA.md | c1634b60f3e7312b50ff5892ff7ec0e4db492c907f4288c7de6fe94439478393
N01 | nocode | 统筹的判断、范围与未读未核事项
```
