# CL447 停下报告：监视 v6 因自身核对报错而退出（2026-11-22 21:28）

- 用处：20 批训练 H5 齐全并逐批核过身份，Wayformer 才能开训。监视负责让失败与中转积压及时报出来，所以它读到的状态必须完整。
- 时间：未注明的是本机时钟；243 慢约 176 秒。

## 0. 结论

1. **监视停了，构建没有受影响。** 出错那一轮 243 发来的完整状态（243 时钟 21:25:44）：驱动在跑，0015、0016 的 WRITE 及其内建检查在跑，列出的事件里没有失败。243 上什么都没有动。
2. **报错的是我自己的监视：** `relay_cases_v1.py` 读不到 243 的时间行，按设计报错退出（退出码 6），没有放行。
3. **原因已查明：** `ssh_log.py` 第 57 行只转发远端 stderr 的最后 4,000 个字符，而 243 的状态脚本把状态写在 stderr。这一轮状态有 4,205 个字符，开头 205 个被截掉，时间行在其中。
4. **此前没有因此漏报：** 查了能对上日志的 24 轮已存状态，只有这一轮被截；被截掉的事件行和进度行为 0。
5. **按纪律第 1、8 条停在这里：** 没有改核对脚本，没有换输入重跑那项核对，没有重启监视。修法见第 3 节，等批准。

## 1. 第一次的原始输出

```text
RELAY_CASES_ERROR D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/raw/watch_v3g_v6/state_20261122T212839
ERROR AttributeError: 'NoneType' object has no attribute 'group'
exit 6

[exited with code 0]
```

那一轮的文件原样保留在 `raw/watch_v3g_v6/state_20261122T212839.*`，SHA 清单：

```text
b4d585c397e7cc7c68cef16ea7837ccb744afa4da8478cb46d97b1b7cf59bad9 *raw/watch_v3g_v6/state_20261122T212839.b64
88a95bc22882cfa4ad6207c0746a3a4350164c7f2fcdd47c9947875883cb18d2 *raw/watch_v3g_v6/state_20261122T212839.cases
5731e1b62a32a77e028b1b770dc2100d444933c4d01b0af1d06a0fa92906428c *raw/watch_v3g_v6/state_20261122T212839.flags
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 *raw/watch_v3g_v6/state_20261122T212839.new
0c2bd32289ca7a5d58d7a6474f0b99c302099b779cb527cc65f384de00eec7fe *raw/watch_v3g_v6/state_20261122T212839.relay
ea0ed17a5c4f424d838fd7999097b2c45514f06a1c83a58ac8c771d0d2238b42 *raw/watch_v3g_v6/state_20261122T212839.txt
```

## 2. 原因的核对

脚本 `code/watch_v6_stop/diagnose_truncation_v1.py`（`69254deb7090593ae33cecff5631692ed86b0d09db6398d587910187ec2146ba`）：拿包装日志里完整的 stderr（按 `meta.json` 的 SHA 核过）与监视当时判断的文本逐轮比较，只读。

```text
WRAPPER ssh_log.py:57 passes on the last 4000 characters of stderr | sys.stdout.write(so.decode('utf-8', 'replace')); sys.stderr.write(se.decode('utf-8', 'replace')[-4000:])
WRAPPER sha256 a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
CUT raw/watch_v3g_v6/state_20261122T212839 ssh#1674 chars=4205 cut=205 judged_is_tail=True time_kept=False driver_kept=True event_or_progress_lines_cut=0
SUMMARY polls=24 cut=1 without_time_line=1 without_driver_line=0 judged_not_the_tail=0 unmapped=0 distinct_event_or_progress_lines_cut=0
=== the failed poll as 243 sent it (complete; descriptive)
STATE 2026-11-22T21:25:44+08:00
STATE /dev/sda1      15873632428032 10011565330432 5702041325568  64% /mnt/disk1
STATE MemAvailable:   26966980 kB
STATE SwapFree:             60 kB
STATE process corrected_target_gate.py 0015
STATE process corrected_target_gate.py 0016
STATE process run_full_wayformer_h5.py 0015
STATE process wf_driver_v3g.py 
STATE process run_full_wayformer_h5.py 0016
STATE 2026-11-22T20:04:37+0800 0014 shell_end XCHECK   0 
STATE 2026-11-22T20:04:37+0800 0014 step xcheck  True  
STATE 2026-11-22T20:04:39+0800 0014 step two_snapshots  True  
STATE 2026-11-22T20:10:33+0800 0016 shell_start WRITE    
```

- 范围：`raw/watch_v3g*`、`raw/s12`、`raw/s12a`、`raw/s13`、`records/s14`、`records/watch_0013` 里带 `[ssh_log] #n` 的 243 状态对。更早的轮询和别的远程脚本没有查。
- 事件表从 13:50 起只增不减，所以以后会越来越常被截。再往后还会截掉驱动那一行，误报 DRIVER_GONE（推断）。原样重启 v6 不是办法。
- **为什么演练没发现：** 我演练 v6 时只用了一份较短的已存状态，没有测接近或超过 4,000 字符的状态，尽管包装的这一行我读过。

## 3. 请批准的修法：监视 v7

| | 内容 |
|---|---|
| 决定 | 新文件 `watch_v3g_v7.sh`，只改“状态从哪里取”：按本轮输出里的 `[ssh_log] #n` 取包装已存的完整 `stderr.txt`，先按 `meta.json` 的 SHA 核对，对不上或取不到就报错退出。`ssh_log.py`、243 的状态脚本、`watch_flags_v2.py`、`relay_cases_v1.py` 和全部判定规则一字不改；v6 原样保留。 |
| 启动前的演练 | 用这次出错那一轮的完整状态；一份长到连驱动行都会被旧办法截掉的替身；再加 v6 原有的四种情形。全部通过才启动。 |
| 理由 | 被修的是监视的输入，核对一字不动。判定需要的内容本来就完整地存在包装日志里。 |
| 主要风险 | 取错一轮日志。SHA 与编号两道核对防这个；若演练里对不上，我会停下，不启动。 |
| 备选及不选的理由 | 改 `ssh_log.py` 的 4,000 上限：它是各会话共用、按 SHA 核过的包装，不该为一个监视去改。 |

批准之前没有自动监视：0015、0016 通过或失败都不会主动报出来，裁定第 2 节的两种中转情况也没有人盯。出错那一轮之前最后一次正常判定在 20:58:31，两种情况为 0。

## 4. 当时的 243

- `/mnt/disk1` 可用 5.702 TB，高于 4.00 TB 底线。
- 可用内存约 27 GB，swap 只剩 60 kB：被外部终止的风险仍在。v3g 已有的重试规则不依赖监视。

## 5. 破坏性命令扫描

范围：上一份报告之后的全部工具调用，及其运行或发送的脚本和本任务 `code/s14`、`s15`、`watch_0013`、`watch_v6`、`watch_v6_stop`。REMOVE 命中是补充 14 的旧生成器文本，没有运行。

```text
CL447 destructive-command scan (discipline v2, rule 12)
script_sha256 ab85fd143106eb3f593fb51ca087500bc2c3865e13c31c505d360458ccdf4ce2
scope: tool calls after the previous delivery (message containing '591fcc30318dc9ec2b9698c84690397ca5774911481df57885045e362257a664', 2026-11-22T12:47:03.513Z)
tool calls scanned: 8, 2026-11-22T13:28:50.004Z .. 2026-11-22T13:31:06.244Z
by tool: {'mcp__ccd_turn__update_plan': 3, 'Bash': 3, 'Write': 2}
script files scanned: 41; named in a call but absent locally: []
hits: {'APPEND': 2, 'NO_RESULT_RECORDED': 1, 'REMOVE': 1, 'WRITE_NEW_FILE': 2}
REMOVE: 1
MOVE: 0
SIGNAL: 0
earlier delivered files re-hashed: 482; changed or absent: 0 []
WRITE_NEW_FILE              call 4 2026-11-22T13:30:12.137Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v6_stop\diagnose_truncation_v1.py
WRITE_NEW_FILE              call 7 2026-11-22T13:30:56.504Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v6_stop\report_body.md
NO_RESULT_RECORDED          call 8 2026-11-22T13:31:06.244Z Bash | {"command": "set -C; cd \"D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build\"; D=records/watch_v6_stop\ncat >> \"/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayfo
APPEND                      call 8 2026-11-22T13:31:06.244Z Bash line:2 | cat >> "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayformer-h5-build-in-progress.md" <<'EOF'
APPEND                      script code/s14/append_access_log_v1.py:26 | with open(log, 'ab') as f:
REMOVE                      script code/s14/gen_delete_for_review_v1.py:39 | rm -rf --one-file-system @PATH@
```
