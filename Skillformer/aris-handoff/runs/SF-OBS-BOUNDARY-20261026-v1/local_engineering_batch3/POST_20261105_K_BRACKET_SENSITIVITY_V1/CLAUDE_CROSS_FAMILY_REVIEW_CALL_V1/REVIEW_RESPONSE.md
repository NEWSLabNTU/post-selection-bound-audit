VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

**Reviewer.** Claude Opus 5.5 (Anthropic). This is a fresh, single-turn, read-only review. It is cross-family relative to the two prior reviewers, which were OpenAI GPT-6-family Codex agents. I ran no code, opened no files beyond the supplied text, connected to no server and read no real arrays.

**Implementation read in full:**
- `formal_k_bracket_v1.py`
- `k_select_worker_v3.py`
- `k_select_common_v3.py`
- `k_select_gate_v3.py`
- `k_select_runner_v3.py`
- `k_select_remote_v3.py`

**Tests read in full:**
- `test_k_bracket_sensitivity_v1.py`
- `test_k_bracket_worker_v1.py`
- `test_k_bracket_gate_runner_v1.py`
- `run_tests_v1.ps1`

**Fixed dependencies read in full:**
- `formal_k_math_v2.py`
- `formal_k_select_v3.py`
- `formal_k_boundary_v6.py`
- `formal_k_run_v6.py`
- `formal_k_a_filter_integration_v2.py`
- `formal_a_lidar_filter_v4.py`
- `k_select_input_stream_v1.py`
- `k_select_worker_v2.py`, used for comparison

**Evidence read:**
- `TEST_RESULT_V1.json`
- `WORKER_V3_3d0fb116/{TEST_RESULT.json, worker.out, worker_stop.out, worker_invalid_larger.out}`
- `CHAIN_V3_540dae74/TEST_RESULT.json`

**Provenance read:**
- `a_extra2.py` and `a_extra2_output.txt`
- `parents.csv`
- `reason_counts.json`
- `A_POPULATION_COUNT_PROVENANCE_RECONCILIATION_V1.md`

**Governance read:**
- the delivery report V2
- the amendment excerpt
- the Codex V1 BLOCK and V2 PASS responses
- review216

All seven blocking obligations were checked against code and evidence, not against summaries.

## Blocking Findings

None.

## Non-Blocking Findings

1. **The runner does not check the envelope's own status or error field.** `k_select_runner_v3.validate_result` checks `value["status"]=="UPLOAD_VERIFIED"` for the upload action only. For read, it never asserts `value["status"]=="READ_COMPLETE"` or that `error` is absent.
   - This is not currently exploitable. In `k_select_remote_v3.main`, the `report_b64` field is populated only on the success path, immediately before `status="READ_COMPLETE"`, so any failure leaves `report_b64=None` and is refused.
   - An explicit status check would still make this fail-closed by contract rather than by field ordering.

2. **The runner trusts the worker's GO/STOP computation.** It checks that `sensitivity.status == result.status` and checks the registered/completion pairing. It does not cross-check:
   - `sensitivity.selected_K.registered_proxy` against `selection.result.values` (K_E/K_M/K_N) on GO;
   - `all_E_M_N_selected_K_identical` and `first_divergent_or_invalid_level` against the status.

   No reachable path produces an inconsistent pair, because both branches use identical math on identical inputs. The cross-check would still be cheap defence in depth. Codex noted the same point.

3. **`new_invalid_candidate_reasons` is hard-coded.** In `_diagnostic` it is set to `[]` and `no_new_invalid_reason=True`. This is correct by construction:
   - validity comes only from `parent_candidate` on D0, which is computed once per candidate per parent in `_dual_level` and shared;
   - the reasons are the registered math v2 set (`INSUFFICIENT_ROWS_OR_DISTINCT_ROWS`, `NOT_CONVERGED_1000`, `EMPTY_CLUSTER`).

   A structural assertion would document that invariant in code rather than in a comment. For example, assert that `shared_invalid_reasons ⊆` that registered set.

4. **The valid-minimum/invalid-larger evidence terminates in STOP, not GO.** `worker_invalid_larger.out` shows:
   - the E4 fallback preserved (`chosen_K:4`, `NO_PASSING_CANDIDATE_MINIMUM_FALLBACK`);
   - E6–E16 marked `available:false / D0_CANDIDATE_INVALID`;
   - a STOP at M because the M minimum candidate is invalid.

   No end-to-end case shows that an invalid larger candidate can coexist with a final GO. The code path allows it (`_choose` plus `go`). This is a coverage gap, not a defect.

5. **The blocked primary is not byte-identical to v3.** `_selection_from_precomputed`'s blocked branch adds three constant fields that v3 `select_k` lacks: `all_parents_stable_claimed=False`, `representative_seed=0` and `actual_K_frozen=False`. The selected values are unchanged. The delivery report's "byte-equivalent" claim is scoped to the GO path, which is accurate. The difference should stay disclosed.

6. **Worker self-verification of the input-stream module depends on the spec.**
   - `k_select_input_stream_v1.py` is not in the worker's `REVIEWED` map.
   - Its pin is enforced only by `k_select_common_v3.load_plan`, via `expected["k_select_input_stream_v1.py"] == "19068b4c…"`, and by the spec's `module_sha256` loop.
   - This is the same posture as worker v2 and is adequate, given that the spec SHA is passed on the command line.

7. **The missing-pose count is a constant.** `missing_ego_pose_count=0` in `k_select_worker_v3.run` is safe only because `formal_k_boundary_v6._pre_k_checks` refuses a non-zero or non-CLEAR report before any read. A non-zero STOP is reachable only in the algorithm test. Both earlier reviews disclose this.

8. **Production output budget is not exercised at scale.** `selection.json` now embeds the diagnostic, which adds two populations × candidates × levels of audits and counts. The request's `limits.output_bytes` must accommodate the larger artifact. Synthetic tests do not exercise production scale.

9. **Partially valid levels are reported conservatively.** In `_occupancy_audit`, when some parents are valid and others invalid at a level, the whole candidate is marked unavailable, even though some cells were computed. This matches "do not fabricate" and is acceptable. Raw partial occupancy is still visible in `seed0_A_occupancy`.

## Evidence

### Obligation 1 — registered rule unchanged

- **Features and ordering.** `_classified_features` uses the same `erase_channels(..., q="full", ...)` and `observation_features` calls as `formal_k_select_v3.features`. It applies the same `sorted(range(len(ids)), key=ids.__getitem__)` ordering separately to the complete and proxy populations.
- **Normalization.** `_normalise` fits on D0 only, exactly as `select_k` does.
- **Primary selection.** `_selection_from_precomputed` calls the unmodified `formal_k_math_v2.select_level` with `CANDIDATES` imported from `formal_k_select_v3`. That gives E=[4,6,8,12,16], M=[2,3,4], N=[2,3]. It uses `N_MIN=30`.
- **Unchanged math.** `SEEDS=(0..4)`, `MAX_ITER=1000`, the seed-0 centers, the equal-weight parent mean ARI ≥ 0.8 and `10*good >= 9*planned` (empty cells included through `range(k)`) all sit in math v2, which is not modified.
- **Fixed SHA pins.** The math v2 SHA `536aa7a7…` and select v3 SHA `3eabee7c…` match `formal_k_boundary_v6.K_DEPENDENCY_SHA256` and the worker's `REVIEWED`.
- **Shared D0 fit.** `_dual_level` calls `parent_candidate(d0[d_indices], k, check)` once per (k, parent) and assigns both populations to the same `fit["seed0"]["centers"]`.
- **Duplicated selection logic is faithful.** `_audit_for_population` and `_choose` reproduce `level_candidate` and `select_level` line for line.
- **No write-back.** The diagnostic keeps its own parent arrays and attaches only as `registered["bounded_bracket_sensitivity"]`.
- **Byte equivalence is tested.**
  - `primary_equivalence_and_go` asserts canonical equality with `select_v3.select_k`.
  - `test_k_bracket_worker_v1` asserts canonical equality of `selection.result` with the worker v2 output.

### Obligation 2 — invalid-candidate semantics

- `_occupancy_audit(valid=False)` returns `available:false`, `reason:"D0_CANDIDATE_INVALID"` and nulls for all counts and extremes. With `valid=True` it requires `len(counts)==planned_cells`.
- **Minimum invalid.** `worker_stop.out` shows:
  - `registered_selection_status: BLOCKED_MINIMUM_CANDIDATE_INVALID`, `blocked_level:"E"`;
  - the diagnostic has `first_divergent_or_invalid_level:"E"`, all five E candidates unavailable, and status STOP;
  - completion `exit_code:2` and `BLOCKED_SELECTION`.
- **Valid minimum, invalid larger.** This is covered in Finding 4. E keeps the E4 fallback, with `selected_K:{E:4, M:2}` in both populations.
- The runner accepted both STOP envelopes and the GO envelope (`CHAIN_V3` result flags).

### Obligation 3 — GO/STOP and fail-closed freeze

- **GO condition.** In `_diagnostic`, `go = all_levels_equal and no_new_invalid_reason and missing_clear`. Here `all_levels_equal` requires `divergence is None` and coverage of all of E/M/N. The loop breaks on either population being invalid or on any `chosen_K` mismatch.
- **Divergence test.** `bounded_stop_and_near_threshold` uses 29 vs 30 rows per cell and confirms STOP at E, with offsets −1 and 0 each holding 16 cells.
- **Freeze flags.** `actual_K_frozen=False` is set in the diagnostic, the primary (both branches), `write_candidate`, `accept_candidate` and the worker report.
- **Worker exit.** `k_select_worker_v3.main` returns 0 after emitting a full report and 2 on exception.
- **Runner acceptance rules.**
  - It requires `reader_exit==0`.
  - GO must pair with SELECTED and exit 0.
  - STOP must pair with SELECTED/0 or BLOCKED/2.
  - It checks the frozen flags at four layers and checks the selection SHA.
  - The chain test refuses a tampered `actual_K_frozen=True`.
- **Gate.** The gate's `record-result` accepts only `PASS ∪ RESULT_STATUSES` or `FAILED_NO_RETRY`.

### Obligation 4 — population provenance

- **Old estimate.** `a_extra2_output.txt` reads "A parents 45 future ok 17245 … history ok future missing 256", so 17,501.
- **Old algorithm.** `a_extra2.py` iterates the ideal grid `origin_us + k*5000000` against `segment_bounds` only. There is no nearest-grid step, no pose-time check and no record IDs.
- **Current count.** I summed the 45 A entries with `records_meaning:"INPUT_ONLY_CANDIDATES_NOT_FINAL_FULL_VALID_A"` in `reason_counts.json`. The total is 17,620, a difference of 119.
- **Honest boundary.** The provenance report states explicitly that the 119 cannot be attributed row by row and that the difference is not explained.
- **Old value is unused.** No code path reads 17,501. The population counts come from `len(complete_ids)` and `len(proxy_ids)`.

### Obligation 5 — role and read boundary

- **Single stream.** The worker builds both populations from a single `iter_parents(..., role='A')` stream.
- **Proxy flag.** Each row goes through `lidar_filter.classify_candidate` and `_register_unique`. `_classified_features` requires a boolean `eligible`.
- **Subset checks.** Subset and uniqueness are asserted.
- **Gating and environment.**
  - `k_gate` enforces `roles==["D0","A"]`, no target artifacts, the S2 SHA and missing pose = 0.
  - The worker requires `CUDA_VISIBLE_DEVICES==''`.
  - The remote command sets `CUDA_VISIBLE_DEVICES=` with `env -i`.
- **Scope flags.** `A_future_read=False`, `exclusions_read=False` and `B_access=False` are enforced by spec and runner.
- **No new entry points.** There is no new DB, B, target, exclusion or GPU import.

### Obligation 6 — test realism and limits

The three suites cover:
- the algorithm;
- authentic synthetic store → receipt → manifest → loader → worker (`small_d0_catalog` plus a one-byte tamper refusal);
- the real gate and runner up to the patched `Popen`.

The delivery report §6 and both earlier reviews disclose that the envelope and SUMMARY were hand-assembled and that SSH, remote pressure and resource limits were not executed.

### Obligation 7 — SHA consistency

All SHAs listed in the delivery report match the supplied file headers:
- the six implementation files;
- the provenance report `b74a…`;
- `run_tests_v1.ps1` `a72a…`;
- `TEST_RESULT_V1` `bb6e…`;
- `WORKER_V3` `ed8c…`;
- the three worker reports `8e22…`, `69e4…`, `21e7…`;
- `CHAIN_V3` `b530…`.

`TEST_RESULT_V1.test_file_sha256` equals the test file's SHA `eab9…`.

Both V1 blocking items from the Codex review are closed in code and evidence:
- P1: the invalid-candidate unavailability path and the frozen-flag fields on the blocked primary.
- P2: the provenance report.

Beyond the non-blocking items above, I found no defect the Codex V2 PASS missed.

## Limits

- This review is static only. Test pass claims rest on the supplied evidence files.
- I could not verify the internals of these modules beyond their pinned SHAs:
  - `formal_data_*`
  - `formal_k_filter_bridge_v4`
  - `formal_a_lidar_filter_v3`
  - `update_execution_policy_gate_v8`
  - `generic_coexistence_evidence_v1`
  - `first_d0_server_request_runner_v3`
  - `test_k_fixtures_v2`
  - `interface_observations.py`
- The real remote controller, transport, pressure gate and resource limits have not been exercised.
- This PASS means only that the local package may enter future per-action requests. It does not authorize any server connection, real array read, upload/read, policy write, K freeze, A4, GPU, training or paper claim. Even a real GO still requires an explicit user decision to freeze K.