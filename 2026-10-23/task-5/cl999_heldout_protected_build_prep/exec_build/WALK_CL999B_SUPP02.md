# CL999B 走查表增补（补充 02）：清单传送、overlap20、receipt243、mcheck、复制件、构建回执

Tier 1 - 判错的代价是正式受保护构建按一张与将要运行的代码不符的走查表放行；恢复途径：本表只描述代码，正式构建没有开始，按所列文件与记录重核即可。[N01]
Action: none
写于 2026-12-07 01:14，执行会话「留出H5前提」。补充 02 [C01]。本表补在原走查表 `WALK_CL999B_PROTECTED_BUILD.md` [C02] 之后，原表不改；原表各步在新脚本里照旧，只是步号对应的行号变了（下面写新行号）。[N01]

本轮代码：243 作业 `prod\pb243_job_v3.sh` [C03]（发送时仍以 `pb243_job.sh` 之名进载荷）、启动模板 `prod\launch_243_v2.sh.in` [C04]；241 作业 `prod\pb241_job_v2.sh` [C05]、启动模板 `prod\launch_241_v3.sh.in` [C06]。演练根：243 `cl999_build_rehearsal/v3`，241 `cl999_build_rehearsal/r2`。[N01]

## 新增与改动的步

| 步 | 跑什么（文件:行） | 主机与进程 | 读 | 留下的状态 | 能在哪里失败 | 失败时丢什么 | 能否续跑 | 演练走到了吗 |
|---|---|---|---|---|---|---|---|---|
| T1 | 243 生成传送密钥对，调用 A `scripts\a1_243_keygen_probe.sh` [C07] | 243，SSH 会话里的 openssl | 无 | `v3/transfer/key.pem`（权限 600，不出 243）、`pub.pem` | 根目录已存在；openssl 失败 | 无 | 否：已存在即停，正式根要另生成一对 | 走了（#6194）：权限 600，2484 字节 [C08] |
| T2 | 本机加密清单 `scripts\pb_encrypt_list.sh` [C09] | 本机，openssl 3.2.1 | 清单明文、243 公钥 | `list.enc`、`listkey.enc`；只打印路径、字节数、摘要 | 公钥摘要不符；输出已存在 | 无 | 是，换新输出目录 | 走了：用开发集 3 行清单 [C10] |
| T3 | 启动时解密 `launch_243_v2.sh.in:34`（要求私钥在）、`:37` 调 `prod\pb_list_decrypt.sh` [C11] | 243，SSH 会话里的 bash | 载荷里的两份密文、私钥 | `inputs/list.csv`（明文只在 243） | 没有私钥；解密失败（退出 3）；输出已存在（退出 2） | 无，作业不启动 | 续跑模式核载荷摘要（含两份密文） | 走了（#6195）：解密 792 字节 [C12]；N13 改密文 1 字节被拒 [C13] |
| T4 | list 段 `pb243_job_v3.sh:73` | 同原表第 3 步 | 同原表 | 同原表 | 同原表 | 同原表 | 是 | 走了 [C14] |
| T5 | overlap20 段 `pb243_job_v3.sh:81`，`prod\pb_overlap20.py` [C15] | 243，python | 一个目录的条目名（`os.listdir`），不进下层、不开任何文件 | `run/overlap20.out`（只有整数） | 目录不存在（退出 2） | 无 | 是 | 走了：条目 15、重合 0 [C16]；C7、C8 [C17][C18]。**期望 20，实得 15，见报告第 0 节** |
| T6 | receipt243 段 `pb243_job_v3.sh:194`，`prod\pb_receipt243.py` [C19] | 243，python | 清单、overlap20.out、抽取路径表、scene_sums、身份摘要、覆盖回执 | `run/receipt243.json`、`run/list_recording_ids.json` | 任一输入缺；输出已存在 | 无 | 是 | 走了 [C20] |
| T7 | 原表第 12 步 delchk，`pb243_job_v3.sh:203` | 同原表 | 同原表 | 同原表；删除 0 个 | 同原表 | 同原表 | 是 | 走了：删 0 of 4 [C21] |
| T8 | pull 段 `pb241_job_v2.sh:53`，多拉三份：receipt243.json、list_recording_ids.json、coverage.out | 241 的 rsync | 同原表第 15 步 | `from243/` 多三份 | 同原表 | 同原表 | 同原表 | 走了：57 个文件 OK [C22] |
| T9 | mcheck 段 `pb241_job_v2.sh:79`，`prod\pb_manifest_check.py` [C23] | 241，python | `inputs/plan/manifest.json`、list_recording_ids.json、scene_sums | `run/mcheck.out` | 清单外录制、没有锚点的清单录制、场景摘要不符（退出 2） | 无，后面不开始 | 是 | 走了 [C24]；N14、N15 被拒 [C25][C26] |
| T10 | elig 段 `pb241_job_v2.sh:119`，复制件 `prod\protected_eligibility_param_v1.py` [C27] | 241，python | 两遍构建的 0.h5（先比两遍摘要相等，再把摘要作末位参数传入） | `safe/` | 两遍摘要不等；参数与文件摘要不等（退出 1，不写投影） | 无 | 有输出而无完成标记时停下 | 走了 [C28]；P1、P2、N13 [C29][C30][C31] |
| T11 | receipt 段 `pb241_job_v2.sh:136`，`prod\pb_build_receipt.py` build 与 check [C32] | 241，python | 已有输出与文件摘要；与 from243 的三份核一致 | `receipt/build_receipt_cl999b.json` | 字段缺、两遍 H5 摘要不同、与 from243 不一致（退出 2） | 无 | 有输出而无完成标记时停下 | 走了：33/33 [C33]；N16 被拒 [C34] |
| T12 | 部分状态停点 `pb241_job_v2.sh:37-38`，`PB_FORCE_REDO=elig` | 241，作业 bash | 标记文件 | `run/job_stopped_at.txt` | — | 无：不重算、不覆盖 | 停下等操作者 | 走了（#6199）：停下了，但停点消息把输出路径当成了段名 [C35]，见报告第 0 节 |
| 12′ | 真正删除 | 243 | — | — | — | 删错不可收回 | 否 | **没走**：补充 02 第 5 项不删 |

## 正式构建与演练的差别（本表范围内）

- 正式根 243 `/mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build`（补充 02 第 2 项）；正式根要另生成一对传送密钥（T1 在根已存在时停）。[N01]
- 正式清单在本机加密时，T2 读的是确认侧清单的明文；它只打印路径、字节数和摘要。AES 密钥以命令行参数交给本机 openssl，存在于本机进程参数里直到加密结束，不写盘、不进日志。[N01]
- 241 elig 的末位参数取两遍构建相等的那个摘要，不再是写死的演练摘要（行差 [C36]）。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999B.md | ddc7349e8303c472d20cf604f676db1b1aa3ff2e984e25175916c75eae02dd13
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\WALK_CL999B_PROTECTED_BUILD.md | 1d588b3af25a1711179594d5b399bbee08ff042236f170aae591ce30fccd9ccf
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v3.sh | 849fa96824a19260218ad1cf11863bd1bc44dc12f1fbc9858f1ee0a2a156506c
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_243_v2.sh.in | 4886ccaf6ac65d4871a2cdbb8d5d53c3035a57a9dfb43809f9aa5a10acaabff3
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v2.sh | c6a181353923e84219e575b7ee93a097e0bbd0712ba3bd38e8170a9033b534c7
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\launch_241_v3.sh.in | eca59c11559ab8ad19f5d1816e0d7cbe23c5c46206615d36d62a51c1f39a8a2e
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\a1_243_keygen_probe.sh | 2bcfc072f465157b5ed1f33851730427b93711a151d94dde27f066b7afcbb065
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6194_10.4.42.243\stdout.txt | 15 | contains "private key mode 600, bytes 2484"
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\pb_encrypt_list.sh | 38ed5784d8befd768710994567f1395b89c34bff5a8f1f6b6624c4e712f6646a
C10 | line | T5\cl999_heldout_protected_build_prep\exec_build\records\encrypt_list_v3_01.txt | 2 | contains "transfer_v3/list.enc 800 bytes 51493a528f3a22bdded92166337179e0e62db6f6862a921b1efa936cf4fd70d7"
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_list_decrypt.sh | 2050bb21012a695ad315b29bcc6e99990af3d9614643f05a3f89e225c3df668a
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 21 | contains "DECRYPT ok: 792 bytes"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 168 | contains "CONTROL N13_list_cipher_one_byte: rc 2, wanted nonzero, PASS"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 79 | contains "LISTCHECK VERDICT: PASS"
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_overlap20.py | 48fe68eb75398525201338a89263624de6a658e18f82a190bad3b51a2d3fc8a0
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 82 | contains "OVERLAP20 entries 15; overlap 0; entries shaped like a recording id 15; list recordings 3"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 169 | contains "CONTROL C7_overlap20_finds_one: rc 0, wanted 0, PASS"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 170 | contains "CONTROL C8_overlap20_finds_none: rc 0, wanted 0, PASS"
C19 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_receipt243.py | 607a879bc31322c5180f24ffa7424820914d8c8f5b1ef16cd00146222f4d92f8
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 127 | contains "RECEIPT243 VERDICT: PASS"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6195_10.4.42.243\stdout.txt | 134 | contains "deleted 0 of 4"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 43 | contains "sha256sum -c rc 0; OK lines 57; files under scenes 57; sums lines 57"
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_manifest_check.py | 827ea67e249e5f834b135d67edb803dbb6e6e74bf6132f8a5e447ba103cdaf0b
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 121 | contains "MANIFEST VERDICT: PASS"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 163 | contains "CONTROL N14_mcheck_foreign_recording: rc 2, wanted nonzero, PASS"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 164 | contains "CONTROL N15_mcheck_scene_digest_changed: rc 2, wanted nonzero, PASS"
C27 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | d6881880b6024da25c830df2a4423f9a79986826521c5e4545bffb9cc20dc2b0
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 156 | contains "projection rows 55; fields ['key', 'qualified']"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 160 | contains "CONTROL P1_elig_copy_equals_original: original rc 0, projection and count line equal, PASS"
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 161 | contains "CONTROL P2_elig_copy_equals_first_rehearsal: projection and count line equal to the earlier rehearsal, PASS"
C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 162 | contains "CONTROL N13_elig_h5_param_one_hex_changed: rc 1, projection written no, wanted nonzero and no, PASS"
C32 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_build_receipt.py | d9cd32f186ec58784b1206b75c039d8318dfad18e358ecc47a16b871aec0b5cf
C33 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 123 | contains "RECEIPT CHECK fields present 33 of 33; missing 0; schema and mode ok"
C34 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 165 | contains "CONTROL N16_receipt_missing_field: rc 2, wanted nonzero, PASS"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6199_10.4.42.241\stdout.txt | 97 | contains "partial_/home/thsxw/cl999_build_rehearsal/r2/safe: /home/thsxw/cl999_build_rehearsal/r2/safe exists without"
C36 | sha | T5\cl999_heldout_protected_build_prep\exec_build\COPY_DIFFS_CL999B_SUPP02.diff | f08aa84aa3dd769613aa0971269263de5554166af0ea2b2048b8321fe0d744db
N01 | nocode | executor walk table addendum: steps, hosts, reads, state, failure points, resume and rehearsal coverage
```
