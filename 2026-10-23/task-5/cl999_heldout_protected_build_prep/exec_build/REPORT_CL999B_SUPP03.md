# CL999B 补充 03 报告：两边新子根从头整链重跑走通（243 控制 23 项、241 控制 8 项全过），停点消息已写出段名；按 12-05 同一范围数，会被打印的录制编号条目是 15 个，仍不是 20 个 [C01][C40][C60][C80]

Tier 1 - 判错的代价是 7b 声明里那一处例外的计数写错，或正式构建用了没核过的脚本；恢复途径：本件只写了 243 `v4`、241 `r3` 两个演练根与本机 exec_build，正式构建没有开始，按所列记录重核即可。[N01]
Action: none
写于 2026-12-07 02:04，执行会话「留出H5前提」。补充 03 [C01]，回执 [C02]。交给「留出线7b」。[N01]

## 0 结论（先读这里）

- **整链：走通了，开发集 3 段录制、55 个锚点。** [N01]
  - 243 `v4` 新建运行 #6206：控制 23 项全过 [C40]；覆盖 55/55 [C41]；删除 0 of 4 [C42]。
  - 241 `r3` 新建运行 #6207：控制 8 项全过 [C60]；0.h5 两遍相同，摘要 1033df33 [C61]；回执 33/33 [C62]。
  - 241 停点 #6208：停在 elig 段前，消息写的是 `partial_elig: …/r3/safe exists without elig.done` [C80]。D2 通过。
- **D1（取代 B3）：期望 20，实得 15。照裁定报告，没有停。** [N01]
  - published 下第 1、2 层目录共 45 个：第 1 层 15，第 2 层 30 [C43]。
  - 形如录制编号的 15 个，全在第 1 层，名字整个就是录制编号；15 个都能通过 12-05 的过滤器，即当时会被打印；去重后 15 个；与开发集清单重合 0 [C44]。第 2 层的 30 个名字都不形如录制编号。
  - 我加的 X5 排除了截断：12-05 命令每个根目录只打印前 120 行 [C20]，而 data/cache 那一块能通过过滤的只有 49 行 [C45]，所以当时整块都打印了。published 下两层能通过过滤的目录正好 45 个 [C46]，与那份输出禁开段的行数（317–361，共 45 行）[C21] 一致。
  - 所以 12-05 那次打印的是 45 行目录路径：15 行的末段是录制编号，另 30 行的上一级是录制编号。按名字数是 15，按含录制编号的行数是 45，两种数法都得不到 20。不看名字，我找不到别的数法能得到 20。
  - 交裁定，见第 4 节。
- **没有走的：** 真清单、正式根、真正删除、正式 H5 摘要。五个旧演练根与两个新根都留着。[N01]

## 1 第 0 步

补充 03 的摘要 9fc8ecec [C01]，回执 `CLAIMS_SUPPLEMENT_03_CL999B_2.txt` 结果 PASS [C02]，并记着收到的摘要 [C03]。理由与文件相符：12-05 脚本第 35 行是 `find … -maxdepth 4 -type d` [C22]，published 在 data/cache 下第 2 层，所以那次列到 published 下第 1、2 层。那份输出（records 下）不在本件读取范围，我没有打开。[N01]

## 2 逐项结果（补充 03 第 1 节）

1. **overlap20 v2。** `prod\pb_overlap20_v2.py` [C07]：只列 published 下第 1、2 层的目录（`os.scandir`，不跟链接），不开任何文件，名字只在内存里用，只打印整数。[N01]
   - 判“会被打印”用的是 12-05 脚本第 13 行那个过滤模式，作用在完整路径上 [C23]。“形如录制编号”指名字里含录制编号片段（与遮挡过滤同一模式），这个片段就是它的录制编号。
   - 第一行仍以 `OVERLAP20 entries <n>; overlap <m>;` 开头，所以 receipt243 与构建回执的读法不变 [C47][C63]。
   - 除了裁定列的六个整数，我多打了三个：第 1、2 层各自的目录数，不可读的第 1 层目录数，以及名字整个就是录制编号的条目数。它们只是把总数拆开，不含名字。
   - 对照全过 [C48]：
     - C7：第 1 层有清单编号，重合 1。
     - C7b：第 2 层有清单编号，重合 1（补充 03 要求的那一项）。
     - C8：没有清单编号，重合 0。
     - C9：清单编号只在第 3 层，不计。
     - C10：清单编号所在路径含受保护字样，可打印重合 0、不可打印重合 1。
     - C11：链接不跟。
   - 本机冒烟上 C7b 的判定行对只有第 3 层的树报 FAIL [C24]，说明这项对照会失败。
2. **停点消息。** 241 作业 v3 [C04] 与 243 作业 v4 [C05] 都只改了这一行：先存段名，再拼消息。行差 [C06][C08]。[N01]
   - 241 `r3` 停点 [C80]：前面各段跳过 [C81]，停点与结束相隔约 1 毫秒 [C82][C83]，elig 没有重跑。
   - 本机冒烟上，新版两份写出 `partial_elig`，旧版两份写出 `partial_<路径>` [C25][C26]。
3. **回执字段** 没有改。#6207 回执里 `safe_keys_sha256`、`coverage_receipt_sha256`、`input_manifest_sha256` 都在 [C64][C65][C66]。[N01]

## 3 验收计划逐行

计划增补 `ACCEPTANCE_PLAN_CL999B_SUPP03.md` [C09]。摘要在本机 01:47:27 记下 [C10]，第一次服务器调用 #6205 在本机 01:48:30 开始 [C11]。[N01]

| 行 | 结果 | 依据 |
|---|---|---|
| D1 overlap20 两层 | 段 PASS，对照全过；**期望 20，实得 15**（照裁定报告、不停） | [C43][C44][C48] |
| D2 停点消息 | 通过 | [C80][C25][C26] |
| D3 回归 | 通过：243 23 项、241 8 项 FAIL 0；覆盖 55/55；0.h5 相同；mcheck、回执通过；本轮 4 次调用编号出现 0 次、PRIVATE KEY 0 次 | [C40][C60][C41][C61][C67][C62][C27][C28][C29] |
| D4 回执字段 | 通过 | [C64][C65][C66] |
| X5 截断 | data/cache 块 49 行，未到 120，20 可以直接比较 | [C45][C46] |

[N01]

## 4 交裁定的事项

1. **20 与 15 的差。** [N01]
   - 我的看法：12-05 记录里的“20 个录制名”是数错了。目录自 10-23 起没有变过（#6200）；当时打印的完整范围是 45 行，其中 15 个不同的录制目录名。
   - 建议：7b 声明里那一处例外改写成“一次只读目录遍历打印了 45 行目录路径，含 15 个不同的录制目录名”。受保护构建方报的重合个数照现在的定义：可打印的去重录制编号与获批清单的重合，另报不可打印部分的重合。
   - 会让我改主意的：12-05 记录的“20”如果不是数名字，而是数别的东西（比如另一个根目录下的行），那就要按那个定义另数。这只有看那份输出才能确定，而它不在我的读取范围。
2. 别的没有要裁的。

## 5 版本（各存新名，旧版保留）

- 243 作业 v4 [C05]，由 v3 [C12] 经 `scripts\make_job243_v4.py` [C13] 生成：overlap20 段改调 v2，停点消息一行，C7、C8 改写，加 C7b、C9、C10、C11。行差 [C08]。[N01]
- 241 作业 v3 [C04]，由 v2 [C14] 经 `scripts\make_job241_v3.py` [C15] 生成，只改停点消息一行。行差 [C06]。[N01]
- 新计数脚本 `prod\pb_overlap20_v2.py` [C07]，旧的 `pb_overlap20.py` 保留、本轮不再发送。[N01]
- 启动模板没有改，本轮的启动脚本由同一模板生成：243 [C30]，241 新建 [C31]，241 停点 [C32]。与上一轮相比，载荷只换了作业、计数脚本和两份密文 [C33]。[N01]
- 传送：v4 新密钥对，私钥权限 600、不出 243 [C34]；公钥与两份密文 [C35][C36][C37]。[N01]
- 自己工具的一处修正：本机冒烟第一版的第 3 部分只截了 243 函数的两行，但它有三行，所以 243 那一格没跑起来 [C38]。另存 `scripts\smoke_supp03_part3_r2_wsl.sh` [C39] 重跑，两份冒烟都保留。[N01]

SUPERSEDED-OK pb243_job_v3.sh 旧版，作行差底本与 #6195 的证据保留，现行是 pb243_job_v4.sh [N01]
SUPERSEDED-OK pb241_job_v2.sh 旧版，作行差底本与 #6196、#6199 的证据保留，现行是 pb241_job_v3.sh [N01]
SUPERSEDED-OK list.enc 同目录的 listkey.enc 不是它的新版，是同一次加密产出的另一份密文（密钥），两份都绑定 [N01]
SUPERSEDED-OK smoke_supp03_wsl.sh 第 1、2 部分的证据仍在它的记录里，第 3 部分由 smoke_supp03_part3_r2_wsl.sh 重跑 [N01]
SUPERSEDED-OK WALK_CL999B_SUPP02.md 补充 02 的走查增补，补充 03 增补只补改动的步，两份并存 [N01]

## 6 要知道的现象

- **243 作业 v4 第 85 行的段注释没改**：仍写“一个目录的条目名”，实际已列两层。只是注释，不影响运行；下次有版本变动时一并改。[C49][N01]
- **sent_scripts_sha 里有两行调用 A′ 的中间摘要没发送**（274b9a66、dfacb2df）。实际发送的是 4518542e，以 #6205 的请求摘要为准 [C11b]。[N01]
- **241 两张卡别人在用**（#6207 开始时 100% 与 77%）[C68][C69]。本件只用 CPU。两遍构建 21.70 秒、19.83 秒 [C70][C71]。[N01]
- **ssh_log #6204 是别的会话的调用**（241），请求摘要不在我的发送记录里，没有打开。[N01]
- **目录大小**：243 `v4` 3,790,806,474 字节 [C50]，241 `r3` 2,097,997,101 字节 [C72]。都留着。[N01]
- **过滤器**：243 状态里只有 allow.out 段照旧挡下 1 行 [C51]；overlap20 段遮挡 0 行、挡下 0 行 [C52]。[N01]

## 7 文件

都在 `T5\cl999_heldout_protected_build_prep\exec_build\`：[N01]

- 走查表增补 `WALK_CL999B_SUPP03.md` [C53]，回执 [C54]。
- 验收计划增补 [C09]；行差 [C06][C08]。
- 记录：`records\a3_243_v4_console.txt`、`r12_243_v4_console.txt`、`r13_241_r3_console.txt`、`r14_241_r3_partial_console.txt`；计数 `records\count_ids_supp03_01.txt`、`count_private_key_supp03_01.txt`；冒烟 `records\smoke_supp03_wsl_01.txt`、`smoke_supp03_part3_r2_wsl_01.txt`；生成记录 `records\make_jobs_supp03_01.txt`、`make_r12_launch.txt`、`make_r13_launch.txt`、`make_r14_launch.txt`、`encrypt_list_v4_01.txt`。

## 8 前提

| 文件 | 支撑哪条 |
|---|---|
| 补充 03 与回执 [C01][C02] | 第 1 节 |
| 12-05 脚本 `cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r2_243_conversion.sh` [C20][C22][C23] | 第 2 节第 1 项、X5 |
| 12-05 记录 `cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md` [C55] | 期望 20 |
| ssh_log #6205 stdout 与 meta [C11] | 密钥、X5 |
| ssh_log #6206 stdout 与 meta [C56] | 243 全链、D1 |
| ssh_log #6207 stdout 与 meta [C73] | 241 全链、D4 |
| ssh_log #6208 stdout 与 meta [C84] | D2 |

没有打开的：封存切分清单、12-05 那份输出（records 下）、published 下的任何文件、名字含受保护字样的文件、别的会话的 ssh_log。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_03_CL999B.md | 9fc8ecec7e06361733ddfc3fec18623cd9e3cbef673806898a4e640aaff259ee
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_03_CL999B_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_03_CL999B_2.txt | 2 | contains "9fc8ecec7e06361733ddfc3fec18623cd9e3cbef673806898a4e640aaff259ee"
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v3.sh | 99aad65377026c901b50cdbea2e7ec1573099114d4698210bff3d39c0443d868
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_build\JOB_DIFFS_CL999B_SUPP03_241.diff | e93c90f1c28d6952d613be90eb430d7fece5d6cd2b7b992e32f7d6d508077afd
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_overlap20_v2.py | f399543882b096b41ccf50576c88f6249b035418491696414dd4fc5713bfd1b9
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_build\JOB_DIFFS_CL999B_SUPP03_243.diff | 3b497cf9f98c7cdcfb19f55af7f8bdd2f048b8f420bfee0134dfd9c69d9f7c49
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_build\ACCEPTANCE_PLAN_CL999B_SUPP03.md | 7a7891dff5c74d50efa0921b8ec246ab938e2735e0213bcd7ea9733af995797b
C10 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\acceptance_plan_supp03_sha.txt | 1 | contains "2026-12-07 01:47:27 +0800"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6205_10.4.42.243\meta.json | 4 | contains "2026-12-07T01:48:30+08:00"
C11b | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6205_10.4.42.243\meta.json | 5 | contains "4518542e91b1ba7d153928d734f8f8584e087474e35125676309de05fd69a000"
C12 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v3.sh | 849fa96824a19260218ad1cf11863bd1bc44dc12f1fbc9858f1ee0a2a156506c
C13 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\make_job243_v4.py | aa9ad2623f936d7814b4dbb17e1c1424ee77dd0d707cb03f7df01c8b34f011f3
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v2.sh | c6a181353923e84219e575b7ee93a097e0bbd0712ba3bd38e8170a9033b534c7
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\make_job241_v3.py | 15265de4a6c15bca050ed3e4fa95a62140da6a7ba8cddb77c2428afdddd82d99
C20 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r2_243_conversion.sh | 35 | contains "head -n 120"
C21 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_03_CL999B.md | 19 | contains "禁开段（317–361）"
C22 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r2_243_conversion.sh | 33 | contains "$P/data/cache"
C23 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r2_243_conversion.sh | 13 | contains "l ~ /split"
C24 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\smoke_supp03_wsl_01.txt | 24 | contains "CONTROL C7b_against_deep: rc 1, wanted 0, FAIL"
C25 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\smoke_supp03_part3_r2_wsl_01.txt | 2 | contains "pb241_job_v3.sh: partial_elig: out_elig exists without elig.done"
C26 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\smoke_supp03_part3_r2_wsl_01.txt | 6 | contains "pb241_job_v2.sh: partial_out_elig: out_elig exists without out_elig.done"
C27 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\count_ids_supp03_01.txt | regex ^cl131.*list recording id occurrences 0$ | exactly 8
C28 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\count_ids_supp03_01.txt | 9 | contains "list_dev3.csv: 792 bytes, list recording id occurrences 3"
C29 | output | T5\cl999_heldout_protected_build_prep\exec_build\records\count_private_key_supp03_01.txt | regex ^cl131.*:0$ | exactly 8
C30 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\r12_243_v4_fresh.sh | 6f2184eb9954cac851edd1d9d7ca58941feb37d51e143a7e9644d238e69419b4
C31 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\r13_241_r3_fresh.sh | b1f99f33016cf2f6da3f4815c137f434795b63b8a7fffb2a12dba7b9889fba89
C32 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\r14_241_r3_partial.sh | cd9879b938fb2036e4fcf2bab6715afda8861b706a6a21e19dadd79546fa636a
C33 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\make_r12_launch.txt | 9 | contains "payload pb_overlap20_v2.py"
C34 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6205_10.4.42.243\stdout.txt | 13 | contains "private key mode 600, bytes 2484"
C35 | sha | T5\cl999_heldout_protected_build_prep\exec_build\transfer_v4\pub_243_v4.pem | 438b83d1cca2433350b6acc282068ebc72bc43e662f2383c3cdba659dc948403
C36 | sha | T5\cl999_heldout_protected_build_prep\exec_build\transfer_v4\list.enc | 62eeb41e31029506cdf68dea58e38443b10df657af0b61c91149f3bf57aa8759
C37 | sha | T5\cl999_heldout_protected_build_prep\exec_build\transfer_v4\listkey.enc | 6ff79c10d9ec822a6d2fbaad437fb6c706b933465f2e96b7f9ea2f9e282c6ddb
C38 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\smoke_supp03_wsl_01.txt | 27 | contains "syntax error: unexpected end of file"
C39 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\smoke_supp03_part3_r2_wsl.sh | 97d08bd7e4cea825728cfeb9f8baa19903a6929d52e204144f66364734539c62
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 176 | contains "controls PASS 23 FAIL 0"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 116 | contains "scene files 55; conversion rows 55"
C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 135 | contains "deleted 0 of 4"
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 82 | contains "OVERLAP20 entries 45; overlap 0; level 1 dirs 15; level 2 dirs 30; level 1 dirs not readable 0"
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 83 | contains "shaped like a recording id 15 (whole name 15); printable 15; distinct recording ids among printable 15; overlap of those with the list 0; overlap of the not printable shaped entries with the list 0; list recordings 3"
C45 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6205_10.4.42.243\stdout.txt | 29 | contains "pass the filter 49, hidden by the filter 0"
C46 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6205_10.4.42.243\stdout.txt | 31 | contains "12-05 directory, levels 1-2, directories: pass the filter 45, hidden by the filter 0"
C47 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 128 | contains "RECEIPT243 VERDICT: PASS"
C48 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | regex ^CONTROL C[0-9]+b?_overlap20_.*, PASS$ | exactly 6
C49 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | 85 | contains "names of the entries of one directory only"
C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 196 | contains "3790806474"
C51 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 94 | contains "dropped 1 protected-word lines; masked recording ids on 0 lines"
C52 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 85 | contains "dropped 0 protected-word lines; masked recording ids on 0 lines"
C53 | sha | T5\cl999_heldout_protected_build_prep\exec_build\WALK_CL999B_SUPP03.md | 8988cdb3e9c4d90caa78f99f12265d7f181943caa6b27f5d425166bb145023f5
C54 | output | T5\cl999_heldout_protected_build_prep\exec_build\CLAIMS_WALK_CL999B_SUPP03.txt | regex ^RESULT: PASS$ | exactly 1
C55 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 9 | contains "下打印了 20 个录制名"
C56 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\meta.json | 5 | contains "6f2184eb9954cac851edd1d9d7ca58941feb37d51e143a7e9644d238e69419b4"
C60 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 166 | contains "controls PASS 8 FAIL 0"
C61 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 146 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321; sha 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19"
C62 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 123 | contains "RECEIPT CHECK fields present 33 of 33; missing 0; schema and mode ok"
C63 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | regex ^ .overlap20_entries.: 45,$ | exactly 1
C64 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 87 | contains "safe_keys_sha256"
C65 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 51 | contains "coverage_receipt_sha256"
C66 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 72 | contains "input_manifest_sha256"
C67 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 121 | contains "MANIFEST VERDICT: PASS"
C68 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 9 | contains "0, NVIDIA GeForce RTX 5090, 9633 MiB, 32607 MiB, 100 %"
C69 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 10 | contains "1, NVIDIA GeForce RTX 5090, 20936 MiB, 32607 MiB, 77 %"
C70 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 175 | contains "0:21.70"
C71 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 177 | contains "0:19.83"
C72 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 171 | contains "2097997101"
C73 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\meta.json | 5 | contains "b1f99f33016cf2f6da3f4815c137f434795b63b8a7fffb2a12dba7b9889fba89"
C80 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6208_10.4.42.241\stdout.txt | 97 | contains "partial_elig: /home/thsxw/cl999_build_rehearsal/r3/safe exists without elig.done"
C81 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6208_10.4.42.241\stdout.txt | 109 | contains "bytes skipped (done)"
C82 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6208_10.4.42.241\stdout.txt | 97 | contains "2026-12-07 01:59:29.978923443 +0800"
C83 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6208_10.4.42.241\stdout.txt | 196 | contains "2026-12-07 01:59:29.980120828 +0800"
C84 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6208_10.4.42.241\meta.json | 5 | contains "cd9879b938fb2036e4fcf2bab6715afda8861b706a6a21e19dadd79546fa636a"
N01 | nocode | executor report: rehearsal outcome, the 15 versus 20 count, acceptance rows, ruling requested, versions and file list
```
