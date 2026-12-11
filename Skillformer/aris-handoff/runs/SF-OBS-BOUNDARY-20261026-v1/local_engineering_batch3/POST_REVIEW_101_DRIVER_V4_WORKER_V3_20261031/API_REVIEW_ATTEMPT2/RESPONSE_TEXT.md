唯一总判定：BLOCK

本次仅静态阅读了所贴代码、diff、报告和测试输出；没有运行代码，也没有独立验证文件 SHA 或测试结果。

## P1-1：最后一次截止检查之后仍有阻塞操作，可能越过 48 分钟边界才启动提取

**位置：** `formal_scaleout_remote_worker_v3.py::run`；同类窗口见 driver 的 `run_batch`。

**具体输入与错误结果：**

取合法配置：

- `mainline_time_clock_basis = "local"`
- 实际且填报的 offset 均为 `-300`
- 主线动作本地时间为 `T`
- 开始截止不构成更早限制，故计算出的 cutoff 为 `T - 3180 秒`

worker 在服务器时钟为 `cutoff - 1 秒` 时通过最后一次时间检查，此刻真实时间是 `T - 2881 秒`。随后 `disk_free_fn(work)` 耗时两秒并返回足够空间，代码仍会创建 attempt、写 request 副本并调用提取进程。此时距离动作已不足 2880 秒，没有拒绝。

driver 同样在最后一次截止检查之后，执行 policy 文件读取、创建目录、写 limits、账本转换和再次 policy 校验，之后不检查时间便启动 SSH。它不能保证“不再启动新 parent”。

**最小修复：**

- worker 在磁盘检查完成后、创建 attempt 前再次检查截止；写完 request 副本后，在调用提取进程前再检查。
- driver 在创建本地 attempt 前，以及最终调用 worker 前再次检查截止。
- 后一种检查若发生在账本已转为 `RUNNING` 之后，必须沿现有 failure-record 流程终止，不能留下无终态的 `RUNNING`。

增加让 `disk_free_fn`、policy 校验或账本写入推进假时钟的测试。现有测试只覆盖到达 gate 时已截止的情形。

## P1-2：测量误差与时钟变化没有进入安全预算，允许通过的测量不能保证真实 offset 不慢于 −300 秒

**位置：** `formal_scaleout_driver_v4.py::validate_clock_measurement`、`validate_clock_fields` 和 `run_batch`。

**具体输入与错误结果：**

合法输入可以是：

- 填报 offset 为 `-300`
- RTT 为 `30`
- 测量时间很新
- `basis = "local"`

若采用往返中点估计，网络不对称可以使真实 offset 为 `-315`，而估计结果为 `-300`。当前代码接受这份记录，没有计算误差下界。worker 按自己的时钟等待到计算出的 cutoff 时，真实时间已是主线动作前：

`3180 - 315 = 2865 秒`

即 **47 分 45 秒**，晚于 48 分钟规则。

即使把记录视为测量瞬间完全准确，当前代码也接受 23 小时前的 `-240`；若服务器随后校时到 `-360`，没有任何再次测量或检查会发现。对于合法的 local basis，worker 最晚停止启动的时间变成动作前 47 分钟。测量有效期也只在整个 batch 开始时检查一次。

**最小修复：**

明确测量方法及误差上界，以保守下界校验，例如要求：

`offset_estimate - measurement_error - allowed_drift >= -300`

并在每个 parent 启动前验证测量仍有效；若无法给出时钟变化的可靠界限，就不能仅凭“24 小时内”宣称满足硬边界。

因此，**30 秒 RTT 和 24 小时有效期不能在当前实现中直接接受为安全保证**。这不是断言服务器一定发生了上述变化，而是目前允许的具体输入和运行状态可以突破边界。

## P2-1：只比较最终 cutoff，不能拒绝 plan/request 的时钟字段分歧

**位置：** `formal_scaleout_remote_worker_v3.py::validate_request`，以及 driver 的 `expand_argv`。

**具体输入与错误结果：**

driver plan 为：

- `basis = "local"`
- offset 为 `-240`，且测量记录一致

worker request 保持相同的两个真实时间，但 offset 为 `-300`。二者各自都通过字段校验；因为 local basis 的 cutoff 不依赖 offset，worker 最终比较仍通过并开始提取。

类似地，当真实开始截止是 `min()` 的较小项时，双方的主线动作时间也可以不同而不被发现。

因此，当前“不同则拒绝”的保证实际上只覆盖**计算结果不同**，不覆盖要求携带并一致使用的原始时间、basis 和 offset。

另外，远端校验发生前，driver 已创建**本地** attempt 并将账本转为 `RUNNING`。当前代码只能保证这些远端校验失败发生在**远端** attempt 创建之前，不能保证两端都尚未创建 attempt。

**最小修复：**

driver 传递时钟语义字段的规范化绑定摘要，worker 根据 request 重算并比较；绑定至少包含两个真实时间、basis、offset 和固定 margin，不能仅绑定 cutoff。

若要求分歧在本地 attempt 创建前也必须拒绝，driver 还需要在本地预检按 SHA 固定的 request 副本；这不需要增加 SSH 连接。

## P3-1：argv 测试补入了生成结果里不存在的必填参数，不能证明生成的远端命令可用

**位置：** `test_formal_scaleout_driver_v4.py::Context` 和 `test_expanded_argv_is_accepted_by_the_worker_parser`。

**具体输入与错误结果：**

`Context` 的 `worker_argv` 在 worker 脚本路径后直接进入 `--parent-log` 等选项，没有 worker 必需的两个位置参数 `request`、`request_sha256`。

但测试随后自行构造：

```python
remote = ["request.json", "9" * 64] + argv[argv.index("--parent-log"):]
```

于是测试可以通过，而该 fixture 实际生成的完整远端 argv 会被 argparse 拒绝。mock 的成功 worker 也不会发现这件事。

**最小修复：**

fixture 中就放入完整的位置参数；测试从 worker 脚本路径之后原样取出全部参数交给 parser，不得在断言前补参数。SSH 远端 shell 的参数重组仍需另外验证，不能由这个直接调用 parser 的测试代替。

## 其余重点核查结论与问题

- **offset 符号正确。** offset 定义为 server minus local，server basis 转成本地时间应为 `mainline - offset`。填报值准确且稳定时，`-240` 对应本地提前 53 分钟、服务器提前约 49 分钟的算术正确。
- **naive 时间会被拒绝。** 非 UTC 时区会转换为 UTC，方向正确。不过 `fromisoformat` 不是严格的 RFC 3339 校验；例如 Python 3.9 允许日期与时间间使用单字符 `X` 分隔。**问题：** 是否要求拒绝此类格式？目前没有发现它本身导致截止线变晚的实例，因此不列为安全 finding。
- **新生成的 cutoff 字符串本身没有明显 SSH shell 分词风险。** 它经 UTC `isoformat()` 输出，使用 `T`，不含空格或 shell 元字符。该判断只针对新增值，不代表任意 `worker_argv` 已正确完成远端引用。
- **快 offset 没有业务上限，方向上是保守的。** 但不是无限整数都可计算：例如 `basis="server"`、offset 为 `10**100` 时，会在 `timedelta` 处产生未捕获的 `OverflowError`。它发生在启动前，不会导致迟启动；宜增加可表示范围校验并转成明确拒绝。
- **跨机证据改为 SHA 比较是正确方向。** 没有发现必须恢复路径相等比较的理由。
- mutation 的 `worker_drop_margin` 使许多正常路径测试在 cutoff 一致性检查处提前失败。这能说明变异被检测，**不能说明那些测试随后各自的磁盘、gate、stderr 或 timeout 路径仍被覆盖**；报告中的失败测试列表不能按独立覆盖证据理解。

**未验证：** 实际 Windows/OpenSSH 到 Linux shell 的完整命令链、真实提取与超时进程行为、未贴出的 ledger/receipt/supervisor 实现、真实时钟测量方法及其精度、真实计划和 request，以及所报告测试和变异检查的实际执行结果。本结论不构成任何执行授权。