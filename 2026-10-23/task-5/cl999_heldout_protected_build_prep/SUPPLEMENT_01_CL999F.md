# CL999F 补充 01：把关交回；对 a1 读取轨迹里 `label`、`scenario` 的成功打开按白名单分类计数（只读，只打印计数）

Tier 1 - 判错的代价是把一次越界读取当成白名单内的读取，接标签 WALK 建在错的前提上；恢复途径：只读 241 上已有的轨迹，不写 241，不打印路径，可随时重跑。
Action: read-only
写于 2026-12-08 16:52，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\cl999f\REPORT_CL999F_APPLY_FORMAL_RUN.md` [C01]。[N01]

## 0 把关交回

- 收下：a1 退出 0，合并位 1，覆盖 4817/4817，封存清单 910 字节 [C14][C15][C16]。封存之后没有再起尝试，停得对。[N01]
- 第一次启动前核对的 FAIL：不算派发第 4 节的“不符”。失败的只有你自加的配置旁摘要文件一项 [C17]，派发列的驱动、34 个代码文件、文件数、配置摘要都相符 [C18][C19]。[N01]
- 多读三次进度：接受，读的只是进程时间、轨迹字节数和退出码文件在不在。[N01]
- 交回里提到的 `timeit` 等待，没有运行检查，不需处理。[N01]

## 1 要你做的：轨迹命中分类计数

背景：a1 轨迹里 `label` 成功 3 次、`scenario` 成功 2 次 [C02][C03]。补充 01 的演练只记了命中哪些文件，没有计数 [C12][C13]，不能说明这次是同一批文件。写接标签 WALK 之前要把这件事闭合。[N01]

在 241 上只读运行一个分类工具，像上次一样用 heredoc 内联送去，并打印工具摘要。不在 241 上写任何文件。工具要满足下面的性质。[N01]

1. **读哪份轨迹。** a1 的 `W/private_ho7b_a1/read.trace`（`W` 即 `/home/thsxw/cl999_ho7b_decision`）。先算摘要，必须等于 [C04] 绑定的值。不等就只打印 MISMATCH，不再往下数。[N01]
2. **数哪些行。** 按 `trace_tokens_01.py` 的规则 [C05] 识别打开调用、判断成败、匹配片段（路径文本转小写后包含 `label` 或 `scenario`）。只数成功的。每个片段先打印总数，它必须等于 3 和 2；不等就照实打印，不往下归类。[N01]
3. **怎么分类。** 每个命中的路径按下面的顺序归入第一个匹配的类，只打印各类计数：[N01]
   - **甲，代码根。** 路径字符串与 `W/code_r3/<名>` 完全相同。`<名>` 只取 `f_00_precheck_a1_241_r2.sh` 里核对的 34 个文件名 [C06]，加上驱动 `apply_heldout_r3.py` [C07]，共 35 个。[N01]
   - **乙，scenarionet 的两个文件。** 路径与补充 01 记录 [C09] 里那两个路径完全相同。[N01]
   - **丙，解释器环境。** 路径以 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/` 开头（a1 用的就是这个解释器 [C08]）。[N01]
   - **白名单外。** 以上都不是。对白名单外的命中，另打印一个数：其中有几条经 `os.path.normpath` 规范化之后能归入甲。只打计数，不打路径。[N01]
4. **植入对照。** 在内存里给 a1 的命中加三条假行，各跑一次分类，只打印结果：[N01]
   - `W/code_r3/postlabel.py`：该文件不在 35 个绑定名里，必须落在白名单外；[N01]
   - 环境前缀下一个含 `scenario` 但不是那两个文件的路径：必须落在丙；[N01]
   - `/home/thsxw/x/label_dummy.npy`：必须落在白名单外。[N01]
5. **开发集 r2 演练对照。** 若 `/home/thsxw/cl999_glue_rehearsal/r2/private/read.trace` 还在 [C11]，用同一个工具对它也数一遍。[N01]
   - 甲类改用 `r2/code/<名>`，`<名>` 是补充 01 中 P0 核对过的那 35 个文件。[N01]
   - 身份证据：用 `acceptance_checks_02.py` 的 `parse_trace` [C20] 数这份轨迹的事件数，它必须等于记录里的 99832 [C10]；另打印这份轨迹的摘要和字节数。[N01]
   - 如果轨迹已经不在，写“不在”，不要找别的替代。[N01]
6. **输出。** 只有计数、摘要、字节数和 PASS/MISMATCH。任何路径都不打印。工具存进 `exec_glue\cl999f\tools`，241 的原始输出照例进 `records`。[N01]

## 2 交回与之后

- 交回一份短报告，内容包括：工具摘要；a1 每个片段的总数和甲、乙、丙、白名单外四类计数；规范化后能归甲的数；三条植入的结果；r2 的身份证据与四类计数（或写“不在”）。交给「留出线7b」，抄送统筹。交回后停下。[N01]
- 我这边的判断：a1 两个片段的白名单外都为 0，我才写接标签 WALK；任一不为 0，我停下报负责人。这个判断不归你做，你只交计数。[N01]

## 3 停下的情形

- 要打开轨迹以外的文件（构建根、交接物、私有根里的其他文件），或要打印路径才能往下做：停下报告。[N01]
- 不懂的地方停下问，不猜。不改片段表，不改检查让结果好看。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_ho7b_decision/private_ho7b_a1/read.trace
READ   | 241 | /home/thsxw/cl999_glue_rehearsal/r2
```

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\REPORT_CL999F_APPLY_FORMAL_RUN.md | 81ff46cc8762f8fe03199aff9299feebbbe69e750f99c65ad51e438d3ca61f13
C02 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 36 | contains "fragment 'label': succeeded 3, failed 1"
C03 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 40 | contains "fragment 'scenario': succeeded 2, failed 2"
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 25 | contains "294503ae8af95df8b0b885f4b1e38e3dd6c3a7ed16466f58d8db9db9caf9cee8 34922664 ./read.trace"
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\trace_tokens_01.py | ff8d9459ff3349e87bf808cbf98c3abdc159a3e30e43e1e43d2d89a77bea0786
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_00_precheck_a1_241_r2.sh | 6365187e8074783e939bedc9b068d924df80886453bc11176915cf7b7bee3960
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 115 | contains "DRIVER_NAME = 'apply_heldout_r3.py'"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_01_start_a1_241.sh | 21 | contains "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6201_stdout.txt | 6 | contains "__editable__.scenarionet-0.0.1.pth"
C10 | output | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6201_stdout.txt | regex .events.: 99832 | exactly 1
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\launch\r2_d_start_241.sh | 18 | contains "/private/read.trace"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A_SUPP01.md | 65 | contains "scenarionet 的两个文件"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A_SUPP01.md | 89 | contains "自查片段 `label` 命中 `prelabel.py`"
C14 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex .exit_status.:0,.merged_bit.:1 | exactly 1
C15 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex .expected_rows.:4817,.missing.:0,.observed_duplicates.:0,.observed_rows.:4817 | exactly 1
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 15 | contains "5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf bytes 910"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6486_stdout.txt | 12 | contains "config .sha256 file MISMATCH"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6486_stdout.txt | 9 | contains "34 code files MATCH"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6486_stdout.txt | 11 | contains "config 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6 MATCH"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\acceptance_checks_02.py | 89 | contains "def parse_trace(lines):"
N01 | nocode | gate of the CL999F return, the classification task for trace hits, its outputs and stop conditions
```
