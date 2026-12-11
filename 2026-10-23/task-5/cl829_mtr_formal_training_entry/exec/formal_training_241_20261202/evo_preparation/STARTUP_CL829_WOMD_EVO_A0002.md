# CL829 WOMD EVO migration completion and a0002 startup

Tier 2 - Incorrect identity or copy evidence could waste formal training; recovery retains the registered run, original HDD inputs and verified relocated data.
Action: none

The reviewed R2 migration has completed, the three EVO configurations passed the existing target parsers, and the designated first-seed a0002 process has entered real training on host 241 GPU 0. This readback follows the existing CL635/current v5 discipline and the two execution releases [C01][C02][C03][C04][C05][C06].

## Migration outcome

The finite R2 job finished at 02:58:59 Taipei with 200 verified files and 207,710,120,718 bytes, an empty error list, and wrapper exit code 0. Its actual elapsed time was 15,784.90 seconds, approximately 4 hours 23 minutes. The returned file receipts match the frozen input manifest locally, including destination paths, byte counts and digests [C03][C07].

The old data tree retained 107,714,717,374 bytes across 3,021 manifest entries on HDD. The old WOMD tree retained 81,431,770,564 bytes across 51,260 entries, including its directory symlink. Both ledgers record equality between source-before, destination and source-after. Readback confirmed the old paths resolve to the reviewed HDD destinations, the aside directories are absent, and cache_v2 retains its original link target [C03][C07].

The original MTR HDD inputs remain present [C07]. EVO input files have their expected sizes and the completed transfer has no remaining part files [C07]. The completion readback recorded 143,507,300,352 bytes free on EVO and 2,605,763,350,528 bytes free on HDD; these are shared-volume observations [C07].

## Target installation and actual startup

The original bound installer returned PASS for resolve, check_flow, MTR options and application loading for seeds 20261006, 20261007 and 20261008. Their returned configuration digests equal the accepted EVO candidates [C04][C08].

| Item | Actual readback |
|---|---|
| Seed / designated attempt | 20261006 / cl829-mtr-womd-s20261006-a0002 [C06] |
| Internal run / branch | ce4b35368e6840d9924353fbc17e76af / bce4b35368e6840d9 [C06][C10] |
| Launch time | 03:02:01 Taipei [C05] |
| Training PID / runner PID | 3100164 / 3100162 [C05][C06] |
| GPU | RTX 5090, GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, PCI 00000000:02:00.0 [C05][C06][C10] |
| Configuration SHA-256 | 1cce2e75ce99d819b855370728ba8a7d12893c9e7132e3320e7e1c0fca7f80ae [C11] |
| Launcher SHA-256 | f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746 [C06][C13] |
| First microbatch | Epoch 1, batch index 0, 64 samples, torch.float32, global step 0 [C06] |
| First optimizer update | Epoch 1, batch index 3, global step 1 [C06] |
| Latest startup sample | Epoch 1, batch index 154, global step 38 [C06] |

The process's own launch record binds the accepted configuration, launcher, interpreter and GPU environment. Its events record the 486,484-member dataset, 40 epochs, batch 64, accumulation 4, strict deterministic mode, benchmark disabled and 32-true precision. Input binding returned before these real training steps; the accepted scientific recipe and frozen order continue under the reviewed storage change [C02][C06][C10].

At the 03:09 startup read, the training process used 20,786 MiB and GPU 0 had 9,288 MiB free with 99% utilization alongside another process. The measured vmstat interval was 55% user, 11% system, 28% idle and 5% I/O wait, with block input/output of 357,368/376 KiB/s. These are shared-host readings [C14].

## Records and continuation

The target runner directory is /home/thsxw/mtr_formal_241/formal_training_evo_20261202/s20261006. The actual run directory is /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0002/runs/ce4b35368e6840d9924353fbc17e76af. Local startup_evo_s20261006 retains returned configuration, run record, events, launch, run script, parser receipt, stderr and first-step samples with verified transport digests [C06].

The PC receiver code and existing per-seed archive roots remain available. The prelaunch PC snapshot had 111,512,363,008 bytes free, enough for the first seed's 40 reference-sized checkpoint payloads plus the existing 20 GiB free floor. At the same reference size, retaining all 120 payloads plus that floor would require about 4.04 GB more than this snapshot. This is a later retention-capacity issue; actual checkpoint sizes and shared free space remain observations for the existing per-request checks [C12][N02].

Training continues during this report. The attached execution session remains responsible for checkpoint requests and acknowledgements. Next, the existing reader will summarize the first 2,048 consecutive formal microbatches and the complete first epoch; the two-week projection includes preparation, initialization and checkpoint receipt time. No full-seed completion or two-week feasibility result is asserted by this startup readback [C01][C02][C06][N01].

Closed evidence roles: R2 completion and copy receipts, two relocation ledgers and link handoff, installed target parser results, actual launch-bound identity, first training steps and shared resource readings. Upstream environment and scientific acceptance retain their accepted scope; full training completion, actual epoch checkpoint receipts and complete-epoch throughput remain pending [C01][C02][N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_CONCURRENT_TRANSFER_R2.md | 6197178c95242a9d033a985e63d04f6cca1936ce880fa7f234053853bee76762
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_EVO_SWITCH_AND_A0002.md | 1ce3bb6cb5097e220ef7e393e3804465f872492df97e36e692073115eba09b71
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\MIGRATION_COMPLETION_SUMMARY.json | 9048bf53b03a410478f4195ed33c0d938061f1db428bc190f316e10999b96326
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5521_10.4.42.241\stdout.txt | 26fa5d8acccdf041e02be6d3d85c889e77e622c0027e6217354cb5b91aba5b3b
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5522_10.4.42.241\stdout.txt | 57136f7e365864e3c3560c5aa53a70ca385ed6e3e79f0d26d843f363df7fa7f3
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\startup_evo_s20261006\STARTUP_READBACK.json | e4584e0f54f35b321a9efe5f9a903aead18744e203c71f2c4c3da301e4e8f47c
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\completion_readback\COMPLETION_READBACK.json | 1eca843df879848b7a6603bbf123865b1d54896b471bbeb08623eda2ef349d7d
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\startup_evo_s20261006\TARGET_PARSE_RECEIPT.json | 8652936698d3464f3ca851ef53d69c92cc51c331723b74f727c54faa930dd13f
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\startup_evo_s20261006\run_events.jsonl | 5159a61cd07fe56af8a41ad908f832702da0d8ff1e8b31911e678bc3145b4767
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\startup_evo_s20261006\MTR_WOMD_S20261006_EVO_CANDIDATE.json | 1cce2e75ce99d819b855370728ba8a7d12893c9e7132e3320e7e1c0fca7f80ae
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\PC_EVO_PRELAUNCH_READBACK.json | 8aec40080f3650b1fa59cd18956bf0924535a0fd3dc8f8999203f73747110725
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\entry_launcher.py | f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5524_10.4.42.241\stdout.txt | 9d2c10dcc355b79ccd3bd8f27dd306ca253f1d431696cb2926990bb3cd19ee85
N01 | nocode | Existing authorized continuation and pending observations; not a new release or a claim of future training completion.
N02 | nocode | PC capacity projection from the saved snapshot and existing checkpoint reference; not a new threshold, archive tool or automatic deletion instruction.
```
