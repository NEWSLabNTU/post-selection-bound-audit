# 走查表 CL1175：118 上 DenseTNT 主账本整套重写（零幅度、无标签、候选件）

Tier 2 - 判错的代价：118 两张卡按错的条件白跑，最多约 21 卡时；恢复途径：只写新目录、零幅度、不读标签，错了重跑 [N01]。
Action: none

写于 2026-12-14 12:12，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

我读了全文的：挂起脚本（除去压缩包那一段编码）、作业、核对程序、合计程序、停后再起与让卡脚本 [C01][C02][C03][C04][C05][C06]。入口 r4 读了头部说明与主程序，模型各类的内部没有重读，它与 118 上 12-13 起用的是同一份字节 [C07][N01]。压缩包解开后的文件由挂起脚本自己按摘要核对 [C08]。

| 步 | 在哪、哪一行 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 | 118，挂起脚本 4–7 | 会话名、新目录在不在 | 新目录 | 会话或目录已有 [C09] | 拒绝，什么都没起 | 118 上换了目录名整套走过 [C10] |
| 2 | 挂起脚本 312–355 | 压缩包；41 个文件的摘要 | 代码、摘要清单 | 任一不符 [C08] | 停；目录已建，再挂会被第 1 步拒绝，要报我 | 同上 [C10] |
| 3 | 作业 72–77 | 两窗，只用处理器，真权重 | `done/dry` | 键、身份、值任一不过 [C11] | 作业结束，卡没有碰 | 118 上走过，139 行 [C10] |
| 4 | 作业 15、67 | C-train 的日志，最后一次续跑之后那张卡的结束行 | 无 | 到 12-15 12:00 还没等到 [C12][C13] | 该卡不起，写明原因 | 替身走过；118 上走到“在等” [C14][C10] |
| 5 | 作业 16–19、44–46 | 该卡上不属于本作业的进程 | 无 | 有别人就等，最多 12 小时；查询失败按有人算 [C15][C16] | 该卡不起 | 替身 [C14] |
| 6 | 作业 69 | 每卡先跑两窗，`S0` 与已收下的逐位比 | `done/card_*` | 有一行不同 [C17] | 停，两张卡都不再起新片 | 卡上没有走过 [N01] |
| 7 | 作业 47–61 | `/` 的可用字节；分片名单 | 每片一个结果库与核对件 | 不足 30 GB 就等，最多 12 小时；程序出错重跑一次；核对不过就停 [C18][C19] | 做完的片留着，再起时跳过 | 替身；同卡两个进程跑主臂没有走过 [C14][N01] |
| 8 | 作业 79–80 | 36 片的核对件 | 合计件 | 任一颗行数、窗、`S0` 不对 [C20] | 不写完成标记，报我 | 造的 36 片走过 [C21] |

**等待：** 第 4、5、7 步都有上限，见表。等待开始时没有用掉不退还的东西 [N01]。

**与 C-train 的先后：** 两张卡各等各的，结束行不分成败都算 [C12]。所以 C-train 若中途停下要重做，得先放让卡文件，最多等一片做完 [C22]。这一条写进批准件的条件 [N01]。

**共用的东西：** `/` 被 118 上别的用户写，22 分钟里少过 23.7 GB [C23]。本作业每片开始前都看，不够就等，不会把盘写满到线以下太多 [C18]。

**没有走过的行：** 第 6 步和第 7 步的卡上部分。它们后面没有不退还的东西，不挡批准 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh | 83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\total_main.py | 7071f76db1777f794ce3dd417b5f9c7407015d347f6da9fd937a7fe75973269a
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\again118_main_03.sh | 4fd177d3a2c1826776449d05ead646a663526cce2563fb8a8692763470e4d53a
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\yield118_main_03.sh | 2899030850c19d9bdf9fd6d529b03444ad6ad292a27217320dd218107fb0c6fe
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh | 355 | contains "sha256sum -c --quiet SUMS; echo "DIGESTS_OK 41 files""
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh | 6 | contains "REFUSED: $J exists"
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1167_rehearse_end_02 | 8eb7a7b1d494f13060fc3690063d86f1f33651c751724df0616abfeb0e89a902
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 76 | contains "JOB_END dry run rc=$rc"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 15 | contains "WAIT_START resume"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 12 | contains "2026-12-15T12:00:00+08:00"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\outputs\test_main_job_05.txt | 39 | contains "RESULT PASS cases failed 0"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 16 | contains "a failed query counts as one"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 45 | contains "-ge 720 ] && return 10"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 69 | contains "start check $1 rc=$rc"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 48 | contains "LOW_SPACE"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 59 | contains "RETRY $tag"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 80 | contains "total_main.py"
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\outputs\test_total_main_01.txt | 965d2d0b755577c930654e7127fff66af31a6bc1fb41f40b81949b54fa8ad33f
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\yield118_main_03.sh | 2 | contains "gives both cards back at the next shard end"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\NUMBERS_01.txt | 2 | contains "swing_GB 23.66"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
