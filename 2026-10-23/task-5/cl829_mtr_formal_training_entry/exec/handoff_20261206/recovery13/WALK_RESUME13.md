# CL829 sixth CUDA recovery — 2026-12-07 03:50

Tier 2 - An incorrect resume could replay credited epochs or waste registered compute; recover from qualified epoch 30 while preserving all failure evidence.
Action: launch T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery13\launch_verify13.sh

The designated seed 20261006 stopped at the sixth CUDA launch timeout in attempt a0012 at 03:33:59 +08 on 12-07, in epoch 31; completed publication runs through epoch 30 at global step 57030 with its NAS archive done in one attempt, no epoch-31 checkpoint exists, and the failed native process and its finite driver are gone [C01]. The night poll found the stop at 03:47 [C17]. The user asked in this session, before sleeping, to resume seed 06 promptly whenever it stops, and earlier not to rerun it [C11][C12].

The a0012 producer has been adapted for the new attempt, parent and checkpoint bindings, with no other line changed [C03][C09]. The new attempt is a0013, package evo_nas_cuda_recovery13, control nas_cuda_recovery13 and short work root fr13; the driver differs from the a0012 copy in the package and work-root lines alone [C04][C10]. On 241 the preparation copied native modules byte for byte, resolved all three configurations, kept the scientific binding equal to the trained parent and qualified the epoch-30 parent under the existing lineage and publication rules [C06][C08].

The returned seed-06 configuration extends the parent roots and verification roots of a0012 by one a0012 entry each, keeps replica_migration and the restart basis unchanged, and the seed-07 and seed-08 configurations differ from a0012 in the application binding alone [C13][C14].

At 03:49 GPU1 had 29499 MiB free with another user's process 3732946 using 2622 MiB, above the inherited 22528 MiB admission rule; GPU0 had 22180 MiB free with processes 3556557 and 3735135 [C08]. The owner allowed starting beside other compute processes when free memory suffices, and GPU0 if GPU1 lacks memory [C07][C15]. This package keeps GPU1 because its admission passed; the driver rechecks identity and free memory immediately before the child starts and waits if the rule fails [C04].

Execution uses the finite driver, which leaves a training failure for explicit recovery instead of restarting it [C04]. The same connection then reads startup back for at most 700 seconds: fresh updates in epoch 31 starting at global step 57030, RNG restored at completed epoch 30, loaded configuration and entry code equal to the bound ones, and process I/O, GPU and CPU readings [C05]. Already credited epochs 1 to 30 are not recomputed [C03][C05].

The recurring CUDA timeout cause remains unconfirmed; this recovery does not claim to repair it [C01][N01].

## Scope and walk

Producer inputs are the failed a0012 package, exit and events, the qualified epoch-30 lineage and its archive receipt [C03]. Consumers are the parsed three-seed receipt, the finite serial driver, the existing native launcher and the bounded startup readback [C04][C05]. The new native output root is distinct; source roots and historical receipts stay unchanged [C03]. A wrong source configuration, invalid checkpoint or existing output fails preparation; a wrong receipt or script binding or a live prior task process fails submission [C03][C05]. No new test suite is introduced [N01].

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

The native system and runtime read scope inherit the accepted formal release; this table records existing task scope, not a grant over other users or shared driver settings [N01].

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6213_10.4.42.241\stdout.txt | 86eef10a48184e071fb24f5b9febc1d7df82c135e9180c1104c370034318ad80
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery13\prepare_resume13.py | 7e0dfe050b37b4284574e160faf8b8f5fb42d7aaa78169a30a76546b8c2d0db2
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery13\run_three_seeds_nas.py | b3055ebc24ec0fe0bb7a826a4955ab7c25d147ab42b8b64b0ad6981082f05e1d
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery13\launch_verify13.sh | 703b36bd517cd209a6b7f913b1ccc811db083c43febc2fabb5e87538b3b90b61
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery13\observed\6214\TARGET_NAS_PARSE_RECEIPT.json | 221187d08b27ceef5b78daf272d18d1d58663725004d7e10193498f45f475230
C07 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 18 | contains "另有计算进程不要紧，只要剩余显存够，就可以启动"
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6214_10.4.42.241\stdout.txt | a0dd84359433038c8ca41373dec7797ce73fa5988917d459bc3cc8fed5e5a07a
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery13\PREPARE_DIFF.txt | 1d8eecf54694f49702f4cf5800efe466a7fc1fc76caf57ad733b1d0b2d1b3de7
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery13\DRIVER_DIFF.txt | e426968444fe67e79c949c07158e0d805135e5dec6ac5bc4767ca409c06b3618
C11 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\night_watch_20261207\USER_INSTRUCTION_20261207_NIGHT_POLL.md | 6 | contains "如果06停下来了你就赶快让它续泡"
C12 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\USER_INSTRUCTION_20261206_RESUME06.md | 9 | contains "不要重跑，切记千万不要重跑，是续跑"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery13\CHECK_PREPARED13_ROOTS_1.txt | bc5cb31470cb56209371c6f0c55deac9a5b6e1d9bbec56f6bafa20218e1eca84
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery13\CHECK_PREPARED13_1.txt | b6caa31510e74def686dd51ad77b50d3c10902af6c6b4cddd534f45a50e24ecc
C15 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 17 | contains "如果GPU1上剩余显存不够那就GPU0"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\night_watch_20261207\POLL_LOG.txt | 5 | contains "rc=10 JUDGE 10 seed 06 stopped; n=6212"
N01 | nocode | Owner-authorized ordinary recovery within retained scientific and storage limits; no new scientific acceptance or claim of fault resolution.
```
