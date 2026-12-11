# CL999F 正式套用交回：尝试 a1 为登记的封存，退出 0，合并位 1，决策覆盖 4817/4817；之后没有再起尝试 [C42][C45][C46][C47]

Tier 3 - 判错的代价是把登记的封存报错，或在封存之后又起尝试；恢复途径：本件只读 PUBLIC.json 三项、退出码文件、封存根的摘要与轨迹片段计数，封存根里其余文件没有打开，可按本报告的摘要逐个复核。[N01]
Action: none
写于 2026-12-08 16:31，会话「留出套用连接」。派发 [C01]，回执 [C02]，统筹把关 [C03]。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- 启动前核对：派发第 1 节列的各项都相符 [C08][C09][C10][C11][C13][C14][C15][C16][C17]。第一次核对打印 FAIL，原因是我自己加的一项检查用错了文件名，不是绑定物不符；第 5 节写明。[N01]
- 只起了一次尝试 a1。它是登记的封存：`seal_manifest.json` 与 `PUBLIC.json` 都在，退出状态 0 [C98][C99][C45]。按派发第 2 节，退出 0 即完成 [C61]，封存之后没有再起尝试 [C62]。[N01]
- 运行 60 分 49 秒，长于 WALK 估计的约 37 分钟 [C63]。中途读到进程一直在推进 [C39][C40]。[N01]

## 1 启动前核对（尝试 a1，只读）

| 项 | 结果 | 证据 |
|---|---|---|
| 驱动摘要等于 93d83f37（由我核对） | MATCH | [C08][C04] |
| 其余 34 个代码文件对 r3 内嵌摘要表 | MATCH | [C09] |
| 代码根文件数 35 | MATCH | [C10] |
| 配置摘要等于 8f09ae6d | MATCH | [C11][C05] |
| 配置旁的摘要文件（自加项） | MATCH | [C12] |
| 新私有根 `W/private_ho7b_a1` 不存在 | PASS | [C13] |
| 私有根不在 `W/inputs` 之内 | PASS | [C14] |
| 退出码文件 `W/run_a1.exit` 不存在 | PASS | [C15] |
| 拒读探针在且可读（读到 /dev/null，不打印） | PASS | [C16] |
| 总判 | PRECHECK PASS | [C17] |

- 核对脚本 [C07]。241 时钟 2026-12-08 15:08:18 +0800 [C18]，PC 时钟 15:08:17 [C19]。[N01]
- 可用空间：/home 剩 2030838564 KB，约 1.9 TB [C21]。内存：总 125 GiB，可用 78 GiB [C22]。[N01]
- GPU：GPU0 在用 15223 MiB，利用率 100 %，是别人的进程 [C20]。我只看了，没有碰；本次只用 CPU，`CUDA_VISIBLE_DEVICES` 为空 [C27]。[N01]

## 2 尝试 a1

| 项 | 值 | 证据 |
|---|---|---|
| 私有根 | `W/private_ho7b_a1`，0700，下设 `runtime/` 也是 0700 | [C30][C31] |
| 进程号 | 包装进程 2387560，strace 2387574，驱动 2387596 | [C28][C32][C33] |
| 开始（241 时钟） | 2026-12-08 15:08:28 +0800 | [C26] |
| 开始（PC 时钟） | 启动调用发出于 15:08:27 | [C29] |
| 结束（241 时钟） | 2026-12-08 16:09:17 +0800（退出码文件的修改时刻） | [C43] |
| 结束（PC 时钟） | 约 16:09:16，按钟差折算，未直接观测 | [C19][C18][C64][C65] |
| 退出码文件内容 | 0 | [C42] |
| 退出状态（PUBLIC.json） | 0 | [C45] |
| apply_error.txt | 不存在 | [C44] |

- 启动脚本 [C27]：`TMPDIR` 与 `HOME` 指向 `runtime/`，在 strace 下运行，轨迹写进私有根；进程用 setsid 脱离，三个标准流都接 /dev/null。[N01]
- 启动后读了一次，进程在跑，退出码文件不存在 [C34]。约 40 分钟后又读一次，仍在跑 [C35][C36]。16:04 再读，仍在跑 [C37][C38]。[N01]
- 进度读数：16:04:38 驱动累计 CPU 7 分 03 秒，状态 D [C39]；35 秒后累计 7 分 06 秒，状态 R [C40]。同一间隔里轨迹从 33372458 字节增到 33528624 字节 [C66][C67]。[N01]
- 16:25:29 读到进程已不在，退出码文件已在 [C41][C68]，随后做结束读取 [C42]。[N01]
- 钟差：两次调用里 PC 发出时刻都比 241 时钟早 1 秒，含连接耗时 [C19][C18][C64][C65]。PC 侧结束时刻按这 1 秒折算。[N01]

## 3 PUBLIC.json 三项

- 退出状态 0，合并位 1 [C45]。[N01]
- 决策覆盖：期望行数 4817，实得行数 4817，缺 0，多 0，期望重复 0，实得重复 0 [C46][C47]。[N01]
- 除这三项外，没有读私有根里的其他内容。[N01]

## 4 登记封存根的摘要清单

- `seal_manifest.json`：摘要 52671643…4b737daf，910 字节 [C48]。[N01]
- 私有根里全部 13 个文件。下表是相对路径、摘要和字节数，只算了摘要，没有打开这些文件 [C49]。[N01]
- 表中摘要只列首尾。完整的 64 位值在原始记录 `records\ssh_6495_stdout.txt` 第 15 行与第 17 到 29 行，每行都由证据列的行断言逐字绑定。这些文件在 241 上，本机不能直接算摘要。表行由 `tools\digest_rows_01.py` 从该记录生成 [C100]。[N01]

| 文件 | 摘要 | 字节 | 证据 |
|---|---|---|---|
| `PUBLIC.json` | 3d3ca7b5…a6fd6f33 | 171 | [C50] |
| `common.npz` | 93dc1242…4bd3d5c5 | 993141 | [C51] |
| `displacement/20261006.json` | 5e5f0d0b…a92ca73d | 1926314 | [C52] |
| `displacement/20261007.json` | ed9b9d81…2777daa0 | 1698690 | [C53] |
| `displacement/20261008.json` | cf75ea09…15499769 | 1923369 | [C54] |
| `displacement/sha256.json` | 84b22d6c…c2967b57 | 251 | [C55] |
| `driver_evidence.json` | cb47630c…7d990628 | 1901277 | [C56] |
| `package.json` | 483e4298…3b812617 | 595 | [C57] |
| `read.trace` | 294503ae…caf9cee8 | 34922664 | [C58] |
| `seal_manifest.json` | 52671643…4b737daf | 910 | [C59] |
| `system_20261006.npz` | 34160f81…ba6aa4f4 | 41034794 | [C60] |
| `system_20261007.npz` | 23fbfa50…2e4e2192 | 35590204 | [C69] |
| `system_20261008.npz` | a3bac460…52945371 | 41292947 | [C70] |

- 没有作废的根，所以清单里只有这一个根。[N01]

## 5 读取轨迹的禁用片段计数

- 片段表就是驱动的禁用片段表，原样照用 [C96][C97]。工具只打印计数，不打印路径 [C71]，送到 241 的是同一份 [C72]。[N01]
- 轨迹共 162602 行，都是打开调用：成功 161580 次，失败 1022 次 [C73]。[N01]

| 片段 | 成功 | 失败 | 证据 |
|---|---|---|---|
| `.h5` | 0 | 0 | [C74] |
| `truth` | 0 | 0 | [C75] |
| `unlock` | 0 | 0 | [C76] |
| `label` | 3 | 1 | [C77] |
| `sealed` | 0 | 0 | [C78] |
| `confirmation` | 0 | 0 | [C79] |
| `judgement` | 0 | 0 | [C80] |
| `scenario` | 2 | 2 | [C81] |
| `real_fit` | 0 | 0 | [C82] |
| `cl149_seed2_usability_gate` | 0 | 0 | [C83] |
| `真值` | 0 | 0 | [C84] |
| `封存` | 0 | 0 | [C85] |

- `label` 与 `scenario` 有命中。按派发，工具不打印路径，所以我没有查是哪些文件，计数如实列出。[N01]
- 作为对照：补充 01 的演练里，`scenario` 命中过 scenarionet 的两个文件 [C86]，`label` 命中过 `prelabel.py` [C87]。本次的命中是否也是这些，没有核实，由「留出线7b」裁定是否需要看。[N01]

## 6 偏离与说明

- **启动前核对第一次打印 FAIL。** 我在派发各项之外加了一项：核对配置旁的摘要文件。第一版生成器 [C25] 把文件名写成了 `config_ho7b_real.json.sha256` [C88]。241 上补充 04 放的文件名是 `W/inputs/config_ho7b_real.sha256` [C89]。文件不存在，这一项打印 MISMATCH，总判为 FAIL [C23][C24]。[N01]
- 同一次核对里，派发列的各项都相符：驱动、34 个代码文件、文件数、配置摘要、私有根、退出码文件、探针 [C90][C95]。[N01]
- 我按自己工具缺陷的处理办法改了文件名：生成器存为新文件 `make_f_scripts_02.py` [C91]，它写出新的核对脚本 [C07]。比较本身没有放宽，只改了路径 [C92]。重跑后这一项 MATCH，总判 PASS [C12][C17]。旧脚本与第一次的记录都留档 [C06]。是否算派发第 4 节的“启动前核对不符”，请裁定；我判断它不是绑定物的不符，所以继续启动了。[N01]
- **多读了几次进度。** 派发写的是启动后读一次、约 40 分钟后再读一次 [C63]。40 分钟时进程仍在跑，我又读了三次：16:04 一次状态 [C37]，以及两次进度读数 [C39][C40]。进度脚本只看进程号、累计 CPU、轨迹字节数和退出码文件在不在，没有打开私有根里的文件 [C93]。[N01]
- **运行时长。** 60 分 49 秒，比 WALK 按窗数比例估的约 37 分钟长 [C63]。进度读数显示驱动多在等磁盘读取（状态 D），平均 CPU 12.5 % [C39]。运行设了最低优先级（nice 19、ionice 7）[C27]，GPU0 上有别人的任务。[N01]
- **241 上的写入。** 只有派发准许的两处：私有根 `W/private_ho7b_a1` 与 `W/run_a1.exit` [C27]。没有往 `W/probe_supp04` 或别处放工具，片段计数与报错分帧的工具都用 heredoc 内联送去，并打印了摘要 [C72]。[N01]
- **本机误操作一次。** 写报告时我在本机又误起了一个空的 `python -` 输入，什么也没执行就结束了。这发生在运行结束之后，与 241 无关。[N01]
- **提交检查第一次被拒。** 原因是第 4 节表里写了完整的 64 位摘要，而这些文件在 241 上，本机无法绑定。本稿改为只列首尾，完整值由记录的行断言绑定；检查没有改。摘要清单也换成第二版，加入了生成表行的工具。[N01]
- 没有连 243，没有动别人的进程，没有打开名字含禁用词的路径，也没有打开 `W/transfer/list_ho7b.csv`。[N01]

## 7 交回清单

- 本目录 `exec_glue\cl999f`：脚本在 `launch`，工具在 `tools`，241 原始记录副本在 `records`（#6486 到 #6495），摘要清单 [C06]。[N01]
- 交回后我停下。下一步归「留出线7b」：封存清单摘要随下次推送加时间戳，再写留出接标签的 WALK [C94]。[N01]

SUPERSEDED-OK make_f_scripts.py 第一版生成器，核对脚本里的摘要文件名写错，由第二版取代
SUPERSEDED-OK f_00_precheck_a1_241.sh 第一版核对脚本，留档，由第二版核对脚本取代
SUPERSEDED-OK SHA256SUMS_CL999F.txt 第一版摘要清单，缺生成表行的工具，由第二版取代

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999F_APPLY_FORMAL_RUN.md | 008e5ccf17967154926cc977f37cce9de02ae188baecaba466f2894bac50765f
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999F_APPLY_FORMAL_RUN_4.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\GATE_CL999F_APPLY_FORMAL_20261208.md | db2212e3b83ab18f671ec79927397107c3ff1f052a092c8866bca25954307a37
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\config\config_ho7b_real.json | 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\SHA256SUMS_CL999F_02.txt | 3bb9380f95c54cb46859243f9c5168472dbb9c82a118bdce0e66acc718f5defb
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_00_precheck_a1_241_r2.sh | 6365187e8074783e939bedc9b068d924df80886453bc11176915cf7b7bee3960
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 8 | contains "driver 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824 MATCH"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 9 | contains "34 code files MATCH"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 10 | contains "code root files 35 MATCH"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 11 | contains "config 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6 MATCH"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 12 | contains "config .sha256 file MATCH"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 13 | contains "private root a1 absent: PASS"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 14 | contains "private root outside W/inputs: PASS"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 15 | contains "exit file absent: PASS"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 16 | contains "denied probe present and readable: PASS"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 19 | contains "PRECHECK PASS"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 1 | contains "241 clock: 2026-12-08 15:08:18 +0800"
C19 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_meta.json | regex .start.: .2026-12-08T15:08:17 | exactly 1
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 3 | contains "0, 15223 MiB, 100 %"
C21 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | 7 | contains "2030838564"
C22 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6487_stdout.txt | regex ^Mem: +125 +42 +1 +2 +81 +78$ | exactly 1
C23 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6486_stdout.txt | 12 | contains "config .sha256 file MISMATCH"
C24 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6486_stdout.txt | 19 | contains "PRECHECK FAIL"
C25 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\make_f_scripts.py | 79817e3c3f24f514f040ac0f2ee0288abd83755cddb5e1af5cf81d7d414fa433
C26 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6488_stdout.txt | 8 | contains "start (241 clock): 2026-12-08 15:08:28 +0800"
C27 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_01_start_a1_241.sh | f2f498ef28c259f9cdb53654a841c10b28cec0a8d218cdb0043ddebc479973ce
C28 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6488_stdout.txt | 9 | contains "wrapper pid 2387560"
C29 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6488_meta.json | regex .start.: .2026-12-08T15:08:27 | exactly 1
C30 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6488_stdout.txt | 13 | contains "drwx------ 4096 ."
C31 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6488_stdout.txt | 16 | contains "drwx------ 4096 runtime"
C32 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6488_stdout.txt | regex ^2387574 strace -f -qq -yy -e trace=open,openat,openat2 -o /home/thsxw/cl999_ho7b_decision/private_ho7b_a1/read.trace | exactly 1
C33 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6488_stdout.txt | regex ^2387596 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/cl999_ho7b_decision/code_r3/apply_heldout_r3.py | exactly 1
C34 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6489_stdout.txt | 11 | contains "exit file absent"
C35 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6490_stdout.txt | 1 | contains "241 clock: 2026-12-08 15:49:01 +0800"
C36 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6490_stdout.txt | 11 | contains "exit file absent"
C37 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6491_stdout.txt | 1 | contains "241 clock: 2026-12-08 16:04:17 +0800"
C38 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6491_stdout.txt | 11 | contains "exit file absent"
C39 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6492_stdout.txt | 11 | contains "56:10 00:07:03 DNl  12.5"
C40 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6493_stdout.txt | 11 | contains "56:45 00:07:06 RNl  12.5"
C41 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6494_stdout.txt | 9 | contains "no such pid"
C42 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 8 | contains "exit file content: 0"
C43 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 9 | contains "exit file mtime (end): 2026-12-08 16:09:17.942270368 +0800"
C44 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 13 | contains "apply_error.txt: absent"
C45 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex ^PUBLIC.json: .*.exit_status.:0,.merged_bit.:1.$ | exactly 1
C46 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex .expected_duplicates.:0,.expected_rows.:4817,.missing.:0, | exactly 1
C47 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex .observed_duplicates.:0,.observed_rows.:4817,.unexpected.:0 | exactly 1
C48 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 15 | contains "seal_manifest.json sha256 5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf bytes 910"
C49 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex ^[0-9a-f]{64} [0-9]+ \./ | exactly 13
C50 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 17 | contains "3d3ca7b52ce417ad2e765f8de4f628ec2f9badd328792d575a480ef8a6fd6f33 171 ./PUBLIC.json"
C51 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 18 | contains "93dc1242a7d71c2ac297b2b69c8217935588bae05a0601248d83fed74bd3d5c5 993141 ./common.npz"
C52 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 19 | contains "5e5f0d0be1e1c9be53b68d6c45eb2e699650e8ae25c7a695d96efdd8a92ca73d 1926314 ./displacement/20261006.json"
C53 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 20 | contains "ed9b9d81048e67837b378d7f62e45b6b433c7daca928b0f01f2e40622777daa0 1698690 ./displacement/20261007.json"
C54 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 21 | contains "cf75ea0977876e8a59ef7c64f5f64fb298405b829532d723fc8be74215499769 1923369 ./displacement/20261008.json"
C55 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 22 | contains "84b22d6c9e4d53d762422148ecf1ef9a1464c33c18c6975b35b9f746c2967b57 251 ./displacement/sha256.json"
C56 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 23 | contains "cb47630c0880d72b7f7f19506307f0596ebd83c8a93529fb532828e07d990628 1901277 ./driver_evidence.json"
C57 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 24 | contains "483e4298a7b437c37a96463562cc533f9717a1708f1cb96f31b4270d3b812617 595 ./package.json"
C58 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 25 | contains "294503ae8af95df8b0b885f4b1e38e3dd6c3a7ed16466f58d8db9db9caf9cee8 34922664 ./read.trace"
C59 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 26 | contains "5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf 910 ./seal_manifest.json"
C60 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 27 | contains "34160f818b122497e5f31ebb78d0cfeb52e8a4a27b5e413dc3a246eeba6aa4f4 41034794 ./system_20261006.npz"
C61 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999F_APPLY_FORMAL_RUN.md | 34 | contains "退出 0：完成"
C62 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999F_APPLY_FORMAL_RUN.md | 35 | contains "登记的封存之后，不再起任何尝试"
C63 | line | T5\cl999_heldout_protected_build_prep\WALK_CL999_APPLY_FORMAL_20261208.md | 38 | contains "留出 4817 窗按窗数比例估约 37 分钟"
C64 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_meta.json | regex .start.: .2026-12-08T16:25:37 | exactly 1
C65 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 1 | contains "241 clock: 2026-12-08 16:25:38 +0800"
C66 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6492_stdout.txt | 12 | contains "trace bytes: 33372458"
C67 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6493_stdout.txt | 12 | contains "trace bytes: 33528624"
C68 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6494_stdout.txt | 12 | contains "exit file present"
C69 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 28 | contains "23fbfa501423c78bc58108b93275b650595eeb32a05b450246bce6642e4e2192 35590204 ./system_20261007.npz"
C70 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 29 | contains "a3bac4602b3db08afe72ded8ba1c34a6657e9f7b53b5cee423e87a9652945371 41292947 ./system_20261008.npz"
C71 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\trace_tokens_01.py | ff8d9459ff3349e87bf808cbf98c3abdc159a3e30e43e1e43d2d89a77bea0786
C72 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 31 | contains "tool trace_tokens_01.py sha256 ff8d9459ff3349e87bf808cbf98c3abdc159a3e30e43e1e43d2d89a77bea0786"
C73 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 32 | contains "trace lines 162602, open calls 162602, succeeded 161580, failed 1022"
C74 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 33 | contains "fragment '.h5': succeeded 0, failed 0"
C75 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 34 | contains "fragment 'truth': succeeded 0, failed 0"
C76 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 35 | contains "fragment 'unlock': succeeded 0, failed 0"
C77 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 36 | contains "fragment 'label': succeeded 3, failed 1"
C78 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 37 | contains "fragment 'sealed': succeeded 0, failed 0"
C79 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 38 | contains "fragment 'confirmation': succeeded 0, failed 0"
C80 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 39 | contains "fragment 'judgement': succeeded 0, failed 0"
C81 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 40 | contains "fragment 'scenario': succeeded 2, failed 2"
C82 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 41 | contains "fragment 'real_fit': succeeded 0, failed 0"
C83 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 42 | contains "fragment 'cl149_seed2_usability_gate': succeeded 0, failed 0"
C84 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 43 | contains "fragment '真值': succeeded 0, failed 0"
C85 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 44 | contains "fragment '封存': succeeded 0, failed 0"
C86 | line | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A_SUPP01.md | 65 | contains "scenarionet 的两个文件"
C87 | line | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A_SUPP01.md | 89 | contains "自查片段 `label` 命中 `prelabel.py`"
C88 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\make_f_scripts.py | 69 | contains "cat {CONFIG}.sha256"
C89 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\launch\s4_22_p3_p4_241.sh | 13 | contains "inputs/config_ho7b_real.sha256)"
C90 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6486_stdout.txt | regex [^S]MATCH$ | exactly 4
C91 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\make_f_scripts_02.py | 4cd4a2ee1b979e6175edc72125dcfd5ac95b20ae452aff5c7367d625254d47a0
C92 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\make_f_scripts_02.py | 73 | contains "cat {W}/inputs/config_ho7b_real.sha256)"
C100 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\digest_rows_01.py | 0b0f87f1cbea5016e1b6cbdf913c02244356d8fc9ce3441898841be1ec54e9bd
C95 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6486_stdout.txt | regex : PASS$ | exactly 6
C96 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 138 | contains "FORBIDDEN_INPUT_TOKENS = ('.h5', 'truth', 'unlock', 'label', 'sealed', 'confirmation', 'judgement', 'scenario',"
C97 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 139 | contains "'real_fit', 'cl149_seed2_usability_gate', '真值', '封存')"
C98 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 11 | contains "seal_manifest.json: present"
C99 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 12 | contains "PUBLIC.json: present"
C93 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_02b_progress_a1_241.sh | 5ad71e8115c0176e1d7d45cdc514557dfd5e8e796ce2a5669e16f854d1ade83f
C94 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999F_APPLY_FORMAL_RUN.md | 42 | contains "封存清单摘要随下次推送加时间戳"
N01 | nocode | pre-launch check, attempt a1 record, PUBLIC.json fields, seal root digest list, trace fragment counts, deviations and hand-back for CL999F
```
