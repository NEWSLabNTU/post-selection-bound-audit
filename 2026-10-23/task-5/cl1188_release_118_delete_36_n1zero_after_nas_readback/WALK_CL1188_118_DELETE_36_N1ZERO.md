# 走查表 CL1188：118 上删除 36 个零幅 N1 结果库

Tier 3 - 判错的代价：DenseTNT 三颗零幅 N1 的逐行结果永久丢失，要在 118 上重算约 30 卡时；恢复途径：lab drive 上的备份，或用同一入口重算 [N01]。
Action: none

写于 2026-12-14 14:00，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

我读了全文的：删除程序、它的测试、拷贝程序、主账本重写的作业脚本 [C01][C02][C03][C04]。行号都指删除程序，另外写明的除外 [N01]。

| 步 | 在哪一行 | 读什么 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|
| 1 | 拷贝程序 13–28，已在跑 | 36 个源文件、入口当时记下的摘要 | 源摘要或 NAS 回读不符，退出码 2 或 3 [C05] | 一个都不删 | 真的在 118 上跑，06 的 12 片已拷 [C06]；回读还没看到 [N01] |
| 2 | 87–88 | 主机名、程序里写死的 36 行 | 主机不对，或清单不是 36 个不同的摘要 | 拒绝，没删 | 替身走过 [C07] |
| 3 | 59–61、88 | 系统的挂载表 | lab drive 没挂上，或挂的是别的地址 [C08] | 拒绝。防的是“备份其实落在 118 自己盘上” [N01] | 替身走过两种反例 [C09][C10]；真挂载由 `check` 走 [N01] |
| 4 | 89–91 | 拷贝日志的末行、36 行回读、两份清单 | 拷贝没完、不是 0、清单与程序里的不同 | 拒绝，没删 | 替身走过四种反例 [C11][C12][N01] |
| 5 | 93–97 | 每个源文件和备份的类型、大小、真实路径、改动时间、是否同一设备、有没有程序开着 | 任一不符 | 拒绝，没删 | 替身走过 [N01]；设备号和打开清单在替身里是代入的，由 `check` 在真机上走 [N01] |
| 6 | 100–101 | 从 lab drive 重读全部 36 份，逐份核摘要 | 有一份不同 | 拒绝，一个都不删 [C13] | 替身走过，改的是最后一份的一个字节 [C14] |
| 7 | 102–104 | 逐个：再查挂载、备份大小、源文件，先记日志再删 | 中途断挂载或出错 | 停在那一个，退出码 4；已删的都有备份、都在日志里 | 替身走过，停在第 11 个 [C15] |
| 8 | 105–108 | 删前删后 `runs/` 下的文件清单 | 差的不是恰好那几个 | 退出码 4，报我 | 替身走过 [C16] |
| 9 | 92、96 | 中断后再起 | 有源文件不在、日志里又没有 | 拒绝 | 替身走过两种 [C17][C18] |

等待：程序没有等待循环，条件不齐就退出 [N01]。
共用的东西：
- 主账本重写的作业从同一个上级目录读入口、源码和分片表 [C19]。这些在 `entry/`、`sources/`、`shards/`，不在 `runs/` 下 [C20]。
- 零幅 N2 的草稿作业也指向同一个上级目录，我查过它的代码，没有读那 36 个结果库 [C21][N01]。
- 网盘读取限速每秒 60 MB [C22]。

没有走过的：真的 `sshfs` 挂载、真的 `/proc`、真实速度。前两样由 `check` 在删除之前走，它只读 [C23][N01]。

```claims
C01 | exec | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | eecad72feb993c179eeca8234d6e236821fcf4ec75567f33cef0b4b6f5ad5f50
C02 | sha | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\tools\test_delete.py | b9f8c5bf70ef199d952c810d68a1ae8403b2377c54975681dbd28507acfa2200
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1185_nas_copy\code\copy_n1zero.py | 444ace7c80299db9b2db1abe6266615fe9e5a5254e8da21569004cbc9fdf751a
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 7 | contains "Z=/home/thsxw/dense_n1zero118_20261213"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1185_nas_copy\code\copy_n1zero.py | 4 | contains "Exit 0 all 36 equal three ways; 2 the list or a source digest is not as recorded; 3 a read-back differs."
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1185_copy_read_01 | regex COPIED 20261006_s11 824967168 [0-9a-f]{64} equals the digest the entry recorded | exactly 1
C07 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . wrong host . exit 2 want 2 . gone 0 want 0  | exactly 1
C08 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 61 | contains "the lab drive is not mounted as expected"
C09 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . lab drive not mounted, a plain folder in its place . exit 2 want 2 . gone 0  | exactly 1
C10 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . another remote behind the mount . exit 2 want 2 . gone 0  | exactly 1
C11 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . the copy still runs: no COPY_END . exit 2 want 2 . gone 0  | exactly 1
C12 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . one read-back of the copy differs . exit 2 want 2 . gone 0  | exactly 1
C13 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 101 | contains "ALL_36_READ_BACK_SAME"
C14 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . one byte of the LAST copy changed: nothing may go . exit 2 want 2 . gone 0  | exactly 1
C15 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . the mount goes away at the 11th file while deleting . exit 4 want 4 . gone 10 want 10  | exactly 1
C16 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . delete mode on a good tree . exit 0 want 0 . gone 36 want 36 . other files kept True 39$ | exactly 1
C17 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . the same, mount back, started again: the rest goes . exit 0 want 0 . gone 36  | exactly 1
C18 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . a source is missing and not in the log . exit 2 want 2  | exactly 1
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | regex N0_MAIN_ENTRY="\$Z/entry" N0_SOURCES="\$Z/sources" | exactly 1
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | regex \$Z/runs | exactly 0
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | regex \$Z/runs | exactly 0
C22 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | regex RATE = 60e6; | exactly 1
C23 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 98 | contains "nothing written, nothing deleted"
N01 | nocode | 统筹的判断、估计、范围与未核事项
```
