# CL829 fifth CUDA recovery — 2026-12-07 00:09

Tier 2 - An incorrect resume could replay credited epochs or waste registered compute; recover from qualified epoch 27 while preserving all failure evidence.
Action: launch T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\launch_verify12.sh

The designated seed 20261006 stopped at the fifth CUDA launch timeout in attempt a0011 at 23:48:54 +08 on 12-06, in epoch 28; completed publication runs through epoch 27 at global step 51327 with its NAS archive done in one attempt, no epoch-28 checkpoint exists, and the failed native process and its finite driver are gone [C01]. The user asked in this session to resume seed 06 again, at once, and earlier not to rerun it [C11][C12][C16].

The a0011 producer has been adapted for the new attempt, parent and checkpoint bindings, with no other line changed [C03][C09]. The new attempt is a0012, package evo_nas_cuda_recovery12, control nas_cuda_recovery12 and short work root fr12; the driver differs from the a0011 copy in the package and work-root lines alone [C04][C10]. On 241 the preparation copied native modules byte for byte, resolved all three configurations, kept the scientific binding equal to the trained parent and qualified the epoch-27 parent under the existing lineage and publication rules [C06][C08].

The returned seed-06 configuration extends the parent roots and verification roots of a0011 by one a0011 entry each, keeps replica_migration and the restart basis unchanged, and the seed-07 and seed-08 configurations differ from a0011 in the application binding alone [C13][C14].

At 00:07 GPU1 had 24582 MiB free with another user's process 1429795 using 7469 MiB, above the inherited 22528 MiB admission rule; GPU0 had 32115 MiB free with no compute process [C08]. The owner allowed starting beside other compute processes when free memory suffices, and GPU0 if GPU1 lacks memory [C07][C15]. This package keeps GPU1 because its admission passed; the driver rechecks identity and free memory immediately before the child starts and waits if the rule fails [C04].

Execution uses the finite driver, which leaves a training failure for explicit recovery instead of restarting it [C04]. The same connection then reads startup back for at most 700 seconds: fresh updates in epoch 28 starting at global step 51327, RNG restored at completed epoch 27, loaded configuration and entry code equal to the bound ones, and process I/O, GPU and CPU readings [C05]. Already credited epochs 1 to 27 are not recomputed [C03][C05].

The recurring CUDA timeout cause remains unconfirmed; this recovery does not claim to repair it [C01][N01].

## Scope and walk

Producer inputs are the failed a0011 package, exit and events, the qualified epoch-27 lineage and its archive receipt [C03]. Consumers are the parsed three-seed receipt, the finite serial driver, the existing native launcher and the bounded startup readback [C04][C05]. The new native output root is distinct; source roots and historical receipts stay unchanged [C03]. A wrong source configuration, invalid checkpoint or existing output fails preparation; a wrong receipt or script binding or a live prior task process fails submission [C03][C05]. No new test suite is introduced [N01].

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
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6179_10.4.42.241\stdout.txt | c73b8e4a0652c37cf5f2b385fb4ca712baaa3a715e17296630d7d298f21efc10
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\prepare_resume12.py | 400fc46c2bee684f133b306176fe99edece8c9e86d5104cbd8cf333312a21a5a
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\run_three_seeds_nas.py | 112f8d8d77e3968f703e355fda3ed89d68ec59d5c99f43237a7f4c34ad903519
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\launch_verify12.sh | 04c2cd8a5ef32d17e0a7f928d5810913d2bd2b9904b6c6395c9bc18aec990033
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\observed\6181\TARGET_NAS_PARSE_RECEIPT.json | 2ad0883c904224a8b2a7bf662fa716588646c9d4c8d862ae5118628bb436a83d
C07 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 18 | contains "另有计算进程不要紧，只要剩余显存够，就可以启动"
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6181_10.4.42.241\stdout.txt | dc27ef7f04262d65feaaa3298af1274c9a9b162b0dcc741ded59f1235a1f75ba
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\PREPARE_DIFF.txt | 823b7425802661f68f008e5144a1ed9282172a5db767d6ecb02b816e0566a04e
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\DRIVER_DIFF.txt | 07a1483f5963d0bb84317481db56680b44c982bf4219680576a38e39416af77a
C11 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\USER_INSTRUCTION_20261207_RESUME06.md | 8 | contains "06又断了，请你继续让它续跑"
C12 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\USER_INSTRUCTION_20261206_RESUME06.md | 9 | contains "不要重跑，切记千万不要重跑，是续跑"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\CHECK_PREPARED12_ROOTS_1.txt | 6148c897a5ec42fac9feae21e2ceacd669acc3e4baacbc5c5b0cdbf72c43f7cd
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\CHECK_PREPARED12_1.txt | 059eda8e4d52499a3b3adf08a98400fd2ae2a1335ca4a0abc13dbd19d491ade3
C15 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 17 | contains "如果GPU1上剩余显存不够那就GPU0"
C16 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery12\USER_INSTRUCTION_20261207_RESUME06.md | 9 | contains "现在马上连，马上检查和续跑"
N01 | nocode | Owner-authorized ordinary recovery within retained scientific and storage limits; no new scientific acceptance or claim of fault resolution.
```
