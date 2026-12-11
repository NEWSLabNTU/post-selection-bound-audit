# Review request: time-limit amendment v4 (round 4)

> 中文摘要：第 3 轮剩下的 2 项阻断和 2 处措辞，已在 v4 中修改。
> - **跑满 H**：用全部进度证据，把每次尝试分为"H 已达到 / 可证明未完成 / 无法确定"三种，只有"可证明未完成"能获得额外尝试。
> - **判定顺序**：明确分为四支，"H 已达到"是其中独立的一支：不重跑，按 completion 收据和两道门判定。
> - **记录一致性**：适用于所有截止路径；只要两份记录都在，必须完全一致，进度证据也不得互相矛盾。
> - **尾段措辞**：与 D3 一致。
> - **"没有 training/ 目录"**：必须由 readback 正面记载；对原批次不可用。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The diagnostic batch still runs unchanged.

**Prior round.** Your round-3 reply is at `POST_20261108_DIAG_BATCH_V1/CODEX_REVIEW_TIMELIMIT_ATTEMPT3/RESPONSE_TEXT.md` (`fb36c89d…11f3`). v3 is archived byte-exact as `TIMELIMIT_AMENDMENT_DRAFT_V3.md` (`70c8600b…364f`). The v1 and v2 archives are unchanged.

**The draft.** `aris-handoff/AMENDMENT_REQUEST.md` (`f4d238b9ce684fddc2a24d822f1af439bafb3c455d2ce78af08967138b710ff6`), entry "…一次性诊断例外（方案 2，v4）", from line 1056 to the end. Nothing before line 1056 changed. Compared with v3:
- §2 is rewritten.
- §4 1 now defines "pass" and "definitive failure" through the decision branches.
- The status lines record round 3.
- All other text is v3's.

**Self-check.** `POST_20261108_DIAG_BATCH_V1/SELF_CHECK_TIMELIMIT_V4.md` (`ceaf17fa…7145`): general rules and case tables, including the cases you asked for.

## How round 3 is closed

1. **Three-way progress and the full-H branch (§2, progress evidence and decision order).**
   - **Code facts.**
     - Trainer v6 completes an update, then buffers its step row (lines 615–622).
     - Diagnostic, anomaly and validation rows are written immediately.
     - The curve point is committed after the V0 evaluation.
     - Step rows are drained in whole chunks of 50 (recorder v1, lines 63 and 94–100).
   - **H reached:** any authenticated evidence that update 19,200 completed. This covers a row of any kind at 19,200, the 19,200 curve point, a record with last 19,200 or a phase from finalization onward, or a completion receipt.
   - **H provably unfinished:** either
     - (i) a corroborated budget record in phase training with last < 19,200; or
     - (ii) a `steps.jsonl` with complete lines, no `TRUNCATED.json`, and a last row N_s ≤ 19,150, so completed ≤ N_s + 49 < 19,200.

     In addition, there must be no H-reached evidence at all.
   - **Unknown:** everything else (a partial last line, a truncation marker, or N_s in (19,150, 19,200)). It goes to (四).
   - **Decision order:**
     1. a D failure gives a definitive failure;
     2. if H was reached, there is no retry: the attempt passes only with a completion receipt and both gates, and otherwise it is a definitive failure;
     3. the exception classes;
     4. class (四).

     Only "provably unfinished" can reach (一).
   - **The case you named:** a cut during the final V0 evaluation leaves the 19,200 step row, because that row completes a chunk and is drained before the evaluation starts. That attempt is H reached: no retry, and a definitive failure without a completion receipt.
2. **Agreement on every cutoff route (§2 G).**
   - Whenever a failure record and a recorder failure row both exist, they must agree on error, phase and `last_completed_update`, whichever evidence proved the cutoff.
   - Progress evidence must not contradict the record; for example, no row may sit above the record's last update.
   - Any disagreement goes to (四). G is required for (一) and (二).
   - The self-check includes your case: a valid bounded-call marker with the record at 9,600 and the row at 9,550 goes to (四).

**Wording.**
- **§2 E:** a returned partial rescale line is already a D3 failure. Only an event that left no durable bytes is unknown.
- **§2 (二):** directory absence counts only with an explicit attestation in the accepted readback. Supervisor v14 gives none, so that route is unavailable for the original batch.
- **N_c:** the maximum over committed points, step rows and diagnostic or anomaly rows.

## Please review

1. Are the two round-3 items and the two wording points closed? Does v4 introduce a new problem?
2. Anything else blocking.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
