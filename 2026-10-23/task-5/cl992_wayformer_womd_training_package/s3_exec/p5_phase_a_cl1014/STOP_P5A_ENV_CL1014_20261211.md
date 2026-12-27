# CL1014 phase A: steps 0 and 1 done; stopped before the builder: the permitted 241 Python cannot import the bound Wayformer dataset code

Tier 1 - if this is wrong the P5 builder runs under an environment that differs from the training writer's, or waits for nothing; recovered by: nothing was written on 241, no builder exists yet, the rehearsal folder was not created [C01].
Action: read-only [C02]

Written 2026-12-11 20:17, session 「Wayformer WOMD 缓存构建执行」 (side B executor), for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C03].
Received: dispatch CL1014 phase A 28daa252... with receipt `_2` ending `RESULT: PASS` on those bytes, and ruling record CL1018 5da7bece... (receipt PASS) [C04][C05]. CL1018 is noted; nothing to do for it now.

## 1 Step 0

- Eleven digests checked by a saved script (recorded before the run): the dispatch, CL1018, my stop report, `ssh_log.py`, the MTR builder, its rehearsal, the access-log form, discipline v4, the bound `base_dataset.py`, the deployed training writer and the W writer copy; all equal [C06][C07][C08].
- No file or observed state contradicts the dispatch's reasons. The window list on 241 has the bound digest and 5,858 lines (step 1 below).

## 2 Step 1 (241, #6830, 20:14, read-only)

- `nvidia-smi`: both GPUs in use by other jobs (11,539 MiB / 100% and 20,876 MiB / 94%); nothing of mine touches them [C09].
- `/mnt/evo` available 56,056,188,928 B [C10].
- `cache/WINDOWS.jsonl`: SHA-256 cde6c99c..., 5,858 lines [C11][C12]. The rehearsal folder does not exist yet [C13].
- Python: `env_stage0_py39_plan2` (3.9.23) has numpy 1.23.5, h5py 3.14.0 with LZF, scenarionet, metadrive, tqdm and matplotlib, but **no torch and no omegaconf** [C14][C15]. scipy was not probed.

## 3 Why this stops the builder

- The training writer runs the bound `WayformerDataset` path (`process_data_chunk` -> `preprocess` -> `process` -> `postprocess`, `base_dataset.py` c190bd89...) with an OmegaConf config [C16][C17].
- `base_dataset.py` and `common_utils.py` import torch at module load (`import torch`, `torch.utils.data.Dataset` / `Sampler`) [C18][C19]. In the fields P5 stores, the numeric work is numpy: the rotation called is `rotate_points_along_z` (numpy, line 131), not the torch variant (line 99) [C20][C21]. torch is used only by `remove_outliers` (false in the training config) and `collate_fn` [C22][C23].
- So the code cannot be imported in the permitted environment. Making it run there means substituting two imports, which bears on P4 (same transformation as the training writer). The interpreter the MTR evaluation build used is `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python` [C24], which is outside the phase A read list [C25]. I stop and ask, rather than read outside the list or choose the substitution myself.

## 4 Question: which environment

- **A (my recommendation).** Add 241 READ for `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128` (the interpreter MTR's evaluation build ran under). First call: a read-only probe of its torch, omegaconf, numpy, scipy, h5py/LZF, metadrive and scenarionet versions. The four bound UniTraj files go into the rehearsal folder as digest-checked copies, so no other UniTraj tree is read. One question stays open under A: whether its numpy and scipy match the 142 training venv. Phase A found that the training `file_list.pkl` refers to `numpy._core`, a numpy 2 module, while `env_stage0` has numpy 1.23.5 [C26].
- **B.** Stay in `env_stage0_py39_plan2`. Replace `torch` with an import-time stub that provides just `utils.data.Dataset` and `Sampler` as plain base classes and raises on any other attribute, and give the config as a read-only attribute mapping in place of OmegaConf [N01]. A check then shows that no stubbed attribute is touched during a build. scipy still needs a probe.
- **Either way, a proposal for P4.** Compare per-field digests of the stored history and map fields for a fixed set of training ego records between the builder output (on 241) and the real training cache on 142, where the ego is a training centre. Digests alone cross hosts, through the PC records [N01]. This needs 142 READ for this line's training cache under `/tmp3/thsxw_wf/womd_v1`, which phase A does not list. Without it, P4 rests on a same-host comparison with the native training path, which cannot show an environment difference between 241 and 142.

Two further points, for the plan and not to be ruled now:
- The evaluation branch sets `only_train_on_ego` true. The training config has it false, with centres taken from the scenario's `tracks_to_predict` [C27][C28]. MTR's evaluation build set it the same way [C29].
- `postprocess` (Kalman difficulty and trajectory type, both computed from the future) is not called. Without it, `process_data_chunk` cannot write its `file_info`, so the builder writes its own `file_list.pkl`, as MTR's did [C30].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl1018_womd_noise_after_main_reads
READ   | pc  | T5\cl722_mtr_trial_dispatch\records\supp06_20261129
READ   | pc  | T5\cl196_womd_probe_stage0
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
READ   | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
```

```claims
N01 | nocode | proposed options for the coordinator to choose; nothing of them is built or run
C01 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 13 | contains "cannot access '/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal': No such file or directory"
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\s1_241_facts.sh | 4fc0d4b2c5d8db76df0441a657796ff6b98e089f3309eef6947ced8a97ac0f5d
C03 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C04 | line | T5\cl1014_wfwomd_p5_and_n0_gates\CLAIMS_DISPATCH_CL1014_WFWOMD_P5_PHASE_A_2.txt | 2 | contains "28daa252bb944228f6d8e6b24bb9c9e000822b5e3790557f4abfad815e70799a"
C05 | line | T5\cl1018_womd_noise_after_main_reads\CLAIMS_RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.txt | 2 | contains "5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4"
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\step0_digests.py | d6eb9f8ca14d08b0a37595de0211020aebbb42e81c39d9730e282661bca2315a
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PRE_RUN_SHA_step0.txt | 1 | contains "Clock read in this call: 2026-12-11 20:13:48 +0800"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\STEP0_DIGESTS.txt | 13 | contains "RESULT PASS"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 3 | contains "0, 11539 MiB, 100 %"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 7 | contains "56056188928"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 10 | contains "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f  /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 11 | contains "5858"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 13 | contains "No such file or directory"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 23 | contains "IMPORT_FAIL torch ModuleNotFoundError No module named 'torch'"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 24 | contains "IMPORT_FAIL omegaconf ModuleNotFoundError No module named 'omegaconf'"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\NATIVE_WRITE_COMPARE_step1.txt | 18 | contains "ds = WayformerDataset.__new__(WayformerDataset)"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\NATIVE_WRITE_COMPARE_step1.txt | 19 | contains "OmegaConf.create(cfg)"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 8 | contains "import torch"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\common_utils.py | 9 | contains "from torch.utils.data import Sampler"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\common_utils.py | 131 | contains "def rotate_points_along_z(points, angle):"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\common_utils.py | 99 | contains "def rotate_points_along_z_tensor(points, angle):"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 442 | contains "lane_samples = torch.from_numpy"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\rehearsal_r2\p5_142\womd_resolved.json | 137 | contains ""remove_outliers": false"
C24 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_launch.sh | 1225 | contains "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B supp06_build_train.py"
C25 | line | T5\cl1014_wfwomd_p5_and_n0_gates\DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md | 70 | contains "/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\REPORT_CL992_S3_PHASE_A.md | 37 | contains "refers to `numpy._core`, a numpy 2 module"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 318 | contains "if self.config['only_train_on_ego']:"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\rehearsal_r2\p5_142\womd_resolved.json | 38 | contains ""only_train_on_ego": false"
C29 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 191 | contains "config['only_train_on_ego'] = True"
C30 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 156 | contains "with (target / 'file_list.pkl').open('xb') as meta:"
```
