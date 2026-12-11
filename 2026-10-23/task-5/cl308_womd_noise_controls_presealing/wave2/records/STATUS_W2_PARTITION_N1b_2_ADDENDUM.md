# CL477 第二波分区状态 `pos_20261008_N1b_2` 的补充

写前读钟：2026-11-23 14:52（+08:00）。与 `STATUS_W2_PARTITION_N1b_2.md`、`STATUS_W2_GPU0_HEADROOM_N1b_2.md` 一同交付。本文件不批准、不启动任何东西。

## 1 这一分区由存好的脚本复核（CL566 第 3 节）

脚本 `resume01/review_partition_02.sh`（`7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131`），与冻结清单 `records/REVIEW_PARTITION_02_PRE_RUN.sha256`（`27f0eac8d5de1c179ec9e5f191890eefc3ae92b397e1e4b6c7502545d75040b3`） 里的条目相同。本次运行的日志 `records/REVIEW_PARTITION_N1b_2_RUN_LOG_20261123_143213.txt`（`e5c775d07cffa57b4e57731900fa8b19692b4b4f8d508c5358b2215580da8b40`），逐行：

```
script resume01/review_partition_02.sh sha256 7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131
partition N1b_2 start 2026-11-23 14:32:14 +0800 log records/REVIEW_PARTITION_N1b_2_RUN_LOG_20261123_143213.txt
step 0 frozen lists OK
previous N1b_1 reviewed; stage end seen in records/watch_w2b/W2B_WATCH_20261123_142559.txt sha256 0d4929613e39fb5e60366590ae56b982183c95e310ef82989cd14ad64310f9ca
step 1-fetch start 14:33:53
step 1-fetch rc 0 14:34:02
step 2-check start 14:34:02
step 2-check rc 0 14:34:07
check output: DIFFERENT lines 0; guard line PASS 1 DIFFERENT 0; Traceback lines 0
step 3-status start 14:34:09
step 3-status rc 0 14:34:14
window 20261123_122908 20261123_143113
step 4-headroom start 14:34:19
step 4-headroom rc 0 14:34:24
partition N1b_2 all steps rc 0 2026-11-23 14:34:24 +0800
```

（日志里四份冻结清单逐文件的 `OK` 行未列出，共 19 行。）取回经 `run_check2.sh`，输出 `records/PARTITION_REVIEW_N1b_2_FETCH_OUTPUT.txt`（`711bcdeac85bf407f353a6c032937186c1288ade99237ef82ad848bb09416a88`），其中 `[ssh_log] #2278 host=10.4.42.241 rc=0`。

## 2 更正：余量记录里一句固定的推断与数据不符（原记录不改）

每份余量记录都有这一句：

> 推断：若别的账号的占用维持在最低那一次的水平或更高，某个分区的准入会被推迟而停链；运行中的分区也可能因显存不足而失败。

它是 `resume01/gpu0_headroom_n1_2.py`（`55595c271084479e11aec02a2666113633a1cc89e4056b07dea000c7032af0ea`） 第 73 行的固定文字，不由数据算出；`resume01/gpu0_headroom_02.py`（`67f0542a06a9501645ca94f8359016d336e3f0e4c977bc1f29a331b812ee42ad`） 没有改它。它是在 N1_2 的记录里写下的。各份记录的最低一次：

| 记录 | 最低一次 | 当时空闲 MiB | 距要求 MiB | 那一句（距要求 < 0 才成立） |
|---|---|---|---|---|
| `records/STATUS_W2_GPU0_HEADROOM_N1_2.md`（`68c212a30f8e391c54c005b477f3070cb217543d8996c3d0a99d2aa5089f7442`） | 04:48:04 | 3760 | -26 | 成立 |
| `records/STATUS_W2_GPU0_HEADROOM_N1_3.md`（`b63a1e2c1579d7cca40a9d79c6aeaebc113517606dee17d4661b35e192d68eca`） | 07:11:10 | 6115 | +2329 | 不成立 |
| `records/STATUS_W2_GPU0_HEADROOM_N1b_0.md`（`a314cfd65409c0003be710ba6a402515b6ff06299988abcfe7dec6196a8b4a58`） | 09:00:26 | 5843 | +2057 | 不成立 |
| `records/STATUS_W2_GPU0_HEADROOM_N1b_1.md`（`fd257f1ca90f3cf0729abc2ec86c7bd608c3384f959cfc8c5aad8175e7acca10`） | 12:13:57 | 6139 | +2353 | 不成立 |
| `records/STATUS_W2_GPU0_HEADROOM_N1b_2.md`（`930110cb3f8967561aaff332f0d68b88beef79652b42a3f3afc8e500d79c831c`） | 14:16:05 | 7591 | +3805 | 不成立 |

- 准入（`../wave1/code/admission.py`（`231c41120166a450b891c40ea94c49e3b8d05f40382841ee98dc74e9915e6bb1`））在空闲低于 8192 MiB（第 87 行）或卡上另有 CL308 进程（第 94 行）时退 8，所以准入读到的空闲不含本任务的进程，约等于读数里的“空闲 + 本任务进程”。本分区：准入时 `free_mib` 12659（`records/PARTITION_REVIEW_N1b_2_CHECK_OUTPUT.txt`（`eab1c2105622deb04828361dc28f47034910db54c0a526c5aa2e84bbd0820936`） 的 admission extract 行）；开始后第一次读数 12:29:29，两者之和 12653。
- 更正（推断）：最低一次距要求为正的分区，别的账号的占用要比最低那一次再多出“距要求”那么多，准入才会被推迟；维持在那一水平不会。本分区最低一次距要求 +3805 MiB。
- 后半句“运行中的分区也可能因显存不足而失败”同是固定文字，不由数据推出。本分区运行中的最大保留显存是 3942645760 B（约 3760 MiB，核对输出 `values` 行）。
- 处理：`gpu0_headroom_02.py` 在冻结清单里，存好的复核脚本每次都按它核，所以剩下的分区不改它，各自的补充照本节同样算出并更正。已交付的 N1_3、N1b_0、N1b_1 三份余量记录不改，以本节为更正。是否另做，请审查方裁定。

## 3 只读交叉核对（工作流 `wf_7a6fa2f6-405`：5 个视角各重算一部分，每条不符或疑点由 1 个反驳者复查）

- 原始结果 `records/N1b_2_CROSSCHECK_WORKFLOW_RESULT.json`（`71aecb9f52027d93811db5ae3ddc24c87e8e2c433272917f7cc035e53304c34e`）；逐代理结果 `records/N1b_2_CROSSCHECK_WORKFLOW_JOURNAL.jsonl`（`c8dc008b30e3e49fb634a40b9e1a8eec4a62a3695ae0b9ff59435bd9abc34717`）；工作流脚本 `records/N1b_2_CROSSCHECK_WORKFLOW_SCRIPT.js`（`ed8a87d820ff8f9a5d4107032c9eb8324cd894734f8199d09d998079a083e9df`）（每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件）。
- 代理调用扫描 `records/AGENT_SCAN_N1b_2_CROSSCHECK_OUTPUT.txt`（`e72bc5caaf2856cfc00e9f48c3f63c44b23b866d9bca3aa539d7a1c63a140b6e`）：`transcripts 10 calls {"Read": 228, "StructuredOutput": 10} outside 0`。
- 代理的结论不作证据；本文件里的更正与处理都由本脚本从保存的文件重新算出（CL557、CL566：结论由保存的脚本重新推出）。核对、状态记录与余量表本身没有因此改动。

| 视角 | 比较项：相符 / 不符 / 无法核 | 发现：不符 / 疑点 / 备注 | 代理自报无法核的项 |
|---|---|---|---|
| status | 18 / 0 / 0 | 0 / 0 / 2 | 4 |
| headroom | 26 / 0 / 0 | 0 / 1 / 4 | 5 |
| run-and-scans | 25 / 0 / 0 | 0 / 1 / 5 | 12 |
| check-vs-raw | 25 / 0 / 1 | 0 / 0 / 3 | 13 |
| delivery-list | 11 / 0 / 0 | 0 / 3 / 1 | 7 |

不符与疑点，逐条（“内容”是代理原话）：

| 编号 | 类别 | 内容 | 反驳者 | 处理 |
|---|---|---|---|---|
| headroom-1 | concern | The fixed inference line says admission would be deferred if other accounts' usage stayed at the level of the lowest reading. This partition's own numbers contradict that. | 成立 | 成立。见第 2 节更正。 |
| run-and-scans-1 | concern | The watcher reading that run log line 23 cites as showing pos_20261008_N1b_2 'end rc=0' has a file-name time (14:25:59) that is 5 min 14 s before the stage end (14:31:13). The headroom row for that same file also shows our own process still on GPU 0. | 驳回 | 不改。该读数的请求 14:25:59 开始、14:31:36 结束（文件末行 `run_ssh` 的 before/after），阶段在 14:31:13 结束，该读数里已有 `stages 2026-11-23T14:31:13,211578867+08:00 pos_20261008_N1b_2 end rc=0`；文件名取的是请求开始的时刻。复核脚本第 98–105 行只在一份读数里同时有该分区的 rc 行与 end 行时才往下走，否则退 92、什么都不发。 |
| delivery-list-1 | concern | The watcher reading that gated the run carries a time in its name that is earlier than the stage end taken from RAW.txt. The delivery list cannot settle whether this is a problem. | 驳回 | 不改。该读数的请求 14:25:59 开始、14:31:36 结束（文件末行 `run_ssh` 的 before/after），阶段在 14:31:13 结束，该读数里已有 `stages 2026-11-23T14:31:13,211578867+08:00 pos_20261008_N1b_2 end rc=0`；文件名取的是请求开始的时刻。复核脚本第 98–105 行只在一份读数里同时有该分区的 rc 行与 end 行时才往下走，否则退 92、什么都不发。 |
| delivery-list-2 | concern | Step 0 also checked three other frozen lists, and steps 1-4 ran pinned scripts. None of these is on the N1b_1 list or the planned N1b_2 list, and I could not confirm they were delivered once before. | 驳回 | 部分成立，见第 4 节：四份冻结清单与其条目共 23 项，18 项已在更早的清单里以相同摘要交付，其余 5 项列入本次清单。 |
| delivery-list-3 | concern | N1b_2 attempt logs made after the 12:24:08 attempt and before this run would be missing from the planned list. I cannot list the directory to check whether any exist. | 驳回 | 不改。`records/` 里 N1b_2 的尝试日志共 2 份：`REVIEW_PARTITION_N1b_2_RUN_LOG_20261123_122408.txt`、`REVIEW_PARTITION_N1b_2_RUN_LOG_20261123_143213.txt`。本次之外的那份都停在 93（什么都没发），已随 N1b_1 交付。 |

备注（代理原话，不作处理）：

- status-1：Only 'occ' lines count as readings. The end-of-file 'gpu0 [ ... ]' snapshot lines are never counted, and one of them falls inside the stage interval.
- status-2：The last counted reading is about 5 minutes before the stage end, and the first post-end snapshot shows a co-resident above the recorded maximum.
- headroom-2：The minimum margin occurs twice. The record names only the first.
- headroom-3：'低于要求的读数 0 次' is counted on free+own. Raw free alone was below 8192 in 4 readings. The table shows these, so this is not a mismatch.
- headroom-4：W2B_WATCH_20261123_122337.txt is excluded by the window and does not appear in the record at all, neither as a row nor among the skipped. That is right under the rule.
- headroom-5：The first-row estimate agrees with what admission actually saw at stage start.
- run-and-scans-2：The section-2 file sets of the N1b_2 and N1b_1 command scans differ. The flagged lines are identical and all come from shared wrappers that did not change.
- run-and-scans-3：Section 2 of the N1b_2 command scan does not cover the scripts that review_partition_02.sh ran inside the window. Their coverage rests on the step-0 frozen lists and the before/after digests.
- run-and-scans-4：Section-1 flagged line 1 of the N1b_2 command scan is cut off, so the set -C redirect target cannot be seen.
- run-and-scans-5：REQUEST.sh lines that come close to the forbidden list. None of them breaks it.
- run-and-scans-6：The watcher, command-scan and body-scan scripts appear in no frozen list I may read.
- check-vs-raw-1：The PASS for 'one H5GUARD line in the stage interval' is computed only over the H5 lines the fetch chose to put into RAW. RAW carries one H5 line, while H5_ALL reports 45 lines on the server.
- check-vs-raw-2：Several PASS lines only compare a count that was computed on 241: MONITOR, CHAIN_OUT, STOPS, LOG_BAD, H5_ALL. Their definitions, such as what 'without reasons' means, are in the fetch script, not in check_partition.py.
- check-vs-raw-3：The target launch's adapter_env.device_uuid_formal differs from the reference's. This is expected if it is seed-specific. The check compares it with GATE_V_20261008.json, which is not listed.
- delivery-list-4：The planned list repeats two files already delivered in N1b_1. This is allowed.

## 4 复核脚本核对的冻结清单：交付覆盖

比对的是 `records/SHA256SUMS_CL308_W2_*.txt` 共 15 份已交付清单。每一项的摘要先与现在的文件重算相同。

| 冻结清单 | 文件 | 摘要 | 已以相同摘要交付于 |
|---|---|---|---|
| REVIEW_PARTITION_02_PRE_RUN.sha256 | `records/REVIEW_PARTITION_02_PRE_RUN.sha256` | `27f0eac8d5de1c179ec9e5f191890eefc3ae92b397e1e4b6c7502545d75040b3` | SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt |
| REVIEW_PARTITION_02_PRE_RUN.sha256 | `resume01/gpu0_headroom_02.py` | `67f0542a06a9501645ca94f8359016d336e3f0e4c977bc1f29a331b812ee42ad` | SHA256SUMS_CL308_W2_PARTITION_N1_3.txt |
| REVIEW_PARTITION_02_PRE_RUN.sha256 | `resume01/gpu0_headroom_n1_2.py` | `55595c271084479e11aec02a2666113633a1cc89e4056b07dea000c7032af0ea` | SHA256SUMS_CL308_W2_PARTITION_N1_2.txt |
| REVIEW_PARTITION_02_PRE_RUN.sha256 | `resume01/make_partition_status.py` | `5fd7723dcb54813385fa05ef618d88ac7dcc3d2975a4b005647afd57b51e8389` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| REVIEW_PARTITION_02_PRE_RUN.sha256 | `resume01/make_partition_status_02.py` | `59100fabd10d57798144378363b8422804b70c4c26d079b44a8ea1f5b122743f` | SHA256SUMS_CL308_W2_PARTITION_N1_1.txt |
| REVIEW_PARTITION_02_PRE_RUN.sha256 | `resume01/review_partition_02.sh` | `7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131` | SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt |
| PARTITION_REVIEW_PRE_RUN.sha256 | `records/PARTITION_REVIEW_PRE_RUN.sha256` | `330e9ddaa3c097d578cd6f95fded5524f60650ebd2e9024a6b997c7be1440e25` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| PARTITION_REVIEW_PRE_RUN.sha256 | `records/ARCHIVE_WAVE1.json` | `034c80588aa1608846393d0f7016ae79dca715e560524242d7ed9d4e693099bc` | 无，列入本次清单 |
| PARTITION_REVIEW_PRE_RUN.sha256 | `records/manifest_w2.sha256` | `069cfdaa7b8816fc8148f997de627ba5044f442781edb8449717bf748dcd968e` | 无，列入本次清单 |
| PARTITION_REVIEW_PRE_RUN.sha256 | `records/review_w2a_close/CODE_PIN.json` | `137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab` | 无，列入本次清单 |
| PARTITION_REVIEW_PRE_RUN.sha256 | `records/review_w2a_close/GATE_V_20261008.json` | `5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7` | 无，列入本次清单 |
| PARTITION_REVIEW_PRE_RUN.sha256 | `resume01/check_partition.py` | `12a3d34c12f171e5347b4d369399f0c9815d9831bda8cf59c347060db908473d` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| PARTITION_REVIEW_PRE_RUN.sha256 | `resume01/check_partition_02.py` | `c7ce4800de75331461a52280dd301e261277bdf802b0f76dc783f2255f6f3e48` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| PARTITION_REVIEW_PRE_RUN.sha256 | `resume01/fetch_partition.py` | `9a2ca317ec40b0522853779bd710719cfc206261f8203ac57f4f23686e3fe504` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| PARTITION_REVIEW_PRE_RUN.sha256 | `resume01/run_check2.sh` | `f672d9cec077ac4b248dac303cd427bdcfc13758cbe05f84d234b0dba799840f` | SHA256SUMS_CL308_W2_NOTE02.txt |
| PARTITION_REVIEW_PRE_RUN.sha256 | `resume01/s89_partition.template.sh` | `81be4239a6828042f425438f3098235e8e614c926645dac459f9cf84c3375297` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| HOLD_APPROVED_CL541_PRE_RUN.sha256 | `records/HOLD_APPROVED_CL541_PRE_RUN.sha256` | `5c472b9bde400efda0438f100c8f3611170d631a7014799c7f2ef96622dca421` | SHA256SUMS_CL308_W2_RULING541.txt |
| HOLD_APPROVED_CL541_PRE_RUN.sha256 | `resume01/s87_hold_review.remote.sh` | `6919e224c932df0c77a47759b0da20ddae7d331591dc8db2e235815114bf786f` | SHA256SUMS_CL308_W2_HOLD_SUBMISSION.txt |
| WATCH_W2B_PRE_RUN.sha256 | `records/WATCH_W2B_PRE_RUN.sha256` | `8d6e2954e014004686066d520fe110c5497106ccb6dc245fcd63a527a7739cd0` | SHA256SUMS_CL308_W2_NOTE02.txt |
| WATCH_W2B_PRE_RUN.sha256 | `resume01/run_check2.sh` | `f672d9cec077ac4b248dac303cd427bdcfc13758cbe05f84d234b0dba799840f` | SHA256SUMS_CL308_W2_NOTE02.txt |
| WATCH_W2B_PRE_RUN.sha256 | `resume01/s84_w2b_watch.template.sh` | `942e1c4c0a7ed2e0eefe31d89907b5e72aee1905c92a3c215418849087de53bc` | SHA256SUMS_CL308_W2_NOTE02.txt |
| WATCH_W2B_PRE_RUN.sha256 | `resume01/watch_w2b.py` | `67410bbd013252ab1eb451a937e130aa65f698fc2cca7fb18f578a1921062716` | SHA256SUMS_CL308_W2_NOTE02.txt |
| WATCH_W2B_PRE_RUN.sha256 | `ssh/run_ssh.py` | `aaf8019e8df54031b00e5e02f317a40745d2a4022fc56e8db197d815962a06e5` | 无，列入本次清单 |

## 5 扫描与看门

- 命令扫描 `records/COMMAND_SCAN_PARTITION_N1b_2_OUTPUT.txt`（`91c630bf22efeb37be9a930ef3f6be27e1c8353fcfda2030a5b9273b223eb7ac`）：`window 2026-11-23T04:32:07.794Z to 2026-11-23T06:34:50.959Z tool calls 28 {'Bash': 16, 'Write': 2, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 2, 'mcp__ccd_turn__update_plan': 5, 'Read': 1, 'PowerShell': 1}`；`## counts {"1:REDIRECT": 3, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 6, "3:created": 2, "6:compared": 163, "6:different": 0}`。第 1 节标出 3 行：摘要清单的 `set -C` 新建 1 行，记忆文件追加 2 行，其他 0 行。
- 发送内容扫描 `records/COMMAND_SCAN_PARTITION_N1b_2_BODIES_OUTPUT.txt`（`a9487b313da26bd7b6218deb4636df15687be05704c7a3732456360bc15bb410`）：`pattern self-test: 10 strings, missed []`；`files 3, flagged lines 0`。
- 本机看门 `records/WATCHER_STATE_N1b_2_OUTPUT.txt`（`a27cef87873ab67f193030cb89d244cdd81a851db4abb350d21b71dd2304cb0a`）：`newest s84_20261123_143208.sh age_s 167`；`===== end rc 0 2026-11-23 14:34:56 +0800`。重新布置的看门带七个已见的键（`rc:pos_20261008_N1b_2:0`）。

## 6 未核

- 读数之间 GPU 0 的占用（余量记录同样写明）。
- 交叉核对的 check-vs-raw 视角无法解开 RAW 里压缩的守卫记录；守卫三项只由 `check_partition_02.py` 得出（核对输出里 PASS）。
- 下一分区 `pos_20261008_N1b_3` 准入时的读数，随它的核对一并取回。
