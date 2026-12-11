VERDICT: BLOCK
SCOPE_COMPLETE: no
BLOCKING_COUNT: 1

## Scope Read

I read every supplied document as text:

- **Candidates:**
  - `tools/update_execution_policy_gate_v11.py`
  - `tools/formal_scaleout_driver_v16.py`
  - `tools/scaleout_batch_runner_v7.py`
  - `tools/prepare_v0_retry_batch_v2.py`
  - `tools/validate_v0_retry_bundle_v2.py`
- **Preserved predecessors:**
  - gate v10
  - driver v15
  - runner v5
  - preparer v1
  - validator v3
  - validator v1
- **Package files:**
  - `test_v0_retry_chain_v2.py`
  - `TEST_RESULT_V2.json`
  - `LOCAL_FIX_REPORT_V2.md`
  - `REVIEW_MANIFEST_V2.json`
  - the Codex same-family response

Some dependencies were not supplied: gate v8/v9, driver v11–v14, runner v1–v4, preparer v6, validator v2, and ledger v2. Their behaviour is inferred only from the call sites and the test evidence.

## Blocking Findings

**B1. The "failed evidence preserved" obligation cannot be verified.**

- The request explicitly asks to "Confirm old versions and failed evidence are preserved."
- `LOCAL_FIX_REPORT_V2.md` asserts "Failed local test attempts 1–6 are preserved." However:
  - no attempt 1–6 artifacts are supplied;
  - `REVIEW_MANIFEST_V2.json` lists only `test-evidence/V2_CHAIN_ATTEMPT7/TEST_RESULT_V2.json`;
  - there is no hash inventory for attempts 1–6.
- The report is also internally inconsistent. It says six attempts failed, but lists only five exposed causes:
  1. validation-spec input
  2. evidence-path ceiling
  3. output root
  4. runner helper
  5. pin lifetime
- The test does not write its working artifacts into the package evidence root. It writes the ledger copy, bundle, and retry sidecar to `SHORT_BATCH_ROOT = HANDOFF / "rtv2_v7"`, outside the package. Those artifacts are not manifested either.
- The test docstring says the ledger is "copied into this package's evidence root". The code contradicts this.

**Remedy:** add a manifest section with path, SHA-256, and size for each failed attempt 1–6 directory and for the `rtv2_v7` working tree. Correct the attempt/cause enumeration. No code change is required.

## Non-Blocking Findings

1. **Gate v11 checks the retry SHA only syntactically, and only on open** (`validate_entry`). Init accepts a malformed value. This is the same as the Codex note. Driver v16 is the only component that binds the policy pin to the actual sidecar bytes.

2. **Driver v16 reads the sidecar twice.**
   - `formal_scaleout_driver_v16.validate_plan` hashes the sidecar (`expected = sha256_file(sidecar)`).
   - `formal_scaleout_driver_v15.validate_plan` then hashes it again for the ledger pin.
   - v16 also performs this first read before v15's work-root/realpath containment check.
   - A concurrent rewrite between the two reads could make the policy-compared SHA differ from the ledger-recorded pin. v15 still validates the second read's content via `validate_retry_approval`, so impact is low. A future version should hash once and reuse the value.

3. **v15's `_retry_pins` global is not cleared** in v16's `run_batch` `finally`. It is reset on each `validate_plan`, so this is benign in practice.

4. **Validator v2 can leave a partial output file.**
   - `validate_v0_retry_bundle_v2.validate` correctly refuses a wrong external SHA before any write.
   - However, `base._v2.validate` itself writes `output` before the post-checks run.
   - If the `worker_checks` coverage check fails, a base-schema result file is left at the output path.
   - The requested refusal-before-write property (wrong pin) does hold.

5. **Test-harness accuracy issues.**
   - `real_policy_modified: false` and `server_connected: false` in `TEST_RESULT_V2.json` are hardcoded. They are not measured.
   - The before/after real-policy SHA in the report is not computed by the test.
   - `loaded_driver._core.time.monotonic = Monotonic()` replaces `time.monotonic` process-wide.
   - The policy copy is edited directly to inject the control-upload PASS and the wrong/right pins, bypassing the gate.
   - `only_substitution` therefore overstates the isolation. This agrees with the Codex note.

6. **Preparer v1 does not restore its worker swap.** It restores `core.driver` etc. in `finally`, but not `builder5._v4.worker` / `builder2.worker`. This is pre-existing behaviour inherited unchanged by v2.

## Evidence

**Fixed SHA loading.** Every pin matches the supplied document SHA:

| Loader | Pinned dependency | SHA prefix |
|---|---|---|
| gate v11 `GATE_V10_SHA256` | gate v10 | `be29cc96…` |
| driver v16 `DRIVER_V15_SHA256` | driver v15 | `a405af20…` |
| runner v7 `RUNNER_V5_SHA256` | runner v5 | `a5ea0feb…` (the corrected prior blocker) |
| runner v7 `DRIVER_V16_SHA256` | driver v16 | `4b948272…` |
| preparer v2 | preparer v1 | `9ea6f55e…` |
| validator v2 | validator v3 | `fb34a42e…` |
| validator v2 | preparer v2 | `00078da1…` |
| test `GATE_SHA` / `DRIVER_SHA` / `RUNNER_SHA` | gate v11 / driver v16 / runner v7 | match candidate SHAs |

**Policy binding.**
- Gate v11 adds `approved_retry_approval_sha256` to `INIT_KEYS` and requires it in `validate_entry`.
- Runner v7 `batch_extract` requires the driver pin to be v16 and requires a 64-hex retry pin.
- Driver v16 `validate_policy` requires `entry["approved_retry_approval_sha256"]` to equal the sidecar SHA.

**Pin lifecycle.**
- `_expected_…` is set only inside `validate_plan`, with a re-entry guard and `finally` reset.
- `_validated_…` is set on success and persists for the rest of `run_batch`.
- Both are cleared in `run_batch`'s `finally` and guarded at entry.
- Any `_core.validate_policy` lookup routes through the wrapper.
- The test's wrong-pin run shows refusal before Popen. The correct-pin run shows exactly one Popen (`ssh_popen_calls: 1`, runner exit 2 after the fake worker failure).

**Real vs. shadow reporting.**
- Validator v2 reads the real ledger via `ledger_v2.validate_ledger_chain` and requires `FAILED_PRESERVED` before structural validation.
- It then labels `ledger_state: FAILED_PRESERVED` and `validation_shadow_state: NOT_STARTED`.
- It reports `driver_sha256` as v16 and `preparer_sha256` as v2.

**Old versions preserved.** All direct predecessors are present with SHAs matching their pins.

## Limits

- **Reviewer:** Claude Opus 5.5 (Anthropic, Claude family). This is a fresh single-turn read-only session and a cross-family review relative to Codex.
- I ran no code and opened nothing beyond the supplied text.
- Unsupplied internals were not inspected: gate v8 init→entry copy, driver v14 policy-check call sites, ledger v2 retry validation, and builder/validator v2. Conclusions about them rest on wrappers and test evidence.
- This review authorizes no retry, server access, policy change, real-data read, GPU use, K freeze, A4 execution, or catalog completion.
- A PASS would require resolving B1 only.