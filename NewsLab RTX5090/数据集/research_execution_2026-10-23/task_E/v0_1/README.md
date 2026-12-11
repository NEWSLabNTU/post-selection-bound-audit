# Task E v0.1 — two-model native H5 cost pilot

This directory is the Task E request and analysis package. Task E does **not** run
production conversion or H5 writing. `pilot_request.json` is consumed only by the
Task D scheduler after the Task A and Task C handoffs satisfy every declared gate.

The pilot produces one retained native AutoBot H5 cache and one retained native
Wayformer H5 cache from the same stratified training-anchor selection. The model
eligibility configurations remain independent, so the two caches may have different
target counts.

## Files

- `pilot_request.json`: gated request bound to A/C and ready for D once its deployed
  smoke test passes.
- `anchor_binding.json`: verified binding to Task A's immutable 32-anchor manifest,
  target totals, identity checks, and registered cost-stratum coverage.
- `autobot_pilot_config.json`, `wayformer_pilot_config.json`: native writer
  configurations pinned to the inspected UniTraj shapes and protocol settings.
- `inspect_native_h5.py`: read-only H5 layout, target count, byte, and per-anchor
  analyzer to run after Task D finishes each native writer.
- `build_budget_table.py`: joins the measured cost data to Task A's normalized count
  table and applies the registered first-feasible-step rule.
- `a_count_contract.schema.json`: the exact normalized count handoff expected from A.
- `d_execution_contract.schema.json`: the execution evidence expected back from D.
- `STATUS.md`: current readiness and blocker summary.

## Non-negotiable execution constraints

- Server writes stay below `/mnt/disk1/thsxw/unitraj_av2_v1`.
- Task D is the only production runner. E never calls a writer directly.
- The D scheduler must invoke the Task C production entry point so the run enters
  the same ledger as other production work.
- One writer process and one internal worker are used. Thread environment variables
  are all set to 1. No GPU or training command is allowed.
- Pilot H5 files are retained. Deletion requires a separate explicit approval.
- No confirmation/sealed20 trajectory or outcome is read.

## Analysis sequence after D completes

1. Run `inspect_native_h5.py` once for each cache tree.
2. Assemble `execution_result.json` under the D contract, including stage snapshots
   for ScenarioNet, index, staging, active writer output, completed H5, and actual
   coexistence peaks.
3. Run `build_budget_table.py` with Task A's normalized counts.
4. Publish the measured cost report, the eight-row budget table, and update
   `HANDOFF.json` without deleting the pilot files.

