# Amendment v5.3 (2026-11-12): the batch approval may rest on the user's standing pre-approval

中文摘要：
- 用户在 2026-11-12 约 00:15（台北时间）发来消息，原文逐字存于 `POST_20261110_SITE241_V1/USER_STANDING_PREAPPROVAL_20261112_V1.md`（SHA `835e1206…729c`）：
  - "我现在直接批复口令，这是最高级命令……我只想让进度不要停下来"；
  - "晚上的进程请你一直推进下去。交fable-5.2复审的次数无限，不用停下来等我，但是要省着用"。
- 这条消息发出时，批次请求还不存在（243 批次还没结束），所以无法按 v5.2 由用户回复口令。
- v5.3 只改一处：批次批准可以改用一种新的记录类型。它钉住用户的这条原话（固定文件、SHA、文字和时间），以此代替口令回复。请求须在预批准之后 24 小时内定稿。
- 其余规则一律不变：
  - 规格须由已钉代码生成并经复审 PASS，复审须写明 REVIEWED_REQUEST_SHA256，且覆盖规格和第 1 项计划；
  - 请求正文须列出全部项目；
  - 有效期规则、窗口、成员校验、每次远程调用前的检查，都与 v5.2 相同。
- 复审改用 claude-fable-5-2（用户指定；同家族、临时性复审，写明复审人）。
- 记录如实写明：这是预先批准，不是对具体请求的回复。

## Change (only this)

`check_batch_approval` accepts a second record schema, `skillformer_rerun_batch_preapproval_v1`, with an extra field `preapproval`. For this schema:

- **Pinned pre-approval.** `preapproval` must be the pin of `POST_20261110_SITE241_V1/USER_STANDING_PREAPPROVAL_20261112_V1.md` with the fixed SHA `PREAPPROVAL_SHA`.
- **Reply text and time.** `user_reply_verbatim` must equal the fixed sentence `PREAPPROVAL_VERBATIM`, and that sentence must appear in the pinned file. `replied_at_utc` must equal the fixed `PREAPPROVAL_AT`: 16:13Z, at or before the message's arrival.
- **Request timing.** The request must be finalized after the pre-approval and at most 24 h later: `replied < requested <= now`, and `requested − replied <= 24 h`. This allows the one batch of that night and nothing later.
- **Token.** The token check (the request carrying the token, and the reply equalling it) is skipped. Every other check is unchanged:
  - the exact keys;
  - the spec through `check_batch_spec`;
  - the first plans;
  - the body naming the spec, items, exclusions, W, the expiry, the validity rule, the window, the code inventory, the first plans and the review;
  - the five scopes;
  - a strict PASS with `REVIEWED_REQUEST_SHA256` equal to the pinned request record;
  - review coverage of the spec and the first plans;
  - the reviewer;
  - the batch validity.
- **Downstream.** The normalized member view carries `user_reply_verbatim` = the pre-approval sentence and `replied_at_utc` = `PREAPPROVAL_AT`. `validate_approval`, the gate, the runner and the monitor read them as before; the 7-day bounds therefore count from the pre-approval.

## Not changed

Design v4 (§3.1–§3.9), the code inventory rule, the wrapper and slots, the executor, monitor, runner and gate, amendment v5 and v5.1, the contract and the preregistration.

## Tests

`test_batch_approval_v1.test_preapproval`:
- the pre-approval record is accepted through `check_rerun_approval`;
- refused cases:
  - another file SHA;
  - another reply text;
  - another reply time;
  - a request before the pre-approval;
  - a request more than 24 h after it;
  - the token schema without a token reply.

Results: 7/7 tests, and `test_batch_calls_v1` 13/13.
