# CL822 派发：CL286 修订 10——子进程非零退出不推翻已核实的 completed 回执；外加开访前的只读表格检查 [C02]
Tier 1 - 写错的代价是正式运行里一次已花掉的访问被记成 stopped、整条运行不能接续，或者改动越出这一处判定；恢复途径是这次只在新候选目录改、在合成真值上演练，原候选与已演练的字节不动，改后做跨家族复审。
Action: run [amendment04_revision09_cl562_small\p14_small_native_cl562.py 的新副本，见第 3 节]
写于 2026-12-01 01:10，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。依据：把关记录 CL821 对终审 M2、M3 的处置 [C02]，负责人 12-01 01:04 同意，并要求在合成真值上按真实次序演练这一分支、M3 的检查顺带核两个表头 [N01]。

**收件：** 交付了 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\N_FINAL_REPORT_20261125\p6_original_runlog\ADDENDUM_P6_ORIGINAL_RUNLOG_r2.md` 的 Codex 会话（CL286 执行方）[C03]。那个会话不在了，就由负责人新开 Codex 会话接手，会话名“CL286修订10”。

**发送条件：** 负责人发送本文件，即批准：在新目录建修订 10 候选；在本机跑测试；在 241 上用新的远端根跑一次小夹具的合成演练；在 241 上做第 B 部分的只读检查。不批准构建发行包、冻结、安装、正式预检或任何开发集访问 [N02]。 [C02][N06]

**子代理：** 可以用。代理的结论由你保存的脚本重新得出、印出观察值与判据值后才能进入交付；交付附代理工具调用的范围记录 [N03]。 [C02][N06]

## 1 这项工作支撑的论文内容

正式阶段的 15 次访问要能一次走完，且每次的访问记录与实际结果一致 [C04]。这里修的是“实际完成的访问被记成停止、整条运行因此不能接续”这一种失败。

## 2 第 A 部分：修订 10

**依据的现状（我读过，第 0 步请你核对，有矛盾就停）：** 父进程在子进程退出码非零时，把回执状态改为 stopped，不论回执是否已由子进程交回、磁盘上的 `actual.json` 是否为 completed [C05][N04]。被改成 stopped 的回执会写进访问日志；接续检查遇到已记录而未完成的角色就拒绝接续 [N05]。 [C02][N06]

**基线：** `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\`（各文件摘要见修订 09 第一阶段清单 [C06]）。**新候选目录：** 同级的 `amendment04_revision10_candidate\amendment04\`，目前不存在 [C07]；已存在就停。原候选目录一字节不改。

**范围：** 只改 `cl286_truth.py` 中 `child_role` 对“子进程退出码非零”的判定，以及为它新增的测试。其他文件、其他函数逐字节不变；若你认为非改别处不可，停下报告，不要改。 [C02][N06]

**要的性质（科学约束：访问记录与实际一致；登记计算、15 次的次序、访问次数一律不变）：**

- **性质 1（保持 completed）[C02][N06]。** 子进程已经交回回执、交回的回执为 completed，且磁盘上同一角色的 `actual.json` 与交回的回执是同一份（同一角色、种子、幅度、冻结与绑定摘要，载荷字节摘要一致），这时子进程退出码非零只作为证据记进回执（记退出码），状态保持 completed，日志里这一角色记为 completed，运行继续[C02][N06]。
- **性质 2（仍为 stopped）[C02][N06]。** 上面任一条件不成立——没有交回（读到 EOF）、交回的不是 completed、磁盘上的 `actual.json` 缺失、不是 completed、或与交回的回执摘要不符——退出码非零时照现行处理记为 stopped，不自动重开，接续照旧拒绝[C02][N06]。
- **性质 3（不回归）[C02][N06]。** 退出码为 0 的一切路径与现行行为逐字节相同的结果；修订 09 已有的测试全部照原判据通过[C02][N06]。

**必须失败的情形（写进你的验收计划，运行前记下计划摘要）：**

- 性质 1：把“交回 completed、磁盘一致、退出码 1”中的磁盘 `actual.json` 改动一个字节，结果必须变为 stopped[C02][N06]。
- 性质 2：把“磁盘 `actual.json` 摘要不符、退出码 1”中的磁盘文件恢复为一致，结果必须变为 completed[C02][N06]。
- 性质 3：任一原有测试的判据不改[C02][N06]。

## 3 第 A 部分的演练（241，合成真值，真实次序）

用修订 09 小夹具演练的那套程序（`amendment04_revision09_cl562_small\` 下的驱动 [C08] 及其包）另建副本，换成修订 10 候选，用一个没用过的远端根与本机根，在 241 上按真实次序跑：A1、A2、A3，再依次 B、C 与无标签的 CL168 交易，共 15 个角色、6 次 CL168。合成真值，不打开开发集文件，日志写在本机的副本上（与 N 的做法相同），不写正式访问日志。在测试外壳里（不在候选代码里）注入故障：

- **情形一：** 选一个 A 角色，子进程交回 completed 回执之后，以退出码 1 结束[C02][N06]。判据：该角色在日志副本里为 completed，回执带退出码；运行继续，15 个角色全部 completed，最终报告与发布记录存在[C02][N06]。
- **情形二：** 另跑一次（新根），选同一个 A 角色，子进程交回 completed、但在父进程核对之前把磁盘上的 `actual.json` 改一个字节，然后以退出码 1 结束[C02][N06]。判据：该角色记为 stopped，运行停下，接续被拒，没有重开[C02][N06]。

两个情形的判据在运行前写进验收计划 [C02]。远端只写本任务的新根；`nvidia-smi` 先跑；nice 19；不动他人进程。

## 4 第 B 部分：开访前的只读表格检查（241） [C02][N06]

从正式绑定文件（N 包内的副本 `amendment04_revision09_cl579a_n_r2c\n_payload\production_binding.json`，与正式绑定 v2 逐字节相同）[C09] 取三颗种子的 `windows` 与 `actions` 路径，先按配置里登记的摘要核对 `windows.csv` [C10]，再只读解析，逐种子报告原始输出： [C02][N06]

1. `windows.csv` 表头含 `best_swap`；`actions.csv` 表头含 `o_slot`。
2. `windows.csv` 的行数等于配置的窗数，L_w > 0 的行数等于配置的可替换窗数 [C11]；每行 scorable 为 True。
3. 每行 J_S0_mm、H_w_mm 可解析为有限浮点数；L_w、n_occ、best_swap 可解析为整数。

只读，不写 241。不打开开发集文件、访问日志、封存件。表中任一项不符：停下报告，不修正。 [C02][N06]

## 5 交付与停止

交付：新候选目录与摘要清单；相对修订 09 r1 的完整差异（范围见第 2 节）[C02][N06]；验收计划及其摘要的记录时间；本机测试与两次演练的原始输出（观察值与判据值并列）；第 B 部分的原始输出；工具调用范围记录与破坏性命令扫描。交付后停下。

停止的情形：差异越出范围；任一测试或演练与验收计划不符（保存首次原始输出，不改判据、不重跑）[C12]；第 B 部分任一项不符；需要点名之外的文件；不明白时停下来问，不要猜。

工程授权：本机启动方式、日志位置这类问题，在上面的约束内自行处理，事后记录；凡写 241 的，只限本任务的新远端根。 [C02][N06]

## 6 核对纪律

附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C12] 中 `---` 以下全文。

```claims
N01 | nocode | 负责人 12-01 01:04 的原话在对话里
N02 | nocode | 发送即批准的范围
N03 | nocode | 子代理规则，依负责人 11-23 01:24 的裁定
N04 | nocode | 审查方读了候选 cl286_truth.py 第 779–796 行；路径含受保护词，提交检查不允许绑定
N05 | nocode | 审查方读了候选 cl286_truth.py 第 318–339 行；同上
N06 | nocode | 本派发规定的性质与范围，依据 CL821 对 M2 的处置，不是对现有代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl821_cl286_gate_cl819_review\GATE_CL821_CL819_REVIEW.md | 28711e9355b7d9a1b9b6062ef0d6cff0e8713b6ee909517982834fba604884bc
C03 | sha | T5\cl286_noise_controls_execution\N_FINAL_REPORT_20261125\p6_original_runlog\ADDENDUM_P6_ORIGINAL_RUNLOG_r2.md | 95b48f197d4f9f343a3d3531200e2ee65f6adb19a9d3db3314ae68600ab9487b
C04 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "共 **3+12=15 次**"
C05 | output | T5\cl819_cl286_rev09_final_review\records\decision_evidence.txt | regex receipt\.update\(status='stopped', child_exitcode= | exactly 1
C06 | sha | T5\cl286_noise_controls_execution\SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt | 8be36fb56b6a05ce2efc29c5f7a599f14b6293e12a7d8e036ee1dbdcf327e62a
C07 | count | T5\cl286_noise_controls_execution\amendment04_revision10* | 0
C08 | exec | T5\cl286_noise_controls_execution\amendment04_revision09_cl562_small\p14_small_native_cl562.py | 48fb678ccda33d8de3f809edcb2e16368f334d2a617ab18578d482c4190029bc
C09 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\n_payload\production_binding.json | a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f
C10 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\config.json | 60 | contains "e4bf7669b3157249fbe90a094b74ea70b7799abfa2009327628d27e2d59a369a"
C11 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\config.json | 91 | contains "2915"
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
