# Task D production ego validity | Finding for CL812 scoring
Tier 3 - Treating a nonbinary raw validity value as valid could change the registered scoring population. [C01][C09]
Action: read-only

**Verdict: unresolved for this batch.** Task D identifies the production entry and configuration. The Task C release identifies the packaged adapters. The velocity adapter checks a Boolean *copy* of the standard converter’s output and writes back velocity. It does not assign the original validity field [C06][C14]. No production-bound source or enforced raw-domain schema for the imported track constructor was recovered. There is no observed nonbinary value in the records reviewed. [C02][C03][C06][C07][C09]

## Production identity and limits of the evidence

On October 23, 2026 worker PID 4092049 ran the full Task D conversion on host 243. The launch record links the process to its runtime logs and records completion. The actual configuration, lines 17–24 and 33–47, binds the ordered input list, scheduler entry, scheduler configuration and output directory. The final reconciliation reports 2,915 successful identities. The run manifest specifies 81 frames with the anchor at frame 20. The final reconciliation’s stderr summary names scenarionet.converter.nuplan.utils in a route-correction message; it establishes the module name in the run, without authenticating its file contents. [C02][C03][C04][C05][C08]

The local Task C production_entry.py and production.json independently hash to the two values in the actual config. The two local adapter hashes match Task C’s package manifest; the backward-velocity adapter is also identified in its source provenance. The Task C handoff predates deployment. Task D’s recorded entry and config digests do not transitively hash Python imports. Thus the package is positive evidence for the intended implementation, while the exact loaded helper and external dependency revisions remain unverified for this PID. Full SHA-256 values and numbered code excerpts are in the adjacent local readback and claims below. [C02][C06][C07][C11][C12][C13][C14]

## Source trace

| Operation | Evidence and implication |
|---|---|
| Construct the anchor | production_entry.py lines 14 and 110–115 call build_converted_anchor for each registered row. In anchor_81_adapter.py lines 62–66 and 83–104, the candidate checks length, timestamps, tokens and anchor, calls convert_nuplan_scenario and checks output length. These checks concern frame identity and count. [C06][C11][C13] |
| Initialize and assign ego validity | anchor_backward_velocity_adapter.py lines 35–39 delegates to scenarionet.converter.nuplan.utils.convert_nuplan_scenario. It receives an already constructed track. The retained code does not show that callee’s allocation dtype, default initializer, observed-step assignments, missing-step or padding branches, or later overrides of the ego track. A version string supplied as a function argument does not identify imported source bytes. [C06][C14] |
| Apply the V3 override | In the same file, lines 8–26 select metadata.sdc_id, take state.valid as an array and cast to bool into a local variable. Adjacent pairs over frames 0–80 must be truthy for that path to return; even a finite raw value of 2 passes this check. This is a consequence of the code, not an observation on the batch. The zero initializer, first-frame copy and write-back are for velocity. Lines 26–33 update velocity and its metadata; the original validity array receives no assignment here. [C06][C14] |
| Materialize and serialize | anchor_81_adapter.py lines 100–104 call SD.update_summaries, to_dict and SD.sanity_check. No bound implementation demonstrating a binary-membership check or a normalization at those calls was recovered. production_entry.py lines 111–115 serialize the materialized dictionary with pickle.HIGHEST_PROTOCOL and write it through the guarded writer. That call does not impose a field-specific binary domain. [C06][C11][C13] |
| Reach scoring | The existing CL812 trace follows the actual CL447 dev-v1 writer through the loaded CL133 base: source validity enters the last channel, the future target mask is selected separately, and the object-mask Boolean casts do not apply to the returned target mask. The hard-linked H5 dataset is read as an array. The score reader checks shape and finiteness and then casts the first 30 entries to bool. The earlier-build equality result, matched F3 validation and smoke Boolean check do not establish raw binary membership across all scoring windows. [C01][C09][C10] |

## First missing link and exact retrieval request

**Execution identity:** after the authenticated scheduler entry’s import at line 14, the first missing runtime binding is the resolution of anchor_81_adapter.py for the full conversion. The two packaged adapters have recoverable bytes; request the contemporaneous deployment checksum or import/environment manifest linking them to PID 4092049. **Value construction:** even granting those packaged adapter versions, the first unproven semantic step is the standard converter’s construction of the ego track before the V3 override. No exact batch-bound lines can be attributed to initialization, default/padding values or observed-step writes at that point. [C02][C04][C06][C14]

The Task C production-entry/ScenarioNet integration custodian holds the package; the Task D production owner holds the deployment and launch record. On 243 the recorded package directory is /mnt/disk1/thsxw/unitraj_av2_v1/code/task_C_cross_stage_ledger_v1_0/. The intended sibling files are anchor_81_adapter.py and anchor_backward_velocity_adapter.py. Ask for the original environment/module-resolution record for the dev worker, then the file actually resolved as scenarionet/converter/nuplan/utils.py, its transitive ego-track allocation and assignment helpers, and the matching MetaDrive ScenarioDescription implementation for materialization, summary updates and sanity checks. The external package’s absolute install root is unknown. The run-specific stdout and stderr locators are under /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_dev_conversion_2026-10-23_v1/logs/ (dev.stdout.log and dev.stderr.log). A matching immutable environment image or audited deployment manifest plus matching source can supply the same chain. [C02][C04][C06][C08]

For closure, those records must show that every route to the serialized ego mask preserves a Boolean dtype or numeric values in {0,1}, including initialization, missing states, observed frames, overwrites and materialization [C01][C09]. Until then the mask item remains open for the second access. This finding supplies no F3 or scoring release. [C01][C09]

## Records and scope

Premises: Task D actual config, dev manifest, worker detachment, execution status and final reconciliation; Task C package, manifest and source provenance; CL447 writer identity and the existing CL812 writer-to-consumer handoff. Sources in task-4 are cited by absolute path and full computed digest in TASK_C_SOURCE_READBACK.txt. The original delivery-root copy of the package checksum manifest agrees with the task-4 copy. Local chat-index and dated-session locator searches yielded no authenticated Task C/D import or dependency record. The unavailable originals are identified above; this is a finding about the material recovered, not an assertion of destruction or absence at source. [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10]

The dispatch digest matched its adjacent PASS before work. The first submission required one sentence-level evidence tag. This revision adds that tag. Local source and record reads, metadata hashes, document writes and the prescribed v6 delivery check were used. No scenario, H5 or label payload was opened; no server call, conversion, new test or scoring operation was performed. [C01][C15]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/DISPATCH_TASK_D_VALID_SOURCE.md | f8b45e3e2413ea3f0462bda9bfac5881857f3a4bf3eaaf8e1cbe81c8a9d47b9b
C02 | sha | task_D/config/dev_conversion.actual.json | 3321a2cbc7fb3b73b261a120bcd4aea78b0cc8271a007bedd51b1c735f916d8e
C03 | sha | task_D/reports/server/dev_production_manifest.json | 9b5e688bee2d7602aa7d32846726d173420bd2b35a6f9c1265df2e076fc40fe4
C04 | sha | task_D/reports/DEV_SSH_DETACHMENT_2026-10-23.json | f5d99c8bb3876948c9c78241825b1952b33c7d2d4098b7a39d425dffce5abe0e
C05 | sha | task_D/reports/EXECUTION_STATUS_2026-10-23.json | 14f78740d48e5119e0a43a4c3163f84d14e4cd480696ea01bdbeac38a1ae02a4
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/TASK_C_SOURCE_READBACK.txt | 0fb69d38c309d86de790c168dc0db3688c4326372876586bd8d858e40767275b
C07 | sha | task_D/HANDOFF.json | 45f29801821d4b64964bd9efe47ff38313910fda3ef208543f67079d1273b53c
C08 | sha | task_D/reports/server/dev_final_reconciliation.json | 439d5f60adf403cad4342473d3698986c2ba00009aafa53223945339cfc8fe56
C09 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md | 46e847c63817555d1de88b3948c1d5b191ad84789388a74b7e020ef15e463974
C10 | sha | cl447_wayformer_train_h5_build/evidence/s14/real/real/h5/dev-v1-wayformer-full/writer_identity.json | 797a9941e6793ba47499e1632feb4a8514d635fa3349f960f0f66e66a8bfc2b5
C11 | output | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/TASK_C_SOURCE_READBACK.txt | regex 550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae | exactly 1
C12 | output | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/TASK_C_SOURCE_READBACK.txt | regex 1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3 | exactly 1
C13 | output | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/TASK_C_SOURCE_READBACK.txt | regex 96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076 | exactly 1
C14 | output | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/TASK_C_SOURCE_READBACK.txt | regex d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7 | exactly 1
C15 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/CLAIMS_DISPATCH_TASK_D_VALID_SOURCE_3.txt | 445acbddb5ed1d3ea6d5a3cb3259fb79d792b0464700b2eab5ddf28286ba27a0
```
