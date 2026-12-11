# Wayformer WOMD v1.0: pre-training binding table and frozen root record, candidates for the owner's check (written after P10; nothing placed on 142)

Tier 3 - if this is wrong we lose three 150-epoch Wayformer WOMD trainings bound to a wrong cache, code or acceptance record; recovered by: these are candidates on the PC only, nothing is written to 142 or frozen until the owner has checked them, and the registration's data read check (section 3) runs against them before each seed's training.
Action: read-only [C01][C02][C03][C04][C05]

Written 2026-12-08 23:25, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C06].
Recipient: the owner, to check. Governing records: the frozen registration v1.0, section 1 item 7, section 3 items 2 and 3, section 8 [C07][C08][C09][C10][C11]; schedule row F3 [C12]; the owner's message of 2026-12-08 [C13]; the P10 delivery [C14].

- Inputs: the P10 copy-out; the read-only 142 read #2486 at 23:22:27 [C15]; the 142 read #0168 of 2026-11-30 for the configs' bound file lists [C16].
- Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\root_record\` (the two candidate files); `s3_exec\phase_b\records\`; nothing on 142.
- Downstream use: after the owner's check, the reviewer writes the training dispatch (registration section 8) [C11]; the root record and its basis go to 142 at that point, by the step the dispatch names.
- Possible spend: none from this file.

## 1 What this file is, and what it is not

- The registration asks for the binding table "缓存 P9 交付后写，作为带日期的补充附在本冻结件之后，不改本文件" [C10], and for the frozen root record after P9's acceptance, with its writer and format set in the training dispatch and checked by the reviewer [C09]. The owner asked me to write both now and wait for his check [C13].
- So both are **candidates**: the format below is the one the training entry reads (section 3); the owner or the training dispatch may change any of it. Nothing here is frozen, and nothing was written on 142.
- The three resolved WOMD configs are not here: the registration has the dispatch resolve and archive them [C07].

## 2 Frozen root record (candidate)

- **File:** `s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v1_CANDIDATE.json`, 4051e890… [C17]; 100 roots in ascending shard order, total h_count 486,484 [C17][C18].
- **Form.** The entry loads `json.load(...)['roots']` [C19] and, per root, checks `artifact_sha256` against the config, the acceptance state against COMMITTED or ACCEPTED, the basis file's digest, the opened file against `h5_name`, the bytes of `0.h5`, and `file_list.pkl` [C20][C21][C22][C23][C24]. Each row carries those fields, plus `h5_dir` and `h_count`.
- **Values.** `artifact_sha256` and `file_list_sha256` are the digests P10 computed, which P10 found equal to each root's DONE_LZF.json [C25]; the builder also compared them with the DONE_LZF.json read at #2486 and stops on any difference [C26][C27]. `h_count` is the written count, equal to the count read at P10 [C28].
- **Acceptance.** State `ACCEPTED` on every root, with basis `/tmp3/thsxw_wf/womd_v1/receipts/root_record/ACCEPTANCE_BASIS_v1.txt`, b9efef2b… [C29][C30]. The basis text names the owner's acceptance of steps 6-8 (P8, P9) with the accepted report's digest e526f724…, the per-root P9 record on 142 (2cd04c1a…), and the P10 receipt as a read check, delivered and not yet accepted [C31][C32][C33][C34].
- **Builder.** `make_root_record.py` (69cfbb42…), digest recorded before its run [C35]; it ran once, rc 0.

## 3 Pre-training binding table (candidate)

### 3.1 nuPlan baseline configs (one per seed)

| seed | path on 142 | SHA-256 at #2486 | claim |
|---|---|---|---|
| 20261006 | `/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261006-v1.json` | 6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe | [C36] |
| 20261007 | `/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261007-v1.json` | 0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c | [C37] |
| 20261008 | `/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json` | c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b | [C38] |

The three digests equal the ones the registration binds [C39][C40][C41].

### 3.2 UniTraj tree and the two YAMLs

- Tree: `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch`; 17 bound files read at #2486, each equal to the `bound_source_sha256` list carried by all three configs: 51 of 51 SAME, RESULT PASS [C42][C43] (`compare_bound_sources.py` 46da1e97…, recorded before its run [C44]).
- `unitraj/configs/method/wayformer.yaml`: eecbb0074d3f350124cc1a65ef099a9e240811d51b2cde0ca6538dd49d214392 [C45].
- `unitraj/configs/config.yaml`: d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b [C46].
- `unitraj/models/wayformer/wayformer.py`: 98c0ea8b… [C47]; `unitraj/datasets/base_dataset.py`: c190bd89… [C48]. The other 13 are in `records\BINDING_INPUTS_142.txt` lines 7 to 23.

### 3.3 Training entry (`/home/thsxw/wf_train/entry`, 13 files)

| file | SHA-256 at #2486 | claim |
|---|---|---|
| `train_entry.py` | 84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955 | [C49] |
| `entry_config.py` | 2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835 | [C50] |
| `entry_samples.py` | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd | [C51] |
| `entry_determinism.py` | 54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f | [C52] |
| the other 9 | `records\BINDING_INPUTS_142.txt` lines 25 to 37 | [C53] |

The PC copies of `train_entry.py` and `entry_samples.py`, read for section 2, have the same digests [C54][C55]. The P10 reader ran against these 13 files [C56].

### 3.4 Cache writer and repack code (`/tmp3/thsxw_wf/womd_v1/code`)

| file | role | SHA-256 at #2486 | claim |
|---|---|---|---|
| `s3_write_wf.py` | raw cache writer | f6d80ea3ed08ef96eb976c650b2d5eb46c82b852af0d2e022cf92134f75d4e84 | [C57] |
| `s3_config_wf.py` | config for the writer | 07ae2f6f4a784e01842b5f9f348612491d31e6a6996a3e7ea20d544d3a90494a | [C58] |
| `s3_run_shard.sh` | per-shard run | 052ca3e010d58a6402524af7f804f8718ca7e6052107ffab7848cca7b791769a | [C59] |
| `writer_bindings_142.json` | writer bindings | 20365c36a7abd6a4e78a51565c8fb76c85ea83f64059e09f57fdfebd6d8242ff | [C60] |
| `repack_h5.py` | lzf repack | cea427f39f6def8c90ac568f397322e46f2271fae801f11c390192e4479362d7 | [C61] |
| `s3_relist.py` | file_list.pkl for the lzf root | 0425b428b3cb14e871b65b241eb0b5549bcc88aa05340e16b6b8939e3c9b8ebb | [C62] |
| `verify_repack.py` | repack verification | e091cd6c48574beb944731b507743000c011a6bcb58f00217865258e91671609 | [C63] |
| `s3_repack_all_r4a.sh` | lzf loop | 5a8e751bb65995ff2deccf2622b79e29f2dccf46160ad77346ca643e3ef5e92d | [C64] |
| `TRAIN_SHARDS_v1.txt` | the 100 shards | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4 | [C65] |

All 26 files of that folder and the 7 of `code/E` are listed in `records\BINDING_INPUTS_142.txt`.

### 3.5 Data

| item | value | claim |
|---|---|---|
| ordered lzf root list (P10 read it) | `/tmp3/thsxw_wf/womd_v1/logs/p10/lzf_roots.txt`, 100 lines, 7b97cacf… | [C66][C67] |
| frozen root record (candidate) | section 2, 4051e890…; on 142 at a path the dispatch names | [C17] |
| acceptance basis (candidate) | b9efef2b…, for `/tmp3/thsxw_wf/womd_v1/receipts/root_record/ACCEPTANCE_BASIS_v1.txt` | [C30] |
| sample identity manifest (proposed as `frozen_h_manifest`) | `/tmp3/thsxw_wf/womd_v1/logs/p10/p10_sample_identity_manifest.jsonl`, 486,484 lines, 42fe7773… | [C68] |
| total samples | 486,484; steps per epoch 3,801 at batch 128 (P13) | [C69][C70] |

### 3.6 Config keys that change from nuPlan (registration section 1 item 7: five allowed)

| key | WOMD value (proposal) | basis |
|---|---|---|
| `train_roots` | 100 rows in the order of 3.5, each `root_id`, `artifact_sha256`, `h5_dir`, `h_count` from the root record, `train_data_path` = `womd_v1/converted/training-<s>/cache_lzf`, `starting_frame` 0, `max_data_num` as below | the rows P10 read with [C71] |
| `max_data_num` (each root) | 1,000,000,000, not less than any root's count | the value P10 read with [C71]; registration: not less than the measured count [C07] |
| `starting_frame` | 0 for every root | [C07] |
| run identity and directories | set by the dispatch | [C07] |
| CUDA device | by S2 | [C07] |

## 4 Open points for the owner

1. **Acceptance state and basis.** I wrote `ACCEPTED` with your acceptance of steps 6-8 as the basis [C31]. If the record should wait for P10's acceptance as well, the basis text changes and so do both digests.
2. **`max_data_num`.** The proposal is P10's value [C71]. If you want the nuPlan value instead, it was not readable from my grep of the config: the count of matches was 20 and no digit followed the key [C72]; I did not open the config further.
3. **Keys outside the five.** `frozen_root_record`, `frozen_h_manifest`, `cache_path` and `h5_path_map` also differ from nuPlan; the registration lists them as data-identity keys that must not differ between the data read check and the formal config [C08], but does not name them among the five allowed changes [C07]. I read them as part of the data root list; that reading is yours to confirm.
4. **Not mine to set.** `segment` and `coverage_declared` for the data read check stay pending fields; the registration sets them in this table, and their values are a ruling, not a measurement [C08].
5. **Placement on 142.** The basis file and the root record go to 142 only after your check; the entry hashes the basis file at its 142 path [C22].

## 5 Reading record

In full: registration v1.0 section 1 items 6 to 9, section 3, section 8; `entry_samples.py` lines 1 to 30 and 85 to 125; `train_entry.py` lines 575 to 595; `records\BINDING_INPUTS_142.txt` except the 100 ROOT lines (parsed by the builder); `records\BOUND_SOURCES_COMPARE.txt` last lines; both candidate files' heads and tails. Not read: the nuPlan configs beyond the grep; any `0.h5`.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\entry
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /home/thsxw/cl464
READ   | 142 | /home/thsxw/wf_train/entry
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/configs
READ   | 142 | /tmp3/thsxw_wf/womd_v1
```

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\binding_inputs_142.sh | 1a5259387523c67ffeba8d595d208fd7325c2c0f4df5c03b657e13d13e397992
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_root_record.py | 69cfbb42a08dd6158e2b6ee8d1ac7655304da010049adae4537bc1421a74d629
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\compare_bound_sources.py | 46da1e970629cd3ede1703d0a58f29ea2df6c2d2da1065e0b663613a4fdd0c3d
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\fill_claim_lines.py | db560f5471ab4d11efed99604aba60fa1eaafd65027446cda2ee66034291c1ef
C06 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C07 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 48 | contains "允许的差异只限第 1.2 节标“配置改键”的五项：数据根列表（100 个 lzf 根，按分片序号升序）、各根 `max_data_num`、`starting_frame` 列表（每根一个 0）、运行身份与目录、CUDA 设备"
C08 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 66 | contains "数据身份相关的键（`train_roots`、冻结根记录、`seed`、`data_order_seed`、`cache_path`、`h5_path_map`、`max_data_num`、`starting_frame`）不得不同"
C09 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 65 | contains "冻结根记录在缓存 P9 交付并经审查方接受后写出，写出方与格式在训练派发里定"
C10 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 101 | contains "缓存 P9 交付后写，作为带日期的补充附在本冻结件之后，不改本文件"
C11 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 103 | contains "训练派发：写入第 6 节的排卡规则与 GPU1 的归属、独占核对"
C12 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 55 | contains "F3 开训前绑定表：UniTraj 树、训练入口、写出脚本、两份 YAML、有序 lzf 根清单及其 SHA"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_P10_GO.txt | 3 | contains "P10 做完一次交付；之后写根记录和绑定表，等我核。"
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_P10.md | 6b00b536712726fcf7743c8e1543edf52652cd7f3e3388e5937afba07f5be69a
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 1 | contains "CLOCK 2026-12-08 23:22:27 +0800"
C16 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 4 | contains "OBSERVED 2026-11-30T10:13:00"
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v1_CANDIDATE.json | 4051e8903ca1a617e9094e474dfef3ebcff64770b50bcdae9bac71ba4395e9fe
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v1_CANDIDATE.json | 1510 | contains ""total_h_count": 486484"
C19 | line | T5\cl471_wayformer_training\entry\train_entry.py | 590 | contains "frozen_roots = json.load(handle)['roots']"
C20 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 107 | contains "artifact identity differs between the config and the frozen record"
C21 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 109 | contains "if acceptance.get('state') not in ACCEPTED_ROOT_STATES:"
C22 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 113 | contains "acceptance basis does not match its bound SHA"
C23 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 121 | contains "differ from the frozen SHA"
C24 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 124 | contains "file_list.pkl differs from the frozen SHA"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 236 | contains "P10 roots whose 0.h5 / file_list.pkl digests differ from DONE_LZF.json observed=[] expected=[] OK"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_root_record.py | 60 | contains "P10 digests differ from the DONE_LZF.json read at #2486"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_root_record.py | 67 | contains "print('STOP', len(problems), problems[:10]); return 3"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 231 | contains "P10 per-root read == per-root written: differing roots observed=[] expected=[] OK"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v1_CANDIDATE.json | 12 | contains ""state": "ACCEPTED","
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v1.txt | b9efef2b912e3d1fa4bf2573d5c34144aff5ccbf49700eb0addd0fb180cfd363
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v1.txt | 4 | contains "第 6–8 步接受（REPORT_CL992_S3_PHASE_B_STEPS_6_8.md e526f724）"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v1.txt | 5 | contains "e526f724f52861926b268af9ca8e15640bfa3eec2f881ef18bc578ca0d7926f7"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v1.txt | 6 | contains "p9_per_root.txt 2cd04c1a804707eef385907f566bcfb26990d81143daab3c5b44c482f5301fe1"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v1.txt | 7 | contains "Read check (P10, delivered, not yet accepted)"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_binding.txt | 5 | contains "69cfbb42a08dd6158e2b6ee8d1ac7655304da010049adae4537bc1421a74d629 *make_root_record.py"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 3 | contains "6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe  /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261006-v1.json"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 4 | contains "0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c  /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261007-v1.json"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 5 | contains "c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b  /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json"
C39 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 5 | contains "6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe"
C40 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 6 | contains "0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c"
C41 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 7 | contains "c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BOUND_SOURCES_COMPARE.txt | 52 | contains "files_now=17 seeds=3"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BOUND_SOURCES_COMPARE.txt | 53 | contains "RESULT PASS"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_binding.txt | 7 | contains "46da1e970629cd3ede1703d0a58f29ea2df6c2d2da1065e0b663613a4fdd0c3d *compare_bound_sources.py"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 8 | contains "eecbb0074d3f350124cc1a65ef099a9e240811d51b2cde0ca6538dd49d214392  /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/configs/method/wayformer.yaml"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 7 | contains "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b  /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 18 | contains "98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873  /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/models/wayformer/wayformer.py"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 10 | contains "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3  /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 37 | contains "84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955  train_entry.py"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 27 | contains "2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835  entry_config.py"
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 33 | contains "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd  entry_samples.py"
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 28 | contains "54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f  entry_determinism.py"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 36 | contains "0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0  lineage_check.py"
C54 | sha | T5\cl471_wayformer_training\entry\train_entry.py | 84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955
C55 | sha | T5\cl471_wayformer_training\entry\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C56 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 174 | contains "84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955  /home/thsxw/wf_train/entry/train_entry.py"
C57 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 51 | contains "f6d80ea3ed08ef96eb976c650b2d5eb46c82b852af0d2e022cf92134f75d4e84  s3_write_wf.py"
C58 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 42 | contains "07ae2f6f4a784e01842b5f9f348612491d31e6a6996a3e7ea20d544d3a90494a  s3_config_wf.py"
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 59 | contains "052ca3e010d58a6402524af7f804f8718ca7e6052107ffab7848cca7b791769a  s3_run_shard.sh"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 63 | contains "20365c36a7abd6a4e78a51565c8fb76c85ea83f64059e09f57fdfebd6d8242ff  writer_bindings_142.json"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 40 | contains "cea427f39f6def8c90ac568f397322e46f2271fae801f11c390192e4479362d7  repack_h5.py"
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 47 | contains "0425b428b3cb14e871b65b241eb0b5549bcc88aa05340e16b6b8939e3c9b8ebb  s3_relist.py"
C63 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 55 | contains "e091cd6c48574beb944731b507743000c011a6bcb58f00217865258e91671609  verify_repack.py"
C64 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 58 | contains "5a8e751bb65995ff2deccf2622b79e29f2dccf46160ad77346ca643e3ef5e92d  s3_repack_all_r4a.sh"
C65 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 64 | contains "1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4  TRAIN_SHARDS_v1.txt"
C66 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 74 | contains "7b97cacfb3b9c047238d8ba3c4ad8684f63e16389e951a7c0d5ddf4a3d907eb6  /tmp3/thsxw_wf/womd_v1/logs/p10/lzf_roots.txt"
C67 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 224 | contains "P10 lzf roots listed observed=100 expected=100 OK"
C68 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 2355 | contains "sha256=42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a bytes=88068656 lines=486484"
C69 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1419 | contains "P13 reported total records == per-root sum observed=486484 expected=486484 OK"
C70 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1422 | contains "P13 reported steps per epoch == ceil(total / 128) observed=3801 expected=3801 OK"
C71 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf_r2.py | 38 | contains "train_data_path=str(WROOT/'converted'/('training-'+s)/'cache_lzf'),max_data_num=1000000000,starting_frame=0"
C72 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\BINDING_INPUTS_142.txt | 178 | contains "max_data_num values:      20 "max_data_num": ;"
```
