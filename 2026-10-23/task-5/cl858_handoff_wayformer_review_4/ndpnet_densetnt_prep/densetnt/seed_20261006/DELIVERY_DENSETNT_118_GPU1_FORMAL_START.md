# DenseTNT formal training started on 118 GPU 1

Tier 1 - A wrong launch-identity claim would mislead the owner about an active multi-day job. The evidence can be checked against the live controller, child and GPU.
Action: none

At 23:00:43 Taipei on December 2, 2026, the released serial supervisor started the formal 20261006 worker on 118 GPU 1. The supervisor PID was 2493035 and the worker PID was 2493040. The subsequent read found both recorded process identities alive, with the worker occupying 8,198 MiB on RTX 4090 UUID GPU-911e7491-9515-5b40-860a-2a3e24c60be8. The separate compute process on GPU 0 remained on its own device. The first formal Adam update completed at 23:00:48.412168 Taipei. The recorded optimizer step was one with 76 populated parameter states and a finite sampled first-moment tensor. [C01][C02][C03][C04]

The worker loaded the released native entry using Torch 2.11.0+cu128 and its real global order. Its own log reported 387,903 members, batch 16 and 24,244 updates per epoch. The controller rechecked the deployed control digests, both seed order identities, local data and occupancy before the spend. The attached launch command exited zero after starting the detached controller; the subsequent independent status call returned zero. [C01][C02][C04]

Seed 20261007 was pending at this observation. Its queued transition requires normal exit of 06 and CPU read-back of the matching final epoch-30 checkpoint with 727,320 Adam steps; it then waits for GPU 1 to be free. A failed worker or wrong checkpoint stops the serial chain. Both formal seed directories and their logs reside below the private serial_20261006_20261007 directory named in the release. The initial GPU application reading is a snapshot. Per-epoch cumulative allocated and reserved peaks come from the native training log and checkpoint. [C02][C04][C05][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\formal_start.txt | 4d31850654b2e8499436dbf7d14ddda4e64839bc2261655fea8dbdfb11055e04
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\formal_status.txt | 3e9cd99f5a7f4301f60a565f03feacec50347d93b8169433fff3923d3130a850
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\formal_nvidia_before.txt | 63df2a4d26fd4727ab9640319d4640cdd9936364b5c06bb5bdc1be0460739385
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\launch_two_20261202\RELEASE_DENSETNT_S06_S07_118.md | 00f4a08d1b98e4461b512cdfa81005e2760eb61787ff3b7cc2eaeac7c400c309
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\DELIVERY_DENSE_GPU1_SERIAL_PREFLIGHT.md | f328ac320fd4caad3972d4ee140f843b95245e43ef8313590eb1b62eae3d9692
N01 | nocode | Status at the observed instant and interpretation of the GPU reading.
```
