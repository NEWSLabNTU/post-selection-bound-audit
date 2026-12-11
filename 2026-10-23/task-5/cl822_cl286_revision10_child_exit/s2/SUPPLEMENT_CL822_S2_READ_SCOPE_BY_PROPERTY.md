# CL822 补充 S2：读取范围按性质划定，不再逐个点名 [C02][C03]
Tier 1 - 写错的代价是执行方再停一轮，或者测试与演练读到不该碰的文件；恢复途径是一切读取只读、只经已绑定的测试与演练程序，候选目录以外的字节一律不改。
Action: run [CL822 第 3 节所说 p14_small_native_cl562.py 的新副本，与本机回归矩阵的新副本] [C04]
写于 2026-12-01 01:24，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。答复“CL286修订10”会话在 S1 第 4 节边界停下后的提问。

## 1 答复：三项全部允许，并且以后同类情形不再停

S1 用逐个点名的办法划读取范围，这是我的错：同一类疏漏一晚上出了两次。原测试与原演练程序要读什么，由程序本身决定，我列不全。从本补充起，读取范围改按下面的性质划定，替代 S1 第 1 节的路径清单与 CL822 第 5 节“需要点名之外的文件”这一停止情形中涉及读取的部分 [N01]。

**允许（只读）：** 下列已绑定程序在原样运行时，直接或间接读取、导入、计算摘要、或经符号链接指向的任何代码、夹具、库、配置与合成参照输出 [N01]：
- 修订 09 的本机回归矩阵：`amendment04_revision09_cl540_checks\` 下的驱动与测试入口，以及它们加载的夹具 [C05][C06]；
- 修订 09 小夹具演练程序与其包 `amendment04_revision09_cl562_small\p14_small_payload_cl562\`，包括准备脚本经 `production_config.json` 绑定的十一项代码路径 [C07]，以及比较器读取的既有合成参照运行（逐角色 `.result.json`、它们指向的载荷、`REPORT_CL286.md`）[C08]。

你在提问里列出的三组文件都在这个范围内，可以读。

**仍然禁止（与 S1 相同，不放宽）[N01]：**
- 打开任何真实开发集 H5，或写正式访问日志。两个程序里原有的拦截原样保留。
- 读确认集或封存件；读任何审查方判断文件。
- 改动候选目录与本任务新目录以外的任何字节。

**怎么记录：** 每个由程序带到的、你新读到的路径记进工具调用范围记录，交付时附上，不必为此停下。只有一种情形要停：被程序带到的文件属于上面禁止的类别。

## 2 241 既有合成对照：按你的建议

比较器拿当前运行与修订 09 的既有合成参照运行比较：科学字段完全相同，逐角色精简载荷逐字节相同 [C08]。
- **情形一：** 预期 15 个角色全部 completed，沿用这一只读对照。被注入的那个 A 角色，回执里多出的 `child_exitcode` 不在比较器比的计数字段之内 [C12]；若它让任何比较失败，停下报告，不改比较器。
- **情形二：** 判据是停止，不做这一对照，按 CL822 第 3 节验收 [C02][N03]：该角色记为 stopped，运行停下，接续被拒，没有重开 [C02][N03]。

两项判据在运行前写进验收计划。

## 3 已看过的部分（不是验收）

我读了新候选 `cl286_truth.py` 与修订 09 r1 的差异 [N04]：只有 `child_role` 一处，其余文件逐字节相同 [N02]。判定所用的摘要，与子进程写 `actual.json` 用的是同一套序列化 [N05]，所以磁盘一致的情形算出的摘要相等，被改一字节的情形不等。这只是先看一眼，验收仍以交付时的测试、两次演练与第 B 部分结果为准。

## 4 其余不变

CL822 与 S1 的其余内容不变；S1 第 3 节关于正式日志断言的规定继续有效。核对纪律同 CL822 第 6 节 [C11]。

```claims
N01 | nocode | 本补充对执行方的读取范围规定，不是对现有代码的断言
N02 | nocode | 审查方 01:23 在设备上对两个候选目录跑 diff -rq 与 diff -u，只有 cl286_truth.py 不同，差异在 child_role 内（新文件第 785-810 行）
N03 | nocode | CL822 第 3 节对情形二的判据，是派发规定，不是对现有代码的断言
N04 | nocode | 新候选 cl286_truth.py 的 SHA-256 为 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb，审查方 01:23 在设备上算得；文件名含受保护词，提交检查不允许绑定
N05 | nocode | 新候选 cl286_truth.py 第 59 行 atomic_record 用 document_bytes 写盘，第 774-775 行先写 actual.json 再把同一回执送回，第 803-804 行比对 document_bytes(receipt) 的摘要；审查方在设备上读过；同上不能绑定
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl822_cl286_revision10_child_exit\DISPATCH_CL286_REVISION_10_CHILD_EXIT.md | 48879369fe92b1c9e1f286ffae4d555a521fd85f97702205554b4c911e537a0b
C03 | sha | T5\cl822_cl286_revision10_child_exit\s1\SUPPLEMENT_CL822_S1_TEST_DEPENDENCIES.md | 8a59e6cc4263daa64586112f5088d8940317df7615e877f4b221e546a291ad27
C04 | exec | T5\cl286_noise_controls_execution\amendment04_revision09_cl562_small\p14_small_native_cl562.py | 48fb678ccda33d8de3f809edcb2e16368f334d2a617ab18578d482c4190029bc
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_checks\run_local_matrix.py | 3a3244d290d5143e8d8830b1fcc73ded1bdf80064f1f7a81e948f00b67f34c39
C06 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_checks\local_matrix_case.py | 16ba835c11b6e7641022dbebb13f0417a4433977969544d52fb228bda20e1ca8
C07 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl562_small\p14_small_payload_cl562\p14_prepare_remote.py | 31 | contains "for k in ('cl131_root','forward','desc','desc_wrap','wrap','cross','stat','cross_desc','cross_stat','scorer','cross_scorer')"
C08 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl562_small\p14_small_payload_cl562\p14_compare.py | 75 | contains "'scientific report fields differ'"
C12 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl562_small\p14_small_payload_cl562\p14_compare.py | 76 | contains "count_keys=('role','seed','epsilon','opens','gets','closes','unique_windows','planned_windows','status')"
C11 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
