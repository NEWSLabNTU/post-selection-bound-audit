唯一总判定：BLOCK

我只静态阅读了所贴设计、源码、测试、差异、测试输出和作者报告；**没有运行代码、连接服务器、读取测试引用的真实证据文件，也没有独立核验所列摘要**。上轮 worker 的问题已经修复，但 supervisor 仍有同类的进程组身份问题，另外跨批次冷却没有落实。

## 已确认正确的部分

- **上轮 B1 已修复。** worker v9 在 SIGTERM 后成功等待 supervisor 退出时，不再发送 SIGKILL；只有等待超时才升级。所有这些路径仍返回 `timed_out=True`，不会把终止成功当成提取成功。新增测试的断言与此一致。
- driver 与 worker 使用真实时间字段，截止公式一致；`server` basis 的偏差换算方向正确，固定 300 秒余量只扣一次。缺失、非整数、慢于 −300 秒的 offset 均被拒绝。
- 时钟记录不仅检查所报 offset，还根据原始服务器时间、本机起点和 RTT 重算；READY／GO 握手也检查了完成时的单调期限。
- Windows 固定 SSH 路径、`shell=False`、3,000 秒预算、有界本机终止等待，以及**批内**串行和单调时钟冷却，主要实现正确。
- 远端固定命令确实约束了 8 GiB address-space limit、`timeout -k 5 900`、fsize 和逐父 output cap。磁盘门禁采用当前父 cap 加固定 8 GiB reserve，并在 attempt 创建前检查。
- worker 对 DB／地图比较了实际请求的身份字段，不只是字节总数。真实 extractor 执行 `max_records` 约束，并保留 A input-only、D0/V0 带 targets 的角色边界。
- receipt v3 会读取保存的 supervisor、stdout、stderr、GNU time、summary 和 manifest，而不是仅凭 worker 的 `ENGINEERING_ACCEPTED` 字符串验收。不打开数值数组是明确的 metadata-only 边界，不是这里的缺陷。
- canonical `worker_result.json`、原始通信流、请求副本和账本终态记录的正常路径合理；失败停批、不重试、不删除结果的主要行为保持不变。

## BLOCKING：部署前必须修复

### B1．supervisor 在收割提取组 leader 后，仍可能向已失去身份锚点的旧进程组号发送信号

**位置：** `proc_io_supervisor_v6.py::supervise()`、`reap_final()`、`reap_ready_children()`。

需要继续区分两个组：

- **S：** worker 创建的 supervisor 组。v9 已修复对 S 的收割后冗余信号。
- **T：** supervisor 创建的提取组。这里仍存在问题。

当前控制流是：

1. `reap_final(leader_pid, ...)` 内调用 `wait4()`，真正收割 T 的 leader；
2. 进入 residual 阶段，`reap_ready_children()` 还会收割剩余子进程；
3. residual 采样失败时，继续向旧 `pgid` 发 SIGTERM；
4. `cleanup_sample_failed` 一旦置位，即使后续采样看见没有存活成员，仍强制发送 SIGKILL；
5. 外层异常分支也可能在 leader 已收割后继续使用这个旧 `pgid`。

因此，代码可能在 T 已完全消失、编号不再由本次任务占有后继续执行 `killpg()`。此外，后续 `sample_group()` 主要按数值 `pgrp/session` 归组，不能在编号复用后证明观察到的仍是本次任务。

这不是我推测存在的隐藏行为：源码自己的 `sampling_limitations` 已明确披露收尾后的 PGID 复用风险。**披露风险并没有满足“不影响另一主线”的约束。**

我没有证据表明服务器已经发生过编号复用或误杀。阻塞原因是当前实际收尾分支允许向无法继续确认归属的旧组号发信号；共享账户使其具备影响另一任务的权限。

**最小修补方向：**

- 在所有可能发送组信号的收尾阶段结束前，保留提取组 leader 为未收割的子进程；可继续利用现有 `waitid(WNOWAIT)`。
- 将 leader 的最终收割延后；残留子进程收割逻辑须排除这个保留的 leader。
- 最后收割 leader 后，正常路径和异常路径都不得再对旧 T 调用 `killpg()`。
- **不要删除对真实残留提取进程的必要终止逻辑。** 应保留其组身份，而不是取消清理或简单忽略采样失败。

应补测试覆盖：leader 已退出、残留采样失败、TERM 后组变空、post-KILL 采样再次失败等分支，并断言**最后一次组信号发生在 leader 收割之前**。

### B2．60 秒冷却只在单次 driver 调用内成立，连续子集批次之间可以不足 60 秒

**位置：** `formal_scaleout_driver_v9.py::run_batch()`、`wait_for_local_cooldown()`。

每次 `run_batch()` 都重新设置：

```python
last_end = None
```

而首父任务遇到 `last_end is None` 时直接跳过本机冷却。完整角色 ledger 会跨批次延续，但没有把上一个批次的完成时间用于冷却判断。

这是本仓库明确支持的普通流程：一个批次只推进完整角色账本中的部分父日志，随后以其终态 ledger 开始另一个子集批次。若前批结束后立即开始后批：

- 后批首父没有本机 60 秒等待；
- 远端两次合格 PSI 样本通常只相隔 30 秒；
- 因而新父可以在前父结束约 30 秒后启动。

设计写的是“**一个父日志结束后至少冷却 60 秒**”，没有把批次边界排除。批内测试不能证明这一全局顺序约束。

**最小修补方向：**

在顺序运行批次的既有前提下，可以让每个新批次的首父也先经过一次 60 秒单调等待，继续使用现有冷却和截止检查。不需要增加全局调度器、锁服务或新的绑定机制。

补一个“两次独立 `run_batch()`、共用完整角色 ledger、使用不同输出目录”的测试，确认第二批首父不能绕过冷却；同时检查冷却触及 cutoff 时不启动 SSH。

## NON-BLOCKING：可以后续完善

### N1．部分失败证据仍然丢失

有两条明确路径：

- `wait_for_gate()` 的样本只有成功返回后才保存。硬门禁失败、等待超时、截止拒绝时，已取得的样本随异常丢失。
- worker 收到 `timed_out=True` 后，先执行 `require(not timed_out, ...)`，因此 `cleanup_error` 中的 TERM／KILL 等待失败详情不会进入后续错误信息。远端可能只留下笼统的“extraction wrapper timed out”。

这不导致误验收，但削弱故障复盘，尤其难以判断终止等待是否也已失败。

**建议：** 用现有 SSH 的失败输出保留阶段、已有样本、关键时间及终止错误详情；不必提前创建远端 attempt，也不必增加连接或清理动作。

### N2．测试改善真实存在，但验收链覆盖仍有限

提交的输出记载 Windows 63 项、WSL 54 项通过；mutation 三个基线现在均为退出码 0。上轮“worker mutation 基线不干净”的问题，从本次提交的记录看已修复。

但 real-chain 仍使用替身 extractor 和 receipt 工具。其成功替身只打印 `stub extractor finished`，没有生成真实 receipt v3 要求的 summary／manifest；能够通过是因为 receipt 替身不检查这些材料。因此它证明的是**包装链和 supervisor 的运行／终止路径**，不是完整工程验收链。

**建议：** 增加真实 `formal_parent_receipt_v3.run()` 的离线合成案例，覆盖成功以及错 parent、非零退出、资源越限、stdout 与 summary 不一致等拒绝路径。无需连接服务器或读取真实数组。

### N3．文档和部署材料仍未完成闭环

- 设计仍写手工减 300 秒及新父使用 supervisor v5；应同步为当前代码计算截止线和 supervisor v6。
- 应继续明确：既有首个 D0 使用指定 receipt v2 做非重跑导入；不能把它重新送入普通提取批次。
- 30 秒漂移预算、24 小时有效期是选定参数，不是持续测得的时钟稳定性证据。
- 完整 transport、另一主线 launch 判定、`formal_parent_receipt_v2.py`、`formal_frozen_parents_v1.py` 及部分提取依赖没有随本次文本提供。特别是内部 `bounded_call` 的进程组织，不能仅由外围包装测试推断。

可继续通过**离线阅读**最终 argv、cwd、部署文件及 launch 判定代码核对隔离边界；不要为补材料而新增携带另一主线路径的远端探测。

## 建议处理顺序

1. 修复 supervisor 的提取组身份保持问题，覆盖所有后续发信号分支。
2. 补齐跨批次首父冷却及回归测试。
3. 增加真实 receipt 的离线合成验收测试。
4. 同步设计与部署说明，再完善失败审计记录。

以上是静态正确性审查结论，**不构成任何连接、测量、提取或其他执行授权**。