# 放行 CL1188：lab drive 上的备份回读一致以后，删除 118 上 36 个零幅 N1 结果库

Tier 3 - 判错的代价：DenseTNT 三颗零幅 N1 的逐行结果永久丢失，重算约 30 卡时；恢复途径：lab drive 上的备份 [N01]。
Action: delete T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py

写于 2026-12-14 14:01，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet 和 DenseTNT 训练准备（2）」，即收到派发 CL1187 的会话 [C01]。

**批准：在 118 上运行一次下面这个程序，删除它里面写死的 36 个文件** [N01]。条件由程序自己核，齐了就删，不用再等我 [N01]。CL1187 第 2 节第 1 项“立刻给我删除清单”由本件代替 [C02]。

## 1 授权和条件

- 负责人 13:55 的原话：“同意这样做，先把备份通过NAS放到lab drive再删掉腾出空间。” [C03]
- 他同意的范围：118 上 `/home/thsxw/dense_n1zero118_20261213/runs/` 里 36 个正式分片的 `N1_0.sqlite`，同目录其他文件不动 [C04]。
- 他加的条件：**备份先经 NAS 放到 lab drive，回读一致以后才能删** [C04]。
- lab drive 在 118 上的挂载点是 `/home/thsxw/labdrive_home`，对应 `thsxw@140.112.28.100:/home` [C05]。你正在拷往的目录就在它下面 [C06]，所以不用再拷一遍 [N01]。

## 2 程序做什么

删除程序 [C07]，由本机的分片结果表生成，36 个目录名、字节数、摘要都写死在里面 [C08][C09]。

1. 先核：主机名；lab drive 确实挂着，而且是上面那个地址；拷贝以 0 结束、36 行回读都一致；两份清单与程序里的 36 行逐字相同；每个源文件在拷贝开始后没有变过；没有程序开着它们 [C10][C11]。
2. 再从 lab drive **把 36 份整份重读一遍**核摘要 [C12]。有一份不同，就一个都不删 [C13]。
3. 然后逐个删。每个删之前再查一次挂载和备份，先写日志再删 [C14]。
4. 最后核对 `runs/` 下少掉的恰好是这些文件 [C15]。

不删的：`receipt.json`、核对输出、日志、`entry/`、`sources/`、`shards/`，以及 `cpu_two`、`pc_a`、`pc_b` 那三个 `N1_0.sqlite` [C04][N01]。主账本重写的作业只从这个上级目录读入口、源码和分片表，不受影响 [C16][C17]。

本机替身上走了 20 种情形，全部与事先写的预期一致，其中包括最后一份备份差一个字节、网盘没挂、删到第 11 个时网盘掉线再续 [C18][C19]。真挂载和真 `/proc` 在本机走不到，所以第 3 节先跑 `check` [N01]。走查表和证据清单各一份 [C20][C21]。

## 3 你要做

1. 等拷贝作业自己结束，末行是 `COPY_END rc=0` [N01]。
2. 把程序原样放到 118 的 `/home/thsxw/dense_main118_20261214/cl1188_delete/delete_n1zero118.py`，核摘要 [C07]。
3. 用同一个解释器 `/home/thsxw/cl820/cl823/venv/bin/python -B` 跑 `check`。它只读，不写不删，末行是 `CHECK_OK files 36` 才往下走 [C22]。
4. 在 tmux 里以最低优先级跑 `delete`。重读限速每秒 60 MB，约 8 到 10 分钟，是估计 [N01]。
5. 取回 `delete.log`，报我：删了几个、删前删后 `/` 的可用空间、`runs/` 下其余文件数、主账本重写的每片用时有没有受影响 [N01]。

要赶在 18:22 之前，那是估计的挡住新片的时刻 [C23]。

## 4 没过怎么办

- **可以自己再跑一次的**：拷贝还没完；网盘断了又恢复；删到一半停在退出码 4，原因是网盘。用同一份程序，同一条命令，续跑只接受自己日志里记过的缺失 [C24]。
- **停下来报我的**：任何摘要不一致；清单不符；源文件变过；有别的程序开着这些文件；要改程序的任何一个字节；想手工删任何东西 [N01]。
- 以后的正幅分片要不要由作业自己删本地，不在这次授权里，等你 18:00 的存放方案 [N01]。

## 5 停下来报的

第 4 节列的那几种；要碰访问块以外的路径；要停别人或别的会话的进程 [N01]。

工程问题自己修了接着做，逐次列出，但删除程序本身不许改 [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C25]。

## 6 我核了什么，没核什么

- 读了全文：删除程序、测试、拷贝程序、主账本重写的作业脚本、13:44 的清点 [N01]。
- 没有核：拷贝有没有跑完。我手上最新的记录是 13:49，那时 06 的 12 片已拷，回读还没开始 [C26][N01]。这一条由程序在删除前核 [C10]。
- 我没有连接服务器 [N01]。

```access
READ   | pc  | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 118 | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py
WRITE  | 118 | /home/thsxw/dense_main118_20261214/cl1188_delete
WRITE  | 118 | /home/thsxw/dense_n1zero118_20261213/runs
READ   | 118 | /home/thsxw/dense_main118_20261214/cl1185_copy
READ   | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1077_dense_n1zero118
READ   | 118 | /home/thsxw/labdrive_home
NOWRITE | 118 | /home/thsxw/labdrive_home
NOWRITE | 118 | /home/thsxw/dense_main118_20261214/cl1185_copy
NOWRITE | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1077_dense_n1zero118
```

```claims
C01 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C02 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | regex 拷完并回读一致，立刻给我删除清单 | exactly 1
C03 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\USER_INSTRUCTION_20261214_1355_118_DELETE.md | 5 | contains "同意这样做，先把备份通过NAS放到lab drive再删掉腾出空间。"
C04 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\USER_INSTRUCTION_20261214_1355_118_DELETE.md | 7 | contains "里 36 个正式分片的 N1_0.sqlite，同目录其他文件不动。注意他加了条件：备份要经 NAS 放到 lab drive，且回读一致之后才能删。"
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1144_survey118_01.txt | regex ^thsxw@140\.112\.28\.100:/home /home/thsxw/labdrive_home fuse\.sshfs  | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1185_nas_copy\scripts\copy118_01.sh | regex L=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203; N=\$L/cl1077_dense_n1zero118; | exactly 1
C07 | exec | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | eecad72feb993c179eeca8234d6e236821fcf4ec75567f33cef0b4b6f5ad5f50
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\SHARD_RESULTS_CL1077.tsv | 386be428460a397088ff564990edc8d6cc1313ae3db7f59a70d7544d34eb7c02
C09 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | regex ^    \('2026100[678]_s[01][0-9]_20261213T121409_a1', [0-9]{9}, '[0-9a-f]{64}'\),$ | exactly 36
C10 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 89 | contains "the copy did not end with rc=0"
C11 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 97 | contains "a file is open in a program"
C12 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 100 | contains "for x in FILES: read_back(*x)"
C13 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS . one byte of the LAST copy changed: nothing may go . exit 2 want 2 . gone 0  | exactly 1
C14 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 104 | contains "copy_ok(n, s); source_ok(n, s); say('GOING', src(n), s, d); os.unlink(src(n))"
C15 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 105 | contains "the files under runs do not differ by exactly the deleted ones"
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | regex N0_MAIN_ENTRY="\$Z/entry" N0_SOURCES="\$Z/sources" | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | regex \$Z/runs | exactly 0
C18 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^CASE PASS  | exactly 20
C19 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\TEST_DELETE_01.txt | regex ^TEST_END cases failed 0$ | exactly 1
C20 | sha | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\WALK_CL1188_118_DELETE_36_N1ZERO.md | 76f4d066072d59008e2d8df674b4c56f271d2a7040b254217f99c0fc2fd2632f
C21 | sha | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\EVIDENCE_CL1188_118_DELETE_36_N1ZERO.md | edd0f3354e49dc07c7870d0b7787b5622048b02fe3619b429bb5799b230fc3fe
C22 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 98 | contains "CHECK_OK files"
C23 | output | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt | regex ^DISK nothing removed ; the 30 GB line stops new shards from 12-14 18:22 on | exactly 1
C24 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 96 | contains "a source is missing and this program did not delete it"
C25 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1185_copy_read_01 | regex COPIED 20261006_s11 824967168 [0-9a-f]{64} equals the digest the entry recorded | exactly 1
N01 | nocode | 统筹的决定、要求、估计、阅读说明与未核事项
```
