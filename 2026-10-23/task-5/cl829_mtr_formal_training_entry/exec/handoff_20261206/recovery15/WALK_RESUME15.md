# CL829 eighth recovery (zero-step a0014) — 2026-12-07 13:07

Tier 2 - An incorrect resume could replay credited epochs or waste registered compute; recover from qualified epoch 35 while preserving all failure evidence.
Action: launch T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\launch_verify15.sh

Attempt a0014 passed GPU1 admission and restored epoch 35, then ran out of GPU memory at its first batch at 12:59:14 +08 on 12-07 after another process took 21.67 GiB on GPU1; it recorded no training step and no checkpoint, its child exited with code 1 and its finite driver is gone [C01]. The last published checkpoint therefore stays a0013 epoch 35 at global step 66535, the resume origin of the a0014 receipt [C01][C06]. An earlier zero-step failure, a0007, was resumed the same way from the previous receipt's origin [C19]. The user asked to resume promptly whenever seed 06 stops, not to rerun it, and to bind this attempt to GPU1 now [C11][C12][C18][C20].

The a0014 producer has been adapted: the failure block now requires a zero-step OutOfMemoryError with no checkpoint and no NAS event, and the origin is read from the a0014 receipt; the other changed lines are the attempt, parent and binding names [C03][C09]. The new attempt is a0015, package evo_nas_cuda_recovery15, control nas_cuda_recovery15 and short work root fr15; the driver differs from the a0014 copy in the package and work-root lines alone and stays on GPU1 [C04][C10]. On 241 the preparation copied native modules byte for byte, resolved all three configurations, kept the scientific binding equal to the trained parent and qualified the epoch-35 parent under the existing lineage and publication rules with the a0014 root added [C06][C08].

The returned seed-06 configuration extends the parent roots and verification roots of a0014 by one a0014 entry each, keeps replica_migration and the restart basis unchanged, and the seed-07 and seed-08 configurations differ from a0014 in the application binding alone; the receipt's resume block equals the a0014 one [C13][C14].

At 13:05 GPU1 had 7391 MiB free with processes 3853517 (4992 MiB) and 3880880 (19732 MiB); GPU0 had 18218 MiB free [C08]. Seed 06 reserved up to 21158166528 bytes in a0013 [C21]. The driver admits only at 22528 MiB free on GPU1 and otherwise waits, rechecking every 60 seconds, so the child starts at the first window [C04]. Another process can still take memory after admission, as happened to a0014 [C01].

Execution uses the finite driver, which leaves a training failure for explicit recovery instead of restarting it [C04]. The same connection then reads startup back for at most 700 seconds: fresh updates in epoch 36 starting at global step 66535, RNG restored at completed epoch 35, loaded configuration and entry code equal to the bound ones, and process I/O, GPU and CPU readings [C05]. If the driver is still waiting for GPU1 memory, the readback ends without a step and the driver keeps waiting [C04][C05]. Already credited epochs 1 to 35 are not recomputed [C03][C05].

The recurring CUDA timeout cause remains unconfirmed; this recovery does not claim to repair it [N01].

## Scope and walk

Producer inputs are the a0014 package, exit, stderr and events and the a0014 receipt's epoch-35 origin with its archive receipt [C03]. Consumers are the parsed three-seed receipt, the finite serial driver, the existing native launcher and the bounded startup readback [C04][C05]. The new native output root is distinct; source roots and historical receipts stay unchanged [C03]. A wrong source configuration, invalid checkpoint or existing output fails preparation; a wrong receipt or script binding or a live prior task process fails submission [C03][C05]. No new test suite is introduced [N01].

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
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6240_10.4.42.241\stdout.txt | bb7de955171e6b27b7a32bd005c48901384b293b5dc672438d58eacef090b42e
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\prepare_resume15.py | 53f9364ba292f0a9869567d8ff1ceb00b6665677ac7ad3e09e3db8da6a242225
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\run_three_seeds_nas.py | df18d06119852207a11e8fde06774d72d17dc6605c638be088502b6c77a208c5
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\launch_verify15.sh | f697552f1310bcfa9b95b6273a9c652e173a6afb550d48443700c7588b9e5518
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\observed\6241\TARGET_NAS_PARSE_RECEIPT.json | 53c591d9372c5f510aefa2c99168c242541db450954702e8bc0d92ec72765d0d
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6241_10.4.42.241\stdout.txt | f0fa6b1c46a477430daa53b5c0421de0b7cce9cecba5199d5a8e7ed706cd9d44
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\PREPARE_DIFF.txt | 813aba99bab9aec99cfb478424ece837bf2bcad4477115dacf34fd5be8650cc0
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\DRIVER_DIFF.txt | 7ba35b16658a138fc4964ace55219f1b52193bec92342f9f51d618994bac9878
C11 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\night_watch_20261207\USER_INSTRUCTION_20261207_NIGHT_POLL.md | 6 | contains "如果06停下来了你就赶快让它续泡"
C12 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\USER_INSTRUCTION_20261206_RESUME06.md | 9 | contains "不要重跑，切记千万不要重跑，是续跑"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\CHECK_PREPARED15_ROOTS_1.txt | cd501753d038610574d2e4602fed6c7f28d035da5529a62ecfecb33797ce71c5
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\CHECK_PREPARED15_1.txt | 5af1b527f3028a5860bed4cd134f49f1513faa041059e9f5f65d4dc90b58d9db
C18 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\USER_INSTRUCTION_20261207_1305_GPU1.md | 5 | contains "GPU1现在显存够了，马上趁机"
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\prepare_cuda_resume.py | e414ae9dfecfc1ca9774fe8bdf8449828abd13d00b8f3caa46f452b851750a6c
C20 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\USER_INSTRUCTION_20261207_1305_GPU1.md | 7 | contains "对，就绑定GPU1"
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6233_10.4.42.241\stdout.txt | bfc0a615f499c9993a1324ef02ef6b9bd37d4562608948aaf9ce51f3f715072e
N01 | nocode | Owner-authorized ordinary recovery within retained scientific and storage limits; no new scientific acceptance or claim of fault resolution.
```
