# 把关记录 CL999A 补充 04：交接物已按摘要复制、封存目录已复原；r3 与真实配置在配置阶段通过，收

Tier 1 - 判错的代价是正式运行用错交接物或配置；恢复途径：本轮没有前向与封存，可重做。
Action: none
写于 2026-12-08 11:31，会话「留出线7b」。被审交付 `exec_glue\supp04\REPORT_CL999A_SUPP04.md` [C01]，回执 PASS [C02]。[N01]

| 项 | 依据 | 结果 |
|---|---|---|
| 交接物复制件摘要 | 三次原始记录各有 DIGEST MATCH 与 RESTORE OK [C03][C04][C05] | 成立 [N01] |
| 封存目录复原 | 复原后目录 0、文件 000；修改时间不变，状态改变时间变为 12-08 10:54 前后 [C06][C07] | 成立；状态改变时间的变化进 EVIDENCE 并在下次推送披露 [N01] |
| r3 只改两处 | 逐行差异 [C08]：真实模式钉住三张已发布回执的文件摘要，h5 须等于 realbind 的开发集 H5；替身模式维持为空 | 与补充 03 的 P1 一致 [N01] |
| P3 | 配置阶段通过；配置摘要与 16 个文件摘要各改一位都被拒；P1 三个必败情形都被拒 [C09][C10] | 成立 [N01] |
| P4 | 15 条分支，两条只能在正式运行核实：拒读探针、窗口集合相等 | 两条都在封存之前，失败只是换新根重跑；写进 WALK [N01] |
| 偏离 | 摘要不符时改为把复制件设 000（包装器不许删）；复原 stat 先文件后目录 | 都在补充 04 的意图之内，接受 [N01] |

决定：收。下一步写正式运行的 WALK、EVIDENCE 与派发，送 GPT 侧跨模型族审。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\REPORT_CL999A_SUPP04.md | 8e24c86dde8e2f4eeaeb92fbbedd2dd9363ff13f0e44b71dd7aa9380ceca204f
C02 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\CLAIMS_REPORT_CL999A_SUPP04_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | regex ^RESTORE OK$ | exactly 1
C04 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6469_stdout.txt | regex ^RESTORE OK$ | exactly 1
C05 | output | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | regex ^RESTORE OK$ | exactly 1
C06 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6468_stdout.txt | 11 | contains "after <SD>: mode 0 owner thsxw size 4096 mtime 2026-12-06 14:01:53"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6470_stdout.txt | 11 | contains "ctime 2026-12-08 10:54:57"
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\DIFF_apply_heldout_r2_to_r3.txt | 0ba3435cdb68e518d7c3331fa5181ffa8f4e9f475cc452717c9547057c6b69e8
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 80 | contains "CHECK P3 PASS"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\supp04\records\ssh_6474_stdout.txt | 34 | contains "real-mode receipt is not the published receipt 2a6ee6a9"
N01 | nocode | reviewer gate record of CL999A supplement 04: check table and decision
```
