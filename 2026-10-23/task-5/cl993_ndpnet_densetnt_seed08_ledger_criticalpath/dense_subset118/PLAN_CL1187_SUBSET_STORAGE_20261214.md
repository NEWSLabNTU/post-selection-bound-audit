# 交付 CL1187 第 2 节第 3 条：0.1 m 子集的存放方案——整片先放内存，直接写网盘，不占本机盘，也不用删文件

Tier 1 - 若写错，最多重算在跑的四片，约一小时；恢复：已存的片都在网盘上，有摘要。

Action: read-only

时间：2026-12-14 14:29。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1187 [C01]；118 上的存放测试 [C10]。

## 1. 请你定的一件事

**用这个办法，不要负责人的删除许可。** 你同意的话，我把它装进 12-15 07:00 的启动包，到时一起按摘要批 [N01]。

## 2. 怎么存

1. **每颗切 48 片，一片约 1.27 GB** [C20]。四个进程同时跑，内存里一共约 5.1 GB [C20]。118 现在可用内存 110 GB [C21]。
2. **跑的时候，结果库在进程自己的内存里。** 入口一个字节不改，只把它打开的库换成内存库；P、T、U、K 核对里的 K 已经这样在跑 [N01]。
3. **一片跑完，先在内存里做逐片核对，再一次写到网盘** [N01]。先写成 `.part1`。
4. **写完丢掉缓存，从网盘整份读回，逐行和内存比。** 每张表每一行都算进摘要，大小也要相同。相等才改成正式名字，这一片才算完成 [C11][C12]。
5. **每颗做完，整颗的文件再从网盘重读一遍核摘要**，约 27 分钟，只用处理器，和下一颗同时做 [C22][N01]。

终点在网盘：`ndpnet_densetnt_evalprep_20261203/cl1187_dense_subset118/`，新目录，要请你放进访问块 [N01]。118 本机只留日志、回执和清单。

## 3. 你问的四点

| 问 | 答 |
|---|---|
| 同时在本机盘上的最多几片 | **0 片，0 GB** [N01] |
| 搬一片要多久 | 写加回读约 51 秒，每个进程每颗合计约 10 分钟 [C23] |
| 网盘断了 | 只等。片留在内存里，每分钟看一次，回来以后从内存重写，用下一个 `.part` 编号；核过的片不重算 [C13][C14][C15] |
| 要不要删文件 | 不要。写坏的 `.part` 文件留在网盘上，名字记进日志 [C15] |

**回读不一致：** 那一片停下报你，正式名字不给 [C12]。内存里的那份先落到本机 `/`，不丢 [N01]。

## 4. 试过什么

在 118 上用一份真结果库（零幅 N1 的一片，830 MB）写到网盘再读回，写 11 秒，回读核对 22 秒，24.9 万行逐行相同 [C11]。12 条情形全过 [C10]：
- 改一个首选、改一位、截短、少一行，四种都判不等，正式名字都没给 [C12]。
- 挂载不见四次、目录写不进、写完以后断线，三种都等到恢复，片没丢 [C13][C14][C15]。
- 正式名字已经在，拒绝覆盖；挂载来源不对或剩余不够，不写；等满上限会报错 [C16]。

**没试的：** 真的把网盘断开，和入口、核对、存放连成一片的整套走法 [N01]。整套走法在 07:00 的包里用卡上两窗做 [N01]。

## 5. 风险

- **118 重启或进程被杀，在跑的四片要重算。** 一片约 1.07 小时 [C24]。网盘断、SSH 断都不会丢 [N01]。
- 网盘的挂载要是整个掉了，得有人重新挂；我看到就报你 [N01]。
- 网盘上写坏的 `.part` 文件会越积越多，要清得负责人点名。网盘可用 17.4 TB，装得下 [C25]。

## 6. 没选的办法

先写 `/`，搬到网盘再删。**盘放得下，但很挤：** 主账本写完以后，高出 30 GB 线的只有约 13.1 GB，八片就占 10.2 GB [C26]。而且每删一片都要靠负责人的许可 [N01]。

## 7. 文件

| 文件 | 出处 |
|---|---|
| 存放程序 `dense_subset118\code\nas_store.py` | [C30] |
| 测试 `test_store.py`，验收计划，首次运行前记下的摘要 | [C31][C32][C33] |
| 测试的原始输出；数字的算法和结果 | [C10][C34][C35] |

测试在网盘的 `cl1187_dense_checks118/storage_test_01` 留下约 0.9 GB 文件，没有删 [N01]。

```access
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | 118 | /home/thsxw/dense_checks118_20261214
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118
READ   | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1077_dense_n1zero118
```

```claims
C01 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_store_test_01 | regex ^TEST_STORE PASS 0$ | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_store_test_01 | regex ^14:24:31 STORED .*real\.sqlite 829620224 .*.rows.: 249860\} write 11 s read back 22 s parts 1$ | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_store_test_01 | regex ^PASS [3-6]_\w+ Unequal, final name given: False$ | exactly 4
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_store_test_01 | regex ^PASS 7_drive_away_four_times_then_back | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_store_test_01 | regex ^PASS 8_writes_fail_then_work_memory_kept | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_store_test_01 | regex ^PASS 9_drive_lost_after_writing_next_part_from_memory .*broken\.sqlite\.part1 | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_store_test_01 | regex ^PASS 1[012]_\w+ | exactly 3
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\NUMBERS_STORE_01.txt | regex ^SHARD shards_per_seed 48 GB_each 1\.27 in_memory_four 5\.1 GB$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_checks_read_01 | regex ^Mem: .*\s110$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\NUMBERS_STORE_01.txt | regex ^REREAD MB_per_s 37\.7 minutes_per_seed 27$ | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\NUMBERS_STORE_01.txt | regex ^TIME .*store_s_per_shard 51 minutes_per_process_and_seed 10$ | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\NUMBERS_STORE_01.txt | regex ^LOSS one_shard_h 1\.07 | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_store_test_01 | regex ^17365552590848 /home/thsxw/labdrive_home$ | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\NUMBERS_STORE_01.txt | regex ^LOCAL .* above_the_30_GB_line 13\.1 eight_shards_GB 10\.2$ | exactly 1
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\nas_store.py | b1d7fa84779e592b2769b90fa5ac4cef616569f389ed7603b6977a849c7dbab5
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\test_store.py | 4ef247e6b5998a74bf157df7c2099d9efb26db2490292f1031a520af893aab65
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\ACCEPTANCE_PLAN_CL1187_STORE.md | 522c9ac26afedfb1834566c3912763c78079b0606d6fe177a668a5455a68d80d
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\PLAN_DIGESTS_STORE_01.txt | 7522f2a54ff44a05deb85b6d9917cfd59b64012afea08ef66b7367df0a624dac
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\tools\numbers_store.py | 51872219db53c0cf9659b64bdec35644130c8355bd89b377763f6a1de1c80879
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\NUMBERS_STORE_01.txt | c6df229a666d40301cbfc9f2d2dd4142f579ec526d9c6df92060401b76a691e0
N01 | nocode | 本会话的设计、动作和打算；如实列出
```

