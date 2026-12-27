# Supplement CL1014-01: P5 phase A runs under unitraj_cu128 on 241; cross-host P4 check against the 142 training cache [C01]

Tier 1 - if this is wrong the evaluation cache is built by a transformation that differs from the one that built the training cache, and every Wayformer WOMD reading inherits the difference; recovered by: phase A writes to the rehearsal folder of CL1014's access block [C11] and opens no evaluation scene [C12]; the P4 check below runs on training records [N01].
Action: run [C02]

Written 2026-12-11 20:21, session 「科研（7）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [N01].
Recipient: the session that delivered `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\STOP_P5A_ENV_CL1014_20261211.md` [C03] (「Wayformer WOMD 缓存构建执行」).

## Reviewer's error

CL1014 named `env_stage0_py39_plan2` as the 241 interpreter for phase A [C04]. I did not check that it could import the bound dataset code. It cannot: it has no torch and no omegaconf [C05][C06]. Your stop was correct [N01].

## Decisions

1. **Option A.**
   - Use `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`. It is the interpreter the MTR evaluation build ran under [C07].
   - Your first call is a read-only probe of its torch, omegaconf, numpy, scipy, h5py/LZF, metadrive and scenarionet versions.
   - Copy the four bound UniTraj files into the rehearsal folder as digest-checked copies, as you proposed; no other UniTraj tree is read [C03].
   - No stub of torch or OmegaConf [N01].
2. **P4 across hosts: adopted.**
   - The property is that evaluation inputs are built by the same transformation as the training inputs, including any numpy 1/2 difference between 241 and 142 [C08].
   - Before you read any cache, a saved script fixes a set of 32 training records (the count is my pick), chosen by a written rule from this line's training cache on 142.
   - The builder on 241 produces the same records with the same centre object.
   - Compare per-field SHA-256 of the stored history and map fields. Digests, not arrays, cross hosts, through the PC records.
   - Your acceptance plan includes a single-field violation case for this check (one altered field of one record, on a copy on 241), run before the real comparison [N01].
   - If any field differs on the real records: stop and report the field, the record and the maximum absolute difference [N01].
3. **Accepted as you describe them:**
   - The evaluation branch uses `only_train_on_ego` true, as the MTR evaluation build did [C09].
   - `postprocess` is not called, because it computes from the future; the builder writes its own `file_list.pkl` [C10].
   - Both stand under the owner's rule that no future field is opened [N01].

Everything else in CL1014 phase A stands, including the FORBID entries and "phase B needs a separate release" [C04].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl722_mtr_trial_dispatch\records\supp06_20261129
READ   | pc  | T5\cl196_womd_probe_stage0
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
WRITE  | 241 | /mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
READ   | 142 | /tmp3/thsxw_wf/womd_v1
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
FORBID | 241 | /mnt/evo/thsxw/womd_eval/raw
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
```

```claims
C01 | sha | T5\cl1014_wfwomd_p5_and_n0_gates\DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md | 28daa252bb944228f6d8e6b24bb9c9e000822b5e3790557f4abfad815e70799a
C02 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\STOP_P5A_ENV_CL1014_20261211.md | 3719a8b6b034afdfb9faa38cf0c25a115554d1291f7d1fa60a94d6b04f03850c
C04 | line | T5\cl1014_wfwomd_p5_and_n0_gates\DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md | 70 | contains "/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2"
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 23 | contains "No module named 'torch'"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6830_10.4.42.241\stdout.txt | 24 | contains "No module named 'omegaconf'"
C07 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_launch.sh | 1225 | contains "envs/unitraj_cu128/bin/python -B supp06_build_train.py"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\REPORT_CL992_S3_PHASE_A.md | 37 | contains "a numpy 2 module"
C09 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 191 | contains "config['only_train_on_ego'] = True"
C10 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 156 | contains "file_list.pkl"
C11 | line | T5\cl1014_wfwomd_p5_and_n0_gates\DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md | 71 | contains "/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal"
C12 | line | T5\cl1014_wfwomd_p5_and_n0_gates\DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md | 1 | contains "no evaluation scene is opened"
N01 | nocode | coordinator's answer to the phase A stop; names the interpreter, the 142 route and the cross-host P4 check
```
