VERDICT: BLOCK
REVIEWED_INPUT_SHA256: 4c74dd98fc7c6a3afae6364bc32c3e39ad199e67b4db20a34b631ff3c83546b2

BLOCKING

B1. The detached SSH payload does not include the import closure required by artifacts v8.

Source: [a4_action_runner_v25.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CHAIN_S2/a4_action_runner_v25.py:35), SOURCES and payload_for.

The payload injects stabilization_artifacts_v8 before the supervisor and remote reader, but does not inject failure_kind_v1 or formal_data_boundary_v3. Artifacts v8 imports both; failure_kind_v1 also imports formal_data_boundary_v3. The remote command runs isolated Python with -I and an empty reconstructed environment. The payload neither adds the uploaded bundle to the import path nor loads these dependencies from it. Consequently, the packaged detached bootstrap cannot reliably import its own approved modules and, in the intended isolated environment, fails before remote.run. Static upload uses a separate payload and is not affected by this particular defect.

Include the approved dependency closure in the pinned bootstrap, in dependency order. Add a local regression that actually executes the generated bootstrap in an isolated interpreter, replacing the final remote action with a harmless stub. Importing the modules through the project's test path or feeding the payload to a process that simply exits does not test this property.

B2. C7 passes a null marker to a remote reader that requires the original launch marker.

Source: [a4_action_runner_v25.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CHAIN_S2/a4_action_runner_v25.py:205), run, config_for, target_identity, and record_result; [a4_detached_remote_v17.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CHAIN_S2/a4_detached_remote_v17.py:144), bind and evidence_readback.

The evidence-readback branch obtains evidence_target but sets marker to None. config_for carries that value into config.target.marker. evidence_readback then calls bind on launch.json and state.json; bind requires their marker to equal the supplied target marker. A valid launched task has its actual non-null launch marker, so this path rejects valid evidence before returning it. The result-recording branch repeats the null-marker choice.

Recover and validate the original locked task marker consistently for C7 execution and result verification; retain the remote identity checks. Add a regression through the actual runner/configuration and gate result path using a valid terminal launch and a representative evidence reply. The existing direct remote-reader fixture supplies a correct marker itself and therefore does not catch the runner defect. The recorded walk's injected transport failure also cannot establish successful C7 operation.

B3. Continuation validation re-runs launch admission against a ledger that the launch itself has already changed.

Source: [a4_action_common_v25.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CHAIN_S2/a4_action_common_v25.py:222), prepared and task_config; [prepare_step2_v1.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/prepare_step2_v1.py:140), build.

task_config reconstructs prepared files by calling prepare.build. For a continuation, build reads the current ledger, requires no pending launch and launchability, and derives the continuation history, version, and next attempt from that live state. The runner registers the launch before transport, making the selected rows pending. Subsequent plan validation, including result recording and readback validation, reconstructs the same preparation and now refuses it. Later ledger transitions also change the inputs used to reconstruct the supposedly frozen preparation.

Separate validation of the immutable prepared continuation snapshot from admission of a new launch. Result recording and readbacks must validate the original approved request and history snapshot without requiring those rows to remain launchable. Fresh launch admission must still compare that snapshot with the current ledger and reject duplicate or stale launches.

Add an end-to-end continuation regression through registration, launch-result recording, stage-1 readback, C7, and bundle construction. Verify that the frozen plan remains valid after each legitimate transition while a second launch remains refused. The static pre-launch continuation check does not close this lifecycle defect.

B4. The execution chain drops Tier-B rulings that the generator and ledger require for registered-OOM continuation.

Source: [a4_action_common_v25.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CHAIN_S2/a4_action_common_v25.py:480), check_ledger_admission; [a4_action_gate_v25.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CHAIN_S2/a4_action_gate_v25.py:235), ledger_step; [prepare_step2_v1.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/prepare_step2_v1.py:175).

The generator accepts per-row continuation rulings, and check_ledger_admission has a rulings parameter. However, the executor/gate/runner admission path does not supply those rulings. The runner's register_launch and the gate's subsequent ledger operations likewise omit them. Thus an otherwise eligible registered Tier-B OOM continuation is classified without the ruling that authorizes its retry, or its later history cannot be validated consistently.

There is also a related generator issue: continuation build calls led.state for every plan row before skipping unlisted rows, while it permits rulings only for listed rows. A previously retried and settled Tier-B row can therefore prevent preparation of a later batch that does not schedule that row.

Carry the validated, pinned rulings through all relevant admission and ledger transitions, and resolve the unlisted-row validation mismatch. Do not manufacture an OOM classification or weaken the schema's retry restrictions. Test the complete chain for REGISTERED_OOM allowing its permitted retry, NOT_OOM refusing it, exhaustion refusing another retry, and a later batch that omits an already settled Tier-B row. Direct ledger tests that explicitly pass rulings do not test their propagation through the chain.

B5. The U-bundle builder cannot resolve accepted requests distributed across multiple preparation outputs.

Source: [build_u_inputs_v1.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/build_u_inputs_v1.py:45), build, especially the request lookup at line 94.

The builder accepts one prepare_out and resolves every accepted last attempt's request exclusively from that directory's local/requests_by_sha. Each preparation emits requests only for its own batch_rows. After five rows complete in one batch and the remaining row completes in a later batch, neither preparation contains all six accepted requests. The ledger and evidence may be valid, but bundle construction fails. A retry that changes a row's accepted request has the same problem.

Resolve each request from its corresponding immutable preparation/entry, or accept an explicitly verified collection of preparation outputs. Preserve the attempt's exact request-SHA check; do not require manual copying or hand-filled evidence. Add a multi-batch regression that reaches compute_u_v4 input construction with five accepted rows from the first batch and the sixth from the second, including a permitted retry variant. The current same-preparation fixtures do not establish this required lifecycle.

NON-BLOCKING

1. Review and integrity scope. I read the complete input and the additional derived modules, tests, walk, walk record, and supplied server-test record requested for this review. All 17 source-file hashes in REQUEST_RECORD.json and all 24 entries in P2A_REVIEW_FILES.json matched the files checked. I independently reproduced the four derived chain files in memory from their named predecessors and derive scripts; all four matched their submitted bytes. This establishes derivation integrity, not functional correctness of the resulting chain.

2. Test evidence. The supplied t241p2f1 record reports 16 ledger, 3 preparation, 6 U-builder, and 3 chain tests passing. I did not rerun server tests or execute SSH, VPN, training, or network commands. The passing records are compatible with the findings above: key fixtures exercise components directly or inject transport failure instead of exercising successful bootstrap, runner-produced C7 identity, and multi-batch continuation. Resubmission needs regressions at those interfaces, not merely another run of the unchanged suites.

3. Certified historical view, self-check section 2.4. Reusing the narrowly scoped v5.4 original-task certification view for the historical occupancy check is acceptable in principle. It is a derived view, not permission to rewrite the historical policy or to release arbitrary unresolved tasks. The original-task identity, certification pins, and applicable full evidence checks must remain intact. I found no independent blocker in that bounded deviation.

4. Sharing boundary and coexistence. The separate step-2 profile and derived version names, use of the approved stage-v19 batch interface, and sharing of generic transport/process infrastructure are consistent with the stated V10.1 boundary. The disclosed removal of blanket quiet-machine/job-waiter requirements is consistent with the relaxation, provided the retained same-WORK identity/conflict checks and stage memory admission remain enforced. It does not authorize signals to unrelated processes or removal of identity checks. The blockers above concern implementation correctness rather than a need to change the registered research rules.

5. Other disclosed refinements. The fixed plan directory used to avoid a self-hash cycle, the required a4-prefixed root, the bundle/task split, and explicit checkpoint-observation and evidence-pin handling are reasonable refinements in principle. Update the derivation note's stale s2_ucal_plan directory wording to the implemented a4_s2u_plan name. None of these refinements closes B1-B5.

6. Disposition. This package is not ready for the calibration batch's actions. Fix the five defects, refresh affected pins and derived bytes, and resubmit with regressions covering the successful first-batch path and subsequent accepted-history lifecycle. No change to scientific thresholds, registered retry allowances, or evidence-verification requirements is requested.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
