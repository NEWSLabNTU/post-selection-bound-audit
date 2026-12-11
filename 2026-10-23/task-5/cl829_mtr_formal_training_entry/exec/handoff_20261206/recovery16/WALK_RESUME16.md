# CL829 ninth recovery (zero-step a0015) — 2026-12-07 13:49

Tier 2 - An incorrect resume could replay credited epochs or waste registered compute; recover from qualified epoch 35 while preserving all failure evidence.
Action: launch T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\launch_verify16.sh

Attempt a0015 passed GPU1 admission and restored epoch 35, then ran out of GPU memory at its first batch at 13:14:56 +08 on 12-07 after another process took 20.21 GiB on GPU1; it recorded no training step and no checkpoint, its child exited with code 1 and its finite driver is gone [C01]. The last published checkpoint therefore stays a0013 epoch 35 at global step 66535, the resume origin of the a0015 receipt [C01][C06]. An earlier zero-step failure, a0007, was resumed the same way from the previous receipt's origin [C19]. GPU0 cannot be used because the card is part of the bound config identity that the resume check compares [C22]. The user asked to resume promptly whenever seed 06 stops, not to rerun it, and reported GPU1 memory free now [C11][C12][C18].

The a0015 producer has been adapted for the new attempt, parent and binding names only: the failure block still requires a zero-step OutOfMemoryError with no checkpoint and no NAS event, and the origin is read from the a0015 receipt [C03][C09]. The new attempt is a0016, package evo_nas_cuda_recovery16, control nas_cuda_recovery16 and short work root fr16; the driver differs from the a0015 copy in the package and work-root lines alone and stays on GPU1 [C04][C10]. On 241 the preparation copied native modules byte for byte, resolved all three configurations, kept the scientific binding equal to the trained parent and qualified the epoch-35 parent under the existing lineage and publication rules with the a0015 root added [C06][C08].

The returned seed-06 configuration extends the parent roots of a0015 by one a0015 entry and keeps the verification roots (a0015 left no verification records), replica_migration and the restart basis unchanged [C13]; the seed-07 and seed-08 configurations differ from a0015 in the application binding alone; the receipt's resume block equals the a0015 one [C13][C14].

At 13:48 GPU1 had 26585 MiB free with process 485557 (5536 MiB); GPU0 had 21178 MiB free [C08]. Seed 06 reserved up to 21158166528 bytes in a0013 [C21]. The driver admits only at 22528 MiB free on GPU1 and otherwise waits, rechecking every 60 seconds [C04]. Another process can still take memory after admission, as happened to a0014 and a0015 [C01].

Execution uses the finite driver, which leaves a training failure for explicit recovery instead of restarting it [C04]. The same connection then reads startup back for at most 700 seconds: fresh updates in epoch 36 starting at global step 66535, RNG restored at completed epoch 35, loaded configuration and entry code equal to the bound ones, and process I/O, GPU and CPU readings [C05]. Already credited epochs 1 to 35 are not recomputed [C03][C05].

The recurring CUDA timeout cause remains unconfirmed; this recovery does not claim to repair it [N01].

## Scope and walk

Producer inputs are the a0015 package, exit, stderr and events and the a0015 receipt's epoch-35 origin with its archive receipt [C03]. Consumers are the parsed three-seed receipt, the finite serial driver, the existing native launcher and the bounded startup readback [C04][C05]. The new native output root is distinct; source roots and historical receipts stay unchanged [C03]. A wrong source configuration, invalid checkpoint or existing output fails preparation; a wrong receipt or script binding or a live prior task process fails submission [C03][C05]. No new test suite is introduced [N01].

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
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6246_10.4.42.241\stdout.txt | 622fb5bfc63daa6a1f2545783cce26295a1e488a6df746272d3c65a5382044e2
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\prepare_resume16.py | 98f48f2117965b79576722890f50b95db3133d51074282238d7b17e5f46f75fd
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\run_three_seeds_nas.py | 1945c7608a6a2b7e20352d1c0d3d3ecf4efad6b9f8f52a46f7074ba038b7138c
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\launch_verify16.sh | cfe250921638d4792ea0275ee3d7cd5754d9d04616a5ab1ab704a7f777d9849f
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\observed\6249\TARGET_NAS_PARSE_RECEIPT.json | 0a5147ee614880b0beeda7f88ce1053586ffda1b0159632a9f6515cbdfb79df7
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6249_10.4.42.241\stdout.txt | e17d0028d7932b43a2eccab7b3d40263afe59c7100d0cd83b45e92c49a3bd0e4
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\PREPARE_DIFF.txt | d5de760b0fe800d6d94d22c6dcf574c033079d412395db97c16a4a46015352b1
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\DRIVER_DIFF.txt | a9f5e206cb032cd2023fc9d0539ce52606d31bfbf455ed9019b54f04f06ae943
C11 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\night_watch_20261207\USER_INSTRUCTION_20261207_NIGHT_POLL.md | 6 | contains "如果06停下来了你就赶快让它续泡"
C12 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\USER_INSTRUCTION_20261206_RESUME06.md | 9 | contains "不要重跑，切记千万不要重跑，是续跑"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\CHECK_PREPARED16_ROOTS_1.txt | 580d592dc4a53ade78a39673a8c893df79fea9328a0d92fd1fdeb0c6f32f99d6
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\CHECK_PREPARED16_1.txt | 2f803e009bab063346e2dd61ce051925fb02b2c6c65ea7471a443882dbcb4648
C18 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\USER_INSTRUCTION_20261207_134x_GPU1.md | 5 | contains "现在GPU1显存足够了"
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\prepare_cuda_resume.py | e414ae9dfecfc1ca9774fe8bdf8449828abd13d00b8f3caa46f452b851750a6c
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6233_10.4.42.241\stdout.txt | bfc0a615f499c9993a1324ef02ef6b9bd37d4562608948aaf9ce51f3f715072e
C22 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery15\NOTE_20261207_1319_GPU0_BLOCKED_BY_BINDING.md | 13 | contains "qualify_row (lines 122-128) refuses a resume"
N01 | nocode | Owner-authorized ordinary recovery within retained scientific and storage limits; no new scientific acceptance or claim of fault resolution.
```
