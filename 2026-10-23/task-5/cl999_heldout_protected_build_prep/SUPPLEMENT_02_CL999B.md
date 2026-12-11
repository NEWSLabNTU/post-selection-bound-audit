# CL999B 补充 02：把关结果与七项裁定（资格核对的 H5 摘要、243 正式根目录、清单传送、身份字符串、删除、输入清单摘要、20 个名字），再演练一轮

Kind: supplement
Tier 1 - 判错的代价是正式受保护构建在资格核对处被拒、清单内容落进普通日志，或下游套用入口读不到它要核的回执字段；恢复途径：本件只授权在开发集上改脚本与再演练，写入只在演练根目录下的新子目录，可重做；不碰确认侧清单、不建任何留出数据。
Action: run pb243_job_v2.sh [C01]
写于 2026-12-07 00:35，会话「留出线7b」。收件方：「留出H5前提」，最近交付 `exec_build\REPORT_CL999B.md` [C02]。本件补充派发 CL999B [C03] 与补充 01 [C04]，其余条款照旧。[N01]

## 0 把关

| 项 | 来源 | 结果 |
|---|---|---|
| 报告摘要与回执 | 本机重算 [C02]；回执末行 [C05] | 60770b1b…，RESULT: PASS |
| 243 全链（#6174） | ssh_log [C06][C07] | 正负对照 15 项全过；覆盖 55/55、遗漏与多余 0 |
| 241 全链（#6183） | ssh_log [C08][C09][C10] | 两遍 0.h5 相同；位差 0、合格 55；投影只有 key 与 qualified |
| 资格核对写死 H5 摘要 | 原件 :73 [C11] | 属实；正式 H5 到这一步会被拒 |
| 身份字符串的下游 | 原件 :54 [C12]；写入器 :86、:93、:95 [C13][C14][C15] | 安全键只由录制编号、锚点时刻与 SDC 身份组成，不含 `dev15:`；`OLD_PREFIX` 是绑定写入器要求的输入格式，读入后即换成真实根目录 |
| 删除 | 已签批准记录 [C16] | 本批准不含任何删除 |
| 实际输入清单 | 已签批准记录 [C17]；规格 [C18] | 套用入口接收的是“获批的输入清单摘要” |
| 20 个名字 | 已签批准记录 [C19]；12-05 记录 [C20] | 由受保护构建方只报重合个数，不报名字 |

## 1 裁定

1. **资格核对改用复制件，期望 H5 摘要改为参数。** [N02]
   - 照 Task B、D 的办法：由 CL965 原件 [C21] 复制出 `prod\protected_eligibility_param_v1.py`，只改 :73 一处（期望摘要从必填参数读）及其报错文字；行差另交。原件不动。[N02]
   - 241 作业把 bytes 段里两遍构建的 0.h5 摘要（两遍必须相等）传给它；复制件仍自己重算 `h5/0.h5` 的摘要再比较。:73 原来保护的性质是“核对的 H5 就是有回执的那份”；演练里回执是 CL968 的重复构建，正式构建里回执是同机两遍逐字节相同的 bytes 段，性质不变，资格逻辑不变。[N02]
   - 正对照：复制件以 1033df33… 作参数跑演练 H5，打印的计数行与 `safe_keys.json` 和原件在 #6183 的输出逐字节相同。负对照：参数改一个十六进制字符，应当被拒，且不写投影。[N02]
2. **243 正式根目录：`/mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build`。** 与演练同盘、与压缩包同盘；#6174 结束时该盘可用 3,498,039,250,944 字节 [C22]。正式运行第 1 步只读报告它不存在。241 正式根目录照补充 01 [C04]。[N02]
3. **清单不进任何启动载荷、日志或本机控制台。** [N02]
   - 理由：确认侧清单是受保护文件，审查方不打开名字含受保护字样的文件；副本进了 `ssh_log\NNNN\request.txt`，就成了一份普通日志里的清单内容。[N02]
   - 要求：清单以文件方式到 243，本机侧记录只留路径、字节数与摘要；243 上只放在 `$PB_R/inputs/list.csv`，用前照旧核摘要、表头与行数。具体办法由你定，先在包装器现有能力里找；如果找不到不把内容写进日志的传送办法，停下报告可选办法，不绕开包装器。[N02]
   - 演练：用这个办法传 3 行开发集清单，并核这次的 `request.txt` 与 stdout 里这 3 个开发集录制编号出现 0 次（开发集编号可以直接搜）。[N02]
4. **身份字符串不改。** [N02]
   - `dev15:` 与 `dev_anchors.csv` 只留在 243 的中间产物里；安全键不用它们 [C12]，套用入口的代码里也没有 `dev15`（本机搜过 CL965 exec2 与 exec_glue 的 .py）。[N02]
   - `OLD_PREFIX` 是写入器核对清单路径的前缀 [C14]，随即换成真实根目录 [C15]，不是产物里的标签。[N02]
   - `batch_id` 是写入器核对的计划字段 [C13]，改它就改了绑定输入，所以照旧。[N02]
   - 正式构建的身份由第 8 项的构建回执给出（清单摘要、根目录、主机、H5 摘要）；回执里加一个字段，写明这四个字符串是沿用开发集演练部件的标签。[N02]
5. **受保护构建不做真正删除。** [N02]
   - 已签批准不含任何删除 [C16]；负责人的规则是“删除之前请先确认这些数据是否有任务再用” [C23]。压缩包不动，解出的数据库可以重新解出；243 盘空间足够。[N02]
   - delchk 照旧只跑检查模式，作为删除清单正确的证据。真正删除等套用跑完、确认无再用之后，由我另行提请裁定。[N02]
   - 现有三个演练目录都不删。[N02]
6. **追加的“实际输入清单摘要”是写入器的输入清单 `inputs/plan/manifest.json`。** [N02]
   - 理由：批准记录要求构建后追加实际输入清单摘要、核符才前向 [C17]；规格写套用入口接收获批的输入清单摘要 [C18]；写入器读的输入清单就是 plan_a、plan_b 绑定的这份。[N02]
   - 核符的含义：清单里的录制编号集合是已核清单录制编号集合的子集；只报这几个数：清单里的录制数、行数、已核清单里没有锚点的录制数；每个场景的摘要等于 `scene_sums.txt`。不打印名字。哪一步在哪台机器上核由你定。[N02]
   - `allow/extracted_paths.txt` 与 `run/scene_sums.txt` 的摘要也记进回执，作佐证。[N02]
7. **20 个名字的重合个数并进 243 作业。** [N02]
   - list 段之后加一段：读 12-05 记录的那个目录 [C20] 下的条目名，与已核清单的录制编号求交，只打印两个整数（条目数、重合数），不打印名字，不打开目录下任何文件。[N02]
   - 演练用开发集清单走一遍。如果该目录不在本件 READ 范围内，停下报告。[N02]
8. **构建回执，字段由你这边定死，下游按名读。** [N02]
   - 241 作业在 elig 段之后写 `receipt/build_receipt_cl999b.json`，只读已有输出与文件摘要，不打开 H5 内容。[N02]
   - 字段名照下表写；CL999A 的载入器将按这些名字读，缺字段即拒。[N02]

| 字段 | 内容 |
|---|---|
| schema | `cl999b-protected-build-receipt-v1` |
| mode | `rehearsal` 或 `production` |
| list_sha256、list_rows | 已核清单的摘要与数据行数 |
| overlap20_entries、overlap20_overlap | 第 7 项的两个整数 |
| input_manifest_sha256、input_manifest_rows、input_manifest_recordings、list_recordings_without_anchors | 第 6 项 |
| extracted_paths_sha256、scene_sums_sha256 | 第 6 项佐证 |
| coverage_identity_sha256、coverage_receipt_sha256 | 243 覆盖比较的身份摘要与回执文件摘要 |
| writer_sha256、plan_a_sha256、writer_build_receipt_sha256 | 绑定写入器、计划、写入器自己的 build_receipt.json |
| h5_sha256、h5_b_sha256、provenance_sha256、bytes_verdict | bytes 段 |
| eligibility_copy_sha256、registered_eligibility_sha256、registered_counts_sha256 | 第 1 项复制件与两份登记源 |
| safe_keys_sha256、safe_keys_rows、qualified、replaceable、bit_differences、partial_excluded、source_eligibility_failed | elig 段计数 |
| host | 主机名、CPU、python、h5py、numpy |
| inherited_labels | 第 4 项的四个字符串 |

9. **过滤器挡下的那 1 行。** 查出它来自哪一段状态输出（只报段名与行数，不打印内容），写进报告。这是你自己的工具，查不出不阻塞。[N02]

## 2 要做的事

改 243 作业（清单传送、20 个名字一段）、241 作业（复制件、回执）与启动模板，各存新文件名，旧版保留；验收计划增补（每条一行，含必须通过与应当被拒的情形；违规情形没被拒的那一行不接受），摘要在第一次运行前记下。在 243 新子根 `cl999_build_rehearsal/v3`、241 新子根 `cl999_build_rehearsal/r2` 用开发集 3 段录制从头整链重跑，含上面的正负对照与 241 上一次部分状态停点。交新脚本摘要、行差、对照结果、走查表增补与报告，报告过提交检查。[N03]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec2
READ   | pc  | T5\cl968_heldout7b_cl965_supp01
READ   | pc  | T5\cl133_dev_to_241_and_783\deploy
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_build_rehearsal/v3
READ   | 241 | /home/thsxw
WRITE  | 241 | /home/thsxw/cl999_build_rehearsal/r2
FORBID | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build
FORBID | 241 | /home/thsxw/cl999_heldout_build
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v2.sh | 025c7a2e8f8615cad0964dd7556932d98f18d4275ba4500a56e0bfb1102a48d2
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999B.md | 60770b1b62b62f142c316b226e305fc3f1ba18c4406cfba16c5c6a3dcb27dd1d
C03 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999B_PROTECTED_BUILD_SCRIPTS.md | 84f4562aac84461fd35111b23e8024ab79de5c943edd962102ce4205838879e5
C04 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999B.md | 92eb8cb7e3f515316d2de7af78971d4579058119b29c582b409b52c2aff78676
C05 | output | T5\cl999_heldout_protected_build_prep\exec_build\CLAIMS_REPORT_CL999B_2.txt | regex ^RESULT: PASS$ | exactly 1
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 131 | contains "controls PASS 15 FAIL 0"
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | regex .expected_rows.: 55, .missing.: 0, .observed_duplicates.: 0, .observed_rows.: 55, .ordered_equal.: true, .recordings.: 3, .unexpected.: 0 | exactly 1
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 108 | contains "BYTES 0.h5: SAME"
C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | regex ^..bit_differences.: 0, | exactly 1
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6183_10.4.42.241\stdout.txt | 118 | contains "projection rows 55; fields ['key', 'qualified']"
C11 | line | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | 73 | contains "expected_h5_sha = '1033df33"
C12 | line | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | 54 | contains "anchor_key = key(row['recording_id'], row['actual_anchor_timestamp_us'], grid['converted_sdc_identity'])"
C13 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 86 | contains "if doc.get('batch_id') != plan['batch_id']:"
C14 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 93 | contains "if not r['path'].startswith(OLD_PREFIX)"
C15 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 95 | contains "r = dict(r, path=str(root) + '/' + r['path'][len(OLD_PREFIX):])"
C16 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 42 | contains "任何删除（按第 8 项第 3 节另行裁定）"
C17 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 46 | contains "构建后的实际输入清单摘要随后追加，核符才前向"
C18 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 95 | contains "Accept the approved input-manifest digest"
C19 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 51 | contains "只报这 20 个名字与获批录制的重合个数，不报名字"
C20 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 9 | contains "data/cache/gate_s_pilot_v0_1/published"
C21 | sha | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6174_10.4.42.243\stdout.txt | 149 | contains "3498039250944  78% /mnt/disk1"
C23 | ruling | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2114.txt | 3 | contains "删除之前请先确认这些数据是否有任务再用"
N01 | nocode | gate table and scope of the supplement
N02 | nocode | my rulings on the executor's seven questions plus the receipt and the filtered line, with reasons in the sentences
N03 | nonacceptance | the failing cases belong to the executor's own acceptance plan; this supplement names the cases that should be refused only as properties
```
