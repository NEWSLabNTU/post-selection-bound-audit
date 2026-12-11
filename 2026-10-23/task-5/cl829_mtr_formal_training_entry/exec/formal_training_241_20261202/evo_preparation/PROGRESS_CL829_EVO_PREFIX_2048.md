# CL829 EVO formal first-prefix throughput

Tier 1 - A premature runtime projection could misstate the deadline; recovery retains the exact formal timing and distinguishes pending epoch and archive costs.
Action: none

The designated first seed continues under the accepted a0002 startup. The existing reader has now summarized the first 2,048 consecutive formal microbatches, covering 131,072 samples and 27 training roots in frozen order. This is the requested provisional prefix; the complete first epoch and its actual checkpoint receipt remain pending [C01][C02][C03][N01].

| Actual window | Inclusive prefix | After first 64 microbatches |
|---|---:|---:|
| Microbatches | 2,048 | 1,984 |
| Elapsed timing span, seconds | 2,364.768 | 2,275.593 |
| Seconds per microbatch | 1.154672 | 1.146972 |
| Batch callback span mean, seconds | 0.905139 | 0.897397 |
| Between-batch span mean, seconds | 0.249533 | 0.249575 |

The existing timing reader produced these values from the actual run directory /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0002/runs/ce4b35368e6840d9924353fbc17e76af. It returned the accepted configuration and frozen-order digests. The measured reader digest equals the originally bound reader [C02][C03][C06].

## Conditional time budget

Use the inclusive prefix rate for this provisional budget. Extrapolated training time is 4.0638 days per full seed, or 12.1914 days for the three full seeds. Actual elapsed time from the original launch to the a0002 epoch-start timing mark is 27,503.38 seconds, retaining the original attempt, migration and intervening preparation. This seed's mapped initialization was 240.84 seconds; projecting the same initialization for the next two seeds adds 481.68 seconds [C04][C05].

The resulting baseline is 12.5153 days before the still-unmeasured epoch publication and receipt costs. Anchoring the two-week planning budget at the original launch leaves 128,277.11 seconds, or 35.63 hours, for the 120 epoch publications and receipts: an average available allowance of 1,068.98 seconds, approximately 17.82 minutes, per epoch [C04][C05].

This allowance must cover the actual checkpoint publication, digest work, request discovery, PC transfer, second-host verification and acknowledgement. It is an available budget, not an observed archive duration. The reader's boolean reflects the explicitly supplied baseline overhead and does not establish that the end-to-end task fits fourteen days [C04][N02].

The original-launch deadline anchor and the two future initialization durations are explicit planning assumptions. Complete-epoch timing, changing shared load and the actual first publication/PC receipt can change this projection. No two-week feasibility verdict is issued from this prefix [C04][C05][N02].

## Actual resources and next observation

At the throughput read, the MTR process used 20,886 MiB on the assigned GPU 0, with 11,237 MiB free. Its instantaneous GPU utilization sample was 0%; the measured vmstat interval was 43% user, 14% system, 32% idle and 11% I/O wait, with block input/output of 117,944/266,876 KiB/s. These are shared-host instantaneous readings, not average GPU duty or task-attributed disk traffic [C03].

Continue the current training and existing per-request PC receiver. The next budget read uses the complete first epoch and actual publication/replica timing. The accepted scientific configuration, frozen members and order remain in force; the prefix measurement adds no training segment or numerical acceptance run [C01][N01].

Closed roles: actual prefix output, reader identity, frozen-window coverage, paired same-host clocks, original and current launch anchors, and conditional budget arithmetic. Pending: complete-epoch representativeness, actual epoch-end publication and PC receipt cost, subsequent seeds and terminal chains [C01][C02][C04][C05][N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\ACCEPT_CL829_EVO_A0002_STARTUP.md | e1565002ad10f25b94410407cd5c00514bfbbb15621c8f11ae99883ee5b0e101
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\THROUGHPUT_PREFIX_2048.json | e580345dc92fc75e17d8f60f29f92b14289daae397df8cddc1cbcb0a11f45ecf
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5529_10.4.42.241\stdout.txt | 9e912582561d65a1edcb7864ca5f4d9c692b076f04dc1eb6ae935265798853b1
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\PREFIX_BUDGET_READBACK.json | 9b28e158a61d2e80d31f1b3322114a090a4094198cfde34b6dc0699a7c246b0f
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\TIMING_CLOCK_READBACK.json | 787d5d0adb661891cb57da4eef88c52932f17686f95d7c884c011cf5c2b028dd
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\read_evo_throughput.py | d2f792975a45ff06cc6f5aadde907cbdea7cb07c0b22d7cee5a22445793d1e23
N01 | nocode | Existing authorized continuation and pending observations; not a new scientific acceptance or training launch.
N02 | nocode | Explicit engineering-budget interpretation and pending-cost disposition; not an assertion that unknown archive costs are zero or that the reader's conditional boolean is a full-task acceptance.
```
