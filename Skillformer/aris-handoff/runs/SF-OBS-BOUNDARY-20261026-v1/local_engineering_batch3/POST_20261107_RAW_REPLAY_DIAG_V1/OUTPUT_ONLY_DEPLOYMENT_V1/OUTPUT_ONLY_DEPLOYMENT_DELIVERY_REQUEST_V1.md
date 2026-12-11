# A4 output_only deployment · Claude review request V1

Contract **SF-OBS-BOUNDARY-20261026-v1**. Review the local deployment package for N20. Upload, launch and readback are **DRAFT** and require separate final binding and user approval.

| Evidence | SHA-256 |
| --- | --- |
| [Deployment manifest](MANIFEST_V1.json) | ed5de026c37959989212cfefa7e6c82540944d9039aceafddc7e9800904357b3 |
| [Per-file comparison against raw](RAW_TO_OUTPUT_ONLY_FILE_DIFF_V1.json) | b092fccad1427846bfe151f4a2959e906371553a6809387ea2c2d85c960fccc4 |
| [Codec-1 reuse condition 4 check](CODEC1_REUSE_CONDITION4_V1.json) | 69486b87d0050f48bf49561ba01abd0aaa3479da5c08f41211caff3a6f473437 |
| [Claude's delegated serial decision](../CLAUDE_A4_PARALLEL_DELEGATED_DECISION_V1.md) | 543fb6f7c70833884b8e010b8950a412e1bd24f6268817b92aab2f4b584665d6 |
| [Original native output_only plan](../../POST_20261106_A4_NATIVE_PREP_V1/DRAFTS_V3/output_only/task_plan.json) | b60feb6ea4e9171358174cc616e1be2ce9880388a6003e7d4eb1d2302acc2603 |
| [Upload draft](UPLOAD_DRAFT.json) | 534c13926bf131e0dff16ee51edd7003be3bf7e871c79f61fd9779ee4c5e3f15 |
| [Launch draft](LAUNCH_DRAFT.json) | ee160cf83c03aea8b41601103fca6e165d7c42528e3cada0d8c1b74a0bacc919 |
| [Readback draft](READBACK_DRAFT.json) | c70d18041f21520cd288aebe6599c0ced80fcea417e451b4466ac486144bfa85 |
| [Local validation results](../test-evidence/O18e5b469fdbc0c40/RESULTS.json) | d8393d0da81c9d1c39ca8132e4c35430738bfb9d74b3ed305596e6fe73c29170 |
| [Test entry point](../test_output_only_deployment_v1.py) | 08908574d35b463a8dc89675c172582caf1d10e50b6cf1f8600c766fcae0ab79 |

## Calibration and sequencing

The registered native definition supplies H=19,200 provisional updates, seed 1001, learning rate 3e-4, full observations and the `output_only_frozen_D` head. The task keeps 36,000 s, 60 s gate overhead, a 300 s launch handshake, 44 MiB output and a 60 MiB task return envelope. The cap is 7,168 MiB with a 2,048 MiB reserve. Startup and post-load each require at least 9,216 MiB free. The static upload draft keeps 120 s and 2 MiB. The independent output_only readback draft keeps the original 120 s and 64 MiB envelope. The separate N18 change to 300 s applies to the raw final readback.

Both arms pin the same amended native phase. Its preregistration SHA-256 is `b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6`. Trainer v4 and the accepted D0/V0 inputs and targets pins are identical to raw. The new stage v11 accepts only `output_only` and requires the calibration-only request and frozen-D head. Stage v11 validates the same accepted codec-1 checkpoint, provenance and completion. [Checkpoint loader](bundle/formal_training_boundary_v9.py#L179) sets evaluation mode and freezes parameters. [SceneModel](bundle/formal_native_model_v2.py#L103) keeps the codec in evaluation mode when the scene model trains, and [trainer v4](bundle/formal_s6_train_v4.py#L49) gives the optimizer only trainable parameters.

The codec-1 checkpoint SHA-256 is `6a315eaf34dd951f0a3efe08f3eb405ab3ca7edcd821645aba46965656157ae4`. Reuse condition 4 passes for the A4 scope check. The registered raw request and this output_only request both declare `not_confirmatory=true` and use `calibration_pilot`. The formal-grid manifest and actual cost check remain pending. Before formal grid execution, verify that neither A4 calibration run enters the grid and book their actual costs as calibration. The [condition 4 record](CODEC1_REUSE_CONDITION4_V1.json) pins the original five-condition decision, its fresh review, the Claude codec acceptance, and both arm references.

`MAX_PARALLEL_RUNS=1` governs A4. The v15 open and runner checks require a registered terminal raw readback and released raw occupancy before upload. Launch additionally requires ordinary raw `COMPLETE` on the identical native phase and exact uploaded output_only bundle, accepted role stores and accepted codec-1 predecessor. A registered `RUNNING_BY_READBACK`, unresolved or failed readback leaves the sequence blocked. A terminal raw training failure blocks output_only launch. Once the raw readback is registered and reconciled, finalization will follow the serial upload and launch approvals, and output_only readback will bind its own registered launch.

## Files compared with the raw rerun

The [comparison](RAW_TO_OUTPUT_ONLY_FILE_DIFF_V1.json) records every static file, task control, action plan and local chain file with both SHAs where present. The 39-file bundle retains 36 files byte for byte. The three replacements are:

| Raw bundle | Output_only bundle | Reason |
| --- | --- | --- |
| `a4_remote_stage_v10.py` | `a4_remote_stage_v11.py` | Exact output_only calibration stage and frozen-D identity |
| `a4_detached_supervisor_v7.py` | `a4_detached_supervisor_v8.py` | Invoke and bind stage v11 for the output_only task |
| `raw_rerun_artifacts_v1.py` | `output_only_artifacts_v1.py` | Verify the output_only head in the training result and preserve the existing curve and zeroed-gradient log checks |

Local common, gate and runner are v15. The detached remote helper is v9, detached wire acceptor v8 and training acceptor v3. Their changes bind the stage and result identity plus the registered raw predecessor. The output-only chain retains the existing process scan, watchdog, GPU, stderr, caps and one-shot rules. Common v14, its stage and raw artifact module stay pinned as local dependencies for validating the registered raw readback. The three task controls and three action plans are separate output_only artifacts. The older native draft projection had no device or role freeze binding. The new task projection uses the paired raw role freeze and registered `cuda:0` with authorization disabled and expiry null.

## Local validation

Ran `python.exe -I -B test_output_only_deployment_v1.py`. The real stage v11 preflight hashed the pinned local codec artifacts and reported no array reads or GPU use. It refused the raw stage and a changed codec SHA. On policy copies the real gate and runner reached injected SSH Popen for upload, launch and readback. Four injections include a readback refusal for a raw-head completion. The successful synthetic terminal readback reconciled on a copy. The live raw-occupied snapshot refused output_only upload and a synthetic terminal raw failure refused launch, both before Popen. The synthetic raw terminal states exist only in test policy copies.

The live policy and preregistration bytes were compared before and after the test. The three delivery plans remain DRAFT. Zero real SSH connections were made. The separate `read2-final-20261105-hold` remains active.

Please review the stage and frozen decoder bindings, reuse condition 4, the serialized predecessor checks, the per-file differences and test coverage. Record the verdict, reviewer identity, model family and whether the review is fresh.

