# CL829 DataLoader failure and minimal file-handle recovery

Tier 2 - A wrong reader or attempt disposition could invalidate training; recovery preserves the failed attempt, frozen inputs and prior accepted code.
Action: none

Review request to review (4): accept the three-line H5 handle-lifetime change, designate seed 20261006 attempt a0003 after the failed zero-complete-epoch a0002, and release the bound installation/parser and startup scripts below. The owner has authorized direct review coordination and direct return of the ruling to this execution chat. The complete candidate is local; installation and replacement training await this actual-difference review [C01][C02][C04][C05][C12][C13][N01].

## Failure and recoverable state

The a0002 runner exited with code 1 at 04:56:38 Taipei. Its last completed step was epoch 1, batch index 5738, global step 1434; both step and timing logs contain 5,739 rows. The traceback reports that DataLoader worker PID 3150099 was terminated by signal Killed. The returned run inventory contains no checkpoint file, and the control request and acknowledgement inventories are empty [C02][C03][C21].

No full first epoch or published checkpoint is available for recovery. The failed process and its workers were absent at the subsequent readback. The prior a0001 and this a0002 remain preserved attempts; their partial prefixes cannot replace the full registered first seed [C01][C02][C21][N01].

Two status calls later timed out during connection. Read-only VPN/route inspection found NEWSLAB442 disconnected with its target route absent, and the saved VPN was reconnected using the owner's authorized rasdial procedure. The restored connection returned the runner's earlier failure. This is not a checkpoint-receipt timeout, and there is no completed training segment checkpoint to transfer instead of restarting [C02][C03][C21][N03].

OOM attribution remains unconfirmed: dmesg access was denied, and the observed oom_kill counter is a host-lifetime counter without a pre-failure baseline. The snapshots showed declining reported cache/free figures before failure, followed by 94,082,860 KiB MemAvailable at the failure investigation. These observations motivate examining memory retention; they do not identify the kernel's reason for killing this worker [C02][N02].

## Actual reader difference and scientific scope

The accepted reader retains each newly opened H5 file in its instance dictionary as the frozen stream reaches new files. The inherited native open operation is h5py.File(file_path, 'r'). The candidate adds three lines on a file miss: close existing cached handles, clear that instance dictionary, then use the original open operation. With the unchanged empty initial dictionary and serialized per-worker item retrieval, this retains the current file rather than an increasing set of visited file handles [C04][C09][C10][C20].

The selected root/key, materialization of record values using group[name][()], decoding, physical-identity comparison, tensor-cap comparison and returned record are unchanged. Closing the previous file occurs before the next file opens, after previous record values have been materialized. The patch changes H5 resource lifetime, without changing the sample stream or introducing a numerical operation [C04][C10][C11][C19][N02].

The 16 other entry modules are byte-identical to the accepted EVO package. The upstream source map, frozen inputs/order/anchors, model, FP32/medium, strict mode, batch 64, accumulation 4, 8 workers, optimizer, schedule and 40 epochs retain their accepted values. The generated leaf differences are 9 fields for the first seed and 3 for each unstarted later seed; they concern the reader digest, application binding, and the first seed's attempt/output/control/registration bindings [C05][C06][C19].

The new application designates cl829-mtr-womd-s20261006-a0003, and its registration appends that attempt while retaining a0001 and a0002. Seeds 20261007 and 20261008 retain a0001. The requested disposition is a fresh full first-seed training after an infrastructure/runtime failure, independent of training curves; it is not checkpoint resume or credit for the incomplete first epoch [C05][C07][N01].

## Concrete installation and continuation

| Step | Bound candidate | Actual target and continuation |
|---|---|---|
| Install and parse | install_memory_candidates.sh [C12] | Append three new control files in the existing EVO control directory, install 22 files in /home/thsxw/mtr_formal_241/evo_memory_recovery_20261203, and use the original standard-library parsers for the three configurations [C08][C12][C14] |
| Start first seed | start_20261006_memory_candidate.sh [C13] | Original fresh environment and GPU0 free-memory admission, new runner directory /home/thsxw/mtr_formal_241/formal_training_memory_20261203/s20261006, bound launcher in train mode, no short-segment option [C13][C22] |
| Read actual throughput | read_memory_throughput_20261203.py [C18] | Original reader with its first-seed attempt assertion changed to a0003; summarize actual formal timing, then the complete first epoch and PC receipt [C18][N01] |

| Seed | Proposed configuration SHA-256 |
|---|---|
| 20261006 / a0003 | c60115f32f114d677ec5faaab3d1d2bd0c492e2a82359c098c4219aa93efe4b4 [C15] |
| 20261007 / a0001 | 5b82f30bc3577404d5b653822e4fe516a53f4d5f8c11738a8ae8d7eaae3aada6 [C16] |
| 20261008 / a0001 | 0b645ab77510da887afec41939a9459e05f17bb2b70c43752d0da2bf96fcae07 [C17] |

The installer changes its target root literal. The startup wrapper changes the work/package paths, exact configuration digests and first attempt identity. The embedded installer, packet and throughput-reader bytes match their standalone files; the packet's 22 entries match their local candidate bytes. The bound input migration and its successful receipts remain reusable [C06][C08][C12][C13][C14][N01].

Existing outputs, PC archive roots and the existing per-request receiver remain on their approved routes. The accepted full input-binding phase remains part of fresh formal startup. The original serial continuation and 40-epoch/complete-chain/second-host-receipt requirements apply after the replacement first seed; do not reinterpret 17.82 minutes as a new timeout [C01][C05][C13][N01].

## Walk, cost and review boundary

The complete current candidate reader has been read together with the inherited native open implementation and its materialization consumer. The generator records the 16 unchanged modules and exact configuration differences. The package readback closes 22 installed payloads and three embedded control payloads against their actual local bytes. Target parser results and first replacement training steps remain future observations [C04][C06][C08][C19][C20][N01].

The requested spend is the existing first seed's full 40 epochs and subsequent two seeds. The failed a0002 time remains part of the total engineering budget. The accepted 2048-prefix result is retained as a historical observation; changed file-cache lifetime and lost elapsed time require the new formal run's actual complete-epoch and replica timing before a total-runtime conclusion. No S1, numerical acceptance, extra training segment or benchmark is requested [C01][C02][N01].

The main uncertainty is the unobserved kernel attribution and unmeasured replacement full-epoch memory behavior. This patch bounds a demonstrated retained-handle lifetime; it does not claim to prove the cause of the signal or guarantee full-run resource fit. Ordinary failed-read tooling records are retained in the adjacent failure folder, including the initial lexical-wrapper refusal and local Python newline-adapter correction [C02][C04][N02][N03].

For completeness, the earlier status reader was extended to return paired wall and monotonic clocks for the accepted budget calculation. Its separate observation-adapter difference is included [C23].

Closed by role: actual runtime failure and absent checkpoint state, accepted reader/native open ownership, complete three-line source difference, unchanged-module and scientific-field bindings, concrete new registration/application, embedded installation chain and original-style startup/throughput consumers. Unread/unobserved: privileged kernel failure attribution and replacement target execution. Neither is presented as a passed test [C02][C04][C05][C06][C08][N01][N02].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_EVO_SWITCH_AND_A0002.md | 1ce3bb6cb5097e220ef7e393e3804465f872492df97e36e692073115eba09b71
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\a0002_failure_20261203\observed\FAILURE_READBACK.json | 8af42c59ae4c72d2f61c2aae9c0212bf838fe27785394f64a9b79fbd85d5b47c
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\a0002_failure_20261203\observed\stderr.txt | 7d91ad075dd9a67134f289f405fa926403e422f8fea4757b6c8b04783c63e738
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\MTR_HANDLE_LIFETIME.diff | d0d623a319eda977866717e45627cd570d4531dbc2468fd614bbbdea7369f314
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\CONFIG_MEMORY_DIFF.json | 9efa199699b920e464e4af43939f9dcb8dfc729614da7307cae70bf06a4806fd
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\CANDIDATE_PROVENANCE.json | 9ebd35b5ba0820f3c5a523e348395f4b8f4d90227549e961593bca9f6937b636
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\APPLICATION_REGISTRATION_DIFF.json | 8181dca6022fa29a1396a0a34d4f8b8bebfc6df197c736902b56a74eb32a1710
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\PACKAGE_READBACK.json | 669587fd90dfbbc8e72db97e9f241ce43af997f4862da766bd3cc990090288e8
C09 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\candidates\entry_evo\mtr_ordered_data.py | 88 | contains "self.file_cache[file_path] = self._get_file(file_path)"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\candidates\entry_evo\mtr_ordered_data.py | 90 | contains "self.file_cache.clear()"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\candidates\entry_evo\mtr_ordered_data.py | 93 | contains "record = {name: group[name][()] for name in group}"
C12 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\install_memory_candidates.sh | f232edcfc695a6acaae4de046d637b2d79d5e5325b41a68130cf47a2a6cc08b4
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\start_20261006_memory_candidate.sh | 5fe5096dfbba35eb06eab509efb6b5aa5e60c90e42c14cbc06046921f5dc2d1e
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\install_memory_recovery_20261203.py | c66e6c2d39f9cd49810bdc08fb7ce096514b3585ccb1b193695a194014812c2e
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\candidates\MTR_WOMD_S20261006_EVO_CANDIDATE.json | c60115f32f114d677ec5faaab3d1d2bd0c492e2a82359c098c4219aa93efe4b4
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\candidates\MTR_WOMD_S20261007_EVO_CANDIDATE.json | 5b82f30bc3577404d5b653822e4fe516a53f4d5f8c11738a8ae8d7eaae3aada6
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\candidates\MTR_WOMD_S20261008_EVO_CANDIDATE.json | 0b645ab77510da887afec41939a9459e05f17bb2b70c43752d0da2bf96fcae07
C18 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\read_memory_throughput_20261203.py | 2a4d71914af6fce1c9976a9e50a687de952132847eac6919696a0742da99efcc
C19 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\candidates\entry_evo\mtr_ordered_data.py | b1782431fa7a9cdbb224ec60a92b7e12fd05bad9a72fb045fe3dbfaae4fb5830
C20 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\a0002_failure_20261203\observed\upstream\base_dataset.py | 500 | contains "return h5py.File(file_path, 'r')"
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5538_10.4.42.241\stdout.txt | a18c1bd955390faefe2c6228092a0052ac1236b8bbd9948e747dd28ad507e1d3
C22 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\start_20261006_memory_candidate.sh | 54 | contains "--mode train --config"
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\OBSERVATION_CLOCK_ADAPTER.diff | c6ded4a0436e8202bab4325e2555a0ebce15a7964a26fcd59ad0d7969fe3e0be
N01 | nocode | Review request, proposed attempt disposition and inherited scientific/operational scope; replacement execution is not claimed.
N02 | nocode | Explicit engineering inference and uncertainty; kernel OOM attribution and replacement resource fit are not claimed as observed facts.
N03 | nocode | Existing user-authorized VPN repair and retained read-only tooling corrections, with no new runtime program or permission request.
```
