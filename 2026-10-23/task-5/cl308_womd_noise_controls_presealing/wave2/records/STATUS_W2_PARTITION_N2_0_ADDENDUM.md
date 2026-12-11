# CL477 第二波分区状态 `pos_20261008_N2_0` 的补充

写前读钟：2026-11-23 19:58（+08:00）。与 `STATUS_W2_PARTITION_N2_0.md`、`STATUS_W2_GPU0_HEADROOM_N2_0.md` 一同交付。按 CL600 第 3 节从简。本文件不批准、不启动任何东西。

## 1 这一分区由存好的脚本复核（CL566 第 3 节）

脚本 `resume01/review_partition_02.sh`（`7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131`），与冻结清单 `records/REVIEW_PARTITION_02_PRE_RUN.sha256`（`27f0eac8d5de1c179ec9e5f191890eefc3ae92b397e1e4b6c7502545d75040b3`） 里的条目相同。本次运行的日志 `records/REVIEW_PARTITION_N2_0_RUN_LOG_20261123_194246.txt`（`bd4c28c055d411cd068186495341c95ebedc35954090ec9ddcd6838c515a0e7a`），逐行：

```
script resume01/review_partition_02.sh sha256 7c55bc04a2e85af9de9840701f34990a9ea7aa1f742e6541ab63dcf3dde3f131
partition N2_0 start 2026-11-23 19:42:47 +0800 log records/REVIEW_PARTITION_N2_0_RUN_LOG_20261123_194246.txt
step 0 frozen lists OK
previous N1b_3 reviewed; stage end seen in records/watch_w2b/W2B_WATCH_20261123_193728.txt sha256 e3ba49030f6bf6d8d268730f080fdcf669cc3974103930959befb1faffd1f824
step 1-fetch start 19:45:00
step 1-fetch rc 0 19:45:10
step 2-check start 19:45:10
step 2-check rc 0 19:45:15
check output: DIFFERENT lines 0; guard line PASS 1 DIFFERENT 0; Traceback lines 0
step 3-status start 19:45:17
step 3-status rc 0 19:45:22
window 20261123_170122 20261123_194230
step 4-headroom start 19:45:27
step 4-headroom rc 0 19:45:29
partition N2_0 all steps rc 0 2026-11-23 19:45:30 +0800
```

（日志里四份冻结清单逐文件的 `OK` 行未列出，共 19 行。）取回经 `run_check2.sh`，输出 `records/PARTITION_REVIEW_N2_0_FETCH_OUTPUT.txt`（`072ff22dd51ea038fb441b108d49259636c36400f45745505e918217c597a1be`），其中 `[ssh_log] #2424 host=10.4.42.241 rc=0`。

## 2 余量

- 最低一次 17:11:59，空闲 4487 MiB，距要求（8192 MiB，`../wave1/code/admission.py`（`231c41120166a450b891c40ea94c49e3b8d05f40382841ee98dc74e9915e6bb1`））+703 MiB；低于要求的读数 0 次（`records/STATUS_W2_GPU0_HEADROOM_N2_0.md`（`f2e232952230f024c3137278247ac3cfa9591007675fc565161e6b04527f5e82`））。
- 记录里“推断：若别的账号的占用维持在最低那一次的水平或更高……”一句：固定文字，见 `records/STATUS_W2_PARTITION_N1b_2_ADDENDUM.md`（`7b34b1f7b738c14fddcd788eea11425b1b7f66c14054d2983b70b8c8c3e2f259`） 第 2 节与 `D:\Codex\2026-10-23\task-5\cl600_cl308_n1b3_acknowledged\RULING_CL308_N1B3_ACKNOWLEDGED.md`（`1b8922038935359dea897dafa8e10507c5d09ea460bb66432581ac74e310a987`） 第 3 节。
- 本分区运行中的最大保留显存 3944742912 B（约 3762 MiB，核对输出 `values` 行）。

## 3 只读交叉核对（工作流 `wf_1d26df0a-d60`：5 个视角各重算一部分，每条不符或疑点由 1 个反驳者复查）

- 原始结果 `records/N2_0_CROSSCHECK_WORKFLOW_RESULT.json`（`92f4510fa5c14b5eeac9c151080a4152a2ac281b49db4fa3cbae6692c1229726`）；逐代理结果 `records/N2_0_CROSSCHECK_WORKFLOW_JOURNAL.jsonl`（`1d9398b0fe59ead7ef807c7231795aa32143e0f1f9eb3f016ccfdc2cc08fe83f`）；工作流脚本 `records/N2_0_CROSSCHECK_WORKFLOW_SCRIPT.js`（`4604d1780288f44a897eadc6cae4b4ebcceb626d6899a1acf7e4ad1c91315c60`）（每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件）。
- 代理调用扫描 `records/AGENT_SCAN_N2_0_CROSSCHECK_OUTPUT.txt`（`4a0c12c8b208c9cda15e57d87a2f6757d36bd1ec66da29a4f87177af49ba4b93`）：`transcripts 8 calls {"Read": 230, "StructuredOutput": 8} outside 0`。
- 代理的结论不作证据；本文件里的处理都由本脚本从保存的文件重新算出。核对、状态记录与余量表本身没有因此改动。

| 视角 | 比较项：相符 / 不符 / 无法核 | 发现：不符 / 疑点 / 备注 | 代理自报无法核的项 |
|---|---|---|---|
| status | 26 / 0 / 0 | 0 / 0 / 1 | 3 |
| headroom | 29 / 0 / 0 | 0 / 0 / 1 | 5 |
| run-and-scans | 31 / 1 / 0 | 1 / 0 / 5 | 9 |
| check-vs-raw | 24 / 0 / 2 | 0 / 0 / 0 | 11 |
| delivery-list | 12 / 0 / 1 | 0 / 2 / 4 | 7 |

不符与疑点，逐条（“内容”是代理原话）：

| 编号 | 类别 | 内容 | 反驳者 | 处理 |
|---|---|---|---|---|
| run-and-scans-1 | mismatch | Item 4: the N2_0 command scan window start should equal the N1b_3 scan window end. The two strings differ. | 驳回 | 不改。起点参数只到整秒（`scan_commands_since.py` 第 16 行），扫描收入时间戳不早于该秒的调用（`supp03/scan_commands.py` 第 48 行），所以本窗从 2026-11-23T09:05:30.588Z 起，上一窗止于 2026-11-23T09:05:30.842Z，重叠 254 毫秒：这段里的调用两窗都计，不会漏。 |
| delivery-list-1 | concern | Step 0 of this run read the four frozen list files themselves. They are not in the planned N2_0 list or in either readable earlier list, and the addendum recompute as described may not catch them. | 驳回 | 不成立。四份冻结清单文件本身的交付：`records/REVIEW_PARTITION_02_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt；`records/PARTITION_REVIEW_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_PARTITION_N1_0.txt；`records/HOLD_APPROVED_CL541_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_RULING541.txt；`records/WATCH_W2B_PRE_RUN.sha256` 于 SHA256SUMS_CL308_W2_NOTE02.txt（按全部 17 份已交付清单比对；代理只能读其中两份）。 |
| delivery-list-2 | concern | 13 of the 18 distinct frozen-list entries checked in step 0 are in neither the N1b_3 list nor the N1b_2 list. The planned N2_0 list does not carry them either, so it is complete only if an earlier list delivered each one with the same digest. | 驳回 | 不成立。四份冻结清单与其条目共 22 个不同的文件，22 个已在更早的清单里以相同摘要交付，0 个列入本次清单（第 4 节）。 |

备注（代理原话，不作处理）：

- status-1：The forecasts are based only on wave-1 stage durations, and the measured N2_0 time is well above both wave-1 values, so the inferred forecasts are probably early.
- headroom-1：W2B_WATCH_20261123_165746.txt is not used and is not counted among the skipped files; the record does not mention it.
- run-and-scans-2：The stage-end file is named 5 min before the stage end it is said to show. This fits a watcher round that runs about 9 min 41 s and ends early when the stage ends, and N1b_3 shows the same pattern. I could not read the file's content.
- run-and-scans-3：Section 2 of the N2_0 command scan adds four files and drops one compared with N1b_3. make_partition_status_02.py was run inside the N1b_3 window (step 3 of the N1b_3 run, 17:04:50 local) but is missing from N1b_3 section 2. The rule that decides which files section 2 lists is not visible to me.
- run-and-scans-4：Three scripts run through run_check2.sh are in none of the four frozen lists in scope, so I could check their digests only before against after.
- run-and-scans-5：The watcher age is 4 s more than the file name implies. It is consistent if the age was taken about 4 s after the 'now' line, before the run ended at 19:45:45. The script that computes the age is not in scope.
- run-and-scans-6：The section-1 command lines are cut short, so the redirect target of the set -C line and the two memory appends cannot be seen.
- delivery-list-3：N1b_3 delivered resume01/scan_commands_since.py, which is not in the planned N2_0 list. The omission is right only if the N2_0 command scans used this wrapper and its content is unchanged.
- delivery-list-4：The N1b_3 entries made only because its generator stopped on a format match have no N2_0 counterpart. That is correct unless the N2_0 generator also needs a _02 rerun.
- delivery-list-5：This run used scripts it does not name, so their delivery cannot be checked from the run log. They are the producers of the watcher-state, command-scan and agent-scan outputs in the planned list.
- delivery-list-6：The stage-end check is consistent only if the watcher file named 19:37:28 was still being written at 19:42:30 or later. It cannot be checked here, because that file is outside my scope and is never delivered.

## 4 交付覆盖（按 CL600 第 3 节只列新列入的项）

- 比对的是 `records/SHA256SUMS_CL308_W2_*.txt` 共 17 份已交付清单；每一项的摘要先与现在的文件重算相同。
- 四份冻结清单的文件与其条目共 22 个不同的文件；本次运行输出所记的脚本、运行器与这些脚本载入的文件另有 5 个。合计 27 个，其中 27 个已在更早的清单里以相同摘要交付。
- 新列入本次清单：无。

## 5 扫描与看门

- 命令扫描 `records/COMMAND_SCAN_PARTITION_N2_0_OUTPUT.txt`（`83648d4ad24399ac8393938be0360a2bb0b8ad43849908e3c3b6745bb5ca62cd`）：`window 2026-11-23T09:05:30.588Z to 2026-11-23T11:45:37.361Z tool calls 47 {'Bash': 24, 'mcp__ccd_turn__update_plan': 11, 'Read': 5, 'Workflow': 1, 'Write': 2, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 3}`；`## counts {"1:REDIRECT": 4, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 6, "3:created": 2, "6:compared": 163, "6:different": 0}`。第 1 节标出 4 行：摘要清单的 `set -C` 新建 1 行，记忆文件追加 0 行，只读 `python -c` 探针里的比较符 `<` `>`（不是重定向） 1 行，其他 2 行（原样）：`2026-11-23T09:20:59.011Z REDIRECT \| cd /c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory && printf '\n## 2026-11-23 17:21 N1b_3 delivered\n- N1b_3 59/59, 14:31:13-17:01:21 (150.1 min), guard 299 clean, gap 31 s; headro`；`2026-11-23T10:46:52.509Z REDIRECT \| cd /c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory && printf '\n## 2026-11-23 18:46 CL600 ruling (1b892203, cl600_cl308_n1b3_acknowledged)\n- N1b_3 acknowledged; device_uuid_formal`。
- 命令扫描第 3 节（Write / Edit）原样：`2026-11-23T09:18:44.025Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_addendum_n1b_3.py`；`2026-11-23T09:20:11.369Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\resume01\make_addendum_n1b_3_02.py`。
- 本窗内按用户转来的路径核对摘要并读过两份本任务目录之外的文件：`D:\Codex\2026-10-23\task-5\cl600_cl308_n1b3_acknowledged\RULING_CL308_N1B3_ACKNOWLEDGED.md`（`1b8922038935359dea897dafa8e10507c5d09ea460bb66432581ac74e310a987`）；`D:\Codex\2026-10-23\task-5\cl579c_cl286_n_launch_ruling\LAUNCH_CL286_N_R2C.md`（`8aed02828ad377f9c6186971ba50567690210d39f3f278864430e574815aae58`）。后者误投本会话，未执行其中任何一步，用户已确认它属于 CL286 会话。
- 发送内容扫描 `records/COMMAND_SCAN_PARTITION_N2_0_BODIES_OUTPUT.txt`（`574fb7163fac1d534e763d8716f40dcf4d2c2d78565a5820cd92cd6f818a7a01`）：`pattern self-test: 10 strings, missed []`；`files 4, flagged lines 0`。
- 本机看门 `records/WATCHER_STATE_N2_0_OUTPUT.txt`（`6fd56772aa78bd1dc3e342eb060cb90ab2a5a8d4ca16ca56cea7b8161a08de69`）：`newest s84_20261123_194242.sh age_s 182`；`===== end rc 0 2026-11-23 19:45:45 +0800`。重新布置的看门带 9 个已见的键，含 `rc:pos_20261008_N2_0:0`。

## 6 未核

- 读数之间 GPU 0 的占用（CL600 第 2 节：快照不算读数）。
- 交叉核对的 check-vs-raw 视角列为无法核的守卫项：`guard: no unchecked tick; 321 ticks all clean; largest gap 31.0 s`。守卫三项只由 `check_partition_02.py` 得出（核对输出里 PASS）。
- 下一分区 `pos_20261008_N2_1` 准入时的读数，随它的核对一并取回。
