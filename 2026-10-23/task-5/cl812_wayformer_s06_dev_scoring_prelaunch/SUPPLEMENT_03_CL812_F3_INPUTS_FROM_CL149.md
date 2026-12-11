# CL812 补充 03：F3 入口的无标签输入取自 CL149 A1 启动记录；README 单行检索的处置

Tier 1 - 写错的代价是 F3 入口绑定了错的窗名单、matched 名单或打分器，演练全部作废；恢复途径是本补充点名原始启动记录，由执行方脚本从原件读取，不由我转抄。本补充不涉及标签读取。
Action: run [cl149_seed2_usability_gate/cl149_gate.py]
写于 2026-11-30 23:46，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：CL812 执行会话（最近收到补充 02 [C02]）。

## 1 记录在哪

CL149 A1 无标签演练的启动记录是 `T5\cl149_seed2_usability_gate\s_a1.sh` [C03]。其中 `cl149_gate.py rehearse` 那一行给出了全部参数：
- 窗名单及其摘要；
- matched 名单 `development_v2_matched_recordings.csv` 及其摘要 [C04]；
- 场景清单与场景根目录；
- `--scorer-dir`：241 上 CL149 部署目录本身；
- `--eligibility`：同目录的 `eligibility_v1_0_1.py` [C05]。

打分器两份文件的摘要由 `cl149_gate.py` 内的常量核对 [C06][C07]。资格文件的摘要由打分器自己核对 [C08]。

Wayformer 计划规定评估使用同一 2,915 个开发锚点和同一 matched 子集 [C09]，所以窗名单、matched 名单、场景清单沿用这份启动记录里的文件与摘要。缓存、账本两项换成 Wayformer 的。

- 由你的脚本从 `s_a1.sh` 原件读出这些路径与摘要并记入日志，不要转抄。
- 在 241 上只读核对这些文件存在、摘要相符。打分器目录与资格文件只读引用，不写入 CL149 的部署目录。
- 任一摘要不符就停下报告。

## 2 本机检索范围（在补充 02 第 1 节之上增加）

`T5\cl149_seed2_usability_gate` 下面这些文件可读可检索：
- `s_a1.sh`、`s_a2.sh`
- `cl149_gate.py`、`test_cl149_gate.py`
- `REPORT_CL149.md`、`SHA256SUMS_CL149.txt`
- `results/A1_REHEARSAL.json`
- `results/unlock_minimum_usability_gate.json`：只看格式
- `DEV_TRUTH_ACCESS_LOG.md`：只看格式与末号

**不打开** `results/GATE_RESULT.json` 和 `results/GATE_PER_WINDOW_S0.csv`。那是 AutoBot 的 F3 结果，本任务用不到。

## 3 README 单行检索

你对提交工具 README 做的一次文本检索只返回一行版本说明。这份 README 是核对纪律要求你使用的工具说明，不含任何研究结果。可继续。今后需要工具说明时，直接读 ENVIRONMENT 点名的 README [C10]，不必检索。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\SUPPLEMENT_02_CL812_RESUME_AND_CONNECTION_SCOPE.md | 50b716fa26925d3640157becf86042eecca14f6a0d2e85c28a76e15da06db3b9
C03 | sha | T5\cl149_seed2_usability_gate\s_a1.sh | 5d711d65ec00a50edaedd5646b45b4c4f6fc40ecfe918775b38dadcd00cc64a0
C04 | output | T5\cl149_seed2_usability_gate\s_a1.sh | regex --matched-sha256 fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d | exactly 1
C05 | output | T5\cl149_seed2_usability_gate\s_a1.sh | regex --eligibility \$G/eligibility_v1_0_1\.py | exactly 1
C06 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 33 | contains "EGO_SCORER_SHA = '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'"
C07 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 34 | contains "REF_PRED_SHA = 'c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb'"
C08 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 48 | contains "checks ELIG_SHA itself"
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 13 | contains "评估使用同一 2,915 个 dev 锚点"
C10 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 24 | contains "Reviewer tools v5"
C11 | exec | T5\cl149_seed2_usability_gate\cl149_gate.py | 3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8
```
