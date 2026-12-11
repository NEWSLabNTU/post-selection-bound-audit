# Review request: rerun chain design v5 (design review, round 5)

> 中文摘要：重跑链设计第 5 轮复审。第 4 轮（BLOCK，7 项）的修改是：
> - launch 改为只绑定"台账视图"的 SHA；
> - 退出码 5 的记录写明失败的检查和四个实测值，入口规则明确要求墙钟余量；
> - 原批次对照表补上漏掉的组合；
> - 预留的 init、open、执行分阶段规定；
> - readback 执行器检查开放之后的状态；
> - "传输失败"只认连接失败的固定文本或本地超时；
> - 共存验证换成 v24 的新规则。
>
> 补充 v5.1 本轮未改。这一步只审设计。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The original diagnostic batch keeps running and is not touched.

**Files** (all under `aris-handoff/`; the folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`)
- Design v5: `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V5.md` (`f4fa2f5b8e4f100486f925a0494af4637ef73821b8c8967a122dcf2ce4ac49c2`). §1.0 maps each round-4 item to its fix.
- Self-check: `…/POST_20261110_FORMAL_CHAIN_V1/SELF_CHECK_RERUN_DESIGN_V5.md` (`07ba9edbf525039e84180b00e803217744b0ef208774aed1f3aca1c4278e1643`). It adds cases 99–124 and revises earlier ones.
- Your round 4: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_DESIGN_ATTEMPT4/RESPONSE_TEXT.md` (`a156d53a…00de2`).
- Amendment: `AMENDMENT_REQUEST.md`, unchanged since round 4 (`9acc30ce0500cfb606079f5b63940eff3058237c6b9fbf4e9dd24b547c81aa1c`).

**Main changes in v5**
1. **Ledger view** (§3.1).
   - The manifest pins `amended_state`'s output together with the SHA of `ledger_view(policy)`. The view covers only the original task and readback entries and the `a4_dr_<run>` entries.
   - The executor recomputes the output at precheck and requires the same output and the same view SHA.
   - At open and in the runner, the view is recomputed with the action's own entry removed.
   - The upload and clock entries are outside the view and are validated directly.
   - Test: upload → clock → launch on a policy copy.
2. **Exit 5** (§6).
   - Four named checks: `elapsed`, `supervised`, `auth_monotonic`, and `auth_wall` (T + 600 against the current wall-clock expiry).
   - The record lists `failed_checks` and all values.
   - At acceptance, `failed_checks` must be non-empty and equal to the set of checks whose values fail.
3. **Original mapping** (§4.3).
   - `COMPLETE` is allowed with `CHILD_FAILED` and `TERMINATED_AT_BATCH_DEADLINE`, then evaluated in v5's order.
   - Zero admission: the certified class, empty admissions and empty `files`, `gpu_evidence` and `child_logs` maps.
   - Route (二) accepts a zero-byte `diagnostics.jsonl`.
4. **Reservations** (§3.2, rule 3 by phase).
   - Init: the exact next index, absent from the policy.
   - Open: the highest index, `LOCKED_NOT_STARTED`.
   - Runner: the highest index, `OPEN_ONCE` with the exact approval, then one exclusive record claim.
5. **Readback runner** (§5.2): checks the post-open state and re-validates the approval. Walk tests for `_r1` and `_r2`.
6. **Transport proof** (§5.2).
   - `transport_connect`: exit 255, zero stdout bytes, empty helper errors, and only fixed OpenSSH connection-failure messages on stderr.
   - `transport_timeout`: the helper's own timeout, with zero stdout bytes.
   - Everything else is `other`, leading to `REPORT_USER`. This includes a remote exit with stderr after connecting.
7. **Coexistence** (§5.3).
   - `coexistence_evidence_v2` replaces v23's single-decision validator.
   - A GPU-holding other-mainline process needs a job key with a reply record listed in the approval.
   - A non-GPU process is covered only by the window confirmation, which must name waiters, never by label.
   - R1 records the user's window confirmation and is true exactly when the approval lists a GPU job with a reply record.
   - The v4 text conflict is resolved: GPU sharing always needs a reply.

## Please review

1. Do the v5 changes close round-4 items 1–7?
2. Is the ledger view (§3.1) the right boundary? Are the expected prerequisite entries correctly excluded?
3. Is the transport classification (§5.2) positive enough, and are the fixed messages appropriate?
4. Is `coexistence_evidence_v2` (§5.3), together with the window-level R1, sound?
5. Anything else that blocks implementation.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
