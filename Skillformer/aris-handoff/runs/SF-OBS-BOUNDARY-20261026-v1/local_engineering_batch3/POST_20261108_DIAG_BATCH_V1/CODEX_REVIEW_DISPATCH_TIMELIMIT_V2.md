# Review request: time-limit amendment v2 (round 2)

> 中文摘要：第 1 轮的 4 项阻断和披露要求，在 v2 中都已处理。
> - **认定**：必须绑定到具体的 run 和放行，证明确实发生过参数更新，并用时间比较证明截止原因是单条上限；已核实部分与未观测的尾段分开报告，并明确写出接受尾段的理由。
> - **确定失败优先**：溢出回退、退化警报等都算确定失败，一律优先；选择按 L 优先、Q 只在 L 出局后才选、都出局就停止。
> - **一次性诊断例外**：不改动预注册的重试规则；要批准本条，每个新动作也要单独批准；顺序和允许改动的范围现在就固定。
> - **U 的衔接**：原 readback 作为基线保留；由单独复审的交接工具产出修订后的选择，U 只从这里计算。
> - **披露**：已补全。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The diagnostic batch still runs unchanged under its approved rules.

**Prior round.** Your round-1 reply is archived verbatim at `POST_20261108_DIAG_BATCH_V1/CODEX_REVIEW_TIMELIMIT_ATTEMPT1/RESPONSE_TEXT.md` (`16c3c5e6…23fc`). The v1 entry is archived byte-exact at `TIMELIMIT_AMENDMENT_DRAFT_V1.md` (`efdcf5cd…e7b2`).

**The draft.** `aris-handoff/AMENDMENT_REQUEST.md` (`8b84bc803c1990a8865359d0909ffdcda543202762a42d42b9b0eefff109f79e`), entry "2026-11-10 — 诊断批次：被单条时限截断的 run 的一次性诊断例外（方案 2，v2）", from line 1056 to the end. Nothing before line 1056 changed.

**Self-check.** `POST_20261108_DIAG_BATCH_V1/SELF_CHECK_TIMELIMIT_V2.md` (`6e434bac…3c97`). Each blocking item is restated there as one general rule, followed by an adversarial case table that gives v2's outcome and the clause for every case.

## How each round-1 item is closed

1. **Cause and numerical state (§2 (一) A–E).** All five are required.
   - A: the evidence is bound to the run's last admission and matches the supervisor's pins.
   - B: an actual update happened. A step row with update ≥ 1, or a committed validation point, counts; a step-0 row alone does not.
   - C: T_cap (admission start + `limits.seconds`) is at least 600 s earlier than both the authorization expiry and the supervised deadline. The admission end lies in [T_cap, T_cap + 600 s]. The terminal evidence is one of the exact budget message, `overdue_terminated`, or a record error that is exactly "training time budget exceeded".
   - D: no verified §3.4 failure up to the certified point.
   - E: the last certified update N_c is reported apart from the unobserved tail. The tail is accepted explicitly, with its reason (the rerun repeats the same seed and data order, but is not bitwise on GPU), and per-run reporting is required.
   - A cap hit before any update counts as "truncated before training" (§2 (二)) and is treated like not-started. Any other cutoff, or missing or contradictory evidence, falls back to the current rule (§2 (四)).
   - lraw1001's eligibility stays open until the readback evidence exists.
2. **Definitive failures first (§2 D, §4).**
   - Definitive failures are: a non-budget record error, any rescale event (the log is fsynced per event), the alarm within the committed points, and a completed run that fails the learning gate.
   - A definitive failure takes the candidate out immediately and cancels its pending attempts. Skipped runs keep their actual statuses.
   - Selection: L once L has six verified passes; Q only when Q passes and L is out; stop when both are out; otherwise wait.
   - A second truncation, or a second non-start, is "exhausted" and stops the process for the user.
3. **Exception and approval boundary (§1, §3).**
   - The entry is a one-time exception for `a4_diagb_task_1109` only. The preregistered retry rule and the original "not the registered retry" sentence are unchanged.
   - It needs the user's approval of the amendment, then a separate plan, review and approval for each new action. It is outside both delegations.
   - The rule is the same for L and Q, both heads and every seed.
   - Fixed before any new result exists:
     - the order (lraw → lout → qraw → qout, seeds ascending, with only the mechanical skips of §4);
     - the allowed changes (time limit 57,600 s, windows, new paths). Everything else stays identical, including the stage v17 closure, apart from a reviewed subset/limit variant.
4. **U and the budget (§5).**
   - The original readback is the baseline, and its `verified.selection` is kept as the 6 h outcome.
   - A separately reviewed handoff binds each run's accepted attempt and applies §4. On a selection it supplies the two selected seed-1001 attempts and their curve pins.
   - A new U tool keeps `U_RULE_VERBATIM` unchanged and computes from the handoff only, and only after a selection.
   - `compute_u_v2` run on the original readback is a reference record, not an approval source.
   - The budget estimator uses the same handoff and the accepted timing.

**Disclosure (§8).**
- Both outcomes, and whether the selected candidate changed.
- What was visible at proposal: the lraw1001 prefix values, sanity round 3 (`s1109t0049`: lraw1001 200-step COMPLETE; qout1001 UNKNOWN at about update 100 under 3,600 s), and the six B failure updates. What was visible at approval is to be recorded at that time.
- Per-run status, N_c, the estimated tail and GPU time.
- The wording "在修订后的完成处理下满足原定门槛".

**Timing (§6).** 16 h is a cap with no completion guarantee (3.0 s/update allowance; about 12 h at 2.25; about 64 h at a sustained 12). Every new action's authorization and quiet window covers its whole allowance plus closeout. Anything beyond 2026-11-12T10:15Z needs the user's renewed confirmation.

## Please review

1. Are the four round-1 items closed? Does v2 introduce a new problem?
2. Is the unobserved-tail acceptance (§2 E) stated clearly enough for the user to approve knowingly?
3. Does any clause still relax a §3.4 criterion or the selection rule, directly or in effect?

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
