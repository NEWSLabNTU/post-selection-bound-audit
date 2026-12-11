VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

I read every supplied document as text. I did not execute anything.

**Primary targets**
- `.../POST_20261103_A4_EXEC_PREP_V1/a4_remote_stage_v2.py`, functions `run()` and `main()`
- `.../POST_20261103_A4_EXEC_PREP_V1/test_a4_timeout_origin_v2.py`, function `main()`, including its patches and assertions

**Baseline and reference**
- `.../a4_remote_stage_v1.py`
- `aris-handoff/tools/formal_calibration_run_v3.py`, functions `run()` and `calibration_gate()`
- `aris-handoff/tools/formal_a4_calibration_plan_gate_v1.py`, function `validate_plan()`
- `aris-handoff/tools/test_formal_a4_calibration_plan_gate_v1.py`, function `valid_plan()`

**Regression-boundary checks**
- The three `*_ACTION_NOT_AUTHORIZED_V1.json` drafts
- `a4_gpu_idle_probe_v1.py`
- `A4_EXECUTION_REQUEST_V1_DRAFT.md`
- `MANIFEST_V1.json` and `MANIFEST_BLOCKING_FIX_V2.json`
- `A4_BLOCKING_FIX_REPORT_V2.md`, `DELIVERY_REPORT_V1.md` and `CLAUDE_REVIEW_REQUEST_V1.md`
- `test_a4_remote_entries_v1.py` and `run_tests_v1.ps1`
- The codec-1 reuse decision and its five-condition checklist

**Not supplied:** `CODEX_A4_REREVIEW_REQUEST_V2.md`, the same-family PASS response, and the first-round Codex finding text. None of these is needed to judge the fix itself.

## Blocking Findings

None.

### First-round blocking item: timeout origin

**Original behaviour (`formal_calibration_run_v3.run`)**
- `started = time.monotonic()` is recorded before `read_training_controls`, `calibration_gate`, `bounded_call` and `accept_candidate`.
- `deadline = min(started + limits.seconds, time.monotonic() + seconds_left)`.

**v1 regression (`a4_remote_stage_v1.run`)**
- v1 computes `min(time.monotonic()+limits.seconds, ...)` only after module pins, plan validation, control authentication and gating.
- This gives the task a fresh full allowance after authentication, which is the regression the first round identified.

**v2 fix (`a4_remote_stage_v2.run`)**
- `started=time.monotonic()` is now the first statement of `run()`.
- The deadline is `min(started+scope['request']['limits']['seconds'], time.monotonic()+seconds_left)`.
- The same `deadline` is passed to `bounded_call(training_worker,(scope,deadline),deadline)` and to `accept_candidate(scope,candidate,deadline)`.
- The window therefore now covers module pinning, plan validation, control authentication, gating, the worker run and acceptance. This matches or exceeds the original coverage.

**Diff check, v1 to v2 (by reading)**
Apart from the docstring, only two changes exist:
1. The added `started=` line.
2. The deadline expression.

Everything else is textually identical in both files: `REVIEWED`, `pin()`, all `require(...)` gates, the stage-specific checks, the preflight return, the `per_task_user_execution_authorized` check, and `main()`.

### Test counterexample: `test_a4_timeout_origin_v2.py`

**Setup**
- `time.monotonic` is patched to return `clock["now"]`.
- The `read_training_controls` patch advances the clock to 121.0 after the real authentication has run.
- `limits.seconds` is set to 120.

**Why the patches take effect**
- `run()` imports `read_training_controls`, `bounded_call`, `training_worker` and `accept_candidate` from `formal_calibration_run_v3` inside the function.
- That import happens after `patch.object(calibration, ...)` is applied.
- Because the module is already in `sys.modules`, the patched attributes are the ones bound.

**What the assertions prove**
- v2 should produce `min(0+120, 121+seconds_left)`, which is 120 for any non-expired fixture authorization.
- v1 would produce `121+min(120, seconds_left)`.
- That equals 120.0 only if `seconds_left` is exactly −1. The assertions `captured["deadline"]==120.0` and `result["deadline"]==120.0` therefore discriminate v2 from v1.

**Isolation**
- The worker and `bounded_call` are replaced, so no process or GPU is started.
- A temporary directory is used.
- The test asserts `not fixture.output.exists()`.

### Other requested confirmations

**v1 retained**
- `a4_remote_stage_v1.py` has SHA `c6ca16de…` in both `MANIFEST_V1.json` and `MANIFEST_BLOCKING_FIX_V2.json`.

**K not frozen**
- All three drafts have `K_freeze: null`, `K_freeze_status: "UNMET"` and `plan: null`.
- `validate_plan` requires `k_freeze.status=="FROZEN"`, `actual_K_frozen is True` and three SHAs.
- `calibration_gate` calls `frozen_k`.

**Drafts not executable under v2**
- Each draft has `status: "DRAFT_UNFINISHED_NOT_EXECUTABLE"`.
- The first `require` in v2 checks for `READY_FOR_SEPARATE_USER_APPROVAL` and raises `ValueError`, which `main()` turns into exit 2.
- Even past that check, `evidence_locations: []`, the null controls and `per_task_user_execution_authorized:false` would each reject.

**Unchanged rules**
None of the following regressed in v2:
- The five-entry reuse check.
- `epochs==400` for codec-1.
- Paired U equal to `paired_provisional_updates` and at most `stage2_update_budget_cap`.
- The completion checks: schema, `ACCEPTED_BY_PARENT_SUPERVISOR`, `SUCCESS`, exit 0, and the same codec SHA across plan, request and spec pin.
- The plan's D0/V0-only roles and the absence of retry or queue logic.
- The use of the original `calibration_gate` (`calibration_pilot`, `A4_calibration_only`, `not_confirmatory`).

**GPU probe**
- `a4_gpu_idle_probe_v1.py` is not in the V2 manifest and is listed unchanged in `MANIFEST_V1` (SHA `d5184644…`).

## Non-Blocking Findings

1. **The draft execution request still names the v1 entry.**
   - `A4_EXECUTION_REQUEST_V1_DRAFT.md` gives the commands as `a4_remote_stage_v1.py codec-1|raw|output_only ...`.
   - v1 still contains the timeout regression, and `A4_BLOCKING_FIX_REPORT_V2.md` does not mark v1 as superseded.
   - This is not blocking now because the draft is unfinished and non-executable, and this round deliberately keeps v1.
   - Before any real request is prepared, the entry should be changed to v2, or v1 should be explicitly marked do-not-use, and the change should be re-reviewed.

2. **The v1 preflight and negative suite has not been re-run against v2.**
   - `test_a4_remote_entries_v1.py` imports and invokes only `a4_remote_stage_v1.py`.
   - Rejection of the real drafts, the not-frozen case and the missing-five-conditions case under v2 rests only on the code-identity reading above.
   - A v2 parametrisation of that suite would close this gap.

3. **No captured output for the V2 test.**
   - `MANIFEST_BLOCKING_FIX_V2.json` reports `test_exit_code: 0`, but no stdout or evidence directory for `test_a4_timeout_origin_v2.py` is listed.
   - The pass result is a self-report; I verified the test only by reading it.

4. **The spec file read falls outside the timed window.**
   - In `main()`, `pin({'path':a.spec,...})` reads the spec file (up to 8 MiB, SHA-checked) before `run()` records `started`.
   - The original has no equivalent read; its argument parsing is also untimed.
   - The read is bounded, so I treat this as a residual note rather than a regression of the original window.

5. **Carried over, not expanded:** `evidence_locations` is checked only for non-emptiness, so any string satisfies it. This is a pre-existing v1 trait and is recorded only.

## Evidence

**`a4_remote_stage_v2.py`, `run()`**
- First line: `started=time.monotonic()`.
- Deadline line: `deadline=min(started+scope['request']['limits']['seconds'],time.monotonic()+seconds_left)`.

**`formal_calibration_run_v3.py`, `run()`**
- `started = time.monotonic()`, followed by `deadline = min(started + ..., time.monotonic() + seconds_left)`.

**`test_a4_timeout_origin_v2.py`**
- `fixture.request["limits"]["seconds"] = 120`
- `delayed_read` sets `clock["now"] = 121.0`
- `assert captured["deadline"] == 120.0`
- `assert result["deadline"] == 120.0`

**Drafts**
- `*_ACTION_NOT_AUTHORIZED_V1.json`: `"status": "DRAFT_UNFINISHED_NOT_EXECUTABLE"`, `"K_freeze": null`, `"per_task_user_execution_authorized": false`.

**Manifests**
- `MANIFEST_BLOCKING_FIX_V2.json`: `"k_frozen": false`, `"server_connected": false`, `"policy_operation_performed": false`.
- The v1 SHA is consistent across both manifests.

## Limits

**Method and environment**
- This is a read-only, single-turn review.
- I did not run either test.
- I did not recompute any SHA; I relied on the supplied source labels and manifests.
- I did not connect to a server, read real data, use a GPU, or touch any policy.

**Unsupplied modules**
- `CalibrationFixture`, `common_gate`, `read_training_controls`, `bounded_call` and `accept_candidate` were not supplied.
- My reasoning about the fixture assumes, as the V1 evidence suggests, that its authorization is non-expired and that `calibration_gate` does not create the output directory.
- How `bounded_call` behaves with an already-past deadline is inherited from the original and was not examined.

**Reviewer identity**
- Claude Opus 5.5, Anthropic, Claude model family.
- This is a cross-family review relative to Codex.
- The session is fresh.

**What this verdict does not do**
- This PASS covers only the blocking fix within the requested scope.
- It does not unlock A4, does not satisfy any reuse condition, and does not authorize any task or GPU action.