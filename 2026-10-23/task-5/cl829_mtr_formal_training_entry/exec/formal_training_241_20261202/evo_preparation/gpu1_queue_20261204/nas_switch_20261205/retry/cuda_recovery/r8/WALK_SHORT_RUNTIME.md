# Corrected private runtime continuation — 2026-12-05 13:43

Tier 2 - A bad startup adapter wastes initialization or repeats uncredited work; recover from retained epoch-3 checkpoints and exact failed-attempt records.
Action: launch T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\launch_cuda_resume.sh

The preceding CUDA recovery walk remains the scientific and resource basis. Its a0007 startup stalled on AF_UNIX path length before any training update. The executor introduced the overlong private runtime path. The normal TERM wait did not complete; the zero-step native process and its private descendants were then terminated after UID, start-tick, process-group and zero-step checks. Records and checkpoints were retained [C01][C02][C03][N01].

The corrected driver uses `/home/thsxw/mtr_formal_241/fr8` as its private work root. The per-seed temporary path is 44 bytes and the observed multiprocessing socket-name pattern totals 76 bytes, shorter than the previous working path. Entry code and scientific settings remain unchanged; the three configurations parsed and the epoch-3 checkpoint qualified with the existing canonical scientific binding [C02][C04][C05]. This targets the startup adapter fault, not the unconfirmed original CUDA timeout cause [N01].

Continue the designated seed as a0008 from a0005's epoch-3 checkpoint, retaining failed attempts a0006 and a0007. The incomplete fourth epoch must be repeated; the completed first three epochs remain credited [C02][C05]. Writes use the new `evo_nas_cuda_recovery8` package, `nas_cuda_recovery8` control, private `fr8` work and fresh a0008 output. NAS destinations and the finite three-seed/GPU1 admission sequence are retained [C04][C05][C06]. Existing scientific acceptance is credited without additional S1, benchmarks or failure simulations [N01]. Actual next-epoch updates will establish startup recovery [C06].

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\WALK_CUDA_RECOVERY.md | 92765cc6aefad2a254ef031a30e6a27c1ca06d663f51bb5dc3a8ee3f5cdaa5ac
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5805_10.4.42.241\stdout.txt | 94207baca75c7ec527933b1b583888c6d70a1c02c76d9e379079afd246b21e8a
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\stop_startup_and_prepare8.sh | 8d30d5f12f0e598cb403ac89ffcea19f42cea91b17b535222be6445618940b52
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\run_three_seeds_nas.py | 382c9023c8395ec22e92d4d26ba33fae5574afef5670d15631dee05d4e6b35c9
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\prepare_cuda_resume.py | e414ae9dfecfc1ca9774fe8bdf8449828abd13d00b8f3caa46f452b851750a6c
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\r8\launch_cuda_resume.sh | 3cb02a88ccc010c3198f6ff915b8d1013dde5fe55b45671da4240adf9e137893
N01 | nocode | Credited prior scientific scope, explicit own startup fault and diagnostic limitation; no claim of resolving the original CUDA cause.
```
