# 走查表 CL1199：118 上 07 的零幅 N1，243 上 06 的零幅 N2（无标签、候选件）

Tier 2 - 判错的代价：118 两张卡白跑半天，243 一张卡白跑一天多；恢复途径：零幅度，不读标签，只写新文件，错了重跑 [N01]。
Action: none

写于 2026-12-14 18:00，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

我读了全文的：两套的起跑、再起、让卡、进度脚本，118 的作业、整片、每片核对、存放、合计，243 的切换脚本、配置、运行程序、核对、合计 [C01][C02][C03][C04][C05][C06][N01]。

## 一、118，NDPNet 07 的零幅 N1

| 步 | 在哪、哪一行 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 | 起跑脚本 4、6 [C10] | 会话名、新目录在不在 | 新目录 | 已有 | 拒绝，卡没有碰 | 118 上换目录名走过 [C20] |
| 2 | 起跑脚本 1489–1609 [C11] | 压缩包，118 个文件的摘要 | 代码、片单、进程数 | 有一个不符 | 停。目录已建，再挂会被第 1 步拒绝，要报我 | 换掉一个摘要就拒绝 [C21] |
| 3 | 作业 90 [C12] | 零幅 N2 的结束行 | 无 | 到 12-20 零点还没有 | 不起 | 替身和 118 上都走过 [C22][C20] |
| 4 | 作业 91 | 网盘 | 目录 | 网盘不让建 | 停 | 118 上走过 [C20] |
| 5 | 作业 84、69 [C13] | 正幅作业的要卡文件 | 无 | 正幅在做 | 不起新片，手上的做完 | 118 上走过 [C23] |
| 6 | 作业 85 [C14] | 两窗，真模型 | `done/card_*` | 一行超过 1e-3 m，或首选不同 | 退 40，两张卡都不再起新片 | 处理器走过；**卡上没有走过** [C24][N01] |
| 7 | 整片 46 到 63 | 一片的窗，权重，S0 | 内存里的库，核对过再上网盘 | 程序出错再试一次；显存不够最多等十次 | 键、身份、值不过就整个停 | 处理器上两窗走过；整片大小没有走过 [C24][N01] |
| 8 | 作业 93；合计 | 48 份记录，48 个文件再读一遍 | 合计件 | 行数、窗、摘要不对 | 停，不写完成标记 | 处理器上用小文件走过 [C24] |

**和正幅抢卡：** 两个作业都是每 60 秒看一次零幅 N2 的结束行。正幅三个条件先已齐了的话，它同一分钟就放要卡文件 [C15]；这个作业最多做完开头两窗，就在第 5 步让出来 [C13]。`BASELINE` 晚到的话，最多有一轮手上的片和正幅同卡：一片约 34 到 37 分钟 [C25]，卡 1 上两个进程若慢，最长约 88 分钟 [C25]。

## 二、243，NDPNet 06 的零幅 N2

| 步 | 在哪、哪一行 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 | 起跑脚本 5–7 [C30] | 会话名，N1 作业的程序清单 | 新文件夹 | 已有，或清单不是批准的那份 | 拒绝 | 243 上用替身走过 [C40] |
| 2 | 切换 32、33 [C31] | 06 零幅 N1 的合计 | 无 | 到 12-21 还没有；合计不好 | 不起，N1 照跑 | 替身 [C41] |
| 3 | 切换 36 [C32] | N1 的会话 | 自己写的让卡文件 | 别人先放了让卡文件 | 退 91，不动别人的文件 | 替身 [C41] |
| 4 | 切换 37 [C33] | N1 日志的最后一条结束行 | 无 | N1 以别的码结束 | 退 54，不起 | 替身 [C41]；**见下面的空档** |
| 5 | 切换 39 到 41 [C34] | 两窗，真模型 | `START_OK` | 四个计数有一个不是 0 | 把卡还给 N1，退 60 | 核对程序在处理器上核过真前向；**卡上没有走过** [N01] |
| 6 | 切换 42；运行程序 | 48 片，一个进程 | 每片的核对和逐行数 | 一片两次失败；核对不过 | 停，把卡还给 N1 | 与正在跑的 N1 是同一份程序 [C35] |
| 7 | 切换 45 | 批准过的再起脚本 | N1 接着做 07、08 | 再起失败 | 退 61，卡空着，要有人看 | 替身 [C40] |

**一处空档，不挡批准** [N01]：真日志里现在还没有 N1 的结束行。切换脚本找结束行时，会把 N1 开头抄进去的那一句 `JOB_END rc=0` 当成结束行，读成 0 [C36]。N1 正常退出时会写自己的结束行，排在它后面，读数就对 [C37]。只有一种情形会错：N1 没有写结束行就没了，比如机器重启。那时 N2 照样能起，但第 7 步会以为 N1 已经全部做完，不再起它，卡会空着 [N01]。所以批件里要求执行方在 N2 结束时看一眼 N1 的会话 [N01]。

**没有走过的行：** 一的第 6 步、二的第 5 步，都是真模型第一次上卡，两处都先走两窗、超限就停。后面没有不退还的东西 [N01]。四个窗前两名的分数差都大于 1e-4，不会因为近并列在这里误停 [C38]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\arm118_ndp07_02.sh | 456de18e135cdb987393f6c2a07f06d062b9ee4364232161b26f4ea1192d2f97
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | cd06588900edd0b2d9904ba9b43f02a839a8256a887b60304e20902971fba897
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\run_ndp.py | 8aaf073c857a0acedb5569e14529bdce30b3bd45376566fa763833f31005ebea
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\arm243_n2_06_02.sh | 0fdc66053b629f3103ae1e2c8a11852fdc01f2c91c856c49af29d52f8693657c
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | c9eee9ec911438119868dfe3567a9922a98f8402a8e1738e632000c74a21ced3
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\arm118_ndp07_02.sh | 6 | contains "REFUSED: $J exists"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\arm118_ndp07_02.sh | 1609 | contains "sha256sum -c --quiet SUMS"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 90 | contains "until n2_over"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 69 | contains "give_way "$tag""
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 85 | contains "&& rc=40"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 87 | contains "WANTS_CARDS"
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^PC_END .* EXIT 0$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^lists/s21\.txt: FAILED$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\outputs\test_ndp_job_02.txt | regex ^RESULT PASS cases failed 0$ | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^2026-12-14T17:40:39\+08:00 GOES_ON with 20261007_s01$ | exactly 2
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_test_01 | regex ^PC_END .* EXIT 0$ | exactly 1
C25 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex smallest 33\.7 largest 36\.9 . two processes on one card at the gain 0\.84: largest 87\.9 | exactly 1
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\arm243_n2_06_02.sh | 6 | contains "REFUSED: SUMS is not the approved one"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | 33 | contains "the total of N1 $SEED is not good"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | 36 | contains "YIELD_WRITTEN the shards at work are finished first"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | 37 | contains "the N1 job ended otherwise"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | 41 | contains "the start check gave"
C35 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex ^OK +243 the script asks for the approved SUMS; programs on the PC equal it | exactly 1
C36 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex ^OK +243 KNOWN GAP: the real log has no end line of N1 yet and the switch would read 0 | exactly 1
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 81 | contains "JOB_END rc={rc}"
C38 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex ^OK +start windows that are near ties by the line 1e-4 of CL1197 . observed \[\] | exactly 1
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\rehearse243_02.txt | regex ^EXIT_REHEARSAL 0$ | exactly 1
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^cases 18 failed 0 RESULT PASS | exactly 1
N01 | nocode | 统筹的判断、范围与未走过的事项
```
