唯一总判定：BLOCK

本次仅静态阅读了所贴设计、源码、测试、差异、测试输出和作者报告；**没有运行代码、连接服务器或独立核验文件摘要**。完整 transport、`formal_parent_receipt_v2.py`、`formal_frozen_parents_v1.py`、部分提取依赖及另一主线 launch 工具未提供，不能假定其行为补足缺口。

## 已确认正确的部分

- **上轮三个主要问题已得到实质修复：**
  - 握手期限在 READY 前建立，完整 GO 的成功分支复核单调期限，握手后再次检查服务器截止。
  - driver 根据保存的服务器原始时间、本机起点和 RTT，重新计算 midpoint、测量时刻及整数 offset。
  - worker 使用固定工作根，receipt 工具也受根目录约束；CLI 入口切换 cwd，后代继承。
- 两端截止公式一致，`server` basis 的换算方向正确，固定 300 秒余量没有重复扣除；缺失、非整数及慢于 −300 秒的 offset 会被拒绝。
- Windows Python 3.9、固定系统 SSH 路径、`shell=False`、3,000 秒预算、单父串行、批内单调时钟冷却，以及失败停批、不重试、不删除结果的主要实现正确。
- 固定包装命令确实约束了 8 GiB address-space limit、`timeout -k 5 900`、逐父 output cap；磁盘门禁采用当前父 cap 加 8 GiB reserve，并位于 attempt 创建前。
- worker 不再仅比较总字节数，而是比较 DB／地图的实际请求身份字段。真实 extractor 也确实执行 `max_records` 约束；A 输入专用、D0/V0 带 targets 的角色边界没有发现新增错误。
- receipt v3 会读取实际保存的 supervisor、stdout、stderr、GNU time、summary 和 manifest 文件进行检查。其不读取数值数组是明确的 metadata-only 边界，不能据此判错。driver 补充的 freeze、parents、stat/map 和 limits 对应检查正确。
- `worker_result.json` 现在是独立 canonical JSON，原始 READY＋JSON 流另行保存。正常收尾路径也关闭了两端管道。
- supervisor v6 继续输出 v5 schema、receipt v3 输出 v2 schema，本身不是版本兼容错误。

## BLOCKING：部署前必须修复

### B1．worker 在 supervisor 已退出并被收割后，仍无条件向旧进程组号发送 SIGKILL

**位置：** `formal_scaleout_remote_worker_v8.py::bounded_process()`。

超时分支目前循环执行：

1. 给 supervisor 组 S 发 SIGTERM；
2. `process.wait(timeout=30)`；
3. **无论该 wait 是否已成功返回，继续给 S 发 SIGKILL。**

这不是仅存在于异常模拟中的分支。所贴测试 `test_timeout_always_sends_both_signals` 明确让第二次 wait 成功返回 `-15`，随后仍要求发送 SIGKILL；mutation 项 `worker_sigterm_breaks` 也把停止后续发送视为错误。

这里必须区分两个组：

- **S：** worker 用 `start_new_session=True` 创建的 supervisor 组；
- **T：** supervisor 另外创建、负责终止的提取组。

supervisor v6 处理 SIGTERM 后会清理 T 并退出。worker 的 `wait()` 成功返回时，S 的 supervisor 已被收割；后续向旧 S 发送 SIGKILL，**不能补救 T 的清理，也没有仍存活的本次 supervisor 可供确认目标身份**。编号若已被复用，就可能把信号发给共享账户的其他任务。

我没有证据表明服务器已经发生过编号复用或误杀。已能确定的错误是：**当前普通超时收尾路径会在成功收割后继续发出这条无用的组信号，并且测试强制保留该行为。** 对“不得影响另一主线”的远端执行工具，应移除这条可避免的错误动作，而不是依赖它通常得到 `ESRCH`。

**最小修复：**

- SIGTERM 后若有界 wait 成功，停止向 S 发送信号；
- 只有该 wait 确实超时，才升级为 SIGKILL，再做有界等待；
- 整次调用仍返回 `timed_out=True`，不得因终止成功而将父任务记为成功；
- 保留现有错误记录、失败停批和结果保留行为。

示意控制流：

```python
send_term_to_supervisor_group()
try:
    process.wait(timeout=SUPERVISOR_STOP_WAIT_SECONDS)
except subprocess.TimeoutExpired:
    send_kill_to_supervisor_group()
    bounded_final_wait()
# 此处仍报告原始父任务超时
```

**不要顺带删除 supervisor 对 T 中残留提取进程的必要终止逻辑。** 本问题针对 worker 在 S 已结束后的冗余信号，不是要求取消后代清理。

对应测试应改为：

- TERM 后退出：只发 TERM；
- TERM 等待超时：发 TERM、KILL；
- KILL 后仍未退出：有界返回失败；
- 以上路径都不产生成功验收、重试或文件删除。

## NON-BLOCKING：可以后续完善

### N1．失败门禁样本与握手时序仍未进入审计记录

`wait_for_gate()` 的样本只在成功返回后保存。硬门禁失败、等待超时或截止拒绝时，已经取得的样本随异常丢失。READY 接收、GO 决策及启动附近的时间也未保存。

这不使当前截止检查失效，但会削弱失败复盘和启动时序核对。

**建议：** 经现有失败输出保留已取得的样本、拒绝阶段及关键时刻；不需要提前创建远端 attempt，也不需要新增 SSH。

### N2．测试结果不能扩大解释为真实验收链已经通过

所贴输出报告 Windows 63 项、WSL 51 项通过；我没有独立执行。

实际覆盖边界仍是：

- real-chain 使用真实 supervisor 和系统包装，但 extractor、receipt 工具是替身。
- 多数 worker fixture 的 `process()` 不调用 `before_start`；专门握手测试有效，但不能因此认为所有成功 fixture 都经过握手。
- “真实报告”测试依赖的原始报告及请求没有随包提供。
- mutation 的 `baseline_worker` 仍退出 1。记录中的具名失败可以提供针对性证据，但整组数字不是干净基线上的完整覆盖证明。

**建议：** 增加使用真实 receipt v3 的离线合成成功／失败案例，并修复 mutation 临时目录中的证据依赖后再统计结果。无需连接服务器或读取真实数组。

### N3．设计文档及部署说明尚未与实现统一

设计仍写手工减 300 秒及 supervisor v5；当前审查依据已经是代码计算 cutoff 和 supervisor v6 的终止行为。

应明确区分：

- 新父任务使用修复后的 supervisor v6；
- 新父任务使用 receipt v3；
- 既有首个 D0 的 metadata-only 导入仍使用指定 receipt v2，不能重跑提取；
- `mainline_time_clock_basis` 必须反映时间来源，不能为通过检查而改写。

另外，30 秒漂移预算和 24 小时有效期是代码采用的参数，**不是当前时钟漂移已被测得或持续受控的证据**。报告应继续把这一区别写清楚，尤其是在使用 `server` basis 时。

### N4．隔离结论仍缺部署材料的离线核对

固定工作根和 cwd 修复正确；但我未看到完整 transport，也未看到另一 launch 工具对“进程引用目录”的具体判定。

建议提供仅隐去地址的 transport，以及 launch 判定逻辑的相关片段，离线核对最终 argv、cwd 和路径。不要为了补齐审查材料新增携带另一主线路径的远端探测命令。

## 建议处理顺序

1. 修正 B1，并纠正“超时必须无条件发送两个信号”的测试断言。
2. 补上真实 receipt 的离线合成验收测试。
3. 同步设计文档及部署材料，保留目前尚未取得的证据边界。
4. 后续再完善失败样本和握手时序记录。

以上仅为静态正确性审查结论，**不构成任何连接、测量、提取或其他执行授权**。