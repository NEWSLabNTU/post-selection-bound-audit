# 校准批次工具的本地报告 v4（复审 130 之后）

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。没有连接服务器，没有上传任何文件。真实 policy 没有变（`0a2d9f2c…c395`）。**工具代码和测试与复审 130 看到的完全相同**，测试和变异没有重跑；`FILE_MANIFEST.txt` 的 SHA 可比对。

## 1. 阻塞项

只改了执行请求第 5 节（v4）：

- 释放要求本次占用期间每一条 SSH 都正常结束，包括 `control-upload`。没有父日志启动不等于没有建立过 SSH。
- 解除占用要三样：supervisor 退出证据、查询没有发现残留、核查连接自己正常结束。完整 stdout、`END_QUERY` 或查询结果都不能替代第三样。
- `RESIDUE_FOUND`、`INCOMPLETE_OUTPUT` 都不能完成解除。
- 复审列出的流程反例写进了第 5 节的例子表。这些例子是文字，不是自动测试：释放判断是人工的。

## 2. 作者另外写明的一个边界

driver 把父日志记成 `RUNNING` 之后，可能在启动 SSH 之前就因截止线停下，走失败记录。这时没有连接服务器。请求里用 `worker.stdout.bin` 是否存在来区分（`run_worker` 一开始就创建这个文件）。

**这条依赖 driver 的实现。** `Popen` 本身失败时文件也存在，这种情况按已启动处理，不释放，是保守的方向。

## 3. 没有修的

- 回读缺项时，控制上传的 SUMMARY 停在 `CONTROL_UPLOAD_RETURNED_PENDING_LOCAL_VALIDATION`，拒绝原因只打印到 stderr。
- `run_step` 在创建输出文件或 `process.kill()` 时抛异常，没有 outcome 文件。
- 回传 `supervisor_receipt.json` 和运行查询的具体工具没有写，到需要时单独写请求。

这些都不会被当作成功接受，所以这一轮不动代码，避免再带来一轮代码改动。

## 4. 未覆盖

真实提取器、supervisor v9 和回执 v3 在服务器上的整条链从未跑过，第一个批次就是第一次。占用约定和释放判断都是人工流程，代码不强制。另一主线的规则属于 v0.88.1。
