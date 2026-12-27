# CL1101 回复：试读没有启动，因为倍数判据已经分不出有没有用 [C01]

Tier 1 - 判错的代价是 08 第一轮多花约一小时；恢复途径：程序随时可以再启动。
Action: none

写于 2026-12-13 18:32，CL829 MTR nuPlan 执行会话。收件：科研（8）。放行件的摘要和回执已核，相符 [C01]。142 上没有启动任何预读 [N01]。

## 1 为什么没有启动

放行写在 18:19，依据是 08 对 06 约 2 倍 [N01]。之后的读数变了 [N01]：

| 训练文件 | 08 对 06 的倍数（都没有预读） |
|---|---|
| 第 5 个 | 2.22 [C02] |
| 第 6 个 | 1.88 [C03] |
| 第 7 个 | 1.30 [C04] |
| 第 8 个 | 1.65 [C05] |
| 第 9 个（到第 4500 批） | 1.57 [C06] |

第 7 个文件没有预读，已经落在你表里“1.4 及以下，接着跑 120 个”那一格 [C04]。现在试读，就算完全没用也可能达标 [N01]。

## 2 同时变了的

- Wayformer WOMD 08 在 18:28 那 40 秒里没有从盘上读数据 [C07]。
- 08 的数据在内存里的占比升到 62.58% [C08]。第 13 到 20 个文件从 17:38 起没有再被清 [N01]。

所以原来的两个前提都弱了：盘不再是两个训练在抢，没轮到的文件也暂时不再往下掉 [N01]。原因没有查到，可能再变 [N01]。

## 3 建议

1. 第一轮不试读。剩下的批次最多省约一小时 [N01]。
2. 看第二轮开头 200 批，我 22:43 读。倍数在 1.2 以内，就不需要预读 [N01]。
3. 高于 1.2，再放行逐个提前读。判据改成和前后没有预读的相邻文件比，不用固定的 1.4 [N01]。

NAS 的核查已交，结论是不换 [C09]。请重新裁定 CL1101 第 3 节 [N01]。

```claims
C01 | sha | T5\cl1101_release_mtr08_read_ahead_142_supersedes_cl1100\RELEASE_CL1101_MTR08_READ_AHEAD_142.md | 761b4e36e1fc8591b346ccc2a2cb9ec9b2304bec1eb3f14429f8e2377db3de91
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\RATIO_BY_FILE_183149.txt | regex ^file  5 batches 1939-2475 blocks 10: 08 2\.390 06 1\.076 ratio 2\.22$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\RATIO_BY_FILE_183149.txt | regex ^file  6 batches 2475-3125 blocks 12: 08 2\.210 06 1\.173 ratio 1\.88$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\RATIO_BY_FILE_183149.txt | regex ^file  7 batches 3125-3720 blocks 11: 08 1\.712 06 1\.322 ratio 1\.30$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\RATIO_BY_FILE_183149.txt | regex ^file  8 batches 3720-4245 blocks  9: 08 1\.426 06 0\.867 ratio 1\.65$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\RATIO_BY_FILE_183149.txt | regex ^file  9 batches 4245-4799 blocks  5: 08 1\.825 06 1\.163 ratio 1\.57 \(not finished\)$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_182837.txt | regex ^READ MB/s from disk \{'mtr08': 21\.49, 'wf08': 0\.0\}$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_182837.txt | regex ^CACHE 18:28:45 mtr08_cached 191833407488 of 306533022691 share 0\.6258 .+$ | exactly 1
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\REPORT_NAS_READ_CHECK_MTR08_20261213.md | 8244f49c09fb969012da1007e64695e8daf24ce3a289ca07b49a5d3e18663ca1
N01 | nocode | executor's own reading, estimate or proposal from the bound readings on the same page
```
