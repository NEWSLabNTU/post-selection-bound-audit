# DenseTNT terminal retry r2 — CPU recovery passed, GPU deferred

Tier 1 - Unknown sample headroom must not be probed by another forward [C03].
Action: none

The private NumPy 1.26.4 binary wheel is installed under `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/dense06_np1264` [C01]. The accepted interpreter resolved this version and path in the CPU subprocess with CUDA_VISIBLE_DEVICES empty and process-local PYTHONPATH [C01][N01]. No shared venv/system-package changes, alias, pickle patch, model-source change or extension rebuild was performed [N01].

The CPU command resolved numpy._core.multiarray._reconstruct, imported the actual DenseTNT branch and existing extension, rehashed the original last.pt and successfully loaded it using map_location=cpu and weights_only=False [C01][N01]. The weight SHA matches the original completion receipt [C01]. The loaded state has 102 model entries, epoch 30, seed 20261006, registered seed order, 387,903 members, batch 16 and 24,244 updates per epoch, matching the original receipt with exit 0 [C01]. CPU loading and imports performed no model forward [N01].

The subsequent GPU observation is timestamped in C01: assigned RTX 5090 UUID GPU-d009f623-6933-aef3-659f-46d609b322b8, total 32,607 MiB, free 5,885 MiB, used 26,227 MiB, utilization 87 percent [C01]. Another compute process, PID 2797089, occupies 26,204 MiB [C01]. There is no measured peak for this terminal sample and these readings cannot certify sufficient headroom [C03][N01]. Therefore the GPU invocation is deferred exactly as required by the supplement, without eviction, capacity probing, watcher or forward [C03][N01]. The single retry has not been consumed [N01].

The accepted adapter digest remains unchanged [C02][N01]. The first failed sample directory is preserved and empty, while sample_densetnt_20261006_terminal_r2 does not exist [C02]. No retry SQLite, committed rows, trajectory/score/Top-1 results, rehearsal artifact or writer receipt exists [C02][N01]. This is a CPU-success / capacity-deferred handback, not a successful four-row sample [N01].

Next permitted step is an on-demand reading of the assigned GPU when capacity is available, followed by the same one authorized foreground four-action invocation in the supplement, then closed SQLite readback [C03]. Do not infer capacity from training peaks [C03]. The original checkpoint and completion receipt remain in the existing checkpoints/densetnt/20261006 directory, and full-ledger production on both hosts remains paused [C03][N01].

```claims
C01 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/retry_r2/cpu_and_capacity.txt | 4ef9299cf6746c444ff8411b83111bdfb878f9d9b3800bc157143004a9a98238
C02 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/retry_r2/disposition.txt | f2204617333bc894b880712714d032353cc0fc7d1011881eb35c253b185e55e9
C03 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/SUPPLEMENT_DENSE06_NUMPY1264_SAMPLE_RETRY.md | dfc6900612a63cdf0230e08784a27d5b70559caba11b95c834c5db2b749f183c
N01 | nocode | Executor scope account and capacity interpretation, not measured GPU forward behavior or expanded authority.
```
