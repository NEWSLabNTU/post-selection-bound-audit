# Review request: rerun chain design v9 (design review, round 9)

> 中文摘要：重跑链设计第 9 轮复审。第 8 轮的 2 项修改：
> - 补回终态收尾的时限检查（单调时钟）；
> - 新增"所有验证用到的时间量都必须绑定到已认证来源"的总规则，适用于全部验证分支。
>
> 本轮请复审一次列出全部剩余的阻断项。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy.

**Files** (all under `aris-handoff/`; the folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`)
- Design v9: `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V9.md` (`4013dfc7e57d7a4aea512a8f81c985f983f0c059fdf6b50962de7fde92640ba6`). §1.00000 maps the round-8 items to their fixes.
- Your round 8: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_DESIGN_ATTEMPT8/RESPONSE_TEXT.md` (`12b1108c…adcd4`).
- Amendment: `AMENDMENT_REQUEST.md`, unchanged since round 8 (`1369983c29b6050d16818a1df79a3a45949e4a64cc7d2778151bddb94097253e`).

**Main changes in v9**
1. **Terminal finalization bound** (§7).
   - Supervisor v15 writes `server_started_monotonic` and `terminal_finished_monotonic` into the result body, under the terminal SHA.
   - Accept v15 requires `origin ≤ server_started_monotonic ≤ child_started_monotonic ≤ child_finished_monotonic ≤ terminal_finished_monotonic ≤ origin + remote_hard`, plus the child duration limit.
   - Negative tests: a late terminal after a valid child interval, and a terminal finish before the child finish.
2. **Operand binding, as a general rule** (§4.0). Every time operand used by any verifier must equal its authenticated source. This covers the guard record, the exit-5 receipt, the clock-stop record, the §2.C margin and end window, and the interval check.
   - `D_mono` must equal `origin + timeouts.inner`.
   - Every `D_utc` must equal the single `supervised_deadline_utc`, which lies in the receipt interval.
   - The expiry must equal the policy value, and `A_mono` is derived from the stamp.
   - Stamps must equal those of the admission row, and `T` must equal 57,600.
   - The scheduler-status agreement check runs before the clock-stop branch.
   - Negative case: correct arithmetic over a substituted deadline.

## Please review

1. Do the v9 changes close round-8 items 1–2?
2. **Please list every remaining blocking issue in this one pass**, including any you would otherwise raise in a later round, so that they can all be fixed together.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
