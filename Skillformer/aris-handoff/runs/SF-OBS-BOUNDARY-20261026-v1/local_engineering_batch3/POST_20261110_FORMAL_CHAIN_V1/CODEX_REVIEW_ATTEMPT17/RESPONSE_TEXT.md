VERDICT: PASS
REVIEWED_INPUT_SHA256: 22d50fedf1e4fce1a6bb41b682e70394a44f64f18294ef7c9b51a8a945984d68
REVIEWED_REQUEST_SHA256: 96490df6b442c3222df100000cc10ab2c3328137b1ae868ba5fbec0a97083a66

BLOCKING

None identified in the six submitted action plans. This review covers UPLOAD_PLAN, UPLOAD_BUNDLE, LAUNCH, and READBACK_R1 through READBACK_R3 at the exact bytes listed in the reviewed request record. It does not authorize execution.

NON-BLOCKING

1. Integrity and reproducibility verified.

I read the complete review prompt and checked the request-record hash and all 19 listed source-file hashes; all matched. All 13 entries in the package-2a frozen-file list also matched. I ran common v25 validate_plan locally on each of the six plans; all passed, including chain-pin and referenced-file validation.

I re-ran prepare_step2_v1.build on the submitted configuration in memory. All 22 generated files, including the manifest, matched the corresponding PREP files byte for byte. No generated output was written. The launch uses the reviewed package-2a code and the intended stage-v19 interface.

2. Calibration specification is consistent with amendment v6.1.

The generated batch contains exactly the six raw_waypoint/output_only_frozen_D rows for seeds 1001, 1002, and 1003. Every request specifies QK RMS attention, q=full, codec-1, learning rate 0.0003, 38,400 updates, and resume=false. max_parallel is 1; there is no continuation record or E-det parallel authorization. Attempt IDs are the respective s2_k1 identities.

The requests retain the reviewed template's data artifacts, codec reference, allocation, contract, and preregistration binding. The launch retains the reviewed D0/V0 role-store and codec-producer links. This is the separate pre-U calibration batch, not an E batch, Q-grid lock, U approval, or authorization to access confirmatory/test data.

3. Time and resource arithmetic is correct.

Each run has a cap of 18,000 seconds (5 hours), 8,192 MiB GPU memory, and 46,137,344 output bytes. The batch action window is:

6 x (18,000 + 660) + 14,400 = 126,360 seconds (35 hours 6 minutes).

The storage calculation is:

6 x 502,759,424 + 33,554,432 = 3,050,110,976 bytes.

This matches the existing per-run writers' allowances plus batch metadata. It is the task-output allowance, not a claim that uploaded code and plan files occupy no space. The separate uploads contain 54 bundle files totaling 954,157 bytes and two plan files totaling 10,960 bytes.

The launch return cap is 60 MiB; each stage-1 readback return cap is 64 MiB. Local hard deadlines derived by the chain are 126,935 seconds for launch authorization accounting, 2,407 seconds for each readback, and 231 seconds for each upload. The detached launch transport itself remains the bounded 300-second handshake.

4. Final approval must make the proposed window explicit.

The run authorization expiry is fixed at 2026-11-17T07:18:14Z, or 2026-11-17 15:18:14 Taipei time. The expiry and the batch action window are different constraints; neither is permission to run indefinitely.

The final launch approval should plainly state the five-hour per-run cap, 35-hour-6-minute batch action window, storage allowance, and fixed expiry. Do not treat an earlier 32-hour confirmation as approval of this longer proposal. This package is being reviewed before its separate user approval, so that pending approval is not a defect in the plans. The executor must still reject a late start when the remaining authorization no longer covers the calculated deadline and margins.

5. Scopes and sequencing are consistent with the frozen chain.

The launch and readback request documents contain the required scope strings, including same-account process inspection, restricted retention for excluded/unknown processes, the other-mainline signal prohibition, task storage, and the stage-1 evidence boundary. The upload actions are confined by their pinned file maps and destination roots; they are not training actions.

R1-R3 all bind the same exact launch plan and task root. They are conditional sequential readback slots, not an instruction to run all three after a terminal readback has already released the target. Existing sequence, occupancy, marker, and terminal-evidence checks remain mandatory.

C7 evidence readback is not included in this approval set. Its plans must be generated from the real registered stage-1 evidence and receive their own review and approval. Stage-1 success alone does not select U or approve subsequent E work.

6. Preserve reviewed request bytes when preparing approval records.

The submitted request documents contain placeholders for the eventual review references and are not completed approval records. Record the final presented approval text, review references, body-bound reply token, and actual user reply in the existing per-action approval-record workflow.

Do not edit the reviewed request documents merely to replace those placeholders: the executor checks their exact bytes against this review's request record. If those documents or plans are changed, obtain a review covering the changed bytes. For clarity, the final upload approval text should also identify the destination and whether it is the two-file plan upload or the 54-file bundle upload.

7. Runtime and evidence qualifications remain.

No live server state, current GPU availability, VPN state, server clock, or remaining authorization window was established by this review. Fresh per-action checks, valid user approval, accepted upload dependencies, and live ledger admission remain required. The existing test-coverage qualifications in the carry-forward note also remain applicable.

For the H-versus-2H comparison, retain amendment v6.1's disclosure requirement concerning data-role bytes, codec, model configuration, numerical implementation, and software-version differences; using the reviewed template does not itself prove every historical run used an identical software environment.

I performed only local read-only inspection and in-memory validation, and created only the requested response file. I executed no SSH, server, training, VPN, or network command.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
