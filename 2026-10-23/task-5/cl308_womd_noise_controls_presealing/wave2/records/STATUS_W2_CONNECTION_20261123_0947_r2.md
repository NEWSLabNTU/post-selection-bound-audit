# CL477 第二波：09:47 的连接中断，与 N1b_0 读取的一处偏差（第 2 版）

写前读钟：2026-11-23 10:34（+08:00）。下面引用的行都由 grep 从已存文件取出，不手抄。

本文件取代 `STATUS_W2_CONNECTION_20261123_0947.md`（未交付，保留不动）。第 1 版两处错：中断那一轮的原始文件里没有 stages 行（那一轮的最终状态没收到），它却按有 stages 行去比，印出空值；又说那次读数"本身完整"，实际只收到第一轮采样的 occ 行与心跳。下面按原始文件改写，其余内容不变。

## 1 连接中断（CL539 第 4 条；CL552 照同样处理并记录）

本任务 runner 记录（`records/ssh_calls.jsonl`）里中断那一轮与其后第一轮：

```
{"script": "s84_20261123_075221.sh", "script_sha256": "5b1a536e961a902980ff9db28ac1ae9ec6bee47ac9a88aa34a62ee1efd74ff43", "local_utc_before": "2026-11-23T01:39:12.048232+00:00", "local_utc_after": "2026-11-23T01:47:44.977218+00:00", "ssh_log_n": 2135, "rc": "255"}
{"script": "s84_20261123_094820.sh", "script_sha256": "5b1a536e961a902980ff9db28ac1ae9ec6bee47ac9a88aa34a62ee1efd74ff43", "local_utc_before": "2026-11-23T01:48:20.438188+00:00", "local_utc_after": "2026-11-23T01:57:57.815528+00:00", "ssh_log_n": 2139, "rc": "0"}
```

中断那一轮原始文件里的连接行与错误类型：

```
[ssh_log] #2135 host=10.4.42.241 rc=255
client_loop: send disconnect: Connection reset by peer
```

看门模板的采样循环（每次采样无事件才印一行 hb；有事件即跳出）：

```
84:for i in $(seq 1 @STEPS@); do
87:  [ -n "$EV" ] && break
89:  echo "hb $(date +%T)"
```

中断那一轮收到的心跳（行数、第一行、最后一行），与下一轮第一次采样的时刻：

```
hb lines 17
hb 09:39:13
hb 09:47:18
W2B_WATCH_20261123_094820.txt: occ 2026-11-23T09:48:21,670601778+08:00
```

- 连续失败计数：1。第 1 次重试：09:48 重新布置看门脚本（同一模板、同一实例摘要），第一轮即 rc 0（上面第二条记录）；此后各轮 rc 0，直到 10:30 的事件。重连（`rasdial`）0 次：本机 `rasdial` 列表显示 NEWSLAB442 在连，只列、不拨。
- 缺口：中断那一轮的最终状态（stage、rc、stages 各行）没有收到；但它在断开前每 30 秒采样一次、都无事件，最后一次心跳在 09:47:18。看门脚本没有采样的时段只到下一轮第一次采样（09:48:21）。下一轮及其后各轮的 stages 行显示 N1b_0 一直在跑，到 10:30:03 rc=0 结束。
- 241 自己的守卫在整个 N1b_0 区间没有缺口：分区核对"guard: 316 ticks in the interval, all clean"、"largest gap … at most 120 s"均 PASS，最大间隔 31 秒（`PARTITION_REVIEW_N1b_0_CHECK_OUTPUT.txt`）。
- N1b_0 余量表里 09:39:11 一行取自中断那一轮原始文件的 occ 行（第一次采样，09:39:13）；那一行本身完整。
- 断开的原因未核（本机一侧只看到对端重置）。

## 2 N1b_0 读取：没有经 runner 保存打印输出

- 这次 `fetch_partition.py 20261008 N1b 0` 直接运行，没有像 N1_0–N1_3 那样经 `run_check2.sh` 包一层，所以没有 `PARTITION_REVIEW_N1b_0_FETCH_OUTPUT.txt`。这是一次性调用，不重发。
- 它打印的内容都能由已存文件得出：请求 `review_pos_20261008_N1b_0/REQUEST.sh` 与原始输出 `RAW.txt`（都由 `fetch_partition.py` 独占方式写入，摘要见文末）；模板摘要在运行前已按 `PARTITION_REVIEW_PRE_RUN.sha256` 核过 OK；runner 记录行：

```
{"script": "REQUEST.sh", "script_sha256": "d8991d657a67c7263e1bcaef2f9ea2494e6d1342c2cfe847eb44e8624482de09", "local_utc_before": "2026-11-23T02:30:41.932053+00:00", "local_utc_after": "2026-11-23T02:30:47.662616+00:00", "ssh_log_n": 2160, "rc": "0"}
```

- 其后各分区照旧经 `run_check2.sh` 保存读取输出。

## 3 摘要

```
1ab4d9ed028781b4f535d8f5ac143f54ddcfdad7b3ee290fef16556bba931e71 *records/ssh_calls.jsonl
5efcaaa573b90ced017a9dcca1e5cbc1a8d5fab21147db3ae6856a3af2454dd3 *records/watch_w2b/W2B_WATCH_20261123_093911.txt
0e482bf3c14e238eea983b3d21040ce5ec20a9653534c631a674994499ee6990 *records/watch_w2b/W2B_WATCH_20261123_094820.txt
942e1c4c0a7ed2e0eefe31d89907b5e72aee1905c92a3c215418849087de53bc *resume01/s84_w2b_watch.template.sh
d8991d657a67c7263e1bcaef2f9ea2494e6d1342c2cfe847eb44e8624482de09 *records/review_pos_20261008_N1b_0/REQUEST.sh
bf253b7ea15343915331175aaeb4d34b92e5da59fd0cb0d8e518c9fbf46f3959 *records/review_pos_20261008_N1b_0/RAW.txt
3c57030ac1878c2efd2e392f3085c615e0ca5e2a219553057ddfeb1aa18d2d6a *records/PARTITION_REVIEW_N1b_0_CHECK_OUTPUT.txt
433738ffeb3201bb746fb8532e090a2ecda31dae59d1b940e5e1026592a9214b *records/STATUS_W2_CONNECTION_20261123_0947.md
```
