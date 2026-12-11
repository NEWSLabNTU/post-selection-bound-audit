# Review request: rerun chain design v10 (design review, round 10)

> 中文摘要：重跑链设计第 10 轮复审。第 9 轮一次列出的 5 项全部修改：
> - D_utc 由 launch 收据中成对的取样推出；
> - T 按原尝试和额外尝试分别绑定；
> - launch 回执丢失时，从返回的收据认证；
> - 统一 attempt_id 的推导；
> - 只读监控写进用户批准。
>
> 这一步只审设计。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy.

**Files** (all under `aris-handoff/`; the folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`)
- Design v10: `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V10.md` (`5a1d1de3e4343487c6ff9b4e1217aaf67adc1cc94fab0134cd1da740525a9436`). §1.000000 maps the five round-9 items to their fixes.
- Your round 9: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_DESIGN_ATTEMPT9/RESPONSE_TEXT.md` (`62c19e7c…31cd`).
- Amendment: `AMENDMENT_REQUEST.md`, unchanged since round 8 (`1369983c29b6050d16818a1df79a3a45949e4a64cc7d2778151bddb94097253e`).

**Main changes in v10**
1. **`D_utc` anchor** (§4.0, §6).
   - Remote v16 writes `launch_clock_pair = {utc, monotonic}`, read back to back at launch, into `launch.json` under the launch SHA.
   - `D_utc = pair.utc + (origin + timeouts.inner − pair.monotonic)`. The supervisor passes it to v17r as `--supervised-deadline-utc`, and v17r derives neither deadline itself.
   - Test: a step between launch sampling and scheduler start gives a clock stop at the first admission.
   - The original batch keeps the receipt interval.
2. **`T`** (§4.0). It equals the authenticated request's `limits.seconds`: 21,600 for original attempts and 57,600 for extra attempts. Both are tested through one classifier entry.
3. **Lost launch acknowledgement** (§4.1).
   - Without a policy `launch_sha256`, accept v15 authenticates the returned `launch.json` against the locked target, root, marker, plan SHA, file pins, limits, timeouts, bundle pins and GPU cap.
   - The accepted readback then binds that SHA, and gate v24 writes it to the target at reconciliation.
   - Test: a lost acknowledgement followed by a valid terminal.
4. **`rerun_identity(run_id, k)`** (§2.1).
   - `attempt_id = a4_dr_k<k>_<R>`, with the spec row's `run_id`, request, policy and output paths derived from it.
   - The preparer, gate, v17r (byte-identical copy, tested) and accept v15 share it.
   - `_k2` and `_k3` are tested through v17r's own `run_scope`.
5. **Monitor in the approval** (§5.1, §5.2).
   - The approval names a fixed command: one SSH `cat` of exactly `state.json` and `batch/batch_state.json` in the task root, 60 s, at most 1 MiB, no writes, at most one call every 30 minutes.
   - The remote calls per invocation are enumerated, and a sequence test counts every remote call.

## Please review

1. Do the v10 changes close round-9 items 1–5?
2. Please again list every remaining blocking issue in this one pass.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
