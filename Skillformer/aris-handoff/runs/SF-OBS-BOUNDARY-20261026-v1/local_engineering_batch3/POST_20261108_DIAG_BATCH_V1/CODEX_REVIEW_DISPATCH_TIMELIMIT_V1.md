# Review request: amendment for time-limit-truncated diagnostic runs (round 1)

> 中文摘要：请复审一条新的修订草案。
> - **起因**：诊断批次的 lraw1001 被单条 6 h 时限截断，停在第 9,600 步，期间没有数值失败。按 §3.4，L 已不可能六条全过。
> - **用户的决定**：选方案 2，即把"时限截断"和"不稳定"分开处理。
> - **修订内容**：
>   - 只认定"有证据的时限截断"；
>   - 以原身份重跑一次，单条 16 h；
>   - 只重跑可能影响选择结果的 run；
>   - 候选里还有未完成的 run 时，暂不作选择。
> - **不变**：§3.4 的门槛和选择规则一条不改。
> - **请检查**：认定条件是否严密、有没有暗中放宽门槛、事后提出修订的可信度、与登记原文是否一致。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only review of a draft amendment. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The diagnostic batch keeps running under its approved rules; nothing has changed on the server.

## What happened

- **lraw1001 (L, raw, seed 1001), admission 2.** Started 2026-11-09T17:38:58Z. Ended 23:39:58Z with exit 2: the run's 6 h budget expired, and the child's stderr ends with `extraction time budget exceeded; child terminated`. The worker was killed, so there is no failure record.
- **Prefix.** The committed prefix runs to update 9,600, with every point finite. Best V0 ADE is 0.4588 at u9600. The curve: 1.609 (1,920), 1.331 (2,880), 0.763 (3,840), 0.461 (6,720), 0.593 (7,680), 0.481 (8,640), 0.459 (9,600).
- **No numerical failure.** All six B runs diverged between updates 7,297 and 10,570; this run did not, up to 9,600.
- **Speed.** About 2.25 s/update on the shared server. Section 3.5 estimated 0.17 s/update. The 6 h cap was the user's maximum ("最多放宽到6小时"), set when a run was expected to take 2.5–4 h.
- **Under the current section 3.4,** the numerical gate requires "跑完 19,200 步", so L can no longer have all six runs pass. The registered text does not say how to treat a run cut by the time cap without a numerical failure.

The facts are in `POST_20261108_DIAG_BATCH_V1/WORK_LOG_V1.md` (`ae16a9c7…19ae7`, last entries) and `OPTIONS_AFTER_LRAW1001_V1.md` (`9fabe81c…edbf`). The options were:
1. change nothing;
2. separate truncation from instability;
3. select on prefix evidence;
4. stop and relaunch.

The user chose option 2, with Claude's suggested 16 h rerun limit.

## The draft

`aris-handoff/AMENDMENT_REQUEST.md` (`db432759c47a5915a0bce9b1991d63a6385d738692d8abdbd04fb3ae082ae0cb`), entry "2026-11-10 — 诊断批次：被单条时限截断的 run 怎么处理（方案 2）", from line 1056 to the end. The registered text it amends is `POST_20261108_DIAG_BATCH_V1/AMENDMENT_ENTRY_20261108_EXCERPT.md` (`eae8654a…f263`), sections 3.3–3.5.

In short:
1. **TIME_LIMIT_TRUNCATED requires all three of the following.**
   - (a) Training started.
   - (b) The end came from the time budget: the bounded_call message, the scheduler's `overdue_terminated`, or a failure record whose error is exactly "training time budget exceeded".
   - (c) No numerical failure: no non-finite-class error in any failure record, a finite prefix, no non-finite failure row in the recorder, and a finite loss history.

   Missing or contradictory evidence means it is not a truncation, and the current rule applies.
2. **Rerun.** Such a run is "not completed (infrastructure: time limit)". It is neither a §3.4 failure nor a stability failure. It is rerun once from scratch with its original identity, keeping `a4_designated` for seed 1001, with a 16 h per-run limit, as a new, separately approved action.
   - The rerun replaces the truncated run for §3.4. The truncated prefix is kept as disclosed diagnostic evidence and never enters selection or U.
   - A second truncation stops the process for the user.
   - Only runs whose outcome can still change the selection are rerun: not when the candidate already has a verified numerical failure, and not Q's runs once all six L runs pass.
3. **Not-started runs.** NOT_STARTED_GPU and NOT_STARTED_DEADLINE runs never trained. They are requeued with their original identity in a new approved action, also with a 16 h limit.
4. **Selection timing.** A candidate with any run still pending is undecided. Q is not chosen while L is undecided, because §3.4 prefers L when both pass. Once every run has a definite outcome, §3.4 applies unchanged.
5. **Current batch.** It continues under its 6 h rule. Accept v14's `verified.selection`, which counts a truncation as a failure, is a reference only.

**Unchanged:**
- every §3.4 gate (19,200 updates, all finite, zero zeroing or fallback, learning gate, all seeds and both arms);
- the L preference and the stop-if-neither-passes rule;
- the wording limits;
- §3.3's "硬失败就结束该条，不重跑" for numerical failures;
- the B results, the contract, the preregistration and the B access rules.

## Please review

1. **The evidence rule.**
   - Are (a)–(c) tight enough that a run with any numerical trouble can never be relabelled as a truncation?
   - Is any evidence source missing or unreliable? For example, a record cut mid-write, or the recorder's buffered step rows lost at the kill.
2. **No hidden relaxation.** Does any part change a pass/fail criterion, the selection rule or the scope of section 3.4, directly or in effect? This includes the "rerun only what can change the selection" clause and the "undecided" state.
3. **Post-hoc concerns.** The amendment was drafted after seeing lraw1001's partial curve. Is limiting it to infrastructure handling enough to keep the screen's credibility? What must the disclosure contain?
4. **Consistency.** Does it conflict with the registered diagnostic text, the preregistration's retry rule ("1, infrastructure failures only (OOM, disconnect), never because of results"), the delegated readback (`POST_20261109_STEP2_PREP_V1/USER_DELEGATION_READBACK_V1.md`), or `compute_u_v2.py` (`539258d9…0cde`, which requires a selected candidate)?
5. **The 16 h limit.** Is it adequate, given the observed 1.2–12 s/update?
6. Anything else blocking.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
