# Codex same-family provisional rereview — A4 timeout-origin V2

Verdict: **PASS**, 0 blocking, local V2 fix only.  This does not replace Claude
cross-family review and does not authorize A4.

Reviewer: `/root/a4_exec_review`, OpenAI Codex GPT-6 family; continuation of
the first review session, not a fresh rereview; requested GPT-6-Astra / ultra,
exact served model/effort not independently exposed.  Classification:
same-family provisional.

The reviewer confirmed that `a4_remote_stage_v2.run()` starts the whole-task
clock at entry and uses `started + limits.seconds`; authentication consuming
the time budget no longer grants a fresh task timeout.  Independent in-memory
checks covered auth at 119/120/121 seconds and confirmed that expired cases do
not construct a process.  K-not-frozen, missing codec reuse evidence and draft
authorization refusals remain.

Non-blocking: plan resource limits are not cross-checked against request/auth;
nonempty `evidence_locations` does not prove the five codec-1 reuse conditions.
K remains pending evidence and A4 remains locked.
