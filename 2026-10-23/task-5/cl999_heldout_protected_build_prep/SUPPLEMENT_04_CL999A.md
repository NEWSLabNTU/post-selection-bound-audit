# CL999A 补充 04：答复停止报告 01；交接物按下列步骤临时开权限、复制、核摘要、复原，补齐真实配置的读取范围与代码根位置

Tier 1 - 判错的代价是交接物在复制后被人读到内容，或封存目录没复原；恢复途径：开权限、复制、复原都可在一次调用内完成并复核；交接物内容只由驱动在进程内解码，摘要已随外部时间戳推送，完整性由摘要而不是目录元数据证明。
Action: run apply_heldout_r2.py [C01]
写于 2026-12-08 10:44，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\supp03\STOP_CL999A_SUPP03_01.md` [C02]。本件补充派发 CL999A 与补充 01 到 03 [C03]。[N01]

## 0 把关停止报告

- 停得对：补充 03 第 2 节写了“要改……才能过的，停下报告” [C04]，改封存目录权限属于这一类。[N01]
- 核过：cl449 在回执提交后把封存目录权限设为 0 [C05]；241 上三处都是 0，`HANDOFF.bin` 不可达 [C06][C07]。三张回执与批准草稿第 26 行相同，三份绑定与回执相同，回执的 h5 等于 realbind 的值，这几项都有原始记录 [C08][C09][C10]。[N01]

## 1 交接物：选做法 1，按下面步骤做

依据：7b 资格凭据写明交接物的数值“7b 前不读，由套用入口在 7b 后载入” [C11]，批准记录已签 [C12]。所以由你按确切路径复制、只核摘要，是 7b 已授权的步骤；交接物的内容仍然只由驱动在进程内解码。cl449 报告里“留出读取前不 chmod”是执行方写的规程 [C13]，它防的是人读内容；下面的做法里没有人读内容。[N01]

每个系统在一次调用里按这个顺序做，前后各记一次 stat（只记权限、属主、大小、修改与状态改变时间）：[N01]

1. 封存目录加用户读与进入（0500），`HANDOFF.bin` 加用户读（0400）。不列目录，不碰同目录的 `SEAL.json`。[N01]
2. 按确切路径把 `HANDOFF.bin` 复制到 `W/inputs/handoffs/s<系统>.bin`。`handoffs` 目录 0700，复制件 0400。[N01]
3. 算复制件摘要，与回执的 `handoff_sha256` 比。[N01]
4. 无论第 3 步结果如何，先把 `HANDOFF.bin` 设回 000、封存目录设回 0，再 stat 复核。[N01]
5. 摘要不符：删掉复制件，停下报告。[N01]

报告只给摘要、字节数、前后权限，以及封存目录状态改变时间的前后值（这一项会变，进 EVIDENCE 记录）。不打印交接物的任何内容，不解码。复制件之后只由驱动读。[N01]

## 2 补齐的读取范围

- **安全键与受保护回执。** 从 `/home/thsxw/cl999_heldout_build` 读这两个文件，按摘要复制进 `W/inputs`：安全键 a81ef6cd [C14]，回执 332ce77c [C15]。复制前后摘要都要等于这两个值。构建根下别的文件不读。[N01]
- **参照文件与参照资产目录。** 读 r2 演练用的 `stage1_r2_retry/input/references.json` [C16] 与资产目录 [C17]。正式运行先沿用这一份；报告给出它的摘要、生成它的脚本与输入（从 CL965 的记录里找），我在 WALK 里绑定。参照文件按摘要复制进 `W/inputs`；资产目录不搬，原位作为读取根。[N01]
- **代码根。** 放在新目录 `W/code_r3`。来源：241 上 r2 的两处代码目录 [C18][C19]，以及 PC 上 cl965 `exec2` 的两个文件 [C20]；r3 驱动替换 r2 驱动。每个文件按驱动内嵌的摘要表核对。`W/code_r3` 这个名字不含任何禁用片段。[N01]

## 3 其余照补充 03

r3 的两处改动、真实配置、P3、P4 照补充 03 第 1 节做 [C03]。P3 探查的私有目录用 `W/probe_supp04`。交回内容照补充 03 第 2 节，加上第 1 节的复制记录。下一步归我：写正式运行的 WALK、EVIDENCE 和派发。[N01]

## 4 停下的情形

- 任一摘要对不上；权限复原后复核不是 0 和 000；要读构建根、参照目录里本件没列的文件才能往下做；或要改禁用片段表、v5 代码清单、已绑模块。停下报告，不改检查让它通过。[N01]
- 不懂的地方停下问，不猜。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec2
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_ho7b_decision
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/inputs
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/code_r3
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/probe_supp04
READ   | 241 | /home/thsxw/cl999_heldout_build
READ   | 241 | /home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry
READ   | 241 | /home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen
READ   | 241 | /home/thsxw/cl131/policy_real_cl231/runs/own/final
WRITE  | 241 | /home/thsxw/cl131/cl449_blindfit/real_fit/s20261006/sealed/s20261006
WRITE  | 241 | /home/thsxw/cl131/cl449_blindfit/real_fit/s20261007/sealed/s20261007
WRITE  | 241 | /home/thsxw/cl131/cl449_blindfit/real_fit/s20261008/sealed/s20261008
```

SUPERSEDED-OK SUPPLEMENT_02_CL999A.md 本件是补充 04，补充而不取代补充 02 与 03
SUPERSEDED-OK SUPPLEMENT_03_CL999A.md 本件是补充 04，补充而不取代补充 03

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp03\STOP_CL999A_SUPP03_01.md | 30a2ade25035be3468d50f960bdfad59641994cc53932a82b56f56e605f1cbb1
C03 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_03_CL999A.md | 8b1afd4db0f78840815445e59cb27e6869eb4481fcfff33f3932eb82bc503823
C04 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_03_CL999A.md | 22 | contains "停下报告，不改检查让它通过"
C05 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 362 | contains "os.chmod(sealed, 0)"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6464_10.4.42.241\stdout.txt | 7 | contains "directory mode 0 owner thsxw"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6464_10.4.42.241\stdout.txt | 8 | contains "Permission denied"
C08 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
C09 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261006_a1_RECEIPT.json | regex .binding_sha256.:.531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41 | exactly 1
C10 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261006_a1_RECEIPT.json | regex .h5_sha256.:.ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa | exactly 1
C11 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11_v2.md | 19 | contains "由套用入口在 7b 后载入"
C12 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C13 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 343 | contains "留出读取前不 chmod"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 48 | contains "a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 60 | contains "receipt sha256 332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\prep_rehearsal_inputs_02.py | 94 | contains "'references': entry(RETRY / 'references.json')"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\prep_rehearsal_inputs_02.py | 26 | contains "FINAL = '/home/thsxw/cl131/policy_real_cl231/runs/own/final'"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\make_launch_02.py | 21 | contains "S1 = '/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/code'"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\make_launch_02.py | 22 | contains "FIT = '/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen'"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\make_launch_02.py | 15 | contains "EXEC2 = T5 / 'cl965_heldout7b_apply_entry/exec2'"
N01 | nocode | gate of the stop report, the chosen handoff procedure, the added read scope, code root location and stop conditions
```
