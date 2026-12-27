# MTR nuPlan 08：数据放 lab Drive 用 NAS 读行不行，以及 08 现在的速度

Tier 1 - 判错的代价是 08 换一条更慢的路，多拖几天；恢复途径：全部只读，可以重测。
Action: none

写于 2026-12-13 18:30，CL829 MTR nuPlan 执行会话。收件：负责人、科研（8）。只读核查：没有停 08，没有拷数据，没有往 NAS 写文件 [N01]。

## 1 结论

- **不建议换到 NAS。** NAS 顺序读很快，每秒 91.8 MB [C01]。但训练是随机读小块，8 个读取进程一起只有每秒 6.2 条 [C02]，合每批约 10 秒 [N01]。06 的速度要每秒约 64 到 70 条 [N01]，差 10 倍以上 [N01]。
- **换路径要从头训。** 现有进度和以后的检查点都接不上 [N01]。
- **08 自己已经快回来不少。** 第 3400 到 4350 批平均每批约 1.46 秒，06 同段约 0.99 秒 [N01]。数据在内存里的占比从 17:38 的 47.24% 升到 18:28 的 62.58% [C03][C04]。
- **建议：今晚先都不动，** 不换 NAS，也先不预读。第二轮开头 200 批的速度出来再定 [N01]。

## 2 挂载和读速

- 142 上已挂好：`/home/thsxw/labdrive_home`，走 SSH 文件系统 [C05]，网卡 1 Gb/s [C06]，NAS 还空 17 TB [C07]。
- 测试用 NAS 上已有的 MTR WOMD 训练文件，和 nuPlan 文件同一种格式，每条 0.380 MB [C02]。nuPlan 每条约 0.434 MB [N01]。
- 8 个进程各读一个文件的第二项没有测完：在我自己设的时限内没读出来，程序退出，读取进程都已结束 [C08][C09]。
- 08 每批要从文件里读约 27.8 MB [N01]。每批 1 秒就是每秒约 28 MB [N01]；NAS 随机读实测每秒 2.3 MB [C02]。
- 12-02 测过一次 NAS 和本地差不多：每秒 68.56 对 77.22 条 [C10]。那次只有 1024 条，当时就注明可能全在缓存里 [C10]，不能代表 70 万条。

## 3 真要换的话

- **拷贝：** 306.5 GB，约 1 到 4 小时 [N01]。下限按顺序读速算，上限按 06 检查点“拷过去再读回核对”每个 33 到 36 秒算 [N01]；没有单独测写速 [N01]。
- **对 /tmp3 的影响：** 拷贝要把没在内存里的约 115 GB 从 `/tmp3` 读出来 [N01]，等于做了一遍预读 [N01]。这段时间 08 和 Wayformer WOMD 08 都会受影响 [N01]。
- **要改的：** 入口程序里写死了数据目录 [C11]；配置里 20 个数据目录和挂载项也要改 [N01]。
- **接不上：** 数据目录在续跑核对范围内 [C12]，改了以后旧检查点会被拒绝 [N01]。
- **要重做：** 放行件、MIG 验收、开训前逐文件校验 [N01]。08 已经跑的约 2.5 小时作废 [N01]。

## 4 08 为什么快回来了

18:28 那 40 秒里 Wayformer WOMD 08 从盘上读的量是 0 [C13]；17:38 是每秒 3.67 MB [C14]。盘基本只剩 08 在用 [N01]。第 13 到 20 个文件的占比从 17:38 到 18:28 没有再掉 [C15][C16]。这些是同时发生的，因果没有单独验证 [N01]。

测 NAS 的那 45 秒里，盘仍有 98% 的时间在忙 [C02]。每换一个新文件，开头两三百批还是会慢到 2 秒左右 [N01]。

## 5 训完时刻

- 从第 20 批起的平均直推：250.9 小时 [C17]，约 12-24 凌晨 [N01]。
- 按最近 950 批对 06 的倍数（约 1.48）推：约 12-21 早上 [N01]。
- 06 的速度是 12-18 晚上 [N01]。第二轮能不能接近它，要看一轮读完后数据留不留得住 [N01]。

## 6 预读怎么办

没有跑 [N01]。我上一份更正里写的判据“倍数明显低于约 2 才算有用”已经过时，因为不预读也降到了约 1.5 [N01]。剩下的第一轮最多省约一小时 [N01]。第二轮开头仍明显慢，再考虑逐个提前读 [N01]。

```claims
C01 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_nas08_20261213_182249.txt | regex ^sequential training-00987: 1\.07 GB in 11\.7 s = 91\.8 MB/s; eno1 96\.4 MB/s$ | exactly 1
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_nas08_20261213_182249.txt | regex ^random, 8 readers in one file \(as training does\): files 1, 282 records in 45\.8 s = 6\.2 records/s; stored 0\.380 MB/record, 2\.3 MB/s stored; eno1 2\.4 MB/s; /tmp3 disk busy 0\.98; start-up 20\.6 s$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | regex ^CACHE 17:38:33 mtr08_cached 144802430976 of 306533022691 share 0\.4724 .+$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_182837.txt | regex ^CACHE 18:28:45 mtr08_cached 191833407488 of 306533022691 share 0\.6258 .+$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_survey_nas08_20261213_182150.txt | regex ^/home/thsxw/labdrive_home thsxw@140\.112\.28\.100:/home fuse\.sshfs .+$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_survey_nas08_20261213_182150.txt | regex ^eno1 speed 1000$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_survey_nas08_20261213_182150.txt | regex ^thsxw@140\.112\.28\.100:/home +104T +88T +17T +85% /home/thsxw/labdrive_home$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_nas08_20261213_182249.txt | regex ^rc 124$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_nas08_after_20261213_182756.txt | regex ^none$ | exactly 1
C10 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_06_CL829_NUPLAN_07_08_STORAGE.md | d594969ab61a7a63cc7d16840d2686106334632a85608b7319c589b93ea7e630
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_ordered_data.py | 19 | contains "/tmp3/thsxw_mtr_formal/nuplan_142_inputs"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 343 | contains "if k not in BINDING_OUT"
C13 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_182837.txt | regex ^READ MB/s from disk \{'mtr08': 21\.49, 'wf08': 0\.0\}$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | regex ^READ MB/s from disk \{'mtr08': 12\.03, 'wf08': 3\.67\}$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | regex ^per file share .+ 0\.34, 0\.53, 0\.13, 0\.31, 0\.5, 0\.8, 0\.85, 0\.86\]$ | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_182837.txt | regex ^per file share .+ 0\.34, 0\.53, 0\.13, 0\.31, 0\.5, 0\.8, 0\.85, 0\.86\]$ | exactly 1
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_disk08_20261213_182814.txt | regex ^08 from batch 20 to 4386: 2\.0475 s/batch; 06 same 1\.1327; linear 40 epochs 250\.9 h$ | exactly 1
N01 | nocode | executor's own reading, arithmetic, estimate or proposal from the bound readings on the same page
```
