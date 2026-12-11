# NDPNet two-seed training startup on 118

Tier 2 - An incorrect launch identity would cost several GPU-days. The runtime identity, first AdamW update and independent GPU process observation bind the active first seed.
Action: none

Seed 20261006 formally started at 22:47:56 Taipei time on 2026-12-02. The persistent serial supervisor has PID 1528575. The first training process has PID 1528577. At 22:48:09 Lightning had passed a real optimizer update, with the AdamW state at step one for the sampled parameter and state allocated for 1,259 parameters. The persisted config reports the formal run, 387,903 centers, 32 epochs, batch eight and four-step accumulation. The process command uses two loader workers. At 22:48:40 the 118 GPU monitor attributed 7,714 MiB to this training PID on RTX 4090 UUID GPU-24d17003-cd42-7adc-fa80-2da689e6f151. The contemporaneous device utilization was 70%. This observation is an instantaneous device reading. [C01][C02][C03][C04][N01]

At startup the launcher rehashed 100 local databases totaling 10,203,480,064 bytes, both seed orders, the training entry and the two serial-runner files. The active config and the launch identity receipt reported the same seed-order digest. The same supervisor carries 20261007 as the successor. It waits for successful exit of 20261006, its fit-end record and both reopenable 32-epoch checkpoints at the full optimizer count before the next process begins. The run root is /home/thsxw/ndpnet_womd_prep_20261202/formal_06_07 with per-seed logs/PIDs, supervisor log/PID and identity.log. The observed startup covers the first seed; the second seed was queued. [C01][C02][C03][C04][C05][C06][N01]

The preparatory one-center run exposed the installed Lightning checkpoint convention: both last.ckpt and epoch32.ckpt stored epoch 32. The original successor predicate rejected the rolling file on epoch 31 expectation, preserving the failure. The corrected predicate reopened the existing 06 files, accepted them and passed the independent 07 one-center handover. Those small runs belong to a separate output tree. [C05][C06][C07][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\launch_two_20261202\RELEASE_NDPNET_S06_S07_118.md | a57b3695fc22a7f7d8f164550e83358956bc21d7d0b99ae3f2bcd865db3b75da
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\launch_formal_118.txt | 7c77d448c08e2468f08395cdafd777dceac1a0f67b1de304ffa038144080c8fe
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\formal_startup_118.txt | e41ff92933d432c41d69f3105c9cf6c384ee5373a61bc236f3b2b0b5beb9d07b
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\formal_gpu_live_118.txt | cb88c34d18e64a9a5ec0abee8be400a5d2fdaf943b506c5d3e1a7df5a99df797
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\prepare_launcher_118_r2.sh | ced8652389c02e1df73517bed169dc0c43f47eb0c804bdf53292b6cb9a378016
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\checkpoint_trial_118_r2.txt | 43b42e360ef5eae79c8a94da71c9ccbc7735b997377dafc858b373aa294f8eaf
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\read_checkpoint_trial_118.txt | c0d45ec248b230e351bd7376823af1b722b5c50953de77ba16108896df64b494
N01 | nocode | Startup scope, temporal limits and checkpoint trial role.
```

