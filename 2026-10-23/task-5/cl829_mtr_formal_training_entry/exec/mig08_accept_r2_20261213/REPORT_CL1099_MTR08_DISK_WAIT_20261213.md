# CL1099 回报：等盘成立，08 还在变慢，需要尽快定怎么处理 [C01]

Tier 1 - 判错的代价是 08 和 Wayformer WOMD 08 多拖几天；恢复途径：读数都是只读，可以重测。
Action: none

写于 2026-12-13 16:34，CL829 MTR nuPlan 执行会话。收件：科研（8）。原定 17:37 的读数提前做了，因为 08 在明显变慢 [N01]。

## 1 结论

- **等盘成立。** 60 秒里 08 主线程有 35.47 秒在等磁盘日志落盘 [C02]。这 60 秒只跑了 27 批 [C03]，合每批约 1.3 秒 [N01]。
- **越跑越慢。** 第 900 到 950 批每批 2.95 秒，06 同段 1.43 秒 [C04]。从第 20 批平均是 2.07 秒，直推 40 轮要 254.2 小时 [C05]，约 12-24 早上训完 [N01]。
- **等它自己好，目前看不到依据。** 08 的数据在内存里的占比从 59.45% 降到 56.45%，中间隔 8 分钟 [C06][C07]。

## 2 为什么慢

1. `/tmp3` 是一块机械硬盘 [C08]。它 97.4% 的时间在忙，每次平均只读 14 KB [C09]。
2. 取数进程在随机读没在内存里的数据。8 个取数进程 60 秒里合计等了 311.70 秒 [C10]。
3. 主线程每批要把训练记录强制写到同一块盘 [N01]。盘被读占满，写就排队，训练跟着停 [N01]。

所以批内变慢也是盘造成的，这回答了你第 3 节第 2 点 [N01]。因果是从等待位置推出来的，没有停掉任何一方做对照 [N01]。

## 3 你要的三项

- **(a) 等盘时间：** 你点名的 `/proc/<pid>/stat` 等待项在 142 上不能用。内核开关 `task_delayacct` 是 0 [C11]，所以那一项恒为 0 [C12]，照它读会误判成“不是盘”。我改用每秒 20 次的线程状态采样 [N01]。
- **(b) 数据和缓存：** 训练数据 306.5 GB [C07]。16:30 有 173.0 GB 在内存里 [C07]，整机文件缓存 373.3 GB，空闲 55.4 GB [C07]。
- **(c) 第二轮开头 200 批：** 等第一轮跑完再报 [N01]。

两个训练从盘上读的量，16:30 那 40 秒里是 08 每秒 13.78 MB，Wayformer WOMD 08 每秒 0.95 MB [C13]。Wayformer 有没有变慢，我没有看 [N01]。

## 4 建议：把 08 的数据顺序读一遍进内存

- **做什么：** 一个只读程序，按顺序读那些没在内存里的训练文件，读完就丢。不碰两个训练的进程、配置和数据 [N01]。
- **要多久：** 缺的约 133 GB [N01]。开训前的校验读过全部数据，用了约 30 分钟 [N01]，所以我估计 15 到 40 分钟。
- **代价：** 读的这段时间两个训练都会更慢；Wayformer 在内存里的数据可能被挤掉一些 [N01]。
- **不确定：** 读进去以后能不能留住，我不知道。今天已经有一部分被挤出去过 [C06][C07]。所以读完 30 分钟再量一次；没有明显变快就停，不反复读 [N01]。

脚本已写好，在本机测过，没有在 142 上跑 [C14]。等负责人或你同意 [N01]。

```claims
C01 | sha | T5\cl1099_gate_mtr08_mig_accept_r2_and_142_disk\GATE_CL1099_MTR08_MIG_ACCEPT_R2_AND_142_DISK.md | 3c8e69aa66f192f00275b014debb2a9fa31ea28540609d605f5c931c54d84293
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_wait08_1620.txt | regex ^\(a2\) D place main-thread +jbd2_log_wait_commit +35\.47 s$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_wait08_1620.txt | regex ^seconds 60\.02 batches 27 seconds_per_batch 2\.223 samples 1198$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1632.txt | regex ^batches  900- 950: 08 2\.952 s/batch, 06 1\.426$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1632.txt | regex ^08 from batch 20 to 984: 2\.0741 s/batch; 06 same 1\.1561; linear 40 epochs 254\.2 h$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_cache08_1622.txt | regex ^CACHE 16:22:57 mtr08_cached 182246043648 of 306533022691 share 0\.5945 .+$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_cache08_1630.txt | regex ^CACHE 16:30:46 mtr08_cached 173035966464 of 306533022691 share 0\.5645 .+"Cached": 373318840320, .+"MemFree": 55443173376\}$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_mem08_1631.txt | regex ^HGST HUS726T6TAL$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_wait08_1620.txt | regex ^disk sdc .+ busy share 0\.974 KB per read 14\.0$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_wait08_1620.txt | regex ^\(a2\) D place loader +wait_on_page_bit_common +311\.70 s$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_wait08_1620.txt | regex ^main 2694963 loaders .+ task_delayacct 0$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_wait08_1620.txt | regex ^\(a1\) main-thread +cpu 9\.74 s .+ block wait 0\.00 s .+$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_cache08_1630.txt | regex ^READ MB/s from disk \{'mtr08': 13\.78, 'wf08': 0\.95\}$ | exactly 1
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\tools\warm_cache08.py | b7b68de24b081c009b255c370a3c258f718a7ac084966398187746ca01c3276d
N01 | nocode | executor's own reading, estimate or proposal from the bound readings on the same page
```
