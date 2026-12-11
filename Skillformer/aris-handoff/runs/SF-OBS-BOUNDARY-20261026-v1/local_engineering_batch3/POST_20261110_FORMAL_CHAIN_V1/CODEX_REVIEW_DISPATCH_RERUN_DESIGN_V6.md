# Review request: rerun chain design v6 (design review, round 6)

> 中文摘要：重跑链设计第 6 轮复审。第 5 轮（BLOCK，3 项）的修改是：
> - 退出码 5 的验收改为由记录量重算，不再要求跨时钟的先后顺序，`gpu_checks` 目录是否存在由 supervisor 正面记载；
> - "传输失败"必须有指向固定主机端口的正面诊断，超时不得有冲突的 stderr；
> - 用户的窗口确认改为"除已列出、已有回复的作业外，没有作业使用 GPU"，并完整替换 v23 的共存分支。
>
> 这一步只审设计。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The original diagnostic batch keeps running and is not touched.

**Files** (all under `aris-handoff/`; the folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`)
- Design v6: `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V6.md` (`7bb1c8ecc242ce03bc3a1e1a5f8787546ab5f8affbd0cf0db6db7f3d8827fbc2`). §1.00 maps each round-5 item to its fix.
- Self-check: `…/POST_20261110_FORMAL_CHAIN_V1/SELF_CHECK_RERUN_DESIGN_V6.md` (`888fe1f9f382a01093e251ad09fc8262c2f9e232cb038db9b71a7f9b432de3f5`). It adds cases 125–138.
- Your round 5: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_DESIGN_ATTEMPT5/RESPONSE_TEXT.md` (`e38c394c…90c3`).
- Amendment: `AMENDMENT_REQUEST.md`, unchanged since round 4 (`9acc30ce0500cfb606079f5b63940eff3058237c6b9fbf4e9dd24b547c81aa1c`).

**Main changes in v6**
1. **Exit-5 acceptance** (§6, §4.3, §7).
   - The record carries `admitted_monotonic`, `now_monotonic`, both monotonic deadlines, `auth_expires_at` and `now_utc`. The recorded inputs must equal the admission row's values.
   - The four check values are recomputed and must agree within 1 s. `failed_checks` must equal the set of failing checks.
   - There is no requirement relating `now_utc` to `started_at_utc`. Case 74 is carried through acceptance and the next admission.
   - Supervisor v15 attests `gpu_checks_dir_present[m]` by `lstat`.
2. **Transport** (§5.2).
   - `transport_connect` requires at least one positive diagnostic: `ssh: connect to host 10.4.42.243 port 22: <connect failure>`, or exactly `Connection timed out during banner exchange`.
   - `kex_exchange_identification` and close/reset lines only corroborate.
   - `transport_timeout` requires the helper's timeout as its only error, with empty stderr and stdout.
   - The predecessor's phase is re-derived from its raw record at init, open and runner.
   - New refusal tests: empty-stderr 255, and a traceback followed by a timeout.
3. **Coexistence** (§5.3).
   - The window question now asks the user to confirm that only the listed, reply-backed jobs may perform GPU work in the window, including jobs that started but are still preparing, with no new preflight or launch and no waiter.
   - Fixed contradicting-evidence patterns on unlisted jobs refuse.
   - v24 replaces v23's `GPU_QUIET ⇒ RUNNING`, the single-reply check and the generic validator for `diag_rerun`, so R1 true with RUNNING false is valid.
   - Tests include a listed job that finished, and an unlisted pre-GPU job.

## Please review

1. Do the v6 changes close round-5 items 1–3?
2. Anything else that blocks implementation.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
