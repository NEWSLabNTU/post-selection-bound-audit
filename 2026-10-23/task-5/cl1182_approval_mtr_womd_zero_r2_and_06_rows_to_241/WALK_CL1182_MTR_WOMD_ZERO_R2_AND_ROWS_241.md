# 走查表 CL1182：241 上换零幅程序、续跑；06 的 8 行正幅在 241 GPU0 起跑

Tier 2 - 判错的代价：零幅段或 8 行正幅算在错的卡上、重了号，或把别的进程挤掉；恢复途径：全是前向，不读标签，按行认领，可重做 [N01]。
Action: none

写于 2026-12-14 13:13，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

这条路上没有不退还的东西：不读标签、不删文件、不发信号 [C01][C02]。服务器现场是执行方的读数，我没有连接 [N01]。

| 步 | 哪一行 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 安装 | 安装脚本 14–16 行 | 旧包清单；有没有程序在用 | 新程序先写成临时名，核过摘要再改名；旧的另存 [C03][C04] | 旧包不符、已装过、在用 [C05] | 拒绝，旧程序不动 | 电脑上 10 例（执行方）[C06]；嵌在脚本里的两个程序我拆出来与 v2 两个文件逐字节相同 [C07] |
| 2 续跑 | 续跑脚本 10–12 行 | `STOP_ALL` 的原文、V 的结果、卡的空闲 | `STOP_ALL` 改名 [C08] | 停因不是 R 的查法、V 没过、原实例还在、空闲不足 | 拒绝，什么也没改 | 同上 [C06] |
| 3 接着算第 750 段 | 认领程序 35–38 行；`zero_queue.py` 270 行 | 同一个令牌给回同一行 [C09]；本卡核对回执重写一次 [C10] | 段文件夹接着写 | 入口核对、V、Top-1 | 该段停，写 `STOP_ALL` | 电脑上 6 例（执行方）[C11] |
| 4 段的核验 | `verify_zero_seg.py` 212–224 行 | 存下的分片 | `R_WINDOWS.jsonl`、`SEG_VERIFIED.json` [C12] | V 或 Top-1 | 停；R 超 1e-3 m 只记 | 电脑上 40 例（执行方）[C13] |
| 5 占 8 行 | `reserve_06.py` 29–53 行 | 表的摘要、锁 | 139 认领表里 8 个小文件 [C14] | 有一行被占、剩下不足 2 行、已占过 [C15][C16] | 一个字也不写 | 241 上用表的副本抢过 [C17] |
| 6 起 8 行 | 起跑脚本 5–9 行 | 整包摘要、本卡核对的摘要 | tmux 会话 `mtr06_pos_rows` | 摘要不符、已在跑 | 拒绝 | 电脑上 8 例（执行方）[C18] |
| 7 每行开算前 | `pos_queue.py` 117–121 行 | 本卡核对、空闲、多物体 WOMD 进程 | 段文件夹 | 等满 6 小时 [C19] | 停下，写停因 | 让位在 241 上碰到过一次 [C20] |
| 8 算的中间 | `pos_queue.py` 31–38 行 | 多物体 WOMD 的进程 | 停止文件，下一窗停，走了接着算 [C21] | 停了却没有停止文件 | 停下报 | 电脑上的例（执行方）[C22] |

**两个程序会不会同时上 GPU0：** 暂停的那个零幅实例靠 `HOLD` 文件停着，不是靠看进程；多物体走了它也不醒，等满 6 小时自己退 [C23][C24]。前提是没有人拿走 `HOLD` [N01]。

**共用的东西：** GPU1 上证书孪生与零幅段并行，孪生会变慢；补满测量时它掉到每秒 2.70 个动作 [C25]。`/home` 有 1.82 TB 空闲，程序的底线是 250 GB [C26][C27]。

**没有走过的行：** 第 3 步在真实段上的续跑、第 6 至 8 步在 241 上算正幅行。后面没有不退还的东西，不挡批准 [N01]。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 11 | contains "Deletes nothing, signals nothing, no labels, no scoring."
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\install_r3.sh | 3 | contains "Starts nothing, no signal, no labels."
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\install_r3.sh | 470 | contains "cp -p zero_share.py zero_share_v1_a757cb5a.py; mv -f zero_share.py.r3tmp zero_share.py"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\install_r3.sh | 14 | contains "echo OLD_PACKAGE_OK"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\install_r3.sh | 15 | contains "REFUSED in use"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records\TEST_INSTALL_PC_01.txt | 19 | contains "TEST_INSTALL_PC 10 of 10"
C07 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\CHECK_CL1182_01.txt | f59d6129f3bf591a500352646367856d56d23a491795af1f08fa2307dfd89ad6
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\resume_241_r3.sh | 21 | contains "STOP_ALL_20261214_R_LIMIT_lifted_by_CL1172"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\claim_row.py | 37 | contains "p.read_text().split"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\build_02\pos06\pkg\host_check.py | 106 | contains "atomic_write_json(out, c)"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records\TEST_RESUME_PC_02.txt | 65 | contains "TEST_RESUME_PC ALL_PASS 6 of 6"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\verify_zero_seg.py | 215 | contains "R_WINDOWS.jsonl"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records\TEST_ZERO_R2_PC_02.txt | 41 | contains "TEST_ZERO_R2_PC ALL_PASS 40 of 40"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\reserve_06.py | 49 | contains "os.O_CREAT"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\reserve_06.py | 46 | contains "len(free) < n + left"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\reserve_06.py | 45 | contains "241 holds rows already"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7760_10.4.42.241\stdout.txt | 7 | contains "REH_RACE lines 48 claimed 36 distinct 36"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\TEST_START_PC_01.txt | 13 | contains "TEST_START_PC 8 of 8"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\build_02\pos06\pkg\CONFIG_POS06.json | 2 | contains "21600"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\READ_PAD2_01.txt | 4 | contains "ZQ_CARD waiting, free 17693 MiB, DenseTNT True"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 37 | contains "stopping at the next window"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\TEST_POS_PC_03.txt | 104 | contains "TEST_POS_PC ALL_PASS 17 of 17"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\w_241_1214_1302.txt | 7 | contains "ZQ_HOLD paused by the file HOLD"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 95 | contains "did not let the next step start for"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\LOOK_241_03.txt | 5 | contains "2.70 per s"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\w_241_1214_1302.txt | 19 | contains "1822497058816 /home"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\build_02\pos06\pkg\CONFIG_POS06.json | 4 | contains "250000000000"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
