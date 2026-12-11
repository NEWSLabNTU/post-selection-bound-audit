# 241 page-cache warmers (2026-11-12)

中文摘要：
- **原因：** 241 上 qraw1002 的训练进程一直处在 D 状态等磁盘，GPU0 空闲，速度约 810 步/小时。照这个速度会在约第 16000 步被 16 小时上限截断。
- **用户决定（原话）：** "预热吧"。
- **做法：** 把 243 上用过的 D0/V0 页缓存预热器和 warm_stop_v7 移植到 241。只改传输模块、探测、路径，以及 WARMERS 表的来源（改为从数据文件读取并逐行校验）。
- **服务器自测：** 241 上 warm_stop_v7 自测 SELFTEST_PASS，19 种情况全部符合预期。

## Facts (read-only server inspection, user-authorized, 2026-11-12T07:16-07:58Z)
- qraw1002 at update 4800/19200 after ~5.8 h of training; training process 3901997 in D state in 5/5 samples, 17% CPU,
  141 GB read; GPU0 utilization 0% in two of three samples.
- 241: 125 GB RAM, ~59 GB available, 47 GB page cache, no swap; IO pressure some avg300 48%, load ~30.
- D0 inputs (agents.npy + matrix.npy, 348 files) 9.7 GB; V0 13 GB. Same UID (1000090) as 243.

## Plan after review
1. Fresh read-only probe (CLEAR), then `d0_cache_warm_v1.py start <label> <probe>` and `v0_cache_warm_v1.py start ...`.
2. Write WARMERS241.json from the start records (PID from warm.pid, starttime from /proc), then
   `warm_stop_v7.py check <label> <probe>`; this must report IDENTITY_VERIFIED before relying on the stop path.
3. Before every readback of the batch (the executor's probe stops at an unknown process of ours), stop both
   warmers with warm_stop_v7 and confirm the independent rescan is EMPTY; restart them for the next run if useful.
4. No change to the rerun chain, its plans or the batch spec; the warmers are separate processes of ours that only
   read our own role files to /dev/null.
