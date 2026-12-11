# CL104r3 ＋ CL106r2：按第三轮跨家族复审修订（本地开发，两会话各做各的部分）

依据：第三轮复审 `cross_review_03\response.md`（0b932e74…）及审查方逐条判断。信任模型不变（本项目私有目录、无恶意篡改）。**原则：不追求对任意 HDF5 的一般性上界，而是把输入限定在本项目数据的实际形态内，在形态内给出真实上界；形态外一律拒绝。** 收尾开销用试点实测。

## 通用要求
1. 各自只改本节点名的文件，并更新各自的 REPORT（追加「r3／r2 修订」一节，≤40 行）与 FINAL_SHA。测试只加下列编号的条目。
2. 代码短而直接；出错就抛出并写清位置。不确定就停，写出证据。
3. WSL 运行全部测试并记录库版本。不连接服务器，不读真实数据。交付后停止。

## A. CL104r3（CL104 会话：`repack_h5.py`、`verify_repack.py`、`tests\test_repack.py`）
1. **源形态预检（写任何东西之前，对该根全部 group 做一遍，只读元数据）**：每个 group 及其 dataset 不得有 attrs；每个成员必须是硬链接，且各 dataset 的对象地址在全文件内互不重复（不得共享对象）；dataset 只能是白名单类型；变长字符串 dataset 的每个元素长度 ≤ 4 KiB；根组只允许已有的 attrs。不满足 → 抛 `ProfileStop`，不创建任何输出。原文件顶层与成员链接必须是硬链接（核对工具同样检查原文件侧）。
2. **上界**：`group_bound` ＝ dataset 存储之和＋变长元素字节之和（按实际读取的长度）＋每个 dataset 4 KiB 元数据余量＋64 KiB。
3. **初始化也在上限内**：创建目录与文件之前检查 `C ＋ 1 MiB ≤ 上限`，否则抛 `OverrunStop`（不创建任何东西）。
4. **结束时检查**：最终占用 > 上限 → 返回结果中 `final_over_limit=true` 并抛 `OverrunStop`（文件保留）。
5. 测试：26. 源 group 带 attr → `ProfileStop`，无输出；27. 源有两个 group 共享同一 dataset 对象 → `ProfileStop`；28. 上限小于 C＋1 MiB → 不创建目录；29. 原文件顶层为外部链接 → 核对失败。共 29 条。

## B. CL106r2（CL106 会话：`job_repack.py`、`run_repack_start.py`、`tests\test_job_repack.py`、两份 REQUEST）
1. **预占身份先落盘**：拿到 token（含对账接管）后，先以排他方式写一个独立的 `reservation_<root>.json`（task_id、token、R、output_root）并 fsync，再做其他事；之后任何异常（含日志写失败、关闭或测量失败）的终态都必须带上这份身份。写这个文件本身失败 → 终态 `stopped_reservation_record_failed`，附 token。
2. **零输出失败**：失败时若输出根目录不存在，先 `os.mkdir` 该目录（空目录），再按其实际占用 `hold`，使 `close_held` 可用；mkdir 失败 → 终态 `stopped_zero_output_unsettled`，附 token。
3. **截止时间**：每次预占之前都检查截止时间（含第一个根）；已过 → 终态 `deadline_before_<根>`，不预占。
4. **作业锁**：试点与其余阶段共用 `write_domain/repack.lock`，`O_CREAT|O_EXCL` 创建并写入作业身份；已存在 → `stopped_locked`。作业结束不删除锁文件；下一阶段启动须由用户在申请中写明「上一阶段终态已核」，runner 以新文件名 `repack.lock.<阶段>` 创建（各阶段一个锁，均排他），并检查其他阶段的锁对应作业已有终态文件，否则停。
5. **试点有效性**：(a) 在每次计时开始前一刻再测一次 `mincore`；目标文件驻留 ≥ 10% → 该次对比标记无效；(b) 每次读取必须恰好完成所请求的 20,000 个样本且顺序与请求一致，否则无效；(c) 任一无效 → 终态 `pilot_inconclusive`（数据仍写出），全部有效才是 `pilot_completed`；(d) 主指标为样本/秒；MB/s 只作参考并注明按各自文件大小估算；(e) 另报告新文件关闭阶段的占用增量（最终占用 − 最后一次检查时的 U），作为 64 MiB 收尾余量的实测依据。
6. **重启核对**：`recorded_problem()` 同时核对完成记录里的根表与清单 SHA 等于当前绑定值。
7. 重新绑定 CL104r3 的文件与全部 stdin SHA。
8. 测试：9. 预占身份文件写入后日志写失败 → 终态带 token；10. 预占后、写输出前失败 → 创建空目录并 hold；11. 截止时间在第一个根之前已过 → `deadline_before_<根>`，未预占；12. 锁已存在 → `stopped_locked`；13. 试点：一次读取少于 20,000 个样本 → `pilot_inconclusive`。共 13 条。

## 报告中只登记、不改的项
- 收尾元数据 64 MiB、pickle 与目录的分配舍入：以试点 5(e) 实测为依据。
- 全量清单内存：以试点实测峰值为依据。
- 试点 DataLoader 的 `/dev/shm` 与临时目录用量：属正常运行足迹，登记。
- 训练入口函数与状态读取脚本：沿用此前已审定的 rev10 与 T7 版本，SHA 绑定。
