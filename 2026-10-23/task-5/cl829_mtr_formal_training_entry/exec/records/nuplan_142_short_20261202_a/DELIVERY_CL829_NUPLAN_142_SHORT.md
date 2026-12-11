# CL829 MTR nuPlan attended A100 short-run delivery
Tier 1 - The results support reproducibility of the registered short comparison on the assigned card. The frozen inputs and published checkpoints permit replay.
Action: none

Under research-core, seed 20261006 completed the prescribed target acceptance. The formal settings remain 40 epochs, microbatch 64 and accumulation 4. Each fit arm used the first 512 ordered training examples, eight microbatches per epoch and two epochs, with C entering at the second epoch. The source and landing conditions are the two v5 records below. [C01][C02][C03][C04]

## Scientific results

| Item | Observation |
|---|---|
| S6 and S1 | The actual MTR construction passed the attention v2 assertion. All 24 paired forwards on the first nuPlan microbatch were bitwise equal. All 24 backward comparisons passed the adopted FP64 rule for query, key, weight and value gradients. Both implementations had zero failing elements and maximum budget utilization 0.49926203. Peak allocation was 17,103,846,912 bytes. The existing CPU double fixture was credited. [C01][C05][C06][N01] |
| S2 | Five native backwards from the same state and microbatch each traversed 3,308 nodes. Each of the four repeats first differed from the baseline at node 3,081, AttentionValueComputationBackward. Saved forward inputs and incoming gradients matched. The gradients returned for the value input differed. Peak allocated/reserved bytes were 20,009,997,824 / 21,093,154,816. [C07] |
| Independent reference starts | A and B had identical initial models, manifests, ordered exposures and 16 unrounded step records. Model, optimizer, scheduler and RNG checkpoint components agreed bitwise at both epoch 1 and epoch 2. [C08] |
| S3 | C resumed using A's published epoch-1 checkpoint at optimizer step 2. Its eight suffix microbatches, exposures, losses and final checkpoint components matched uninterrupted A. The parent verification and origin are retained with the raw records. [C09][C03] |
| S4 | The registered evaluation-forward comparison belongs before development scoring. This delivery covers training inputs and the comparisons assigned in the short dispatch. [C01][N01] |
| S5 | Both native starts had the same initial parameters, sample identities and order. Their first unequal loss was epoch 1, microbatch 5, after the first optimizer update. At epoch 2, optimizer step 4, the L2 distance across 719 parameter tensors was 0.25606076124, relative L2 0.00090814368. Both trajectories reached that endpoint uninterrupted. [C03][C10][C11] |

## Paired native timing

| Mode | Microbatches | Mean batch (ms) | Median batch (ms) | Mean including pre-batch interval (ms) | Peak allocated / reserved (bytes) |
|---|---:|---:|---:|---:|---:|
| Strict, native A | 16 | 814.61 | 762.38 | 1032.14 | 20,323,811,840 / 21,934,112,768 |
| Non-strict | 16 | 755.02 | 703.81 | 975.59 | 20,323,811,840 / 21,934,112,768 |

Both arms began with the same model and consumed indices 0 through 511 in each epoch. The timing rows are retained with the associated host-load snapshots. One in-run strict snapshot showed GPU utilization 81%, one compute process on GPU 1, and host CPU user/system/idle 5/1/93%. A non-strict snapshot showed 45%, one compute process, and 4/1/95%. The host had another active CPU job. The snapshots reported block input/output 0/1400 and 0/3668 respectively. These are descriptive timings on a shared host. [C03][C11][C12][C13]

## Execution, replicas and handoff

The live card matched GPU 1, A100-PCIE-40GB, PCI 00000001:01:00.0, UUID GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, MIG disabled. The initial SSH attempt was refused by the local sandbox. The permitted readback returned the card data and an empty process list. Its final directory query returned exit 2 because the remote shell treated the brace expression literally. The subsequent target assembly and byte readback resolved the paths. Target SHA checks matched 100/100 source and extension bindings, 19/19 bound import files and 17/17 staged entry modules before the short-specific adaptation. [C14][C15][C16][N01]

Staging used logged direct SSH/SCP with strict host-key checking for the three 243 orders, the common anchors and the 142 task-owned stage. This differed from the original named wrapper route for staging. The short launches, target observations and replica receipts used the bound 142 wrapper. The short-specific entry reused the existing fixed-segment read logic, verified full projected membership, and rehashed the H5 and list for the root actually consumed. It also retained the named parameter inventory. The source difference is attached. The LANDED drafts bind the full formal entry. [C01][C03][C15][C17][N01]

Each short invocation had a 1,200-second wall limit. Each fit included its receipt waits inside this limit and bound an 8 GiB output quota and a 20 GiB local free-space floor. All eight GPU invocations exited 0. The actual segment phase and purpose are recorded in the config fields. The descriptive document status inherited the draft label. The receipt directory for C is shared with its registered parent A and its branch-specific checkpoint name is distinct. [C03][C11]

All 11 target checkpoint publications have matching PC receipts with full-file and per-tensor readback. The PC retained 8,623,981,567 bytes of checkpoints on LAPTOP-70AEVA30, in the nuplan_142_short_20261202_a archive subtree. Source originals, components, request digests and PC archive paths are indexed in the results and final readback. The closeout at 23:58:42 Taipei time found GPU 1 at 1 MiB and 0% with an empty compute-process list. [C03][C11]

The three LANDED JSONs beside this report preserve the seed-specific order and target membership for 705,832 records in 20 roots. The formal field inventory gives their exact bytes and unresolved fields. The remaining formal decisions are the application and storage budgets/reserves, registration and formal receiver readiness, and the first-seed lineage for seeds 07 and 08. Resume verification fields apply on recovery. Segment coverage and test application are phase-specific. The original WALK, EVIDENCE and cross-family launch decision remain applicable. [C01][C04][C18][C19][C20][N01]

Reading scope included the governing dispatch and landing, Wayformer terminal evidence, identity/order records, original comparison and receipt implementations, actual command/config identities, target execution records, checkpoints through the receiver, and the held three-seed drafts. Evaluation data and formal training outcomes were outside this execution. [C01][C02][C03][C04][N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/DISPATCH_CL829_NUPLAN_142_SHORT.md | 77f403993f6485515f1bf281737ebce38ed30f6ee428ca6bdcf9917234a1b163
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/GATE_CL722_NUPLAN_LANDING_FOR_CL829.md | 4eebb9497e47436035625c79670228581ea969aac04ab889ba31742451554e0d
C03 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/short_results.json | 10ef13b564680ccc749d14e3c53174f6f79f6e9017e0f9806bd8d92a02eaeb94
C04 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/formal_fields.json | aeded8a2cea4ceddc4df555f880a132dd60e8138dd8104796ed46f7c24e99e00
C05 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/s1/observed/s1_minimal/summary.json | 230c1d948da67caa983869f4971d3a1894b7489ed3ed9244b8af69b13b507169
C06 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/s1/observed/s1_minimal/comparisons.jsonl | 8b001f14365345b39d92a34ecf1c9880c368cc7f5ca23e61b11e6fbdf0884211
C07 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/s2/observed/stdout.log | 8ca1b4aa85a8e47aa449a60b3d387019dc6be8730235c1042ff22dd30ae6ae6e
C08 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/ssh_log/0054_10.2.15.142/stdout.txt | 645b5c73f1612ffdb544a8ebd67cd36234093e2767200571a25e45b3e3500082
C09 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/ssh_log/0066_10.2.15.142/stdout.txt | dd86919be7768293966fc5892ea8ae4b37157c5d7afaa23afc0cee2286971301
C10 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/ssh_log/0085_10.2.15.142/stdout.txt | add85882a13929f564e3384760b6669f7c8da7fd348e363d85df7c983fddcca3
C11 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/ssh_log/0096_10.2.15.142/stdout.txt | 224b627a821f8bbbea740fa421c2824d939730315ce0755b0c185adfab5b77b4
C12 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/ssh_log/0072_10.2.15.142/stdout.txt | 18a3dd9f1a979df8f71197e3dca0488e1a44be68580fb5a6ef747e0268befedf
C13 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/ssh_log/0091_10.2.15.142/stdout.txt | 63f2886e3a12f5b15231d873e25021ca1d23c4c7cf505b12b187e981ca68a00f
C14 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/ssh_log/0002_10.2.15.142/stdout.txt | b7bcc4b7c0f327bb805bb2f613a6f350680ff0d792e7064a1123b07a721803f5
C15 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/stage.log | 515060c3423ca692c23d199c5cc0551f6525942ef16a8514e580511bf9cf6347
C16 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/ssh_log/0003_10.2.15.142/stdout.txt | c8d0f8c0e1e02faf5dc4453661d47749d58bbf5010047f5e7bf816c99c176356
C17 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/short_runtime.diff | ecf45a794ec2e300e167ff036f162bd4f0c05979aaa4cf7b7c7d8db3e0e5ebed
C18 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/MTR_NUPLAN_S20261006_LANDED.json | cc1110a18d35270cf13139a1382d9bd5d7cdafeba3a1a6d9cc13c4333d110092
C19 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/MTR_NUPLAN_S20261007_LANDED.json | d1388953e2a21e1bbe2a172730822da2c9f975cc2a657fe419b57efddee2d44f
C20 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/MTR_NUPLAN_S20261008_LANDED.json | 871164a04c5cda98167e8335f4687a7e354a5e8f9353e26d278b76ab298ea857
N01 | nocode | Scope, interpretation of the assigned comparisons, staging deviation and phase-specific handoff.
```
