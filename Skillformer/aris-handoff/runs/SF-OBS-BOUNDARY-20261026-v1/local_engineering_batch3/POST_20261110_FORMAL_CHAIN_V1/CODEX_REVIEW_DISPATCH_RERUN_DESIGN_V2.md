# Review request: rerun chain design v2 (design review, round 2)

> 中文摘要：重跑链设计第 2 轮复审。第 1 轮（BLOCK，5 项）的修改是：
> - 每个动作只重跑一条 run；
> - 入口名由 run_id 唯一确定，用作"最多一次"的台账；
> - 重跑 profile 写死在代码里，复用原 bundle；
> - 写明证据契约；
> - 每次重跑都需要用户的新批准；
> - 放行门槛改为 T + 660 s，并在修订条目末尾追加了窄补充 v5.1。
>
> 这一步只审设计。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The original diagnostic batch keeps running and is not touched.

**Files** (all under `aris-handoff/`; the folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`)
- Design v2: `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V2.md` (`f2777f6e0a1dacfd397472fb2e448b8d7ef8fe80e06bdec20fb2aee6ab000617`). §1 maps each of your round-1 items to its fix.
- Self-check: `…/POST_20261110_FORMAL_CHAIN_V1/SELF_CHECK_RERUN_DESIGN_V2.md` (`86fc886568427683ad0ab58d90b071053abb4429d90753af121d7dce86107520`). It contains 38 adversarial cases and the residual risks.
- Your round 1: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_DESIGN_ATTEMPT1/RESPONSE_TEXT.md` (`d9adb4d6…8f39`).
- Amendment: `AMENDMENT_REQUEST.md` (`8839fff9a8ee0c25eefb0ab834c23398951d737f3bbab88cbf4be889bbec87b0`).
  - Addendum v5.1 was appended as §9 of the last entry, from line 1281.
  - The bytes before it are unchanged from `bc74247a…58bc`; the file is CRLF.
  - The addendum records the scheduler differences that §3.3 did not list. It is an operational decision made under the user's 10:15 instruction, and it changes none of the §2/§4 rules.
- Current chain sources: `…/POST_20261108_DIAG_BATCH_V1/`.

**Main decisions in v2**
1. **One L/Q run per action.**
   - `amended_state_v1` recomputes the next step from all accepted readbacks before each action.
   - A multi-run wave was rejected, because the runs it never admitted would count as exhausted under amendment §3.1.
2. **The ledger is the entry name.**
   - The entry name is `a4_dr_<run_id>`, and the remote root is derived from it.
   - The existing one-shot check therefore enforces one extra attempt per (original batch, run ID).
   - An accounting check over all `a4_dr_*` entries prevents hidden attempts.
3. **Reuse of the original bundle `a4_diagb_bundle_1109`.**
   - Stage v17r travels as a task control file.
   - So each request differs from its original in exactly `limits.seconds`, `attempt_id` and `output_dir`, and the policy in its limits, request SHA and expiry.
4. **Evidence.**
   - The classifier re-runs the reviewed acceptor over the saved wire, so every operand comes from bytes bound to the terminal envelope.
   - For the original batch, D is bounded by the launch receipt: [S + I − 300, S + I], and §2.C uses the lower bound.
   - The rerun state also records `supervised_deadline_utc` and the guard values.
5. **Approval.**
   - `RERUN_APPROVAL.json` holds the request and the user's reply verbatim. It is bound to the launch and readback plan SHAs and to a per-action review PASS.
   - Coexistence rests on the 11-09 bottom line, with the observed process list attached.
6. **Guard and window.**
   - The guard is T + 660 s against both D and the authorization expiry.
   - The GPU-wait allowance W is 24 h by default, never below 4 h.
   - Launch happens only when the probe sees 10,240 MiB free.

## Please review

1. Do the v2 changes close round-1 items 1–5 and the three carry-forward checks?
2. Is the evidence contract (§4) complete and sound for both readbacks? In particular, check the D bounds from the launch receipt and the final-admission linkage.
3. Is addendum v5.1 an acceptable reconciliation of the v17r differences with amendment §3.3?
4. Treatment of non-terminal outcomes (§4.4):
   - Is treating them as `UNRESOLVED_ACTION`, with the extra attempt used, consistent with the amendment?
   - Is allowing up to three readbacks under one approval sound?
5. Anything else in the self-check's residual risks that should block.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
