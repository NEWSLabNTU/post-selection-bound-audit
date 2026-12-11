唯一总判定：BLOCK

阻塞只在批次验收器。rchar、全量账本和合并、首个 D0 导入这三部分没有阻塞项。即使全部 PASS，这个包也只是可交用户决定的候选，不是生产已解锁，不采用 12 MiB，不解锁 calib04，也不授权任何批次、导入或训练。

文件 SHA 已抽查核对，相符（rchar 候选、系数输入、验收器、设计、账本工具、导入工具）。七点的 `max_records`、请求 SHA 和 CSV SHA 我用本机保存的 JSON 独立回读过，都相符。

## A. rchar：无阻塞

- **系数来源：** 七点最大 `ceil(rchar/records)` 是 12,387,397 B，约 11.81 MiB，向上取整得 12 MiB。算术正确，来源是 calib01（29 条记录）。
- **绑定：** 公式用运行前固定的 `max_records`，没有用运行后结果。
- **未接入生产：** driver、worker、supervisor 都没有引用这个候选。物理读和 I/O 数值没有变化。
- **披露：** 七点局限、双重计入固定成本、A 偏保守尚未证明，都写了。

作为粗糙的失控保护可以接受，但用户决定时应知道这三点（都是 NON-BLOCKING）：

- **系数由最小的父日志决定。** 12 MiB 主要是小父日志的固定开销，不是边际成本。其他点约 4.8–9.5 MB。去掉 calib01，系数就是 10 MiB。
- **这个上限会明显变宽松。** 七点实际只占 7.7%–28.3%。calib04 同地图外推约 2.48 GB，新上限约 11.7 GB，只占约 21%。以后 rchar 上限基本只防失控，真正起约束的是物理读和时间上限。这一点要明说。
- **时间上限可能先成为问题。** calib07 墙钟 286.71 秒（内层上限 900 秒），当时服务器负载很高，且只有 1,022 条记录；最大的父日志约 1,400 条。负载更高时值得留意，这不属于这个包的改动范围。

## B. 全量 plan 与 ledger 合并：无阻塞

- `validate_full_plan` 要求已调度加 deferred 恰好覆盖全部未验收父日志，拒绝重复、漏排和非 `NOT_STARTED` 的调度，RUNNING 未闭合时拒绝。
- `reconcile_heads` 只允许相同 head 或祖先到后代，分叉就拒绝。
- 工具不写账本，输出明确 `server_action_authorized=false`。

NON-BLOCKING：

- **首个 D0 可能被重复提取。** `2021.05.14.00.01.18_veh-30` 在账本里是 `NOT_STARTED`，plan 允许把它排进批次，那样就会重跑已提取过的父日志。真实 plan 应把它列为 deferred，或者在导入前明确拒绝调度。
- **`FULL_BATCH_LEDGER_AND_FIRST_D0_IMPORT_DESIGN_V1.md` 第 4 节已过时。** 它还写着 rchar 要等 A 的数据，与用户后来的决定不符。

## C. 首个 D0 导入：无阻塞

- 工具只读 JSON，拒绝 `.npy`；非 JSON 证据只查文件身份，不读内容。
- 明确用 receipt v2，服务器动作和账本转换都留给新的授权。文档把 readiness 写成“就绪不等于已导入”，没有越界。
- 我只读了工具前 150 行，并搜索了后面的关键调用，没有逐行读完。

## D. 批次验收器：BLOCK

### B1：它不看运行证据，却输出“批次工程验收通过”

用户决定把批次验收写成脚本，并把跨模型证据核对改成抽查。这样这个脚本就成了多数批次唯一的验收。但 `validate_full_batch_acceptance_v1.py` 只看账本链和回执身份（`:177-218`），完全不读：

- `batch_summary.json`：状态、`unclosed_running_parent`、`reason`、重试和清理标记；
- 每个父日志的 `worker.stdout.bin`（READY 行和 canonical 结果）和 `worker.stderr.bin`；
- `handshake_timing.json`（GO 早于截止线）和门禁样本；
- `control-upload` 的连接结果和回读；
- 回执里的数字：记录数加排除数等于提取器网格、各项限额比例；
- plan、时钟记录是否与批准的相同。

这些都是通用请求 v4 第 4 节要求逐项核对的，也是第 5 节释放判断的依据。driver 在写 `ENGINEERING_ACCEPTED` 之前确实检查了其中一部分，但批次级的状态和释放依据没有被检查。它的输出 `BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY` 会让人以为这些都查过了，这正是必查问题 5 问的“把局部证据误写为整批 PASS”。

最小修复：在 spec 里固定批次目录的这些文件，并按 v4 第 4 节逐项检查，失败就返回非零。释放判断可以单独输出，或者明确写“本工具不判断释放”。

## D 的其他结论（已核实）

用真实 D0 账本（revision 8，SHA `b894caf4…ad24`）和 calib06 回执核对了字段，避免再出现合成夹具掩盖真实格式的问题：`control_sha256` 有 `request`、`policy`，attempt 和 `terminal_record` 字段一致，文件都是带换行的 canonical JSON，`created_at_utc` 在各 revision 不变，`load_receipt` 接受的 schema 和状态也相符。这是字段比对，我没有运行验收器。

- 账本链检查有效：要求每父日志恰好两次连续转换，其他父日志不变。夹带额外转换、分叉、替换回执都会被拒绝。
- CLI 失败返回 2，不写报告，不覆盖已有输出。

NON-BLOCKING：

- **部分完成的批次验收不了。** 夜间批次因截止线、负载或失败提前停下很常见，但验收器要求回执和整批父日志完全相同，这样的批次只能被拒绝。这是失败关闭，但要有明确的后续路径：要么另有“部分批次”的验收模式，要么规定怎样据此生成新 plan。全量开始前要定下来。
- **`request_sha256` 和 `policy_sha256` 是 spec 自己写的。** 它们只和账本比较，没有证明属于 plan 里的这一批。修 B1 时可以绑定 bundle 的 plan。

## 范围和未验证内容

只读审查。没有运行被审工具和测试；只运行了我自己的只读脚本，读保存的 JSON 做字段比对，没有打开数组，没有连接服务器。测试结果来自保存的日志。除这份回复外没有写项目文件。没有逐行审 `formal_extraction_ledger_v2.py` 和 receipt v2。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族。代码作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了“验收写成脚本、核对改抽查”和“D0/V0 不等 A”的建议，也算过 rchar 的估算，所以可能有偏向。
