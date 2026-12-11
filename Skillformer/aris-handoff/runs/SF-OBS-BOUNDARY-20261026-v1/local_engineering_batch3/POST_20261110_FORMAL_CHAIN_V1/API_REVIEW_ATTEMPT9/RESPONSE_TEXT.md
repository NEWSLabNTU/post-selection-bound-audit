VERDICT: BLOCK

The block is on step 4 (launching BATCH_LIVE4) only. I found no defect in the diff as shown, and steps 1–3 can proceed as sequenced.

## BLOCKING

**1. Nothing shows that the real stage and trainer accept the evo paths, or that they read from them.**

- **What the evidence covers:** plan validation (local logic check) and remote v16's launch gate (evo241 a–f).
- **What it does not cover:** test (a) launches a stub stage. The bundle-side code that consumes the paths is unchanged and has never seen an evo path.
- **Why the risk is concrete:** remote v16 needed this patch precisely because it confined role roots to WORK via `own_root`. The same pattern may exist in `a4_remote_stage_v17r.py`, the trainer's request validation, or `a4_action_remote_v7`; I can't see those files. If it does, the first evidence is a failed LIVE4 attempt, costing ledger attempts and window time.
- **Silent no-op risk:** `policy_<run>.json` and `task_spec.json` are not evo-mapped in prepare. The logic check counted `/home` role paths only in the request. If the stage takes its data root from either of those files, the run would still read the HDD with every check green.

Checks that clear this (none needs GPU0, so they can run while qraw1002 finishes):

- Read the bundle-side stage and trainer and confirm that the path they open for D0/V0 comes from the request's role-manifest paths. Confirm that no `own_root` or WORK-prefix check applies to those paths.
- Grep the prepared `policy_<run>.json` and `task_spec.json` for `/home/thsxw/skillformer_obs_boundary_v1/a4_roles_`. For any hit, identify the consumer.
- Confirm that accept v15 and `classify_attempt` do not compare returned provenance paths against WORK-form expectations. Otherwise a finished run fails at readback.
- If an existing entry point allows it, run the real stage's request validation and dataset open against an evo-form request in a selftest root.

## NON-BLOCKING

1. **The docstring in `derive_site241_v2.py` is false.** It says "qraw1002's live plan (WORK role stores) stays valid under the new code".
   - The plan itself says the new code refuses that plan by chain SHA.
   - Independently, `rebuild_plan` now always emits evo role stores, so a WORK-form member's rebuilt launch plan would not match its recorded one.
   - The script's default `DST` is the live `RERUN_V1_241`, so a no-argument run before qraw1002 is terminal breaks its readback path.
   - Fix the sentence. Tighten step 3 to "only after `amended_state` shows qraw1002 terminal", not just "after its readback".

2. **Step 3 overwrites the only code that can verify LIVE3 records.** The classify suite shows terminal readbacks are re-verified later. Before overwriting, keep a copy of the pre-v2 folder. The logic check used LIVE3 STATE1, so also re-run it with staging code on the actual post-readback amended state, which is what LIVE4 will be built from.

3. **The WORK-form acceptance in `task_config` is unreachable under the new chain.** Prepare and `rebuild_plan` emit only evo, and old plans are refused by chain SHA. It is harmless, but requiring the evo form only would be simpler and would match actual behaviour.

4. **Test (e) passes because the swapped directories don't exist, not because the branch checks the pairing.** Plan validation pins the exact roots, so this is acceptable. Requiring `(path.parent.name, path.name)` to be one of the two real pairs is a one-line tightening if you want the test to exercise code.

5. **Test evidence is split across two runs.** The sup15, classify and siteiso tallies come from e241t1; e241t2 re-ran only evo241 and site241. That is fine if only the two test files changed between uploads; say so in the plan. The evo241 docstring also says it runs "every test" of sup15, but it runs only the Dispatch tests.

6. **`test_site241_v1.py` shows as a whole-file diff.** Only the `c.BUNDLE` line differs in content, so the rest is probably a line-ending change. It is harmless and consistent with the "four files differ" claim.

7. **Re-run `verify_roles241_v1.py` (32 s) immediately before the LIVE4 launch.** Hours will pass since the 08:15Z verification. The evo removal must now wait until all LIVE4 attempts are finished.

8. **Check throughput early in the first LIVE4 run.** Confirm the trainer is out of D state and near the 243 rate. Codec roots and outputs remain on `/home`, so the role stores may not be the only HDD dependency.

## What is correct

- **`evo_roles`:** it maps only strings under `WORK/<one of the two stores>/`.
- **Scope of the mapping:** the request, the plan's role stores and `rebuild_plan` all use the same mapping, and nothing else is touched.
- **Mixed or foreign roots:** all are refused by the exact-equality checks in `task_config`: D0 evo with V0 home, `/home` roles with an evo request, evo roles with a `/home` request, and an evo-like root elsewhere.
- **Remote v16 branch:** it admits only `EVO_DATA/<store>/{D0,V0}`.
  - `resolve() == path` rejects any symlink or `..` in the path.
  - Deeper or foreign paths fall through to the unchanged `own_root`.
  - Subdirectories still go through `plain_directory`.
  - All refusals happen before `write_files` or the spawn.
  - The literals match those in common and in the test.
- **Data identity:** the manifests and policy records are the same, and the copies were byte-verified today (4 manifests, 5219 files, 23,847,443,192 bytes, no mismatch).
- **Sequencing:** it keeps qraw1002's readback valid as long as step 3 waits for the terminal readback.
- **Review checklist:** hyperparameters, loss, splits, metrics and seeds are not touched by this change.