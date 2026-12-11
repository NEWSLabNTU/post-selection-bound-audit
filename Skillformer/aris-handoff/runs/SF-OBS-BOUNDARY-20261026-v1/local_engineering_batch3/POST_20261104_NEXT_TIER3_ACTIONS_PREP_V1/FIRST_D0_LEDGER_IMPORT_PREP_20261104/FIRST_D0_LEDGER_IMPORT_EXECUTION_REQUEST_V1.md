# First historical D0 ledger import execution request V1

Status: **NOT AUTHORIZED — explicit user approval required**.

## Requested local action

Authorize exactly two local, append-only D0 ledger transitions for `2021.05.14.00.01.18_veh-30`, using attempt `first_d0_extract_v1_20261031_attempt1`:

1. authoritative revision 346 / `NOT_STARTED` -> revision 347 / `RUNNING`;
2. revision 347 / `RUNNING` -> revision 348 / `ENGINEERING_ACCEPTED`, pinned to receipt SHA `a93bf387a169ae983a37c50878f4955fdcece636071cf383a93e107d9ea7fe3a`.

The fixed original extraction bindings are request SHA `51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79` and policy SHA `f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223`.

## Exact production targets

- `.../ledgers/D0/transition_000347.json`
- `.../ledgers/D0/ledger_revision_000347.json`
- `.../ledgers/D0/transition_000348.json`
- `.../ledgers/D0/ledger_revision_000348.json`

All four targets are currently absent. Each JSON transition will be canonical and timestamped only after approval. The unchanged ledger tool opens outputs in exclusive-create mode, so it cannot overwrite an existing revision.

## Preconditions and stopping rule

- Recompute the current ledger, receipt, and tool SHA values and confirm all exact matches.
- Confirm all four production targets remain absent.
- Run transition 347 once. If it fails, stop; do not run transition 348.
- Recompute revision 347 SHA, then run transition 348 once.
- Any refusal or mismatch stops the action without retry, cleanup, overwrite, or workaround.

## Boundaries

This is local metadata-ledger work only. It does not connect to the server, read arrays or other real data, modify `execution_policy.json`, run V0 retries, refresh/execute read-2, freeze K, unlock A4, use a GPU, or start training.

The local dry run using the real receipt completed successfully; see `LOCAL_DRY_RUN_REPORT_V1.md`. The formal D0 ledger remains unchanged pending approval.
