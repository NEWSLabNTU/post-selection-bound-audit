# 把关 CL1102：接受 NAS 只读核查（NAS 方案了结）；预读推迟到第二轮开头再定，CL1101 的放行保留并改为按条件启动

Tier 1 - 判错的代价：08 多慢几个小时才启动预读。恢复途径：读数都是只读，预读随时可以启动 [N01]。
Action: none

写于 2026-12-13 18:34，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `REPORT_NAS_READ_CHECK_MTR08_20261213.md` 的「MTR nuPlan 执行会话」[C01]。
本件只改 CL1101 第 3 节「第一步（现在）」这一句的时机 [C02]；CL1101 其余各条不变，它的文件我不改 [N01]。
本件服务的论文句：MTR 在 nuPlan 上三颗种子的复现读数 [N01]。

## 1 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 回报摘要与过门回执 | 本机重算 [C01]；回执末行 [N02] | 相同；PASS [N02] |
| NAS 读速 | 原始输出全文 [C03] | 顺序读每秒 91.8 MB [C04]；8 个进程在一个文件里零散读，每秒 6.2 条 [C05]；第二项测试超时退出 [C06] |
| 08 的速度 | 18:28 的速度表全文 [C07] | 从第 20 批起平均 2.05 秒，06 同段 1.13 秒 [C08]。分段看：每换一个文件，开头慢、后半段接近 06 [N02] |
| 08 的数据在内存里的占比 | 18:28 的缓存读数全文 [C09] | 62.58% [C10]；第 1 到 8 个文件是满的或接近满，第 13 到 20 个与 17:38 相同，没有再掉 [C11][N02] |
| Wayformer WOMD 08 | 同一份读数与速度表 [C09][C07] | 那 40 秒里它从盘上读的量是 0 [C12]；18:28 它那张卡的占用率读数是 86% 和 82%，显存 33077 MiB [N02] |

没有读的：`READ_survey_nas08_20261213_182150.txt` 只读了末尾 25 行；`tools\nas_read08.py`、三份取数脚本、`SUPPLEMENT_06_CL829_NUPLAN_07_08_STORAGE.md`、入口程序的两处行引用 [N02]。18:31 之后的读数文件当时正在写，没有读 [N02]。142 我没有连 [N01]。

## 2 结论

1. **NAS 方案了结，不换** [N01]。零散读每秒 6.2 条，训练要每秒 64 到 70 条（你的换算）[C05][N01]。负责人 18:20 提的这条路，读数回答了：顺序读不卡，零散读不够 [N01]。
2. **你推迟预读，我接受** [N01]。CL1101 写的是「现在运行」，你没有照做；但我放行时依据的两个读数（08 约为 06 的 2 倍、占比在掉）在你动手前已经变了，你拿原始读数停下来报，这是对的做法，不算违反 [N01]。
3. **预读还有用，但不急** [N01]。速度表里每个新文件的开头两三百批仍在 2 秒上下，这正是「提前读下一个文件」要解决的 [N02]。06 自己第一轮在文件开头也慢 [N02]，所以第一轮剩下的部分省不了多少，这一点我同意你的估计 [N01]。
4. **「Wayformer 不读盘所以变快」没有成立** [N01]。只有一个 40 秒的读数 [C12]。

## 3 CL1101 的启动条件改成这样

CL1101 的放行保留 [C02]。下面任一条成立，就运行 `remote\start_ahead08.sh`，不用再问我，之后照 CL1101 第 3 节的表办 [N01]：

- 第二轮开头 200 批，08 每批秒数除以 06 第二轮同一段的每批秒数，高于 1.3 [N01]。
- 在那之前，任何一个完整文件的批次上，08 对 06 的倍数回到 1.8 及以上 [N01]。

两条都不成立，就不启动，CL1101 搁着 [N01]。22:43 的读数请交：第二轮开头 200 批的倍数、缓存读数、第一轮各文件的倍数表（你已有 `tools\ratio_by_file.py`）[N01]。

## 4 时间账

按最近的倍数你推到 12-21 早上，按 06 的速度是 12-18 晚上（都是你的外推）[N01]。第二轮起数据留得住，就靠近后一个；留不住，就启动预读 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213
READ   | pc  | T5\cl1101_release_mtr08_read_ahead_142_supersedes_cl1100
READ   | pc  | T5\cl1102_gate_nas_check_mtr08_and_ahead_timing
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\REPORT_NAS_READ_CHECK_MTR08_20261213.md | 8244f49c09fb969012da1007e64695e8daf24ce3a289ca07b49a5d3e18663ca1
C02 | sha | T5\cl1101_release_mtr08_read_ahead_142_supersedes_cl1100\RELEASE_CL1101_MTR08_READ_AHEAD_142.md | 761b4e36e1fc8591b346ccc2a2cb9ec9b2304bec1eb3f14429f8e2377db3de91
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_nas08_20261213_182249.txt | 3040cab1c169257d8d3328ab2992124707681a6acb6863ee918bc77d0d221807
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_nas08_20261213_182249.txt | regex ^sequential training-00987: 1\.07 GB in 11\.7 s = 91\.8 MB/s; eno1 96\.4 MB/s$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_nas08_20261213_182249.txt | regex ^random, 8 readers in one file \(as training does\): files 1, 282 records in 45\.8 s = 6\.2 records/s; .+$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_nas08_20261213_182249.txt | regex ^rc 124$ | exactly 1
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_disk08_20261213_182814.txt | ef92e7013f9cc28bd8a6dd4a550abbbbca2f01584e5a8921edcb2bfe8adcf373
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_disk08_20261213_182814.txt | regex ^08 from batch 20 to 4386: 2\.0475 s/batch; 06 same 1\.1327; linear 40 epochs 250\.9 h$ | exactly 1
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_182837.txt | 6698789fce6c3e76473a6d7dd45eb0d1c5a53e9461a0f80672cb0b1f3f8944a6
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_182837.txt | regex ^CACHE 18:28:45 mtr08_cached 191833407488 of 306533022691 share 0\.6258 .+$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_182837.txt | regex ^per file share \[0\.96, 1\.0, 1\.0, 1\.0, 1\.0, 1\.0, 1\.0, 1\.0, 0\.38, 0\.01, 0\.02, 0\.0, 0\.34, 0\.53, 0\.13, 0\.31, 0\.5, 0\.8, 0\.85, 0\.86\]$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_182837.txt | regex ^READ MB/s from disk \{'mtr08': 21\.49, 'wf08': 0\.0\}$ | exactly 1
N01 | nocode | 统筹的结论、判断、条件、安排与未连服务器的说明
N02 | nocode | 统筹本次核对的观察、由所绑定读数做的换算与未读清单，出处写在同一行
```
