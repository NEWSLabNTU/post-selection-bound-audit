# Review request: rerun chain design v3 (design review, round 3)

> 中文摘要：重跑链设计第 3 轮复审。第 2 轮（BLOCK，6 项）的修改是：
> - 上传一个新 bundle，watchdog 从其中的 supervisor v15 启动；
> - 放行时刻先记录、后启动，子进程迟到 60 s 就拒绝启动；
> - 认定工具自己做证据检查；
> - 已认证的终态按 v5 归入 (四)；台账按状态逐条入账；
> - gate 强制 readback 的顺序，每次调用都重新测量时钟；
> - 共存改为按作业认定；
> - 预算估算保留端到端时间和固定开销。
>
> 补充 v5.1 已在原位改写。这一步只审设计。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The original diagnostic batch keeps running and is not touched.

**Files** (all under `aris-handoff/`; the folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`)
- Design v3: `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V3.md` (`23266175a423d65cee8ecd791798c68b0e33ab567dfc147f5bb2b6bb34fc1d2d`). §1 maps each round-2 item to its fix.
- Self-check: `…/POST_20261110_FORMAL_CHAIN_V1/SELF_CHECK_RERUN_DESIGN_V3.md` (`250f9a64204849e7045c2d26d463502a5b85d0444771a7043b4078c9bfae9afc`).
  - It adds cases 39–73 and revises some v2 cases.
  - The v2 self-check (`86fc8865…7520`) still applies otherwise.
- Your round 2: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_DESIGN_ATTEMPT2/RESPONSE_TEXT.md` (`b96d3852…3dd6`).
- Amendment: `AMENDMENT_REQUEST.md` (`a729feb5843f51d62b8900b736e44c12cc80bf4dcd88c33f6659283551a096c1`).
  - §9 (from line 1281) was rewritten in place to match design v3.
  - The first 148,253 bytes are still those of `bc74247a…58bc`, and the file stays CRLF.
  - The round-2 version of §9 is kept as `…/POST_20261110_FORMAL_CHAIN_V1/ADDENDUM_V51_AS_REVIEWED_ROUND2.md` (`94a3cca9…bfee`).
- Current chain sources: `…/POST_20261108_DIAG_BATCH_V1/`. Estimator v4: `…/POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v4.py`.

**Main changes in v3**
1. **New bundle `a4_dr_bundle`.**
   - It holds the original 43 files with the same bytes, except supervisor v14 → v15 and stage v17 → v17r.
   - Remote v16 calls `verify_files` over all 43 files before `launch.json`, then starts the watchdog with `REMOTE_PYTHON -I -B <a4_dr_bundle>/a4_detached_supervisor_v15.py watchdog <root> <sha>`.
   - The supervisor child is the same file, and its imports come from the bundle root it puts first on `sys.path`.
   - Watchdog-startup tests: a positive case, an old bundle, and one changed byte (§2.2).
2. **Stamp-then-spawn.**
   - The admission stamp (UTC and monotonic) is the guard sample and `started_at_utc`.
   - The guard requires T + 660 s at that stamp, against D and the expiry.
   - Run-one exits 5 before any data, GPU or `training/` access if it starts more than 60 s after the stamp. The scheduler readmits that like code 3.
   - For the original batch, the margin is certified only by S + I − 300; straddling cases are `MARGIN_UNPROVED`, class (四), and reported before use (§6, §4.2).
3. **Classifier checks** (§4.3):
   - progress contiguity;
   - G agreement;
   - the step-0 row;
   - every earlier admission proven a pre-training refusal;
   - `overdue_terminated` per admission in v17r, and attributed by duration in the original batch.
4. **Ledger state table** (§3.2):
   - Certified `WATCHDOG_KILLED`, `FAILED` and `CHILD_HARD_KILLED` go to class (四) under the existing v5 rule.
   - Only non-terminal outcomes stay pending.
   - Reservations `_k2` and `_k3` are allowed only past entries with proof of no server contact.
   - `NOT_RUN_NO_RETRY` launches get `RELEASED_NOT_RUN`.
5. **Readbacks** (§5.2):
   - r1 → r2 → r3 for the same target and marker.
   - The eligible predecessor outcomes are `RUNNING_BY_READBACK`, `UNRESOLVED` and transport failure.
   - Each invocation needs a fresh probe, a VPN record and its own clock measurement, all named in the user's approval.
6. **Coexistence** (§5.3):
   - **P1**, kept from v13: an unrecognised same-account process refuses preflight.
   - **P2**, new: an other-mainline GPU job (identified by `code/task_<JOB>/`) needs a job-specific record. CL107 is covered by the V3 decision and its reply; a later job needs a new reply relayed by the user.
   - Other-mainline processes without GPU memory are covered by the 11-09 bottom line.
7. **Estimator** (§8): `estimate_budget_v3` keeps v4's E, F = E − T, U bounds, scenarios and occupancy, taking rows from the accepted attempts of the amended selection.

## Please review

1. Do the v3 changes close round-2 items 1–6 and the estimator note?
2. Is the detached execution path in §2.2 exact, and are tests (a)–(c) sufficient?
3. Is the stamp-then-spawn guard with the 60 s late-spawn refusal sound? Is treating exit 5 like exit 3 for readmission acceptable?
4. Is the ledger state table (§3.2) complete? In particular:
   - the no-contact proof for `RESERVED_NO_CONTACT`;
   - the `RELEASED_NOT_RUN` fix.
5. Is the rewritten §9 an acceptable addendum to amendment v5?

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
