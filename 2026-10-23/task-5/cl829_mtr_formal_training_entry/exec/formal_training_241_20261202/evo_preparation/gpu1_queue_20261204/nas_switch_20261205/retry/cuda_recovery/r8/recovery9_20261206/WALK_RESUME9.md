# Second CUDA timeout recovery — 2026-12-06 10:13

Tier 2 - Incorrect recovery could replay credited epochs or waste registered compute; recover from the qualified epoch-16 checkpoint and retained failure records.
Action: launch T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\recovery9_20261206\launch_resume9.sh

The active a0008 attempt exited with another CUDA launch timeout at epoch 17 microbatch 5768/7602, after qualified checkpoints through epoch 16. The last source checkpoint has global step 30416. The failed child and finite driver are gone [C01]. This is a different failure position from the previous epoch-4 interruption; it is not evidence that a particular input or driver component is the cause [C01][N01].

The current GPU reports recovery action None, 32129 MiB free and 34 degrees C; host memory and task-output disk have available capacity. NAS mount identity is unchanged. The producer confirmed equal epoch-16 source/replica sizes and equal receipt bytes, then qualified the epoch-16 parent and parsed all three configurations [C02][C03]. Existing native publication records retain epochs 4..16, with the last NAS transfer/readback completing in about 36 seconds [C01].

Continue the existing designated seed as a0009 from epoch 16, repeating the incomplete seventeenth epoch. The new package/control/work roots are `evo_nas_cuda_recovery9`, `nas_cuda_recovery9` and short `fr9`, under `/home/thsxw/mtr_formal_241`. The remaining scientific allowance is 24+40+40 epochs [C02][C03][C04][C05]. The producer copies the seventeen native entry modules byte-for-byte, extends the registered attempt history and retains prior failures. The canonical scientific binding equals the trained parent. Frozen inputs, order, FP32 recipe, optimizer, scheduler, NAS retry and GPU1 admission remain unchanged [C02][C03][C04].

The driver remains finite, with no automatic training restart loop. Actual next-epoch update, native RNG restoration, loaded bytes and resource readback will establish recovery; prior scientific acceptance is credited without new S1 or diagnostic CUDA workloads [C04][C05][N02]. Existing 241 originals and PC payloads remain retained [C03][C05][N02].

Kernel execution timeout is still enabled. Readable configuration fragments do not establish the originating driver fault, and kernel logs remain inaccessible to this account [C02]. This restart does not resolve the recurrence cause. Shared Xorg/driver settings and other users' jobs are outside this repair; no reset or system configuration change is included [C04][C05][N01][N02]. The concrete remaining administrator input is the NVRM/Xid record around the two failures and a GPU1-specific review of the shared driver watchdog policy [C02][N01].

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6089_10.4.42.241\stdout.txt | 471dd20536942706eef034bb26b9a3c71fd56663fa6c6f22378a8002009361ad
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6090_10.4.42.241\stdout.txt | ba4014e44a360fe0e985a3d8d987f36e3cfe673de68f0ec2373d1a216a10909f
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\recovery9_20261206\prepare_resume9.py | 04d6179c02593de7f2bf62fafab4a7b006a3ce2f8eb413ada8453997685862a5
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\recovery9_20261206\run_three_seeds_nas.py | ad09ec7d4f7c930df8ad9d8c5d697b08beeb782b37cb561dc76caeb637696ae9
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\recovery9_20261206\launch_resume9.sh | 790446b3470d20a2d0f8e32cb1e458ae2ecf5c2eca751965cc58ac8875686a74
N01 | nocode | Diagnostic uncertainty and specific missing administrator evidence; no claim that restart or watchdog changes have fixed the original fault.
N02 | nocode | Owner-authorized ordinary recovery, credited science and retained-storage scope; no new experiment, shared-system change or test framework.
```
