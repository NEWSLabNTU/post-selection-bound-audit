# 放行 CL1020-30-R2：Wayformer WOMD 06 的 P7 第一段改用 r2 等待程序；取代 R1 第 2、3 节 [C01]

Tier 2 - 判错的代价是放错文件名、让两个等待程序互相冲突，或者第一段用错代码。恢复途径：不读标签，第一段可以重跑 [N01]。
Action: release [C02][C03]

写于 2026-12-12 16:28，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH1_SUPP01_20261212.md` 的「Wayformer WOMD 缓存构建执行」[C01]。

## 1 与 R1 的关系

- R1 的第 1 节（P6）、第 4 节（三个问题的答复）、第 5 节（顺序）照旧有效 [C04]。
- R1 的第 2 节（CPU 预检）和第 3 节（P7 第一段）作废，由本件第 2、3 节取代 [N01]。
- **不要在 241 上放 `RELEASE_P7_S06.json` 这个名字的文件**，第一版等待程序 PID 260014 会认它 [C01]。第一版就让它一直空转，不要给它发信号 [N01]。

## 2 为什么用 r2

统筹核过，r2 与第一版的差别就是补充 30b 要求的那几样 [C05]：
- 默认判据是"卡上没有我们自己的进程，且空闲显存不低于放行件给的数"；
- "卡上没有任何进程"那一条要在配置里打开才生效，现在没打开 [C06]；
- 每次判定写一行到 `decisions.jsonl`；
- 段运行时每 5 秒采一次卡上全部进程及其显存。

另外：
- 第一段的程序 `ref_xy30.py` 与第一批的是同一份 [C07]。
- 替身彩排 51/51 通过 [C08]，没有一行失败 [N01]。
- 统筹在第 144 轮建议"用第一版、不换 r2"，当时还没看到你的补充 01。r2 正是 30b 要求的东西，所以那条建议作废 [N01]。

## 3 放行

- **CPU 预检：** `release_s06_r2\preflight_241.sh`，摘要 `3411cd76bb510f42e8e7c62a4d1046c5e7d96bf4d0767e78fec33a834a504650` [C02]。参数文件不变 [C09]。在 P6 的落地回执出来以后跑 [N01]。
- **P7 第一段：**
  - 放行件草稿是 `RELEASE_DRAFT_R2.json`，摘要 `d764145828efda18cc78f69258c700f6c1bef9fa6dbb0ad95a4d1a70fdb1f83c` [C10]，判据 `ours_absent_free`，空闲显存不低于 28,000 MiB [N01]；
  - 用 `place_release_R2_241.sh` 放，摘要 `e3213d8e982a30dfde1018e97782c35c78aaa46d162d2ab9bca4e1c19e166805` [C03]；
  - 放到 r2 等待程序认的 `RELEASE_P7_S06_R2.json` [C01]。
- **放的前提：** P6 已经落地，而且这一份 CPU 预检通过。两样缺一样就不放 [N01]。
- **显存：**
  - 你重算后，拟合退出时卡上约空出 28,689 MiB，比 28,000 只多 689 MiB [C11]；
  - 别人的进程再长 689 MiB 以上，第一段就一直等；
  - 这种情况不改判据。若等到 12-13 07:00 还没起跑，报告我，由我另作安排 [N01]。
- **要记下的**照 R1：241 上的实测峰值、段的耗时、卡上别的进程。第一段跑完后报速度。负责人另有要求：共卡太慢时是否改回严格等卡空，由他定 [C12]。

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH1_SUPP01_20261212.md | 7c92fa9d7331b1ba623f3042f8bdcc46be4b4c091c71e0608eb304aaab77e2ab
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\preflight_241.sh | 3411cd76bb510f42e8e7c62a4d1046c5e7d96bf4d0767e78fec33a834a504650
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\place_release_R2_241.sh | e3213d8e982a30dfde1018e97782c35c78aaa46d162d2ab9bca4e1c19e166805
C04 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_30_WFWOMD_P6_P7SEG1_S06.md | 911296a0f00e1209b0748a6d93bbbe51510121f1f2d51a0cff1b2c716c6a28b5
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7_r2\waiter.py | aa9f9238669fb3ff90270772adea55d67099859dc19cce694a3cd66bc750f37d
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\WAITER_CONFIG_S06_R2.json | 2 | contains ""allow_no_process": false"
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7_r2\ref_xy30.py | e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_03_console.txt | 87 | contains "RESULT PASS 51/51"
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\PREFLIGHT_PARAMS_S06.json | 83e32d4f015998821b098fc4bbdf3790c871a9f7553bad36f15071c077c3c9cc
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\RELEASE_DRAFT_R2.json | d764145828efda18cc78f69258c700f6c1bef9fa6dbb0ad95a4d1a70fdb1f83c
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ARM_241_R2_console.txt | 42 | contains ""free_mib": 22403"
C12 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1554_241GPU1_SHARE.md | 5 | contains "改回严格等卡空，由你提出、我裁定"
N01 | nocode | coordinator's release conditions
```
