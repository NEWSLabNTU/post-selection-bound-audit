# Review request: rerun chain design v4 (design review, round 4)

> 中文摘要：重跑链设计第 4 轮复审。第 3 轮（BLOCK，6 项，另有补充 v5.1 的两句措辞）的修改是：
> - 子进程检查改用单调时钟，复核时按 T + 660 s 检查记录；
> - 退出码 5 计入放行次数，最后一次以退出码 5 结束时按现行条文归入 (四)；
> - 调度器状态与 supervisor 分类分开核对；
> - 预留按整条 run 检查，LAUNCH_TERMINAL 保留占用；
> - readback 区分 init 和 open，"传输失败"要有正面证据；
> - 等待者不由显存判断；
> - 补充 v5.1 改正了两句。
>
> 这一步只审设计。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The original diagnostic batch keeps running and is not touched.

**Files** (all under `aris-handoff/`; the folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`)
- Design v4: `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V4.md` (`9f5f5f9a9a46dd526cf17f3aba946cf45ddb661a69ab4d205eeb0ea10d157ed1`). §1.1 maps each round-3 item to its fix.
- Self-check: `…/POST_20261110_FORMAL_CHAIN_V1/SELF_CHECK_RERUN_DESIGN_V4.md` (`e5df31329148650bc996a8b1425d2ef8863d435a731a9f92cfc7c5d29747c8b0`). It adds cases 74–98 and revises earlier ones.
- Your round 3: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_DESIGN_ATTEMPT3/RESPONSE_TEXT.md` (`023d1d94…e717`).
- Amendment: `AMENDMENT_REQUEST.md` (`9acc30ce0500cfb606079f5b63940eff3058237c6b9fbf4e9dd24b547c81aa1c`).
  - §9 was rewritten in place.
  - The first 148,253 bytes are still those of `bc74247a…58bc`, and the file stays CRLF.
  - The round-3 version of §9 is archived as `…/POST_20261110_FORMAL_CHAIN_V1/ADDENDUM_V51_AS_REVIEWED_ROUND3.md` (`04c66200…f5fa`).

**Main changes in v4**
1. **Monotonic child guard** (§6).
   - v17r passes `--admitted-monotonic`, `--supervised-deadline-monotonic` and `--auth-deadline-monotonic`. The last is the expiry converted at the stamp.
   - Before any data, GPU or `training/` access, run-one checks `0 ≤ elapsed ≤ 60` and that both remainders are ≥ T + 600. The wall-clock `check_budget` also stays.
   - Re-acceptance requires `required_s = T + 660`, UTC and monotonic remainders that agree within 1 s, and both remainders ≥ T + 660 (§4.2).
2. **Exit 5** (§6, §4.3).
   - It counts toward `max_admissions` = 5.
   - If the last allowed admission ends with exit 5, the status is `NOT_STARTED_SPAWN_LATE`, which is class (四) under the current text. No (三) treatment is proposed.
   - Accept v15 requires a GPU observation only for exit-3 admissions.
   - Tests: 5×exit 5; the mix 3, 5, 3, 5, 3; then 5, 5 followed by a guard refusal; and 3, 5 followed by a cap-ended run.
3. **Linkage** (§4.3).
   - The scheduler status must be identical in `batch_state`, `batch_result` and `details.scheduler`.
   - The supervisor class is checked against its own mapping table.
   - Zero-admission `NOT_STARTED_DEADLINE` has its own path.
   - Route (二) requires a complete `diagnostics.jsonl`, no truncation marker, and only `failure` rows that agree with the budget failure record.
4. **Reservations** (§3.2).
   - Proof A (no SSH contact) and proof B (verified pre-spawn refusal) are separate states.
   - Run-wide rules apply at init, at open and in runner v24 before SSH. Superseded lower indexes are refused.
   - `LAUNCH_TERMINAL` keeps `LAUNCH_UNKNOWN` occupancy until a readback certifies it.
5. **Readbacks** (§5.2).
   - Separate init and open conditions.
   - Runner v24 records `failure_phase` ∈ {transport, validation, writeback}, and only `transport` makes the next readback eligible.
   - Tests cover a real transport error versus an invalid envelope and a write failure.
6. **Waiters** (§5.3).
   - The job-or-waiter flag is true whenever any other-mainline process is present.
   - Each observed job, as identified by `code/` or `configs/task_<JOB>/` (otherwise `unidentified:<exe>`), needs a job-specific reply record or the user's confirmation, listed in the rerun's approval message.
   - A job that appears at execution without coverage refuses the invocation.
   - The quiet question names waiters.
7. **§9.** Proofs A and B are stated separately, and T_cap + 600 s is compared with [S + I − 300, S + I].

## Please review

1. Do the v4 changes close round-3 items 1–6 and the two §9 sentences?
2. Is the run-one entry check (§6 step 5) correct and sufficient in the monotonic domain?
3. Is the status mapping table (§4.3) complete for the original v14 batch?
4. Are the per-job coverage rule and the job-or-waiter flag (§5.3) an acceptable reading of the R1 field?
5. Anything else that blocks implementation.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
