# 走查表 CL1193：118 上 DenseTNT 零幅 N2，三颗（零幅度、无标签、候选件）

Tier 2 - 判错的代价：118 两张卡按错的条件白跑，约 10 到 12 小时；恢复途径：只写新目录、零幅度、不读标签，错了重跑 [N01]。
Action: none

写于 2026-12-14 15:16，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

我读了全文的：起跑脚本（压缩包那段我解开求了摘要）、作业、逐片核对、合计、再起、让卡、进度脚本 [C01][C02][C03][C04][C05]。入口 r6 读了它和 r4 的差别全文 [C06]；r4 部分是 CL1175 走查过的同一份字节 [N01]。

| 步 | 在哪、哪一行 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 | 118，起跑脚本 4–7 | 会话名、新目录在不在 | 新目录 | 会话或目录已有 [C07] | 拒绝，什么都没起 | 118 上换目录名走过 [C10] |
| 2 | 起跑脚本 347–391 | 压缩包；42 个文件的摘要 | 代码、摘要清单 | 任一不符 | 停。目录已建，再挂会被第 1 步拒绝，要报我 | 118 上走过，换掉一个摘要就拒绝 [C11] |
| 3 | 作业 80–85 | 两窗，只用处理器，真权重；先造一份主账本再比 | `done/dry` | 键、身份、摘要、值任一不过 | 作业结束，卡没有碰 | 118 上走过，86 行全同 [C12] |
| 4 | 作业 17、74 | 主账本日志里那张卡最后一次起跑之后的 `LANE_END rc=0` [C13] | 无 | 到 12-16 12:00 没等到 [C14] | 该卡不起 | 替身；118 上走到在等 [C10][C15] |
| 5 | 作业 18–21、47–49 | 该卡上不属于本作业的进程 | 无 | 有别人就等，最多 12 小时；查询失败按有人算 [C16] | 该卡不起新片 | 替身 [C15] |
| 6 | 作业 76 | 每卡两窗，对主账本在同一张卡上的两窗 | `done/card_*` | 有一行不逐位相同 [C17] | 停，两张卡都不再起新片 | 卡上没有走过 [N01] |
| 7 | 作业 56–71 | 每片对主账本的同一片；`/` 的余量 | 不同的行、相同行的摘要、核对件 | 主账本那一片还没有；不足 30 GB 就等；程序出错重跑一次；核对不过就停 [C18][C19] | 做完的片留着，再起时跳过 | 替身；真模型只在处理器上走过 [C15][N01] |
| 8 | 作业 87–89 | 36 片的核对件 | 合计件 | 行数、窗、种子不对 | 不写完成标记，报我 | 替身 [C20] |

**等待：** 第 4、5、7 步都有上限。等待开始时没有用掉不退还的东西 [N01]。

**会让 GPU1 空一阵的一处：** 主账本作业先等 GPU0 那条线结束、记一行，再去等 GPU1 [C21]。GPU1 若先做完，它的结束行要等 GPU0 也做完才写出来，N2 在这段时间接不上 GPU1。两张卡从同一个片单里取片，所以最多差一片左右 [N01]。主账本的字节不能动，这次就接受；N2 作业自己也是同样写法 [C22]，后面正幅的包要避开 [N01]。

**共用的东西：** `/` 在 14:22 剩 72.6 GB [C23]。主账本还要写约 32 片，每片约 0.9 GB [C24][N01]；N2 几乎不写 [N01]。

**没有走过的行：** 第 6 步和第 7 步的卡上部分。它们后面没有不退还的东西，不挡批准 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\arm118_n2zero_01.sh | 8f903f1b8e5de0cf487980987db1811d393ff4ac8bbcebd1ad09213cef545c6a
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 55b8152904dd68109d14a469046af5e422a5a5f59d33f2bb7119d94daf9d4f86
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\check_n2.py | ae4c6a52f406444a02c79f295e2dd2724e9904e8eb19f687bb1c307537886f95
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\total_n2.py | 13d039ef6216df661ecdbc4c338cd7267e5f275207f1de01a5c77a91429385ba
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\again118_n2zero_01.sh | a55e6a3e52b376c9990a1e033b17f02846b92bcdd5cf949b59675b423b59f42b
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\R6_DIFF.txt | eabbfa38eb04f35f05c27980acc5d4df225d1dce022dedbc6b54093fb2a8cff8
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\arm118_n2zero_01.sh | 6 | contains "REFUSED: $J exists"
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | regex ^PC_END .* EXIT 0$ | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_rehearsal_01 | regex ^/home/thsxw/dense_n1zero118_20261213/shards/s01\.txt: FAILED$ | exactly 1
C12 | output | T5\cl1193_approval_118_dense_zero_n2_by_sha\CHECK_CL1193.txt | regex ^REH 2026-12-14T14:57:14\+08:00 SHARD_RC .*"rows": 0, .*"equal_rows": 86 | exactly 4
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 17 | contains "LANE_END $1 rc=0$"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 14 | contains "2026-12-16T12:00:00+08:00"
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\test_n2_job_04.txt | regex ^PASS \d\d | exactly 39
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 48 | contains "-ge 720 ] && return 10"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 76 | contains "start check $1 rc=$rc"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 54 | contains "WAIT_MAIN"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 66 | contains "RETRY $tag"
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\outputs\TEST_TOTAL_N2_01.txt | regex ^PASS \w+ exit [02] | exactly 6
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 78 | contains "wait "$p0"; r0=$?; log "LANE_END gpu0 rc=$r0"; wait "$p1""
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 86 | contains "wait "$p0"; r0=$?; log "LANE_END gpu0 rc=$r0"; wait "$p1""
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1188_delete_log_01 | regex DELETE_END rc=0 deleted 36 files 29752688640 bytes; .* free 72645038080$ | exactly 1
C24 | output | T5\cl1193_approval_118_dense_zero_n2_by_sha\CHECK_CL1193.txt | regex ^REH .* 922746880 Dec 14 13:57 main_0\.sqlite$ | exactly 1
N01 | nocode | 统筹的判断、范围与未走过的事项
```
