唯一总判定：BLOCK

本次仅静态阅读了所贴设计、源码、差异、测试源码、测试输出及作者报告；**没有运行代码、连接服务器，也没有独立核验所列文件摘要**。完整 transport、`formal_parent_receipt_v2.py`、部分实际数据读取依赖及另一主线的 launch 工具未提供，因此不能假定它们补足下述缺口。

## 已正确实施的部分

- 两端截止公式一致，`server` basis 的换算方向正确，固定 300 秒余量只减一次；真实时间字段及 offset 的基本类型、范围检查正确。
- 本机截止窗口和父任务间至少 60 秒冷却已使用单调时钟。旧版“把传输前的剩余预算在远端重新计时”的实现已经移除。
- driver 自行构造参数布局，消除了旧模板中的重复关键参数、占位符错位及远端 shell 分隔符问题。完整 transport 未提供，固定目标和选项的具体实现仍只能核对作者所贴片段。
- worker 现在逐项比较 DB 的路径、大小、mtime、父日志，以及地图身份；driver 也补上了 receipt 的 freeze、parents、stat/map 和 limits 对应检查。
- 真实 extractor／boundary 源码确实使用并约束 `max_records`。首个 D0 的 248 与批量规则的 261 不同，是请求生成时必须采用正确规则的问题，不应据此重跑首个 D0。
- supervisor v6 的 SIGTERM 处理确实进入提取组 T 的终止路径，修复了原先只杀 supervisor 组 S 的主要缺陷。v6 继续输出 v5 schema、receipt v3 输出 v2 schema，**不是版本不兼容**。
- 完整角色账本、仅选择 `NOT_STARTED`、批次内串行、失败停批、无自动重试或删除，以及固定包装限制和“当前父日志 cap＋8 GiB”磁盘门禁，主要结构正确。
- stat/map 传输、首个 D0 导入及 finalizer 属于另审阶段，未在本驱动中实现不是缺陷。

## BLOCKING：部署前必须修复

### B1．握手的 10 秒限制没有约束成功返回路径，48 分钟证明仍不成立

**位置：** worker `stdio_handshake()`、`final_cutoff_check()`、`bounded_process()`。

目前只在进入 `select()` **之前**检查剩余时间。`select()` 返回、`os.read()` 取得完整 GO 后，没有再次检查单调截止点；服务器墙钟的最后检查也位于握手之前。

因此，代码没有强制作者报告中的：

```text
实际启动时间 < driver 发 GO 的时间 + 10 秒
```

例如，令本机截止点为 `C = 主线动作 − 3180 秒`，服务器保持已观察到的 −240 秒偏差，不需要发生时钟跳变：

1. worker 在真实时间 `C−1` 进入握手，服务器截止检查通过。
2. driver 及时收到 READY，并在 C 之前发送 GO。
3. worker 在 `select()` 已就绪后、读取或处理 GO 前长时间未获调度，到 `C+350` 才继续。
4. 完整 GO 被读取，循环结束；代码只比较字节，不检查已经过期的握手期限，随后可以启动提取。

此时距主线动作只有 **2,830 秒，即 47 分 10 秒**。本机 3,000 秒总超时也不会排除这条路径。

这不是要求消除最后一次检查与 `Popen` 之间不可避免的微小间隙，而是当前阻塞等待后的成功分支完全缺少截止复核。

**最小修复：**

- 在发送 READY 前建立握手单调截止点。
- 在阻塞读取返回后、接受完整 GO 时重新检查该截止点，并将检查保留到启动位置。
- 握手结束后再次执行服务器截止检查。
- 不扩大 300 秒余量，也不增加 SSH 连接。

### B2．时钟准入仍只接受记录中的 offset 声明，没有核对已保存的原始测量

**位置：** driver `validate_clock_measurement()`。

该函数检查了：

- 声明的整数 offset；
- 声明的 RTT；
- 声明的测量时间和年龄。

但它**完全不解析或核对** `server_output`、`local_before_utc`，也不检查：

```text
measured_at_utc = local_before_utc + round_trip_seconds / 2
```

因此，原始服务器输出显示明显不同的偏差，甚至这两个原始证据字段不是有效时间，仍可能通过准入。现有 driver fixture 就把固定的 `server_output` 与另一组本机时间并列，却直接作为有效的 −240 秒记录接受。

`server_clock_measure_v2.measure()` 在所示正常时间条件下的计算方法是正确的；问题在于 driver 没有确认它接受的记录符合这个计算，而只是相信结果字段。对于“必须取得可信偏差，否则拒绝”的启动条件，这个证据闭环还不完整。

**最小修复：**

用记录中已有的服务器原始时间、本机起点和 RTT，重新核算 midpoint、整数 offset 和测量时刻，并要求一致。这里不需要新增身份机制、额外测量进程或持续校时系统。

### B3．远端工作根由 request 自己定义，且 receipt 工具没有工作根约束

**位置：** worker `validate_request()`、`validate_extraction_scope()`。

driver 将 worker 和 worker-request 路径限制在 `transport.WORK`，但 worker 只要求 request 中的 `work_root` 是一个存在的绝对目录，之后所有 `under()` 检查都以这个**自声明根**为准。它没有确认这个根就是本线固定部署根。

具体允许的路径是：

- 设本线根为 W，其父目录为 P；
- request 把 `work_root` 写成 P；
- `attempt_root` 指向 P 下另一项目的新目录；
- 工具、控制和报告仍指向 W 中原有文件，argv 按现有函数生成。

这些文件都在 P 下，因而包含检查可以通过。worker 随后会在握手 GO **之前**创建该 attempt 并写入文件。即使后来解释器路径无效或 driver 拒绝结果，越界写入也已经发生。

另外，即使 `work_root` 正确，`parent_receipt_tool` 仍只检查绝对路径、文件和已有摘要，没有调用 `under()`；它可以从本线根之外读取并执行代码。

这不是恶意本机用户场景，而是当前校验允许错误请求把本线操作扩展到共享账户的其他目录，直接违背隔离底线。

**最小修复：**

- 以既定部署根作为权威，拒绝 request 自行扩大或替换 `work_root`。
- receipt 工具与其他控制／执行工具一样，限制在该权威根内。
- 明确 worker 及后代的本线 cwd；不能把 `env -i` 视为 cwd 隔离。
- DB／地图仍按其现有批准路径核对，不要错误地要求共享数据也必须位于工作根中。

## NON-BLOCKING：可以后续完善

### N1．成功生成的 `worker_result.json` 实际不是 JSON

driver 把整个 stdout 复制到该文件，其中包含：

```text
SKILLFORMER_READY ...
{...}
```

标准 JSON 读取器无法读取它。目前账本使用的是独立 receipt，因此不直接破坏当前成功转换，但会影响后续审计工具。

**建议：** `worker.stdout.bin` 保留完整原始流；`worker_result.json` 写入已解析的 `worker_result` 的 canonical JSON。

### N2．管道句柄未完整关闭，测试输出已经出现资源警告

`run_worker()` 没有可靠关闭 `process.stdout`；超时或发送失败路径也可能留下 stdin。所贴测试输出中的 `ResourceWarning` 与此一致，不是纯假设。

**建议：** 在有界收尾的 `finally` 中明确关闭管道，保持现有等待上限，不加入无界 join／wait。

### N3．失败审计仍缺门禁样本和关键握手时序

plan、policy、时钟记录原文及展开 argv 的保存是改进。但门禁失败前的样本仍会丢失，READY 接收、GO 决策和实际启动附近的时间也没有形成审计记录。

**建议：** 经现有失败输出保存已取得的样本和必要时序，不必提前创建远端 attempt，也不必增加网络动作。

### N4．测试证据的覆盖范围仍应严格限定

所贴输出报告 Windows 60 项、WSL 45 项通过；我未独立执行。

- real-chain 确实覆盖真实 supervisor 和包装链，包括外层超时，但 extractor 和 receipt 仍是替身。
- 多数 worker fixture 的 process 替身不调用启动回调；专门的握手测试不能被扩大解释为所有成功路径都经过真实握手。
- mutation 的 worker baseline 非零，后续也仅重跑四个变异，不能把整组数字解释成干净基线上的完整覆盖证明。
- “真实报告”测试读取的原始报告和请求未随本包提供，不能独立核验其内容。

## 建议补充的针对性检查

1. **握手过期成功路径：** 模拟 `select`／读取返回时单调时间已经越过 10 秒，确认拒绝且 `Popen` 未调用；覆盖上面的长暂停反例。
2. **时钟证据一致性：** 从测量工具生成一致 fixture，再分别改动服务器原始时间、本机起点、midpoint 或 offset，确认在任何网络动作前拒绝。
3. **目录隔离：** 覆盖扩大 `work_root`、跨项目 attempt、根外 receipt 工具，确认没有目录创建、文件写入或工具导入。
4. **真实验收链：** 增加使用真实 receipt 工具的离线合成成功／失败测试，而不是直接生成 `ENGINEERING_ACCEPTED` 的替身。
5. **部署材料核对：** 提供可脱敏的完整 transport，以及另一 launch 工具“引用目录”的实际判定规则，离线核对最终命令、cwd 和路径；实际请求必须选择修复后的 supervisor v6。不要为核查新增携带另一主线路径的远端探测命令。

以上是静态正确性结论，**不授权任何连接、测量或执行**。