# CL829 third CUDA recovery — 2026-12-06 16:39

Tier 2 - An incorrect resume could replay credited epochs or waste registered compute; recover from qualified epoch 21 while preserving all failure evidence.
Action: launch T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery10\launch_resume10.sh

The designated seed 20261006 stopped at the third CUDA launch timeout in a0009, with completed publication through epoch 21 and global step 39921. The incomplete epoch 22 has no complete checkpoint. Both failed training and its finite driver are gone [C01][C02].

The existing producer has been adapted only for the new attempt, parent and checkpoint bindings [C03][C09]. The new attempt is a0010, package evo_nas_cuda_recovery10, control nas_cuda_recovery10 and short work root fr10. Native modules are copied byte for byte; the canonical scientific binding equals the accepted trained parent. All three configurations resolve and the epoch-21 parent qualifies under the existing lineage and publication rules [C02][C03][C06][C09].

The source checkpoint and NAS receipt are retained. GPU1 has 23337 MiB free in the preparation snapshot, above the inherited 22528 MiB admission rule; another process on that card is allowed. The driver rechecks identity and free memory immediately before launch. Host memory, output disk and NAS mount identity were read together [C02][C04].

Direct owner instructions require immediate continuation before handoff and allow GPU0 if GPU1 lacks memory. This package retains GPU1 because its latest admission passed; fallback remains an authorized scheduling option, not an additional scientific run [C07][N01]. Frozen sample order, inputs, FP32 recipe, optimizer, scheduler, native archive retry and designated three-seed serial order are retained. No S1, benchmark, diagnostic kernel workload or shared-system modification is included [C03][C04][C09][N01].

Execution uses the finite driver, which leaves training failures for explicit recovery rather than automatically restarting. Fresh native updates in epoch 22, restored RNG at completed epoch 21, loaded config/code equality and resource readback establish actual continuation. Already credited epochs 1 through 21 are not recomputed [C04][C05][C08].

The recurring CUDA timeout cause remains unconfirmed. This recovery does not claim to repair it; kernel logs are inaccessible and the owner has confirmed no administrator access. Existing checkpoint originals, NAS replicas and historical PC payloads remain retained [C01][C03][N01].

## Scope and walk

Producer inputs are the failed a0009 package, exit/events, qualified epoch-21 lineage and archive receipt. Consumers are the parsed three-seed receipt, finite serial driver, existing native launcher and the bounded startup readback. The new native output root is distinct; source roots and historical receipts stay unchanged. Wrong source config, invalid checkpoint or existing output fails preparation; wrong receipt/script binding or a live prior task fails submission. No new test suite is introduced [C03][C04][C05][C08].

Current research-core and ENVIRONMENT v6 apply to this document; prior scientific acceptance and historical v5 receipts retain their original scope. Missing evidence is the CUDA root cause and the eventual end-to-end completion, neither established by a launch [N01].

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
READ | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /mnt/evo/thsxw/mtr_formal_241_evo_20261202
READ | 241 | /usr/local/cuda-12.8
READ | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
```

The native system/runtime read scope and task IPC inherit the accepted formal release. This access table records existing task scope, not a grant over other users or shared driver settings [N01].

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\LATEST_STATUS_SUMMARY.json | ccd5403c19f102b0516b2f9b449e14fca94477e87f7dab61d39fe6659c4fd5d5
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6117_10.4.42.241\stdout.txt | 82514d0bc02205f98b2082827a557b03bf221334fd5efd439f1b92bb44966e23
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery10\prepare_resume10.py | 92e6883c18b3106f640a4ec74337e46ce3dfb7b9ab72c02056997b73c750b4c5
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery10\run_three_seeds_nas.py | 5139f793fa8f9910724b3db6bfecbf6f7e08d9f8d37bfde38a2c3f1880fb7425
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery10\launch_resume10.sh | a7ae7bbce34c16bc54e33dfd8d097a920b6cce7569bafe8524e00892820b382e
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery10\observed\6117\TARGET_NAS_PARSE_RECEIPT.json | 7b673ea5b212ae65631d8c75f0d8f529435e2a234a003c6cac32baf79fd8d1a0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery10\CURRENT_OWNER_AUTHORITY.json | 5ff07f67716af92c64beca2a1e7e6787fac521a3d6afae89e417db03bbb7a4d4
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery10\verify_progress10.sh | 5eae23b432298b8a06fb5ab8d27d5b95d70692e9c94abef57d6770f397868740
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery10\PREPARE_DIFF.txt | 3e95d1afb9a059eb822fa89df9e742357169aaeee635504bf4d9747e253bc5ea
N01 | nocode | Owner-authorized ordinary recovery and retained scientific/storage limits; no new scientific acceptance or claim of fault resolution.
```
