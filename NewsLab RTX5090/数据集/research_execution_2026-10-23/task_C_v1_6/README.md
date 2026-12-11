# Task C v1.6 main-controller HELD-exception candidate

This is a local-only, non-deployed candidate.  It prepares the main batch
controller to coexist with the one exact, permanently charged HELD reservation
defined by Task D v0.12.  Production authorization and continuation are both
false.

The candidate does not copy Task D's exception predicates.  It hash-checks and
loads D's `held_exception.py`, then calls its exported
`validate_held_exception()` function.  The production candidate constructor is
locked to these D v0.12 hashes:

- checker: `8ad80b1232eeb9e6ec56520b83629c43ea69e846a77aea40bef308994fe60c87`
- binding: `31bc0e9f9758ba82bb42fd99a9357e0fe018155f0dffe995c83698ee513b059e`

If the shared checker passes, the main controller requires the live ledger's
in-flight bytes to equal the bound HELD reservation's full unwritten amount.
The disk gate is then evaluated as:

`df_free - charged_old_held_inflight - next_reservation >= 4 TB`

The old 1 GiB is therefore permitted only as the exact exception and is never
discounted from either the ledger or disk gate.  Any other unsettled
reservation, any changed bound field, event/evidence mismatch, or a present
output root is rejected by the shared D function.

The ordinary path remains unchanged: with no injected exception validator,
the controller still requires zero ledger in-flight bytes.  The CLI does not
wire or activate the exception in this candidate package.

See `INTEGRATION_DESIGN.md` for the future authorized wiring and
`test_artifacts/run_20261024T_main_controller_exception/RESULT.json` for the
isolated test result.

