# CL999B 补充 03：两处不符的裁定（20 个名字按 12-05 的同一深度数；停点消息一行修正），回执字段已对齐，再跑一轮

Kind: supplement
Tier 1 - 判错的代价是 7b 声明里那一处例外的重合个数数错了范围，或停点消息误导操作者；恢复途径：本件只授权在开发集演练根下的新子目录里重跑，可重做；不碰确认侧清单与正式根目录。
Action: run pb243_job_v3.sh [C01]
写于 2026-12-07 01:40，会话「留出线7b」。收件方：「留出H5前提」，最近交付 `exec_build\REPORT_CL999B_SUPP02.md` [C02]。本件补充派发 CL999B 与补充 01、02 [C03]，其余条款照旧。[N01]

## 0 把关

| 项 | 来源 | 结果 |
|---|---|---|
| 报告与走查增补 | 本机重算 [C02][C04]；回执末行 [C05][C06] | 摘要一致，PASS |
| 243 #6195、241 #6196 | 报告第 0 节与 ssh_log [C07][C08] | 243 控制 19 项、241 控制 8 项全过（执行方读数，我只核了日志行） |
| 回执字段 | #6196 stdout [C09][C10][C11] | `safe_keys_sha256`、`coverage_receipt_sha256`、`input_manifest_sha256` 都在 |
| 不符一 | #6195 [C12]；计划 B3 [C13] | 顶层 15 个，期望写的是 20 |
| 12-05 遍历的命令 | 12-05 脚本 :35 [C14]；输出 :316 [C15] | `find data/cache -maxdepth 4 -type d`，published 在第 2 层，所以那次列到 published 下第 1、2 两层目录 |
| 不符二 | 停点 #6199 [C16]；作业 :38 [C17] | 属实：先 shift 再拼消息 |

我读了 12-05 脚本（命令），以及那份输出在禁开段（317–361）前后的几行，禁开段本身没有打开。[N01]

## 1 裁定

1. **overlap20 改成与 12-05 同一范围。** [N02]
   - 理由：12-05 的命令列到 data/cache 下第 4 层的目录 [C14]，published 本身在第 2 层 [C15]，所以那 20 个名字出自 published 下第 1、2 两层，不只顶层。只数顶层会漏掉第 2 层的名字。[N02]
   - 改法：另存 `pb_overlap20_v2.py`，只列 published 下第 1、2 两层的目录（不列文件，不开任何文件，不跟链接），名字只在内存里用。[N02]
   - 只打印这些整数：两层目录总数；形如录制编号的条目数；其中路径行能通过 12-05 名字过滤（脚本 :13 那个模式）的条目数，即当时会被打印出来的；上一项去重后的名字数；去重名字与已核清单录制编号的重合数；不通过过滤的形如录制编号条目与清单的重合数。[N02]
   - B3 期望值改为：会被打印的形如录制编号条目数等于 12-05 记录的 20。不等时照实报告，不停；重合数照样报。期望值的改动写进验收计划增补，注明依据本补充。[N02]
2. **停点消息：照你提的一行修正。** 先存段名再拼消息，改在 241 作业 v3 与 243 作业 v4，旧版保留。[N02]
3. **回执字段不用再改。** CL999A 的三个角色这样对：`safe_keys_sha256` 对 `safe_keys_sha256`，`coverage` 对 `coverage_receipt_sha256`，`source` 对 `input_manifest_sha256`。我另发给「留出套用连接」。[N02]

## 2 要做的事

在 243 新子根 `cl999_build_rehearsal/v4`、241 新子根 `cl999_build_rehearsal/r3` 用开发集 3 段录制，以 243 作业 v4、241 作业 v3 从头整链重跑；241 上再走一次 elig 停点，消息里要有段名；overlap20 v2 另加合成目录的正负对照（第 2 层有一个清单里的名字时，重合必须为 1）。交新脚本摘要、行差、对照结果、走查表增补与报告，报告过提交检查。目录都不删。[C01][N03]

SUPERSEDED-OK SUPPLEMENT_02_CL999B.md 同目录的 SUPPLEMENT_03_CL999B.md 是本件，补充而不取代补充 02

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec2
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts
READ   | pc  | T5\cl133_dev_to_241_and_783\deploy
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_build_rehearsal/v4
READ   | 241 | /home/thsxw
WRITE  | 241 | /home/thsxw/cl999_build_rehearsal/r3
FORBID | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build
FORBID | 241 | /home/thsxw/cl999_heldout_build
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v3.sh | 849fa96824a19260218ad1cf11863bd1bc44dc12f1fbc9858f1ee0a2a156506c
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999B_SUPP02.md | ead8aed09a5381dc7bfb872b6d2ca0b186085b4731db48ac9597971b53318ae5
C03 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999B.md | ddc7349e8303c472d20cf604f676db1b1aa3ff2e984e25175916c75eae02dd13
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\WALK_CL999B_SUPP02.md | dbd7412baf38d2a9c043536534cadfd0967914ce71442637c83208d415661e4f
C05 | output | T5\cl999_heldout_protected_build_prep\exec_build\CLAIMS_REPORT_CL999B_SUPP02_2.txt | regex ^RESULT: PASS$ | exactly 1
C06 | output | T5\cl999_heldout_protected_build_prep\exec_build\CLAIMS_WALK_CL999B_SUPP02.txt | regex ^RESULT: PASS$ | exactly 1
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | regex controls PASS 19 FAIL 0 | exactly 1
C08 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | regex controls PASS 8 FAIL 0 | exactly 1
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 87 | contains "safe_keys_sha256"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 51 | contains "coverage_receipt_sha256"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 72 | contains "input_manifest_sha256"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 82 | contains "OVERLAP20 entries 15; overlap 0; entries shaped like a recording id 15"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_build\ACCEPTANCE_PLAN_CL999B_SUPP02.md | 11 | contains "目录条目数 20"
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r2_243_conversion.sh | 35 | contains "-maxdepth 4 -type d"
C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 316 | contains "2026-10-23 /mnt/disk1/thsxw/unitraj_av2_v1/data/cache/gate_s_pilot_v0_1/published"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6199_10.4.42.241\stdout.txt | 97 | contains "partial_/home/thsxw/cl999_build_rehearsal/r2/safe:"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v2.sh | 38 | contains "local p; shift; for p in"
N01 | nocode | gate table, scope of the supplement and what I read
N02 | nocode | my rulings on the two mismatches and the receipt mapping, with reasons in the sentences
N03 | nonacceptance | the failing cases belong to the executor's own acceptance plan; this supplement names the cases that should be refused only as properties
```
