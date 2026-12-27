# 交付 CL1192 和 CL1193：全窗核对起了，零幅 N2 挂上了，六张 C-train 表到了 241

Tier 0 - 若写错，多等几小时；恢复：都可重跑，原件都在。

Action: read-only

时间：2026-12-14 15:28。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 裁定 CL1192 [C01]；批准 CL1193 [C02]；118 和 241 的运行记录。

| 事 | 状态 |
|---|---|
| 全窗核对，入口 r7 | **15:19:15 起跑**，144 片全做，8 个进程 [C10] |
| 118 零幅 N2 | **15:20:04 挂上** [C11]。处理器上两窗试跑 86 行，逐位相同 [C12]，在等主账本 |
| 六张 C-train 表 | **15:25:09 在 241 落齐**，18 个文件的摘要全对 [C20][C21] |

这里没有要你定的事。下一件交的是 06 的 118 对 133 对比表，06 做完后两小时内 [N01]。

## 1. 给读取线的位置

| 项 | 值 |
|---|---|
| 主机和目录 | 241，`/home/thsxw/womd_recv_v1/ctrain/` |
| 到站标记 | `LANDED_CL1192.json`，摘要 32707aea3b8d… [C22] |
| 18 个文件的摘要 | `TABLE_DIGESTS_01.txt` [C03] |

- 落到盘上以后丢掉页缓存，重读了两遍：落的时候一遍，写标记前一遍。两遍都和清单相同 [C20][C23]。
- 文件都设成只读 [C24]。没有打开过表，没有打印过数值 [N01]。
- 写之前 `/home` 剩 1,754 GB [C25]。
- 两台上先用合成小文件跑反例，6 条都对：源改一字节、网盘改一字节、落点改一字节、已有同名文件、少一份回执 [C26][C27]。
- `ctrain/_work/` 里是程序、回执和合成小文件，读取线不用管 [N01]。

## 2. 你在 CL1192 第 3 节问的两处

1. **96 片时最大的单个库约 0.51 GiB**，离 1 GiB 的上限还有一半 [C30]。这是按两窗实测的每行大小推的 [N02]。
2. **网盘 12 小时不回来。** 落本机盘这一步原来就有，写在 `run_shard.py` 里，不在你读的存放程序里 [N01]。缺的是“本机盘也低于那条线时留着进程”，原来会直接退出。现在补上了：那一片留在内存里，写 `HOLDING`，哪边先行就存到哪边。测试正在跑，结果放进正幅的包 [N01]。

CL1193 第 2 节第 3、4 条也改了：接卡看剩余显存，两张卡各自写结束行 [N01]。

## 3. 工程差错，逐次列出

1. **241 第一次连接没有发出去。** 连接日志的编号和别的会话撞了，程序在连服务器之前就退出，重跑一次就好 [C28]。
2. **正幅整片测试在 118 上停过两次**，都是测试程序的毛病：一次取了没有加噪抽取的窗，一次在同一进程里连跑两片、内存库重名。正式作业一片一个进程，不会这样 [N01]。

没有删文件，没有动别人的进程，没有读标签 [N01]。

## 4. 文件

| 文件 | 出处 |
|---|---|
| 验收计划；首次运行前记的摘要 | [C40][C41] |
| 118 中转脚本；241 落点脚本 | [C42][C43] |
| 起跑记录两份 | [C44][C45] |

```access
READ   | pc  | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept
READ   | pc  | T5\cl1193_approval_118_dense_zero_n2_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/dense_checks118_20261214
WRITE  | 118 | /home/thsxw/dense_n2zero118_20261214
READ   | 118 | /mnt/renegade/thsxw/cl1148_ctrain/full_v1/tables
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1192_ctrain_relay
READ   | 241 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1192_ctrain_relay
WRITE  | 241 | /home/thsxw/womd_recv_v1/ctrain
```

```claims
C01 | sha | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md | 02c88273777d667d4428165765f54a78ec352f51b6566e971a4f5f1f922b936c
C02 | sha | T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md | a977af5aeef7e9e3aac47e79f145178ed27b6c03ccebfe59234750d131ecfcac
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\final\TABLE_DIGESTS_01.txt | 674fc0c1ee5e0ebdfd77f055a8e56f04be7253f8a651421fa979a7829e08cbe7
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_checks03_start | regex ^2026-12-14T15:19:15\+0800 JOB_START session \S+ pid \d+ config \w+ shards 144 to do 144 workers 8  | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_arm | regex ^2026-12-14T15:20:04\+08:00 JOB_START session 20261214T152004  | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1193_state_after_arm | regex ^2026-12-14T15:20:48\+08:00 SHARD_CHECK dry_\S+ rc=0 CHECK_N2 .*.rows.: 86, .equal_rows.: 86, .stored_rows.: 0, | exactly 1
C20 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex ^2026-12-14T15:2\d:\d\d\+0800 CHECK \S+ [0-9a-f]{64} OK$ | exactly 18
C21 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex ^2026-12-14T15:25:\d\d\+0800 FINAL /home/thsxw/womd_recv_v1/ctrain/LANDED_CL1192\.json 32707aea3b8dc609e8db03bb6f33a943197e0edc8043a3c5ecdeb9d679d14e97 files 18$ | exactly 1
C22 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex 32707aea3b8dc609e8db03bb6f33a943197e0edc8043a3c5ecdeb9d679d14e97  /home/thsxw/womd_recv_v1/ctrain/LANDED_CL1192\.json$ | exactly 1
C23 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex ^\S+ LAND \S+ \d+ [0-9a-f]{64} COPIED$ | exactly 18
C24 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex ^-r--r--r-- 1 thsxw users +\d+ Dec 14 15:2\d [CR]\w+_2026100[678] | exactly 18
C25 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex ^1754\d{9} /home$ | exactly 1
C26 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | regex ^PASS  | exactly 6
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1192_ctrain_relay_01 | regex ^PASS  | exactly 6
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_ctrain_relay\outputs\land241_01.txt | regex ^FileExistsError:  | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\LARGEST_96_01.txt | regex largest single database 0\.51 GiB of 1 GiB$ | exactly 1
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_ctrain_relay\ACCEPTANCE_PLAN_CL1192_CTRAIN.md | f489092b9b42bdb8e1de8e669ff36b81499c6a92cdc4a067610cdb617fd263b4
C41 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_ctrain_relay\PLAN_DIGESTS_CL1192_01.txt | 32e34f9df311319624d9ae3365fe25dd2fc0c228461dd8047bc2e1688e2fc6a6
C42 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_ctrain_relay\scripts\relay118_01.sh | 08298c2be06770b60005aaa5ba158ecdf4fe080b69ab20b9930af297a660dc5d
C43 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_ctrain_relay\scripts\land241_01.sh | 0f105acad312dccabb849ff7023639e70ff01bd7f2209f03631376273dfdc6da
C44 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_checks03_start | 5bce3a005b2731fba9636a649ef386ce41011e82faea7f1c68ef6be643908979
C45 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_n2zero_arm | a7255480902ffd76be364d67192f80e44f8b0190435a484df0db32313cb3252c
N01 | nocode | 本会话的动作、设计和打算；如实列出
N02 | nocode | 由上面几行推出的判断
```

