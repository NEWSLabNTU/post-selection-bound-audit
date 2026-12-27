# MTR nuPlan 08：第 4 节的预读方案作废，改成只提前读下一个文件 [C01]

Tier 1 - 判错的代价是 08 多拖几天；恢复途径：读数都是只读，可以重测。
Action: none

写于 2026-12-13 17:46，CL829 MTR nuPlan 执行会话。收件：科研（8）。只改 CL1099 回报的第 4 节，其余不变 [C01]。

## 1 结论

- **08 还在变慢。** 从第 20 批平均每批 2.24 秒，06 同段 1.13 秒 [C02]。直推 40 轮要 274.8 小时 [C03]，约 12-25 凌晨训完 [N01]。
- **等盘更重。** 60 秒里主线程有 40.08 秒在等磁盘日志落盘 [C04]，16:20 是 35.47 秒 [C13]。盘 98.8% 的时间在忙 [C05]。
- **“一次预读全部”不要用了。** 08 按固定顺序一个文件一个文件地读，提前太早读进内存的会被挤掉 [N01]。

## 2 新查到的

1. **读取顺序固定。** 冻结的样本顺序里，20 个文件各占连续一段，依次走完 [C06]。每个文件约 550 批，文件内部是随机读 [N01]。17:42 它在读第 6 个 [N01]。
2. **没轮到的文件留不住。** 16:30 第 14 到 20 个文件全在内存里 [C07]。17:38 第 15 个只剩 13%，第 16 个只剩 31% [C08]。
3. **刚读过的留得住。** 第 3、4、5 个文件读完后一直是 100% [C08]。
4. **接下来更慢。** 第 7 到 12 个文件几乎都不在内存里 [C08]，要靠随机读 [N01]。

数据占比从 16:30 的 56.45% 降到 17:38 的 47.24% [C11][C12]。内存同时还空着约 100 GB [C12]，所以不是内存装满了；是什么在清缓存，没有查到 [N01]。

## 3 新建议：只提前读下一个文件

- **做什么：** 08 读第 k 个文件时，另一个只读程序把第 k+1 个从头到尾顺序读一遍 [N01]。不碰两个训练的进程、配置和数据 [N01]。
- **先试一个文件。** 量这个文件那约 550 批的每批秒数，和 06 同段比。08 对 06 的倍数明显低于现在的约 2 倍，才接着用；没有就停 [N01]。
- **代价：** 一个文件约 15 GB，读它的几分钟里两个训练会更慢一些 [N01]。
- **不确定：** 是否够快，要试了才知道 [N01]。

程序在本机用小文件测过：只读一个就停、跟着训练往下走、训练没了就停、放停止文件就停，都对 [C09]。没有在 142 上跑 [C10]。等负责人或你同意 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\REPORT_CL1099_MTR08_DISK_WAIT_20261213.md | 40c63d4b400c526606b953497ac1dadbbe9c770d19375a493551fe47be550b61
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_speed08_20261213_173938.txt | regex ^from batch 20: 08 2\.2427 s/batch, 06 same batches 1\.1321, 06 whole epoch 1 1\.0436$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_speed08_20261213_173938.txt | regex ^  linear epoch time 08: 24735 s; all 40 epochs: 274\.8 h \(training batches only\)$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_wait08_20261213_173716.txt | regex ^\(a2\) D place main-thread +jbd2_log_wait_commit +40\.08 s$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_wait08_20261213_173716.txt | regex ^disk sdc .+ busy share 0\.988 KB per read 14\.9$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_order08_20261213_174158.txt | regex ^rows 705832 batches of 64 11029 runs 20 distinct roots 20 read s 99\.4$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_cache08_1630.txt | regex ^per file share \[1\.0, 1\.0, 0\.3, 0\.04, 0\.09, 0\.13, 0\.09, 0\.19, 0\.05, 0\.14, 0\.25, 0\.49, 0\.67, 1\.0, 1\.0, 1\.0, 1\.0, 1\.0, 1\.0, 1\.0\]$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | regex ^per file share \[0\.96, 1\.0, 1\.0, 1\.0, 1\.0, 0\.42, 0\.01, 0\.01, 0\.01, 0\.01, 0\.02, 0\.0, 0\.34, 0\.53, 0\.13, 0\.31, 0\.5, 0\.8, 0\.85, 0\.86\]$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\test_ahead08_174519.txt | regex ^.+"why": "[A-Z_]+"\}$ | exactly 4
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_ahead08.sh | 15e2c524b46486c9383ced635660f61b198983713abc5288c5f9592248674277
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_cache08_1630.txt | regex ^CACHE 16:30:46 mtr08_cached 173035966464 of 306533022691 share 0\.5645 .+$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | regex ^CACHE 17:38:33 mtr08_cached 144802430976 of 306533022691 share 0\.4724 .+"MemFree": 101046198272\}$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_wait08_1620.txt | regex ^\(a2\) D place main-thread +jbd2_log_wait_commit +35\.47 s$ | exactly 1
N01 | nocode | executor's own reading, estimate or proposal from the bound readings on the same page
```
