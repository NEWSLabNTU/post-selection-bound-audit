# CL104r4 ＋ CL106r3：按第四轮跨家族复审修订（本地开发；两会话各做各的部分）

依据：第四轮复审 `cross_review_04\response.md`（71301a84…）及审查方逐条判断。只修下列各条，不做其他改动。

## 通用要求
1. 各会话只改本部分点名的文件；更新各自报告（追加一节，≤25 行）与 SHA 清单。测试只加下列编号。
2. 代码短而直接；出错就抛出。不确定就停，写出证据。
3. WSL 运行全部测试并记录库版本。不连接服务器，不读真实数据。交付后停止。

## A. CL104r4（只发给 CL104 会话：改 `repack_h5.py`、`tests\test_repack.py`）
1. 预检加两条：每个 dataset 的布局必须是 contiguous 或 compact，且外部存储数为 0（与 `verify_repack.py` 的 `layout_problem` 同一规则，写入前执行）；根组 attrs 只允许非变长类型，且全部 attrs 存储之和 ≤ 64 KiB，否则 `ProfileStop`。
2. 上界：变长 dataset 每个元素另加 64 B 堆开销（`group_bound` 与 `attrs_bound` 都加），即 存储＋变长字节＋64 B×变长元素数＋4 KiB×dataset 数＋64 KiB。
3. 文件头注释第 14–15 行改为如实表述：上界在本预检形态内成立；关闭元数据与文件系统舍入由试点实测。
4. 测试：30. 源 dataset 为 chunked → `ProfileStop`，无输出；31. 根组有变长字符串 attr → `ProfileStop`。共 31 条。

## B. CL106r3（只发给 CL106 会话：改 `job_repack.py`、`run_repack_start.py`、`tests\test_job_repack.py`、两份 REQUEST；等 CL104r4 交付后重新绑定）
1. 对账接管：查到匹配的 ACTIVE 记录后，先返回身份并按 B1 规则排他写 `reservation_<根>.json`，之后才写 `reserve_reconciled` 日志。
2. 截止时间：在调用 `reserve()` 之前紧挨着再检查一次（status 之后）；已过 → `deadline_before_<根>`，不预占。
3. 作业锁：在共同文件 `write_domain/repack.process.lock` 上以 `fcntl.flock(LOCK_EX|LOCK_NB)` 取得进程期间的排他锁，取不到 → `stopped_locked`；保留原有的按阶段锁文件作为记录。
4. 失败证据：`Job.repack()` 出错时保留 `repack_h5` 的 stdout 与 stderr 到 `repack_<根>.out`；`write_failure()` 记录 `OverrunStop.result`（含 `u_before_close`、`u_after_close`、`final_over_limit`）；进度、完成、失败三类记录都写入关闭前后的占用。
5. 零样本读取：一次读取未得到任何样本时，百分位记为 null，进入有效性判定，终态 `pilot_inconclusive`，不得抛错。
6. 重新绑定 CL104r4 与全部 stdin SHA。
7. 测试：14. reserve 回复丢失且 `reserve_reconciled` 日志写失败 → 已有 `reservation_<根>.json`，终态带 token；15. 时钟在 status 期间越过截止时间 → `deadline_before_<根>`，未预占；16. 另一进程持有 `repack.process.lock` → `stopped_locked`；17. `OverrunStop` 失败路径的记录中含 `u_before_close`、`u_after_close`；18. 零样本读取 → `pilot_inconclusive`。共 18 条。
