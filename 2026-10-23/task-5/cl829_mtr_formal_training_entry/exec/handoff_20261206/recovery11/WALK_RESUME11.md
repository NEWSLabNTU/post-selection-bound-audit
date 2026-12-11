# CL829 fourth CUDA recovery — 2026-12-06 21:29

Tier 2 - An incorrect resume could replay credited epochs or waste registered compute; recover from qualified epoch 25 while preserving all failure evidence.
Action: launch T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\launch_verify11.sh

The designated seed 20261006 stopped at the fourth CUDA launch timeout in attempt a0010 at 21:03:18 +08, with completed publication through epoch 25 and global step 47525; the incomplete epoch 26 has no complete checkpoint, and the failed native process and its finite driver are gone [C01][C02]. The user asked in this session to resume seed 06 and not to rerun it [C11][C12].

The a0010 producer has been adapted for the new attempt, parent and checkpoint bindings, with no other line changed [C03][C09]. The new attempt is a0011, package evo_nas_cuda_recovery11, control nas_cuda_recovery11 and short work root fr11; the driver differs from the a0010 copy in the package and work-root lines alone [C04][C10]. On 241 the preparation copied native modules byte for byte, resolved all three configurations, kept the scientific binding equal to the trained parent and qualified the epoch-25 parent under the existing lineage and publication rules [C06][C08].

The returned seed-06 configuration extends the parent roots and verification roots of a0010 by one a0010 entry each, keeps replica_migration and the restart basis unchanged, and the seed-07 and seed-08 configurations differ from a0010 in the application binding alone [C13][C14].

At 21:26 GPU1 had 22559 MiB free with another user's process 933989 using 9562 MiB at 100 percent utilization, above the inherited 22528 MiB admission rule; GPU0 had 22837 MiB free with process 2306242 [C08]. The owner allowed starting beside other compute processes when free memory suffices, and GPU0 if GPU1 lacks memory [C07][C15]. This package keeps GPU1 because its admission passed; the driver rechecks identity and free memory immediately before the child starts and waits if the rule fails [C04].

Execution uses the finite driver, which leaves a training failure for explicit recovery instead of restarting it [C04]. The same connection then reads startup back for at most 700 seconds: fresh updates in epoch 26 starting at global step 47525, RNG restored at completed epoch 25, loaded configuration and entry code equal to the bound ones, and process I/O, GPU and CPU readings [C05]. Already credited epochs 1 to 25 are not recomputed [C03][C05].

The recurring CUDA timeout cause remains unconfirmed; this recovery does not claim to repair it, and the kernel log is not readable by this user [C01][N01].

## Scope and walk

Producer inputs are the failed a0010 package, exit and events, the qualified epoch-25 lineage and its archive receipt [C03]. Consumers are the parsed three-seed receipt, the finite serial driver, the existing native launcher and the bounded startup readback [C04][C05]. The new native output root is distinct; source roots and historical receipts stay unchanged [C03]. A wrong source configuration, invalid checkpoint or existing output fails preparation; a wrong receipt or script binding or a live prior task process fails submission [C03][C05]. No new test suite is introduced [N01].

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
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\records\EVENT_20261206_2103_A0010_EXIT.md | adc797425b67f24a9ee9f8cc75c2132fe1e7cf046d1d59325b6b5bd0ce1f0f71
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6150_10.4.42.241\stdout.txt | bbabcfa34413b4222b414dbaf19822d49f2eec2d2ff96e27ffc3e876eca91126
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\prepare_resume11.py | 77672375b09f5e4c315f8d9f7518de1b99a9c4b931bc8c9242d90d8f2e0fb944
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\run_three_seeds_nas.py | e9f8541ba5b2814fb16bc1658bc2fc1e978eba79e1899b3ac80092980ff829e2
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\launch_verify11.sh | b3b92a012d80781dd9e9447d925988846becaab18d8e2de1fcd2ed7506faf807
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\observed\6151\TARGET_NAS_PARSE_RECEIPT.json | 131daa51c9308575b355baae876acf2f37bbe1f84296b07970b47b81d6aaaa31
C07 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 18 | contains "另有计算进程不要紧，只要剩余显存够，就可以启动"
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6151_10.4.42.241\stdout.txt | ad94c3de8f053ae935cd8582d33808e5e8059adf9ca5a09eb81f4224e655f580
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\PREPARE_DIFF.txt | c12f3ffa3b737cc887f26b0e51eeba177bc3f6e8fbd14eeca1399a7771eeed51
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\DRIVER_DIFF.txt | 4cfbd219534610c9cf9716ee38636b8a322b96ea512e58a318293bff67d810f6
C11 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\USER_INSTRUCTION_20261206_RESUME06.md | 8 | contains "先让06续跑起来"
C12 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\USER_INSTRUCTION_20261206_RESUME06.md | 9 | contains "不要重跑，切记千万不要重跑，是续跑"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\CHECK_PREPARED11_ROOTS_1.txt | 01e91a35079c299879fe7c06a08a0e5961c9b9e5101d91ded9d130fa81f17816
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\CHECK_PREPARED11_1.txt | a5c9e4a835fb68a40b9adbc21a3f96fbb3ef353541289045476c2a7121f664c3
C15 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 17 | contains "如果GPU1上剩余显存不够那就GPU0"
N01 | nocode | Owner-authorized ordinary recovery within retained scientific and storage limits; no new scientific acceptance or claim of fault resolution.
```
