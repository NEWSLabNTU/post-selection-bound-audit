# 批准 CL1175：C-train 现在就续跑；118 再下一项（DenseTNT 主账本重写）按摘要批准，现在就挂；243 要的 NDPNet 07 账本路径

Tier 2 - 判错的代价：118 两张卡按错的条件白跑，最多约 21 卡时；恢复途径：只写新目录、零幅度、不读标签，错了重跑 [N01]。
Action: approve T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh

写于 2026-12-14 12:13，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1167 回报的会话（NDPNet和DenseTNT训练准备（2））[C01]。

SUPERSEDED-OK ssh_log.py 243 的连接工具一直是这一份，同目录里名字相近的文件是别的任务留下的副本，不用 [N01]。

转发即可执行 [N01]。**先做第 1 节，卡从 11:14 空到现在** [C02]。

## 0 统筹的差错

- 我批 C-train 时写了八个 Python 程序没有读，却没有要求先在处理器上把 100 片走一遍。这一步只要 35 秒 [C03]，漏掉它换来两张卡空了近一小时 [N01]。以后凡是按摘要批准的全量作业，我先要一份“全部真输入走过一遍”的记录，再批 [N01]。
- 07 的账本在另一个目录，我 CL1169 的访问块里写过，CL1167 漏写了 [C04][N01]。

## 1 C-train：现在就续跑

- 两处改动我逐行对过旧文件：`dense_input.py` 只改了与包逐位核对的函数，`ego_arrays.py` 只改了未来点的差限；写进产品的数组没有动 [C05][C06][N01]。等待程序与作业脚本仍是批过的字节 [C07]。
- 100 片、36,854 条记录全过，15 种情形都对 [C03][C08]。10 条只有包能看出无效的记录，我接受，验收时列出 [C03][N01]。
- 你按工程问题处理是对的。**以后这一类（只改自己的核对、产品不变、全部输入走过）改完就续跑，不用等我** [N01]。

## 2 118 再下一项：按摘要批准，现在就挂

| 文件 | 依据 |
|---|---|
| `scripts\arm118_main_03.sh` | [C09] |
| `code\main_job.sh`、`code\check_main.py`、`code\total_main.py` | [C10][C11][C12] |
| `scripts\again118_main_03.sh`、`scripts\yield118_main_03.sh`、`scripts\progress118_main_03.sh` | [C13][C14][C15] |
| 入口 r4，没有改 | [C16] |

走查表与证据清单已出，没有挡批准的行 [C17][C18]。两处我都同意：按卡分开等，不等全部结束；`/` 不足 30 GB 就原地等 [N01]。

条件 [N01]：

1. 零幅度、不读标签、候选件。不替换 133 的正式账本，不进读取线。
2. C-train 先于它。C-train 任一张卡没有正常结束、要重做，就先放让卡文件，等正在跑的片做完，把卡还给 C-train。
3. 08 那一颗如果因为盘不足等了 2 小时以上，报我。搬走零幅 N1 那 29.75 GB 现在不做：删本地要负责人写明主机和路径，眼下放得下两颗 [C19]。
4. 交回：每颗一完就报一次，不等三颗齐。

## 3 正幅噪声：今晚就要能定，请提前备料

同意你说的，现在不请负责人签。但不等三颗齐，**拿 06 一颗的表就够定** [N01]。时间是这样算的：正幅每颗约 41 卡时是一张卡一个进程的速度 [C20]，按两个进程的速度折算约 27 卡时，三颗两张卡约 40 小时 [C21][N01]。这是估计。晚定一天，就压到 12-20 的线上 [N01]。

06 那颗写完后两小时内交我一份，含四样 [N01]：

1. **118 对 133 的差，06 全部动作**，按 S0、D、R、O 分开：超过 1e-3 m 的行数与窗数、最大差、首选不同的行数、首选模态 30 帧平均位移差的分位数。133 的行从哪里读由你提出，要碰访问块以外的路径先报。
2. **把要签的事拆成两件写。** N1、N1b 减的是每窗的原生输出，118 上三颗全部窗的原生行早就有，零幅 N1 每一行都与它逐位相同 [C22][C23]；所以这一件不必等主账本重写。N2 的闸 V 要对全部动作，才用得上这次重写 [C24]。请你对着登记条文核这个拆法，错了直说 [N01]。
3. **盘怎么放。** 正幅每颗约 61 GB [C25]，118 的 `/` 现在只有 55.5 GB [C19]，放不下一颗。写清分片写完就搬、搬去哪、核什么，以及哪一步要负责人的原话。
4. **118 的再下一项起跑包**，等主账本重写结束就起：零幅 N2（闸 V 那一臂），不读标签，候选件。正幅的包一起备好，只备不挂。

## 4 243：07 的正式原生行

- 目录：243 上的 `/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007/` [C26]。只读，写进下面的访问块。
- 先核同目录的回执 `receipt.json`，64 位摘要照 C26 那一行 [C26]。回执里的权重摘要与你绑定的 07 权重相同 [C27][C28]。
- 账本数据库本身的摘要我没有核过，你读之前先记下字节数与修改时间 [N01]。
- 你多读的 118 上自己的三个目录，我认可，其中两个已补进访问块 [C29]。

**停下来报的：** 挂起脚本拒绝；卡上两窗的核对不过；某一片核对不过；要碰访问块以外的路径；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C30]。

```access
READ   | pc  | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
WRITE  | 118 | /home/thsxw/dense_main118_20261214
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/dense_s0pre118_20261213
READ   | 118 | /home/thsxw/cl1147_118_abd
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
READ   | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
READ   | 118 | /mnt/renegade/thsxw
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
WRITE  | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\DELIVERY_CL1167_118_NEXT_CTRAIN_243_20261214.md | 2ac480fa6618cebd3efd17202512494d0ec978788d672c754416fbda80588612
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_full_read_01 | 21 | contains "2026-12-14T11:14:23+08:00 ALL_END densetnt rc=8 ndpnet rc=8"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\NUMBERS_01.txt | 4 | contains "records 36854 selected 36854"
C04 | line | T5\cl1169_dispatch_ndpnet_derived_export_243_and_transfer_241\DISPATCH_CL1169_NDPNET_DERIVED_EXPORT_243_AND_TRANSFER_241.md | 85 | contains "/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210"
C05 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_06\dense_input.py | 96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11
C06 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_06\ego_arrays.py | dc67be365ec27457c6ba0090ad713c76b32c71ee79bb56a4a8a257091ac99b4a
C07 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_03.sh | c6336a8fefc13579d6a8e6b4a9454f4f511f93767012c011c0e224e8dfc98f3b
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_dry_02 | 40 | contains "ROOTS_OK 100"
C09 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh | 83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42
C10 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a
C11 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463
C12 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\total_main.py | 7071f76db1777f794ce3dd417b5f9c7407015d347f6da9fd937a7fe75973269a
C13 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\again118_main_03.sh | 4fd177d3a2c1826776449d05ead646a663526cce2563fb8a8692763470e4d53a
C14 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\yield118_main_03.sh | 2899030850c19d9bdf9fd6d529b03444ad6ad292a27217320dd218107fb0c6fe
C15 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\progress118_main_03.sh | 139aec6ec8d58f6269f6ee269ecda10b095d88ea39d0766ed893a4937c5ebd9f
C16 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C17 | sha | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\WALK_CL1175_118_DENSE_MAIN_REWRITE.md | 90335f062a9387948c6b69923893faa2f956a2c86717dcd6c21efa80d1a32d01
C18 | sha | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\EVIDENCE_CL1175_118_DENSE_MAIN_REWRITE.md | 7ea38a0fe45789ff8c42f7a84f4f9c8f3d739f12f48a755b0164ad8b671fa231
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\DELIVERY_CL1167_118_NEXT_CTRAIN_243_20261214.md | 56 | contains "够 06、07 两颗"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\READINESS_DENSE_NOISE_118_20261213.md | 70 | contains "**41.00**"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\NUMBERS_01.txt | 1 | contains "per_s_per_card 132.47"
C22 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 32 | contains "S0 取该种子正式账本里的原生输出"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | 1 | contains "rows 2996460 bitwise_equal_118_S0 2996460"
C24 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "闸 V 仍是逐位一致，范围是账本里存的 N2 动作字段"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\READINESS_DENSE_NOISE_118_20261213.md | 59 | contains "正幅 61.08 GB"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 27 | contains "2d76c56ab7caee4bb34e91ec1c8f1c464432f41df9c0a7f830d398cbc4140f96  /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007/receipt.json"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 28 | contains "6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e"
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\records\relay_weights_01.txt | 6 | contains "6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e"
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\DELIVERY_CL1167_118_NEXT_CTRAIN_243_20261214.md | 131 | contains "都是只读"
C30 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C31 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 统筹的决定、要求、估计、范围与未核事项
```
