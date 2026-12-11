VERDICT: PASS（d0b08 工程证据独立核对）

本结论只是工程证据核对，不是科学结论，也不授权下一批、loader、K、A4 或训练。

## 独立核对

- **40 个父日志：** 目录顺序和 plan 一致。每个父日志都是 `ENGINEERING_ACCEPTED`，`receipt_b64` 和 `parent_receipt.json` 逐字节相同，SHA 也一致。没有重试，stderr 合计 0 B。
- **数量：** records 13,462，exclusions 3,141，网格 16,603，都是我从回执重新汇总出来的。
- **账本：** 当前头版本是 revision 264。D0 共 132 个 ENGINEERING_ACCEPTED、42 个 NOT_STARTED，d0b08 的 40 个全部已验收。
- **policy：** `ca95213b…`。d0b08 条目已全锁，整份 policy 里没有打开的条目。
- **顺序：** 最后一个 worker 返回是 10:46:42，gate close 是 10:46:59，V2 验收结果 10:49:44，释放记录 10:51，record-result 10:51:44。close 在读取证据之前。
- **固定验收器：** 用 `validate_full_batch_acceptance_v4.py`（`7e077fd3…`）重跑 V2 spec，exit 0，输出和 Codex 的结果逐字节相同。
- **V1 被拒、V2 通过的原因（我单独核对过）：** V1 的 deferred 列表有 82 个父日志，其中多算了本批的 40 个，这是从旧基准计划继承来的错误，验收器拒绝它是对的。V2 的 deferred 正好等于 revision 184 里除本批以外的 42 个 `NOT_STARTED`（包括首个历史 D0）。所以 V2 是把输入改正确了，不是为了让验收通过而去迎合它。真实运行目录、plan、账本和回执都没有动。
- **VPN：** 两份方法记录都显示，执行的是不带参数的 `rasdial`，输出里有 NEWSLAB442；没有执行重连。

## Non-blocking

1. 释放记录（10:51:02）比 record-result 的审计（10:51:44）早了几十秒。用户批准的释放条件里写的是“runner 正常结束、全部验收通过、证据无误”，没有要求先 record-result，所以这次符合条件。但 d0b06 是先登记、后释放。以后建议统一：先 record-result，再释放。
2. 以后的验收 preparer 应直接从 pre-run ledger 投影 deferred 列表，不要再从旧基准计划继承。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地证据，并重跑了固定验收器。没有连接服务器，没有读数组或排除文件的内容，也没有改 policy。
