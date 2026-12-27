# 走查表 CL1195：118 上 DenseTNT 正幅 0.1 m 子集，四条臂、三颗（无标签、候选件）

Tier 2 - 判错的代价：118 两张卡按错的条件白跑，最多约 44 小时；恢复途径：只写新目录、不读标签，错了重跑 [N01]。
Action: none

写于 2026-12-14 16:09，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

我读了全文的：六个脚本、作业、整片程序、每片核对、存放、合计、和试跑比、演练的造法 [C01][C02][C03][C04][C05][C06][N01]。入口 r7 在 CL1192 读过它和 r4 的差别全文 [C07]。

| 步 | 在哪、哪一行 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 | 起跑脚本 4–7 | 会话名、新目录在不在 | 新目录 | 会话或目录已有 [C08] | 拒绝 | 118 上换目录名走过 [C20] |
| 2 | 起跑脚本 1535–1663 | 压缩包；126 个文件的摘要 [C09] | 代码、片单、摘要清单 | 任一不符 | 停。目录已建，再挂会被第 1 步拒绝，要报我 | 换掉一个摘要就拒绝 [C21] |
| 3 | 作业 86 | 零幅 N2 的结束行和合计；`BASELINE` | 无 | 到 12-20 零点没等齐 [C10] | 不起，卡没有碰 | 替身逐样缺过；118 上走过等待 [C22][C23] |
| 4 | 作业 87 | 网盘 | `WANTS_CARDS`、网盘目录 | 网盘不让建目录 | 停，卡没有碰 | 118 上走过 [C20] |
| 5 | 作业 53、80 | 该卡剩余显存 | 无 | 不足 4,000 MiB 就等，最多 12 小时；查询失败按 0 算 [C11] | 该卡不起 | 替身 [C22] |
| 6 | 作业 81 | 两窗，真模型 | `done/card_*` | 四个摘要有一个和批准的试跑不同 | 停，两张卡都不再起新片 [C12] | 卡上试跑走过同一份程序 [C24][C25] |
| 7 | 整片程序 49 | 一片的窗、权重、场景 | 四个库，只在内存里 | 程序出错、限时、显存不够 | 错误再试一次；显存不够最多等十次 | 两窗在卡上走过；整片的大小没有走过 [N01] |
| 8 | 整片程序 54–56 | 内存里的四个库 | 核对结果 | 键、身份、位移、值任一不过；反例没有失败 | 不进网盘，整个作业停 [C13] | 处理器和卡上都走过 [C24][C26] |
| 9 | 整片程序 57–62；存放 37–59 | 网盘 | 网盘上四个库，逐行回读相同 | 网盘不通 12 小时；回读不等 | 转存本机盘；本机盘会低于 30 GB 就留在内存里等 [C14] | 处理器上用替身网盘走过 [C26] |
| 10 | 作业 58–61；合计程序 | 96 份记录，384 个文件再读一遍 | 合计件 | 行数、窗、种子不对，或文件变了 | 停，不写完成标记 | 处理器上用小文件走过；真大小没有走过 [C26][N01] |

**等待：** 第 3、5、7、9 步都有上限，唯一例外是第 9 步“两边都放不下”，会一直留着进程等 [C14]。那时卡上这个进程的模型显存已经放掉，同卡另一个进程照跑 [N01]。

**两张卡各写各的结束行，不再互相等** [C15]。

**共用的东西：**
- 同一张卡两个进程最快：每秒 132.47 次；三个进程反而掉到 77.21 次 [C27]。作业不看卡上有没有别人，所以补位的作业不退出时，正幅会慢下来 [N01]。
- 网盘在 15:43 剩约 17.2 TB [C28]，三颗共需约 240 GB [N01]。

**没有走过的行：** 第 7 步一整片的大小、第 10 步真大小的合计。它们后面没有不退还的东西，不挡批准 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\arm118_subset_02.sh | 07b29035fe61851a06f5cf4fd9108cfc418003e89e41bbc4ac954414e02d6fa9
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\run_shard.py | 5ab2cd5f58ed830db9f5dbf0e48db828e7a55f491ba062bb77e2af544d36e37e
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\check_pos.py | 246af0f71430aacc5ad474225d46d7a21c40ca088694fd439d0e7c6ecf8a02d8
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\nas_store.py | b1d7fa84779e592b2769b90fa5ac4cef616569f389ed7603b6977a849c7dbab5
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\total_subset.py | 8609defbceccb5d9df19248162f22ddf5ed8c4b8209c77c79fc47494bdfa3f7f
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\code\n0_ledger_r7.py | d5cd644b1dd6e7991a25e1657ef054cb2ca824350f4c516637a905c665335420
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\arm118_subset_02.sh | 6 | contains "REFUSED: $J exists"
C09 | output | T5\cl1195_approval_118_dense_subset_01m_by_sha\CHECK_CL1195.txt | regex ^OK +arm entries in SUMS . observed \(126, 106\) | exactly 1
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 15 | contains "2026-12-20T00:00:00+08:00"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 53 | contains "-ge 720 ] && return 10"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 81 | contains "start check $1 rc=$rc"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73 | contains "$S/STOPPED"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\run_shard.py | 42 | contains "in memory: no room on / and not on the lab drive"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 88 | contains "log "LANE_END gpu1 rc=$r""
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^PC_END .* EXIT 0$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^lists/t04\.txt: FAILED$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\test_subset_job_03.txt | regex ^PASS \d\d | exactly 41
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex WAIT_CONDITIONS missing: n2_over baseline$ | exactly 3
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_trial_01 | regex ^RUN gpu[01]_[ab] exit 0  | exactly 4
C25 | output | T5\cl1195_approval_118_dense_subset_01m_by_sha\CHECK_CL1195.txt | regex ^OK +trial was run with the programs of the bundle | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_test_04 | regex ^PASS \d | exactly 38
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^D [23] processes per_s (?:132\.47)?(?:77\.21)? each | exactly 2
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_rehearsal_01 | regex ^ *17203489394688 /home/thsxw/labdrive_home$ | exactly 1
N01 | nocode | 统筹的判断、范围与未走过的事项
```
