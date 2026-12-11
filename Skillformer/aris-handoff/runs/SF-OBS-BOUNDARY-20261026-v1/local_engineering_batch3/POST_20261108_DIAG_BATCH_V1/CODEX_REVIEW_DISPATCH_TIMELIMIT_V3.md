# Review request: time-limit amendment v3 (round 3)

> 中文摘要：第 2 轮剩下的 3 项阻断已在 v3 中修改。
> - **训练前截断：** 必须有正面证据。依据二选一：没有 `training/` 目录；或者第 0 步行没有写出，且没有截断标记。只有第 0 步行、却没有任何更新证据的情况，归入"不通过"。
> - **判定顺序与"未完成 H"：** 先查确定失败。记录器的 failure 行只在印证预算报错时才允许出现。必须证明尝试没有跑完 H；在 finalization 阶段才被截断的尝试，按门槛正常判定，不再给额外尝试。
> - **"用尽"贯穿到选择：** 每次尝试都用它自己的 readback 和它获批的时限来认定。选择表里写明"停下"一行；L 停下或待定时，不选 Q。
> - **未观测尾段：** 写明了具体后果，批准时需要知情。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The diagnostic batch still runs unchanged.

**Prior rounds.**
- Round-2 reply: `POST_20261108_DIAG_BATCH_V1/CODEX_REVIEW_TIMELIMIT_ATTEMPT2/RESPONSE_TEXT.md` (`79f50ece…ff00`).
- v2 entry archived byte-exact: `TIMELIMIT_AMENDMENT_DRAFT_V2.md` (`aa08b061…6b6b`).
- v1 archive: `TIMELIMIT_AMENDMENT_DRAFT_V1.md`.

**The draft.** `aris-handoff/AMENDMENT_REQUEST.md` (`41e1ef7459905c8c4fd60976e0e53096fecc37b8c376b3cfa20188ad901756bd`), entry "…一次性诊断例外（方案 2，v3）", from line 1056 to the end. Nothing before line 1056 changed. Sections 一 and 五 to 八 are v2's text, except for two edits:
- §5 2 lists the handoff's outputs, including "停下（用尽）";
- §8 4 adds exhaustion and reports N_c and the tail separately.

Sections 二, 三 and 四 are rewritten.

**Self-check.** `POST_20261108_DIAG_BATCH_V1/SELF_CHECK_TIMELIMIT_V3.md` (`45933e23…f025`). It states one general rule per item and gives case tables with v3's outcome for each case.

## How the round-2 items are closed

1. **Affirmative evidence before training (§2 (二)).** "Before training" now requires D clear, A and C, and one positive proof that the training loop never began. Either:
   - there is no `training/` directory (run v15 loads data before creating it, the recorder and the trainer call; lines 228, 276, 291); or
   - `diagnostics.jsonl` exists, there is no `TRUNCATED.json`, there is no step-0 row (trainer v6 writes and flushes that row before entering the loop; a skipped write leaves `TRUNCATED.json`), and there are no step rows and no prefix.

   A step-0 row with no update evidence goes to (四).
2. **C and D agree; unfinished H; failures first (§2 order, D, C, F).**
   - **Order:** D is checked first.
   - **D1:** any record error, or any recorder failure-row error, other than exactly "training time budget exceeded".
   - **D2:** a non-finite V0 or the alarm within committed points.
   - **D3:** any byte in the rescale log, including a partial line.
   - **D4:** a non-finite loss in a written step row.
   - **D5:** a completed H (a committed update-19,200 point, or a completion receipt). It is judged by the §3.4 gates and is never given another attempt.
   - **C:** accepts a recorder failure row only when it corroborates the budget record on error, phase and last_completed_update. The record's phase must fit the class: training for (一); setup, flops_measurement or step0_evaluation for (二). A budget row without a record goes to (四).
   - **F (new):** no committed update-19,200 point, and the record (if any) has phase training with last_completed_update < 19,200.
3. **Exhaustion to the end (§2 evidence scope, §3 1, §4).**
   - Every attempt is classified on its own authenticated readback with its own approved cap T: 21,600 s for the original attempt, 57,600 s for an additional one.
   - An additional attempt that again falls in (一) to (三) is exhausted.
   - Candidate precedence is out, then stop, then pass, then pending.
   - The selection table makes "stop" an explicit row. Q is never selected while L is stopped or pending.
   - Waiting ends, because each run gets one extra attempt and every attempt resolves to pass, definitive failure or exhausted.
   - The handoff (§5 2) outputs select L, select Q, wait, stop under §3.4, or stop for exhaustion.

**Unobserved tail (§2 E).**
- The draft states the consequence plainly: the original attempt may have failed numerically in the tail, including an interrupted and unwritten rescale event, and the replacement may still pass.
- The same seed and data order constrain the rerun but do not prove that a hidden failure would recur.
- fsync protects only completed rescale writes.
- N_c is the last verified progress point, with the tail estimate reported separately.

## Please review

1. Are the three round-2 items closed? Does v3 introduce a new problem?
2. Is §2 E now clear enough for informed approval?

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
