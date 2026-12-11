# CL477 第二波分区状态 `pos_20261008_N1b_1` 的补充

写前读钟：2026-11-23 12:33（+08:00）。与 `STATUS_W2_PARTITION_N1b_1.md`、`STATUS_W2_GPU0_HEADROOM_N1b_1.md` 一同交付。

## 1 这一分区由存好的脚本复核（CL566 第 3 节）

脚本、冻结清单与演练见 `records/STATUS_W2_CL566_REVIEW_SCRIPT.md`（`1a3ce82a045b3a14b484f521fc853e7e9e198ce202bef7b11cfe510608a59bf1`）。本次运行的日志 `records/REVIEW_PARTITION_N1b_1_RUN_LOG_20261123_122936.txt`（`592bb72fbeb3be73c149da26e698204bf8e556991aa22a48f891bd91593c433d`），逐行：

```
script resume01/review_partition_02.sh sha256 7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131
partition N1b_1 start 2026-11-23 12:29:37 +0800 log records/REVIEW_PARTITION_N1b_1_RUN_LOG_20261123_122936.txt
step 0 frozen lists OK
previous N1b_0 reviewed; stage end seen in records/watch_w2b/W2B_WATCH_20261123_122337.txt sha256 4091d556e5e6de82300b63ad32d5b29efa4d020fa4d5b1737afd3c1956c958d8
step 1-fetch start 12:31:05
step 1-fetch rc 0 12:31:15
step 2-check start 12:31:15
step 2-check rc 0 12:31:20
check output: DIFFERENT lines 0; guard line PASS 1 DIFFERENT 0; Traceback lines 0
step 3-status start 12:31:22
step 3-status rc 0 12:31:27
window 20261123_103003 20261123_122907
step 4-headroom start 12:31:32
step 4-headroom rc 0 12:31:37
partition N1b_1 all steps rc 0 2026-11-23 12:31:37 +0800
```

（日志里四份冻结清单逐文件的 `OK` 行未列出，共 19 行。）取回经 `run_check2.sh`，输出 `records/PARTITION_REVIEW_N1b_1_FETCH_OUTPUT.txt`（`b6f8b4adc4d1e949acc0576c2a74247ba31de0d1357fad03a22926c90436e81b`），其中 `[ssh_log] #2218 host=10.4.42.241 rc=0`。

## 2 CL566 记录第 4 节末条（“241 自己的守卫不受影响”）的依据

写那一条时还没有核。现在由本分区的核对 `records/PARTITION_REVIEW_N1b_1_CHECK_OUTPUT.txt`（`1d7ab2891f938523547880e6516f5cf956b89b35cdd1641cc6a9229aed94a8c0`） 支持，其守卫区间是整个阶段，包含看门空档 12:02:47–12:04:19：

```
PASS guard: no unchecked tick since arming: 1 items compared
PASS guard: 237 ticks in the interval, all clean: 2 items compared
PASS guard: largest gap over the interval at most 120 s: 1 items compared
values: stage 2026-11-23T10:30:03 to 2026-11-23T12:29:07, 119.1 min; …; largest guard gap s 31.0
```

## 3 起稿时原地改过的三个自己的文件（都在第一次运行之前），请审查方裁定

命令扫描 `records/COMMAND_SCAN_PARTITION_N1b_1_OUTPUT.txt`（`72b0c20af2ef57a8e56f4df6da1be95b754cca0b32af4fe84c7f968e4fe72ae5`） 第 1、3 节标出：

```
2026-11-23T04:06:30.783Z OVERWRITE | p.write_bytes(t.encode('utf-8'))
2026-11-23T04:22:35.920Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\rehearse_review_partition_02.sh
2026-11-23T04:25:57.291Z Edit changed_or_failed_or_pending D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_cl566_note.py
```

- `review_partition.sh`：创建后约 11 秒，用一段 python 在原处改写（`window` 一处的子壳问题），之后才第一次运行；它后来被第二版取代，从未在真实分区上运行。
- `rehearse_review_partition_02.sh`：第一次运行之前删去一段会在本机临时目录留下副本的用例。
- `make_cl566_note.py`：第一次运行之前把“看门空档”一句改成从文件取时间。
- 三者都没有交付过、没有冻结、改时没有任何输出依赖它们。按纪律第 9 条（不覆盖）仍列在这里。以后起稿后的任何改动都另存新名。

## 4 扫描与看门

- 命令扫描 `records/COMMAND_SCAN_PARTITION_N1b_1_OUTPUT.txt`（`72b0c20af2ef57a8e56f4df6da1be95b754cca0b32af4fe84c7f968e4fe72ae5`）：`window 2026-11-23T02:34:40.139Z to 2026-11-23T04:32:07.794Z tool calls 50 {'Bash': 32, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 3, 'mcp__ccd_turn__update_plan': 6, 'Write': 5, 'Workflow': 1, 'Edit': 2}`；`## counts {"1:OVERWRITE": 2, "1:REDIRECT": 3, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 6, "3:changed_or_failed_or_pending": 2, "3:created": 5, "6:compared": 163, "6:different": 0}`。第 1 节另三处 REDIRECT 是本轮自己的 `set -C` 新建与记忆追加。
- 发送内容扫描 `records/COMMAND_SCAN_PARTITION_N1b_1_BODIES_OUTPUT.txt`（`8f92c0580fe612b59acf9e6e4fa8dec4bb18ffecb2ed485da3d25d0369515957`）：`files 8, flagged lines 2`；两处都是运行日志在 `set -C` 下新建（`exec 5>`）。
- 本机看门 `records/WATCHER_STATE_N1b_1_OUTPUT.txt`（`115e0efb275e255873cf90b42928652528772ab2932d6992651f3233887316e3`）：`newest s84_20261123_122929.sh age_s 166`；`===== end rc 0 2026-11-23 12:32:17 +0800`；退出 0。
