# AutoBot-only comparison candidate v0.1

Local preparation only. No server action occurred for this candidate. Both independent pending approvals remain false; no USER approval is supplied.

## Fixed scientific scope

- `model_scope=["autobot"]`; the original 151 frozen pairs remain byte-identical, with 1,463 unique target identities in total.
- Only AutoBot SceneView processing, NativeRoute construction and forward-boundary capture are invoked. Original exact comparison, read/model config, native_memory, CPU/32-true/B1/no-DataModule path are retained.
- `native_memory.py` remains byte-identical and imports the Wayformer **dataset class definition** at module import. It is not instantiated or processed in this scope. NativeRoute now imports only the selected model class. Wayformer model, tools, configuration and prior evidence are not modified; no Wayformer forward capture or comparison runs.
- Existing Wayformer config/source bindings remain as unchanged provenance and source-integrity checks. `comparison/plan.json` is unchanged historical CL50 provenance, not this run's controlling plan. The controlling plan is `comparison/COMPARISON_PLAN.json`.
- No first-scene observer or diagnostic tracing is included. A difference finishes the current scene's selected AutoBot targets, then returns `DIFFERENCES_BRANCH_3` / 3.
- `EXACT_MATCH_ALL` is accepted only with explicit AutoBot scope, exact 151/1463 saved counts, and completed identity closure. `full_dual_model_comparison_pass=false` is mandatory for AutoBot-only. The original fixed dual scope remains exactly 151 scenes, 1463 targets per model, 2926 total; arbitrary scope/count lists are rejected.

## Complete binding chain

`launch_once --mode real --execute` -> independent `USER_REAL_APPROVAL.json` (not provided) -> exact manifest + comparison-plan SHA + fixed model_scope/expected -> validation_entry -> prepare_stdin execution_binding -> unchanged namespace/worker dispatch -> compare_worker plan/scope check -> AutoBot native pipeline -> target events persisted before counts -> scientific report -> unchanged write_json/protocol -> remote fixed-scope acceptance -> local fixed-scope acceptance.

Pending real approval must retain entry=real_comparison, cases=[REAL], the final manifest/plan SHA, model_scope=[autobot], and exact expected counts. Prior dual-model approvals do not authorize this package. The plan itself is not authorization. Production permissions remain false.

## Resources and lifecycle unchanged

No change to profiles, scope names, namespace/process lifecycle, pidfd recovery, Landlock including verified /dev/null WRITE_FILE leaf, affinity, memory, swap, tasks, tmpfs, timeout, failure retention or report protocol. 8 GiB memory, swap 0, tasks 64 including threads, own single logical CPU affinity, private /tmp 256 MiB and /dev/shm 16 MiB. Worker 3600 seconds; local outer maximum 4560 seconds. Existing stopped REAL scope name is reused only if the unchanged preflight proves not-found; no cleanup of unknown processes.

Four fixed reports; each <=8 MiB, aggregate <=32 MiB, actual byte/SHA/final-frame validation. No server config change, dependencies installation, production ledger, persistent H5, training, predictions, checkpoint, GPU computation, retry/resume, or automatic validation-to-real chaining.

## Future command (NOT executed)

`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -B -S D:\Codex\2026-10-23\task-5\autobot_comparison_candidate_v0_1\launch_once.py --mode real --execute`

Output: this candidate's new `execution_real_attempt1`; must not exist. The launcher and transport parameters are the actual files in this candidate. No new server execution approval is created by local tests; their explicitly marked LOCAL_TEST_FIXTURE files can reach only a substituted outer transport boundary.

## Evidence and limitations

Local basic checks exercise syntax, frozen hashes/pairs, exact scope/count rejection, original dual scope, report serialization/protocol roundtrip, actual comparison loop with synthetic dataset/model interfaces, and real entry parameters through public host-key verification to STOP_BEFORE_SSH. SDK, native HDF5, deployed AutoBot and Linux behavior are NOT locally tested. Prior safety evidence applies only to unchanged safety logic; changed shared files contain explicit scope/count/binding changes listed in FINAL.diff and SAFETY_EQUIVALENCE.json.

Task E evidence for parent-reviewed AutoBot-first conditional authorization: v0.6 REPORT SHA 9d3751641bb6ad50be4427d28e811b22f6a03a7991e563c4993a73485d218e16 lines 29-33; v0.7 DECISION_RECORD SHA 7237dedebcae29d10a6c9a851b1cdb4a1608758ed3a68e91e1562b95db0b20b8 lines 21-23. This record neither approves server execution itself nor H5/training.
