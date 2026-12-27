# CL1014 phase A delivery: P5 builder and plan, 241 rehearsal on 471 training scenes, all single-field violations fail; the cross-host P4 comparison is not done because 142 system Python has no h5py [C01][C02][C03]

Tier 1 - if this is wrong phase B starts from a builder whose evaluation inputs differ from the training transform; recovered by: rebuilding on 241 in about a minute per 471 scenes, no evaluation scene opened, nothing on 142 written [C03][C04].
Action: run [C05][C06][C07][C08][C09]

Written 2026-12-11 20:47, session 「Wayformer WOMD 缓存构建执行」 (side B executor), for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C10].
Received: dispatch CL1014 28daa252..., supplements 01 4753b9b8... and 02 ff9e99e4..., each with a `_2` receipt ending `RESULT: PASS` on those bytes [C11][C12][C13].

## 1 Results by property (raw consoles under `records/`, wrapper logs `ssh_log/6836`, `6838`, `6839`, `6840`)

| Row | Must pass (plan row, observed output) | Single-field violation of the plan, refused in the output |
|---|---|---|
| P1 | R0 on the registered list, no scene opened: `P1_PASS keys=5858 sha256=cde6c99c...` [C14] | V1A one key removed: refused on count 471 [C15]; V1B one key added: refused on digest [C16] |
| P2 | R1x: 471 scenes cleared, checked and built [C03] | V2 builder copy without clearing: `REFUSED P2 7e56d643fe08a4ed track 0 state position` [C17] |
| P3 | P3_R1x: 471 records, fields outside the allow-list 0, problems 0 [C18] | V3 `center_gt_trajs` injected into a copy: refused [C19] |
| P4a | `config_check.py`: differs from CL211 in the four Wayformer fields plus only_train_on_ego, from the Wayformer resolved config in cache_path, train_data_path, only_train_on_ego [C20] | V7 config copy with map_range 99: refused [C21] |
| P4b | same-host determinism R1s vs R1x: 42 of 42 field digests equal [C22]; cross-host comparison: **not run** (section 3) | V4 builder copy with map_range 99: `P4_DIFF c6dcac7ae48745f6 map_polylines` [C23]; V5 one field of one record altered in a copy: `P4_DIFF 7e56d643fe08a4ed obj_trajs` [C24] |
| P5 | R1x wrote its own new folder `cases_r2/R1x/out` [C03] | V6 target outside the folder: refused, and the outside folder does not exist afterwards [C25] |

Extra rows: X1 determinism as above [C22]. X2 imported sources: the R1x receipt records 428 modules with path and SHA-256, among them 163 from `repos/MetaDrive`, 2 from `repos/ScenarioNet` and the five UniTraj copy files at their bound digests (records/REHEARSAL_241_r2x_console.txt) [C26].

## 2 Two repairs inside the properties (dispatch section 5, logged here) [N01]

1. **r1 to r2, path (PLAN_AMENDMENT_01).** Every build refused before reading a scene because `/mnt/evo/thsxw/womd_train` is a link to `/home/thsxw/cl829_evo_relocated_20261202/womd_train` [C27]. The builder now resolves the converted root once and still refuses a link below it. The rehearsal bytes are therefore on `/home` (`/dev/sdb1`), not on `/mnt/evo` [C28].
2. **r2 to r2x, population (PLAN_AMENDMENT_02).** The native transform raises an IndexError on training scene `d4bb633f88acba2e` [C29]. It does so with the future cleared, uncleared, and in the training branch, at `get_map_data` → `find_true_segments` [C30]. The training writer catches such an exception and skips the scene [C31]. Training-00008's DONE.json records `preprocess_skipped` 1 [C32]. The rehearsal list r2x leaves that scene out; the builder is unchanged and still refuses a raising scene.

## 3 Stops and questions

**Q1, P4 cross-host.** The rule of 32 records was fixed before any cache read (RULE_P4_32_RECORDS.md 27720066...) [C33]. The skipped scene ranks 312 in its order, so all 32 records are in R1x [C34]. The selection run on 142 stopped with `NO_H5PY` [C35]. The training writer's interpreter `/home/thsxw/cl464/venv310/bin/python` is outside the 142 READ list [C36]. Proposal: run the unchanged `select32_142.sh` with that interpreter in place of `python3`, read-only on `womd_v1/cache_raw/training-00008`, then compare on the PC with `compare_digests.py`. May I?

**Q2, phase B scope.** If an evaluation window raises in the native transform, the builder refuses the whole build. It does not drop the window, so P1 stays equality [C37]. The MTR evaluation build used the same one-output check with no exception handling [C38]. Whether its 5,858 windows all passed is not verified here, and the Wayformer map settings differ from MTR's. If phase B refuses, the choices are a ruling to drop the window with a record (P1 changes), or a stop. This needs a decision before phase B, not now.

## 4 Proposed phase B command (not run)

Inputs: the registered list `/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl` (cde6c99c..., 5,858) and the converted root `/mnt/evo/thsxw/womd_eval/formal_v1/converted` (20 shards in the MTR build) [C38][C39]. Builder: a copy of `build_eval_wf_r2.py` whose `ALLOWED_WRITE_PREFIX` names the phase B output folder the dispatch gives, plus the access-log start and end lines MTR's build wrote [C40]. Plan: `mode build`, `converted_shard_count 20`, same `builder_config.json` 92b797b5... [C20].

```
cd <phase B folder> && CUDA_VISIBLE_DEVICES='' PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet \
  nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s build_eval_wf_b.py plan_B.json <plan sha256>
nice -n 19 ionice -c3 <same python> -B -s readback_check.py <phase B folder>/out /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
```

## 5 Peak disk and time

- Rehearsal folder at the end: 113,806,024 B, all of it under the resolved `/home` path [C41]. R1x `0.h5` 89,263,507 B for 471 records [C42].
- Clock: r1 20:39:56-20:39:59, r2 20:41:44-20:42:16, r2x 20:43:49-20:44:39 [C43][C44][C45]. R1x build 42.2 s for 471 scenes [C46].
- Phase B estimate, from these training scenes on the same host: about 525 s and 1.11 GB for 5,858 windows; CPU load and scene sizes of the evaluation set are not measured.

## 6 Files (digests in `records/PLAN_DIGEST_RECORD_P5A*.txt`, written before each run)

- Plan: `ACCEPTANCE_PLAN_P5A.md` 44723cb6... (recorded 20:39:41), amendments 01 9bc7b87c... (20:41:37) and 02 e6f158b4... (20:43:42) [C47][C48][C49].
- Builder `scripts/p5code_r2/build_eval_wf_r2.py` bb6a9298..., checks `readback_check.py` e44dc8e4..., `compare_digests.py` f2b1c1d9..., `fingerprint.py` 71851e6e..., config `builder_config.json` 92b797b5... [C50].
- Nothing deleted. r1 and r2 outputs stay on 241 beside r2x.

SUPERSEDED-OK ssh_log.py this line's S3 phase and the CL1014 dispatch reach 241 through this wrapper; ssh_log_cl447_s15.py is a CL447-specific variant, not its replacement
SUPERSEDED-OK rehearsal_241_r2.sh r2 is cited for its own run (#6838); r2x is a later run on another population, not a replacement of r2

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
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
WRITE  | 241 | /mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
READ   | 142 | /tmp3/thsxw_wf/womd_v1
```

```claims
N01 | nocode | dispatch CL1014 section 5 allows environment and path fixes inside the properties, logged afterwards; neither repair changes a property, a criterion or a violation case
C01 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 12 | contains "BUILD_DONE"
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELECT32_142_console.txt | 1270 | contains "NO_H5PY ModuleNotFoundError"
C03 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 12 | contains "logical_field_bytes"
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 2254 | contains "CLOCK_END 2026-12-11 20:44:39"
C05 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\rehearsal_241_r2x.sh | e5554f9e18dd77bebb1593fa5365017adbeca6eda2ffd6c3e7e77fd09f60a162
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\rehearsal_241_r2.sh | b06f375c9180189e6daf9b7751991612ed248b10977c7139bff74bdf8318dd2c
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\diag_scene_241.sh | 01e5e1d7f02471c58dc501619619be4be369a7826231b01a2241940166c21d0e
C09 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\config_check.py | 9d9b26f655df1450d4ebe1e2ad665ea657029846e887dd53bef3da501d89fed5
C10 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C11 | line | T5\cl1014_wfwomd_p5_and_n0_gates\CLAIMS_DISPATCH_CL1014_WFWOMD_P5_PHASE_A_2.txt | 2 | contains "28daa252"
C12 | line | T5\cl1014_wfwomd_p5_and_n0_gates\CLAIMS_SUPPLEMENT_CL1014_01_P5A_ENV_2.txt | 2 | contains "4753b9b81dea8e4ffc7c1f74bd5cd6a48bb2250fae2711976aebbbb9d928519d"
C13 | line | T5\cl1014_wfwomd_p5_and_n0_gates\CLAIMS_SUPPLEMENT_CL1014_02_P5A_IMPORT_SOURCES_2.txt | 2 | contains "ff9e99e4"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 22 | contains "P1_PASS keys=5858 sha256=cde6c99c"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 43 | contains "REFUSED P1 window count 471 != bound 472"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 45 | contains "REFUSED P1 window list digest a4ba03d4"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 48 | contains "REFUSED P2 7e56d643fe08a4ed track 0 state position"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 14 | contains "P3 records=471 fields_outside_allow_list=0 problems=0"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 61 | contains "fields outside the allow-list"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4A_CONFIG_CHECK.txt | 61 | contains "P4a_PASS"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\P4A_V7_CONFIG_CHECK.txt | 61 | contains "REFUSED P4a"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 17 | contains "candidate_records=471 missing_in_candidate=0 fields_compared=42 equal=42 differing=0"
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 53 | contains "P4_DIFF c6dcac7ae48745f6 map_polylines"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 68 | contains "P4_DIFF 7e56d643fe08a4ed obj_trajs"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 76 | contains "REFUSED P5 write target outside"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r2x_console.txt | 1671 | contains "unitraj_copy/unitraj/utils/visualization.py"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\DIAG_SOURCES_console.txt | 1 | contains "/mnt/evo/thsxw/womd_train -> /home/thsxw/cl829_evo_relocated_20261202/womd_train"
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 9 | contains "/home/thsxw/cl829_evo_relocated_20261202/womd_train/cl992_p5_rehearsal"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 31 | contains "REFUSED native preprocessing raised for d4bb633f88acba2e"
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6839_10.4.42.241\stdout.txt | 26 | contains "uncleared_train_branch RAISED"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\code_from_142\unitraj\datasets\base_dataset.py | 132 | contains "print('Warning: {} in {}'.format(e, file_name))"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELECT32_142_console.txt | 1267 | contains "preprocess_skipped"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PLAN_DIGEST_RECORD_P5A.txt | 3 | contains "27720066a1833d0d9f8eb50292fc592fc4558802169f3463cb27d47f4bd37658"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\RANK_RULE_ORDER.txt | 3 | contains "RANK d4bb633f88acba2e 312"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELECT32_142_console.txt | 1270 | contains "NO_H5PY"
C36 | line | T5\cl1014_wfwomd_p5_and_n0_gates\SUPPLEMENT_CL1014_02_P5A_IMPORT_SOURCES.md | 36 | contains "/tmp3/thsxw_wf/womd_v1"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\p5code_r2\build_eval_wf_r2.py | 199 | contains "refuse('native preprocessing raised for %s: %s %s'"
C38 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 100 | contains "if len(outputs) != 1:"
C39 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 55 | contains "if len(manifests) != 20:"
C40 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 116 | contains "append_access(phase, 'start'"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 2251 | contains "113806024"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r2x_console.txt | 43 | contains "89263507"
C43 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6836_10.4.42.241\stdout.txt | 1 | contains "CLOCK_START 2026-12-11 20:39:56"
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 200 | contains "CLOCK_END 2026-12-11 20:42:16"
C45 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 1 | contains "CLOCK_START 2026-12-11 20:43:49"
C46 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 21 | contains "42.22078642714769"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PLAN_DIGEST_RECORD_P5A.txt | 2 | contains "44723cb670ecf6476056ce9123678a2aceffe6ecb7e51e186486c4d489fc6f51"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PLAN_DIGEST_RECORD_P5A_r2.txt | 2 | contains "9bc7b87c020afb3629871b780ceaeda1ac1274e4bce4d1eadaecdc3efc7479c6"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PLAN_DIGEST_RECORD_P5A_r2x.txt | 2 | contains "e6f158b41f15e1ac5af240d0804e26bd479e52e758e87d03d5cd2f424a77696e"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PLAN_DIGEST_RECORD_P5A_r2.txt | 9 | contains "bb6a9298407d5aa7bc316c8983468cb234036bfefaf22837c10277604d76d49b  build_eval_wf_r2.py"
```
