# Codex review request: step-2 preparation (v1)

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-09. The user relays this
request to Codex ("有需要复审的由我发给codex"). Please record your model identity and effort in the reply; the
review is cross-family relative to the author.

**Scope.** Read-only review of local preparation files. Do not run training, connect to the server, edit any of the
files below, the contract, the preregistration or any policy entry. Tests of the two tools already ran on the lab
server (records below); you may read their records. Nothing here is executed against real data yet: the diagnostic
batch `a4_diagb_task_1109` is still running and has not been read back.

**What the reviewer must not decide.** Protocol choices are the user's: the grid options (L-a/L-b/L-c, Q-a/Q-b),
the extra stability checks, the selection rule when a seed fails, the recorder retention, the batch split. Point out
errors, gaps, unstated assumptions and conflicts with the registered text; do not pick among the options.

## Files (paths relative to `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/`)

| File | SHA-256 |
|---|---|
| `POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V1.md` | `1dbc7692696c2183056b98180ee8acb69255fc9263bb578c9a8928aeb1e9eb42` |
| `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V1.md` | `e7d4362957b1f68472d4ac4d771a16917c3f9351695ba7b14f5e7835a6afc591` |
| `POST_20261108_DIAG_BATCH_V1/compute_u_v1.py` | `1b584ecb8deda2f6bed934cd735e404eacbf1d50ee430994da9c1873d7444d2a` |
| `POST_20261108_DIAG_BATCH_V1/test_compute_u_v1.py` | `772add486030fc63b3d847995e7166e81dea797b92ac98f9c6133c26289d4b98` |
| `POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v1.py` | `94f4662808a5c7e1e5945611b6428b0d83e74cf7d5dac6c435e04747b8b38f59` |
| `POST_20261109_STEP2_PREP_V1/test_estimate_grid_budget_v1.py` | `447142140f2f267e56a21ca93b5441b71fdb469b9fff2d1f6054e6bd889236b4` |
| `POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V1.md` | `1ab681dc14340a1ff54589fe73f286910cf548d3c9bd71f5dfcff6617353a5a5` |
| Server test record, both suites: `POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/e1900/METHOD_RECORD.json` | `c43aff224d9924520264da70d79e3f076ea75cb93c1e70291ca8e1c312b98e42` |
| Earlier compute_u server test: `POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/u1031/METHOD_RECORD.json` | `8f4f9b03b01e22728a619918ec22ccfd6039ff3a009d629b60629cb95f343668` |

Reference (read, do not change): `aris-handoff/config/preregistration.json` (`0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524`),
`aris-handoff/AMENDMENT_REQUEST.md` (`c9f3a0c37b398f92d78813bb84de4f7bea045653b48c703ab4b9dce1dc067c37`; the 2026-11-08 entry, sections 3.4 and 4, and the
2026-11-09 pointer entry), the readback acceptance `POST_20261108_DIAG_BATCH_V1/a4_detached_accept_v14.py` (selection,
`diagnostics_check`, `complete_run`), `POST_20261108_DIAG_BATCH_V1/stabilization_artifacts_v6.py` (prefix curve shape),
`POST_20261108_DIAG_BATCH_V1/formal_training_boundary_v15.py` (formal gate, lines 225-245),
`POST_20261108_RAW_STAB_DIAG_V1/formal_s6_train_v6.py` (line 476 LR whitelist; result fields),
`POST_20261108_RAW_STAB_DIAG_V1/formal_native_model_v4.py`.

## Questions

1. **compute_u_v1.** Does it implement the registered `updates_U` text exactly? Check: the candidate set, the
   strict `< 0.01`, the 0.75 t_k point, the "both runs" requirement, no interpolation, the negative-improvement
   disclosure, "U undetermined", and leaving the stage-2 budget bound to the user. Does it bind to the readback's
   pins correctly: SHA of the returned curve, the readback row's validations, gate pass, COMPLETE, seed 1001 and
   head identity? Are there inputs the readback can produce that it would accept wrongly or refuse wrongly? The
   readback layout is `ATTEMPT<n>/SUMMARY.json` (`verified` = accept_readback's result) and
   `RETURNED/<run>/prefix_curve.json`.
2. **estimate_grid_budget_v1.** Are the measurements and the model sound for the stage-2 rule? Consider: failed-run
   rates; the `run_id[1:4]` head mapping; utilization with parallel admissions; and the stated assumptions (joint
   at the output_only rate; 21 evaluations at any U; every run completing). Are the grid counts
   (54 + 9 + 9) right for the registered design?
3. **STEP2_AMENDMENT_DRAFT_V1.** Are the quoted registered values and line references accurate? Does any branch
   silently change a registered rule beyond what it lists? Is the list of values to synchronize complete: grid,
   joint point, fallback order, A4 description, code whitelist, attention key? Do the risks and disclosures match
   amendment section 4 and section 5?
4. **FORMAL_GRID_CHAIN_DESIGN_V1.** Are the gaps C1-C9 real and complete? Is anything missed that would block a
   formal grid run on the existing chain? Does the batch split (3 q batches of 21, codec-2 after per-q selection)
   conflict with any registered rule? Is the selection-with-failed-seed question correctly identified as a
   protocol gap, rather than settled by the registered text?
5. **READBACK_CHECKLIST_V1.** Is the order safe? The order is: stop the warmers, then the clock, then probe and
   VPN, then readback. Does any step lack its precondition?

Please end with `VERDICT: PASS` or `VERDICT: BLOCK`, with numbered blocking items (file, line or section, why, and
what would fix it), then non-blocking notes.
