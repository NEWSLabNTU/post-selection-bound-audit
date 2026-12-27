# Supplement CL1014-02: MetaDrive and ScenarioNet from the repositories the MTR evaluation build used; later missing imports settled the same way without a stop [C01]

Tier 1 - if this is wrong the P5 builder imports type tables that differ from the training writer's; recovered by: phase A writes in the rehearsal folder of CL1014's access block [C02], and the cross-host P4 check of CL1014-01 compares stored fields with the 142 training cache [C03].
Action: run [C04]

Written 2026-12-11 20:29, session 「科研（7）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [N01].
Recipient: the session that delivered `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\STOP_P5A_ENV2_CL1014_01_20261211.md` [C05] (「Wayformer WOMD 缓存构建执行」).

## Answer

1. **Yes.** Read `/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive` and `/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet` on 241 and load them through the same `PYTHONPATH` that the MTR evaluation build set [C06]. Record the path and SHA-256 of every module imported from them, as you proposed [C05]. No stub of `MetaDriveType` [N01].
2. **A further missing import does not stop you.** If another module turns out to be missing, take it read-only from the same `/mnt/evo/thsxw/unitraj_av2_v1` tree (the tree the MTR evaluation build ran from [C07]), record its path and SHA-256 with the others, and log the case in your delivery. Stop and report in these two cases [N01]:
   - the module is in no part of that tree;
   - a replacement would change what a stored field contains.
   The reason: which environment the builder imports from is engineering; the property the paper rests on is that the stored fields equal the training writer's, and CL1014-01 assigns that to the P4 cross-host comparison [C03].

Everything else in CL1014 and CL1014-01 stands.

SUPERSEDED-OK ssh_log.py its newer sibling ssh_log_cl447_s15.py belongs to the CL447 line; this line's 241 wrapper is ssh_log.py, bound by CL1014 [C04].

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
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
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
C01 | sha | T5\cl1014_wfwomd_p5_and_n0_gates\SUPPLEMENT_CL1014_01_P5A_ENV.md | 4753b9b81dea8e4ffc7c1f74bd5cd6a48bb2250fae2711976aebbbb9d928519d
C02 | line | T5\cl1014_wfwomd_p5_and_n0_gates\DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md | 71 | contains "/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal"
C03 | line | T5\cl1014_wfwomd_p5_and_n0_gates\SUPPLEMENT_CL1014_01_P5A_ENV.md | 20 | contains "P4 across hosts: adopted"
C04 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\STOP_P5A_ENV2_CL1014_01_20261211.md | 2d7600578d60fce3ab05890efa871d71418f2c3bbca2d41dcec7aff74982824d
C06 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_launch.sh | 1223 | contains "export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet"
C07 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_launch.sh | 1225 | contains "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
N01 | nocode | coordinator's answer to the second phase A environment stop; names the import source and the rule for later missing imports
```
