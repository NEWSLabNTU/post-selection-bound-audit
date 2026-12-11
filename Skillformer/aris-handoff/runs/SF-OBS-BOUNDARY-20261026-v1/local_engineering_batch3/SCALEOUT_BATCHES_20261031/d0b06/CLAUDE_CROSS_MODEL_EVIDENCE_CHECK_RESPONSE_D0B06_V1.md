VERDICT: PASS（d0b06 工程证据独立核对）

本核对只确认工程证据，不是科学结论，也不授权下一批、loader、K、A4 或训练。

## 独立核对

- **40 个父日志：** 目录顺序和 plan 一致。每个 `worker_result.json` 都是 `ENGINEERING_ACCEPTED`；`receipt_b64` 解码后和 `parent_receipt.json` 逐字节相同，SHA 也一致。没有重试，40 个本机 `worker.stderr.bin` 合计 0 B。
- **数量：** 我从回执重新汇总，records 10,815、exclusions 2,918、网格 13,733，和报告一致。
- **账本：** D0 头版本是 revision 184（`58395a29…`），d0b06 的 40 个全部 `ENGINEERING_ACCEPTED`。D0 现在共有 92 个 ENGINEERING_ACCEPTED、82 个 NOT_STARTED。
- **policy：** 真实 policy 是 `d80e087e…4265`，d0b06 条目状态为 `ALL_OPERATIONAL_SWITCHES_LOCKED`、`execution_forbidden=true`，整个 policy 里没有处于打开状态的条目。
- **顺序：** 按文件修改时间排列：最后一个 worker 返回 22:27:41 → gate close 22:27:48 → 完整验收结果 22:30:10 → record-result 22:34:01 → 释放记录 22:34:27。可见是先 close 再读证据，登记之后才释放，没有出现中途重新启动 runner 的迹象。
- **固定验收器：** 我用 `validate_full_batch_acceptance_v4.py`（`7e077fd3…`）重跑 Codex 的验收 spec，exit 0，输出和 Codex 的结果文件逐字节相同。
- **自动释放条件：** runner 正常结束，40 个父日志全部验收通过，没有部分完成或未知状态。这符合用户批准第 8 条写的条件。

## Non-blocking

1. 报告里的服务器时钟列是用 offset −242 s 推算出来的，不是从服务器读的。报告已经写明这一点。
2. 门禁等待最长的是第 7 个父日志，约 873 秒。门槛没有放宽，超限样本都保留着。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地已存证据，并重跑了固定验收器；没有连接服务器，没有读数组或排除文件内容，没有改 policy。
