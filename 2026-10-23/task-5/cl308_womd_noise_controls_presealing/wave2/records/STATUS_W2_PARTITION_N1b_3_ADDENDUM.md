# CL477 第二波分区状态 `pos_20261008_N1b_3` 的补充

写前读钟：2026-11-23 17:20（+08:00）。与 `STATUS_W2_PARTITION_N1b_3.md`、`STATUS_W2_GPU0_HEADROOM_N1b_3.md` 一同交付。本文件不批准、不启动任何东西。

本补充由 `resume01/make_addendum_n1b_3_02.py`（`7c041087306585a20f26513d0bc77b3778dd513fc1c3de58427f1762f31779ae`） 生成。它取代 `resume01/make_addendum_n1b_3.py`（`aad919a1cfc257a09dcb92bd5e2a06b05e105f242ad2667deecdd9a16c1545fb`）：后者唯一一次运行在写任何文件之前停下（`records/ADDENDUM_N1b_3_MAKE_OUTPUT.txt`（`0473ac444e38146acd925f86ce10376e329b262a52bfbfe51b01f4131bad1c66`）：`STOP: PARTITION_REVIEW_N1b_3_FETCH_OUTPUT.txt: 0 lines match '^script \\S+ sha256 after '`），因为它把运行器末行的摘要格式写错了。这是本机自己的生成脚本的错误，不涉及服务器；照纪律第 9 条另存新名，原文件不改。改动见 _02 的说明。

## 1 这一分区由存好的脚本复核（CL566 第 3 节）

脚本 `resume01/review_partition_02.sh`（`7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131`），与冻结清单 `records/REVIEW_PARTITION_02_PRE_RUN.sha256`（`27f0eac8d5de1c179ec9e5f191890eefc3ae92b397e1e4b6c7502545d75040b3`） 里的条目相同。本次运行的日志 `records/REVIEW_PARTITION_N1b_3_RUN_LOG_20261123_170223.txt`（`b546bc0dc7dd5fa61ef57e24d9c61c4af81e6c5eeccb442b4ec910a41c83a825`），逐行：

```
script resume01/review_partition_02.sh sha256 7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131
partition N1b_3 start 2026-11-23 17:02:24 +0800 log records/REVIEW_PARTITION_N1b_3_RUN_LOG_20261123_170223.txt
step 0 frozen lists OK
previous N1b_2 reviewed; stage end seen in records/watch_w2b/W2B_WATCH_20261123_165746.txt sha256 9512f8f786c3eaa1654fca1c0a42eb48ba8d8b2082262af66a4ba4c384146039
step 1-fetch start 17:04:30
step 1-fetch rc 0 17:04:42
step 2-check start 17:04:43
step 2-check rc 0 17:04:48
check output: DIFFERENT lines 0; guard line PASS 1 DIFFERENT 0; Traceback lines 0
step 3-status start 17:04:50
step 3-status rc 0 17:04:55
window 20261123_143113 20261123_170121
step 4-headroom start 17:05:00
step 4-headroom rc 0 17:05:06
partition N1b_3 all steps rc 0 2026-11-23 17:05:06 +0800
```

（日志里四份冻结清单逐文件的 `OK` 行未列出，共 19 行。）取回经 `run_check2.sh`，输出 `records/PARTITION_REVIEW_N1b_3_FETCH_OUTPUT.txt`（`a5a0647ea30a72af8427532f07908bd9949689081d5a0343b8158b4be5e6b3e6`），其中 `[ssh_log] #2350 host=10.4.42.241 rc=0`。

## 2 余量记录里那句固定推断，与看门每轮末尾的快照（原记录不改）

每份余量记录都有这一句：

> 推断：若别的账号的占用维持在最低那一次的水平或更高，某个分区的准入会被推迟而停链；运行中的分区也可能因显存不足而失败。

它是 `resume01/gpu0_headroom_n1_2.py`（`55595c271084479e11aec02a2666113633a1cc89e4056b07dea000c7032af0ea`） 第 73 行的固定文字，`resume01/gpu0_headroom_02.py`（`67f0542a06a9501645ca94f8359016d336e3f0e4c977bc1f29a331b812ee42ad`） 没有改它；更正见 `records/STATUS_W2_PARTITION_N1b_2_ADDENDUM.md`（`7b34b1f7b738c14fddcd788eea11425b1b7f66c14054d2983b70b8c8c3e2f259`） 第 2 节。各份记录的最低一次（本次重新算）：

| 记录 | 最低一次 | 当时空闲 MiB | 距要求 MiB | 那一句（距要求 < 0 才成立） |
|---|---|---|---|---|
| `records/STATUS_W2_GPU0_HEADROOM_N1_2.md`（`68c212a30f8e391c54c005b477f3070cb217543d8996c3d0a99d2aa5089f7442`） | 04:48:04 | 3760 | -26 | 成立 |
| `records/STATUS_W2_GPU0_HEADROOM_N1_3.md`（`b63a1e2c1579d7cca40a9d79c6aeaebc113517606dee17d4661b35e192d68eca`） | 07:11:10 | 6115 | +2329 | 不成立 |
| `records/STATUS_W2_GPU0_HEADROOM_N1b_0.md`（`a314cfd65409c0003be710ba6a402515b6ff06299988abcfe7dec6196a8b4a58`） | 09:00:26 | 5843 | +2057 | 不成立 |
| `records/STATUS_W2_GPU0_HEADROOM_N1b_1.md`（`fd257f1ca90f3cf0729abc2ec86c7bd608c3384f959cfc8c5aad8175e7acca10`） | 12:13:57 | 6139 | +2353 | 不成立 |
| `records/STATUS_W2_GPU0_HEADROOM_N1b_2.md`（`930110cb3f8967561aaff332f0d68b88beef79652b42a3f3afc8e500d79c831c`） | 14:16:05 | 7591 | +3805 | 不成立 |
| `records/STATUS_W2_GPU0_HEADROOM_N1b_3.md`（`f722cb0039d4a7326a386f3f1791c0d13fc78221b4fe53ee19a48326886742f1`） | 14:32:08 | 7199 | +3413 | 不成立 |

- 本分区最低一次距要求 +3413 MiB（14:32:08，`W2B_WATCH_20261123_143208.txt`），那一句不成立：别的账号的占用要比那一次再多出这么多，准入才会被推迟。准入要求 8192 MiB 取自 `../wave1/code/admission.py`（`231c41120166a450b891c40ea94c49e3b8d05f40382841ee98dc74e9915e6bb1`）。
- 后半句“运行中的分区也可能因显存不足而失败”同是固定文字。本分区运行中的最大保留显存是 3942645760 B（约 3760 MiB，核对输出 `values` 行）。
- 看门每轮末尾还有一行 GPU 0 快照（`now` 之后的 `gpu0 [...]`）。状态记录（`make_partition_status.py` 第 43 行）与余量记录（`gpu0_headroom_n1_2.py` 第 41 行）都只用每轮开头的 `occ` 行，本阶段 16 行。阶段区间 2026-11-23T14:31:13 至 2026-11-23T17:01:21 内另有快照 16 行（14:31:36 至 16:57:44）。
- 快照里别的账号的合计最多 20480 MiB（14:31:36，`W2B_WATCH_20261123_142559.txt`）；最低余量那次读数时是 20480 MiB。快照没有高于它，最低一次不变。
- 快照里超出状态记录逐进程范围的值：tracg135（pid 2280051）6206 MiB（16:57:44，`W2B_WATCH_20261123_164802.txt`；读数里是 3820）。
- 处理：已交付的余量记录与状态记录都不改，以 N1b_2 补充第 2 节与本节为更正；剩下的分区照样各自算出。是否另做，请审查方裁定。

## 3 只读交叉核对（工作流 `wf_2c70b71e-0dc`：5 个视角各重算一部分，每条不符或疑点由 1 个反驳者复查）

- 原始结果 `records/N1b_3_CROSSCHECK_WORKFLOW_RESULT.json`（`4d16c2238768a488f8a26eb2586883ec5a8ea5dfebdb6f692934d9b08751c4aa`）；逐代理结果 `records/N1b_3_CROSSCHECK_WORKFLOW_JOURNAL.jsonl`（`48d0c8dd7539a799d4e07f0ead93924baefab1ba46ea8722a55c1aa168073818`）；工作流脚本 `records/N1b_3_CROSSCHECK_WORKFLOW_SCRIPT.js`（`129f91f697afb791e68e5dbbfe95357a5192673c4c20fd725f22b3998995c94a`）（每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件）。
- 代理调用扫描 `records/AGENT_SCAN_N1b_3_CROSSCHECK_OUTPUT.txt`（`84ed9622d5e62d3b73d5035f5761222593a3a3c241cc7faf6761d52e1accf985`）：`transcripts 10 calls {"Read": 316, "StructuredOutput": 10} outside 0`。
- 代理的结论不作证据；本文件里的更正与处理都由本脚本从保存的文件重新算出（CL557、CL566：结论由保存的脚本重新推出）。核对、状态记录与余量表本身没有因此改动。

| 视角 | 比较项：相符 / 不符 / 无法核 | 发现：不符 / 疑点 / 备注 | 代理自报无法核的项 |
|---|---|---|---|
| status | 23 / 0 / 0 | 0 / 1 / 3 | 4 |
| headroom | 32 / 1 / 0 | 1 / 0 / 4 | 8 |
| run-and-scans | 30 / 0 / 0 | 0 / 1 / 3 | 10 |
| check-vs-raw | 19 / 0 / 17 | 0 / 0 / 4 | 11 |
| delivery-list | 13 / 0 / 0 | 0 / 2 / 2 | 8 |

不符与疑点，逐条（“内容”是代理原话）：

| 编号 | 类别 | 内容 | 反驳者 | 处理 |
|---|---|---|---|---|
| status-1 | concern | The record gives tracg135 (pid 2280051) a single value of 3820 MiB. A higher value for the same pid is logged inside the stage interval, but the script does not read it. | 驳回 | 不改。状态记录只用每轮开头带本阶段标记的 `occ` 行（`make_partition_status.py` 第 43 行），并写明“读数之间没有看”；快照的比对见第 2 节。是否把快照也算作读数，请审查方裁定。 |
| headroom-1 | mismatch | Record line 29 says '推断：若别的账号的占用维持在最低那一次的水平或更高，某个分区的准入会被推迟而停链'. For N1b_3 this is contradicted by the record's own numbers. This is the known fixed-text issue from STATUS_W2_PARTITION_N1b_2_ADDENDUM.md section 2, not a new script defect, and the N1b_2 correction applies here. | 成立 | 成立，与 N1b_2 补充第 2 节是同一句固定文字；本分区的更正见第 2 节。 |
| run-and-scans-1 | concern | The watcher reading cited as showing the N1b_3 stage end is named with a time before that stage ended. | 驳回 | 不改。该读数的请求 16:57:46 开始、17:01:52 结束（文件末行 `run_ssh` 的 before/after），阶段在 17:01:21 结束，该读数里已有 `stages 2026-11-23T17:01:21,835866567+08:00 pos_20261008_N1b_3 end rc=0`；文件名取的是请求开始的时刻。复核脚本第 98–105 行只在一份读数里同时有该分区的 rc 行与 end 行时才往下走，否则退 92、什么都不发。 |
| delivery-list-1 | concern | Three of the four frozen lists checked at step 0 are in neither the N1b_1 nor the N1b_2 list, and the planned N1b_3 list does not carry them either | 驳回 | 不成立。三份冻结清单的交付：`records/PARTITION_REVIEW_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_PARTITION_N1_0.txt；`records/HOLD_APPROVED_CL541_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_RULING541.txt；`records/WATCH_W2B_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_NOTE02.txt（第 4 节，按全部 16 份已交付清单比对；代理只能读其中两份）。 |
| delivery-list-2 | concern | Twelve code files that this run checked at step 0 or ran in steps 1-4 are in neither the N1b_1 nor the N1b_2 list, and the planned N1b_3 list does not carry them | 驳回 | 不成立。四份冻结清单与其条目共 22 项，22 项已在更早的清单里以相同摘要交付，0 项列入本次清单（第 4 节逐项）。 |

备注（代理原话，不作处理）：

- status-2：W2B_WATCH_20261123_142559.txt contributes no reading to N1b_3. Its trailing snapshot is inside the interval but would change nothing.
- status-3：Process turnover in the last reading is not visible in the per-pid format.
- status-4：The seed-07 pre-estimate prints as 107.0, not 107.1, because of binary floating-point rounding.
- headroom-2：The second half of the fixed sentence ('运行中的分区也可能因显存不足而失败') is not derived from data.
- headroom-3：W2B_WATCH_20261123_142559.txt is excluded by the window and does not appear in the record, neither as a row nor as a skip. This is correct under the rule. Its in-interval snapshot would not change the minimum.
- headroom-4：Raw free memory alone was below 8192 MiB in 7 of 16 readings. The record's '低于要求的读数 0 次' counts free + own, as the code defines it. The table shows the raw values, so this is not a mismatch.
- headroom-5：The uncounted end-of-round 'gpu0 [...]' snapshot lines inside the stage interval never show others' usage above the minimum row's 20480 MiB. The last 3 min 33 s of the stage has no reading.
- run-and-scans-2：Section-1 flagged lines are truncated, so the redirect targets are not visible in the scan.
- run-and-scans-3：The scan window contains one Workflow call and newly lists the agent-call scanners.
- run-and-scans-4：Section 2 of the N1b_3 command scan lists some review-chain scripts but not others the run used.
- check-vs-raw-1：The three guard PASS lines ('guard: no unchecked tick since arming', 'guard: 299 ticks in the interval, all clean', 'guard: largest gap over the interval at most 120 s') and the 'largest guard gap s 31.0' value cannot be reproduced by reading RAW.
- check-vs-raw-2：The 'one H5GUARD line in the stage interval' PASS can be reproduced from RAW, but only from the H5 lines the fetch chose to print. RAW has one H5 line while H5_ALL reports 46 H5GUARD lines in total.
- check-vs-raw-3：In the target launch, adapter_env.device_uuid_formal is a different UUID from the GPU it ran on. In the ref (seed 07) launch the two are the same. The PASS for 'launch adapter environment = gate V of the seed' therefore depends on GATE_V_20261008.json holding this same value, and I could not check that.
- check-vs-raw-4：The N1b_3 stage interval starts in the same second that the N1b_2 interval ends. A guard tick or H5 line stamped 14:31:13 would fall inside both intervals under the inclusive filter.
- delivery-list-3：The run's gate (b) depends on a watcher raw output that the standing rule keeps out of every delivery, so a reviewer can tie the 'stage end seen' claim only to its recorded digest and to the delivered WATCHER_STATE output
- delivery-list-4：The N1b_1 list delivered run logs of earlier attempts for other partitions. I cannot see whether any earlier N1b_3 attempt log exists.

## 4 交付覆盖

比对的是 `records/SHA256SUMS_CL308_W2_*.txt` 共 16 份已交付清单。每一项的摘要先与现在的文件重算相同。前 22 项是复核脚本核对的四份冻结清单与其条目；后 5 项是本次交付的运行输出所记的脚本、运行器，与这些脚本载入的文件（`DEPS`，每项先确认脚本里写着它的文件名）。

| 来源 | 文件 | 摘要 | 已以相同摘要交付于 |
|---|---|---|---|
| 冻结清单 `REVIEW_PARTITION_02_PRE_RUN.sha256` | `records/REVIEW_PARTITION_02_PRE_RUN.sha256` | `27f0eac8d5de1c179ec9e5f191890eefc3ae92b397e1e4b6c7502545d75040b3` | SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt |
| 冻结清单 `REVIEW_PARTITION_02_PRE_RUN.sha256` | `resume01/gpu0_headroom_02.py` | `67f0542a06a9501645ca94f8359016d336e3f0e4c977bc1f29a331b812ee42ad` | SHA256SUMS_CL308_W2_PARTITION_N1_3.txt |
| 冻结清单 `REVIEW_PARTITION_02_PRE_RUN.sha256` | `resume01/gpu0_headroom_n1_2.py` | `55595c271084479e11aec02a2666113633a1cc89e4056b07dea000c7032af0ea` | SHA256SUMS_CL308_W2_PARTITION_N1_2.txt |
| 冻结清单 `REVIEW_PARTITION_02_PRE_RUN.sha256` | `resume01/make_partition_status.py` | `5fd7723dcb54813385fa05ef618d88ac7dcc3d2975a4b005647afd57b51e8389` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| 冻结清单 `REVIEW_PARTITION_02_PRE_RUN.sha256` | `resume01/make_partition_status_02.py` | `59100fabd10d57798144378363b8422804b70c4c26d079b44a8ea1f5b122743f` | SHA256SUMS_CL308_W2_PARTITION_N1_1.txt |
| 冻结清单 `REVIEW_PARTITION_02_PRE_RUN.sha256` | `resume01/review_partition_02.sh` | `7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131` | SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `records/PARTITION_REVIEW_PRE_RUN.sha256` | `330e9ddaa3c097d578cd6f95fded5524f60650ebd2e9024a6b997c7be1440e25` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `records/ARCHIVE_WAVE1.json` | `034c80588aa1608846393d0f7016ae79dca715e560524242d7ed9d4e693099bc` | SHA256SUMS_CL308_W2_PARTITION_N1b_2.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `records/manifest_w2.sha256` | `069cfdaa7b8816fc8148f997de627ba5044f442781edb8449717bf748dcd968e` | SHA256SUMS_CL308_W2_PARTITION_N1b_2.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `records/review_w2a_close/CODE_PIN.json` | `137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab` | SHA256SUMS_CL308_W2_PARTITION_N1b_2.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `records/review_w2a_close/GATE_V_20261008.json` | `5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7` | SHA256SUMS_CL308_W2_PARTITION_N1b_2.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `resume01/check_partition.py` | `12a3d34c12f171e5347b4d369399f0c9815d9831bda8cf59c347060db908473d` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `resume01/check_partition_02.py` | `c7ce4800de75331461a52280dd301e261277bdf802b0f76dc783f2255f6f3e48` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `resume01/fetch_partition.py` | `9a2ca317ec40b0522853779bd710719cfc206261f8203ac57f4f23686e3fe504` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `resume01/run_check2.sh` | `f672d9cec077ac4b248dac303cd427bdcfc13758cbe05f84d234b0dba799840f` | SHA256SUMS_CL308_W2_NOTE02.txt |
| 冻结清单 `PARTITION_REVIEW_PRE_RUN.sha256` | `resume01/s89_partition.template.sh` | `81be4239a6828042f425438f3098235e8e614c926645dac459f9cf84c3375297` | SHA256SUMS_CL308_W2_PARTITION_N1_0.txt |
| 冻结清单 `HOLD_APPROVED_CL541_PRE_RUN.sha256` | `records/HOLD_APPROVED_CL541_PRE_RUN.sha256` | `5c472b9bde400efda0438f100c8f3611170d631a7014799c7f2ef96622dca421` | SHA256SUMS_CL308_W2_RULING541.txt |
| 冻结清单 `HOLD_APPROVED_CL541_PRE_RUN.sha256` | `resume01/s87_hold_review.remote.sh` | `6919e224c932df0c77a47759b0da20ddae7d331591dc8db2e235815114bf786f` | SHA256SUMS_CL308_W2_HOLD_SUBMISSION.txt |
| 冻结清单 `WATCH_W2B_PRE_RUN.sha256` | `records/WATCH_W2B_PRE_RUN.sha256` | `8d6e2954e014004686066d520fe110c5497106ccb6dc245fcd63a527a7739cd0` | SHA256SUMS_CL308_W2_NOTE02.txt |
| 冻结清单 `WATCH_W2B_PRE_RUN.sha256` | `resume01/s84_w2b_watch.template.sh` | `942e1c4c0a7ed2e0eefe31d89907b5e72aee1905c92a3c215418849087de53bc` | SHA256SUMS_CL308_W2_NOTE02.txt |
| 冻结清单 `WATCH_W2B_PRE_RUN.sha256` | `resume01/watch_w2b.py` | `67410bbd013252ab1eb451a937e130aa65f698fc2cca7fb18f578a1921062716` | SHA256SUMS_CL308_W2_NOTE02.txt |
| 冻结清单 `WATCH_W2B_PRE_RUN.sha256` | `ssh/run_ssh.py` | `aaf8019e8df54031b00e5e02f317a40745d2a4022fc56e8db197d815962a06e5` | SHA256SUMS_CL308_W2_PARTITION_N1b_2.txt |
| 运行输出 `WATCHER_STATE_N1b_3_OUTPUT.txt` | `resume01/watcher_state_w2b.sh` | `996a2b6fd1aa4dc1815b42ffeaa1384134f08b0a2a93d6087ffd80d54191fd93` | SHA256SUMS_CL308_W2_NOTE02.txt |
| 运行输出 `COMMAND_SCAN_PARTITION_N1b_3_OUTPUT.txt` | `resume01/scan_commands_since.py` | `ec0c004f60c0ed4df21911d5975c4900124d77816486f5bb7f4d545ee5b174f1` | 无，列入本次清单 |
| 由 `scan_commands_since.py` 载入 | `supp03/scan_commands.py` | `bd29f96760f346c8de70de8d42488392dd8f97efac468a0a68dc666487572028` | SHA256SUMS_CL308_W2_SUPPLEMENT_03.txt |
| 运行输出 `COMMAND_SCAN_PARTITION_N1b_3_BODIES_OUTPUT.txt` | `resume01/scan_sent_bodies.py` | `f3a0bf6cf012ba2d06cbd81bf319ac2fb6c2ffb2a6a78990ce8082d5c9c582ce` | SHA256SUMS_CL308_W2_NOTE02.txt |
| 运行输出 `AGENT_SCAN_N1b_3_CROSSCHECK_OUTPUT.txt` | `resume01/scan_agent_calls_02.py` | `58ff7174acdb537b15b85b388444ffcb31a76651e6869292718812910cf41ab2` | SHA256SUMS_CL308_W2_NOTE02.txt |

- 冻结清单部分：22 项里 0 项列入本次清单。运行输出部分：5 项里 1 项列入本次清单（`resume01/scan_commands_since.py`）。

## 5 扫描与看门

- 命令扫描 `records/COMMAND_SCAN_PARTITION_N1b_3_OUTPUT.txt`（`050ec79fb7cbbcc69da0872d40255d27d9311f54a4a605489020988541d183f0`）：`window 2026-11-23T06:34:50.959Z to 2026-11-23T09:05:30.842Z tool calls 39 {'Bash': 28, 'mcp__ccd_turn__update_plan': 6, 'Workflow': 1, 'Write': 1, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 1, 'Read': 1}`；`## counts {"1:REDIRECT": 3, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 6, "3:created": 1, "6:compared": 163, "6:different": 0}`。第 1 节标出 3 行：摘要清单的 `set -C` 新建 1 行，记忆文件追加 1 行，写到本机临时目录 `$TEMP` 的编码探针（不在任务目录内，未删除） 1 行，其他 0 行。
- 命令扫描第 3 节（Write / Edit）原样：`2026-11-23T06:51:04.384Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_addendum_n1b_2.py`。
- 发送内容扫描 `records/COMMAND_SCAN_PARTITION_N1b_3_BODIES_OUTPUT.txt`（`4c2a384b282685a8965ad947c99d551cdf6c9e4c7c67fa7cdbe416eaba69a24c`）：`pattern self-test: 10 strings, missed []`；`files 3, flagged lines 0`。
- 本机看门 `records/WATCHER_STATE_N1b_3_OUTPUT.txt`（`6ef53bfdf5b92553ef8255e5394060b3e4480dde0a6399602e40741463611e9c`）：`newest s84_20261123_170217.sh age_s 202`；`===== end rc 0 2026-11-23 17:05:40 +0800`。重新布置的看门带 8 个已见的键，含 `rc:pos_20261008_N1b_3:0`。

## 6 未核

- 读数之间 GPU 0 的占用（只有第 2 节的快照）；最后一次读数 16:57:48 到阶段结束 17:01:21 之间 213 秒没有读数。
- 交叉核对的 check-vs-raw 视角列为无法核的守卫项：`guard: no unchecked tick; 299 ticks, all clean; largest gap 31.0 s <= 120`。守卫三项只由 `check_partition_02.py` 得出（核对输出里 PASS）。
- 下一分区 `pos_20261008_N2_0` 准入时的读数，随它的核对一并取回。
