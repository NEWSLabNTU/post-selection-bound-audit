# 设计 V3.1 增量：watchdog 自身例外与正常结束时的清场

日期：2026-11-06（晚）
作者：Claude Opus 5.5（Anthropic），会话不是 fresh。
基于 V3（`db1dbc41…`）。本文件只修改 V3 第 2 节（B5），并处理 `FRESH_CODEX_DETACHED_LAUNCH_DESIGN_REVIEW_V3.md`（`384292d6…`）中的两项 blocking 和“实现验收要求”。V3 的其余部分保持不变。

## 1. 自我例外与证据顺序（回应 blocking 1）

- **kill 集合按身份排除：**
  - watchdog 的 kill 集合 = marker 命中进程 − {watchdog 自身 pid}；
  - 监督进程的 kill 集合 = marker 命中进程 − {监督进程自身, watchdog}。
  
  TERM、KILL 和复扫三个环节都使用同一套排除规则。
- **每个进程实例都要认证身份：** 记录 (pid, starttime)。发送信号前重新读取 `/proc/<pid>/stat`，只有 starttime 与记录一致才发信号，这样即使 pid 被复用，也不会误杀别的进程。starttime 读不到，或者已经变了，就跳过这个 pid，并记为“已消失或无法认证”。
- **watchdog 的终止顺序：**
  1. 按 kill 集合发 TERM；
  2. 发 KILL；
  3. 有界复扫，最多重复 N 次，每次间隔 0.5 s，并且总耗时必须在 remote_hard 之前结束；复扫时，清场期间新派生出的后代也算作命中；
  4. 原子写入 `watchdog.json`，内容包括信号记录、每一轮复扫结果，以及结论 `CLEARED` 或 `UNVERIFIED`；
  5. 最后 watchdog 自己退出。
- **readback 的最终确认：** readback 自己扫描时，命中集合**包括 watchdog 在内**，必须是 0 个命中、0 个 unreadable，并且读到的 `watchdog.json` 结论为 `CLEARED`，才能认证为 `WATCHDOG_KILLED` 并释放占用。其他情况一律记为 `UNRESOLVED`。

## 2. 正常结束同样要清场（回应 blocking 2）

- stage 结束之后（不管它返回什么），监督进程先按自己的 kill 集合扫描。如果还有残留进程（例如 stage 已经死了但 spawn worker 还活着），就向这些进程发 SIGKILL，然后有界复扫，直到命中为 0。
  - 能清到 0：把清场记录写进 `result.json` 和终态 `state.json`，**再**通知 watchdog。
  - 清不到 0，或者存在 unreadable：终态写 `CLEANUP_UNVERIFIED`，**不**通知 watchdog。watchdog 继续守到自己的时限，然后按第 1 节执行。
- watchdog 收到通知后，**自己再按它的 kill 集合复扫一遍**。除监督进程以外命中为 0，才写 `watchdog.json`（`NOT_NEEDED`，附上复扫记录）并退出。否则不认这个通知，继续守到时限。
- 本地登记与释放占用，仍然只依据 readback 的认证结果（V3 第 1 节，再加本文第 1 节）。

## 3. 按审查的实现验收要求修正

1. **旧 raw 的版本出处：** 今晚的 raw 用的是 runner v6，里面内嵌的是 remote v6（不是 V3 中写的 v7）。remote v6 的 `child_environment` 同样设置了 HOME/TMPDIR 等于 task 根，所以匹配方案不变。本地 SSH 的 stderr 和远端任务的 stderr 分开记录，历史上缺失的字段记为 unknown。
2. **完整的运行时闭包：** 诊断集合在加入 boundary v6 的同时，也保留 boundary v5 的确切 SHA，因为 run v5 和 run v6 都还导入它。旧文件的字节一律不改。codec producer 的证据，以及它原有的训练代码绑定，照原样沿用。
3. **数据授权与范围：** 已验真的 `scope["data"]`、`scope["hashes"]` 原样传入真实 loader。诊断开关**只允许用于本次 raw**，output_only 的范围不变。诊断结果不参与 U 的计算。正式 raw 的运行另行决定、另行批准。
4. **扫描范围要写进批准：** readback 会读取本账号所有进程的 `/proc/<pid>/environ`，用来判断这些进程属不属于本任务。只把命中的条目和统计计数回传或落盘，其他进程的 environ 内容不保存。这个读取范围要明确写进每次 readback 的批准文本。
5. **增加测试：** pid 复用、清场过程中出现新的后代进程、进程在扫描时消失、无法认证这几种情况都要测；watchdog 在执行 TERM/KILL/复扫时不能误杀自己，并且要能写出 `watchdog.json`；还要测“正常结束但留有孤儿 worker”的场景，必须被清理掉，或者走 `CLEANUP_UNVERIFIED` 路径。
