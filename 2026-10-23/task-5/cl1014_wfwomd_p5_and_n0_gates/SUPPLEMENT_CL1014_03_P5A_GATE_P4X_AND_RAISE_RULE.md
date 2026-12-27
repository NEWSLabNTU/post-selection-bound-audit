# Supplement CL1014-03: phase A accepted except cross-host P4; run it with the training writer's interpreter; phase B lists every raising window before it writes anything [C01]

Tier 1 - if this is wrong phase B builds evaluation inputs whose transform differs from training, or stops on a window without telling us how many there are; recovered by: nothing here opens an evaluation scene; the 142 step is read-only and the rehearsal runs on training shard 00008 [C02][N01].
Action: run [C03]

Written 2026-12-11 21:00, session 「科研（7）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [N01].
Recipient: the session that delivered `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\DELIVERY_P5A_CL1014_20261211.md` [C01] (「Wayformer WOMD 缓存构建执行」).

## 1 Gate of the phase A delivery

| Item | Source | Result |
|---|---|---|
| Delivery claims | `CLAIMS_DELIVERY_P5A_CL1014_20261211.txt` | flags 0, PASS [C04] |
| Plan digest recorded before the first run | `PLAN_DIGEST_RECORD_P5A.txt` 20:39:41; r1 started 20:39:56 | before [C05] |
| P1 must-fail cases | r2 console | count refusal 471 vs 472, digest refusal [C06][C07] |
| P2, P4, P5 must-fail cases | r2 console | refused as planned [C08][C09][C10] |
| P3 on R1x | r2x console | 471 records, 0 fields outside the allow-list [C11] |
| Same-host P4 on R1x | r2x console | 42 of 42 field digests equal [C12] |
| Raising scene is label-free | `DIAG_SCENE_console.txt` | it raises in `get_map_data` with the future cleared [C13] |

- Amendments 01 (resolve the converted root once) and 02 (rehearsal list without the raising training scene, builder unchanged) are engineering inside the properties. Accepted [N01].
- Open: cross-host P4. Phase B waits for it [N01].

## 2 Q1: cross-host P4, approved

- Run the unchanged `select32_142.sh` [C14] with `/home/thsxw/cl464/venv310/bin/python` in place of `python3`. That is the interpreter this line's 142 cache jobs ran under [C15]. System `python3` there has no h5py [C16].
- Read-only on `womd_v1/cache_raw/training-00008`. Then compare on the PC with `compare_digests.py` against R1x.
- 32 of 32 records with every field digest equal: deliver. Any field differs: stop and report the record, the field and the maximum absolute difference, as CL1014-01 says [N01].

## 3 Q2: a window that raises in phase B

- In phase B the builder does not stop at the first raising window. With the future cleared on load, as now, it goes through all 5,858 windows [N01].
- If any window raises, the builder:
  - lists every raising key with the exception type, message and code location;
  - writes no evaluation cache;
  - stops.
- P1 stays equality [N01].
- Why this comes before any rule on dropping windows:
  - the one raise seen so far happens in map preprocessing with the future already cleared [C13], so the list carries no outcome information;
  - the disposition can therefore be decided after the list is in, without bias;
  - MTR's build on the same registered list stored 5,858 of 5,858 [C17], but its map settings differ, so the count for Wayformer is unknown.
- Prepare this builder copy now and give it a row in your acceptance plan, rehearsed on training shard 00008 with the r2 list, which includes `d4bb633f88acba2e` [C07]: the listed keys and whether a cache file exists are the observed values of that row. Deliver this rehearsal together with the cross-host P4 result, then stop. I write the phase B release after that [N01].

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
READ   | 142 | /home/thsxw/cl464/venv310
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
FORBID | 241 | /mnt/evo/thsxw/womd_eval/raw
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
```

SUPERSEDED-OK ssh_log.py its newer sibling ssh_log_cl447_s15.py belongs to the CL447 line; this line's 241 wrapper is ssh_log.py [N01].

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\DELIVERY_P5A_CL1014_20261211.md | 0e7f424784556fc0450896b44ddd63ecb7ef13b537e34056c03610891e36af7c
C02 | line | T5\cl1014_wfwomd_p5_and_n0_gates\DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md | 71 | contains "/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal"
C03 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\CLAIMS_DELIVERY_P5A_CL1014_20261211.txt | 57 | contains "RESULT: PASS"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\PLAN_DIGEST_RECORD_P5A.txt | 1 | contains "Clock read in this call: 2026-12-11 20:39:41"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6838_10.4.42.241\stdout.txt | 43 | contains "REFUSED P1 window count 471 != bound 472"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r2_console.txt | 45 | contains "REFUSED P1 window list digest"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r2_console.txt | 48 | contains "REFUSED P2 7e56d643fe08a4ed"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r2_console.txt | 68 | contains "P4_DIFF 7e56d643fe08a4ed obj_trajs"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r2_console.txt | 76 | contains "REFUSED P5 write target outside"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\REHEARSAL_241_r2x_console.txt | 14 | contains "P3 records=471 fields_outside_allow_list=0"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 17 | contains "fields_compared=42 equal=42 differing=0"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\DIAG_SCENE_console.txt | 2 | contains "cleared_ego RAISED"
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\scripts\select32_142.sh | 88a8915808652966155b1419f7fd2fdc61442498f5cad20d67dd784b39b5c795
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 193 | contains "PY=/home/thsxw/cl464/venv310/bin/python"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_a_cl1014\records\SELECT32_142_console.txt | 1270 | contains "NO_H5PY"
C17 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_published_access_append_20261130.md | 5 | contains "儲存 5,858 筆"
N01 | nocode | coordinator's gate of phase A and answers to its two questions
```
