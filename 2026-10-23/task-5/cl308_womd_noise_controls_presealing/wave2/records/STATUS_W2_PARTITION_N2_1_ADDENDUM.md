# CL477 第二波分区状态 `pos_20261008_N2_1` 的补充（十个分区的最后一个）

写前读钟：2026-11-23 22:28（+08:00）。与 `STATUS_W2_PARTITION_N2_1.md`、`STATUS_W2_GPU0_HEADROOM_N2_1.md` 一同交付。按 CL600 第 3 节从简。本文件不批准、不启动任何东西。

## 1 这一分区由存好的脚本复核（CL566 第 3 节）

脚本 `resume01/review_partition_02.sh`（`7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131`），与冻结清单 `records/REVIEW_PARTITION_02_PRE_RUN.sha256`（`27f0eac8d5de1c179ec9e5f191890eefc3ae92b397e1e4b6c7502545d75040b3`） 里的条目相同。本次运行的日志 `records/REVIEW_PARTITION_N2_1_RUN_LOG_20261123_220900.txt`（`9f40a0277bfe7db0b0c210d4f5cc8e1199065d773986e355fe077aa21fc6fbb7`），逐行：

```
script resume01/review_partition_02.sh sha256 7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131
partition N2_1 start 2026-11-23 22:09:01 +0800 log records/REVIEW_PARTITION_N2_1_RUN_LOG_20261123_220900.txt
step 0 frozen lists OK
previous N2_0 reviewed; stage end seen in records/watch_w2b/W2B_WATCH_20261123_220101.txt sha256 b58dc61faf0e14282744bc7ef6d56f34678f5281e8cc1ae54cd9198a7bea2f93
step 1-fetch start 22:11:47
step 1-fetch rc 0 22:12:01
step 2-check start 22:12:01
step 2-check rc 0 22:12:07
check output: DIFFERENT lines 0; guard line PASS 1 DIFFERENT 0; Traceback lines 0
step 3-status start 22:12:09
step 3-status rc 0 22:12:14
window 20261123_194230 20261123_220838
step 4-headroom start 22:12:21
step 4-headroom rc 0 22:12:27
partition N2_1 all steps rc 0 2026-11-23 22:12:27 +0800
```

（日志里四份冻结清单逐文件的 `OK` 行未列出，共 19 行。）取回经 `run_check2.sh`，输出 `records/PARTITION_REVIEW_N2_1_FETCH_OUTPUT.txt`（`42a2692213d32234fb39aeb0563dda13e53a51f317e27a58ae9670f1fd5c598a`），其中 `[ssh_log] #2494 host=10.4.42.241 rc=0`。

- `records/` 里 N2_1 的尝试日志共 2 份；本次之外的 `REVIEW_PARTITION_N2_1_RUN_LOG_20261123_122419.txt` 停在 93（前一分区还没有状态记录，什么都没发），已以相同摘要交付于 SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt。
- 链在本分区结束后随即进入封存：`stages 2026-11-23T22:08:38,551913316+08:00 seal_20261008 start mode=cpu`（看门读数 `W2B_WATCH_20261123_220101.txt`）。

## 2 余量

- 最低一次 20:53:15，空闲 10520 MiB，距要求（8192 MiB，`../wave1/code/admission.py`（`231c41120166a450b891c40ea94c49e3b8d05f40382841ee98dc74e9915e6bb1`））+6736 MiB；低于要求的读数 0 次（`records/STATUS_W2_GPU0_HEADROOM_N2_1.md`（`0b6e4e314e45cf58692f034651f31e2ab87e54dc2a6ad4920510f0fe6ce7a1e5`））。
- 记录里“推断：若别的账号的占用维持在最低那一次的水平或更高……”一句：固定文字，见 `records/STATUS_W2_PARTITION_N1b_2_ADDENDUM.md`（`7b34b1f7b738c14fddcd788eea11425b1b7f66c14054d2983b70b8c8c3e2f259`） 第 2 节与 `D:\Codex\2026-10-23\task-5\cl600_cl308_n1b3_acknowledged\RULING_CL308_N1B3_ACKNOWLEDGED.md`（`1b8922038935359dea897dafa8e10507c5d09ea460bb66432581ac74e310a987`） 第 3 节。
- 本分区运行中的最大保留显存 3944742912 B（约 3762 MiB，核对输出 `values` 行）。

## 3 20:23 的看门事件 `gpu0_unreadable:4024843`

- 读数 `records/watch_w2b/W2B_WATCH_20261123_202129.txt`（`ba06a5444e8112946b29d79fb52e6919f42926ebf9e79d4f54d1247af888c1f4`）；`[ssh_log] #2441 host=10.4.42.241 rc=0`；`EVENT gpu0_unreadable:4024843`；`check {"cl417": false, "event": "guard", "h5_nonzero": 0, "phase": "W2B", "stops": [], "time": "2026-11-23T20:23:09.526+0800"}`。
- 该进程在这份读数里：首次采样 `4024843:waynecheng191:1862:other`，末次 `4024843:waynecheng191:1798:unreadable`（pid:属主:MiB:类别）；本账户 thsxw 的进程只有本任务的 cl308 工作进程，没有 cl417 类别。
- 类别 `unreadable`（`resume01/s84_w2b_watch.template.sh`（`942e1c4c0a7ed2e0eefe31d89907b5e72aee1905c92a3c215418849087de53bc`） 第 72–75 行）：`/proc/<pid>/cmdline` 读出为空，而 `/proc/<pid>` 目录还在。
- 处理与 12:02 的先例（`records/STATUS_W2_CL566_REVIEW_SCRIPT.md`（`1a3ce82a045b3a14b484f521fc853e7e9e198ce202bef7b11cfe510608a59bf1`） 第 4 节）相同：对 241 没有任何动作；重新布置看门，把这一键记为已见。看门状态 `records/WATCHER_STATE_EVENT_20261123_2023_OUTPUT.txt`（`261626b1a573b05382051a2c7b773e0293c520923d7f66122447806e1cd21099`）：`repeater [47784 2026/11/23 20:24:10 C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe resume01/watch_w2b.py rc:pos_20261008_N1_0:0 rc:pos_20261008_N1_1:0 rc:pos_20261008_N1_2:0 rc:pos_20261008_N1_3:0 rc:pos_20261008_N1b_0:0 rc:pos_20261008_N1b_1:0 rc:pos_20261008_N1b_2:0 rc:pos_20261008_N1b_3:0 rc:pos_20261008_N2_0:0 gpu0_unreadable:4024843]`。
- 没有看门覆盖的时段：事件那一轮的 `now 2026-11-23T20:23:33,316138788+08:00` 到重新布置后的第一次采样 `occ 2026-11-23T20:24:12,652001332+08:00`，39.3 秒。241 自己的守卫覆盖整个阶段（核对输出）：

```
PASS guard: no unchecked tick since arming: 1 items compared
PASS guard: 292 ticks in the interval, all clean: 2 items compared
PASS guard: largest gap over the interval at most 120 s: 1 items compared
```

- 之后本阶段的 11 份读数里 4024843 出现的次数：`W2B_WATCH_20261123_202410.txt` 0 次，`W2B_WATCH_20261123_203353.txt` 0 次，`W2B_WATCH_20261123_204335.txt` 0 次，`W2B_WATCH_20261123_205315.txt` 0 次，`W2B_WATCH_20261123_210254.txt` 0 次，`W2B_WATCH_20261123_211234.txt` 0 次，`W2B_WATCH_20261123_212213.txt` 0 次，`W2B_WATCH_20261123_213153.txt` 0 次，`W2B_WATCH_20261123_214132.txt` 0 次，`W2B_WATCH_20261123_215117.txt` 0 次，`W2B_WATCH_20261123_220101.txt` 0 次。
- 本窗发送内容扫描（`records/COMMAND_SCAN_PARTITION_N2_1_BODIES_OUTPUT.txt`（`28548fef6a4c849f3a76803a4c25dcc6044b965dd223247be9dd1d04a043e453`））列出的本会话新建的发送文件：`records/review_pos_20261008_N2_1/REQUEST.sh`、`records/watch_w2b/s84_20261123_202410.sh`、`records/watch_w2b/s84_20261123_220855.sh`、`resume01/make_addendum_n2_0.py`；没有别的。

## 4 只读交叉核对（工作流 `wf_37092497-7b8`：6 个视角各重算一部分，每条不符或疑点由 1 个反驳者复查）

- 原始结果 `records/N2_1_CROSSCHECK_WORKFLOW_RESULT.json`（`b9d31b0772bae3f0e897143b3dd516fb45696a9cda30ba3177f6ce112e69b530`）；逐代理结果 `records/N2_1_CROSSCHECK_WORKFLOW_JOURNAL.jsonl`（`3c031146d816dfd351276a9131e2101c64661db2985af02435edb1918aeb6b66`）；工作流脚本 `records/N2_1_CROSSCHECK_WORKFLOW_SCRIPT.js`（`91548f61f2516e526a26e181161572232878e1243728de1b8d448ddd018a2670`）（每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件）。
- 代理调用扫描 `records/AGENT_SCAN_N2_1_CROSSCHECK_OUTPUT.txt`（`7a36b982e0afa252de61a6146cf899c68a1b04150a6b2a8a3e03acbf164613cf`）：`transcripts 9 calls {"Read": 247, "StructuredOutput": 9} outside 0`。
- 代理的结论不作证据；本文件里的处理都由本脚本从保存的文件重新算出。核对、状态记录与余量表本身没有因此改动。

| 视角 | 比较项：相符 / 不符 / 无法核 | 发现：不符 / 疑点 / 备注 | 代理自报无法核的项 |
|---|---|---|---|
| status | 21 / 0 / 0 | 0 / 0 / 0 | 3 |
| headroom | 30 / 0 / 0 | 0 / 0 / 3 | 4 |
| run-and-scans | 27 / 0 / 0 | 0 / 0 / 4 | 8 |
| check-vs-raw | 29 / 0 / 2 | 0 / 1 / 2 | 11 |
| delivery-list | 10 / 1 / 0 | 0 / 2 / 3 | 6 |
| event | 16 / 0 / 0 | 0 / 0 / 4 | 9 |

不符与疑点，逐条（“内容”是代理原话）：

| 编号 | 类别 | 内容 | 反驳者 | 处理 |
|---|---|---|---|---|
| check-vs-raw-1 | concern | Several checks depend on how the fetch picked lines out of live server state at 22:11:51, about 3 minutes into seal_20261008. RAW alone cannot tie those lines to the stage. I found no sign of a problem. | 驳回 | 不改。取回在 2026-11-23T22:11:51,813247209+08:00，stages 2026-11-23T22:08:38,551913316+08:00 seal_20261008 start mode=cpu 之后；但 RC、STAGE、H5、ADMIT、MONITOR 五类行都按本阶段名或本分区的参数筛选（`s89_partition.template.sh` 第 38、39、44、46、48 行），封存不会混进来。按取回时刻读的几项（代码文件、chain_W2B.out、STOP/YIELD、/home、H5 总数、自布置起的未查守卫）若混入封存期间的状态，只会让核对失败，不会让它误过；本次全部 PASS。 |
| delivery-list-1 | concern | This run checked three frozen lists, and 17 distinct files from their entries, that appear in neither earlier list I could read (N2_0, N1b_1). The planned N2_1 list does not add them either. The planned list therefore relies entirely on the addendum generator's recompute against all delivered lists. | 驳回 | 不成立。四份冻结清单文件本身：`records/REVIEW_PARTITION_02_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt；`records/PARTITION_REVIEW_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_PARTITION_N1_0.txt；`records/HOLD_APPROVED_CL541_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_RULING541.txt；`records/WATCH_W2B_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_NOTE02.txt；四份清单与其条目共 22 个不同的文件，22 个已在更早的清单里以相同摘要交付（按全部 18 份已交付清单比对；代理只能读其中两份）。 |
| delivery-list-2 | concern | The run does not make the watcher-state, event watcher-state, command-scan and agent-scan outputs. Neither readable earlier list carries a script that produced them, so whether the producing scripts were delivered before cannot be settled here. | 驳回 | 不成立。产出看门状态、命令扫描、发送内容扫描与代理扫描的四个脚本：`resume01/watcher_state_w2b.sh` 于 SHA256SUMS_CL308_W2_NOTE02.txt；`resume01/scan_commands_since.py` 于 SHA256SUMS_CL308_W2_PARTITION_N1b_3.txt；`resume01/scan_sent_bodies.py` 于 SHA256SUMS_CL308_W2_NOTE02.txt；`resume01/scan_agent_calls_02.py` 于 SHA256SUMS_CL308_W2_NOTE02.txt。 |

备注（代理原话，不作处理）：

- headroom-1：W2B_WATCH_20261123_193728.txt is left out by the window filter, not counted among the skipped files, so the record's '跳过 0 次（无）' does not mention it.
- headroom-2：The round that ended early (202129) and the next round (202410) are both used. The rule has no criterion on spacing or on early round ends.
- headroom-3：Cross-check: the first row's inferred free (free + own) is close to what admission actually read for N2_1.
- run-and-scans-1：The earlier attempt REVIEW_PARTITION_N2_1_RUN_LOG_20261123_122419.txt ran the N2_1 review at 12:24 local and stopped at the previous-partition check without sending anything. Neither listed command scan covers it.
- run-and-scans-2：The three section-1 REDIRECT excerpts in the N2_1 command scan are cut off before the redirect operator and target, so the scan text alone shows the category but not the written path.
- run-and-scans-3：The N2_1 window contains one Workflow tool call that no scan section itemizes. Agent activity is left to scan_agent_calls_02.py, whose output is not in my list.
- run-and-scans-4：The N2_1 command scan section 2 does not list fetch_partition.py, check_partition_02.py, make_partition_status_02.py or gpu0_headroom_02.py, although review_partition_02.sh ran them inside the window. The N2_0 scan section 2 did list them.
- check-vs-raw-2：RAW starts with two unlabelled GPU memory lines taken at fetch time. No check reads them.
- check-vs-raw-3：In the target launch record, adapter_env.device_uuid_formal is not the device that ran the stage. In the seed-07 reference the two are the same. The check compares this field to gate V of seed 08, which I could not read.
- delivery-list-3：WATCHER_STATE_EVENT_20261123_2023_OUTPUT.txt is an extra item compared with the N2_0 pattern. The run log does not name it, and I cannot tell which tool or invocation made it.
- delivery-list-4：The earlier attempt log was delivered in the N1b_1 list. It need not be repeated in N2_1 if its content is unchanged.
- delivery-list-5：The planned generator name may not be the final one. CL600 section 3 records that an earlier generator was saved again as '_02' after it stopped on a format match. If that happens for N2_1, the list must name the file that actually ran.
- event-1：4024843 was on GPU 0 from N2_1's admission and had a readable, non-cl417 command line at the first sample of the event round.
- event-2：The listed files cannot show that no command was sent to 241 between the event and the re-arm. The ssh_log sequence has one entry in that window from another call.
- event-3：The evidence of the re-arm differs in form from the 12:02 precedent.
- event-4：`age_s 14` for the new instance file is earlier than its name and the repeater start would allow, unless the age was computed about 4 s after the `now` line.

## 5 交付覆盖（按 CL600 第 3 节只列新列入的项）

- 比对的是 `records/SHA256SUMS_CL308_W2_*.txt` 共 18 份已交付清单；每一项的摘要先与现在的文件重算相同。
- 四份冻结清单的文件与其条目共 22 个不同的文件；本次运行输出所记的脚本、运行器与这些脚本载入的文件另有 5 个。合计 27 个，其中 27 个已在更早的清单里以相同摘要交付。
- 新列入本次清单：无。

## 6 扫描与看门

- 命令扫描 `records/COMMAND_SCAN_PARTITION_N2_1_OUTPUT.txt`（`02b99280b1b2c169ee7e405d5e2a64a95f96208d82bea8ea50764e570d8a7107`）：`window 2026-11-23T11:45:37.158Z to 2026-11-23T14:12:35.309Z tool calls 31 {'Bash': 15, 'mcp__ccd_turn__update_plan': 10, 'Workflow': 1, 'Write': 1, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 1, 'Read': 2}`；`## counts {"1:REDIRECT": 3, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 6, "3:created": 1, "6:compared": 163, "6:different": 0}`。与上一窗（records/COMMAND_SCAN_PARTITION_N2_0_OUTPUT.txt）重叠 203 毫秒（起点参数只到整秒）。第 1 节标出 3 行：摘要清单的 `set -C` 新建 1 行，记忆文件追加 2 行，其他 0 行。
- 命令扫描第 3 节（Write / Edit）原样：`2026-11-23T11:57:53.982Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_addendum_n2_0.py`。
- 发送内容扫描 `records/COMMAND_SCAN_PARTITION_N2_1_BODIES_OUTPUT.txt`（`28548fef6a4c849f3a76803a4c25dcc6044b965dd223247be9dd1d04a043e453`）：`pattern self-test: 10 strings, missed []`；`files 4, flagged lines 0`。
- 本机看门 `records/WATCHER_STATE_N2_1_OUTPUT.txt`（`7d95a806d625b7b5b5acb23da5641cf7cf391358851a84ad3008f35af0accaee`）：`newest s84_20261123_220855.sh age_s 228`；`===== end rc 0 2026-11-23 22:12:44 +0800`。重新布置的看门带十个分区的 rc 键与 `gpu0_unreadable:4024843`，等封存与验收。

## 7 未核

- 读数之间 GPU 0 的占用（CL600 第 2 节：快照不算读数）；4024843 命令行为空的原因（推断是那个进程正在退出）。
- 交叉核对的 check-vs-raw 视角列为无法核的守卫项：`guard: no unchecked tick; 292 ticks all clean; largest gap 31.0 s`。守卫三项只由 `check_partition_02.py` 得出（核对输出里 PASS）。
- 封存 `seal_20261008` 与验收：照 CL557 的读取程序另行核对与交付。
