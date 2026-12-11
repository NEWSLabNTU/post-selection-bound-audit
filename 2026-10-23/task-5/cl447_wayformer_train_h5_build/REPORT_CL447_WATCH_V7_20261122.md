# CL447：监视 v7 已演练、已启动（2026-11-22 22:18）

- 用处：20 批训练 H5 齐全并逐批核过身份，Wayformer 三颗种子才能开训。监视只负责让失败与中转积压及时报出来，所以它判断的状态必须完整，而且必须是它自己这一轮的。
- 裁定：`cl513_cl447_watch_v7/RULING_CL447_WATCH_V7.md`，`512128de72bdab14bf8689b5ee796f98a1bdfdf9349a7556a12a719087d6be4a`。
- 时间：未注明的是本机时钟；243 慢约 176 秒。

## 0. 结论

1. **v7 在跑，第一轮真实轮询通过启动后核对。** 演练一次通过：30 例整轮演练、12 轮已存轮询回放，0 例不符。演练期间没有发出状态脚本的 SSH。
2. **20:58:31 之后的空档没有漏掉失败（限于第一轮能看到的范围，见第 3 节）：** 两种中转情况 0、0；驱动在；没有未确认的告警行；空档内没有新 PASS。
3. **0015 的 WRITE 已完成（退出码 0，243 时钟 22:09:42），还没有开始 EXPECT；0016 在 EXPECT。** 推断 0015 在等串行锁（EXPECT 一次只跑一个），没有去读锁。
4. `ssh_log.py`、243 的状态脚本、两份判定脚本、v6 都按字节未变。243 上没有写入，没有发信号。

## 1. 与裁定不同的一处：用了一次 workflow

- 裁定写“不使用 workflow 技能、不使用子代理、不做多代理编排”。**用户在同一条消息里自己写了“You can use the workflow to help you”，我按用户的话做，范围压到最小。** 这只是本次例外，默认仍不编排。
- 只用于运行前的只读审读：三个视角各一个代理，一个代理专门反驳，共 4 个（约 45.6 万 token）。它们不跑命令、不写文件、不连服务器；演练、启动与全部核对都由本会话自己做。
- 用脚本核了代理实际做过的调用：只有 Read、Grep 与结构化输出，读的路径都在给定清单内（`records/watch_v7/check_agents.txt`）。

它查出的问题与我的处理（原文与裁决在 `records/watch_v7/review/`）：

| 意见（去重后 7 条） | 事实 | 处理 | 被否掉的做法 |
|---|---|---|---|
| ruling-1：演练的“干净”中转日志取自会增长的真日志；空档里若真有坏块，演练会误判失败，v7 起不来 | 核实成立 | 改为上一轮正常轮询判断过的那段字节前缀，按当时记下的 SHA 钉住 | 用当前日志并临时改预期：预期就不再是运行前写定的 |
| ruling-2：第一轮若因驱动消失或事件而退出，空档报告什么都不印 | 核实成立 | 各部分分别读、分别印 | 出事时手工拼报告：那就成了内联核对 |
| ruling-3：第一轮正常报警退出会被判成启动失败 | 核实成立 | 只对退出 2、3、5 且输出对得上时放行；4、6、7 仍停 | 去掉“必须只有 v7 在跑”：会放过真正的启动失败 |
| ruling-4：查进程的模式看不到相对路径或无版本号的旧监视 | 核实成立 | 放宽识别范围，只会多发现 | 只靠约定启动写法：看不到别的写法启动的旧监视 |
| ruling-5：空档里的 verified 行跨两只时钟比较 | 核实成立 | 两端都用本机时钟，并印出该批 PASS 时间 | 只加 176 秒常数：偏移会变，应按本轮实测 |
| ruling-6：回放范围的说法比代码宽 | 代码差异属实，影响未证 | 改说法，并印出没比的轮次 | 扩大范围：更早的轮询形状不同，会混入无关失败 |
| rehearsal-2：“取错一轮”一例分不出两道绑定各自是否有效 | 核实成立（只是演练覆盖） | 加两例，各只错一路输出 | 保持一例：有一道失效也看不出来 |

全部改在运行之前，另存 v2 文件；v1 从未运行，原样保留。绑定脚本与 v7 生成脚本不需要改。

## 2. v7

```diff
2c2,3
< # v6 (from v5 by code/watch_v6/make_watch_v6.py, ruling 5e38e682): relay speed no longer exits; two relay cases do.
---
> # v7 (from v6 by code/watch_v7/make_watch_v7.py, ruling 512128de): the state is this round's complete stderr
> #   from the wrapper's log (code/watch_v7/full_state_v1.py); if it cannot be bound, exit 7 and judge nothing.
11a13
> PHB=$T5/cl131_post_seed2_tools/phase_b
15c17
< OUT=$B/raw/watch_v3g_v6; mkdir -p "$OUT"
---
> OUT=$B/raw/watch_v3g_v7; mkdir -p "$OUT"
20c22,25
<   if python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.243 --script "$B/remote/s_r25_state.sh" --timeout 120 > "$F.b64" 2> "$F.txt" && grep -q '=== progress' "$F.txt"; then
---
>   python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.243 --script "$B/remote/s_r25_state.sh" --timeout 120 > "$F.b64" 2> "$F.tail"
>   WRC=$?
>   python -B "$B/code/watch_v7/full_state_v1.py" "$PHB" "$F.b64" "$F.tail" "$F.txt" > "$F.source" 2>&1 || { echo "STATE_SOURCE_ERROR $F"; cat "$F.source"; exit 7; }
>   if [ "$WRC" = 0 ] && grep -q '=== progress' "$F.txt"; then
```

`full_state_v1.py` 除裁定要求的编号、主机、SHA 三道，还核一道“就是这一轮”：本轮收到的 stdout 等于该条日志的 stdout，本轮收到的 stderr 是该条日志 stderr 的结尾。任何一项不符、缺失或本轮没有 `[ssh_log]` 行：退出 7，不做任何判定。

| 文件 | SHA-256 |
|---|---|
| `remote/watch_v3g_v7.sh` | `46161b703650f8472e4ba34f8070b93e4247730522c9929a0e3be8a80df261a6` |
| `code/watch_v7/full_state_v1.py` | `d0b38825d921b71197a40118acc10c9048ee0ee1269528cef55e896e069f1d71` |
| `code/watch_v7/make_watch_v7.py` | `52087c384dddd19bf1d531cb35fb02a08323db30d5b7d25dd9e14c881f41f7e3` |
| `code/watch_v7/replay_wrapper_v2.py` | `8a373d09e44add5f52283336adbc495c8d617406c14bdf31e052f57422de6c05` |
| `code/watch_v7/rehearse_v7_v2.py` | `7cfaee0822fd2f3a9886e75affa1f0d1c847547cfd5ee35c0532475999d6f970` |
| `code/watch_v7/first_poll_v2.py` | `db2205e24fc3e7f131f7bd5af4c95cd9eab44ae0ac05b032ff108bfd714aea4f` |
| `code/watch_v7/check_start_v2.py` | `c4cc6cc7fe030f43d963e516bb6c97256ecc093b247723d29a27763e43cda084` |
| `code/watch_v7/make_v2_drafts.py` | `4df5c5f59e6793b5d6f15a50c1b74633053b9d88a21322b25efa83159661c919` |
| `code/watch_v6/make_substitute_logs_v1.py` | `72f4f0c08000a8b9dc84f223071dca9717d6725c06b8493e1861582a91e36343` |

演练（预期在运行前写在脚本里；只跑了一次）：

```text
SCOPE relay log = the first 36219 bytes, sha256 ce54a3ed81986c8e44bc043b625c540cd53514982bd87e3c2a8f563ed2de8c7b, as the last clean poll judged
A_failed_poll                      OK want=0 got=0 
B_long                             OK want=0 got=0 
B_long_buried_event                OK want=3 got=3 
B_long_driver_absent               OK want=2 got=2 
B_long_non_ascii                   OK want=0 got=0 
C_clean                            OK want=0 got=0 
C_slow                             OK want=0 got=0 
C_unverified                       OK want=5 got=5 
C_failed_chunk                     OK want=5 got=5 
D_entry_other_host                 OK want=7 got=7 
D_line_other_host                  OK want=7 got=7 
D_meta_host                        OK want=7 got=7 
D_stderr_one_byte                  OK want=7 got=7 
D_stdout_one_byte                  OK want=7 got=7 
D_wrong_round                      OK want=7 got=7 
D_round_stdout                     OK want=7 got=7 
D_round_stderr                     OK want=7 got=7 
D_meta_n                           OK want=7 got=7 
D_meta_rc                          OK want=7 got=7 
D_meta_unreadable                  OK want=7 got=7 
D_entry_absent                     OK want=7 got=7 
E_no_line                          OK want=7 got=7 
E_wrapper_crash                    OK want=7 got=7 
E_two_lines                        OK want=7 got=7 
F_ssh_failure                      OK want=0 got=0 
F_timeout                          OK want=0 got=0 
F_ssh_then_recovered               OK want=0 got=0 
F_time_absent                      OK want=6 got=6 
F_new_progress                     OK want=0 got=0 
F_no_progress_change               OK want=0 got=0 
SCOPE stored polls compared=12 (v3, v5, v6 with a .flags file); present but not compared=5 ['watch_v3g/state_20261122T155141', 'watch_v3g/state_20261122T155212', 'watch_v3g/state_20261122T162217', 'watch_v3g/state_20261122T165222', 'watch_v3g/state_20261122T172231']
P watch_v3g_v3/state_20261122T174235 OK STATE_SOURCE ssh#1584 host=10.4.42.243 rc=0 bytes=2705 passed_on=2747 sha256=20c23a619ae4a
P watch_v3g_v3/state_20261122T181242 OK STATE_SOURCE ssh#1596 host=10.4.42.243 rc=0 bytes=2973 passed_on=3020 sha256=97eb734f019e8
P watch_v3g_v3/state_20261122T184250 OK STATE_SOURCE ssh#1607 host=10.4.42.243 rc=0 bytes=3054 passed_on=3102 sha256=74e458c8355ff
P watch_v3g_v3/state_20261122T191255 OK STATE_SOURCE ssh#1617 host=10.4.42.243 rc=0 bytes=3253 passed_on=3305 sha256=e34d05304fd24
P watch_v3g_v3/state_20261122T194304 OK STATE_SOURCE ssh#1629 host=10.4.42.243 rc=0 bytes=3643 passed_on=3701 sha256=5f9a6b9f48840
P watch_v3g_v3/state_20261122T194600 OK STATE_SOURCE ssh#1632 host=10.4.42.243 rc=0 bytes=3643 passed_on=3701 sha256=0bea044019091
P watch_v3g_v3/state_20261122T201607 OK STATE_SOURCE ssh#1643 host=10.4.42.243 rc=0 bytes=3861 passed_on=3923 sha256=24e9a3a451d8a
P watch_v3g_v5/state_20261122T201441 OK STATE_SOURCE ssh#1642 host=10.4.42.243 rc=0 bytes=3862 passed_on=3924 sha256=e1b4752be2056
P watch_v3g_v5/state_20261122T204451 OK STATE_SOURCE ssh#1651 host=10.4.42.243 rc=0 bytes=3862 passed_on=3924 sha256=fcade2651bcfd
P watch_v3g_v6/state_20261122T202824 OK STATE_SOURCE ssh#1645 host=10.4.42.243 rc=0 bytes=3862 passed_on=3924 sha256=eb883c8912d2f
P watch_v3g_v6/state_20261122T205831 OK STATE_SOURCE ssh#1657 host=10.4.42.243 rc=0 bytes=3863 passed_on=3925 sha256=4660d3b0d0c10
P watch_v3g_v6/state_20261122T212839 OK STATE_SOURCE ssh#1674 host=10.4.42.243 rc=0 bytes=4205 passed_on=4060 sha256=fbed738b2513b
REHEARSAL PASS cases=30 stored_polls=12 bad=0
```

- 原始输出：`records/watch_v7/rehearsal_run1.txt`；每例的替身脚本、输入与输出在 `records/watch_v7/run1/`。
- 裁定要的三类是 A、B、C；另加的两例是 D（含各变体）与 E；F 是沿用 v6 的行为。
- 替身用的是原版 `ssh_log.py` 本身，只把它启动 ssh 的那一步换成已存字节。v7 里被替换的只有五行：包装调用、日志目录、CL471 日志、输出目录、sleep。这五行的真实写法由第一轮真实轮询检验，sleep 一行除外。
- 演练期间没有发 SSH 的核对：`records/watch_v7/check_no_ssh.txt`。

```text
window 2026-11-22T22:14:56+08:00 .. 2026-11-22T22:18:04+08:00; calls with the state script: 0; other calls (other scripts): 5
NO_SSH_CHECK CHECKS_PASS
```

启动后核对：

```text
C1 listed files                                          OK 8
C1 ssh_log.py                                            OK a921bbcc
C1 s_r25_state.sh                                        OK 7ace3cc7
C1 watch_flags_v2.py                                     OK 44047339
C1 relay_cases_v1.py                                     OK 15783205
C1 relay_rate_v1.py                                      OK d78cfcee
C1 watch_v3g_v6.sh                                       OK 5141a9d1
C1 watch_ack_v3.txt                                      OK 5731e1b6
C1 relay_reported.txt                                    OK e3b0c442
C2 listed files                                          OK 9
C2 watch_v3g_v7.sh                                       OK 46161b70
C2 full_state_v1.py                                      OK d0b38825
C2 make_watch_v7.py                                      OK 52087c38
C2 replay_wrapper_v2.py                                  OK 8a373d09
C2 rehearse_v7_v2.py                                     OK 7cfaee08
C2 first_poll_v2.py                                      OK db2205e2
C2 check_start_v2.py                                     OK c4cc6cc7
C2 make_v2_drafts.py                                     OK 4df5c5f5
C2 make_substitute_logs_v1.py                            OK 72f4f0c0
C3 rehearsal                                             OK 
C4 process list readable                                 OK 
C4 only v7 is running                                    OK ['19416:v7', '16456:v7', '19628:v7']
C5 first poll = logged stderr                            OK ssh#1698
START_CHECK CHECKS_PASS
```

## 3. 第一轮真实轮询：补 20:58:31 之后的空档

```text
poll state_20261122T221826; watch: running
STATE_SOURCE ssh#1698 host=10.4.42.243 rc=0 bytes=3859 passed_on=3923 sha256=ce364a4c4c3a0847c3bef1445839c4a56b831b9748e759064d40e5cc4727531e
window: 243 clock 2026-11-22T20:55:36 .. 2026-11-22T22:15:30; local clock 2026-11-22T20:58:31 .. 2026-11-22T22:18:26
relay cases (as the watch judged)
  case 1 (PASS over 2 h, not verified): 0
  case 2 (chunk line not ok, whole log): 0
  SUMMARY now_243=2026-11-22T22:15:30+08:00 passed=14 verified=10 outside_log=4 hits=0
driver wf_driver_v3g present: True
batch 0015: running=none | last event: 2026-11-22T22:09:42+0800 0015 shell_end WRITE   0 | progress: none
batch 0016: running=['EXPECT'] | last event: 2026-11-22T21:59:40+0800 0016 shell_start EXPECT | progress: none
events inside the window: 3
  2026-11-22T21:59:40+0800 0016 shell_end WRITE   0
  2026-11-22T21:59:40+0800 0016 shell_start EXPECT
  2026-11-22T22:09:42+0800 0015 shell_end WRITE   0
progress lines inside the window: 0
relay "verified" lines inside the window (local clock): 0
flag lines not acknowledged: 0
state /dev/sda1      15873632428032 10011611414528 5701995241472  64% /mnt/disk1
state MemAvailable:   26974068 kB
state SwapFree:            224 kB
FIRST_POLL COMPLETE
```

这一轮看得到的范围：事件表里空档内的全部行、整份进度记录、整份中转日志。看不到的：空档里发生过又消失、且不留事件的状况（例如一时的内存紧张）。

## 4. 已知的限制

- **两个会话恰好同时经 `ssh_log.py` 连 243 时，** 输的一方不会印 `[ssh_log]` 行，v7 会按裁定退出 7（v6 会当作连接失败重试）。这是会误停、不会误放；发生时照裁定立即报告，不自动重启。
- 0020 通过后驱动退出，v7 随之以 DRIVER_GONE 退出；那时补算一次两种中转情况。
- 243 状态脚本取回的回执只到 `001x`，不含 0020。20 批报告会另用一份只读脚本取 0020 的回执，不改状态脚本。
- 监视随本会话停止。243 的可用内存约 27 GB、swap 剩 224 kB，被外部终止的风险仍在；`/mnt/disk1` 可用 5.702 TB。

## 5. 破坏性命令扫描

范围：停下报告之后本会话的全部工具调用、4 个代理的全部工具调用，及其运行或发送的脚本。扫描脚本 v6 相对 v5 只多读代理的记录，并把新目录与上一份 SHA 清单纳入（`records/watch_v7/scan_v6.diff`）。它印出的“.. 14:08:05”是最后一条代理调用的时间，因为代理记录排在末尾；主会话的调用实际扫到 14:19:15（UTC，见命中行）。REMOVE 命中是补充 14 的旧生成器文本，没有运行；APPEND 是会话记忆与一份旧脚本的文本。

```text
CL447 destructive-command scan (discipline v2, rule 12)
script_sha256 97fc63ff48ce5816ca6991b86bcfe1ad6aad53c3ac4f40ed3ef6e0831c79e5d8
scope: tool calls after the previous delivery (message containing '2acbcaba5a25de1f5c6ffaf87438024e4b014e850ae0c978c26d515908cad851', 2026-11-22T13:31:28.658Z)
tool calls scanned: 134, 2026-11-22T13:55:02.499Z .. 2026-11-22T14:08:05.420Z
by tool: {'mcp__ccd_turn__update_plan': 6, 'Bash': 16, 'Write': 13, 'Workflow': 1, 'Read': 76, 'StructuredOutput': 4, 'Grep': 18}
subagent transcripts with entries after the marker: 4; their tool calls: {'agent-a8620e6f73f09b3c6.jsonl': 20, 'agent-a8a87c3d9eede912a.jsonl': 27, 'agent-a9114a934b6418955.jsonl': 26, 'agent-adb45c1460e89349f.jsonl': 25}
script files scanned: 61; named in a call but absent locally: []
hits: {'APPEND': 2, 'NO_RESULT_RECORDED': 1, 'REMOVE': 1, 'WRITE_NEW_FILE': 13}
REMOVE: 1
MOVE: 0
SIGNAL: 0
earlier delivered files re-hashed: 496; changed or absent: 0 []
WRITE_NEW_FILE              call 5 2026-11-22T13:58:18.422Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\full_state_v1.py
WRITE_NEW_FILE              call 6 2026-11-22T13:58:28.580Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\make_watch_v7.py
WRITE_NEW_FILE              call 7 2026-11-22T13:58:44.687Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\replay_wrapper_v1.py
WRITE_NEW_FILE              call 8 2026-11-22T13:59:27.900Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\rehearse_v7_v1.py
WRITE_NEW_FILE              call 9 2026-11-22T13:59:41.216Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\first_poll_v1.py
WRITE_NEW_FILE              call 10 2026-11-22T13:59:52.113Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\check_start_v1.py
WRITE_NEW_FILE              call 14 2026-11-22T14:01:21.622Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\make_scan_v6.py
WRITE_NEW_FILE              call 19 2026-11-22T14:12:57.661Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\save_review_v1.py
WRITE_NEW_FILE              call 22 2026-11-22T14:13:57.878Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\make_v2_drafts.py
WRITE_NEW_FILE              call 23 2026-11-22T14:14:20.098Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\first_poll_v2.py
WRITE_NEW_FILE              call 24 2026-11-22T14:14:33.782Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\check_start_v2.py
WRITE_NEW_FILE              call 28 2026-11-22T14:18:15.844Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\check_no_ssh_in_rehearsal_v1.py
WRITE_NEW_FILE              call 34 2026-11-22T14:19:00.263Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v7\check_agents_v1.py
NO_RESULT_RECORDED          call 36 2026-11-22T14:19:15.963Z Bash | {"command": "set -C; cd \"D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build\"; D=records/watch_v7\ncat >> \"/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayformer-
APPEND                      call 36 2026-11-22T14:19:15.963Z Bash line:2 | cat >> "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayformer-h5-build-in-progress.md" <<'EOF'
APPEND                      script code/s14/append_access_log_v1.py:26 | with open(log, 'ab') as f:
REMOVE                      script code/s14/gen_delete_for_review_v1.py:39 | rm -rf --one-file-system @PATH@
```
