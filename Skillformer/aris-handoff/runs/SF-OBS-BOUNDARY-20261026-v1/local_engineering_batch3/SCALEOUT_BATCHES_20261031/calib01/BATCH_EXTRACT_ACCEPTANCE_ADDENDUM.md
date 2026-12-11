# calib01 batch-extract 验收报告的补充（复审 134 之后）

原验收报告的 SHA 已登记在 policy 里，不修改。这里补写复审 134 指出的内容。作者 Claude Opus 5.5，同模型，不是独立确认。全部从本机已有文件核对，没有连接服务器，没有重新提取。输出在 `EVIDENCE_RECHECK.txt`，脚本是 `verify_calib01.py`。

## 1. worker 的原始 stdout

`worker.stdout.bin` 第一行是固定 worker SHA 的 READY 行；其余部分正好是一个 canonical JSON，没有多余输出，并且和 `worker_result.json` 逐字节相同。其中 base64 的回执解码后，和保存的 `parent_receipt.json` 相同。

## 2. 连接结束记录：有限制

**driver v11 没有把 `timed_out` 和传输错误写成单独的文件。** 原验收报告和释放通知写的“无传输错误、无超时”，依据不是一条直接记录，而是：

- `batch_summary.json` 的 `worker_exit_code=0`。
- `worker.stderr.bin` 是 0 字节，`worker_result.json` 存在，没有 `failure_record.json`。
- driver 的代码路径：`launch_error`、`cleanup_error` 非空或 `timed_out` 为真时都走失败记录，不可能得到 `ENGINEERING_ACCEPTED`（`formal_scaleout_driver_v11.py` 第 782–790 行）。

所以这个结论是由状态和代码推出的，不是直接记录。释放通知当时的说法比证据强，这里更正。

后续批次沿用这个限制，除非改 driver。改 driver 要重新复审。

## 3. 账本

- `ledger_v2.validate_ledger_chain` 从 revision 2 验证回 revision 0，通过。
- revision 1 和 2 都只改了这一个父日志；174 个条目都在，其余 173 个 `NOT_STARTED`。
- 批次 plan 固定的是这个角色账本的 revision 0。
- **账本的 `plan_sha256` 是 `825ec017…`，批次 plan 是 `ed28cd95…`，这是两个不同的东西。** 前者是账本自己的 `ledger_plan.json`（schema `skillformer_extraction_ledger_plan_v2`，列出 174 个 D0 父日志），每个角色一份，跨批次不变；后者是这个批次的 plan。这是按设计的，每个 revision 里这个值都相同。

## 4. stderr

回执记录的 stderr 是 3,179 字节，等于 11 段 289 字节的白名单警告，白名单 SHA 与 worker 的相同。提取器 stderr 原文在服务器上，本机没有；判断是 worker 在服务器上逐字节比对的。

## 5. parents.csv

本机 `parents.csv` 这一行：`grid_points=34`、`valid_anchors_provisional=29`，与回执的 29 条记录和 5 条排除相符。

## 6. 批准的留档

复审 134 指出两点，都属实：批准问题没有逐项列出“时钟测量在 24 小时内”，批准记录没有用户答复的时刻。没有证据显示用了过期测量：测量在 2026-10-31 23:06，提取在 2026-11-01 09:17，driver 也校验了时效。下一个批次的问题会加上这一条，并记下答复时刻和 runner 启动时刻。

## 7. 仍然无法确认

服务器上的 supervisor 回执原件、提取器 stderr 原文。另一个进程是不是 resource tracker、多出来的物理读盘是不是 Python 环境，都没有查证。回执明确记录地图只实现了最多 60 个 lane/lane_connector，没有单独的 route/crosswalk 组，所以工程 PASS 不等于 `processor_config` 的所有配置项都已实现。
