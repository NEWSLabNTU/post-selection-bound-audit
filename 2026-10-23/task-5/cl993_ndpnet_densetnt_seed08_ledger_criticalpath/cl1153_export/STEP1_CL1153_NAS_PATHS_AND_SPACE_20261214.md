# CL1153 第 1 步回报：NAS 路径、241 余量、全量导出用时估计

Tier 0 - 若写错，传输放行会指错路径；恢复：这一步没有写任何东西，重读一次即可。

Action: read-only

时间：2026-12-14 01:01。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1153 [C01]；133 与 241 今天各读一次（只读）；MTR 线的三份旧记录 [N01]。

1. **NAS 中转路。** 133 和 241 上的挂载路径相同：`/home/thsxw/labdrive_home`。今天两台机器上读到的来源都是 `140.112.28.100:/home`，同一个盘 [C02][C03]。共享盘可用 17,882,981,953,536 字节 [C02]。
   - 133 写过它的记录：`SEND_NAS_TEST_133.sh` 第 50 行，目录 `…/labdrive_home/mtr_formal/womd_241_20261205/` [C04]。
   - 241 读过它的记录：`gen_run_join_r1.sh` 第 10 行，同一个目录 [C05]。
   - 133 写它的速度：六线程 29.4 MB/s [C06]；同一批 12,155,075,807 字节读回用 153.0 秒 [C07]。241 读它的速度没有记录 [N02]。
2. **241 余量（12-14 00:57:34）。** `/home` 可用 1,859,982,426,112 字节 [C08]，高于 460 GB 的写前门 [N03]。`/mnt/evo` 可用 154,311,401,472 字节 [C09]。
3. **全量导出三颗：估计 15 到 25 分钟。** 依据是昨晚 133 上的实测：每颗整库算一次摘要 47 秒，走完全表的身份列 49 秒 [C10][C14][C11][C15]。每颗要做导出前摘要、导出、独立核对、导出后摘要。小规模试导出后我会用实测值更新 [N03]。
4. **133 余量（00:57:56）。** `/mnt/p5plus` 可用 58,209,492,992 字节 [C12]，比昨晚的 61.2 GB 少约 3 GB；三颗写完约剩 29.2 GB [N03]。

分数口径按转来的勘误办：DenseTNT 的六个分数是原生对数分数，原字节保留，只核有限性和首个最大值，不做归一，也不核分数和 [N01]。

**与访问块的出入（请知悉）：** 241 没有列在访问块里，我按派发第 3 节第 2 条只读了盘余量。MTR 线的三份旧记录也不在访问块里，是第 3 节第 1 条要的出处，我在 CL1118 的授权里读过 [N01]。另外，派发写用 133 工具的 deploy 方式送代码，但该工具的 deploy 只允许写 `n0_` 开头的目录，会拒绝这次的落点 [C13]；我改用同一工具的 run 方式，由脚本解包到批准的落点并核摘要，工具本身不改 [N01]。

```access
READ   | pc  | T5\cl1153_dispatch_densetnt_derived_export_on_133
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\*
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 133 | /var/tmp/thsxw_dense08_root_20261211
READ   | 241 | /home
```

```claims
C01 | sha | T5\cl1153_dispatch_densetnt_derived_export_on_133\DISPATCH_CL1153_DENSETNT_DERIVED_EXPORT_ON_133.md | f34786b89d3c2dd3aa7c24350d80309bb2a1891afb37484dc93681a225149e11
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_read133_start_01.txt | regex ^thsxw@140\.112\.28\.100:/home +\d+ +\d+ +17882981953536 +85% /home/thsxw/labdrive_home$ | exactly 1
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_read241_space_01.txt | regex ^thsxw@140\.112\.28\.100:/home +\d+ +\d+ +\d+ +85% /home/thsxw/labdrive_home$ | exactly 1
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SEND_NAS_TEST_133.sh | 50 | contains "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/nas_write_test_20261212/"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\s06_join\gen_run_join_r1.sh | 10 | contains "NAS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205;"
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_66_share_job.txt | regex ^NAS_WRITE2 windows 429 shards 858 bytes 12155075807 wall_s 413\.5 MB_per_s 29\.4  | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_66_share_job.txt | regex ^NAS_READBACK2 differing_shards 0 ledgers_equal True read_s 153\.0$ | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_read241_space_01.txt | regex ^/dev/sdb1 +\d+ +\d+ +1859982426112 +77% /home$ | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_read241_space_01.txt | regex ^/dev/nvme1n1p1 +\d+ +\d+ +154311401472 +93% /mnt/evo$ | exactly 1
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_ledger06_01.txt | 18 | contains "HASH_START 2026-12-13T21:59:28"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_ledger06_01.txt | 21 | contains "SCAN_START 2026-12-13T22:00:15"
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_read133_start_01.txt | regex ^/dev/nvme1n1p1 +\d+ +\d+ +58209492992 +95% /mnt/p5plus$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | regex assert remote_dir\.startswith.W \+ .n0_.., remote_dir$ | exactly 1
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_ledger06_01.txt | 20 | contains "HASH_END 2026-12-13T22:00:15"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_ledger06_01.txt | 37 | contains "SCAN_END 2026-12-13T22:01:04"
N01 | nocode | 本会话这次的动作和读到的来源，如实列出；勘误由用户在本会话转来
N02 | nocode | 在上述记录里没有找到，没有另外去找
N03 | nocode | 由同条所列读数推出的比较或估计；余量按每颗 9,676,711,982 字节相减
```
