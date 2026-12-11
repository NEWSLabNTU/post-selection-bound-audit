# 派发 CL989：打开 AutoBot WOMD 登记读数（在正式产物上运行定稿的读取后脚本，取回联合读数）

Tier 1 - 写错的代价是读数取错，或脚本在正式产物上中途出错；恢复途径是脚本只读正式产物、可以重跑，正式运行根下的文件不改。看过读数不能收回，这一步由负责人转发本件决定。
Action: run
写于 2026-12-06 12:41，统筹会话「科研（3）」，skills 发布 `T5\cl635_skills_release_active` [C01]。收件：CL986 的收件方，即交付了 `T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md` 的会话 [C02]；可交执行会话 CL298 去做，交付回到该会话后交统筹。

**发送条件：** 负责人转发本件，即决定打开 AutoBot WOMD 的登记读数。

## 1 依据

- 定稿脚本 `post_read.py` [C03]，统筹把关接受 [C04]。
- 正式配置 [C05]；正式终态回执 [C06]，正式运行根取自这里。
- 补充说明 05 冻结件 [C07] 与勘误 01 [C08]。

## 2 要做的事

**第 0 步：** 核上列摘要；核本件旁边的 CLAIMS 文件末行为 `RESULT: PASS` 且记录的摘要等于你收到的字节；不符就停。

**第 1 步（241）：** 在 `/home/thsxw/cl436_womd_reader/post_read_a05_cl986/` 下新建子目录 `formal`，放入摘要为 `3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7` 的 `post_read.py` [C03] 和摘要为 `1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1` 的 `FORMAL_CONFIG.json` [C05]（可从同级 `r3` 复制，放入后用 `sha256sum -c` 核）。用演练 A 第三版的同一解释器与同一 nice、ionice 设置运行，命令只比演练多一个参数：`--root /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root`。标准输出与标准错误经包装器原样落到 PC。

- 脚本在锚点、约束或分组方向处抛出异常：原样报告，不改脚本，不重跑。
- 脚本跑完：不重跑，不换参数再跑。

**第 2 步：** 把正式 `joint/READINGS.json` 复制到 PC 的 `T5\cl989_keyan3_dispatch_womd_open_readings\exec\`。复制前在 241 上、复制后在 PC 上各算一次摘要，并与正式 `joint/SHA256SUMS.txt` 里该文件的那一行对照。逐场景文件（各颗的 `ARM_GAINS.csv` 等）不离开 241。

**第 3 步：** 交付写在同一 `exec\` 下：脚本运行的原始输出；`READINGS.json` 与三方摘要对照；一份简短报告，只写做了什么、摘要是否一致、脚本是否跑完。不写对读数的解读。交付后停下。

## 3 约束

- 不读任何 WOMD 评估真值，不打开评估访问日志，不连 142、243、118。
- 不改正式运行根下任何文件；不改脚本、读取器、冻结件与任何已签或已推送文件的字节。
- 正式运行根下，除脚本自己读取的各颗 `ARM_GAINS.csv` 与 `joint/READINGS.json`，以及第 2 步的 `joint/SHA256SUMS.txt`，不打开其他文件。
- 读不懂或觉得本件有误就停下问，不自行改定。

SSH 经包装器 `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` [C09]，只连 241。工程问题在上述约束内自己解决，事后记录；不碰别人的进程；不用 sudo。

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py 是 CL447 第 15 步的专用变体，241 的通用包装仍是 ssh_log.py，CL965 与 CL977 都用它

```access
READ   | pc  | T5\cl986_keyan3_dispatch_womd_post_read_script\exec
READ   | pc  | T5\cl988_keyan3_gate_cl986_delivery
READ   | pc  | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign
READ   | pc  | T5\cl909_keyan2_womd_addendum05_freeze
READ   | pc  | T5\cl945_keyan2_womd_addendum05_erratum01_freeze
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl989_keyan3_dispatch_womd_open_readings\exec\*
RUN    | 241 | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\post_read.py
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/ARM_GAINS.csv
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007/ARM_GAINS.csv
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008/ARM_GAINS.csv
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/READINGS.json
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/SHA256SUMS.txt
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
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
C03 | exec | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\post_read.py | 3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7
C04 | sha | T5\cl988_keyan3_gate_cl986_delivery\GATE_CL988_CL986_DELIVERY.md | 62aee56678c91d40754d77e87661687321920fd54aa341453e7583c4207e9e37
C05 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C06 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_TERMINAL_241.json | 200b13d1eb4fd3d6e5d7e47302a5520fb40b588459da1b5f718215eab781ac43
C07 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C08 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md | 2cc536e03e1240c8b570f2809c4ce9d61ed68aa11a04f193a1f45c091d467634
C09 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
