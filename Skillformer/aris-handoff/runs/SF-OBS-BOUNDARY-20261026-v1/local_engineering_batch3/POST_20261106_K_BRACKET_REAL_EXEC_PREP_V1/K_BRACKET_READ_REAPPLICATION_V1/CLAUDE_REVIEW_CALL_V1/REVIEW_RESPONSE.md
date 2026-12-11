VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

**Reviewer.** Claude Opus 5.5, Anthropic (Claude model family). This is a fresh, single-turn, read-only session and a cross-family reviewer relative to the package author. No code was run and no files beyond the supplied text were opened.

**Under review (`K_BRACKET_READ_REAPPLICATION_V1/`):**
- `K_BRACKET_READ_EXECUTION_REQUEST_V2.md` (`b4e47d…`)
- `read_plan.json` (`a68f51…`)
- `K_BRACKET_READ_POLICY_INIT_DRAFT_V2.json` (`21fbdc…`)
- `K_BRACKET_READ_REAPPLICATION_PREPARATION_REPORT_V1.md` (`f3c905…`)
- `test_k_bracket_read_reapplication_boundary_v1.py` (`1e599d…`)

**Supporting evidence:**
- `KRBR1/BOUNDARY_V1/TEST_RESULT.json` (`b89ac6…`)
- Prior reviewed plan `FINALIZED_REAL_BUNDLE_V2/read_plan.json` (`11a77f…`)
- Prior not-run report `K_BRACKET_READ_NOT_RUN_REPORT_V1.md` (`779530…`)
- Prior exact-request review `REVIEW_RESPONSE.md` (`2ec5cd…`)
- Chain files `k_select_gate_v3.py` (`7b572e…`), `k_select_runner_v3.py` (`569690…`) and `k_select_common_v3.py` (`fb3849…`)

All six obligations in `CLAUDE_K_READ_REAPPLICATION_LIMITED_REVIEW_REQUEST_V1.md` were checked.

## Blocking Findings

None.

## Non-Blocking Findings

1. **No explicit cap tying approval expiry to the K authorization expiry, and no latest start time.** This carries forward the prior review's non-blocking #1, and it now matters more because the action is being reapplied on 2026-11-06.
   - With a 410-minute approval capped at `2026-11-06T23:59:59+08:00`, the approval must be created no later than about `17:09:59+08:00`.
   - Under the runner's `> 23760 s` check, the runner must start no later than about `17:23:59+08:00`.
   - `k_select_common_v3.validate_approval` does not compare `expires_at` against `K_CONTROL_POLICY_AUTHORIZED_V1.json`. A later approval would therefore pass gate `open` and the runner pre-checks.
   - The result would then depend on the server-side `check_budget` in `formal_k_boundary_v6.py`, which was not supplied. That path is fail-closed, but it would consume the new single attempt.
   - Recommendation: before approval creation, the operator should explicitly confirm `now + 410 min ≤ 2026-11-06T23:59:59+08:00`.

2. **The 14-minute headroom only protects the run if it is actually spent locally.**
   - Any local delay beyond about 14 minutes between approval creation and the runner's timing check reproduces the prior refusal.
   - Worst-case server margin: the server cutoff is `server_expires_at − (ceil(rtt) + 330)`, and the remote requires `> 21630 s` after a gate wait of up to 1,800 s. The prior review computed a deficit of about 1 s at the exact 23,760 s bound.
   - Every second of unused headroom at the runner boundary offsets that deficit one-for-one. So 410 minutes is sufficient provided local setup stays comfortably under 14 minutes.

3. **The approval's `review_response_sha256` should bind this reapplication review.**
   - The boundary test hard-codes `REVIEW_SHA = 2ec5cd…`, which is the prior exact-request review.
   - The validator checks only that the value is 64 hex characters, so this is a provenance issue, not a gate failure.
   - The request does not state which review SHA the real approval must carry.

4. **The request should say how to choose `--execution-started` at close (step 5).**
   - The prior attempt's first close was refused because `yes` was passed when no record directory existed.
   - The gate requires `record.exists() == (execution_started == "yes")`.
   - The request should say to derive the flag from whether the record directory `KBS1/k_bracket_real_v1_read_reapply1/ATTEMPT1` exists. Otherwise the error repeats, although harmlessly.

5. **The test's plan diff compares only keys present in the new plan.**
   - The comparison in `test_…boundary_v1.py` iterates over keys in the new plan only. It would miss a key that exists only in the original plan.
   - Visual inspection shows both plans have the same top-level key set, so the conclusion holds. This is a weakness in the test, not in the package.

## Evidence

**1. The plan differs only in `entry`.**
- The top-level fields compared between `K_BRACKET_READ_REAPPLICATION_V1/read_plan.json` and `FINALIZED_REAL_BUNDLE_V2/read_plan.json` are identical, except `entry` (`k_bracket_real_v1_read` → `k_bracket_real_v1_read_reapply1`). The fields compared were:
  - `action: read`;
  - `chain_sha256`: all six SHAs, including gate `7b572e…`, runner `569690…`, remote `4d4ea5…`, worker `591fbe…` and bracket `d775d1…`;
  - `dependency_lock` (`85099d…`), `reader_spec` (`0ebffb…`) and `remote_root`;
  - `reader_seconds 21600`, `report_cap_bytes 134217728` and `wire_cap_bytes 188743680`;
  - `schema`, `status`, `upload_entry`, and the `uploads` map, which was spot-checked across code, receipts, catalogs and timelines.
- The test independently deep-compares values (`changed == {"entry"}`), and `TEST_RESULT.json` records `plan_diff_only_entry: true`.

**2. The new entry is valid for gate v3 and is isolated from the terminal entry.**
- `load_plan` requires the entry to match `k_bracket_[a-z0-9_]{1,24}`. The suffix `real_v1_read_reapply1` is 21 characters, so it matches.
- `record_path` yields `KBS1/k_bracket_real_v1_read_reapply1/ATTEMPT1`, which is distinct from the prior entry's directory.
- The gate sets `base.POLICY_ENTRY = plan["entry"]`, so init, open and close target the new key.
- Gate `open` requires the new entry to have `attempts_started == 0` and `status == LOCKED_NOT_STARTED`. The prior entry (`NOT_RUN_NO_RETRY`, `attempts_started 1`) therefore can never satisfy `open`.
- `record-result` on the prior entry refuses a second not-run recording (`not_run_recorded`).
- The "another K/read action is open" scan only blocks entries with `execution_forbidden is False`. The prior entry and the upload entry are both `execution_forbidden: true`, so neither blocks.

**3. Scope is preserved.**
- The request fixes:
  - D0 `60,830` + A `17,620` = `78,450` records;
  - the same `remote_root`;
  - the upload predecessor `k_bracket_real_v1_upload`/PASS;
  - the same spec, lock, gate and runner SHAs.
- It excludes B, targets, DBs, A future data, GPU, A4 and training.
- It requires one attempt only, with no retry, cleanup or threshold change.
- It accepts only the two `*_REQUIRES_USER` statuses.
- Gate `open` re-checks the predecessor's `status`/`remote_root`/`spec_sha256` and requires that the record directory is absent.
- `runner.validate_result` enforces:
  - `B_access False` and `A_future_read False`;
  - `registered_K_rule_unchanged True`;
  - `actual_K_frozen False` at every level.
- The init draft repeats the predecessor binding and keeps `server_connection_authorized`, `numeric_array_read_authorized` and `actual_K_frozen` all false.

**4. Timing is sufficient.**
- `runner.run` computes `seconds = 1800 + 21600 + 60 = 23460`. It requires `expires_at − now > 23760` (396 minutes) and `quiet_minutes × 60 ≥ 23760`.
- A 410-minute quiet confirmation gives 24,600 s ≥ 23,760 s.
- A 410-minute lifetime gives 840 s of strict headroom at creation.
- Clock freshness: the pinned clock (`2026-11-05T16:39:31Z`) stays valid until `2026-11-07T00:39:31+08:00`, which is after the K authorization expiry.
- The six-digit fractional-second requirement is restated, addressing the cause of the first refusal.

**5. The boundary test is genuine.**
- It loads the real `k_select_gate_v3.py` and `k_select_runner_v3.py` from `CHAIN` and passes them the new plan and request.
- It runs against a copy of the real policy, so the predecessor and open-scan checks are exercised on real state.
- Two things are substituted:
  - `c.record_path`, redirected to an evidence directory. Both modules share the single `k_select_common_v3` module, so one patch covers both.
  - `runner.subprocess.Popen`.
- The runner still executes:
  - entry and auth validation;
  - approval validation, including the real template clock and coexistence validator;
  - the 23,760 s check;
  - `load_exact` of `first_d0_server_request_runner_v3.py` with `validate_runtime()` and `ssh_argv`;
  - `record.mkdir()`, `METHOD.json`, the policy-unchanged recheck and approval revalidation;
  - `transport_once`.
- Popen is then reached exactly once with `shell=False`. The `SubprocessError` it raises is caught and produces `FAILED_NO_RETRY` with `rc 2`.
- The test asserts all of the following:
  - init is fully locked and open succeeds;
  - one Popen call with `shell False`;
  - close yields `CLOSED_PENDING_RESULT` with all switches false;
  - the real policy SHA is unchanged;
  - `SUMMARY.json` preserves the sentinel.
- `TEST_RESULT.json` matches, with real policy SHA `e818ba…` equal to the init draft's snapshot.

**6. No freeze or downstream authorization is implied.**
- The request says: "Even a GO result has `actual_K_frozen=false`… does not authorize that decision or any downstream A4/training action."
- The preparation report says the work "does not … freeze K, start A4, use a GPU or train."
- The init draft has `actual_K_frozen: false`.

## Limits

- **Not supplied, so not reviewed:**
  - the live `execution_policy.json`, including how `e818ba…` follows from the not-run final policy `214103…` through the record-result audit `e5f191…`;
  - `update_execution_policy_gate_v8.py` (`write_entry` semantics, e.g. whether it refuses to re-init an existing key or touches other entries);
  - `formal_k_boundary_v6.py`, `first_d0_server_request_runner_v3.py` and `spec.json`;
  - the test evidence directory beyond `TEST_RESULT.json`.
- SHAs are taken from document headers. I cannot confirm that `TEST_RESULT.json` was produced by this exact test run.
- The plan comparison was a field-level and spot-check visual comparison, corroborated by the test's deep comparison. It was not a byte-level diff of the full uploads map.
- **What this PASS covers:** only that the reapplication faithfully re-binds the previously reviewed read action under a new, isolated entry with adequate timing headroom.
- **What this PASS does not authorize:** policy init or open, a server connection, the numeric read, a K freeze, A4, GPU use or training. Each still requires the user's separate, exact approval and live confirmations.