# C v1.7 / D continuation gate contract

This candidate is ready for D's isolated continuation integration. It does not
authorize production or select a later-batch sampling rule. No production
ledger schema, budget API, reservation sizing, or exact HELD bridge changed.

## Registration: `BatchRegistry.register(binding=...)`

All v1.6 fields remain required. Add these two required fields:

- `binding_contract_version`: exactly `task-c-batch-binding-v2`.
- `target_checker_sha256`: full lowercase SHA-256 of the actual corrected
  checker executable source invoked by D, not a report or the expectation helper.

`sample_plan_sha256` must be the full hash of that batch's frozen sample
manifest. Both fields are included in canonical `binding_json` and its digest.
Use the same newly finalized `plan_sha256` for adjacent batch registrations,
with their respective sample hashes and actual read-configuration hashes.
The C code bundle, shared dependencies, checker and plan must be rebound after
D has finalized its caller. This package supplies no final executable plan.

## Gate: `BatchRegistry.evaluate_gate(batch_id=..., evidence=...)`

Retain all existing outer evidence, commit/manifest hashes, committed charges,
zero batch in-flight count, cheap full-batch identity checks, and decision.
Set `gate_version` to exactly `task-c-batch-gate-v2`.

The required `preprocess_target_check` object is described in
`schemas/preprocess_target_check_v2.schema.json`. Its fields are:

| Field | Required value / meaning |
|---|---|
| `schema` | `task-c-preprocess-target-check-v2` |
| `status`, `timed_out`, `exit_code` | `PASS`, `false`, integer `0` |
| `checker_sha256` | Equal registered `target_checker_sha256` |
| `sample_manifest_sha256` | Equal registered `sample_plan_sha256` |
| `expected_target_ids_sha256`, `observed_target_ids_sha256` | Full lowercase hashes of the complete expected/observed identity counters; equal |
| `expected_target_count`, `actual_target_count` | Nonnegative integer identity multiplicity totals; equal |
| `mismatch_count`, `missing_count`, `unexpected_count`, `duplicate_identity_count`, `unmapped_count` | Integers, all zero |
| `sample_anchor_count` | Positive integer from the chosen frozen sample |
| `expected_ego_training_targets` | Nonnegative integer derived from A for these anchors; zero allowed |
| `actual_ego_training_targets_present` | Equal A-derived expected ego count |
| `scene_sdc_check.status` | `PASS` from the independent scene-to-SDC trajectory check |
| `scene_sdc_check.expected_count` | Equal `sample_anchor_count`, positive |
| `scene_sdc_check.passed_count` | Equal `scene_sdc_check.expected_count` |

Boolean, float, string, null or negative values are not valid counts. Expected
ego count may not exceed either total targets or sample anchors. Target totals
may be zero under this interface if A produces none; this does not choose a
sampling policy or weaken the nonzero full-batch cheap identity check. A
nonempty sample and all its SDC mappings remain required even with zero ego
training targets.

Map D `frozen_sample_expectations.build_expectations()` outputs as follows:

| D helper output | C preprocess field |
|---|---|
| `target_count` | `expected_target_count` |
| `anchor_count` | `sample_anchor_count` |
| `expected_ego_training_targets` | same name |
| `scene_sdc_mappings_expected` | `scene_sdc_check.expected_count` |

D's actual checker must derive observed counts, resolve the SDC trajectory
independently of training eligibility, and compare the complete identity
counter, including unmapped and duplicate identities. C validates this report
contract; it does not reread H5 or prove checker execution from a supplied hash.
D must invoke its freshly hash-verified checker and bind the new result itself.
Extra diagnostic fields are allowed but cannot replace mandatory fields.

## Fresh PASS and consumers

Successful evaluation returns `gate_version`, `pass_receipt_version` equal to
`batch-pass-receipt-v2`, receipt hash and evidence hash. The receipt binds the
complete registration hash, checker hash, sample hash, evidence hash and all
previous commit/manifest/charge/remaining-list/estimate fields. No heartbeat
log is included.

Admission, completed-registration replay and promotion confirmation check the
stored gate version, PASS decision, empty errors and recomputed v2 receipt.
An old v1 PASS, missing gate record or modified evidence/receipt cannot satisfy
these paths. Existing legacy batch registrations are not upgraded in place;
D must use its fresh isolated registry and new plan bindings. Failures remain
charged and record gate `FAIL`; no PASS receipt is created.

## Boundaries and verification

The exact HELD validator, shared sizing function, C budget-ledger API and
pre-reservation disk/project checks remain their existing implementations.
The full old HELD charge remains in the admission disk calculation.

`tests/run_gate_contract_tests.py` runs serial local synthetic tests in fresh
temporary SQLite directories. It seeds only a local RUNNING fixture, then uses
real `commit`, `evaluate_gate` and `admit_next`. It creates no approval entries,
opens no endpoint and performs no H5/conversion work. Its 69 passed cases are
C contract tests, not D's before/after-close snapshot integration acceptance.

Later-batch sampling is still a user decision. D owns the final checker and
continuation caller; C does not modify D files or infer that decision.

