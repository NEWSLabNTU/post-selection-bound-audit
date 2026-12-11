# Review request: one approval for the ordered first extra attempts (amendment v5.2 + rerun chain design addendum), round 1

> 中文摘要：
> - 用户决定把"每次额外尝试单独批准"（修订 v5 第一节第 3 条）改为"一次批准覆盖按顺序排列的各条首次额外尝试"。请审的是两部分：修订 v5.2 的条文，以及重跑链条的设计增补。
> - 改的只是批准的粒度。顺序、选择和停止仍然全部由已审的 amended_state 在实时账本上决定。用户批准一份固定的批次规格，每一步的计划按规格生成，gate 逐项核对。
> - 本轮只审设计，不审代码；实现会另行送代码复审。请一次列出全部阻断项，回复里单独写一行 `REVIEWED_REQUEST_SHA256: <本请求文件的 SHA-256>`。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-11, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** This is a read-only design review of one document. Do not connect to a server, run anything, or modify any file, the contract, the preregistration or any policy. The folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`.

**Under review:** `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V1.md` (`3f22f4154c4728411a15a05fbd7bce704847461117d63ddf57b510b5fd605d80`). It contains:
- §1: the amendment v5.2 text (Chinese), which replaces v5 §1 item 3;
- §3: the chain design;
- §4: the planned tests;
- §5: the disclosures.

**Context:**
- Amendment v5 (in effect), section "2026-11-10 — 诊断批次：被单条时限截断的 run 的一次性诊断例外（方案 2，v5）" of `aris-handoff/AMENDMENT_REQUEST.md` (`1369983c29b6050d16818a1df79a3a45949e4a64cc7d2778151bddb94097253e`). Its §1 item 3 is the clause being replaced.
- The rerun chain, which passed code review in round 5: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_CODE_ATTEMPT5/RESPONSE_TEXT.md` (`702c8fcd564dff169d6f2e5e812b8293023cfaa721c326ed03f610ff0a8938f3`).
- Its design: `RERUN_CHAIN_DESIGN_V10_1.md` (`09664388ba1b2a1bc07220165377958ce6a3022e83e8246e8aa6ca63a62b7bce`).
- The code these parts refer to is under `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/`, at the bytes reviewed in round 5: amended_state, `prepare_rerun_v1`, and `check_rerun_approval` / `validate_approval` in common v24. The launch check `view_sha256 == ledger_view_sha(policy)` is in the executor and the gate.

**User decision (verbatim, 2026-11-11, early morning local time):** "行，那就同意做这个一次批准覆盖多条重跑，现在开始吧".

It answered Claude's explanation, which said:
- the approval must bind fixed plans, so one approval is still needed after the original readback;
- after that approval, the attempts proceed in order without further approvals;
- the change needs a design and a code review.

**Questions for this round:**
- Does binding the user's consent to the batch spec, the reviewed generator and the gate's per-item checks (design §3.4) preserve the specificity the single approval had?
- Does the amendment text keep every v5 rule except the approval granularity?

Please write one line `REVIEWED_REQUEST_SHA256: <SHA-256 of this request file>` in your reply. List every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
