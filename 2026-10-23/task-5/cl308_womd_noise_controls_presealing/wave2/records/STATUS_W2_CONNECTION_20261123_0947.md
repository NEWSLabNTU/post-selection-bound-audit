# CL477 第二波：09:47 的连接中断，与 N1b_0 读取的一处偏差

写前读钟：2026-11-23 10:32（+08:00）。下面引用的行都由 grep 从已存文件取出，不手抄。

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

- 连续失败计数：1。第 1 次重试：09:48 重新布置看门脚本（同一模板、同一实例摘要），第一轮即 rc 0（上面第二行）；此后各轮 rc 0，直到 10:30 的事件。重连（`rasdial`）0 次：本机 `rasdial` 列表显示 NEWSLAB442 在连，只列、不拨。
- 缺口：中断那一轮在断开前已收到 241 上 09:39 的读数；下一次读数在 09:48 那一轮。两份原始文件各自最后一行 stages：

```
W2B_WATCH_20261123_093911.txt: W2B_WATCH_20261123_094820.txt: stages 2026-11-23T07:51:55,746606532+08:00 pos_20261008_N1b_0 start mode=gpu:GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
```

- 241 自己的守卫在整个 N1b_0 区间没有缺口：分区核对"guard: 316 ticks in the interval, all clean"、"largest gap … at most 120 s"均 PASS，最大间隔 31 秒（`PARTITION_REVIEW_N1b_0_CHECK_OUTPUT.txt`）。
- N1b_0 余量表里 09:39:11 一行取自中断那一轮的原始文件；那次读数本身完整（含 occ 行），断开在其后。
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
d8991d657a67c7263e1bcaef2f9ea2494e6d1342c2cfe847eb44e8624482de09 *records/review_pos_20261008_N1b_0/REQUEST.sh
bf253b7ea15343915331175aaeb4d34b92e5da59fd0cb0d8e518c9fbf46f3959 *records/review_pos_20261008_N1b_0/RAW.txt
3c57030ac1878c2efd2e392f3085c615e0ca5e2a219553057ddfeb1aa18d2d6a *records/PARTITION_REVIEW_N1b_0_CHECK_OUTPUT.txt
```
