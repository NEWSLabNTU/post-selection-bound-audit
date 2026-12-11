# CL829 GPU v4 r2 target acceptance plan addendum

Tier 1 - A wrongly bound send or incomplete recovery could exercise the wrong scope or hide the first failure. Preserve the reviewed package, binding record and raw rehearsal outputs [C01][C03][C05][N01].
Action: none

This adds the entry and closeout checks to the earlier GPU target plan. The v4 ruling accepts the auditor and its local regression evidence. The new checks use the real sender and pinned transport logging with a local subprocess substitute. Target writes, card use and actual target checks require a separate ruling [C01][C02][C03][C04][C05][N01].

| Property and source | Actual checker | Fixture outcomes |
|---|---|---|
| Send the accepted manifest and exact request, config, outer argv and auditor. Expected bytes derive from the accepted manifest [C01][C06]. | Sender validates every member, passes the loaded program bytes to the bound transport, and invokes the exact outer argv after preflight. Local checker intercepts the actual logging transport's subprocess arguments and stdin [C03][C05][C07][N01]. | Substitute receives byte-identical stdin and the planned argv. A replaced package, changed program byte, outer arg, config byte or auditor byte gives zero transport calls [C03][C05][C06][N01]. |
| Prove host, card, tools, source inventory, fresh roots and real NAS before the candidate starts. Expected facts derive from the ruling, accepted config and packet [C01][C02][C06]. | Sender calls nvidia-smi first. The read-only gate checks the configured writable mount source, type and target at the mount, replica parent and bound H5, then immediately execs the candidate [C03][C04][C05][N01]. | The fixture's matching mount reaches the candidate branch. Changing only the source or removing the mount row returns before candidate exec and readback [C04][C05][N01]. |
| Preserve one bounded child run, terminal status and actual readback. Budgets and required fields derive from the ruling and the accepted target controller [C01][C08]. | Sender checks attached and durable exit agreement, exact audit inputs, GPU assignment and residuals, private IPC and management settings. Collector reads only the four named files and relevant runtime evidence [C03][C04][C05][N01]. | Obtain all evidence and preserve the raw bytes. Independently drop trace, introduce a GPU PID or private IPC residual, change the settings readback, return a nonzero transport status or time out. Each case stops at first failure without a second send [C03][C05][N01]. |
| Route scope-checked evidence to separate device review. Expected result derives from the accepted auditor and ruling [C01][C09]. | Execute the packaged CLI on the collected bytes and retain its stdout, stderr and JSON. Check final disposition in the same sender entry [C03][C05][N01]. | Matching evidence yields SCOPE_CHECKED_DEVICE_EVIDENCE_REVIEW_REQUIRED. Removing only the trace exit while keeping the new trace hash bound leaves the target receipt ready, but the actual auditor refuses [C03][C05][C09][N01]. |

Record the plan digest and passing claim receipt before running the substitute. The rehearsal exercises local byte binding, routing and rejection under fixtures. The installed tools, actual mount stability, process and device effects require target evidence [C01][C04][C05][N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v4\RULING_CL829_GPU_V4_LOCAL_ACCEPT.md | 43f20572bf38f43422ba84ac2018f7a225c40c4abd1ff77b5e4a114c5c091350
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\GPU_BOUNDARY_V2_ACCEPTANCE_CL829.md | cc96ba6d9b04aeffdc44275246e77bdae968cffdfe33771069d3bcd13c567e4d
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\run_gpu_v4_r2_scope_118.py | 2354684a53a73e62ec64df6d4cadca6e09d2873238e75c7cc523710a03d24c6c
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu_v4_r2_target_boundary.py | e9073994347102473bfdb58b09e5a8c67839ff45c0c620f2d2a1391574eb9ee1
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\check_gpu_v4_r2_integration_local.py | 94e63d795ce0da5216dfc1f07e8274f4137e312fc7fb3b706044f8df2ac84436
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\manifest.json | b95cfae9670a0328a177108798be5a882097d6ff47dd7f4fd04705f3588a680d
C07 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\candidate_remote_program.py | 33cfabf822a9354d6a5a1b064a89084d91f7dc9114e2d446803dda990bfc674f
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\audit_gpu_boundary_v4_r2.py | 9cba6abdd215246482e1481773674eaf002ba263ab74097003170bf2e84518c4
N01 | nocode | Local rehearsal status and planned target evidence
```
