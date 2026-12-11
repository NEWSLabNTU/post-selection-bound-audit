# Review request: rerun chain design v7 (design review, round 7)

> 中文摘要：重跑链设计第 7 轮复审。第 6 轮（BLOCK，2 项）的修改是：
> - 放行前核对两种时钟，不一致就不启动子进程，停止放行并报告用户，额外尝试按已用计；
> - 额外尝试的结束区间按单调时钟的时长计算；
> - 对所有另一主线进程检查"等待者"迹象，"使用 GPU 的迹象"另外要求必须是已列出、有回复的作业。
>
> 补充 v5.1 第 3 项追加了两句。这一步只审设计。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The original diagnostic batch keeps running and is not touched.

**Files** (all under `aris-handoff/`; the folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`)
- Design v7: `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V7.md` (`833d7cbe1c407ad7e877ae67252aec142d28c64cb1b4e9d2cfb0eed69ea4cf88`). §1.000 maps the two round-6 items to their fixes.
- Self-check: `…/POST_20261110_FORMAL_CHAIN_V1/SELF_CHECK_RERUN_DESIGN_V7.md` (`b26e2340d95d6d75853fabbcb2e092bd007ca24d36799a3f2d8d8c603e94b7c1`). It revises case 125 and adds cases 139–147.
- Your round 6: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_DESIGN_ATTEMPT6/RESPONSE_TEXT.md` (`4e15f811…f189`).
- Amendment: `AMENDMENT_REQUEST.md` (`7e8b9d1c786b2e55259b8d8d73c10295a87e88f8af79ea6aeaf8256fdb29257f`).
  - Two sentences were added to §9 item 3, from line 1297.
  - The first 148,253 bytes are unchanged, and the file stays CRLF.
  - The previous §9 is archived as `…/POST_20261110_FORMAL_CHAIN_V1/ADDENDUM_V51_AS_REVIEWED_ROUND6.md` (`e1296ff1…26ff`).

**Main changes in v7**
1. **Clock consistency** (§6 step 2a, §4.2, §3.2, §7).
   - Before spawning, v17r requires `|(D_utc − t_s.utc) − (D_mono − t_s.mono)| ≤ 1 s`.
   - On failure it does not spawn, stops admitting, and records `CLOCK_INCONSISTENT_NOT_SPAWNED` with the sample. That status is not a §2 class: it gives `REPORT_USER`, and the entry still counts as R's extra attempt, so the ledger is preserved.
   - v17r records `finished_monotonic`. The rerun's §2.C end window is `finished_monotonic − started_monotonic ∈ [T, T + 600]`.
   - Tests: a transient child-only step, a persistent step before the next admission, and a step during training.
2. **Waiters** (§5.3). Three ordered checks over every other-mainline process:
   - waiter evidence (a script basename containing `launch`, `queue` or `wait`) refuses for listed, unlisted and keyless processes;
   - GPU-work evidence (GPU memory, a training or job entry, a CUDA setting) must belong to a listed, reply-backed job;
   - only the rest is covered by the window confirmation.
   - New refusal cases: `wait.py` under listed CL107, and a keyless waiter.

## Please review

1. Do the v7 changes close round-6 items 1–2, and are the two §9 sentences acceptable?
2. Anything else that blocks implementation.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
