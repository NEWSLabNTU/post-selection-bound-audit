# Wayformer WOMD seed 20261008 (08): read-check config, formal config, launch and status scripts, with the per-key difference from the seed-07 set, for the coordinator's check

Tier 2 - if this is wrong the 08 training starts on a wrong device, seed, identity or sample order and loses up to 150 GPU1 epochs; recovered by: nothing here starts on 142, the read check and the launch each stop on their own guards [C20][C21], and the launch waits for the owner's release [C01].
Action: read-only [C02][C03][C04][C05][C06][C07]

Written 2026-12-11 12:32, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C08].
Recipient: the coordinator (科研（6）), then the owner for pre-signing. Request: the message of 2026-12-11 [C01]. Governing records: the frozen registration v1.0, configuration difference rule and same-seed manifest comparison [C09][C10]; the seed-07 set as it ran on 142 [C11][C12][C13][C14].

## 1 What was built, and from what

The seed-07 set is the four scripts in `s3_exec\dot_cl992_t1_20261208` whose bytes equal the requests 142 ran: the read check #2558 [C11], the data-check read #2559 [C12], the formal launch #2561 [C13], the status read #2562 and #2583 [C14]. Its three configs are the payloads embedded in those scripts; the PC files of the same names carry the same digests [C15].
The builder `tools\make_s08_set.py` [C02] loads those seven files with their digests asserted, rewrites named fields of the three configs, re-serialises them in the 07 format (round trip of each 07 file asserted byte-equal), and edits the scripts by exact substitutions with counted occurrences; it refuses any leftover `20261007`, `s07`, `WOMD07`, MIG UUID, `Enabled`, `cl807` or 07 manifest digest [C16]. Output, in `s3_exec\seed08_prep_20261211\set` [C17]:

| file | on 142 | digest |
|---|---|---|
| `womd-s20261008-v1-readcheck.json` | `/tmp3/thsxw_wf/womd_v1/configs/`, written by the read-check script | 05d317fb… [C22] |
| `application_womd-s20261008-v1.json` | `/tmp3/thsxw_wf/womd_v1/configs/`, written by the launch script | 2482b63f… [C23] |
| `womd-s20261008-v1-application-corrected.json` | `/tmp3/thsxw_wf/womd_v1/configs/`, written by the launch script | c6b369b6… [C24] |
| `execute_s08_readcheck_142.sh` | read check, data stage only | b5b8dfa0… [C25] |
| `read_s08_data_check_142.sh` | read-only status of the read check | de7bb900… [C26] |
| `launch_s08_formal_142.sh` | formal launch, after release | fe639a57… [C27] |
| `read_s08_formal_status_142.sh` | read-only status of the formal run | 450b3fc0… [C28] |
| `preflight_s08_142.sh` | read-only preflight, ran once (section 5) | 4f98f3f9… [C29] |

## 2 Per-key difference of the three configs (07 -> 08)

All rows from `records\DIFF_S08_VS_S07_RAW.txt` [C30]; every other path is the same.

**Read-check config** (860 paths, 8 differ [C31]):

| key | 07 | 08 | kind |
|---|---|---|---|
| `seed` | 20261007 | 20261008 | seed |
| `data_order_seed` | 20261007 | 20261008 | seed |
| `required_process_env.PYTHONHASHSEED` | "20261007" | "20261008" | seed |
| `gpu_bus_id` | 00000000:01:00.0 | 00000001:01:00.0 | device |
| `required_process_env.CUDA_VISIBLE_DEVICES` | MIG-1f985427… | GPU-548f003a… | device |
| `run_identity` | womd-s20261007-v1-readcheck | womd-s20261008-v1-readcheck | identity |
| `exp_name` | womd-s20261007-v1-readcheck | womd-s20261008-v1-readcheck | identity |
| `output_dir` | …/train/womd-s20261007-v1-readcheck | …/train/womd-s20261008-v1-readcheck | identity |

**Formal config** (858 paths, 11 differ [C32]): the eight rows above with `-readcheck` dropped from the three identity values, plus three identity rows: `controlled_stop.control_path` (…/formal-s20261007-v1.stop_request.json -> …/formal-s20261008-v1.stop_request.json), `formal_run_application.path` (…/application_womd-s20261007-v1.json -> …/application_womd-s20261008-v1.json) and `formal_run_application.sha256` (7ee38a97… -> 2482b63f…, the digest of the 08 application file [C23]).

**Application** (16 paths, 4 differ [C33]): `runs[0].seed`, `runs[0].run_identity`, `runs[0].output_dir`, `runs[0].controlled_stop.control_path`, the same values as the formal config. `devices` stays `[0]`: the index into `CUDA_VISIBLE_DEVICES`, as in the seed-06 application on GPU1 [C34].

The device values are the seed-06 values on GPU1 [C35]. The registration admits differences in run identity and directory and in CUDA device [C09]; seed, data-order seed and hash seed are the per-seed values.

## 3 Line difference of the four scripts (07 -> 08)

Payload lines are compared by key in section 2; the rest is in [C30].

- **Read check:** run identity; config digest (361b116b… -> 05d317fb…); GPU check from the MIG instance on index 0 (`Enabled`) to GPU1 `GPU-548f003a…` on index 1 at `00000001:01:00.0` (`Disabled`), with no compute process on index 1 [C47]; the root-id assertion. **One non-mechanical change:** the two 07 guards on CL807's 08 production (its exit file and prediction manifest) were the MIG instance's hand-over condition; they are replaced by the GPU1 hand-over condition, a `compgen -G` that fails unless a seed-06 `runs/*/run_end_record.json` exists [C20]. The P1 read of section 4 checks that record in full.
- **Launch:** root, work, application and config paths; the two digests; the stop path; the same three GPU1 lines; `seed == data_order_seed == 20261008`; run identity; read-check config path; the label `WOMD08_FORMAL_SUBMITTED_PID`. **One bound value:** the read check's `run_start` manifest is asserted equal to 42fe7773… in place of 07's 53c1903b… [C21]. 53c1903b… was observed from 07's read check before 07's launch was written; 42fe7773… is the ordered manifest P10 wrote with seed, data-order seed and shuffle seed 20261008 [C36][C37], the same seed and the same frozen roots. It is a prediction, not yet observed for 08: if the 08 read check reports another value, the launch stops at that assertion before writing anything that starts training, and the coordinator decides.
- **Formal status:** work and root paths, GPU index 0 -> 1, root id, the same manifest digest as the launch, labels `WOMD07_` -> `WOMD08_` (7).
- **Read-check status:** root path and name.

The launch keeps 07's other guards unchanged: none of the five targets may exist, at least 300,000,000,000 bytes available, the four entry files at their digests, and a resolve of both configs on 142 comparing nine data and device keys between read check and formal [C38].

## 4 Order after 06 ends (as requested [C01]), with the scripts

1. **Read 06 only.** `DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh` (c82ef1ec… [C39]), written on 12-10 by the post-training preparation; not mine, not run yet, unchanged. It requires one `run_start`, `run_end_record.json` with `terminal_state` finished and 150 of 150 epochs, the epoch-150 `checkpoint_complete` row matching the record, and the checkpoint file's bytes hashing to that digest [C40]. Until the record exists it prints `WAIT_FINAL_RECEIPT`.
2. **08 read check on GPU1:** `execute_s08_readcheck_142.sh` through `ssh142.py`. The 07 read check outlasted the wrapper's 600 s limit (#2558 ended `timeout` while 142 kept loading [C41][C12]); give at least `--timeout 2400`, and if the wrapper still times out, read with `read_s08_data_check_142.sh` at least 15 minutes apart. Pass = entry exit 0 at `stopped_after_data`, no checkpoint files, the 486,484 rows equal P10's as a multiset [C48][C49]; the printed `run_start` manifest is compared with 42fe7773….
3. **Launch** `launch_s08_formal_142.sh` once the owner has released it, after step 2 passes and its manifest equals 42fe7773…. Then `read_s08_formal_status_142.sh`, whose `WOMD08_SAME_SEED_MANIFEST_PASS` is the formal run's `run_start` against the read check (registration §3.4 [C10]).

Nothing here touches the MIG instance or CL807's 07; no step deletes or stops a process.

## 5 Checks run

- Builder run 1: changed-key sets asserted equal to the lists in section 2; outputs as in section 1 [C16].
- Off-host resolve with the PC `entry_config.py` (same digest as on 142 [C42][C38]) under WSL python3: the 08 formal config resolves in `train` and passes `check_flow`; the 08 read-check config resolves in `segment` and passes; the nine data and device keys agree; the application digest is the one bound. Positive control: the 07 pair passes with seed 20261007. Negative controls, each failing as required: formal seed 20261007; read-check `gpu_bus_id` 0; formal application left pending [C18].
- `bash -n` on the five scripts passes, and no line of them matches `ssh142.py`'s deny pattern [C50].
- **Preflight on 142, #2586 at 12:29:42, read-only** [C19][C43]: GPU1 is `GPU-548f003a…`, `00000001:01:00.0`, MIG `Disabled`, with one compute process (PID 1359, 33,060 MiB); 1,410,503,294,976 bytes available; the four entry files at the digests the scripts check; all seven 08 targets `ABSENT` [C19][C51]; segment indices, root record v2 and the P10 manifest at 8f2515b8…, 7ae5385b… and 42fe7773… [C19]; seed 06 has no `run_end_record` yet [C43]; its last lineage row is `checkpoint_complete` epoch 125, step 475,125.

## 6 Deviations and open points

1. `extract_payloads.py` and `key_diff.py` (read-only helpers) ran before their digests were recorded; the record was written before the builder's first run [C44].
2. The first config check ran under Windows Python and was refused by the entry's path rule (`controlled_stop` not a normal absolute path), a Windows path-semantics failure in my tool, not in the config; r2 differs from it in the T5 root argument and ran under WSL [C45][C46]. Run 1's output is kept.
3. The third negative control failed on `test_application` before reaching the application check; it fails as required but does not isolate the application field.
4. The 42fe7773… manifest for 08 is a prediction from P10 (section 3).
5. If the owner chooses plan B (GPU1 to MTR nuPlan 07), this set is void [C01].

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\MESSAGE_2026-12-11_SCIENCE6_S08_PREP.txt | 2 | contains "做法与 07 相同，只改种子、设备与运行身份"
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\tools\make_s08_set.py | 351aa021464ca093aeb098447fb2732fb5779a667a194a60b2870775fd208d5e
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\tools\extract_payloads.py | d92b1ed89d38a9bd0896bff218e0348bf861549abe0150c11c8ed96324ac8a5c
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\tools\key_diff.py | 9a5a9471ba45661ccdea098a749720c30905b364c44cf8c335afceec171d4869
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\tools\check_s08_configs_r2.py | 3f2cebdb4c94a96d5a563ed27905f96ef142c690ab8fd08c7359aad8cede0c92
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\preflight_s08_142.sh | 4f98f3f9c366d31b520c5d472055b0c716c6f8ba5dc316ae0840ff90fcbb93fe
C07 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C08 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C09 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 48 | contains "运行身份与目录、CUDA 设备"
C10 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 67 | contains "正式运行写出 `run_start` 后，执行方只读核它的 `manifest_sha256` 与该颗读验的相同"
C11 | line | T5\cl471_wayformer_training\remote\ssh142_log\2558_10.2.15.142\meta.json | 5 | contains "14c1d2e40ecf0e9bd99804719537eb6aefad95277fc1991bd693ac626a6667a3"
C12 | line | T5\cl471_wayformer_training\remote\ssh142_log\2559_10.2.15.142\meta.json | 5 | contains "513d14979ff1da311a1b8cacfb7af61ed75dd4611063311f9a8eaf78924b9c47"
C13 | line | T5\cl471_wayformer_training\remote\ssh142_log\2561_10.2.15.142\meta.json | 5 | contains "2d2392addba73907a34935d79571d280b139f54faba225007ed3a4dc715c8383"
C14 | line | T5\cl471_wayformer_training\remote\ssh142_log\2583_10.2.15.142\meta.json | 5 | contains "31c09a337b04561b18d8fbed601184ece73f6d283786708cd29f5d3caee540b0"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\BUILD_s08_set_run1.txt | 3 | contains "INPUT 6a2fa28e5c4e3ab29c1e7faebe5d468682142cada239cc46a0484813b7ce0460 DRAFT_womd-s20261007-v1_with_womd_application.json"
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\BUILD_s08_set_run1.txt | e1efe17c0d8e68832be88db6369ecaa9ad9e0a4c8d9409d03828cb0eba7789a0
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\BUILD_s08_set_run1.txt | 15 | contains "OUTPUT fe639a570b16f61e30105df4fc80583e018f99724b260d7c43ed3ccd410cfc65 launch_s08_formal_142.sh"
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\CHECK_s08_configs_r2_run1.txt | 1bcc50d254018be8c6c37911cbaa8eefefa18df349241dce9ecccc1f3f4ad291
C19 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2586_10.2.15.142\stdout.txt | 1d419afb679b831d6135373bfd54940ba8e5e753c849329c37a22213938d428c
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\execute_s08_readcheck_142.sh | 14 | contains "compgen -G "/tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1/runs/*/run_end_record.json""
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\launch_s08_formal_142.sh | 51 | contains "assert start['manifest_sha256']=='42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a'"
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\womd-s20261008-v1-readcheck.json | 05d317fb650cde470216dfbf0bca0d366c105ac486304d77d795bd6038b7f0e5
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\application_womd-s20261008-v1.json | 2482b63f6d6cd192efde198e3536c674b625202bf859b4a3927a5b34b88f71dd
C24 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\womd-s20261008-v1-application-corrected.json | c6b369b613ac4ad82cb5373315a0139184f34aa1e8e21e5adf226a3933cacfcd
C25 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\execute_s08_readcheck_142.sh | b5b8dfa0b21eda21d02393f17e2acf43f1f6b9bf7880dbe02acadce6c4a26e64
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\read_s08_data_check_142.sh | de7bb900d793d52d4e06b1925cfdc8a35be261a5b60f58db08ea2c19266cd4f3
C27 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\launch_s08_formal_142.sh | fe639a570b16f61e30105df4fc80583e018f99724b260d7c43ed3ccd410cfc65
C28 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\read_s08_formal_status_142.sh | 450b3fc01ccf8d35af36347a40cdd355a3d09de90fcebd2b21896b23568ea1b6
C29 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\preflight_s08_142.sh | 4f98f3f9c366d31b520c5d472055b0c716c6f8ba5dc316ae0840ff90fcbb93fe
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\DIFF_S08_VS_S07_RAW.txt | 07550ddccb5ba358fc84a44dd270a06e7ed503624263ac170a35fe51673d800f
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\DIFF_S08_VS_S07_RAW.txt | 6 | contains "PATHS 860 SAME 852 DIFFERENT 8"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\DIFF_S08_VS_S07_RAW.txt | 28 | contains "PATHS 858 SAME 847 DIFFERENT 11"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\DIFF_S08_VS_S07_RAW.txt | 19 | contains "PATHS 16 SAME 12 DIFFERENT 4"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\DRAFT_application_womd-s20261006-v1.json | 21 | contains ""seed": 20261006"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\DRAFT_launch_s06_142.sh | 9 | contains "[[ "$target" = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 00000001:01:00.0, Disabled' ]]"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 140 | contains "P10 receipt data_order_seed == config data_order_seed observed=20261008 expected=20261008 OK"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 2355 | contains "sha256=42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a bytes=88068656 lines=486484"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\launch_s08_formal_142.sh | 47 | contains "for k in ('data_order_seed','seed','gpu_bus_id','required_process_env','frozen_h_manifest','frozen_root_record','train_roots','h5_path_map','cache_path'):"
C39 | sha | T5\cl992_wayformer_womd_training_package\DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh | c82ef1ec973cc62a03f2907d4088265d340e8e1a77ab51e13178c7c00ed5cfa5
C40 | line | T5\cl992_wayformer_womd_training_package\DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh | 21 | contains "assert r['completed_epochs']==r['target_epochs']==150"
C41 | line | T5\cl471_wayformer_training\remote\ssh142_log\2558_10.2.15.142\meta.json | 7 | contains ""rc": "timeout""
C42 | exec | T5\cl471_wayformer_training\entry\entry_config.py | 2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835
C43 | line | T5\cl471_wayformer_training\remote\ssh142_log\2586_10.2.15.142\stdout.txt | 22 | contains "S06_RUN_END_RECORD_ABSENT"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\PRE_RUN_SHA_s08_build.txt | 2 | contains "351aa021464ca093aeb098447fb2732fb5779a667a194a60b2870775fd208d5e *tools/make_s08_set.py"
C45 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\CHECK_s08_configs_run1.txt | 174643c2a06eccf6b78492e37981f6a5d35b7506bcc593a1ca8ffe2aa576a787
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\PRE_RUN_SHA_s08_build.txt | 8 | contains "3f2cebdb4c94a96d5a563ed27905f96ef142c690ab8fd08c7359aad8cede0c92 *tools/check_s08_configs_r2.py"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\execute_s08_readcheck_142.sh | 12 | contains "--query-gpu=pci.bus_id,mig.mode.current --format=csv,noheader)" = "00000001:01:00.0, Disabled""
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\execute_s08_readcheck_142.sh | 64 | contains "assert sum(a.values())==sum(b.values())==len(a)==len(b)==486484"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\execute_s08_readcheck_142.sh | 47 | contains "assert not files"
C50 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\records\CHECK_s08_scripts_syntax_deny.txt | ffd577e17f252d7a3723409433e92e572a33a550ebdee1de85b57b9941d8bf02
C51 | line | T5\cl471_wayformer_training\remote\ssh142_log\2586_10.2.15.142\stdout.txt | 17 | contains "ABSENT /tmp3/thsxw_wf/womd_v1/launch/formal-s08-v1"
```
