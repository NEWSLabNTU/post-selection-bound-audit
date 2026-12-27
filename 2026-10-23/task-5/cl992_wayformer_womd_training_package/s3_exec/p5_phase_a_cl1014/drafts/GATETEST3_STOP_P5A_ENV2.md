# CL1014-01, first call: unitraj_cu128 has torch and omegaconf but no metadrive and no scenarionet [C11][C12]; MTR took both from source repos outside the list; stopped before the builder [C11][C12][C16]

Tier 1 - if this is wrong the P5 builder waits on a path question it could have settled itself; recovered by: nothing was written on 241 or 142, and the rehearsal folder was not created [C01].
Action: read-only [C02][C03]

Written 2026-12-11 20:25, session 「Wayformer WOMD 缓存构建执行」 (side B executor), for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C04].
Received: supplement CL1014-01 4753b9b8..., receipt `_2` ending `RESULT: PASS` on those bytes [C05]. The 142 wrapper `ssh142.py` has the bound digest 03269fe1... [C02].

## 1 The probe (241 #6834, 20:23, read-only)

- `unitraj_cu128` runs Python 3.10.22 with numpy 2.2.6, scipy 1.15.3, torch 2.11.0+cu128, omegaconf 2.3.1, and h5py with LZF [C06][C07][C08][C09][C10].
- It has **no metadrive and no scenarionet** [C11][C12].
- The bound `base_dataset.py` imports both at module load, and `types.py` builds its type tables from `MetaDriveType` [C13][C14][C15].
- MTR's evaluation build supplied the two through `PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet` [C16]. Neither repository is in the supplement's 241 read list [C17].
- A stub of `MetaDriveType` would have to reproduce every constant the type tables use [C15]. I do not choose that myself, given the supplement's "no stub" decision for torch and OmegaConf.

Question: may phase A read the two repositories `/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive` and `/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet` on 241, through the same `PYTHONPATH` the MTR build used? The builder would record the path and SHA-256 of every module it imports from them, as MTR's `imported_sources` did [C22].

## 2 Done meanwhile (142 #2616, 20:24, read-only)

- This line's training cache is `womd_v1/cache_raw/training-<shard>` (100 shards). Shard 00008 holds `0.h5`, 7,141,900,394 B, plus `file_list.pkl`. A repacked copy sits under `womd_v1/cache_lzf` [C18][C19][C20].
- `womd_v1/p8/wf_keys_all.jsonl` exists: the training key list written at step 7 [C21]. The 32-record rule will be applied to that list by a saved script, before any cache record is opened.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl722_mtr_trial_dispatch\records\supp06_20261129
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ   | 142 | /tmp3/thsxw_wf/womd_v1
```

```claims
C22 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_launch.sh | 177 | contains "def imported_sources(root):"
C01 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 13 | contains "No such file or directory"
C02 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\s1b_241_env.sh | 49ca619c6e86c145f481109244adf68232317ccdfb5a887f10eb2bdb29a0fe38
C04 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C05 | line | T5\cl1014_wfwomd_p5_and_n0_gates\CLAIMS_SUPPLEMENT_CL1014_01_P5A_ENV_2.txt | 2 | contains "4753b9b81dea8e4ffc7c1f74bd5cd6a48bb2250fae2711976aebbbb9d928519d"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6834_10.4.42.241\stdout.txt | 12 | contains "python 3.10.22"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6834_10.4.42.241\stdout.txt | 13 | contains "IMPORT_OK numpy 2.2.6"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6834_10.4.42.241\stdout.txt | 14 | contains "IMPORT_OK scipy 1.15.3"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6834_10.4.42.241\stdout.txt | 15 | contains "IMPORT_OK torch 2.11.0+cu128"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6834_10.4.42.241\stdout.txt | 16 | contains "IMPORT_OK omegaconf 2.3.1"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6834_10.4.42.241\stdout.txt | 18 | contains "IMPORT_FAIL metadrive ModuleNotFoundError"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6834_10.4.42.241\stdout.txt | 19 | contains "IMPORT_FAIL scenarionet ModuleNotFoundError"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 9 | contains "from metadrive.scenario.scenario_description import MetaDriveType"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 10 | contains "from scenarionet.common_utils import read_scenario, read_dataset_summary"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\types.py | 1 | contains "from metadrive.scenario.scenario_description import MetaDriveType"
C16 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 208 | contains "export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet"
C17 | line | T5\cl1014_wfwomd_p5_and_n0_gates\SUPPLEMENT_CL1014_01_P5A_ENV.md | 45 | contains "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128"
C18 | line | T5\cl471_wayformer_training\remote\ssh142_log\2616_10.2.15.142\stdout.txt | 21 | contains "training-00008"
C19 | line | T5\cl471_wayformer_training\remote\ssh142_log\2616_10.2.15.142\stdout.txt | 25 | contains "7141900394"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2616_10.2.15.142\stdout.txt | 29 | contains "cache_lzf"
C21 | line | T5\cl471_wayformer_training\remote\ssh142_log\2616_10.2.15.142\stdout.txt | 59 | contains "wf_keys_all.jsonl"
```
