# CL447：0016 批 PASS，监视 v7 已重启（2026-11-22）

- 用处：Wayformer 三颗种子要等 20 批训练 H5 齐全、逐批核过身份才能开训。本报告只交付 0016 这一批的核对。
- 时间：未注明的是本机时钟；243 慢约 175 秒。

## 0. 结论

1. **0016 PASS，回执核对 17 项通过。现在 15/20 批 PASS。** 0016 先于 0015 完成；0015 在 XCHECK，0017 在 WRITE，0018–0020 未开始。
2. **v7 按设计以 PROGRESS（退出 0）退出，不是自身故障；已用同一命令重启，启动后核对通过。** 退出前最后一轮与重启后第一轮之间，事件、进度、中转的 verified 行都是 0 条新增。
3. 两种中转情况 0、0。0016 的中转已开始，还没有完成。
4. **有一项要在 0019 的 WRITE 结束前裁定（推断约 11-23 05:15–06:00）：见第 4 节。**

## 1. 0016

| 项 | 值 |
|---|---|
| 记录数 | {{j:records/watch_0016/fetched/runtime/train-s02-batch-0016/attempt-1/BATCH_RECEIPT.json:verification.H_vs_S.H_count}} |
| 目标数（A） | {{j:records/watch_0016/fetched/runtime/train-s02-batch-0016/attempt-1/BATCH_RECEIPT.json:verification.difference_report.A_count}} |
| class I | {{j:records/watch_0016/fetched/runtime/train-s02-batch-0016/attempt-1/BATCH_RECEIPT.json:verification.difference_report.counts.class_I}} |
| 字节 | {{j:records/watch_0016/fetched/runtime/train-s02-batch-0016/attempt-1/BATCH_RECEIPT.json:h5_bytes}} |
| 秒 | {{j:records/watch_0016/fetched/runtime/train-s02-batch-0016/attempt-1/BATCH_RECEIPT.json:seconds}} |
| 回执 SHA-256 | `{{sha:records/watch_0016/fetched/runtime/train-s02-batch-0016/attempt-1/BATCH_RECEIPT.json}}` |
| manifest SHA-256（回执所记） | `{{j:records/watch_0016/fetched/runtime/train-s02-batch-0016/attempt-1/BATCH_RECEIPT.json:manifest_sha256}}` |

回执核对（原始输出 `records/watch_0016/verify_receipt_0016.txt`）：

```text
{{file:records/watch_0016/verify_receipt_0016.txt}}
```

按 CL471 的取产物规则核对本轮取回的 8 份回执（`records/watch_0016/cl471_rule_check_0016.txt`）：

```text
{{file:records/watch_0016/cl471_rule_check_0016.txt}}
```

**没有核的：** 243 上 H5 与 manifest 的字节（都没有取回，也没有重算）；0001–0009 的回执不在本轮取回之内；20 批合计要等 0020 之后。

核对用的脚本与输入，运行前冻结，运行后重算未变：

| 文件 | SHA-256 |
|---|---|
{{table:records/watch_0016/frozen_before_check.sha256}}

## 2. 监视

退出时的原始输出：

```text
{{file:records/watch_0016/watch_v7_exit_output.txt}}
```

重启后核对：

```text
{{file:records/watch_0016/check_start.txt}}
```

第一轮真实轮询与空档：

```text
{{file:records/watch_0016/first_poll.txt}}
```

空档只看得到在事件表、进度记录或中转日志里留了痕迹的事。可用内存与 swap 以上面的 `state` 行为准，被外部终止的风险仍在。

## 3. 余下的时间（推断，243 时钟）

- 按 0013、0014、0016 的实测（每批 3.5–4.6 小时，两路）：0020 约 11-23 07:30–09:30 通过。
- 这不是承诺：243 上别人的负载、外部终止或串行锁的等待都会改变它。

## 4. 请裁定：0019 的预期退出码 1

- **用处：** 0019 是 class-I 批，WRITE 按已记录的路径会以 1 结束。v7 会因此以 EVENT 退出；这一行一直留在事件表里，而 v7 绑定的确认表是已交付文件，不能改，所以重启也会立即再退出。不处理，0019 与 0020 的后半程就没有监视。
- **我的决定（获批才做）：** 事件出现时，先核三件事：(a) 未确认的告警只有 `0019 shell_end WRITE 1` 这一行；(b) 其后有 `0019 shell_start EXPECT`；(c) 驱动在。都成立时：新建 `records/watch_0019/watch_ack_v4.txt`（原有一行，加这一行的原样字节）；新建 `remote/watch_v3g_v8.sh`，与 v7 只差确认表路径与注释；在已存的退出轮次上演练，确认这一行放行、另一条告警仍退出；然后启动并报告。任何一项不成立：停下报告，不启动。
- **理由：** 0002、0003、0005、0008、0013 都走过这条路径并 PASS。只按整行原样放行，状态脚本、判定脚本与全部构建代码不变。
- **主要风险：** 放行时 0019 尚未 PASS，而状态脚本不印 write_accept 这一步。(b) 用来代替它：按驱动代码，write_accept 不通过就报错，不会开始 EXPECT（下面的原文，取自本机那份 v3g）。PASS 之后再用回执核对 R2 确认一次。

```python
{{file:records/watch_0016/driver_write_accept_evidence.txt}}
```

- **什么会让我改变：** 出现第二条告警、没有 EXPECT 开始、或驱动不在。
- **备选：** 不预先批准，事件出现后停着等裁定。不选它，因为那段时间正是最后两批，监视会空着。

## 5. 核对纪律 v3

- 本会话在 23:49:27 读到 v3 与适用说明的原文：`{{sha:../cl527_check_discipline_v3/DISPATCH_CHECK_DISCIPLINE_v3.md}}`、`{{sha:../cl530_rule13_application/NOTE_RULE13_APPLICATION.md}}`。
- 已绑定程序读的位置（按说明第 2 点写一次）：243 状态脚本读本任务 `runtime` 下点名的文件与一层层写明的通配、磁盘与内存概况、显卡显存、按本任务程序名过滤的进程表；启动核对读本机进程表；中转判定只读 CL471 的 `pipeline_local.log`；扫描脚本读本会话自己的记录与其子代理记录。
- 本轮没有用 workflow、skill 或子代理；243 上没有写入，没有发信号。

## 6. 破坏性命令扫描

- 范围从上一次交付前最后一次扫描之前（2026-11-22T14:19:00Z）算起，留有重叠。扫描 v7 相对 v6 只改范围起点的写法、新目录、上一份 SHA 清单与表头（`records/watch_0016/scan_v7.diff`）。
- 命中不自动等于违规：`set -C` 写在一行中间时扫描认不出来；文本与注释里的字样也会列出。本轮两份 `.rc` 用 `tee` 写入本轮新建的目录，是新文件。
- 逐类说明：REMOVE 是补充 14 的旧生成器文本，没有运行；APPEND 是会话记忆与一份旧脚本的文本；REDIRECT 9 处都在已写 `set -C` 的命令里，其中一处是 `[[ a > b ]]` 的字符串比较；NO_RESULT 两处，一处是扫描自身正在运行的那次调用，另一处是那次调用打印了扫描脚本的源码，含有它要找的字样；“本机不存在”的 `watch_v3g_v8.sh` 是第 4 节提议里的名字，没有创建。

```text
{{file:records/watch_0016/scan_before_report.txt}}
```
