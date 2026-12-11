# Wayformer WOMD v1.0: pre-training binding table and frozen root record, r2 for the coordinator's check (owner's four changes applied; nothing placed on 142)

Tier 3 - if this is wrong we lose three 150-epoch Wayformer WOMD trainings bound to a wrong cache, code or acceptance record; recovered by: the files stay on the PC until the coordinator's check [C73], and the registration's data read check runs against them before each seed's training [C09].
Action: read-only [C01][C02][C03][C04][C05][C74]

Written 2026-12-08 23:38, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C06].
Recipient: the coordinator, through the owner. Governing records: the frozen registration v1.0, section 1 items 6 and 7, section 3 items 2 and 3, section 8 [C75][C07][C08][C09][C10][C11]; schedule row F3 [C12]; the owner's messages of 2026-12-08 [C13][C73]; the accepted P10 delivery [C14][C76]. It revises r1 (c886379b… [C77]); the line diff against r1 is `records\DIFF_BINDING_TABLE_r1_r2.txt`.

- Inputs: the P10 copy-out; the read-only 142 read #2486 at 23:22:27 [C15]; the 142 read #0168 of 2026-11-30 for the configs' bound file lists [C16]; the PC copy of the training entry, equal to 142's (section 3.3).
- Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\root_record\`; `s3_exec\phase_b\records\`; `s3_exec\phase_b\drafts\`; nothing on 142.
- Downstream use: after the coordinator's check, the reviewer writes the training dispatch (registration section 8) [C11]; the three files of section 2 and 3.8 go to 142 by the step the dispatch names.
- Possible spend: none from this file.

## 1 The owner's changes (23:32) and where they are applied

1. Basis = acceptance of steps 6-8 (e526f724) and of P10 (6b00b536), without "delivered, not yet accepted"; the record's basis digest recomputed [C78] -> section 2.
2. `max_data_num` 1,000,000,000 per root, on the registration's "不小于该根实测记录数" [C79][C80] -> section 3.6.
3. `frozen_root_record` and `frozen_h_manifest` under the data root list; `cache_path` and `h5_path_map` under the CL211 key group of registration line 36; each listed with its read-check and formal value, which must be equal (line 66) [C81][C82][C08] -> section 3.7.
4. `segment`: `max_epochs` 1, `compare_checkpoint_epochs` [1]; `coverage_declared` an empty map; `sample_indices_file` from where `manifest_sha256` is computed, with line evidence [C83][C84] -> section 3.8.

The three resolved WOMD configs are not here: the registration has the dispatch resolve and archive them [C07].

## 2 Frozen root record (v2)

- **File:** `s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v2.json`, 7ae5385b… [C17]; 100 roots in ascending shard order, total h_count 486,484 [C18].
- **Form.** The entry loads `json.load(...)['roots']` [C19] and, per root, checks `artifact_sha256` against the config, the acceptance state against COMMITTED or ACCEPTED, the basis file's digest, the opened file against `h5_name`, the bytes of `0.h5`, and `file_list.pkl` [C20][C21][C22][C23][C24]. Each row carries those fields, plus `h5_dir` and `h_count`.
- **Values.** `artifact_sha256` and `file_list_sha256` are the digests P10 computed, which P10 found equal to each root's DONE_LZF.json [C25]; the builder also compared them with the DONE_LZF.json read at #2486 and stops on any difference [C26][C27]. `h_count` is the written count, equal to the count read at P10 [C28].
- **Acceptance.** State `ACCEPTED` on every root [C29], with basis `/tmp3/thsxw_wf/womd_v1/receipts/root_record/ACCEPTANCE_BASIS_v2.txt`, a240c5bc… [C30][C85]. The basis names the owner's acceptance of steps 6-8 and of P10, each with its recorded words and the accepted report's full digest, the per-root P9 record on 142 and the P10 receipt [C31][C86][C32][C87][C33][C88].
- **Builder.** `make_root_record_r3.py` (62200be5…), digest recorded before its run [C35]. r2 of the builder (0c17715e…) ran once first; its outputs still carried "candidate" and "not yet on 142" in their bytes, so I moved them to `drafts\*_r2out_superseded.*` and made r3, whose only change is those words, so that the bytes checked are the bytes placed [C89].
- **r1** (`ROOT_RECORD_WOMD_LZF_v1_CANDIDATE.json` 4051e890…, basis v1 b9efef2b…) stays as delivered, superseded.

## 3 Pre-training binding table

### 3.1 nuPlan baseline configs (one per seed)

| seed | path on 142 | SHA-256 at #2486 | claim |
|---|---|---|---|
| 20261006 | `/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261006-v1.json` | 6bd4536d… | [C36] |
| 20261007 | `/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261007-v1.json` | 0d9290be… | [C37] |
| 20261008 | `/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json` | c6c8e65a… | [C38] |

The three digests equal the ones the registration binds [C39][C40][C41].

### 3.2 UniTraj tree and the two YAMLs

- Tree: `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch`; 17 bound files read at #2486, each equal to the `bound_source_sha256` list carried by all three configs: 51 of 51 SAME, RESULT PASS [C42][C43] (`compare_bound_sources.py` 46da1e97…, recorded before its run [C44]).
- `unitraj/configs/method/wayformer.yaml`: eecbb007… [C45].
- `unitraj/configs/config.yaml`: d26a1f3f… [C46].
- `unitraj/models/wayformer/wayformer.py`: 98c0ea8b… [C47]; `unitraj/datasets/base_dataset.py`: c190bd89… [C48]. The other 13 are in `records\BINDING_INPUTS_142.txt` lines 7 to 23.

### 3.3 Training entry (`/home/thsxw/wf_train/entry`, 13 files)

| file | SHA-256 at #2486 | claim |
|---|---|---|
| `train_entry.py` | 84f28892… | [C49] |
| `entry_config.py` | 2a4229aa… | [C50] |
| `entry_samples.py` | 3b6f8a8b… | [C51] |
| `entry_determinism.py` | 54e99293… | [C52] |
| the other 9 | `records\BINDING_INPUTS_142.txt` lines 25 to 37 | [C53] |

The PC copies of `train_entry.py`, `entry_samples.py` and `entry_config.py`, which sections 2 and 3.8 cite by line, have the same digests [C54][C55][C90]. The P10 reader ran against these 13 files [C56].

### 3.4 Cache writer and repack code (`/tmp3/thsxw_wf/womd_v1/code`)

| file | role | SHA-256 at #2486 | claim |
|---|---|---|---|
| `s3_write_wf.py` | raw cache writer | f6d80ea3… | [C57] |
| `s3_config_wf.py` | config for the writer | 07ae2f6f… | [C58] |
| `s3_run_shard.sh` | per-shard run | 052ca3e0… | [C59] |
| `writer_bindings_142.json` | writer bindings | 20365c36… | [C60] |
| `repack_h5.py` | lzf repack | cea427f3… | [C61] |
| `s3_relist.py` | file_list.pkl for the lzf root | 0425b428… | [C62] |
| `verify_repack.py` | repack verification | e091cd6c… | [C63] |
| `s3_repack_all_r4a.sh` | lzf loop | 5a8e751b… | [C64] |
| `TRAIN_SHARDS_v1.txt` | the 100 shards | 1965287e… | [C65] |

The digests of all 26 files of that folder and the 7 of `code/E` are in `records\BINDING_INPUTS_142.txt` lines 39 to 72 [C57][C65].

### 3.5 Data

| item | value | claim |
|---|---|---|
| ordered lzf root list (P10 read it) | `/tmp3/thsxw_wf/womd_v1/logs/p10/lzf_roots.txt`, 100 lines, 7b97cacf… | [C66][C67] |
| frozen root record | section 2, 7ae5385b…, for `/tmp3/thsxw_wf/womd_v1/receipts/root_record/ROOT_RECORD_WOMD_LZF_v2.json` | [C17] |
| acceptance basis | a240c5bc…, for `/tmp3/thsxw_wf/womd_v1/receipts/root_record/ACCEPTANCE_BASIS_v2.txt` | [C30] |
| sample identity manifest (`frozen_h_manifest`) | `/tmp3/thsxw_wf/womd_v1/logs/p10/p10_sample_identity_manifest.jsonl`, 486,484 lines, 42fe7773… | [C68] |
| segment indices (read check only) | section 3.8, 8f2515b8…, for `/tmp3/thsxw_wf/womd_v1/receipts/root_record/SEGMENT_INDICES_v1.json` | [C91] |
| total samples | 486,484; steps per epoch 3,801 at batch 128 (P13) | [C69][C70] |

### 3.6 Config keys that change from nuPlan (registration section 1 item 7: five allowed)

| key | WOMD value | basis |
|---|---|---|
| data root list: `train_roots` | 100 rows in the order of 3.5, each `root_id`, `artifact_sha256`, `h5_dir`, `h_count` from the root record, `train_data_path` = `womd_v1/converted/training-<s>/cache_lzf`, `starting_frame` 0, `max_data_num` as below | the rows P10 read with [C71] |
| data root list: `frozen_root_record`, `frozen_h_manifest` | section 3.7 | owner item 3 [C81] |
| `max_data_num` (each root) | 1,000,000,000; the largest root count is 5,413 records | registration "不小于该根实测记录数" [C79][C80]; P10 read with this value [C71] |
| `starting_frame` | 0 for every root | [C07] |
| run identity and directories | set by the dispatch | [C07] |
| CUDA device | by S2 | [C07] |

`cache_path` and `h5_path_map` belong to the key group CL211 changed (registration line 36 [C82]); section 3.7 lists them.

### 3.7 Data-identity keys: read-check value and formal value (must be equal, registration line 66 [C08])

| key | group | read-check config | formal config (each seed) | equal |
|---|---|---|---|---|
| `frozen_root_record` | data root list [C81] | `{"path": "/tmp3/thsxw_wf/womd_v1/receipts/root_record/ROOT_RECORD_WOMD_LZF_v2.json", "sha256": "7ae5385b…"}` | the same | yes |
| `frozen_h_manifest` | data root list [C81] | `{"path": "/tmp3/thsxw_wf/womd_v1/logs/p10/p10_sample_identity_manifest.jsonl", "sha256": "42fe7773…"}` | the same | yes |
| `cache_path` | CL211 key group [C82] | `/tmp3/thsxw_wf/womd_v1` | the same | yes |
| `h5_path_map` | CL211 key group [C82] | `null` (same-host native paths, no rewriting) | the same | yes |

The values of `cache_path` and `h5_path_map` are the ones P10 read with [C92][C93]. Full digests: the root record in section 2, the manifest in 3.5.

### 3.8 Segment-mode fields of the data read check (owner item 4)

- `segment`: `{"max_epochs": 1, "compare_checkpoint_epochs": [1], "sample_indices_file": {"path": "/tmp3/thsxw_wf/womd_v1/receipts/root_record/SEGMENT_INDICES_v1.json", "sha256": "8f2515b8…"}}` [C83]. The entry requires exactly these three keys, `max_epochs` a positive int, and each listed epoch within the segment [C94][C95].
- `coverage_declared`: `{}`; the entry requires a map [C84][C96].
- **Where `manifest_sha256` is computed** (`train_entry.py`, PC copy equal to 142's [C54]):
  - line 712: `build_data` returns the dataset and its `rows` [C97]; the rows come from `entry_samples.build_manifest(dataset, values['train_roots'])` over the whole dataset, line 577 [C98];
  - lines 715 and 716: the manifest bytes and `manifest_sha` are computed from those rows [C99][C100]; line 718 puts it in `binding` [C101];
  - line 722: the segment indices are loaded only after that [C102]; line 723 checks the largest index against `len(rows)` [C103]; line 731 builds the loader [C104], and the subset is taken there, line 345 [C105];
  - line 828: `run_start` writes `binding['manifest_sha256']` [C106]; line 830: `--stop-after data` returns right after [C107].
  - So the manifest digest is computed **before** the sample subset, and the segment indices cannot change `run_start`'s `manifest_sha256`. The read check and the formal run read the same roots with the same rows, so both write the manifest digest of the whole dataset.
- **Value chosen.** Any nonempty list of non-negative ints below 486,484 satisfies the entry [C108][C103]. I list every index 0 to 486,483 (`SEGMENT_INDICES_v1.json`, one JSON line, 3,294,280 bytes, 8f2515b8… [C91]), so the segment's sample set is the formal run's set; with `--stop-after data` the loader is not iterated.
- **Expected `manifest_sha256`.** P10 wrote its identity manifest with the same two entry functions [C109][C110]; its digest is 42fe7773… [C68]. If the read check's `train_roots` rows equal P10's, both `run_start` lines carry that value [C98][C99][C109][C110]; the registration has the executor compare them read-only [C111].
- Builder: `make_segment_indices.py` (79f7bd45…), digest recorded before its run [C112].

## 4 Open points

1. **Placement on 142.** The basis, the root record and the segment indices go to 142 after the coordinator's check [C73]; the entry hashes the basis and the indices file at their 142 paths [C22][C113].
2. **The three resolved WOMD configs** and the read-check config are the dispatch's [C07]; the values in 3.6 to 3.8 are what they must carry.

## 5 Reading record

In full: registration v1.0 lines 36, 44 to 50 and 64 to 67, section 8; `train_entry.py` lines 344 to 346, 575 to 610 and 680 to 735, 820 to 832; `entry_config.py` lines 106 to 124, 325 to 328 and 612 to 615; `entry_samples.py` lines 1 to 30 and 85 to 125; `records\BINDING_INPUTS_142.txt` except the 100 ROOT lines (parsed by the builder); the r3 builder's outputs. Not read: the nuPlan configs beyond the grep; any `0.h5`.

SUPERSEDED-OK PRETRAIN_BINDING_TABLE_WAYFORMER_WOMD_20261208_FOR_CHECK.md r1, bound here only as the base of the line diff [C77].
SUPERSEDED-OK make_root_record.py r1 builder; r3 made the v2 files [C03].
SUPERSEDED-OK make_root_record_r2.py ran once; its outputs were moved aside, r3 made the v2 files [C89].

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
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_root_record_r3.py | 62200be5125ea9a56f6e623eb5222c3655bdfcc41b43c91874fc2a3a8081dfb7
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
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v2.json | 7ae5385b62eda772748e4eb21315edbbf546c1d257528d4b4f779187fbe2c350
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v2.json | 1510 | contains ""total_h_count": 486484"
C19 | line | T5\cl471_wayformer_training\entry\train_entry.py | 590 | contains "frozen_roots = json.load(handle)['roots']"
C20 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 107 | contains "artifact identity differs between the config and the frozen record"
C21 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 109 | contains "if acceptance.get('state') not in ACCEPTED_ROOT_STATES:"
C22 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 113 | contains "acceptance basis does not match its bound SHA"
C23 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 121 | contains "differ from the frozen SHA"
C24 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 124 | contains "file_list.pkl differs from the frozen SHA"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 236 | contains "P10 roots whose 0.h5 / file_list.pkl digests differ from DONE_LZF.json observed=[] expected=[] OK"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_root_record_r3.py | 67 | contains "P10 digests differ from the DONE_LZF.json read at #2486"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_root_record_r3.py | 74 | contains "print('STOP', len(problems), problems[:10]); return 3"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 231 | contains "P10 per-root read == per-root written: differing roots observed=[] expected=[] OK"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v2.json | 12 | contains ""state": "ACCEPTED","
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v2.txt | a240c5bc3144407f9cf1191be371ec1e6b180c1252549a70a2ee2315f58f6bb1
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v2.txt | 4 | contains "第 6–8 步接受（REPORT_CL992_S3_PHASE_B_STEPS_6_8.md e526f724）"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v2.txt | 7 | contains "e526f724f52861926b268af9ca8e15640bfa3eec2f881ef18bc578ca0d7926f7"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v2.txt | 9 | contains "p9_per_root.txt 2cd04c1a804707eef385907f566bcfb26990d81143daab3c5b44c482f5301fe1"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_binding.txt | 13 | contains "62200be5125ea9a56f6e623eb5222c3655bdfcc41b43c91874fc2a3a8081dfb7 *make_root_record_r3.py"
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
C73 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_ROOT_BINDING_REVISE.txt | 2 | contains "根记录与绑定表先别放上 142，按下面改完交统筹核"
C74 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_segment_indices.py | 79f7bd451598cbd313294be517384c6e1cf92b53920d9c9478ddcf65b28c61ae
C75 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 36 | contains "原始配置只准改 CL211 改过的同一组键"
C76 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_ROOT_BINDING_REVISE.txt | 2 | contains "P10 接受（REPORT_CL992_S3_PHASE_B_P10.md 6b00b536）"
C77 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\PRETRAIN_BINDING_TABLE_WAYFORMER_WOMD_20261208_FOR_CHECK.md | c886379befce411ab6ce19ad4d7d5e15990740f3c73ed3aef984d0ea007e224b
C78 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_ROOT_BINDING_REVISE.txt | 3 | contains "验收依据写成第 6–8 步接受（e526f724）加 P10 接受（6b00b536），去掉 "delivered, not yet accepted"；根记录里引用的依据摘要随之重算"
C79 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_ROOT_BINDING_REVISE.txt | 4 | contains "max_data_num 用 1,000,000,000，依据是登记第 48 行「不小于该根实测记录数」"
C80 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 48 | contains "各根 `max_data_num` 取绑定表所列值，且不小于该根实测记录数"
C81 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_ROOT_BINDING_REVISE.txt | 5 | contains "frozen_root_record、frozen_h_manifest 归入「数据根列表」一项"
C82 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 36 | contains "`cache_path`、`exp_name`、`h5_path_map`、`output_dir`、`run_identity`、`train_roots`、`write_domain`"
C83 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_ROOT_BINDING_REVISE.txt | 6 | contains "segment：max_epochs 1，compare_checkpoint_epochs [1]"
C84 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_ROOT_BINDING_REVISE.txt | 6 | contains "coverage_declared 填空 map"
C85 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v2.json | 15 | contains ""sha256": "a240c5bc3144407f9cf1191be371ec1e6b180c1252549a70a2ee2315f58f6bb1""
C86 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v2.txt | 6 | contains "P10 接受（REPORT_CL992_S3_PHASE_B_P10.md 6b00b536）"
C87 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v2.txt | 8 | contains "6b00b536712726fcf7743c8e1543edf52652cd7f3e3388e5937afba07f5be69a"
C88 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ACCEPTANCE_BASIS_v2.txt | 10 | contains "P10 receipt on 142: /tmp3/thsxw_wf/womd_v1/logs/p10/p10_receipt.json af3329b4cd46d9c7c28f085c148038bd02afc9784a3d61314d9884af06530cb8"
C89 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_root_record_r2.py | 0c17715ec57407e7d515d78b7da21366019430d0de34fec0040dd5fcf6a15d06
C90 | sha | T5\cl471_wayformer_training\entry\entry_config.py | 2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835
C91 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\SEGMENT_INDICES_v1.json | 8f2515b8edfdeb4d0521c03880866adda047a318b2de7cbec6dc7ac088057013
C92 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf_r2.py | 39 | contains "values['cache_path']=str(WROOT); values['h5_path_map']=None"
C93 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_config_wf.py | 59 | contains "h5_path_map_reason='Same-host native paths: map_h5_paths(..., None), no path rewriting or data reordering.'"
C94 | line | T5\cl471_wayformer_training\entry\entry_config.py | 107 | contains "need = {'max_epochs', 'sample_indices_file', 'compare_checkpoint_epochs'}"
C95 | line | T5\cl471_wayformer_training\entry\entry_config.py | 120 | contains "if not isinstance(epochs, list) or not epochs or not all(_pos_int(e) and e <= v['max_epochs'] for e in epochs):"
C96 | line | T5\cl471_wayformer_training\entry\entry_config.py | 328 | contains "_typed(lambda v: isinstance(v, dict), 'must be a map')"
C97 | line | T5\cl471_wayformer_training\entry\train_entry.py | 712 | contains "dataset, rows = build_data(rt, values, cfg, events)"
C98 | line | T5\cl471_wayformer_training\entry\train_entry.py | 577 | contains "rows = entry_samples.build_manifest(dataset, values['train_roots'])"
C99 | line | T5\cl471_wayformer_training\entry\train_entry.py | 715 | contains "manifest = entry_samples.manifest_bytes(rows)"
C100 | line | T5\cl471_wayformer_training\entry\train_entry.py | 716 | contains "manifest_sha = hashlib.sha256(manifest).hexdigest()"
C101 | line | T5\cl471_wayformer_training\entry\train_entry.py | 718 | contains "binding = {'binding_config_sha256': binding_sha, 'manifest_sha256': manifest_sha,"
C102 | line | T5\cl471_wayformer_training\entry\train_entry.py | 722 | contains "sample_indices = load_segment_indices(values) if short_flow and args.stop_after != 'trainer' else None"
C103 | line | T5\cl471_wayformer_training\entry\train_entry.py | 723 | contains "if sample_indices is not None and max(sample_indices) >= len(rows):"
C104 | line | T5\cl471_wayformer_training\entry\train_entry.py | 731 | contains "loader = build_loader(rt, values, tracking, sample_indices, generator)"
C105 | line | T5\cl471_wayformer_training\entry\train_entry.py | 345 | contains "dataset = tracking if sample_indices is None else rt.Subset(tracking, sample_indices)"
C106 | line | T5\cl471_wayformer_training\entry\train_entry.py | 828 | contains "'binding_config_sha256': binding_sha, 'manifest_sha256': binding['manifest_sha256']})"
C107 | line | T5\cl471_wayformer_training\entry\train_entry.py | 830 | contains "if args.stop_after == 'data':"
C108 | line | T5\cl471_wayformer_training\entry\train_entry.py | 603 | contains "if not isinstance(indices, list) or not indices or not all(type(i) is int and i >= 0 for i in indices):"
C109 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf_r2.py | 56 | contains "rows=entry_samples.build_manifest(dataset,roots)"
C110 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf_r2.py | 65 | contains "with p.open('xb') as f:f.write(entry_samples.manifest_bytes(rows))"
C111 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 67 | contains "正式运行写出 `run_start` 后，执行方只读核它的 `manifest_sha256` 与该颗读验的相同"
C112 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_binding.txt | 10 | contains "79f7bd451598cbd313294be517384c6e1cf92b53920d9c9478ddcf65b28c61ae *make_segment_indices.py"
C113 | line | T5\cl471_wayformer_training\entry\train_entry.py | 599 | contains "if sha256_file(binding['path']) != binding['sha256']:"
```
