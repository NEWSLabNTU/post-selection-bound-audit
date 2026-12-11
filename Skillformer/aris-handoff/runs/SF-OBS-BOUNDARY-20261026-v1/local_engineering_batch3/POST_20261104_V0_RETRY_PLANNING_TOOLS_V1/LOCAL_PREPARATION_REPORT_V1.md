# V0 preserved-failure retry planning tools — local report

Status: **CLAUDE_REVIEW_PENDING / NOT EXECUTABLE / NO SERVER AUTHORIZATION**.

## Scope

- The only eligible retry role is V0.
- A plan may contain at most one `FAILED_PRESERVED` parent.
- The retry requires a canonical `skillformer_parent_retry_approval_v1` sidecar binding the previous attempt, new attempt, request SHA, policy SHA, user-decision digest and approval time.
- The existing failed attempt remains in the ledger. The new run uses a new attempt id and the existing ledger-v2 transition `FAILED_PRESERVED -> RUNNING`.
- Ordinary `NOT_STARTED` parents must not carry a retry sidecar.
- D0, A, B, extraction semantics, rchar formula, physical-read/I/O gates and every other resource limit are unchanged.

## Versioned files

- `formal_scaleout_driver_v15.py`: `a405af20b62c2595b06a57c53cb6a808643d8ac0cc3590058388c66e9cce5e51`
- `prepare_v0_retry_batch_v1.py`: `9ea6f55e74158d69a5b1ccf46143b75ff21057e7f4d90f0bcb1424f11e70ffb2`
- `scaleout_batch_runner_v6.py`: `b6a09cf38cd2c9150d4657d68a753f8a8608fb1e020f917370e7b37c2259b963`
- `validate_v0_retry_bundle_v1.py`: `40573b20fa4f9b0ac90d0afd41ac166f8d923761124fbcf768e1aa3c232a2702`

All earlier versions remain unchanged.

## Tests

The real V0 revision-134 ledger and the real failed parent `2021.07.22.17.54.22_veh-17` were used locally; no DB, map, array or server was opened.

- A one-parent test bundle `vr03` was built with a new attempt id.
- The fixed retry approval SHA is `cf785776a1e066bb5c9fa914abd0e0956c05fa30f8005e1ccfae8f04b11243fc`.
- The real driver-v15 plan-validation path ran through `validate_v0_retry_bundle_v1.py`: PASS, result SHA `26f41cb486b85318ee61755f56654cc2e75a07023f43b638b445b40851705124`.
- Ledger-v2 accepted the correct pin and rejected a wrong new-attempt id and a wrong request SHA: test result SHA `9fe1479211784106ac34c80edbe21ef55c2fddc20fab4801eb67068cd23e062e`.
- Python syntax compilation passed for all four new tools.

Two earlier local test attempts are retained as negative engineering history: `v0retrytest01` stopped before a retry sidecar could be written because the first sidecar path design incorrectly used a server path; `v0retrytest02` passed semantic validation but failed the fixed local path-length ceiling. Neither was initialized or executed.

## Important review boundary

The validator exercised the real driver-v15 `validate_plan` path and the real ledger-v2 approval check. The runner-v6 production boundary has **not** yet been exercised with a real gate/policy-copy state machine through a replaced SSH `Popen`; Claude should treat that as a review target. No true retry execution request or policy-init draft exists. A future real retry still requires a fresh time window, a new bundle, independent Claude PASS, a locked policy entry, and explicit user approval.

Real `execution_policy.json` remains SHA `965e08d5288239e2fe588e7d8c1b2f66d8de7aa03d1459fd2afc6762f325b738`; no retry entry was initialized or opened.
