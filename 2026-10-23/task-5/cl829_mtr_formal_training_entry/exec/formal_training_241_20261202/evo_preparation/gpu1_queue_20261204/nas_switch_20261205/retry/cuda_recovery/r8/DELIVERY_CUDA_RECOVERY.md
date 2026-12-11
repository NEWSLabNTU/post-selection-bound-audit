# CUDA interruption and recovered progress — 2026-12-05 13:48

Tier 2 - A misreported recovery can waste compute or erase credited training; recover from retained checkpoints and exact native run records.
Action: none

Training did stop. The a0006 child exited at 13:24:41 Taipei after a CUDA launch timeout. Its final completed step was epoch 4, microbatch 7400/7602, global step 7553. It saved no checkpoint and emitted no NAS archival events [C01]. The qualified prefix remains epochs 1..3; the incomplete fourth epoch requires recomputation [C01][C02]. The reported stack was a batch transfer, while the CUDA message warns that asynchronous reporting can obscure the originating operation. The original root cause remains unconfirmed [C01][N01].

The executor then introduced an overlong private runtime directory in a0007. It stalled on AF_UNIX path length before any training updates. TERM did not return; the verified zero-step native process and its private descendants were terminated, with output retained [C03][C04]. The corrected a0008 driver uses the short private work root `/home/thsxw/mtr_formal_241/fr8`. Native TMPDIR readback confirms the corrected path [C02][C04].

At 13:46:55 Taipei, a0008 was actively updating on GPU1: epoch 4 microbatch 39/7602, global step 5712, with the last step less than one second old [C02]. Its first resumed step was epoch 4/global step 5703. Native parent verification credited epochs 1, 2 and 3 and restored RNG at completed epoch 3 [C02]. Native PID is 638657 and the finite driver PID is 638649. Seeds 20261007 and 20261008 remain queued [C02].

The loaded configuration and canonical scientific binding matched, and the seventeen native entry-module digests equal the previous attempt's. The model, optimizer, scheduler, sample order, FP32 recipe and NAS retry implementation are retained [C02][C05]. This establishes resumed production updates and startup-path recovery; it does not establish that the original late CUDA timeout cannot recur [C02][N01]. No S1 rerun, extra diagnostic CUDA workload, driver change or GPU reset was performed [C03][C04][N02].

At the concurrent snapshot, GPU1 used/free memory was 20774/11377 MiB, with 20744 MiB attributed to the native child and instantaneous utilization 74 percent. Shared-host CPU user/system/idle/I/O-wait was 33/7/51/8 percent; block input/output was 58684/176 KiB/s [C02]. These rounded host counters are not an attribution of the original CUDA failure [N01].

The first-seed ETA was recomputed from the observed current time and the latest complete epoch's production span. It is approximately December 7 at 06:00 Taipei, conditional on that rate and the prior NAS-copy reference. The failed fourth-epoch compute and startup delay remain elapsed time in this estimate; future shared load, NAS waits and publication overhead remain uncertain [C06]. First publication by the NAS retry implementation is still a future observation [C02][N01]. Original 241 checkpoints and failed-attempt records are retained; PC payload cleanup remains tied to full three-seed completion [C03][C04][N02].

Closed roles: CUDA failure/exit, GPU read-only status, own startup adapter failure and termination, short-path producer/launcher, qualified epoch-3 origin, launch-bound unchanged code, real resumed updates and current resource readback [C01][C02][C03][C04][C05][C07]. Unavailable evidence: system kernel logs, restricted by host permissions. Scientific acceptance remains credited within the unchanged configuration; lasting GPU stability and future archive completion are unobserved [C02][C07][N01][N02].

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5795_10.4.42.241\stdout.txt | 35b1809f2081dca009f35d4afdf092bef75e19dd72543fc67dd2c825e4327b1e
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\RECOVERY_READBACK_5807.json | 4744238df4568bfce1256969396eefe430e3610d236ccdb4eb0ef9e56aab7be2
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5805_10.4.42.241\stdout.txt | 94207baca75c7ec527933b1b583888c6d70a1c02c76d9e379079afd246b21e8a
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\WALK_SHORT_RUNTIME.md | 8ac55d4ce863f199acc80c0c7b26f24d137a61ac935588cf1eaeb7ec3f5e7923
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\observed\5807\run_record.json | e994d8d069fbf5e6d389d192bd682ca2a24535da0e4b5316fdaba03662096488
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\FIRST_SEED_ETA.json | a71a97fd3fab26b2a6c3f3cc88ed76025c1f07c98e403e43f6305b4cde67ee22
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5798_10.4.42.241\stdout.txt | 7d73a0ef9250c016f76a69cd974fcfdeabdc063ac655fa480b04f2eb1a1e639a
N01 | nocode | Explicit limits of diagnosis, snapshot interpretation, timing projection and future observations; no lasting-stability claim.
N02 | nocode | Credited scientific/operational scope and original retention/cleanup instructions; no new experiment or acceptance criterion.
```
