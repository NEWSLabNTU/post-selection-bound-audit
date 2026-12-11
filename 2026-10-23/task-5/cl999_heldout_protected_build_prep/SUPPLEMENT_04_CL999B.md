# CL999B 补充 04：收第 3 轮演练；20 个名字的差查清（是数错）；正式 H5 会撞写入器的 40 GB 上限，先把上限做成参数并在 241 演练

Kind: supplement
Tier 1 - 判错的代价是正式构建在 241 写 H5 时被写入器的字节上限拦下，或把一处数错的计数带进正式记录；恢复途径：本件只授权在 241 开发集演练根下的新子目录里改计划生成脚本并重跑，可重做；不碰确认侧清单、正式根目录与 243。
Action: run pb241_job_v3.sh [C01]
写于 2026-12-07 08:31，会话「留出线7b」。收件方：「留出H5前提」，最近交付 `exec_build\REPORT_CL999B_SUPP03.md` [C02]。本件补充派发 CL999B 与补充 01–03 [C03]，其余条款照旧。[N01]

## 0 把关

| 项 | 来源 | 结果 |
|---|---|---|
| 报告与走查增补 | 本机重算 [C02][C13]；回执 [C14][C15] | 摘要一致，PASS |
| 243 #6206、241 #6207、停点 #6208 | ssh_log [C16][C12][C17] | 243 控制 23 项、241 控制 8 项全过；停点消息为 partial_elig（执行方读数，我只核了日志行） |
| 两层目录的计数 | #6206 [C06][C04] | 第 1 层 15 个、第 2 层 30 个；会被打印的形如录制编号的名字 15 个 |
| 12-05 停止报告的原话 | 停止报告 [C05]；禁开段 [C07] | 那份报告自己写了每个录制目录带两个子目录；禁开段是 317–361 共 45 行 |
| 写入器的字节上限 | 计划 [C08]；写入器 :124–125 [C09]；计划生成 :72 [C11] | H5 上限取计划的 limit_bytes（40,000,000,000），计划生成脚本不改这个键 |
| 留出 H5 的规划估计 | 第 8 项定稿第 2 版 [C10] | 估计值超过 41 GB，已超过 40,000,000,000 字节 |

## 1 裁定

1. **20 是数错，正确的是 15 个名字。** [N02]
   - 理由：12-05 停止报告自己写了每个录制目录下带 control、scenarios 两个子目录 [C05]。20 个录制目录就该打印 60 行；禁开段只有 45 行 [C07]，正好是 15 个录制目录各 1 行、加 30 个子目录 [C06]。这个判断只用了行数和目录结构，没有看任何名字。目录自 10-23 起没有变过，是你上一轮报的。[N02]
   - 你这边不用再做什么：正式构建照 overlap20 v2 的范围报重合数。验收计划里这一行的期望值改为 15，注明依据本补充。7b 声明里的“20”由我另出勘误，不改已签字节。[N02]
2. **正式 H5 会撞写入器的上限，先把上限做成参数。** [N02]
   - 理由：写入器把计划的 limit_bytes 同时用作逻辑上限、H5 上限和预留 [C09]，现值 40,000,000,000 [C08]；计划生成脚本只改六个键，不改它 [C11]。第 8 项定稿给留出 H5 的规划估计超过 41 GB [C10]，已经超了。正式构建很可能在 241 写到一半被拦下。[N02]
   - 改法：另存 `pb_make_plan_v2.py`，加必填参数 `--limit-bytes`，只改 limit_bytes 这一个键，行差另交。正式取 80,000,000,000：接近规划估计的两倍，留出每个场景大小不均的余量。241 作业 v4 用它，旧版保留。[N02]
   - 先读 241 上写入器 E 包里 Quota 的实现（只读），在报告里写明超上限时它做什么、预留是不是真占盘。如果预留会真占 80 GB 的盘，照实报，不停。[N02]
   - 正对照：`--limit-bytes 40000000000` 生成的 manifest 与 plan_a、plan_b 和 r3 逐字节相同；`--limit-bytes 80000000000` 时两份计划只有 limit_bytes 一个键不同；用后者两遍构建，0.h5 仍等于 1033df33…，回执 33 个字段齐。负对照：不给该参数，或给非正整数，应当被拒，且不写任何输出。[N02]
3. **243 作业 v4 :85 那句注释** 随下次版本变动一起改正。[C18][N02]

## 2 要做的事

在 241 新子根 `cl999_build_rehearsal/r4` 用开发集 3 段录制（从 243 `v4` 拉取），以 241 作业 v4 从头跑到回执，含上面的正负对照。243 不动。交新脚本摘要、行差、Quota 读数、对照结果、走查表增补与报告，报告过提交检查。目录都不删。[C01][N03]

SUPERSEDED-OK SUPPLEMENT_03_CL999B.md 同目录的 SUPPLEMENT_04_CL999B.md 是本件，补充而不取代补充 03

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl133_dev_to_241_and_783\deploy
READ   | pc  | T5\cl997_heldout7b_approval_package
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_build_rehearsal/v4
WRITE  | 241 | /home/thsxw/cl999_build_rehearsal/r4
FORBID | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build
FORBID | 241 | /home/thsxw/cl999_heldout_build
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v3.sh | 99aad65377026c901b50cdbea2e7ec1573099114d4698210bff3d39c0443d868
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999B_SUPP03.md | ebc65d435d3482b9b0867c8a6f092d6367d04cc119631af7fb9237943a3532db
C03 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_03_CL999B.md | 9fc8ecec7e06361733ddfc3fec18623cd9e3cbef673806898a4e640aaff259ee
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 83 | contains "printable 15; distinct recording ids among printable 15"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\STOP_CL968_H5PRE_01.md | 17 | contains "每个带 `control`、`scenarios` 两个子目录"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 82 | contains "level 1 dirs 15; level 2 dirs 30"
C07 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 10 | contains "第 317 至 361 行"
C08 | line | T5\cl133_dev_to_241_and_783\deploy\plan_cl133_b1.json | 26 | contains "40000000000"
C09 | line | T5\cl133_dev_to_241_and_783\deploy\code\run_cl133_b1.py | 125 | contains "'h5_limit_bytes': plan['limit_bytes'], 'reservation_bytes': plan['limit_bytes']"
C10 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 20 | contains "约 41.4 GB"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb_make_plan.py | 72 | contains "new.update({'expected_scene_count': len(scenes), 'output_root'"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6207_10.4.42.241\stdout.txt | 166 | contains "controls PASS 8 FAIL 0"
C13 | sha | T5\cl999_heldout_protected_build_prep\exec_build\WALK_CL999B_SUPP03.md | 8988cdb3e9c4d90caa78f99f12265d7f181943caa6b27f5d425166bb145023f5
C14 | output | T5\cl999_heldout_protected_build_prep\exec_build\CLAIMS_REPORT_CL999B_SUPP03.txt | regex ^RESULT: PASS$ | exactly 1
C15 | output | T5\cl999_heldout_protected_build_prep\exec_build\CLAIMS_WALK_CL999B_SUPP03.txt | regex ^RESULT: PASS$ | exactly 1
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6206_10.4.42.243\stdout.txt | 176 | contains "controls PASS 23 FAIL 0"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6208_10.4.42.241\stdout.txt | 97 | contains "partial_elig:"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | 85 | contains "names of the entries of one directory only"
N01 | nocode | gate table and scope of the supplement
N02 | nocode | my rulings on the count difference, the writer's byte limit and the comment line, with reasons in the sentences
N03 | nonacceptance | the failing cases belong to the executor's own acceptance plan; this supplement names the cases that should be refused only as properties
```
