# 补充 01（派发 CL986）：第三颗原预测账本补列只读；正式运行根四件只许 stat

Tier 1 - 写错的代价是读取后脚本在演练 A 上少一颗种子、合并量与登记不符，或正式产物被打开；恢复途径是本件只改访问清单，脚本可改可重跑，正式产物仍只许 stat。
Action: run
写于 2026-12-06 12:15，统筹会话「科研（3）」，skills 发布 `T5\cl635_skills_release_active` [C01]。收件：CL986 的收件方，即交付了 `T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md` 的会话 [C02]。本件补充 CL986 [C03]；除下面写明的两处，CL986 其余各条不变。

**发送条件：** 负责人转发本件，即同意。

## 1 停报成立，错在统筹

CL986 第 1 步第 2 项要核三颗种子的原预测账本 [C04]，第 2 步要由行号与原预测账本算 D′ [C05]。正式配置 [C10] 里 20261008 的账本在 `phase_b_s3` [C06]，它的核对回执也在那里 [C07]；CL986 的访问块却只列了 `phase_b_r3`。第 1 步第 3 项要 stat 的四件正式产物在正式运行根下 [C08]，访问块也没有列。两处都是我写访问块时没有逐项对照正文要读的对象。

## 2 改动

1. 补列只读：241 上 `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3`。用途与 `phase_b_r3` 相同：第 1 步第 2 项核 20261008 账本的 HEADER 与 INDEX，第 2 步算 D′。
2. 正式运行根下四件只许 stat：只取是否存在与字节数；不打开、不读内容、不算摘要、不复制、不取回，也不列这些目录里的其他文件。四件的路径照正式终态回执 [C11][C09]：
   - `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/ARM_GAINS.csv`
   - `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007/ARM_GAINS.csv`
   - `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008/ARM_GAINS.csv`
   - `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/READINGS.json`
3. 第 1 步第 3 项的停止条件照旧：任何一颗没有 `ARM_GAINS.csv` 就停下报告 [C08]。

SSH 仍经包装器 `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` [C12]，只连 241。

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py 是 CL447 第 15 步的专用变体，241 的通用包装仍是 ssh_log.py，CL965 与 CL977 都用它

## 3 访问块

本块是 CL986 的访问块加上第 2 节的五行，整块重列，以本块为准。

```access
READ   | pc  | T5\cl909_keyan2_womd_addendum05_freeze
READ   | pc  | T5\cl945_keyan2_womd_addendum05_erratum01_freeze
READ   | pc  | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
READ   | pc  | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
READ   | pc  | T5\cl436_womd_reader_implementation\s12\records
READ   | pc  | T5\cl893_autobot_rehearsal_result_review\GATE_CL893_A_RESULT.md
READ   | pc  | T5\cl978_keyan3_gate_cl436_formal_terminal
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\*
READ   | 241 | /mnt/evo/thsxw/cl436_a_dev35_02
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FOLDS_WOMD.csv
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/ARM_GAINS.csv   # 只许 stat，取存在与字节数
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007/ARM_GAINS.csv   # 只许 stat，取存在与字节数
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008/ARM_GAINS.csv   # 只许 stat，取存在与字节数
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/READINGS.json          # 只许 stat，取存在与字节数
WRITE  | 241 | /home/thsxw/cl436_womd_reader/post_read_a05_cl986
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl149_seed2_usability_gate
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md | 7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a
C03 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\DISPATCH_CL986_WOMD_POST_READ_SCRIPT.md | f44b7368f8739723fa100b093cb99b3d3fc2020cba6734340362494791774778
C04 | line | T5\cl986_keyan3_dispatch_womd_post_read_script\DISPATCH_CL986_WOMD_POST_READ_SCRIPT.md | 33 | contains "三颗种子的原预测账本"
C05 | line | T5\cl986_keyan3_dispatch_womd_post_read_script\DISPATCH_CL986_WOMD_POST_READ_SCRIPT.md | 38 | contains "D′ 照第 3 项由行号与原预测账本算"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1 | contains "/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1 | contains "/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/VERIFICATION_PHASE_B_S3.json"
C08 | line | T5\cl986_keyan3_dispatch_womd_post_read_script\DISPATCH_CL986_WOMD_POST_READ_SCRIPT.md | 34 | contains "只用 stat 记文件是否存在与字节数"
C09 | line | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_TERMINAL_241.json | 1 | contains "/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/READINGS.json"
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C11 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_TERMINAL_241.json | 200b13d1eb4fd3d6e5d7e47302a5520fb40b588459da1b5f718215eab781ac43
C12 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
