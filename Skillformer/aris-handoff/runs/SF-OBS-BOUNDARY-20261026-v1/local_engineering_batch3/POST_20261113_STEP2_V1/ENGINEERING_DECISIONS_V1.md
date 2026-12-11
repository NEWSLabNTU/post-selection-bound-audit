# Step-2 engineering decisions, v1 (2026-11-13)

中文摘要：
- 依据：第 2 步只读梳理（STEP2_MAP_WORKFLOW_V1.json，1674a8e9…）和第 1 包修复设计（P1_FIX_DESIGN_WORKFLOW_V1.json，16d90f70…）。7 项阻断全部在代码中核实成立（第 4、6 项范围比复审举例更宽），修复不改任何登记规则。
- 下面 17 条是工程上的取舍，按用户"运维和工程细节自己定"的要求由 Claude 决定，并随第 1 包第 2 轮复审一起送 Codex。
- 真正属于用户的事项另列（第 3 节），不在本文件里替用户决定。

## 1. Basis
- Codex package-1 round 1: CODEX_REVIEW_P1_ATTEMPT1 (gpt-6.1-sol xhigh, cross-family), VERDICT BLOCK, 7 blocking findings and 2 integration notes. All 7 were confirmed statically by the fix-design pass; findings 4 and 6 are wider than the reviewer's examples.
- Amendment v5 §5.2-5.4 (AMENDMENT_REQUEST.md:1237-1244, user-approved 2026-11-10): U comes only from the rerun handoff through a new, separately reviewed U tool; compute_u_v2 output is reference only; the budget tool uses the accepted attempts' timing.
- User 2026-11-13: all later steps on 241; local step-2 engineering may start ("继续", 11:12:04Z; "行，那就先进行本地工程").
- Fix policy: new file versions only; general rule first, then an adversarial case table; no registered rule changes.

## 2. Decisions (Claude, engineering)
1. **Boundary naming.** The closure-only successor of formal_training_boundary_v16 is `formal_training_boundary_v17`; the formal gate (C1) moves to v18. This renumbers the reviewer-accepted "formal gate closed until v17" (round-1 decision 2); disclosed, no behavioural change.
2. **One worker reserve constant** (`WORKER_RESERVE_SECONDS`), replacing the two proposed margins (finalization R and evidence M). Value = max(600 s, 3 × the longest observed gap between budget checks, including a V0 evaluation), derived from the returned 241 rerun evidence (no GPU action needed); recorded with its derivation. It only shortens usable training time inside approved limits and never extends any limit; the budget tool counts it per run.
3. **Attempt-evidence/history schema frozen in package 1** as a pure module (`e_attempt_schema_v1.py`). eng_gates_v2, lock_q_grid_v2 and stage v19 consume it; C7 (package 2) must emit exactly it.
4. **Canonical helpers for artifacts v8** come from `formal_data_boundary_v3` (same SHA on both sites). Stage v19 still pins the 241 `a4_action_wire_v3` copy (b1286507…), because plan gate v6 imports it.
5. **Paused batch outcome: option A.** The detached outcome stays COMPLETE with a mandatory `batch_status` (PAUSED_AFTER_FAILURE); not a new release outcome. Disclosed as a deviation from the design-text wording of C4b.
6. **Stage v19 ports the 241 spawn-clock rules of stage v17r** (late-spawn exit, clock consistency, auth-expiry admission), which fixed real 241 issues in the rerun chain.
7. **One Q lock per plan.** The lock SHA is registered in the policy; a later byte-different lock for the same plan is refused.
8. **Continuation guard:** local ledger check plus a pinned continuation record. A server-side attempt registry is not added in this round.
9. **compute_u_v3 resolves the §5.2 plan SHAs and file pins itself**, through the reviewed certified paths (original readback via original_certification_v1 in the original-site process; rerun readback via classify_attempt_v1.reverify), and regenerates the handoff from the live policy with amended_state_v1, byte-comparing it to the 11:01Z snapshot (4b8cbdd9…). No separate handoff extension tool. Disclosed.
10. **Recorder close failure on the success path is fail-closed** (OTHER, stop and report). Disclosed.
11. **Latched numerical evidence with incomplete tensors is refused** (stop and report, latch kept for disclosure), not silently accepted as NUMERIC.
12. **OOM before the output directory exists:** missing evidence, stop and report (not NOT_STARTED).
13. **Incomplete E-det triple** (a pair member fails, is not started, or its recorder close fails): E-det restarts under a new user-approved identity; a decided row is never re-admitted.
14. **Storage:** C5 (common v25) re-derives the batch cap with the new per-run allowances; if a Q2b batch would exceed it, Q2b is split into two separately approved batches.
15. **Q joint rows are gated** in entry v2: Q2a/Q2b joint rows are refused unless a pinned user decision record on the joint identity exists (enforces DD5 D2; does not change it).
16. **E-det release condition:** product checkpoint SHA only, as registered (DD5:116). The update-960 snapshot SHA is reported as disclosure, not a release condition. The wall-clock/monotonic tolerance (2 s + 0.1 %) is adopted as an evidence parameter; it can only force release 1 (the conservative side). Disclosed.
17. **Roster readings** (unspecified details of the delegated D3/D2 text), recorded as readings for the reviewer and the user, not as registered rules: E-det under Q = (ego_only, raw, seed 1001) at the locked grid top (Q-a 1e-3, Q-b 3e-4), so Q E-det is lock-gated; Q-b joint rows = the Q-a joint rows at 3e-4; the Q-b ego_only low-end reference = the Q2b ego_only 3e-4 seed-1001 main row.

## 3. User matters (not decided here)
- Joint identity under Q (3e-4 + qk_rms and its label; whether it touches frozen contract wording). Needed before the E plan.
- Narrowed OOM evidence definition: only `torch.OutOfMemoryError` with the anchored "CUDA out of memory" prefix, or `MemoryError`, count as the registered infrastructure OOM; other memory-like failures stop and report. Conservative (fewer retries), but it fixes what the registered retry text covers, so the user confirms.
- Parallelism: E-det pair (2 parallel) and up to 2 in E, against MAX_PARALLEL_RUNS=1 in the execution policy.
- Protection for the Q-b switch (L had the D2 protection; Q does not).
- U and scale, the E plan, deployment, every server action, the preregistration write, budget and the S1-S9 lock question (as before).

## 4. Order
compute_u_v3 (own review) → leaf modules (failure_kind_v1, e_roster_v1, e_attempt_schema_v1) → eng_gates_v2, formal_s6_train_v8, stabilization_artifacts_v8 → lock_q_grid_v2, u_approval_check_v2 → boundary v17, run v17 → entry v2 → stage v19 (last) → local tools (make_e_plan_v1, edet_report_v2, q1_results_collect_v1 skeleton) → tests and the 241 runner (CPU only, after a read-only ps check) → self-check → round-2 Codex dispatch → package 2.
